"""Select the psychiatric (WHO ATC N05A/N06A) and pesticide arms.
psychiatric: eligible = max(ChEMBL targets, PubChem human+mouse+rat genes) >= 10 and min >= 5;
             structure groups (Morgan r=2, Tanimoto, average linkage, cut --cut, default 0.8), keep the best 1 per group
             by mean percentile availability score, then the top --n-psych overall.
pesticide  : eligible = PubChem human+mouse+rat genes >= 10 (ChEMBL does not cover these substances; documented exception); all kept.
"""
import argparse
import numpy as np, pandas as pd
from rdkit import Chem, DataStructs
from rdkit.Chem import rdFingerprintGenerator
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import squareform
ap = argparse.ArgumentParser()
ap.add_argument("--input", default="data/pool_other_arms_availability.csv")
ap.add_argument("--gene-col", default="pubchem_n_genes_hmr_orth")
ap.add_argument("--cut", type=float, default=0.8)
ap.add_argument("--cap", type=int, default=1)
ap.add_argument("--n-psych", type=int, default=12)
ap.add_argument("--pesticide-min", type=int, default=10)
ap.add_argument("--output", default="data/compounds_other_arms_selected.csv")
a = ap.parse_args()
d = pd.read_csv(a.input); d["genes"] = d[a.gene_col]
mx = d[["chembl_n_targets", "genes"]].max(axis=1); mn = d[["chembl_n_targets", "genes"]].min(axis=1)

p = d[(d.arm == "psychiatric") & (mx >= 10) & (mn >= 5)].reset_index(drop=True)
p["score"] = (p.chembl_n_targets.rank(pct=True) + p.genes.rank(pct=True)) / 2
gen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
fps = [gen.GetFingerprint(Chem.MolFromSmiles(s)) for s in p.smiles]
D = np.array([1 - np.array(DataStructs.BulkTanimotoSimilarity(f, fps)) for f in fps]); D = (D + D.T) / 2; np.fill_diagonal(D, 0)
p["group"] = fcluster(linkage(squareform(D, checks=False), "average"), a.cut, "distance")
p["rank_in_group"] = p.groupby("group").score.rank(ascending=False, method="first")
cand = p[p.rank_in_group <= a.cap].sort_values("score", ascending=False)
psy = cand.head(a.n_psych).copy(); psy["selection_rule"] = f"ATC N05A/N06A; max>=10&min>=5; structure cut {a.cut}, cap {a.cap}; top {a.n_psych} by availability"
pes = d[(d.arm == "pesticide") & (d.genes >= a.pesticide_min)].copy(); pes["score"] = np.nan; pes["group"] = np.nan; pes["rank_in_group"] = np.nan
pes["selection_rule"] = f"course pesticide list; PubChem human+rodent genes >= {a.pesticide_min} (ChEMBL not applicable)"
out = pd.concat([psy, pes])[["cid", "name", "arm", "atc", "chembl_n_targets", "genes", "group", "score", "selection_rule"]]
out = out.rename(columns={"genes": "n_genes_hmr"})
out.to_csv(a.output, index=False, encoding="utf-8-sig")
p.to_csv(a.output.replace(".csv", "_psych_eligible.csv"), index=False, encoding="utf-8-sig")
print(f"psychiatric eligible {len(p)}, groups {p.group.nunique()}, 1-per-group {len(cand)}, selected {len(psy)}; pesticide selected {len(pes)}")
print("\nclass balance of all 1-per-group candidates (ATC level3):", cand.atc.str[:4].value_counts().to_dict())
print("class balance of selected top", a.n_psych, ":", psy.atc.str[:4].value_counts().to_dict())
print(psy[["name", "atc", "chembl_n_targets", "genes", "score"]].round(2).to_string(index=False))
print("\nnext in line (not selected):", cand.iloc[a.n_psych:a.n_psych + 9].name.tolist())
