"""Species-filter the PubChem BioAssay gene counts.
Reads cached PubChem assaysummary responses, looks every distinct GeneID up in NCBI Gene (esummary -> taxid),
and writes per-compound counts of human (9606) / mouse+rat (10090, 10116) / other genes into the availability tables.
"""
import argparse, json, re, time
from pathlib import Path
import pandas as pd, requests
ap = argparse.ArgumentParser()
ap.add_argument("--tables", nargs="+", default=["data/candidate_pool_availability.csv", "data/pool_other_arms_availability.csv"])
ap.add_argument("--cache", default="cache/availability")
ap.add_argument("--genemap", default="data/geneid_species_map.csv")
a = ap.parse_args()
C = Path(a.cache)

def active_genes(cid):
    f = C / f"pc_assay_{cid}.json"
    if not f.exists(): return set()
    t = json.loads(f.read_text(encoding="utf-8")).get("Table")
    if not t: return set()
    cols = t["Columns"]["Column"]; gi, oi = cols.index("Target GeneID"), cols.index("Activity Outcome")
    out = set()
    for r in t["Row"]:
        c = r["Cell"]
        if c[oi] == "Active" and c[gi]:
            out.update(x for x in re.split(r"[;,|\s]+", str(c[gi])) if x.isdigit())
    return out

tabs = {t: pd.read_csv(t) for t in a.tables}
per = {}
for df in tabs.values():
    for cid in df.cid: per[int(cid)] = active_genes(cid)
allids = sorted(set().union(*per.values()), key=int)
mp = Path(a.genemap)
known = pd.read_csv(mp, dtype=str) if mp.exists() else pd.DataFrame(columns=["gene_id", "symbol", "taxid", "organism"])
todo = [g for g in allids if g not in set(known.gene_id)]
print(len(allids), "distinct GeneIDs;", len(todo), "to look up")
rows = []
for i in range(0, len(todo), 200):
    chunk = todo[i:i + 200]
    for t in range(3):
        try:
            r = requests.post("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
                              data={"db": "gene", "id": ",".join(chunk), "retmode": "json", "tool": "dm_final_project"}, timeout=90)
            res = r.json()["result"]; break
        except Exception:
            time.sleep(3 * (t + 1)); res = None
    if res is None: raise SystemExit("NCBI lookup failed for chunk starting " + chunk[0])
    for g in chunk:
        x = res.get(g, {})
        rows.append(dict(gene_id=g, symbol=x.get("name", ""), taxid=str((x.get("organism") or {}).get("taxid", "")),
                         organism=(x.get("organism") or {}).get("scientificname", "")))
    time.sleep(0.4)
gm = pd.concat([known, pd.DataFrame(rows)], ignore_index=True).drop_duplicates("gene_id")
gm.to_csv(mp, index=False, encoding="utf-8-sig")
tax = dict(zip(gm.gene_id, gm.taxid))
sym = dict(zip(gm.gene_id, gm.symbol.fillna("").str.upper()))
print(gm.organism.value_counts().head(8).to_string())
for t, df in tabs.items():
    df["pubchem_n_genes_all"] = df.get("pubchem_n_genes_all", df["pubchem_n_genes"])
    df["pubchem_n_genes_human"] = [sum(tax.get(g) == "9606" for g in per[int(c)]) for c in df.cid]
    df["pubchem_n_genes_mouse_rat"] = [sum(tax.get(g) in ("10090", "10116") for g in per[int(c)]) for c in df.cid]
    # human + mouse + rat genes collapsed by upper-case symbol (simple ortholog heuristic: Chrna7 ~ CHRNA7)
    df["pubchem_n_genes_hmr_orth"] = [len({sym[g] for g in per[int(c)] if tax.get(g) in ("9606", "10090", "10116") and sym.get(g)}) for c in df.cid]
    df.to_csv(t, index=False, encoding="utf-8-sig")
    print(t, "| all:", int(df.pubchem_n_genes_all.sum()), "human:", int(df.pubchem_n_genes_human.sum()), "human+mouse+rat (symbol-collapsed):", int(df.pubchem_n_genes_hmr_orth.sum()))
