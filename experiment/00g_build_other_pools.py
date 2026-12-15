"""Build candidate pools for the two non-INCB arms.
 psychiatric : every single-ingredient WHO-ATC code under N05A (antipsychotics) and N06A (antidepressants),
               names from ChEMBL atc_class, resolved to PubChem CID by name
 pesticide   : the pyrethroid / synergist ingredients already in data/compounds.csv (course midterm list)
Output: data/pool_other_arms.csv (cid,name,arm,atc,inchikey,smiles,resolve_status)
"""
import argparse, json, time
from pathlib import Path
import pandas as pd, requests
ap = argparse.ArgumentParser()
ap.add_argument("--compounds", default="data/compounds.csv")
ap.add_argument("--output", default="data/pool_other_arms.csv")
ap.add_argument("--cache", default="cache/pools")
ap.add_argument("--atc", default="N05A,N06A")
a = ap.parse_args()
C = Path(a.cache); C.mkdir(parents=True, exist_ok=True)
H = {"User-Agent": "dm_final_project"}

def get(url, params, key):
    f = C / f"{key}.json"
    if f.exists(): return json.loads(f.read_text(encoding="utf-8"))
    for t in range(3):
        try:
            r = requests.get(url, params=params, headers=H, timeout=60)
            if r.status_code in (200, 404):
                o = r.json() if r.status_code == 200 else {}
                f.write_text(json.dumps(o), encoding="utf-8"); time.sleep(0.25); return o
        except Exception: pass
        time.sleep(2 * (t + 1))
    return {}

rows = []
for code in a.atc.split(","):
    off, names = 0, []
    while True:
        o = get("https://www.ebi.ac.uk/chembl/api/data/atc_class.json", {"level3": code, "limit": 1000, "offset": off}, f"atc_{code}_{off}")
        x = o.get("atc", [])
        names += [(r["level5"], r["who_name"]) for r in x]
        if len(x) < 1000: break
        off += 1000
    print(code, len(names), "ATC level-5 entries")
    for l5, nm in names:
        o = get(f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{requests.utils.quote(nm, safe='')}/property/InChIKey,SMILES/JSON", None, f"pc_name_{l5}")
        p = (o.get("PropertyTable", {}).get("Properties") or [{}])[0]
        cid = p.get("CID")
        rows.append(dict(cid=cid, name=nm, arm="psychiatric", atc=l5, inchikey=p.get("InChIKey"),
                         smiles=p.get("SMILES") or p.get("ConnectivitySMILES"), resolve_status="ok" if cid else "unresolved"))
comp = pd.read_csv(a.compounds, dtype=str)
for _, r in comp[comp.arm == "pesticide"].iterrows():
    o = get(f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{r.pubchem_cid}/property/InChIKey,SMILES/JSON", None, f"pc_cid_{r.pubchem_cid}")
    p = (o.get("PropertyTable", {}).get("Properties") or [{}])[0]
    rows.append(dict(cid=int(r.pubchem_cid), name=r["name"], arm="pesticide", atc="", inchikey=p.get("InChIKey"),
                     smiles=p.get("SMILES") or p.get("ConnectivitySMILES"), resolve_status="ok"))
out = pd.DataFrame(rows)
print(out.groupby("arm").resolve_status.value_counts().to_string())
out = out[out.resolve_status == "ok"].copy()
out["cid"] = out.cid.astype(int)
out = out.drop_duplicates("cid")
out.to_csv(a.output, index=False, encoding="utf-8-sig")
print("wrote", a.output, len(out), out.arm.value_counts().to_dict())
