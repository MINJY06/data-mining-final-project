"""Step 17. ClinPGx (formerly PharmGKB) API: pharmacogenomic (individual-difference) evidence and drug-metabolising enzymes per compound.
Reads  : data/compounds_final.csv
Calls  : https://api.clinpgx.org/v1  (public, read-only; <= 2 requests/s as requested by ClinPGx; generic client id)
  data/chemical?name=...            resolve compound -> ClinPGx accession (PA id)
  data/clinicalAnnotation?relatedChemicals.accessionId=...&view=base   gene-variant -> drug response (level of evidence 1A..4)
  data/guidelineAnnotation?relatedChemicals.accessionId=...&view=base  CPIC / DPWG dosing guidelines (+ genes)
  data/label?relatedChemicals.accessionId=...&view=base                drug-label PGx annotations (+ prescribing genes)
Writes : data/pgx_annotations.csv (one row per compound x gene x evidence record), cache/clinpgx/*.json, data/provenance_log.csv row
Usage  : python experiment/17_collect_clinpgx.py
"""
import json, re, time, datetime as dt
from pathlib import Path
import pandas as pd, requests
from common import log_provenance

B = "https://api.clinpgx.org/v1"; ROOT = Path(__file__).resolve().parents[1]; CACHE = ROOT / "cache" / "clinpgx"; CACHE.mkdir(parents=True, exist_ok=True)
S = requests.Session(); S.headers["User-Agent"] = "dm_final_project"
ALIASES = {"lsd (lysergide)": ["lysergic acid diethylamide", "lysergide", "LSD"], "mda (tenamfetamine)": ["tenamfetamine", "3,4-methylenedioxyamphetamine", "MDA"],
           "mdma": ["N-methyl-3,4-methylenedioxyamphetamine", "3,4-methylenedioxymethamphetamine", "MDMA"], "ghb": ["gamma-hydroxybutyric acid", "sodium oxybate", "GHB"],
           "dmt": ["N,N-dimethyltryptamine", "dimethyltryptamine"], "pma": ["4-methoxyamphetamine", "paramethoxyamphetamine"], "2c-b": ["4-bromo-2,5-dimethoxyphenethylamine"],
           "dextropropoxyphene": ["propoxyphene", "dextropropoxyphene"], "pethidine": ["meperidine", "pethidine"], "amphetamine": ["amphetamine", "dextroamphetamine"],
           "phencyclidine": ["phencyclidine", "PCP"], "tenamfetamine": ["tenamfetamine"]}

def get(path, cache_name):
    f = CACHE / cache_name
    if f.exists(): return json.loads(f.read_text(encoding="utf-8"))
    for attempt in range(3):
        r = S.get(f"{B}/{path}", timeout=90); time.sleep(0.6)
        if r.status_code == 200: f.write_text(r.text, encoding="utf-8"); return r.json()
        if r.status_code == 404: return {"data": []}
        time.sleep(3)
    print("  failed", path, r.status_code); return {"data": []}

def resolve(name):
    cands = ALIASES.get(name.lower(), []) + [name] + re.findall(r"\(([^)]+)\)", name) + [re.sub(r"\s*\(.*\)", "", name)]
    for c in dict.fromkeys(cands):
        d = get(f"data/chemical?name={requests.utils.quote(c)}&view=min", f"chem_{re.sub('[^A-Za-z0-9]+', '_', c)}.json")["data"]
        if isinstance(d, list) and d: return d[0]["id"], d[0]["name"], c
    return None, None, None

comp = pd.read_csv(ROOT / "data" / "compounds_final.csv"); rows, res = [], []
for r in comp.itertuples():
    pa, pname, via = resolve(r.name); res.append((r.compound_id, r.name, pa, pname))
    if not pa: print("unresolved:", r.name); continue
    ca = get(f"data/clinicalAnnotation?relatedChemicals.accessionId={pa}&view=base", f"ca_{pa}.json")["data"]
    ga = get(f"data/guidelineAnnotation?relatedChemicals.accessionId={pa}&view=base", f"ga_{pa}.json")["data"]
    la = get(f"data/label?relatedChemicals.accessionId={pa}&view=base", f"la_{pa}.json")["data"]
    for x in ca:
        genes = [g["symbol"] for g in (x.get("location") or {}).get("genes", [])]
        types = [t for t in (x.get("types") or [])]
        loe = (x.get("levelOfEvidence") or {}).get("term")
        chems = [c.get("name") for c in x.get("relatedChemicals", [])]
        phen = " | ".join(p.get("phenotype", "") for p in (x.get("allelePhenotypes") or [])[:1])[:300]
        for g in genes:
            rows.append(dict(compound_id=r.compound_id, clinpgx_id=pa, record_type="clinical_annotation", record_id=x.get("accessionId"), gene=g,
                             level_of_evidence=loe, annotation_types="; ".join(map(str, types)), source="ClinPGx", detail=phen, co_chemicals="; ".join(map(str, chems))))
    for x in ga:
        genes = [g.get("symbol") for g in (x.get("relatedGenes") or [])]
        src = "CPIC" if "CPIC" in x.get("name", "") else "DPWG" if "DPWG" in x.get("name", "") else (x.get("source") or "guideline")
        for g in genes:
            rows.append(dict(compound_id=r.compound_id, clinpgx_id=pa, record_type="guideline", record_id=x.get("id"), gene=g, level_of_evidence="guideline",
                             annotation_types=src, source="ClinPGx", detail=x.get("name", ""), co_chemicals=""))
    for x in la:
        for g in (x.get("prescribingGenes") or []):
            lit = (x.get("literature") or [{}])[0].get("title", "")
            rows.append(dict(compound_id=r.compound_id, clinpgx_id=pa, record_type="label", record_id=x.get("id"), gene=g.get("symbol"), level_of_evidence=x.get("biomarkerStatus", "label"),
                             annotation_types=("testing: " + str(x.get("testingLevel", "?"))), source="ClinPGx", detail=x.get("name", ""), co_chemicals=""))
    print(f"{r.compound_id} {r.name:22s} -> {pa} ({pname}) CA={len(ca)} guidelines={len(ga)} labels={len(la)}")
out = pd.DataFrame(rows); out.to_csv(ROOT / "data" / "pgx_annotations.csv", index=False, encoding="utf-8-sig")
pd.DataFrame(res, columns=["compound_id", "name", "clinpgx_id", "clinpgx_name"]).to_csv(ROOT / "data" / "clinpgx_id_map.csv", index=False)
log_provenance("17_collect_clinpgx.py", "ClinPGx API api.clinpgx.org/v1 (clinicalAnnotation, guidelineAnnotation, label)", "read-only, 0.6 s between calls", len(out), "data/pgx_annotations.csv")
print("rows", len(out), "compounds with any record", out.compound_id.nunique())
