"""Pathway layer: STRING functional enrichment of each compound's human gene set.
Categories KEGG, RCTM (Reactome), WikiPathways; FDR <= --fdr and >= --min-genes genes from the compound's set.
Output rows follow the profiles.csv schema (entity_type 'pathway', evidence tier 2 = derived from curated annotation by enrichment).
Background = whole genome (STRING default); the enrichment is therefore generous for pharmacologically biased gene sets,
so pathways are compared with IDF weighting and a hub-excluded run in 03_score_pairs.py.
"""
import argparse, datetime as dt, json, time
from pathlib import Path
import pandas as pd, requests
from common import log_provenance

ap = argparse.ArgumentParser()
ap.add_argument("--profiles", default="data/profiles.csv")
ap.add_argument("--output", default="data/profiles_pathways.csv")
ap.add_argument("--cache", default="cache/string_enrichment")
ap.add_argument("--fdr", type=float, default=0.05)
ap.add_argument("--min-genes", type=int, default=2)
ap.add_argument("--min-set", type=int, default=3, help="skip compounds with fewer human genes")
a = ap.parse_args()
C = Path(a.cache); C.mkdir(parents=True, exist_ok=True)
CATS = {"KEGG": "KEGG", "RCTM": "Reactome", "WikiPathways": "WikiPathways"}
p = pd.read_csv(a.profiles)
p = p[p.species == "Homo sapiens"]
rows, skipped = [], []
for cid, g in p.groupby("compound_id"):
    genes = sorted(g.entity_symbol.dropna().str.upper().unique())
    if len(genes) < a.min_set: skipped.append((cid, len(genes))); continue
    f = C / f"{cid}.json"
    if f.exists(): js = json.loads(f.read_text(encoding="utf-8"))
    else:
        for t in range(3):
            try:
                r = requests.post("https://string-db.org/api/json/enrichment", data={"identifiers": "\r".join(genes), "species": 9606, "caller_identity": "dm_final_project"},
                                  headers={"User-Agent": "dm_final_project"}, timeout=90)
                js = r.json(); break
            except Exception: time.sleep(3 * (t + 1)); js = None
        if js is None: raise SystemExit(f"STRING enrichment failed for {cid}")
        f.write_text(json.dumps(js), encoding="utf-8"); time.sleep(1.0)
    date = dt.date.fromtimestamp(f.stat().st_mtime).isoformat()
    for x in js if isinstance(js, list) else []:
        if x.get("category") in CATS and x["fdr"] <= a.fdr and x["number_of_genes"] >= a.min_genes:
            rows.append(dict(compound_id=cid, entity_type="pathway", entity_id=x["term"], entity_symbol=x["description"], relation="gene_set_enriched_in",
                             source_db="STRING enrichment (%s)" % CATS[x["category"]], evidence_type="enrichment FDR=%.2g, %d of %d genes" % (x["fdr"], x["number_of_genes"], len(genes)),
                             evidence_tier=2, species="Homo sapiens", value=x["fdr"], retrieval_date=date))
out = pd.DataFrame(rows)
out.to_csv(a.output, index=False, encoding="utf-8-sig")
log_provenance("11_collect_pathways.py", "STRING enrichment API", f"KEGG/Reactome/WikiPathways FDR<={a.fdr}", len(out), a.output)
print("pathway rows", len(out), "| compounds with >=1 pathway", out.compound_id.nunique(), "| skipped (too few human genes):", skipped)
print(out.groupby("compound_id").entity_id.nunique().describe().round(1).to_string())
