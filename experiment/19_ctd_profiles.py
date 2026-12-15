"""Step 19. CTD curated chemical-gene interactions -> data/profiles_ctd.csv (gene rows, source_db 'CTD').
Input : D:/data_minning/data/CTD_chem_cgixns_*.csv  (CTD Batch Query, 'Chemical-gene interactions', curated, exact terms, CSV;
        downloaded manually by the user from ctdbase.org under the non-commercial terms; no bot check was bypassed)
Rule  : human (taxon 9606) rows only; one row per compound x gene; tier 2; species 'Homo sapiens'.
        Only DIRECT interactions are kept (binding, activity, reaction, response to substance, metabolic processing, transport/uptake,
        synthesis, hydrolysis, degradation, oxidation, glucuronidation...). Interactions that only describe changes in expression, secretion,
        phosphorylation, methylation or 'cotreatment' are dropped from the score because large transcriptome studies would otherwise dominate
        (phenobarbital 1,225 human genes, clozapine 503); they are saved to data/ctd_expression_only.csv (not scored).
        This filter is the authors' choice, not from the literature. Re-running is idempotent.
Output: data/profiles_ctd.csv  (NOT in the default scoring list until all compounds were queried, see --use in 03_score_pairs.py)
"""
import glob, re
from pathlib import Path
import pandas as pd
from common import log_provenance, norm_symbol
ROOT = Path(__file__).resolve().parents[1]; SRC = ROOT.parent / "data"
ALIAS = {"meperidine": "pethidine", "n,n-dimethyltryptamine": "dmt", "sodium oxybate": "ghb", "lysergic acid diethylamide": "lsd (lysergide)",
         "3,4-methylenedioxyamphetamine": "mda (tenamfetamine)", "n-methyl-3,4-methylenedioxyamphetamine": "mdma", "decamethrin": "deltamethrin", "4-methoxyamphetamine": "pma", "p-methoxyamphetamine": "pma"}
comp = pd.read_csv(ROOT / "data" / "compounds_final.csv"); idmap = {n.lower(): c for c, n in zip(comp.compound_id, comp.name)}
files = sorted(glob.glob(str(SRC / "CTD_chem_cgixns_*.csv"))); print("batch files:", [Path(f).name for f in files])
d = pd.concat([pd.read_csv(f).rename(columns=lambda c: c.lstrip("# ").strip()) for f in files], ignore_index=True)
d = d[d.OrganismID == 9606].dropna(subset=["GeneSymbol"]).copy()
d["key"] = d.Input.str.lower().map(lambda s: ALIAS.get(s, s)); d["compound_id"] = d.key.map(idmap)
DIRECT = {"binding", "activity", "reaction", "response to substance", "metabolic processing", "transport", "uptake", "import", "chemical synthesis", "hydrolysis",
          "degradation", "oxidation", "hydroxylation", "glucuronidation", "reduction", "amination"}
d["direct"] = [isinstance(x, str) and any(a.split("^")[1] in DIRECT for a in x.split("|") if "^" in a) for x in d.InteractionActions]
n_all_genes = d.groupby("Input").GeneSymbol.nunique()
unm = sorted(d[d.compound_id.isna()].Input.unique()); print("unmapped inputs:", unm)
d = d.dropna(subset=["compound_id"])
expr = d[~d.direct]; d = d[d.direct]
expr[["compound_id", "Input", "ChemicalName", "GeneSymbol", "Interaction", "InteractionActions", "PubMedIDs"]].to_csv(ROOT / "data" / "ctd_expression_only.csv", index=False, encoding="utf-8-sig")
print("dropped (expression/secretion/... only):", len(expr), "rows; kept direct:", len(d), "rows")
rows = []
for (cid, g), grp in d.groupby(["compound_id", "GeneSymbol"]):
    acts = sorted({a for x in grp.InteractionActions.dropna() for a in re.split(r"[|^]", x) if a not in ("affects", "increases", "decreases")})
    rows.append(dict(compound_id=cid, entity_type="gene", entity_id=norm_symbol(g), entity_symbol=g, relation="ctd_curated_interaction", source_db="CTD",
                     evidence_type=f"CTD curated, {len(grp)} interaction(s); actions: {', '.join(acts[:4])}; PMIDs {';'.join(sorted(set(';'.join(grp.PubMedIDs.dropna().astype(str)).replace('|',';').split(';')))[:3])}",
                     evidence_tier=2, species="Homo sapiens", value=len(grp), retrieval_date=pd.Timestamp.today().date().isoformat()))
out = pd.DataFrame(rows); out.to_csv(ROOT / "data" / "profiles_ctd.csv", index=False, encoding="utf-8-sig")
log_provenance("19_ctd_profiles.py", "CTD Batch Query chemical-gene interactions (manual download, non-commercial terms)", "curated, exact terms, human rows", len(out), "data/profiles_ctd.csv", note="user downloaded " + ", ".join(Path(f).name for f in files))
nm = dict(zip(comp.compound_id, comp.name)); print(out.groupby("compound_id").size().rename(index=nm).to_string()); print("rows", len(out))
