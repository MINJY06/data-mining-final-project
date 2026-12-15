"""Generate FAKE toy data (TOY_A..TOY_D, GENE01.., PATHWAY_*) to test the pipeline.
Nothing here is a real finding.
Usage: python data/examples/make_toy.py
"""
from pathlib import Path

import pandas as pd

OUT = Path(__file__).resolve().parent
SOURCES = ["ChEMBL", "LINCS", "CTD"]
TIERS = [1, 1, 2]


def genes(lo, hi):
    return [f"GENE{i:02d}" for i in range(lo, hi + 1)]


SPEC = {
    "TOY_A": dict(genes=genes(1, 12), pathways=["PATHWAY_1", "PATHWAY_2"],
                  enzymes={"ENZ_X": "substrate_of"}),
    "TOY_B": dict(genes=genes(6, 16), pathways=["PATHWAY_1", "PATHWAY_2", "PATHWAY_4"],
                  enzymes={"ENZ_X": "inhibits"}),
    "TOY_C": dict(genes=genes(30, 36), pathways=["PATHWAY_5"], enzymes={}),
    "TOY_D": dict(genes=genes(1, 5) + ["GENE30"], pathways=["PATHWAY_2", "PATHWAY_3"], enzymes={}),
}

rows = []
for ci, (cid, spec) in enumerate(SPEC.items()):
    for i, g in enumerate(spec["genes"]):
        k = (i + ci) % 3
        rows.append([cid, "gene", f"FAKE:{g}", g, "binds" if SOURCES[k] == "ChEMBL" else "differentially_expressed",
                     SOURCES[k], "experimental", TIERS[k], "human", "", "2026-01-01"])
    for i, p in enumerate(spec["pathways"]):
        k = (i + ci + 1) % 3
        rows.append([cid, "pathway", f"FAKE:{p}", p, "in_pathway", SOURCES[k], "curated", TIERS[k],
                     "human", "", "2026-01-01"])
    for e, rel in spec["enzymes"].items():
        rows.append([cid, "enzyme", f"FAKE:{e}", e, rel, "ClinPGx", "curated", 1, "human", "", "2026-01-01"])

cols = ["compound_id", "entity_type", "entity_id", "entity_symbol", "relation", "source_db",
        "evidence_type", "evidence_tier", "species", "value", "retrieval_date"]
pd.DataFrame(rows, columns=cols).to_csv(OUT / "toy_profiles.csv", index=False)

dis = []
for g in genes(5, 9) + ["GENE30"]:
    dis.append([g, "TOY_DISEASE_1", "GEO", 1.5, 0.01, "human", "GSE_TOY"])
for g in genes(10, 12):
    dis.append([g, "TOY_DISEASE_1", "GEO", 0.4, 0.60, "human", "GSE_TOY"])  # not significant
for g in genes(33, 36):
    dis.append([g, "TOY_DISEASE_2", "CTD", None, None, "human", "CTD_TOY"])
pd.DataFrame(dis, columns=["gene_symbol", "context", "source_db", "log2fc", "fdr", "species", "dataset_id"]
             ).to_csv(OUT / "toy_disease_genes.csv", index=False)
print("wrote toy_profiles.csv, toy_disease_genes.csv in", OUT)
