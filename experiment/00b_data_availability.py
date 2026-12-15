"""Rank every INCB compound with a PubChem CID by how much open, gene-level data exists.

Metrics (no judgement involved, all from public APIs):
  chembl_n_targets    distinct human ChEMBL targets with >=1 activity record
  chembl_n_activities activity records fetched (capped at --max-pages*1000)
  pubchem_n_genes     distinct target GeneIDs that PubChem BioAssay marks 'Active' for the CID
                      (assaysummary has no taxonomy column, so species is not filtered here)
Responses are cached in cache/ so re-runs are free.
CTD batch query is NOT used: it now sits behind a bot-check (altcha) that we do not bypass.
"""
import argparse, json, re, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd, requests

ap = argparse.ArgumentParser()
ap.add_argument("--xlsx", default=r"D:\data_minning\INCB_PubChem_대조표.xlsx")
ap.add_argument("--output", default="data/candidate_pool_availability.csv")
ap.add_argument("--cache", default="cache/availability")
ap.add_argument("--pool-csv", default=None, help="use this pool (cid,name,arm,inchikey[,atc]) instead of the INCB workbook")
ap.add_argument("--max-pages", type=int, default=5)
ap.add_argument("--workers", type=int, default=3)
a = ap.parse_args()
CACHE = Path(a.cache); CACHE.mkdir(parents=True, exist_ok=True)
HDR = {"User-Agent": "dm_final_project"}

def get_json(url, params=None, key=None, tries=3):
    f = CACHE / (key + ".json") if key else None
    if f and f.exists():
        return json.loads(f.read_text(encoding="utf-8"))
    for t in range(tries):
        try:
            r = requests.get(url, params=params, headers=HDR, timeout=90)
            if r.status_code == 404:
                out = {"_status": 404}
            elif r.status_code == 200:
                out = r.json()
            else:
                time.sleep(2 * (t + 1)); continue
            if f: f.write_text(json.dumps(out), encoding="utf-8")
            return out
        except Exception:
            time.sleep(2 * (t + 1))
    return {"_status": "error"}

def chembl(inchikey, cid):
    m = get_json("https://www.ebi.ac.uk/chembl/api/data/molecule.json",
                 {"molecule_structures__standard_inchi_key": inchikey}, f"chembl_mol_{cid}")
    mols = m.get("molecules") or []
    if not mols:
        return None, 0, 0
    chembl_id = mols[0]["molecule_chembl_id"]
    tg, n = set(), 0
    url, params = "https://www.ebi.ac.uk/chembl/api/data/activity.json", {"molecule_chembl_id": chembl_id, "limit": 1000}
    for p in range(a.max_pages):
        d = get_json(url, dict(params, offset=p * 1000), f"chembl_act_{cid}_{p}")
        acts = d.get("activities") or []
        for x in acts:
            n += 1
            if x.get("target_organism") == "Homo sapiens" and x.get("target_chembl_id"):
                tg.add(x["target_chembl_id"])
        if len(acts) < 1000: break
    return chembl_id, len(tg), n

def pubchem(cid):
    d = get_json(f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/assaysummary/JSON", None, f"pc_assay_{cid}")
    try:
        cols = d["Table"]["Columns"]["Column"]  # plain list of column names
        gi, oi = cols.index("Target GeneID"), cols.index("Activity Outcome")
    except Exception:
        return 0
    genes = set()
    for row in d["Table"]["Row"]:
        c = row["Cell"]
        if c[oi] == "Active" and c[gi] not in ("", None):
            genes.add(str(c[gi]))
    return len(genes)

def work(r):
    cid = int(r["cid"])
    cid_chembl = chembl(r["inchikey"], cid) if isinstance(r["inchikey"], str) else (None, 0, 0)
    return dict(cid=cid, chembl_id=cid_chembl[0], chembl_n_targets=cid_chembl[1], chembl_n_activities=cid_chembl[2], pubchem_n_genes=pubchem(cid))

if a.pool_csv:
    agg = pd.read_csv(a.pool_csv)
    for c in ("ids_code", "schedule"):
        if c not in agg: agg[c] = ""
    print(f"pool from {a.pool_csv}: {len(agg)} compounds")
else:
    frames = []
    for sheet, arm in [("Yellow List (마약)", "narcotic"), ("Green List (향정신)", "psychotropic")]:
        d = pd.read_excel(a.xlsx, sheet_name=sheet); d["arm"] = arm; frames.append(d)
    inc = pd.concat(frames, ignore_index=True)
    inc["cid"] = pd.to_numeric(inc["CID"], errors="coerce")
    pool = inc.dropna(subset=["cid"]).copy()
    pool["cid"] = pool["cid"].astype(int)
    agg = pool.groupby("cid").agg(name=("약물명(일반명/INN)", "first"), arm=("arm", lambda s: "+".join(dict.fromkeys(s))),
                                  ids_code=("IDS 코드", lambda s: "; ".join(dict.fromkeys(s))),
                                  schedule=("스케줄", lambda s: "; ".join(dict.fromkeys(s))),
                                  inchikey=("InChIKey", "first")).reset_index()
    print(f"INCB rows {len(inc)}, with CID {len(pool)}, unique CIDs {len(agg)}, no-CID rows {len(inc) - len(pool)}")
with ThreadPoolExecutor(a.workers) as ex:
    res = list(ex.map(work, [r for _, r in agg.iterrows()]))
out = agg.merge(pd.DataFrame(res), on="cid")
out.to_csv(a.output, index=False, encoding="utf-8-sig")
print("wrote", a.output, len(out))
