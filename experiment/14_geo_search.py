"""Read-only GEO search (NCBI E-utilities, db=gds) for candidate disease/neurotoxicity expression series.
Writes data/geo_candidates.csv. Downloads nothing but metadata. Generic caller id only.
"""
import json, re, time, sys
from pathlib import Path
import requests, pandas as pd
C = Path("cache/geo"); C.mkdir(parents=True, exist_ok=True)
H = {"User-Agent": "dm_final_project"}; E = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(url, params, key):
    f = C / f"{key}.json"
    if f.exists(): return json.loads(f.read_text(encoding="utf-8"))
    for t in range(4):
        r = requests.get(url, params=params, headers=H, timeout=60)
        if r.status_code == 200:
            f.write_text(r.text, encoding="utf-8"); time.sleep(0.4); return r.json()
        time.sleep(3 * (t + 1))
    raise SystemExit(f"failed {key}")
QUERIES = {
 "substance_use_brain": '(cocaine[Title/Summary] OR opioid[Title/Summary] OR heroin[Title/Summary] OR methamphetamine[Title/Summary] OR "alcohol use disorder"[Title/Summary] OR "substance use"[Title/Summary]) AND (brain[Title/Summary] OR cortex[Title/Summary] OR striatum[Title/Summary] OR accumbens[Title/Summary]) AND gse[ETYP] AND "Homo sapiens"[Organism]',
 "drug_exposure_neural": '(antipsychotic[Title/Summary] OR antidepressant[Title/Summary] OR fluoxetine[Title/Summary] OR haloperidol[Title/Summary] OR clozapine[Title/Summary] OR MDMA[Title/Summary] OR methadone[Title/Summary] OR pyrethroid[Title/Summary] OR permethrin[Title/Summary] OR deltamethrin[Title/Summary]) AND (neuron[Title/Summary] OR brain[Title/Summary] OR cortex[Title/Summary] OR "neural"[Title/Summary]) AND gse[ETYP]',
 "psychiatric_postmortem": '(schizophrenia[Title] OR "bipolar disorder"[Title] OR "major depressive disorder"[Title] OR depression[Title]) AND (postmortem[Title/Summary] OR "post-mortem"[Title/Summary]) AND gse[ETYP] AND "Homo sapiens"[Organism]',
 "neurotoxicity": '(neurotoxicity[Title/Summary]) AND (RNA-seq[Title/Summary] OR "expression profiling"[Title/Summary]) AND gse[ETYP]',
}
rows = []
for name, q in QUERIES.items():
    s = get(E + "esearch.fcgi", {"db": "gds", "term": q, "retmax": 40, "retmode": "json"}, f"search_{name}")["esearchresult"]
    ids = s["idlist"]; print(name, "total", s["count"], "fetched", len(ids))
    if not ids: continue
    sm = get(E + "esummary.fcgi", {"db": "gds", "id": ",".join(ids), "retmode": "json"}, f"summary_{name}")["result"]
    for i in ids:
        d = sm[i]; rows.append(dict(context=name, total_hits=int(s["count"]), accession=d.get("accession"), title=d.get("title"), taxon=d.get("taxon"),
            n_samples=d.get("n_samples"), gdstype=d.get("gdstype"), platform=d.get("gpl"), pubmed=";".join(map(str, d.get("pubmedids", []))), summary=(d.get("summary") or "")[:600]))
df = pd.DataFrame(rows); df = df[df.accession.astype(str).str.startswith("GSE")].drop_duplicates("accession")
df.to_csv("data/geo_candidates.csv", index=False); print(len(df), "series ->", "data/geo_candidates.csv")
print(df.groupby("context").size())
