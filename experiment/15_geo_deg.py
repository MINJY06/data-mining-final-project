"""Differential expression for the three approved GEO case-control sets (bulk RNA-seq, human postmortem brain).

Per dataset/context: DESeq2 (PyDESeq2) with simple covariates, contrast disease vs control.
Keeps genes with |log2FC| >= 1 and FDR <= 0.05 (professor's rule) -> data/disease_genes.csv.
Full test tables -> experiment/results/deg_<context>.csv.   Datasets are analysed separately, never merged.
Ensembl IDs -> symbols through mygene.info (only gene IDs are sent). Files were downloaded to cache/geo_files/ with the user's permission.
"""
import gzip, json, time, argparse
from pathlib import Path
import numpy as np, pandas as pd, requests
from pydeseq2.dds import DeseqDataSet
from pydeseq2.ds import DeseqStats
from common import DATA, RESULTS, log_provenance

ROOT = Path(__file__).resolve().parents[1]; G = ROOT / "cache" / "geo_files"
ap = argparse.ArgumentParser(); ap.add_argument("--log2fc", type=float, default=1.0); ap.add_argument("--fdr", type=float, default=0.05)
a = ap.parse_args()

def series_meta(path):
    """sample table from a GEO series_matrix: title, geo, description, and every 'key: value' characteristic."""
    cols = {}; chars = []
    for l in gzip.open(path, "rt", encoding="utf-8", errors="replace"):
        if l.startswith("!Sample_") and "\t" in l:
            p = [x.strip().strip('"') for x in l.rstrip("\n").split("\t")]; k = p[0][len("!Sample_"):]
            if k == "characteristics_ch1": chars.append(p[1:])
            elif k in ("title", "geo_accession", "source_name_ch1", "description"): cols[k] = p[1:]
    df = pd.DataFrame(cols); n = len(df)
    for line in chars:
        for i, v in enumerate(line):
            if ": " in v:
                k, val = v.split(": ", 1); df.loc[i, k.strip()] = val.strip()
    return df

def to_symbols(ens):
    f = ROOT / "cache" / "geo" / "ensembl_symbol_map.json"; m = json.loads(f.read_text()) if f.exists() else {}
    todo = [e for e in ens if e not in m]
    for i in range(0, len(todo), 1000):
        chunk = todo[i:i + 1000]
        r = requests.post("https://mygene.info/v3/query", data={"q": ",".join(chunk), "scopes": "ensembl.gene", "fields": "symbol", "species": "human"},
                          headers={"User-Agent": "dm_final_project"}, timeout=120); r.raise_for_status()
        got = {h["query"]: h.get("symbol") for h in r.json() if not h.get("notfound")}
        for e in chunk: m[e] = got.get(e)
        time.sleep(0.5)
    f.write_text(json.dumps(m)); return m

def run(ctx, counts, meta, covars, factor, case, ctrl, min_group):
    meta = meta.copy()
    for c in covars:
        num = pd.to_numeric(meta[c], errors="coerce")
        if num.notna().sum() >= 0.8 * len(num): meta[c] = num.fillna(num.median())   # numeric covariate (missing -> median)
        else: meta[c] = meta[c].astype(str)                                           # categorical covariate
    keep = (counts >= 5).sum(axis=1) >= max(3, min_group // 2)
    counts = counts[keep]
    dds = DeseqDataSet(counts=counts.T.round().astype(int), metadata=meta[[factor] + covars], design="~ " + " + ".join(covars + [factor]), quiet=True)
    dds.deseq2()
    st = DeseqStats(dds, contrast=[factor, case, ctrl], quiet=True); st.summary()
    res = st.results_df.reset_index().rename(columns={"index": "gene"}); res["gene"] = res["gene"].astype(str)
    res = res.dropna(subset=["padj"]); res["context"] = ctx
    n_case = int((meta[factor] == case).sum()); n_ctrl = int((meta[factor] == ctrl).sum())
    print(f"{ctx}: n_case {n_case}, n_ctrl {n_ctrl}, genes tested {len(res)}, "
          f"FDR<=0.05: {(res.padj <= .05).sum()}, +|log2FC|>=1: {((res.padj <= a.fdr) & (res.log2FoldChange.abs() >= a.log2fc)).sum()}, FDR<=0.1: {(res.padj <= .1).sum()}")
    return res, n_case, n_ctrl

out = []; summary = []
# ---------- GSE174409: OUD vs control, two regions (Ensembl ids)
m = series_meta(G / "GSE174409_series_matrix.txt.gz"); c = pd.read_csv(G / "GSE174409_raw_counts_02102020.csv.gz", index_col=0)
sym = to_symbols(list(c.index))
m = m.set_index("title"); m["diagnosis"] = m["diagnosis"].replace({"CONT": "CTRL"})
for region in ("NAC", "DLPFC"):
    mm = m[m.source_name_ch1 == region]; cc = c[mm.index]
    cc = cc.rename(index=sym); cc = cc[cc.index.notna()]; cc = cc.groupby(level=0).sum()
    mm = mm.rename(columns={"rpf_rin": "rin"})
    res, nc, nt = run(f"OUD_{region}_GSE174409", cc, mm, ["Sex", "age", "rin"], "diagnosis", "OUD", "CTRL", 20); out.append(res); summary.append((res.context[0], "GSE174409", region, "opioid use disorder", nc, nt))
# ---------- GSE87194: schizophrenia, gene symbols
m = series_meta(G / "GSE87194_series_matrix.txt.gz"); m["col"] = m["description"].str.replace("processed data column: ", "")
m["col"] = m["col"].map(lambda x: x)  # columns look like T18_C / T18_S
c = pd.read_csv(G / "GSE87194_raw_counts.txt.gz", sep="\t", index_col=0); c = c.groupby(level=0).sum()
colmap = {col.split("_")[0]: col for col in c.columns}; m["column"] = m["col"].map(colmap); m = m.dropna(subset=["column"]).set_index("column")
m["diagnosis"] = m["condition"].replace({"Control": "CTRL", "SCZ": "SCZ"})
res, nc, nt = run("SCZ_DLPFC_GSE87194", c[m.index], m, ["batch"], "diagnosis", "SCZ", "CTRL", 19); out.append(res); summary.append((res.context[0], "GSE87194", "DLPFC", "schizophrenia", nc, nt))
# ---------- GSE101521: MDD (suicide + non-suicide) vs control, Ensembl ids, fractional counts rounded
m = series_meta(G / "GSE101521-GPL16791_series_matrix.txt.gz").set_index("title")
m["diagnosis"] = np.where(m["diagnosis"].str.contains("CON"), "CTRL", "MDD")
m = m.rename(columns={"age (yrs)": "age", "rin": "rin"}); m["rin"] = pd.to_numeric(m["rin"], errors="coerce")
c = pd.read_csv(G / "GSE101521_totalRNA_counts.csv.gz", index_col=0); m = m.loc[[x for x in c.columns if x in m.index]]
sym = to_symbols(list(c.index)); cc = c[m.index].rename(index=sym); cc = cc[cc.index.notna()]; cc = cc.groupby(level=0).sum()
res, nc, nt = run("MDD_BA9_GSE101521", cc, m, ["Sex", "age", "rin"], "diagnosis", "MDD", "CTRL", 29); out.append(res); summary.append((res.context[0], "GSE101521", "BA9 (DLPFC)", "major depressive disorder", nc, nt))

R = pd.concat(out); RESULTS.mkdir(parents=True, exist_ok=True)
for ctx, g in R.groupby("context"): g.sort_values("padj").to_csv(RESULTS / f"deg_{ctx}.csv", index=False)
sel = R[(R.padj <= a.fdr) & (R.log2FoldChange.abs() >= a.log2fc)]
dg = pd.DataFrame({"gene_symbol": sel.gene, "context": sel.context, "source_db": "GEO (PyDESeq2)", "log2fc": sel.log2FoldChange.round(3), "fdr": sel.padj,
                   "species": "Homo sapiens", "dataset_id": sel.context.str.split("_").str[-1]})
dg.to_csv(DATA / "disease_genes.csv", index=False)
pd.DataFrame(summary, columns=["context", "series", "region", "condition", "n_case", "n_control"]).assign(
    n_tested=[int((R.context == s[0]).sum()) for s in summary], n_fdr05=[int(((R.context == s[0]) & (R.padj <= .05)).sum()) for s in summary],
    n_selected=[int((dg.context == s[0]).sum()) for s in summary], n_fdr10=[int(((R.context == s[0]) & (R.padj <= .1)).sum()) for s in summary]
).to_csv(RESULTS / "deg_summary.csv", index=False)
log_provenance("15_geo_deg.py", "NCBI GEO (GSE174409, GSE87194, GSE101521); mygene.info (Ensembl->symbol)", f"PyDESeq2, |log2FC|>={a.log2fc}, FDR<={a.fdr}", len(dg), "data/disease_genes.csv")
print(pd.read_csv(RESULTS / "deg_summary.csv").to_string(index=False))
