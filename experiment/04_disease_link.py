"""Step 5. Link compound targets (and the genes shared by each pair) to disease gene sets from GEO (PyDESeq2 results).

Per context (one GEO series/region; contexts are never merged):
  universe U = compound-profile target genes that were also TESTED in that dataset (experiment/results/deg_<context>.csv)
  disease set D = genes in U with |log2FC| >= --log2fc and FDR <= --fdr
Pair level   : shared target genes S (of the pair, human, in U); hypergeometric P(overlap >= observed), N=|U|, K=|D|, n=|S|.
Compound level: all target genes T of a compound in U; same test; Benjamini-Hochberg across compounds within a context.
Species: human profile genes only (matches the human GEO data).   Output: results/pair_disease_overlap.csv, results/compound_disease_overlap.csv
Usage: python experiment/04_disease_link.py
"""
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
from scipy.stats import hypergeom, false_discovery_control
from common import DATA, LEVELS, RESULTS, norm_symbol

ap = argparse.ArgumentParser()
ap.add_argument("--log2fc", type=float, default=1.0); ap.add_argument("--fdr", type=float, default=0.05)
args = ap.parse_args()

prof = pd.concat([pd.read_csv(DATA / f) for f in ("profiles.csv", "profiles_ctd.csv") if (DATA / f).exists()], ignore_index=True)  # target-level gene rows incl. CTD
prof = prof[prof.entity_type.isin(LEVELS["target"]) & (prof.species == "Homo sapiens")]
prof["gene"] = prof.entity_symbol.where(prof.entity_symbol.notna(), prof.entity_id).map(norm_symbol)
genes_of = prof.groupby("compound_id").gene.apply(set).to_dict()
shared = pd.read_csv(RESULTS / "shared_entities_human.csv"); st = shared[shared.level == "target"]
sc = pd.read_csv(RESULTS / "deg_summary.csv")
pair_rows, comp_rows, uni_rows = [], [], []
for ctx in sc.context:
    deg = pd.read_csv(RESULTS / f"deg_{ctx}.csv"); deg["gene"] = deg.gene.map(norm_symbol)
    U = set(prof.gene) & set(deg.gene)
    D = set(deg[(deg.padj <= args.fdr) & (deg.log2FoldChange.abs() >= args.log2fc)].gene) & U
    N, K = len(U), len(D)
    for (a, b), g in st.groupby(["compound_a", "compound_b"]):
        S = set(g.entity.map(norm_symbol)) & U; hit = sorted(S & D)
        p = float(hypergeom.sf(len(hit) - 1, N, K, len(S))) if S else 1.0
        pair_rows.append(dict(compound_a=a, compound_b=b, context=ctx, n_shared_targets=len(S), n_in_disease_set=len(hit), overlap_p=p, genes=";".join(hit)))
    for c, T in genes_of.items():
        T = T & U; hit = sorted(T & D)
        comp_rows.append(dict(compound_id=c, context=ctx, n_targets_tested=len(T), n_in_disease_set=len(hit), overlap_p=float(hypergeom.sf(len(hit) - 1, N, K, len(T))) if T else 1.0, genes=";".join(hit)))
    uni_rows.append(dict(context=ctx, universe_genes=N, disease_genes_in_universe=K))
    print(f"{ctx}: universe {N}, disease genes inside universe {K}")
P = pd.DataFrame(pair_rows).sort_values("overlap_p"); P.to_csv(RESULTS / "pair_disease_overlap.csv", index=False)
C = pd.DataFrame(comp_rows)
C["overlap_q"] = C.groupby("context").overlap_p.transform(lambda x: pd.Series(false_discovery_control(x.values, method="bh"), index=x.index))
C.sort_values("overlap_p").to_csv(RESULTS / "compound_disease_overlap.csv", index=False)
pd.DataFrame(uni_rows).to_csv(RESULTS / "disease_universe.csv", index=False)
print("pairs with p<0.05:", int((P.overlap_p < .05).sum()), "of", len(P), "| compounds with q<0.05:", int((C.overlap_q < .05).sum()), "of", len(C))
