"""Find compound pairs that converge on one adverse outcome without sharing a gene.

Runs after 22_aop_mie_genes.py (which writes cache/aopwiki/_event_genes.json).

Method (fixed before looking at results)
----------------------------------------
entry      a compound enters an AOP at a molecular initiating event E when at
           least one human gene of E is among that compound's target genes.
downstream breadth-first walk of that AOP's key-event relationships from E;
           the reachable key events and adverse outcomes are the compound's
           "effect set" for that AOP. E itself is excluded.
candidate  a pair whose compounds share NO target gene but whose effect sets
           intersect. That is the class of interaction the pair score is blind
           to (fact sheet section 6: additive-sedation pairs, AUROC below chance).

Gene sources
------------
main        `data/profiles.csv` human target genes (ChEMBL + PubChem), the same
            set used everywhere else, so the result is comparable.
sensitivity `+ data/profiles_ctd.csv` curated CTD chemical-gene rows. Not
            circular here (AOP-Wiki is independent of CTD chemical-gene
            curation), but it is literature-curated too, so it is reported
            separately and never merged into the main number.

Species
-------
AOP-Wiki is largely ecotoxicological. Every AOP behind a candidate is looked up
on its own page and its taxonomic applicability is written out verbatim. No
candidate is called human-relevant by this script.

Outputs
-------
data/aop_compound_entry.csv     compound -> AOP -> MIE -> matching gene
data/aop_convergence_pairs.csv  candidate pairs with the shared outcome
data/aop_candidate_species.csv  taxonomic applicability of the AOPs involved
"""

import csv
import io
import json
import re
import sys
import time
import urllib.request
from collections import defaultdict, deque
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CACHE = ROOT / "cache" / "aopwiki"
UA = "dm_final_project"


def load_event_genes():
    p = CACHE / "_event_genes.json"
    if not p.exists():
        sys.exit("run 22_aop_mie_genes.py first (cache/aopwiki/_event_genes.json missing)")
    return {int(k): set(v) for k, v in json.load(io.open(p, encoding="utf-8")).items()}


def load_aops():
    out = []
    for f in sorted(CACHE.glob("aop_*.json")):
        try:
            out.append(json.load(io.open(f, encoding="utf-8")))
        except Exception:                             # noqa: BLE001
            continue
    return out


def compound_genes(with_ctd):
    """compound_id -> set of human gene symbols."""
    g = defaultdict(set)
    rows = list(csv.DictReader(io.open(DATA / "profiles.csv", encoding="utf-8-sig")))
    if with_ctd:
        rows += list(csv.DictReader(io.open(DATA / "profiles_ctd.csv",
                                            encoding="utf-8-sig")))
    for r in rows:
        if (r.get("entity_type") or "").strip().lower() != "gene":
            continue
        if (r.get("species") or "").strip() != "Homo sapiens":
            continue
        ent = (r.get("entity_symbol") or r.get("entity_id") or "").strip()
        cid = (r.get("compound_id") or "").strip()
        if ent and cid:
            g[cid].add(ent)
    return g


def downstream(aop, start_id):
    """Events reachable from start_id inside one AOP."""
    nxt = defaultdict(list)
    for rel in aop.get("relationships") or []:
        nxt[rel.get("upstream_event_id")].append(rel.get("downstream_event_id"))
    seen, q = set(), deque([start_id])
    while q:
        cur = q.popleft()
        for d in nxt.get(cur, []):
            if d not in seen:
                seen.add(d)
                q.append(d)
    seen.discard(start_id)
    return seen


def species_of(aop_id):
    """Taxonomic applicability text from the AOP's own page."""
    cf = CACHE / f"aop_{aop_id}.html"
    if cf.exists():
        html = cf.read_text(encoding="utf-8", errors="replace")
    else:
        req = urllib.request.Request(f"https://aopwiki.org/aops/{aop_id}",
                                     headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=90) as r:
            html = r.read().decode("utf-8", errors="replace")
        cf.write_text(html, encoding="utf-8")
        time.sleep(0.4)
    m = re.search(r"Taxonomic Applicability(.{0,4000}?)</table>", html,
                  re.I | re.S)
    if not m:
        return ""
    cells = re.findall(r"<td[^>]*>(.*?)</td>", m.group(1), re.S)
    txt = [re.sub(r"<[^>]+>", " ", c) for c in cells]
    txt = [re.sub(r"\s+", " ", t).strip() for t in txt]
    return "; ".join(t for t in txt if t)[:400]


def run(with_ctd, tag):
    ev_genes = load_event_genes()
    aops = load_aops()
    genes = compound_genes(with_ctd)
    final = list(csv.DictReader(io.open(DATA / "compounds_final.csv",
                                        encoding="utf-8-sig")))
    name = {r["compound_id"]: r["name"] for r in final}
    arm = {r["compound_id"]: r["arm"] for r in final}

    entry_rows = []
    # compound -> set of (aop_id, downstream_event_id, event_label)
    effect = defaultdict(set)
    ev_label = {}
    for aop in aops:
        aid = aop.get("id")
        labels = {}
        for key, kind in (("aop_mies", "MIE"), ("aop_kes", "KE"), ("aop_aos", "AO")):
            for e in aop.get(key) or []:
                labels[e.get("event_id")] = (kind, e.get("event"))
        ev_label.update(labels)
        for mie in aop.get("aop_mies") or []:
            eid = mie.get("event_id")
            mg = ev_genes.get(eid)
            if not mg:
                continue
            down = downstream(aop, eid)
            if not down:
                continue
            for cid, cg in genes.items():
                hit = mg & cg
                if not hit:
                    continue
                entry_rows.append({
                    "compound_id": cid, "compound": name.get(cid, cid),
                    "arm": arm.get(cid, ""), "aop_id": aid,
                    "mie_event_id": eid, "mie_event": mie.get("event"),
                    "mie_genes": "; ".join(sorted(mg)),
                    "matched_genes": "; ".join(sorted(hit)),
                    "n_downstream": len(down),
                })
                for d in down:
                    effect[cid].add((aid, d))

    pair_rows = []
    for a, b in combinations(sorted(effect), 2):
        shared_eff = effect[a] & effect[b]
        if not shared_eff:
            continue
        shared_genes = genes[a] & genes[b]
        ev_only = {d for _, d in shared_eff}
        pair_rows.append({
            "compound_a": name.get(a, a), "compound_b": name.get(b, b),
            "arm_a": arm.get(a, ""), "arm_b": arm.get(b, ""),
            "n_shared_target_genes": len(shared_genes),
            "shared_target_genes": "; ".join(sorted(shared_genes)),
            "blind_spot_candidate": "yes" if not shared_genes else "no",
            "n_shared_effects": len(ev_only),
            "shared_effects": "; ".join(
                f"{ev_label.get(d, ('?', str(d)))[0]} {ev_label.get(d, ('?', str(d)))[1]}"
                for d in sorted(ev_only))[:600],
            "aops": "; ".join(sorted({str(x) for x, _ in shared_eff})),
        })
    pair_rows.sort(key=lambda r: (r["blind_spot_candidate"] != "yes",
                                  -r["n_shared_effects"]))

    def write(fn, rows, cols):
        with io.open(DATA / fn, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
        print(f"wrote {fn}: {len(rows)} rows")

    suf = "" if tag == "main" else f"_{tag}"
    write(f"aop_compound_entry{suf}.csv", entry_rows,
          ["compound_id", "compound", "arm", "aop_id", "mie_event_id", "mie_event",
           "mie_genes", "matched_genes", "n_downstream"])
    write(f"aop_convergence_pairs{suf}.csv", pair_rows,
          ["compound_a", "compound_b", "arm_a", "arm_b", "n_shared_target_genes",
           "shared_target_genes", "blind_spot_candidate", "n_shared_effects",
           "shared_effects", "aops"])

    comps = sorted({r["compound"] for r in entry_rows})
    blind = [r for r in pair_rows if r["blind_spot_candidate"] == "yes"]
    print(f"[{tag}] compounds entering an AOP: {len(comps)} / {len(final)}")
    print(f"[{tag}] pairs sharing an effect: {len(pair_rows)}; "
          f"of these with NO shared gene: {len(blind)}")
    for r in blind[:15]:
        print(f"    {r['compound_a']} ({r['arm_a']}) + {r['compound_b']} ({r['arm_b']})"
              f"  AOP {r['aops']}  -> {r['shared_effects'][:90]}")
    return entry_rows, pair_rows, blind


def main():
    entry_main, pairs_main, blind_main = run(False, "main")
    print()
    run(True, "withctd")

    aop_ids = sorted({int(x) for r in pairs_main for x in r["aops"].split("; ") if x})
    sp_rows = []
    for aid in aop_ids:
        try:
            sp_rows.append({"aop_id": aid, "taxonomic_applicability": species_of(aid)})
        except Exception as exc:                      # noqa: BLE001
            sp_rows.append({"aop_id": aid, "taxonomic_applicability": f"(lookup failed: {exc})"})
    with io.open(DATA / "aop_candidate_species.csv", "w", encoding="utf-8",
                 newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["aop_id", "taxonomic_applicability"])
        w.writeheader()
        w.writerows(sp_rows)
    print(f"\nwrote aop_candidate_species.csv: {len(sp_rows)} AOPs")
    for r in sp_rows:
        print(f"  AOP {r['aop_id']}: {r['taxonomic_applicability'][:120]}")


if __name__ == "__main__":
    main()
