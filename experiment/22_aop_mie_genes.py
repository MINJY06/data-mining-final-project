"""Effect-level convergence via AOP-Wiki molecular initiating events (MIEs).

Why
---
The pair score counts shared genes / pathways / enzymes, so it cannot see
"pharmacodynamic overlap": two compounds that hit DIFFERENT proteins but
converge on ONE organism-level outcome (opioid + benzodiazepine ->
respiratory depression). Section 12 of the fact sheet showed that entering
AOP-Wiki through its *stressor* lists fails (11/49 compounds, no narcotic).

This script enters through the GENE instead, which does not need our
compounds to be registered in AOP-Wiki at all:

    compound --(our target genes)--> gene of an MIE --> AOP --> downstream KE/AO

Two compounds with NO shared gene whose MIEs lead to a COMMON downstream
key event or adverse outcome are exactly the pairs the score is blind to.

Three known weaknesses, handled explicitly (do not drop these from the report)
-----------------------------------------------------------------------------
1. Events without a protein object (e.g. event 1353 "Binding to voltage-gated
   sodium channel" carries only a GO process) cannot be mapped to a gene and
   are counted and reported as lost, not silently skipped.
2. PR -> gene is done through the Protein Ontology's own human descendant
   (PR:<UniProt accession>, label "... (human)") and then UniProt, never by
   guessing from the protein name. Terms that do not resolve are listed.
3. Species: AOP-Wiki is largely ecotoxicological. Every AOP that produces a
   candidate is flagged for a manual taxonomic-applicability check
   (`23_aop_species_check.py`); nothing here claims human relevance.

Outputs
-------
data/aop_event_genes.csv        event -> PR term -> human gene (plus failures)
data/aop_mie_unmapped.csv       molecular/cellular events we could NOT map
data/aop_compound_entry.csv     compound -> MIE it enters through
data/aop_convergence_pairs.csv  pairs sharing a downstream event
"""

import csv
import io
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CACHE = ROOT / "cache" / "aopwiki"
CACHE.mkdir(parents=True, exist_ok=True)

UA = "dm_final_project"
PAUSE = 0.35
UNIPROT_ACC = re.compile(r"^[OPQ][0-9][A-Z0-9]{3}[0-9]$|^[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2}$")


def get(url, cache_name, as_json=True):
    cf = CACHE / cache_name
    if cf.exists():
        body = cf.read_text(encoding="utf-8")
    else:
        req = urllib.request.Request(url, headers={"User-Agent": UA,
                                                   "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=90) as r:
            body = r.read().decode("utf-8")
        cf.write_text(body, encoding="utf-8")
        time.sleep(PAUSE)
    return json.loads(body) if as_json else body


# ---------------------------------------------------------------- events
def event_index():
    out, page = [], 1
    while True:
        chunk = get(f"https://aopwiki.org/events.json?page={page}",
                    f"events_p{page}.json")
        if not chunk:
            break
        out.extend(chunk)
        page += 1
        if page > 400:
            break
    return out


# ------------------------------------------------------- PR -> human gene
def pr_to_human_accession(pr_id):
    """Return a UniProt accession for the human form of a PR term, or None.

    PR gene-level terms (PR:000003626) have species-specific descendants whose
    id *is* the UniProt accession (PR:P22303, label 'acetylcholinesterase
    (human)'). We only accept that exact pattern - never a name guess.
    """
    bare = pr_id.split(":", 1)[1]
    if UNIPROT_ACC.match(bare):
        return bare                                   # already a UniProt-based term
    iri = f"http://purl.obolibrary.org/obo/PR_{bare}"
    enc = urllib.parse.quote(urllib.parse.quote(iri, safe=""), safe="")
    url = (f"https://www.ebi.ac.uk/ols4/api/ontologies/pr/terms/{enc}"
           f"/descendants?size=500")
    try:
        j = get(url, f"ols_{bare}.json")
    except Exception as exc:                          # noqa: BLE001
        print(f"    OLS {pr_id}: {exc}", file=sys.stderr)
        return None
    terms = (j.get("_embedded") or {}).get("terms") or []
    for t in terms:
        label = (t.get("label") or "").strip()
        obo = (t.get("obo_id") or "")
        if not label.endswith("(human)"):
            continue
        acc = obo.split(":", 1)[-1]
        # plain human protein, not an isoform (P22303-1) or a modified form
        if UNIPROT_ACC.match(acc) and "isoform" not in label.lower():
            return acc
    return None


def accession_to_symbol(acc):
    try:
        j = get(f"https://rest.uniprot.org/uniprotkb/{acc}.json?fields=gene_primary",
                f"uniprot_{acc}.json")
    except Exception as exc:                          # noqa: BLE001
        print(f"    UniProt {acc}: {exc}", file=sys.stderr)
        return None
    for g in j.get("genes") or []:
        nm = (g.get("geneName") or {}).get("value")
        if nm:
            return nm
    return None


def main():
    idx = event_index()
    print(f"events indexed: {len(idx)}")
    molecular = [e for e in idx
                 if ((e.get("biological_organization") or {}).get("term")
                     in ("Molecular", "Cellular"))]
    print(f"molecular/cellular events: {len(molecular)}")

    gene_rows, unmapped = [], []
    event_genes = defaultdict(set)
    for i, e in enumerate(molecular, 1):
        eid = e["id"]
        if i % 100 == 0:
            print(f"  ...event {i}/{len(molecular)}")
        try:
            det = get(f"https://aopwiki.org/events/{eid}.json", f"event_{eid}.json")
        except Exception as exc:                      # noqa: BLE001
            print(f"  event {eid}: {exc}", file=sys.stderr)
            continue
        comps = det.get("event_components") or []
        prs = [(c.get("object") or {}) for c in comps]
        prs = [o for o in prs if (o.get("source_id") or "").startswith("PR:")]
        if not prs:
            unmapped.append({
                "event_id": eid, "event": det.get("title"),
                "level": (e.get("biological_organization") or {}).get("term"),
                "reason": "no PR protein object" if comps else "no event components",
                "components": "; ".join((c.get("process") or {}).get("term") or ""
                                        for c in comps),
            })
            continue
        for o in prs:
            pr_id, term = o["source_id"], o.get("term")
            acc = pr_to_human_accession(pr_id)
            sym = accession_to_symbol(acc) if acc else None
            gene_rows.append({
                "event_id": eid, "event": det.get("title"),
                "level": (e.get("biological_organization") or {}).get("term"),
                "pr_id": pr_id, "pr_term": term,
                "uniprot": acc or "", "gene": sym or "",
                "status": "mapped" if sym else ("no human descendant" if not acc
                                                else "no gene symbol"),
            })
            if sym:
                event_genes[eid].add(sym)
            else:
                unmapped.append({
                    "event_id": eid, "event": det.get("title"),
                    "level": (e.get("biological_organization") or {}).get("term"),
                    "reason": f"PR {pr_id} ({term}) did not resolve to a human gene",
                    "components": "",
                })

    def write(fn, rows, cols):
        with io.open(DATA / fn, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
        print(f"wrote {fn}: {len(rows)} rows")

    write("aop_event_genes.csv", gene_rows,
          ["event_id", "event", "level", "pr_id", "pr_term", "uniprot", "gene",
           "status"])
    write("aop_mie_unmapped.csv", unmapped,
          ["event_id", "event", "level", "reason", "components"])
    print(f"\nevents with >=1 human gene: {len(event_genes)} of {len(molecular)} "
          f"molecular/cellular events")
    json.dump({str(k): sorted(v) for k, v in event_genes.items()},
              io.open(CACHE / "_event_genes.json", "w", encoding="utf-8"))


if __name__ == "__main__":
    main()
