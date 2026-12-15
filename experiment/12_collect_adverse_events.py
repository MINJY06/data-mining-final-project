"""Adverse-event layer from openFDA FAERS (public, no key). Exploratory: tested before being added to the score.
For each compound with a drug name known to FAERS: top reaction terms (MedDRA preferred terms) enriched >= --min-ratio fold versus
the share of the same term among ALL reports (a proportional-reporting-ratio-like disproportionality, background = whole database;
terms outside the background top-500 get the 500th term's share, which makes the ratio conservative).
CAVEATS (must appear in the report): FAERS is spontaneous reporting; many reports list several drugs, so co-reported pairs look similar
for reporting reasons alone (confounds validation on known interacting pairs); openFDA cannot restrict a term to one drug within a report.
Output follows profiles.csv schema with entity_type 'phenotype' (evidence tier 2).
"""
import argparse, datetime as dt, json, time
from pathlib import Path
import pandas as pd, requests
from common import log_provenance

ap = argparse.ArgumentParser()
ap.add_argument("--compounds", default="data/compounds_final.csv")
ap.add_argument("--output", default="data/profiles_adverse.csv")
ap.add_argument("--cache", default="cache/openfda")
ap.add_argument("--min-count", type=int, default=30)
ap.add_argument("--min-ratio", type=float, default=2.0)
ap.add_argument("--min-reports", type=int, default=500)
ap.add_argument("--suspect-only", action="store_true", help="restrict to reports where a drug is the primary suspect (drugcharacterization=1)")
a = ap.parse_args()
C = Path(a.cache); C.mkdir(parents=True, exist_ok=True)
ALIAS = {"dextropropoxyphene": "propoxyphene", "pethidine": "meperidine", "ghb": "sodium oxybate", "mda (tenamfetamine)": None,
         "lsd (lysergide)": None, "mdma": None, "2c-b": None, "dmt": None, "psilocin": None, "mescaline": None, "pma": None,
         "phencyclidine": None, "nordazepam": None, "amineptine": None, "mianserin": None, "sulpiride": None}
BASE = "https://api.fda.gov/drug/event.json"

def api(params, key):
    f = C / f"{key}.json"
    if f.exists(): return json.loads(f.read_text(encoding="utf-8"))
    for t in range(4):
        r = requests.get(BASE, params=params, headers={"User-Agent": "dm_final_project"}, timeout=90)
        if r.status_code == 200: js = r.json(); break
        if r.status_code == 404: js = {"results": [], "meta": {"results": {"total": 0}}}; break
        time.sleep(5 * (t + 1)); js = None
    if js is None: raise SystemExit(f"openFDA failed {params} {r.status_code}")
    f.write_text(json.dumps(js), encoding="utf-8"); time.sleep(0.5); return js

bg_total = api({"limit": 1}, "bg_total")["meta"]["results"]["total"]
bg = api({"count": "patient.reaction.reactionmeddrapt.exact", "limit": 500}, "bg_terms")["results"]
bg_share = {x["term"]: x["count"] / bg_total for x in bg}
floor = min(bg_share.values())
comp = pd.read_csv(a.compounds); rows, report = [], []
for _, r in comp.iterrows():
    nm = r["name"].lower(); q = ALIAS.get(nm, nm)
    if not q or r.arm == "pesticide": report.append((r.compound_id, r["name"], "no FAERS name / not a drug", 0)); continue
    s = f'patient.drug.openfda.generic_name:"{q}"' + (' AND patient.drug.drugcharacterization:1' if a.suspect_only else "")
    tot = api({"search": s, "limit": 1}, f"{r.compound_id}_total")["meta"]["results"]["total"]
    if tot < a.min_reports: report.append((r.compound_id, r["name"], "too few reports", tot)); continue
    res = api({"search": s, "count": "patient.reaction.reactionmeddrapt.exact", "limit": 500}, f"{r.compound_id}_terms")["results"]
    n = 0
    for x in res:
        share = x["count"] / tot; ratio = share / bg_share.get(x["term"], floor)
        if x["count"] >= a.min_count and ratio >= a.min_ratio:
            n += 1
            rows.append(dict(compound_id=r.compound_id, entity_type="phenotype", entity_id=x["term"].upper(), entity_symbol=x["term"], relation="reported_adverse_event",
                             source_db="openFDA FAERS", evidence_type="%d of %d reports; %.1f-fold vs background" % (x["count"], tot, ratio), evidence_tier=2,
                             species="Homo sapiens", value=round(ratio, 2), retrieval_date=dt.date.today().isoformat()))
    report.append((r.compound_id, r["name"], f"{n} enriched terms", tot))
out = pd.DataFrame(rows); out.to_csv(a.output, index=False, encoding="utf-8-sig")
log_provenance("12_collect_adverse_events.py", "openFDA drug/event", f"count>={a.min_count}, ratio>={a.min_ratio}, suspect_only={a.suspect_only}", len(out), a.output)
print("compounds with AE profile:", out.compound_id.nunique(), "of", len(comp), "| rows", len(out))
print(pd.DataFrame(report, columns=["id", "name", "status", "reports"]).to_string(index=False))
