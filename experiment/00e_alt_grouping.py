"""Alternative grouping of the data-rich pool: (a) structure (Morgan/Tanimoto), (b) ChEMBL human-target-set Jaccard.
Average-linkage clustering, cut at a distance threshold. Exploratory only."""
import argparse, json
from pathlib import Path
import numpy as np, pandas as pd
from rdkit import Chem, DataStructs
from rdkit.Chem import rdFingerprintGenerator
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import squareform
ap = argparse.ArgumentParser()
ap.add_argument("--input", default="data/pool_mechanism.csv")
ap.add_argument("--xlsx", default=r"D:\data_minning\INCB_PubChem_대조표.xlsx")
ap.add_argument("--min", type=int, default=10)
ap.add_argument("--cut-struct", type=float, default=0.7)
ap.add_argument("--cut-target", type=float, default=0.7)
ap.add_argument("--output", default="data/pool_groupings.csv")
a = ap.parse_args()
d = pd.read_csv(a.input)
d = d[(d.chembl_n_targets >= a.min) & (d.pubchem_n_genes >= a.min)].reset_index(drop=True)
smi = {}
for sh in ["Yellow List (마약)", "Green List (향정신)"]:
    x = pd.read_excel(a.xlsx, sheet_name=sh)
    smi.update(dict(zip(pd.to_numeric(x["CID"], errors="coerce"), x["SMILES (Isomeric)"])))
gen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
fps = [gen.GetFingerprint(Chem.MolFromSmiles(smi[c])) for c in d.cid]
n = len(d)
S = np.zeros((n, n))
for i in range(n):
    S[i] = DataStructs.BulkTanimotoSimilarity(fps[i], fps)
Dstruct = 1 - S
tsets = []
for c in d.cid:
    t = set()
    for p in range(5):
        f = Path(f"cache/availability/chembl_act_{c}_{p}.json")
        if not f.exists(): break
        for x in json.loads(f.read_text(encoding="utf-8")).get("activities", []):
            if x.get("target_organism") == "Homo sapiens" and x.get("target_chembl_id"): t.add(x["target_chembl_id"])
    tsets.append(t)
Dt = np.array([[1 - len(a_ & b_) / max(1, len(a_ | b_)) for b_ in tsets] for a_ in tsets])
def cl(D, cut):
    return fcluster(linkage(squareform(D, checks=False), "average"), cut, "distance")
d["struct_group"] = cl(Dstruct, a.cut_struct)
d["target_group"] = cl(Dt, a.cut_target)
d["atc4"] = d.atc.fillna("").str.split("; ").str[0].str[:5]
d[["cid", "name", "arm", "atc4", "struct_group", "target_group", "chembl_n_targets", "pubchem_n_genes"]].to_csv(a.output, index=False, encoding="utf-8-sig")
for col in ["struct_group", "target_group"]:
    print(f"\n== {col}: {d[col].nunique()} groups for {n} compounds")
    for g, s in d.groupby(col): print(f"  {g}: " + ", ".join(s.name.str.split(",").str[0].str.slice(0, 16)))
