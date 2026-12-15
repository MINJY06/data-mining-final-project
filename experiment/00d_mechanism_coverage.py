"""For each pool compound, fetch ChEMBL mechanism-of-action records and ATC codes; report fill rate."""
import argparse, json, time
from pathlib import Path
import pandas as pd, requests
ap = argparse.ArgumentParser()
ap.add_argument("--input", default="data/candidate_pool_availability.csv")
ap.add_argument("--output", default="data/pool_mechanism.csv")
ap.add_argument("--cache", default="cache/availability")
a = ap.parse_args()
C = Path(a.cache)
H = {"User-Agent": "dm_final_project"}
def get(url, params, key):
    f = C / f"{key}.json"
    if f.exists(): return json.loads(f.read_text(encoding="utf-8"))
    for t in range(3):
        try:
            r = requests.get(url, params=params, headers=H, timeout=60)
            if r.status_code == 200:
                o = r.json(); f.write_text(json.dumps(o), encoding="utf-8"); return o
            if r.status_code == 404: return {}
        except Exception: pass
        time.sleep(2 * (t + 1))
    return {}
d = pd.read_csv(a.input)
rows = []
for _, r in d.iterrows():
    mech, atc, actions = [], [], []
    if isinstance(r.chembl_id, str):
        m = get("https://www.ebi.ac.uk/chembl/api/data/mechanism.json", {"molecule_chembl_id": r.chembl_id, "limit": 50}, f"chembl_mech_{r.cid}")
        for x in m.get("mechanisms", []):
            mech.append(x.get("mechanism_of_action")); actions.append(x.get("action_type"))
        mo = get(f"https://www.ebi.ac.uk/chembl/api/data/molecule/{r.chembl_id}.json", None, f"chembl_molrec_{r.cid}")
        atc = mo.get("atc_classifications") or []
    rows.append(dict(cid=r.cid, mechanisms="; ".join(dict.fromkeys(filter(None, mech))), action_types="; ".join(dict.fromkeys(filter(None, actions))), atc="; ".join(atc)))
out = d.merge(pd.DataFrame(rows), on="cid")
out["has_mech"] = out.mechanisms.fillna("") != ""
out["has_atc"] = out.atc.fillna("") != ""
out.to_csv(a.output, index=False, encoding="utf-8-sig")
print("pool", len(out), "| with ChEMBL id", out.chembl_id.notna().sum(), "| mechanism", out.has_mech.sum(), "| ATC", out.has_atc.sum(), "| either", (out.has_mech | out.has_atc).sum())
