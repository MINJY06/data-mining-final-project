"""Final INCB compound selection (objective, rule-based).
 1. pool        : INCB Yellow+Green rows with a PubChem CID, de-duplicated by CID
 2. exclude     : mixtures / plant extracts (name contains CANNABIS, OPIUM, POPPY, COCA LEAF)
 3. clean       : strip INCB footnote digits from names (e.g. LEVORPHANOL2 -> LEVORPHANOL)
 4. eligible    : (PubChem gene counts = human genes only, species via NCBI Gene; see 00h)
 4. eligible    : max(chembl_n_targets, pubchem_n_genes) >= MIN_HIGH and min(...) >= MIN_LOW
                  (at least one DB is data-rich, the other is not empty)
 5. group       : average-linkage on Morgan(r=2, 2048) Tanimoto distance, cut at CUT
 6. select      : per group keep CAP compounds with highest availability score
                  score = mean percentile rank of the two availability metrics among eligible
Run with --sensitivity to compare other MIN/CUT settings against the base run.
"""
import argparse, re
from itertools import product
import numpy as np, pandas as pd
from rdkit import Chem, DataStructs
from rdkit.Chem import rdFingerprintGenerator
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import squareform

ap = argparse.ArgumentParser()
ap.add_argument("--input", default="data/pool_mechanism.csv")
ap.add_argument("--xlsx", default=r"D:\data_minning\INCB_PubChem_대조표.xlsx")
ap.add_argument("--min-high", type=int, default=10)
ap.add_argument("--min-low", type=int, default=5)
ap.add_argument("--cut", type=float, default=0.7)
ap.add_argument("--cap", type=int, default=2)
ap.add_argument("--avail", default="data/candidate_pool_availability.csv")
ap.add_argument("--gene-col", default="pubchem_n_genes_human", help="pubchem_n_genes_all reproduces the pre-species-filter run")
ap.add_argument("--output", default="data/compounds_incb_selected.csv")
ap.add_argument("--sensitivity", action="store_true")
a = ap.parse_args()

EXCL = re.compile(r"CANNABIS|OPIUM|POPPY|COCA LEAF", re.I)
base = pd.read_csv(a.input)
_gcols = ["pubchem_n_genes_all", "pubchem_n_genes_human", "pubchem_n_genes_mouse_rat", "pubchem_n_genes_hmr_orth"]
_av = pd.read_csv(a.avail)[["cid"] + _gcols]
base = base.drop(columns=[c for c in _gcols if c in base]).merge(_av, on="cid", how="left")
base["pubchem_n_genes"] = base[a.gene_col]
base["name_clean"] = base["name"].str.replace(r"(?<=[A-Za-z\)])\d+$", "", regex=True).str.strip()
base["excluded_mixture"] = base["name"].str.contains(EXCL)
smi = {}
for sh in ["Yellow List (마약)", "Green List (향정신)"]:
    x = pd.read_excel(a.xlsx, sheet_name=sh)
    smi.update(dict(zip(pd.to_numeric(x["CID"], errors="coerce"), x["SMILES (Isomeric)"])))
gen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)

def select(hi, lo, cut, cap):
    mx = base[["chembl_n_targets", "pubchem_n_genes"]].max(axis=1)
    mn = base[["chembl_n_targets", "pubchem_n_genes"]].min(axis=1)
    d = base[~base.excluded_mixture & (mx >= hi) & (mn >= lo)].copy().reset_index(drop=True)
    d["score"] = (d.chembl_n_targets.rank(pct=True) + d.pubchem_n_genes.rank(pct=True)) / 2
    fps = [gen.GetFingerprint(Chem.MolFromSmiles(smi[c])) for c in d.cid]
    D = np.array([1 - np.array(DataStructs.BulkTanimotoSimilarity(f, fps)) for f in fps])
    D = (D + D.T) / 2; np.fill_diagonal(D, 0)
    d["group"] = fcluster(linkage(squareform(D, checks=False), "average"), cut, "distance")
    d["rank_in_group"] = d.groupby("group").score.rank(ascending=False, method="first")
    d["selected"] = d.rank_in_group <= cap
    return d

d = select(a.min_high, a.min_low, a.cut, a.cap)
sel = d[d.selected].sort_values(["group", "rank_in_group"])
sel["group_size"] = sel.group.map(d.group.value_counts())
cols = ["cid", "name_clean", "arm", "ids_code", "schedule", "atc", "group", "group_size", "rank_in_group", "chembl_n_targets", "pubchem_n_genes", "score"]
sel[cols].to_csv(a.output, index=False, encoding="utf-8-sig")
d.to_csv(a.output.replace(".csv", "_all_eligible.csv"), index=False, encoding="utf-8-sig")
print(f"BASE high={a.min_high} low={a.min_low} cut={a.cut} cap={a.cap}: eligible {len(d)}, groups {d.group.nunique()}, selected {len(sel)} "
      f"(narcotic {int((sel.arm=='narcotic').sum())}, psychotropic {int((sel.arm=='psychotropic').sum())})")
print(sel[["name_clean", "arm", "ids_code", "group", "group_size"]].to_string(index=False))
if a.sensitivity:
    b = set(sel.cid); print("\nSENSITIVITY (vs base):")
    for (h, l), c in product([(10, 5), (10, 10), (15, 5), (10, 3)], [0.6, 0.7, 0.8]):
        s = select(h, l, c, a.cap); t = set(s[s.selected].cid)
        print(f"high={h:>2} low={l:>2} cut={c}: eligible {len(s):>3} groups {s.group.nunique():>2} selected {len(t):>2} | shared with base {len(b & t):>2} | jaccard {len(b & t)/len(b | t):.2f}")
