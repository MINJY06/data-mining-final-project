"""AOP-Wiki coverage check for the 49 study compounds.

Question
--------
Our pair score only counts shared target genes / pathways / enzymes.
It therefore cannot see "pharmacodynamic overlap" interactions, where two
compounds hit *different* receptors but produce the *same* organism-level
outcome (e.g. opioid + benzodiazepine -> respiratory depression).

An Adverse Outcome Pathway (AOP) encodes exactly the missing link:
    molecular initiating event (MIE) -> key events (KE) -> adverse outcome (AO)
If two compounds are registered as stressors of AOPs that share a KE or AO,
that is evidence for effect-level convergence without gene overlap.

This script answers the *prerequisite* question only:
    how many of our 49 compounds appear in AOP-Wiki at all?

Data source
-----------
AOP-Wiki public JSON API (https://aopwiki.org), read page by page.
No bulk file is downloaded; every response is cached under cache/aopwiki/.

Outputs
-------
data/aop_stressor_matches.csv   one row per (compound, matched stressor)
data/aop_compound_coverage.csv  one row per compound (found / not found)
data/aop_compound_aops.csv      one row per (compound, AOP) when stressors hit
"""

import csv
import io
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CACHE = ROOT / "cache" / "aopwiki"
CACHE.mkdir(parents=True, exist_ok=True)

API = "https://aopwiki.org"
UA = "dm_final_project"
PAUSE = 0.4

# Alternative names under which a compound may be registered as a stressor.
ALIASES = {
    "2c-b": ["4-bromo-2,5-dimethoxyphenethylamine", "2,5-dimethoxy-4-bromophenethylamine"],
    "ghb": ["gamma-hydroxybutyric acid", "4-hydroxybutanoic acid", "sodium oxybate",
            "gamma-hydroxybutyrate", "oxybate"],
    "lsd (lysergide)": ["lsd", "lysergide", "lysergic acid diethylamide"],
    "mda (tenamfetamine)": ["mda", "tenamfetamine", "3,4-methylenedioxyamphetamine"],
    "mdma": ["3,4-methylenedioxymethamphetamine", "ecstasy",
             "n-methyl-3,4-methylenedioxyamphetamine"],
    "dmt": ["n,n-dimethyltryptamine", "dimethyltryptamine"],
    "pma": ["4-methoxyamphetamine", "para-methoxyamphetamine"],
    "pethidine": ["meperidine"],
    "phencyclidine": ["pcp"],
    "dextropropoxyphene": ["propoxyphene"],
    "nordazepam": ["desmethyldiazepam", "nordiazepam"],
    "deltamethrin": ["decamethrin"],
    "piperonyl butoxide": ["pbo"],
    "amphetamine": ["d-amphetamine", "dextroamphetamine"],
}


def norm(s):
    """Lowercase, drop everything that is not a letter or digit."""
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def fetch(path, cache_name):
    """GET a JSON path, caching the raw body on disk."""
    cf = CACHE / cache_name
    if cf.exists():
        return json.loads(cf.read_text(encoding="utf-8"))
    req = urllib.request.Request(API + path, headers={"User-Agent": UA,
                                                      "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read().decode("utf-8")
    cf.write_text(body, encoding="utf-8")
    time.sleep(PAUSE)
    return json.loads(body)


def all_stressors():
    """Walk the paginated stressor index."""
    out, page = [], 1
    while True:
        chunk = fetch(f"/stressors.json?page={page}", f"stressors_p{page}.json")
        if not chunk:
            break
        out.extend(chunk)
        page += 1
        if page > 200:
            break
    return out


def main():
    compounds = list(csv.DictReader(io.open(DATA / "compounds_final.csv",
                                            encoding="utf-8-sig")))
    stressors = all_stressors()
    print(f"AOP-Wiki stressors indexed: {len(stressors)}")

    # name -> list of stressor records, built from the stressor name and from
    # every chemical record attached to it (user term and preferred name).
    index = {}
    for s in stressors:
        keys = {norm(s.get("name"))}
        for c in s.get("chemicals") or []:
            keys.add(norm(c.get("user_term")))
            keys.add(norm(c.get("preferred_name")))
        for k in keys:
            if k:
                index.setdefault(k, []).append(s)

    match_rows, cover_rows = [], []
    for comp in compounds:
        name = comp["name"]
        wanted = [name] + ALIASES.get(name.lower(), [])
        hits, seen = [], set()
        for w in wanted:
            for s in index.get(norm(w), []):
                if s["id"] not in seen:
                    seen.add(s["id"])
                    hits.append((w, s))
        for matched_on, s in hits:
            cas = "; ".join(c.get("casrn") or "" for c in (s.get("chemicals") or []))
            dtx = "; ".join(c.get("dtxid") or "" for c in (s.get("chemicals") or []))
            match_rows.append({
                "compound_id": comp["compound_id"], "compound": name,
                "matched_on": matched_on, "stressor_id": s["id"],
                "stressor_name": (s.get("name") or "").strip(),
                "casrn": cas, "dtxid": dtx,
            })
        cover_rows.append({
            "compound_id": comp["compound_id"], "compound": name,
            "arm": comp["arm"], "n_stressors": len(hits),
            "in_aopwiki": "yes" if hits else "no",
            "stressor_ids": "; ".join(str(s["id"]) for _, s in hits),
        })

    # The /stressors/<id>.json detail endpoint returns HTTP 500, so the link
    # is built the other way round: walk every AOP and read its aop_stressors.
    want_sid = {m["stressor_id"]: m for m in match_rows}
    aop_ids, page = [], 1
    while True:
        idx = fetch(f"/aops.json?page={page}", f"aops_p{page}.json")
        chunk = idx.get("aops") or []
        if not chunk:
            break
        aop_ids.extend(a["id"] for a in chunk)
        page += 1
        if page > 400:
            break
    print(f"AOPs indexed: {len(aop_ids)}")

    aop_rows, event_rows = [], []
    for i, aid in enumerate(aop_ids, 1):
        if i % 100 == 0:
            print(f"  ...AOP {i}/{len(aop_ids)}")
        try:
            det = fetch(f"/aops/{aid}.json", f"aop_{aid}.json")
        except Exception as exc:                      # noqa: BLE001
            print(f"  aop {aid}: {exc}", file=sys.stderr)
            continue
        sids = [s.get("stressor_id") or s.get("id")
                for s in (det.get("aop_stressors") or [])]
        for sid in sids:
            m = want_sid.get(sid)
            if not m:
                continue
            aop_rows.append({
                "compound_id": m["compound_id"], "compound": m["compound"],
                "stressor_id": sid, "stressor_name": m["stressor_name"],
                "aop_id": aid, "aop_title": det.get("title"),
                "aop_url": f"{API}/aops/{aid}",
            })
            for key, kind in (("aop_mies", "MIE"), ("aop_kes", "KE"),
                              ("aop_aos", "AO")):
                for ev in det.get(key) or []:
                    event_rows.append({
                        "compound_id": m["compound_id"], "compound": m["compound"],
                        "aop_id": aid, "event_type": kind,
                        "event_id": ev.get("event_id"), "event": ev.get("event"),
                    })

    with io.open(DATA / "aop_compound_events.csv", "w", encoding="utf-8",
                 newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["compound_id", "compound", "aop_id",
                                           "event_type", "event_id", "event"])
        w.writeheader()
        w.writerows(event_rows)
    print(f"wrote aop_compound_events.csv: {len(event_rows)} rows")

    def write(fn, rows, cols):
        with io.open(DATA / fn, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
        print(f"wrote {fn}: {len(rows)} rows")

    write("aop_stressor_matches.csv", match_rows,
          ["compound_id", "compound", "matched_on", "stressor_id",
           "stressor_name", "casrn", "dtxid"])
    write("aop_compound_coverage.csv", cover_rows,
          ["compound_id", "compound", "arm", "in_aopwiki", "n_stressors",
           "stressor_ids"])
    write("aop_compound_aops.csv", aop_rows,
          ["compound_id", "compound", "stressor_id", "stressor_name",
           "aop_id", "aop_title", "aop_url"])

    found = [r for r in cover_rows if r["in_aopwiki"] == "yes"]
    print(f"\ncompounds in AOP-Wiki: {len(found)} / {len(cover_rows)}")
    for r in found:
        print(f"  {r['compound']:<22} {r['arm']:<12} stressors={r['n_stressors']}")
    by_arm = {}
    for r in cover_rows:
        a = by_arm.setdefault(r["arm"], [0, 0])
        a[1] += 1
        if r["in_aopwiki"] == "yes":
            a[0] += 1
    print("\nby arm:")
    for arm, (f, t) in sorted(by_arm.items()):
        print(f"  {arm:<14} {f}/{t}")


if __name__ == "__main__":
    main()
