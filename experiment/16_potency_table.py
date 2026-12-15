"""Per-compound view of the PubChem potency filter (same rule as 10_collect_profiles.py): per gene, min potency over assays;
<= 10 uM kept (tier 1), no potency value kept as tier 2, > 10 uM dropped.  Output: data/potency_filter_by_compound.csv"""
import json, re
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; C = ROOT / "cache" / "availability"
comp = pd.read_csv(ROOT / "data" / "compounds_final.csv"); gm = pd.read_csv(ROOT / "data" / "geneid_species_map.csv", dtype=str).fillna("")
print(gm.columns.tolist())
TAX = {"9606": "human", "10090": "mouse", "10116": "rat"}
col_g = [c for c in gm.columns if "gene" in c.lower() and "id" in c.lower()][0]; col_t = [c for c in gm.columns if "tax" in c.lower()][0]
info = {g: TAX[t] for g, t in zip(gm[col_g], gm[col_t]) if t in TAX}
rows = []
for r in comp.itertuples():
    f = C / f"pc_assay_{r.pubchem_cid}.json"; rec = dict(compound_id=r.compound_id, name=r.name, arm=r.arm, n_active_genes=0, kept_le10uM=0, kept_no_potency=0, dropped_gt10uM=0, min_potency_uM_median=np.nan, min_potency_uM_range="")
    if f.exists():
        tb = json.loads(f.read_text(encoding="utf-8")).get("Table")
        if tb:
            cols = tb["Columns"]["Column"]; gi, oi, vi = cols.index("Target GeneID"), cols.index("Activity Outcome"), cols.index("Activity Value [uM]")
            act, vals = Counter(), defaultdict(list)
            for row in tb["Row"]:
                c = row["Cell"]
                if c[oi] == "Active" and c[gi]:
                    try: v = float(c[vi])
                    except (ValueError, TypeError): v = None
                    for g in re.split(r"[;,|\s]+", str(c[gi])):
                        if g in info:
                            act[g] += 1
                            if v is not None: vals[g].append(v)
            mins = []
            for g in act:
                if vals[g]:
                    mn = min(vals[g]); mins.append(mn)
                    if mn > 10: rec["dropped_gt10uM"] += 1
                    else: rec["kept_le10uM"] += 1
                else: rec["kept_no_potency"] += 1
            rec["n_active_genes"] = len(act)
            if mins: rec["min_potency_uM_median"] = round(float(np.median(mins)), 3); rec["min_potency_uM_range"] = f"{min(mins):.3g} - {max(mins):.3g}"
    rows.append(rec)
T = pd.DataFrame(rows); T.to_csv(ROOT / "data" / "potency_filter_by_compound.csv", index=False)
pd.set_option("display.width", 250); print(T.to_string(index=False))
print(T[["n_active_genes", "kept_le10uM", "kept_no_potency", "dropped_gt10uM"]].sum())
