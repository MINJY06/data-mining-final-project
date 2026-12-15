"""Step 20. Overlap of compound target genes with CURATED disease gene sets from CTD (pre-specified analysis, fixed before looking at results).
Disease sets (CTD gene-disease pages, downloaded manually by the user, non-commercial terms; MeSH terms include their child terms):
  D009293 Opioid-Related Disorders, D019966 Substance-Related Disorders, D003865 Major Depressive Disorder, D012559 Schizophrenia, D020258 Neurotoxicity Syndromes.
Disease gene = row with DIRECT evidence (marker/mechanism and/or therapeutic); 'inferred' rows (via chemicals) are ignored because they would be circular.
Compound genes = human target-level genes of data/profiles.csv (ChEMBL + PubChem; independent of CTD). Sensitivity: + CTD chemical genes (profiles_ctd.csv).
Universe = all such human genes of the 49 compounds (pharmacology-biased on purpose, so the test asks: are THIS compound's targets enriched for disease genes
compared with the other drug targets?). Test = hypergeometric (= one-sided Fisher), BH over compounds x diseases (compound level) and over pairs per disease (pair level;
shared target genes of the pair vs the disease set, pairs sharing >= 1 gene).
Known bias: curated sets favour well-studied genes, and well-studied drug targets are well-studied genes.
Outputs: experiment/results/ctd_disease_sets.csv, ctd_disease_compound.csv, ctd_disease_pair.csv
"""
import glob, itertools
from pathlib import Path
import pandas as pd
from scipy.stats import hypergeom, false_discovery_control
from common import norm_symbol, LEVELS
ROOT = Path(__file__).resolve().parents[1]; SRC = ROOT.parent / "data"; RES = ROOT / "experiment" / "results"
SETS = {"D009293": "Opioid-Related Disorders", "D019966": "Substance-Related Disorders", "D003865": "Major Depressive Disorder", "D012559": "Schizophrenia", "D020258": "Neurotoxicity Syndromes"}
dis = {}
for code, nm in SETS.items():
    f = glob.glob(str(SRC / f"CTD_{code}_genes_*.csv"))
    if not f: print("missing", code); continue
    d = pd.read_csv(f[0], usecols=["Gene Symbol", "Direct Evidence"], low_memory=False).dropna(subset=["Direct Evidence"])
    dis[nm] = set(d["Gene Symbol"].map(norm_symbol))
prof = pd.read_csv(ROOT / "data" / "profiles.csv"); ctd = pd.read_csv(ROOT / "data" / "profiles_ctd.csv")
def genes_of(df):
    df = df[df.entity_type.isin(LEVELS["target"]) & (df.species == "Homo sapiens")]
    return df.assign(g=df.entity_symbol.map(norm_symbol)).groupby("compound_id").g.apply(set).to_dict()
comp = pd.read_csv(ROOT / "data" / "compounds_final.csv"); nm_ = dict(zip(comp.compound_id, comp.name))
non_pest = set(comp[comp.arm != "pesticide"].compound_id)
Gp = genes_of(prof)
# 'profiles_only' = main analysis; 'nonpesticide_universe' removes the obvious confound that psychoactive drugs hit brain genes and pesticides hit
# metabolic/immune genes (universe and tested compounds restricted to the 40 non-pesticide compounds); 'profiles_plus_ctd' is circular (CTD genes come from the same literature).
variants = {"profiles_only": Gp, "nonpesticide_universe": {c: g for c, g in Gp.items() if c in non_pest}, "profiles_plus_ctd": genes_of(pd.concat([prof, ctd]))}
rows_c, rows_p, rows_s = [], [], []
for var, G in variants.items():
    U = set().union(*G.values())
    for dn, D in dis.items():
        Din = D & U; rows_s.append(dict(variant=var, disease=dn, n_disease_genes_direct=len(D), n_universe=len(U), n_disease_genes_in_universe=len(Din)))
        for c, g in G.items():
            k = len(g & Din); rows_c.append(dict(variant=var, disease=dn, compound_id=c, name=nm_[c], n_targets=len(g), n_in_disease=k, genes=";".join(sorted(g & Din)),
                                                 expected=round(len(g) * len(Din) / len(U), 2), p=float(hypergeom.sf(k - 1, len(U), len(Din), len(g))) if k > 0 else 1.0))
        for a, b in itertools.combinations(sorted(G), 2):
            sh = G[a] & G[b]
            if not sh: continue
            k = len(sh & Din); rows_p.append(dict(variant=var, disease=dn, compound_a=a, compound_b=b, n_shared=len(sh), n_in_disease=k, genes=";".join(sorted(sh & Din)),
                                                  p=float(hypergeom.sf(k - 1, len(U), len(Din), len(sh))) if k > 0 else 1.0))
C = pd.DataFrame(rows_c); P = pd.DataFrame(rows_p); S = pd.DataFrame(rows_s)
C["q"] = C.groupby("variant").p.transform(lambda p: false_discovery_control(p, method="bh"))
P["q"] = P.groupby(["variant", "disease"]).p.transform(lambda p: false_discovery_control(p, method="bh"))
S.to_csv(RES / "ctd_disease_sets.csv", index=False); C.to_csv(RES / "ctd_disease_compound.csv", index=False); P.to_csv(RES / "ctd_disease_pair.csv", index=False)
print(S.to_string(index=False))
for var in variants:
    c = C[C.variant == var]; p = P[P.variant == var]
    print(f"\n[{var}] compound tests {len(c)}: p<0.05 {int((c.p < .05).sum())} (expected ~{0.05 * len(c):.0f}), q<0.05 {int((c.q < .05).sum())}, q<0.1 {int((c.q < .1).sum())}")
    print(c.sort_values("p").head(8)[["disease", "name", "n_targets", "n_in_disease", "expected", "p", "q"]].to_string(index=False))
    print(f"pair tests {len(p)}: p<0.05 {int((p.p < .05).sum())} (expected ~{0.05 * len(p):.0f}), q<0.05 {int((p.q < .05).sum())}")
