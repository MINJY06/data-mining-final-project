"""Objective compound selection from data/candidate_pool_availability.csv.
Rule: eligible = chembl_n_targets >= MIN and pubchem_n_genes >= MIN;
score = mean of the two percentile ranks among eligible; take top-N per arm (INCB arm quotas).
"""
import argparse
import pandas as pd
ap = argparse.ArgumentParser()
ap.add_argument("--input", default="data/candidate_pool_availability.csv")
ap.add_argument("--min", type=int, default=10)
ap.add_argument("--n-narcotic", type=int, default=7)
ap.add_argument("--n-psychotropic", type=int, default=11)
ap.add_argument("--output", default="data/compounds_by_availability.csv")
a = ap.parse_args()
d = pd.read_csv(a.input)
d["eligible"] = (d.chembl_n_targets >= a.min) & (d.pubchem_n_genes >= a.min)
e = d[d.eligible].copy()
e["score"] = (e.chembl_n_targets.rank(pct=True) + e.pubchem_n_genes.rank(pct=True)) / 2
e = e.sort_values("score", ascending=False)
picks = pd.concat([e[e.arm == "narcotic"].head(a.n_narcotic), e[e.arm == "psychotropic"].head(a.n_psychotropic)])
d = d.merge(e[["cid", "score"]], on="cid", how="left")
d["selected"] = d.cid.isin(picks.cid)
d.sort_values(["selected", "score"], ascending=False).to_csv(a.output, index=False, encoding="utf-8-sig")
print(f"eligible {len(e)} (narcotic {sum(e.arm=='narcotic')}, psychotropic {sum(e.arm=='psychotropic')}); selected {len(picks)}")
