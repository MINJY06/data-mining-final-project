"""Step 18. Enzyme layer for the score (entity_type = 'enzyme').
substrate_of : ClinPGx evidence that variation in a metabolising enzyme gene (CYP*, UGT*) changes the compound's exposure/dose:
               tier 1 = CPIC/DPWG guideline, FDA/EMA drug-label PGx annotation, or clinical annotation with level of evidence 1A-2B;
               tier 2 = clinical annotation of level 3 whose type is Metabolism/PK or Dosage. Level 4 (preliminary) and pseudogenes are ignored.
inhibits     : the compound is active (ChEMBL pChEMBL >= 5 or PubChem potency <= 10 uM, i.e. tier 1 rows of profiles.csv) on one of the five
               standard CYP inhibition-panel isoforms CYP1A2, CYP2C9, CYP2C19, CYP2D6, CYP3A4 (human). Binding could in principle be non-inhibitory; stated as a limitation.
Absence of a row means 'no data', not 'no interaction' (ClinPGx covers approved drugs; most illicit compounds and pesticides are not in it).
Writes data/profiles_enzymes.csv. Usage: python experiment/18_build_enzyme_profiles.py
"""
import re, datetime as dt
from pathlib import Path
import pandas as pd
from common import log_provenance
ROOT = Path(__file__).resolve().parents[1]
P = pd.read_csv(ROOT / "data" / "pgx_annotations.csv"); prof = pd.read_csv(ROOT / "data" / "profiles.csv"); today = dt.date.today().isoformat()
P = P[P.gene.str.match(r"^(CYP|UGT)\d", na=False) & ~P.gene.str.contains(r"P\d$", na=False)]
rows = []
for r in P.itertuples():
    if r.record_type in ("guideline", "label"): tier, ev = 1, f"ClinPGx {r.record_type}: {r.annotation_types} {str(r.detail)[:90]}"
    elif r.record_type == "clinical_annotation":
        types = str(r.annotation_types); loe = str(r.level_of_evidence)
        if loe in ("1A", "1B", "2A", "2B"): tier = 1
        elif loe == "3" and ("Metabolism/PK" in types or "Dosage" in types): tier = 2
        else: continue
        ev = f"ClinPGx clinical annotation {r.record_id} level {loe} ({types})"
    else: continue
    rows.append(dict(compound_id=r.compound_id, entity_type="enzyme", entity_id=r.gene, entity_symbol=r.gene, relation="substrate_of", source_db="ClinPGx",
                     evidence_type=ev, evidence_tier=tier, species="Homo sapiens", value="", retrieval_date=today))
PANEL = {"CYP1A2", "CYP2C9", "CYP2C19", "CYP2D6", "CYP3A4"}
inh = prof[(prof.entity_type == "gene") & prof.entity_symbol.isin(PANEL) & (prof.species == "Homo sapiens") & (prof.evidence_tier == 1)]
for r in inh.itertuples():
    rows.append(dict(compound_id=r.compound_id, entity_type="enzyme", entity_id=r.entity_symbol, entity_symbol=r.entity_symbol, relation="inhibits", source_db=r.source_db,
                     evidence_type=f"{r.source_db} active on CYP panel isoform ({r.evidence_type})", evidence_tier=1, species="Homo sapiens", value=r.value, retrieval_date=r.retrieval_date))
out = pd.DataFrame(rows).drop_duplicates(["compound_id", "entity_id", "relation"], keep="first")
out.to_csv(ROOT / "data" / "profiles_enzymes.csv", index=False, encoding="utf-8-sig")
log_provenance("18_build_enzyme_profiles.py", "ClinPGx (data/pgx_annotations.csv) + CYP panel rows of data/profiles.csv", "substrate_of: guideline/label/LOE<=2B or LOE3 PK/dosage; inhibits: tier-1 activity on 5 CYP panel isoforms", len(out), "data/profiles_enzymes.csv")
f = pd.read_csv(ROOT / "data" / "compounds_final.csv"); nm = dict(zip(f.compound_id, f.name)); out["name"] = out.compound_id.map(nm)
print(out.groupby("relation").size()); print("compounds with any enzyme row:", out.compound_id.nunique(), "of", len(f))
print(out.groupby(["name", "relation"]).entity_symbol.agg(lambda s: ", ".join(sorted(set(s)))).to_string())
