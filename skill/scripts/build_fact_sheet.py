"""Compute every number the report may quote and write two generated files:

    skill/findings/fact_sheet.md        numbers, per-layer status, top pairs, validation results
    skill/findings/figure_captions.md   caption + 'how to read it' + 'take-away' for each figure, numbers filled in

The report-writing model must copy numbers from these files and never compute or estimate its own.
Usage: python skill/scripts/build_fact_sheet.py
"""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu, spearmanr

ROOT = Path(__file__).resolve().parents[2]
D, R, F = ROOT / "data", ROOT / "experiment" / "results", ROOT / "skill" / "findings"
F.mkdir(parents=True, exist_ok=True)

final = pd.read_csv(D / "compounds_final.csv")
name = dict(zip(final.compound_id, final.name)); arm = dict(zip(final.compound_id, final.arm))
S = pd.read_csv(R / "pair_scores_human.csv")
S["key"] = [frozenset(p) for p in zip(S.compound_a, S.compound_b)]
nm = lambda c: name[c]

# ---------------- selection funnel (same definitions as make_figures.py)
inc_pool = pd.read_csv(D / "candidate_pool_availability.csv")
mixtures = int(inc_pool.name.str.contains(re.compile("CANNABIS|OPIUM|POPPY|COCA LEAF", re.I)).sum())
inc_all = pd.read_csv(D / "compounds_incb_selected_all_eligible.csv")
inc_sel = pd.read_csv(D / "compounds_incb_selected.csv")
other = pd.read_csv(D / "pool_other_arms_availability.csv")
ps_el = pd.read_csv(D / "compounds_other_arms_selected_psych_eligible.csv")
n_psy_pool = int((other.arm == "psychiatric").sum()); n_pest_pool = int((other.arm == "pesticide").sum())
arm_n = final.arm.value_counts().to_dict()

# ---------------- profiles
prof = pd.concat([pd.read_csv(D / "profiles.csv"), pd.read_csv(D / "profiles_pathways.csv")], ignore_index=True)
prof["database"] = prof.source_db.str.replace(r" \(.*\)", "", regex=True)
genes = pd.read_csv(D / "profiles.csv"); genes["arm"] = genes.compound_id.map(arm)
tier = genes.groupby(["source_db", "evidence_tier"]).size().unstack(fill_value=0)
med_genes = genes.groupby(["arm", "compound_id"]).entity_id.nunique().groupby("arm").median()
no_human = sorted(set(final.compound_id) - set(S.compound_a) - set(S.compound_b))
hubs = [h.strip() for h in (R / "hubs_removed_human.txt").read_text(encoding="utf-8").split() if h.strip()]

# ---------------- score statistics
q_all = int((S.target_q < 0.05).sum()); q_nohub = int((S.target_q_nohub < 0.05).sum()); robust = int(S.robust.sum())
cross = S[S.robust & (S.compound_a.map(arm) != S.compound_b.map(arm))].copy()
cross["pair"] = [f"{nm(a)} + {nm(b)}" for a, b in zip(cross.compound_a, cross.compound_b)]
top = S.sort_values("score", ascending=False).head(10).copy()
top["pair"] = [f"{nm(a)} + {nm(b)}" for a, b in zip(top.compound_a, top.compound_b)]

# ---------------- validation against the documented-pair list
k = pd.read_csv(D / "known_interactions.csv"); idmap = dict(zip(final.name.str.lower(), final.compound_id))
k["key"] = [frozenset((idmap[a.lower()], idmap[b.lower()])) for a, b in zip(k.name_a, k.name_b)]
known = set(k.key)
def _table1():
    """Table 1: every profile file the pair score reads, broken down by source database.

    The fact sheet used to give only the ChEMBL/PubChem/STRING counts in prose, and the report
    turned that into a three-row Table 1 - leaving out CTD, whose 732 rows do enter the score,
    and the enzyme layer entirely. Generated here so the table cannot fall behind the data.
    """
    files = [("profiles.csv", "gene"), ("profiles_ctd.csv", "gene"),
             ("profiles_pathways.csv", "pathway"), ("profiles_enzymes.csv", "enzyme")]
    rows = []
    for fn, kind in files:
        f = D / fn
        if not f.exists():
            continue
        df = pd.read_csv(f)
        if "source_db" not in df.columns:
            continue
        if fn == "profiles_pathways.csv":        # three resources, one enrichment step
            rows.append(("STRING enrichment (KEGG, Reactome, WikiPathways)", kind,
                         len(df), df.compound_id.nunique()))
            continue
        for db, g in df.groupby("source_db"):
            label = f"CTD ({db})" if fn == "profiles_ctd.csv" and str(db) != "CTD" else str(db)
            rows.append((label, kind, len(g), g.compound_id.nunique()))
    rows.sort(key=lambda r: (-r[2], r[0]))
    out = ["| Database | entity type | rows | compounds |", "|---|---|---|---|"]
    out += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in rows]
    out.append(f"| **total** | | **{sum(r[2] for r in rows)}** | |")
    md = "\n".join(out)
    # Overwrite the three-row table make_figures.py writes, so there is ONE Table 1.
    # A URL-fetch test found the 7-row table in the fact sheet and the 3-row file in the
    # bundle at the same time, with the spec saying "copy it unchanged" - unresolvable
    # for a reader who has both. This script runs after make_figures.py in the run order.
    for cand in (ROOT / "report" / "tables",):
        if cand.exists():
            (cand / "table1_coverage.md").write_text(md + "\n", encoding="utf-8")
    return md


cf = pd.read_csv(ROOT / "data" / "compounds_final.csv")
_scored_ids = set(S.compound_a) | set(S.compound_b)
_n_scored = len(_scored_ids)
_unsc_ids = sorted((set(cf.compound_id) - _scored_ids) | (set(cf.name) - _scored_ids & set(cf.name)))
_unsc_ids = sorted(set(cf.compound_id) - _scored_ids)
_unscored = [f"{cf.loc[cf.compound_id == i, 'name'].iloc[0]} ({i})" for i in _unsc_ids]
_unscored_txt = ", ".join(_unscored) if _unscored else "none"

def auc(col, cat, df=S):
    pos = df[df.key.isin(set(k[k.category == cat].key))][col].dropna(); neg = df[~df.key.isin(known)][col].dropna()
    u = mannwhitneyu(pos, neg, alternative="greater")
    return u.statistic / (len(pos) * len(neg)), u.pvalue, len(pos)
val = {(c, cat): auc(c, cat) for c in ("target_wjaccard", "pathway_wjaccard", "score_noenzyme", "mechanism_score", "score", "score_nohub") for cat in ("PK", "PD")}
S["pct"] = S.score.rank(pct=True)
def sub_auc(mask, cat, col="score"):
    kk = k[mask & (k.category == cat)]
    if len(kk) < 3: return None
    pos = S[S.key.isin(set(kk.key))][col]; neg = S[~S.key.isin(known)][col]
    u = mannwhitneyu(pos, neg, alternative="greater"); top = int((S[S.key.isin(set(kk.key))].pct >= 0.9).sum())  # pct is rank of "score"
    return u.statistic / (len(pos) * len(neg)), u.pvalue, len(pos), top
st = k.verification_status
subsets = [("all listed pairs", st.notna()), ("verified + class-level (drop 'secondary-only' and 'not-found')", st.isin(["verified", "class-level"])),
           ("verified only (drug-specific primary source)", st == "verified"),
           ("all except the 7 piperonyl-butoxide pairs", ~k.mechanism.str.contains("synergist"))]
sed = k.mechanism.str.contains("CNS")
pd_ns = sub_auc(~sed, "PD"); pd_s = sub_auc(sed, "PD")
pd_ns_ne = sub_auc(~sed, "PD", "score_noenzyme"); pd_s_ne = sub_auc(sed, "PD", "score_noenzyme")
subval = [(n, sub_auc(m, "PK"), sub_auc(m, "PD")) for n, m in subsets]
subval_ne = [(n, sub_auc(m, "PK", "score_noenzyme"), sub_auc(m, "PD", "score_noenzyme")) for n, m in subsets]
nst = st.value_counts().to_dict()
n_pmid = int((k["primary_pmid"].fillna("").astype(str).str.strip() != "").sum()) if "primary_pmid" in k.columns else 0
mech = k.merge(S[["key", "pct"]], on="key", how="left").groupby("mechanism").agg(n=("pct", "size"), median_percentile=("pct", "median")).sort_values("median_percentile", ascending=False)

# ---------------- adverse-event layer (negative result)
A = pd.read_csv(R / "adverse_layer_eval.csv"); A["key"] = [frozenset(p) for p in zip(A.compound_a, A.compound_b)]
def aauc(col, cat):
    pos = A[A.category == cat][col]; neg = A[~A.known][col]
    return mannwhitneyu(pos, neg, alternative="greater").statistic / (len(pos) * len(neg))
ae = dict(n_comp=len(set(A.compound_a) | set(A.compound_b)), n_pairs=len(A), pd=aauc("ae_sim", "PD"), pk=aauc("ae_sim", "PK"),
          rho=spearmanr(A.ae_sim, A.coreport).statistic, cor_pd=aauc("coreport", "PD"))

# ---------------- disease layer
dsum = pd.read_csv(R / "deg_summary.csv"); duni = pd.read_csv(R / "disease_universe.csv").set_index("context")
dP = pd.read_csv(R / "pair_disease_overlap.csv"); dC = pd.read_csv(R / "compound_disease_overlap.csv")
dC["name"] = dC.compound_id.map(name); dP["pair"] = [f"{nm(a)} + {nm(b)}" for a, b in zip(dP.compound_a, dP.compound_b)]
d_top = dC.sort_values("overlap_p").head(6)
# ---------------- CTD layer + sensitivity (with vs without CTD genes)
ctd = pd.read_csv(D / "profiles_ctd.csv"); n_ctd_rows, n_ctd_comp = len(ctd), ctd.compound_id.nunique()
cs = pd.read_csv(D / "ctd_filter_sensitivity.csv"); ctd_expr = pd.read_csv(D / "ctd_expression_only.csv"); n_ctd_expr = len(ctd_expr)
S0 = pd.read_csv(ROOT / "experiment" / "results_noctd" / "pair_scores_human.csv"); S0["key"] = [frozenset(p) for p in zip(S0.compound_a, S0.compound_b)]
Mx = S0.merge(S[["key", "score"]], on="key", suffixes=("_noctd", "_ctd")); rho_ctd = spearmanr(Mx.score_noctd, Mx.score_ctd).statistic
top50 = len(set(S0.sort_values("score", ascending=False).head(50).key) & set(S.sort_values("score", ascending=False).head(50).key))
rob_kept = len(set(S0[S0.robust].key) & set(S[S.robust].key)); rob_new = len(set(S[S.robust].key) - set(S0[S0.robust].key)); rob_lost = len(set(S0[S0.robust].key) - set(S[S.robust].key))
ctd_genes_n = ctd.groupby("compound_id").entity_symbol.nunique()
# ---------------- curated disease gene sets (CTD)
cd_sets = pd.read_csv(R / "ctd_disease_sets.csv"); cd_c = pd.read_csv(R / "ctd_disease_compound.csv"); cd_p = pd.read_csv(R / "ctd_disease_pair.csv")
cd_main = cd_c[cd_c.variant == "profiles_only"]; cd_sig = cd_main[cd_main.q < 0.05].sort_values("p")
cd_np = cd_c[(cd_c.variant == "nonpesticide_universe") & (cd_c.q < 0.05)]
cd_pair_main = cd_p[cd_p.variant == "profiles_only"]
# ---------------- enzyme + pharmacogenomic layer
enz = pd.read_csv(D / "profiles_enzymes.csv"); pgx = pd.read_csv(D / "pgx_annotations.csv"); idmap_pgx = pd.read_csv(D / "clinpgx_id_map.csv")
n_enz_rows, n_enz_comp = len(enz), enz.compound_id.nunique(); n_pgx_rows, n_pgx_comp = len(pgx), pgx.compound_id.nunique()
n_in_clinpgx = int(idmap_pgx.clinpgx_id.notna().sum())
pgx["name"] = pgx.compound_id.map(name)
rank = {"guideline": 0, "label": 1, "1A": 2, "1B": 3, "2A": 4, "2B": 5, "3": 6, "4": 7}
def ev_label(r):
    if r.record_type == "guideline": return f"guideline ({r.annotation_types})"
    if r.record_type == "label": return "drug label"
    return f"clinical annotation, level {r.level_of_evidence}"
pgx["_r"] = [0 if t == "guideline" else 1 if t == "label" else rank.get(str(l), 8) for t, l in zip(pgx.record_type, pgx.level_of_evidence)]
best = pgx[pgx._r <= 6].sort_values("_r").drop_duplicates(["compound_id", "gene"])
pgx_tab = best[best.gene.str.match(r"^(CYP|UGT|ABC|SLC|HLA|DPYD|COMT|HTR|DRD|OPRM)", na=False) | (best._r <= 1)].copy()
pgx_tab["evidence"] = [ev_label(r) for r in pgx_tab.itertuples()]
pgx_tab = pgx_tab.sort_values(["name", "_r"])
TB = ROOT / "report" / "tables"; TB.mkdir(parents=True, exist_ok=True)
# ClinPGx prints "testing: ?" when a drug label mentions a gene but does not say whether
# testing is required. Left as-is it reads like a broken cell; a fetch test reported it as one.
pgx_tab["annotation_types"] = pgx_tab.annotation_types.replace("testing: ?", "PGx testing not specified in the label")
pgx_tab[["name", "gene", "evidence", "annotation_types"]].rename(columns={"annotation_types": "type"}).to_csv(TB / "table_pgx.csv", index=False)
_pgx_cols = "| compound | gene | strongest ClinPGx evidence | type |\n|---|---|---|---|\n"
_pgx_row = lambda r: f"| {r.name} | {r.gene} | {r.evidence} | {r.annotation_types} |"
# Table 3 printed ONLY the guideline rows while its caption promised "guideline or
# drug-label annotation" and the body said 21 compounds: the file had 98 rows / 21
# compounds, the page showed 33 / 11, and the caption promised a third set. A reviewer
# reading the PDF alone found it. The file the report copies is now exactly what the
# report should print, so the three cannot drift apart again; the full table keeps its
# own file and the caption points at it.
_pgx_guide = pgx_tab[pgx_tab.annotation_types.isin(["CPIC", "DPWG", "CERSI"])]
(TB / "table_pgx.md").write_text(_pgx_cols + "\n".join(_pgx_row(r) for r in _pgx_guide.itertuples()) + "\n", encoding="utf-8")
(TB / "table_pgx_full.md").write_text(_pgx_cols + "\n".join(_pgx_row(r) for r in pgx_tab.itertuples()) + "\n", encoding="utf-8")
print(f"table_pgx.md: {len(_pgx_guide)} guideline rows, {_pgx_guide.name.nunique()} compounds"
      f" | table_pgx_full.md: {len(pgx_tab)} rows, {pgx_tab.name.nunique()} compounds")
guided = pgx[pgx.record_type == "guideline"].groupby("name").gene.agg(lambda x: ", ".join(sorted(set(x)))).to_dict()
mech_top = S[S.mechanism_score > 0].sort_values("score", ascending=False).head(10).copy()
mech_top["pair"] = [f"{nm(a)} + {nm(b)}" for a, b in zip(mech_top.compound_a, mech_top.compound_b)]
def clean_note(n):
    return re.sub(r"\bF\d{3}\b", lambda m: name[m.group(0)], str(n))
f = lambda x, d=2: f"{x:.{d}f}"

def clip(s, n):
    """Shorten to n characters WITHOUT cutting a word in half.

    A plain s[:n] left cells like 'which metabolises fluox' and 'human, mo' in the fact
    sheet. A reader fetching the bundle has no way to recover the rest, and a half word
    reads as a corrupted file rather than as a deliberate shortening.
    """
    s = str(s)
    if len(s) <= n:
        return s
    cut = s[:n]
    for sep in ('; ', ', ', ' '):
        i = cut.rfind(sep)
        if i > n * 0.6:
            return cut[:i].rstrip(' ;,') + ' ...'
    return cut.rstrip(' ;,') + ' ...'

# ---------------- pharmacological class layer (experiment/28, 29)
mcov = pd.read_csv(D / "compound_mesh_coverage.csv")
mcls = pd.read_csv(D / "compound_mesh_classes.csv")
PCL = pd.read_csv(R / "pair_class_layer.csv")
PCL["key"] = [frozenset((a, b)) for a, b in zip(PCL.compound_a, PCL.compound_b)]
mcov_arm = {a: (int((g.has_classes == "yes").sum()), len(g)) for a, g in mcov.groupby("arm")}
_kk = k.copy()
_sedkeys = set(_kk[_kk.mechanism.str.contains("CNS")].key)
_known = set(_kk.key)
_neg = PCL[~PCL.key.isin(_known)]


def _auc(sub, col):
    pos = PCL[PCL.key.isin(sub)][col]
    if len(pos) < 3:
        return None
    u = mannwhitneyu(pos, _neg[col], alternative="greater")
    return u.statistic / (len(pos) * len(_neg)), u.pvalue, len(pos)


cls_sed = _auc(_sedkeys, "cns_depressant")
cls_sed_ov = _auc(_sedkeys, "class_overlap")
cls_pdns = _auc(set(_kk[(_kk.category == "PD")].key) - _sedkeys, "cns_depressant")
cls_pk = _auc(set(_kk[_kk.category == "PK"].key), "cns_depressant")
n_flag = int(PCL.cns_depressant.sum())
n_flag_known = int(PCL[PCL.key.isin(_known)].cns_depressant.sum())
n_flag_new = n_flag - n_flag_known
n_flag_strict = int(PCL.cns_depressant_strict.sum())

# The pairs the rule flags that are NOT in the answer key, split into three groups of very different
# quality. Only group B is reportable as a candidate; A is trivial and C is our own false-positive route.
_new = PCL[(PCL.cns_depressant == 1) & (~PCL.key.isin(_known))].merge(
    S[["key", "score", "shared_targets"]], on="key", how="left")
GRP_A = _new[_new.arm_a == _new.arm_b]                                        # same class: trivial
GRP_C = _new[(_new.arm_a != _new.arm_b) & (_new.cns_depressant_strict == 0)]  # Anti-Anxiety artefact
GRP_B = _new[(_new.arm_a != _new.arm_b) & (_new.cns_depressant_strict == 1)]  # reportable examples
GRP_B = GRP_B.sort_values("score", ascending=False)
GRP_B_ROWS = [f"| {r.name_a} + {r.name_b} | {r.arm_a} + {r.arm_b} | {int(r.shared_targets)} | {r.score:.2f} |"
              for r in GRP_B.itertuples()]
n_zero = int((GRP_B.shared_targets == 0).sum())

# ---------------- layer status (honest list of what exists)
dis = pd.read_csv(D / "disease_genes.csv"); dis_n = len(dis); fp = F / "final_pairs.csv"
# ---------------- frozen final pairs (experiment/05_freeze_findings.py)
FP = pd.read_csv(fp) if fp.exists() else None
FP_LIT = []
if FP is not None:
    FP = FP.fillna({"literature_note": "", "literature_refs": "", "literature_relation": "none found",
                    "literature_level": "", "direction_caveat": ""})
    for r in FP.itertuples():
        if not str(r.literature_note).strip():
            continue
        refs = f" [{r.literature_refs}]" if str(r.literature_refs).strip() else ""
        FP_LIT.append(f"- **{r.pair_label}** ({r.literature_relation}; {r.literature_level}): {r.literature_note}{refs}")
# selection funnel, recomputed here so the fact sheet cannot drift from the frozen file
_pl = pd.Series([f"{name.get(a, a)} + {name.get(b, b)}" for a, b in zip(S.compound_a, S.compound_b)], index=S.index)
_f1 = S[S.robust.astype(str).str.lower().isin(("true", "1"))]
_f2 = _f1[_f1.compound_a.map(arm) != _f1.compound_b.map(arm)]
_f3 = _f2[(_f2.score >= 0.1) & (_f2.n_sources_shared >= 2)]
_dsum = pd.read_csv(D / "pair_direction_summary.csv")
_resolved = set(_dsum[(_dsum.same_direction + _dsum.opposite) > 0].pair)
_f4 = _f3[_pl.reindex(_f3.index).isin(_resolved)]
FUNNEL = (len(S), len(_f1), len(_f2), len(_f3), len(_f4))
status = [("Compound list (INCB, WHO ATC, pesticides)", "done", f"{len(final)} compounds"),
          ("Target genes (ChEMBL, PubChem BioAssay)", "done", f"{len(genes)} rows"),
          ("Pathways (STRING enrichment: KEGG, Reactome, WikiPathways)", "done", f"{int((prof.entity_type == 'pathway').sum())} rows"),
          ("Adverse events (openFDA FAERS)", "tested, NOT used in score", "chance-level and confounded, see Section 'Negative results'"),
          ("Enzyme / metabolism + individual differences (ClinPGx API, CYP-panel assays)", "done", f"{n_enz_rows} enzyme rows for {n_enz_comp} compounds; {n_pgx_rows} ClinPGx PGx records for {n_pgx_comp} compounds; {int((S.mechanism_score > 0).sum())} pairs have a documented enzyme mechanism"),
          ("Pharmacological classes (PubChem / MeSH)", "done, reported SEPARATELY (never in the score)",
           f"{int((mcov.has_classes == 'yes').sum())}/{len(mcov)} compounds, {len(mcls)} class rows; "
           f"pre-specified CNS-depressant rule reaches AUROC {f(cls_sed[0])} on the sedation pairs that the score misses (section 16). Partly circular: report with that caveat"),
          ("AOP-Wiki key events", "collected twice, NOT used in score",
           "stressor route rejected on coverage (section 12); MIE-gene route gave 41/49 compounds but its 4 candidates were rejected on direction of effect (sections 13, 14). Report as a negative result, not as a missing layer"),
          ("Disease gene sets (GEO: GSE174409 OUD, GSE87194 schizophrenia, GSE101521 depression)", "NOT collected" if dis_n == 0 else "done", f"{dis_n} rows; no neurotoxicity-exposure set"),
          ("CTD (curated chemical-gene interactions, direct actions only)", "done", f"{n_ctd_rows} rows for {n_ctd_comp} compounds; downloaded manually under CTD non-commercial terms; the bot check was never bypassed. PUT THIS PROVENANCE IN THE CTD CITATION LINE, NOT IN THE BODY: a sentence about what entered the score should say what the rows are, not who fetched them"),
          ("Final pairs frozen (skill/findings/final_pairs.csv)", "done" if fp.exists() else "NOT yet", "")]

# ---------------- direction of effect (experiment/24)
pdg = pd.read_csv(D / "pair_direction_gene.csv")
pds = pd.read_csv(D / "pair_direction_summary.csv")

# ---------------- AOP-Wiki MIE-gene route (experiment/22, 23)
ag = pd.read_csv(D / "aop_event_genes.csv")
au = pd.read_csv(D / "aop_mie_unmapped.csv")
ae_ = pd.read_csv(D / "aop_compound_entry.csv")
ap = pd.read_csv(D / "aop_convergence_pairs.csv")
asp = pd.read_csv(D / "aop_candidate_species.csv").fillna("")
mie_key = ae_.groupby("compound").apply(
    lambda g: set(zip(g.aop_id, g.mie_event_id)), include_groups=False).to_dict()
ap["same_mie"] = [bool(mie_key.get(a, set()) & mie_key.get(b, set()))
                  for a, b in zip(ap.compound_a, ap.compound_b)]
aop_human = {str(r.aop_id) for r in asp.itertuples()
             if "human" in str(r.taxonomic_applicability).lower()
             or "homo sapiens" in str(r.taxonomic_applicability).lower()}
ap_blind = ap[ap.blind_spot_candidate == "yes"]
ap_blind_h = ap_blind[[all(x in aop_human for x in str(s).split("; "))
                       for s in ap_blind.aops]]
n_ev_mapped = int(ag[ag.status == "mapped"].event_id.nunique())
n_ev_mol = n_ev_mapped + int(au[au.reason.str.contains("no event components|no PR protein object",
                                                       regex=True)].event_id.nunique())

# ---------------- AOP-Wiki coverage (experiment/21_aop_wiki.py)
aop_cov = pd.read_csv(D / "aop_compound_coverage.csv")
aop_links = pd.read_csv(D / "aop_compound_aops.csv")
aop_have = set(aop_cov.loc[aop_cov.in_aopwiki == "yes", "compound"].str.lower())
n_aop_comp = len(aop_have)
n_aop_links = len(aop_links)
n_aop_distinct = aop_links.aop_id.nunique()
aop_by_arm = {a: int((g.in_aopwiki == "yes").sum()) for a, g in aop_cov.groupby("arm")}
n_aop_pairs = int(sum(nm(a).lower() in aop_have and nm(b).lower() in aop_have
                      for a, b in zip(S.compound_a, S.compound_b)))
n_aop_known_both = int(sum(a.lower() in aop_have and b.lower() in aop_have
                           for a, b in zip(k.name_a, k.name_b)))

L = (["# Fact sheet (GENERATED by skill/scripts/build_fact_sheet.py - do not edit)", "",
     "Every number below comes from a file in data/ or experiment/results/. Quote only these numbers.", "",
     "## 1. Layer status", "",
     # 49 compounds were SELECTED but only 48 were SCORED: cyphenothrin passed the
     # selection rule on its mouse/rat gene count and has no human gene at all, so the
     # human-only primary analysis drops it. C(48,2) = 1128, which is the pair count
     # everywhere. Left unsaid, a reader works out C(49,2) = 1176 and finds a hole; a
     # reviewer did, and could not tell whether the scores had been computed on the
     # wrong N. State both numbers and the reason.
     f"**Compounds selected vs scored** (say BOTH in the report, with the reason). Selected into the final pool: **{len(cf)}**. Actually scored: **{_n_scored}**, giving C({_n_scored},2) = **{len(S)}** pairs. The difference is {_unscored_txt}: it entered the pool on its mouse/rat gene count, has no human target gene, and the primary analysis is human-only. So N in the IDF formula is {_n_scored}, not {len(cf)}. A report that writes \"{len(S)} pairs from {len(cf)} compounds\" with no explanation invites the reader to compute C({len(cf)},2) = {len(cf)*(len(cf)-1)//2} and conclude the scores are wrong.", "",
     "**Database count for the abstract** (report_spec section 1 asks for a count, so it is fixed here rather than left to the writer). Distinct public sources actually USED - INCB, WHO ATC, PubChem (compound records, BioAssay and MeSH pharmacological classification), NCBI Gene, ChEMBL, STRING, ClinPGx, CTD, GEO, PubMed, FDA/DailyMed labels, WHO documents: **12**. "
     "Queried but NOT used in any result: openFDA FAERS and AOP-Wiki - 2, both reported as negative results. Use 12 in the abstract and name the two rejected ones in Limitations.", "",
     "| Layer | Status | Note |", "|---|---|---|"] + [f"| {a} | {b} | {c} |" for a, b, c in status] + [
     "", "A layer marked NOT collected / NOT used must be named in Limitations and must not be described as part of the results.", "",
     "## 2. Compounds", "",
     f"- Final list: {len(final)} compounds = {', '.join(f'{v} {k_}' for k_, v in arm_n.items())} (`data/compounds_final.csv`).",
     f"- Scored with human genes: {len(set(S.compound_a) | set(S.compound_b))} compounds, {len(S)} pairs. "
     f"No human gene after the potency filter (excluded from scoring): {', '.join(nm(c) for c in no_human)}.",
     "- Names by arm:"] + [f"  - {a}: {', '.join(final[final.arm == a].name)}" for a in ("narcotic", "psychotropic", "psychiatric", "pesticide")] + [
     "", "## 3. Selection funnel (Fig. 1)", "",
     f"- INCB rows with a PubChem CID: {len(inc_pool)} unique CIDs; mixtures removed (cannabis, opium, poppy, coca leaf): {mixtures}; single compounds {len(inc_pool) - mixtures}.",
     f"- Enough data (one database >= 10 genes and the other >= 5): {len(inc_all)}; structure groups: {inc_all.group.nunique()}; kept (max 2 per group): {len(inc_sel)}.",
     f"- Psychiatric (WHO ATC N05A/N06A): {n_psy_pool} resolved to a CID; enough data {len(ps_el)}; structure groups {ps_el.group.nunique()}; kept 1 per group, top 12 = {arm_n.get('psychiatric')}.",
     f"- Pesticides (course list): {n_pest_pool} with a CID; PubChem genes >= 10: {arm_n.get('pesticide')}.",
     "- Structure grouping: Morgan fingerprint radius 2, 2048 bits, Tanimoto distance, average linkage; cut 0.7 (INCB) and 0.8 (psychiatric).",
     "- All thresholds (10, 5, 0.7, 0.8, cap 2) are the authors' choices, not taken from the literature.", "",
     "## 4. Extracted records (Table 1, Fig. S1)", "",
     "COPY THE TABLE BELOW INTO THE REPORT AS Table 1, EVERY ROW. It must name every database whose",
     "rows enter the pair score, not only the target-gene ones: a Table 1 with three rows understates",
     "the database diversity. Counts come straight from the profile files.", "",
     _table1(), "",
     f"- Target-gene rows: {len(genes)} (ChEMBL {int((genes.source_db == 'ChEMBL').sum())}; PubChem BioAssay {int((genes.source_db == 'PubChem BioAssay').sum())}). Pathway rows: {int((prof.entity_type == 'pathway').sum())}.",
     f"- Median distinct genes per compound by arm: " + ", ".join(f"{a} {v:.0f}" for a, v in med_genes.items()) + ".",
     "- Evidence tiers (rows): " + "; ".join(f"{db}: " + ", ".join(f"tier {t}={n}" for t, n in row.items() if n) for db, row in tier.iterrows()) + ".",
     "- PubChem rule: active with potency <= 10 uM = tier 1; active without potency = tier 2; potency > 10 uM dropped.",
     f"- Hub genes removed in the 'no-hub' run (present in >= 25% of compounds): {len(hubs)} ({', '.join(hubs[:15])}{' ...' if len(hubs) > 15 else ''}).",
     "- PubChem BioAssay contains ChEMBL records, so agreement of the two sources is NOT independent confirmation.", "",
     "## 5. Pair scores (Fig. 2)", "",
     "- score = 0.4 x target weighted-Jaccard + 0.3 x pathway weighted-Jaccard + 0.3 x mechanism; weights renormalised over layers that have data "
     "(target 0.571, pathway 0.429, mechanism 0) for the MAJORITY of pairs, which have no documented enzyme relation. Where one exists the score becomes 0.7 x score_base + 0.3 x mechanism - see section 9 and its CIRCULARITY WARNING; `score_noenzyme` is the enzyme-free, independent score. Entity weights = evidence weight x IDF.",
     f"- Pairs with target-overlap FDR < 0.05: {q_all} (all genes), {q_nohub} (hub genes removed). Robust (top 100 in both runs): {robust}.",
     "- The hypergeometric background is the union of observed genes (~400, pharmacologically biased), so p-values are optimistic; rely on ranks and the no-hub run.",
     "", "Top 10 pairs by score:", "", "| pair | score | shared targets | shared pathways | robust |", "|---|---|---|---|---|"] + [
     f"| {r.pair} | {f(r.score, 3)} | {int(r.shared_targets)} | {int(r.shared_pathways)} | {bool(r.robust)} |" for r in top.itertuples()] + [
     "", f"Robust pairs between different arms (red boxes in Fig. 2), {len(cross)} total, strongest first:", "", "| pair | score | shared targets | shared pathways |", "|---|---|---|---|"] + [
     f"| {r.pair} | {f(r.score, 3)} | {int(r.shared_targets)} | {int(r.shared_pathways)} |" for r in cross.sort_values('score', ascending=False).head(10).itertuples()] + [
     "", "## 6. Validation against documented interactions (Fig. 5)", "",
     f"- Reference list `data/known_interactions.csv`: {len(k)} pairs ({int((k.category == 'PD').sum())} pharmacodynamic, {int((k.category == 'PK').sum())} metabolic). "
     "Sources were searched but only partly verified (see status counts below); the report must cite the URLs in the CSV and say which pairs are class-level only.",
     "- Metric: AUROC of documented pairs vs all other pairs (other pairs include unknown interactions, so AUROC is conservative). 0.5 = chance.", "",
     "| score | PK AUROC (p) | PD AUROC (p) |", "|---|---|---|"] + [
     f"| {c} | {f(val[(c, 'PK')][0])} ({val[(c, 'PK')][1]:.1g}) | {f(val[(c, 'PD')][0])} ({val[(c, 'PD')][1]:.2g}) |" for c in ("target_wjaccard", "pathway_wjaccard", "score_noenzyme", "mechanism_score", "score", "score_nohub")] + [
     f"", f"- n: PK {val[('score', 'PK')][2]}, PD {val[('score', 'PD')][2]} (as scored pairs).", "",
     "Median percentile of the combined score per mechanism group (1.0 = best of all pairs):", "", "| mechanism | n | median percentile |", "|---|---|---|"] + [
     f"| {m} | {int(r.n)} | {f(r.median_percentile)} |" for m, r in mech.iterrows()] + [
     "", "Source check of the reference list (`verification_status`, searched 2026-12-14; details, URLs and PubMed IDs per pair in the CSV): "
     f"verified (drug-specific label or paper) {nst.get('verified', 0)}, class-level (official warning or study covers the drug class, not the named pair) {nst.get('class-level', 0)}, "
     f"secondary-only {nst.get('secondary-only', 0)}, not found {nst.get('not-found', 0)}.", "",
     f"A PubMed source search over all {len(k)} pairs (experiment/25, 26) looked for a paper naming BOTH drugs. "
     f"{n_pmid} pairs now carry a PubMed ID with a full bibliographic record fetched from PubMed rather than typed from memory; "
     "the remaining pairs rest on the class-level documents already cited. Statuses changed for five pairs: MDMA + paroxetine not-found -> verified "
     "(a controlled human study of exactly that pair); MDMA + sertraline, MDMA + phenelzine and paroxetine + haloperidol not-found -> class-level; "
     "and paroxetine + aripiprazole class-level -> verified (the aripiprazole label names paroxetine). "
     "**The honest result of that search is itself a limitation: for the additive-sedation pairs no pair-specific primary study was found, so that part of the answer key is class-level by nature, "
     "and the PD AUROC is measured against regulatory class labels rather than against pair-specific evidence.** The AUROC values did not change, because the pairs did not change - only their evidence grades did.", "",
     "The source DOCUMENTS were then opened one by one (`data/known_interaction_documents.csv`), not just their URLs. State all of this in Limitations:", "",
     "- The FDA 2016 opioid + benzodiazepine action was read and CONFIRMED: on 31 August 2016 the FDA required class-wide boxed warnings and Medication Guides for prescription opioid analgesics, opioid-containing cough products and benzodiazepines (nearly 400 products), naming extreme sleepiness, respiratory depression, coma and death. It names example drugs, never individual pairs.",
     "- Two URLs stored in the answer key are DEAD: the 2016 Drug Safety Communication itself (HTTP 404; the FDA marks it ARCHIVED) and the FDA CYP2D6 page (HTTP 404). Live replacements are in the document table. Cite the live URLs with the access date 2026-12-14.",
     "- Scope caveat: the FDA action applies to US-marketed products, but dextropropoxyphene was withdrawn in the US and nordazepam is not US-marketed, so two of our compounds sit outside the document cited for their pairs.",
     "- The WHO piperonyl-butoxide document (8 June 2021) says PBO inhibits the oxidative and esterase-based metabolism of pyrethroids, prolonging their INSECTICIDAL action. It never writes 'cytochrome P450' (the words cytochrome, P450 and oxidase do not occur in it), and the rest is a human EXPOSURE assessment for treated nets, not a human interaction study. Our mechanism wording 'CYP inhibition' is therefore an interpretation, and these 7 pairs stay secondary-only.",
     "- The phenelzine (NARDIL) and meperidine (DEMEROL) labels both name the other drug, so pethidine + phenelzine is drug-specific, not class-level. The aripiprazole (ABILIFY) label names fluoxetine AND paroxetine as the CYP2D6 inhibitors requiring a dose cut, which upgraded paroxetine + aripiprazole to verified.",
     "- The phenobarbital label supports additive CNS depression but never writes 'benzodiazepine' (it says alcohol or other CNS depressants), so those 4 pairs stay class-level.",
     "- **A mis-citation in our own answer key, found by reading the document, and since repaired:** all six QT pairs cited the methadone label; it names neither drug in three of them (haloperidol + chlorpromazine, haloperidol + citalopram, chlorpromazine + citalopram). On 2026-12-15 each of the six was re-cited from the label most relevant to it, read in full. That did NOT give all six a label naming both drugs, and the grades say which is which: the CELEXA (citalopram) label names BOTH methadone and chlorpromazine in its list of QTc-prolonging drugs to avoid and states that concomitant use 'can cause additional QT prolongation compared to the use of CELEXA alone', so methadone + citalopram and chlorpromazine + citalopram moved class-level -> verified; the haloperidol label warns against concomitant QTc-prolonging drugs without naming any of them, so the three haloperidol pairs stay class-level. A further finding: FOUR US chlorpromazine labels (Amneal, Chartwell, Henry Schein, Aurobindo) were searched and contain NO QT, torsades or ECG statement at all, so chlorpromazine's QT attribution rests on the CELEXA label naming it, not on its own labelling. Grades moved verified 13 -> 15, class-level 40 -> 38; no AUROC in the report changed (the PD 'verified only' subset went n=9 -> 11, AUROC 0.81 either way).", ""
     "- **An error of ours that a document corrected:** MDMA + fluoxetine was briefly downgraded to class-level because the PubMed search missed the relevant paper. The study cited in the answer key turned out to be a controlled human study of exactly that pair (Tancer and Johanson 2007, PMID 17047932: fluoxetine attenuated most positive subjective effects of MDMA). It was restored to verified, and it adds a third SSRI to the human evidence that SSRIs BLUNT MDMA - the evidence against our own direction label for MDMA pairs (section 14).", "",
     "Combined-score AUROC by evidence quality of the reference pairs (n = pairs; top10% = pairs ranked in the top 10% of all pairs; chance = 10%):", "",
     "| reference subset | PK AUROC (p), n, top10% | PD AUROC (p), n, top10% |", "|---|---|---|"] + [
     f"| {n} | " + " | ".join("n/a (n<3)" if v is None else f"{f(v[0])} ({v[1]:.2g}), n={v[2]}, {v[3]}" for v in (pk, pd_)) + " |" for n, pk, pd_ in subval] + [
     "", f"Split of the PD pairs: sedation pairs (opioid/barbiturate + benzodiazepine, {pd_s[2]} pairs) AUROC {f(pd_s[0])}; serotonergic, MAOI and QT pairs ({pd_ns[2]} pairs) AUROC {f(pd_ns[0])} (p {pd_ns[1]:.2g}), top10% {pd_ns[3]}. "
     "The SAME split on `score_noenzyme`, which is what the Fig. 5 take-away quotes because that is the independent score: sedation " + f(pd_s_ne[0]) + ", serotonergic/MAOI/QT " + f(pd_ns_ne[0]) + "; and PK on verified+class-level pairs without the piperonyl-butoxide rows " + f(subval_ne[1][1][0]) + ". So the PD failure is concentrated in additive-sedation pairs (the two drugs act on different targets: opioid receptors vs GABA-A); pairs that share serotonin or monoamine targets are ranked well. All these pairs are class-level or verified, but the split was chosen after seeing the data (exploratory).", "",
     "Note: the 7 piperonyl-butoxide pairs HOLD THE PK RESULT DOWN, they do not prop it up - dropping them raises PK AUROC from 0.83 to 0.92. They also have the weakest sources. But without them PK has only 7 pairs and the estimate is unstable. State this in the report.",
     "", "Interpretation: shared-gene evidence (and the enzyme layer) separates metabolic (CYP) pairs, but not pharmacodynamic pairs. Do not claim the score predicts interactions in general.",
     "", "## 7. Disease gene sets and overlap with drug targets", "",
     "Three GEO bulk RNA-seq case-control series (human postmortem brain, downloaded with the user's permission; files listed in `data/provenance_log.csv`). "
     "Each was analysed separately with PyDESeq2 (covariates in `experiment/15_geo_deg.py`); a gene is a disease gene if |log2FC| >= 1 and FDR <= 0.05. Microarray and RNA-seq were not merged.", "",
     "| context | series | cases / controls | genes tested | FDR <= 0.05 | + |log2FC| >= 1 | FDR <= 0.1 |", "|---|---|---|---|---|---|---|"] + [
     f"| {r.condition}, {r.region} | {r.series} | {r.n_case} / {r.n_control} | {r.n_tested} | {r.n_fdr05} | {r.n_selected} | {r.n_fdr10} |" for r in dsum.itertuples()] + [
     "", "Consistency check: the GSE101521 GEO summary reports 35 genes at adjusted P < 0.1 for depression; this re-analysis finds "
     f"{int(dsum.set_index('context').loc['MDD_BA9_GSE101521', 'n_fdr10'])} at FDR <= 0.1 (similar order of magnitude, not identical pipeline).",
     "- The schizophrenia set (GSE87194) has NO gene passing FDR <= 0.05; do not describe schizophrenia-related overlap.",
     "- No dataset is a toxicant- or drug-exposure experiment: opioid use disorder samples reflect drug exposure, comorbidity and medication together.", "",
     "Overlap of drug targets with disease genes. Universe = compound-profile human genes that were also tested in the dataset:", "",
     "| context | universe genes | disease genes inside universe |", "|---|---|---|"] + [
     f"| {c} | {int(r.universe_genes)} | {int(r.disease_genes_in_universe)} |" for c, r in duni.iterrows()] + [
     "", f"- Pair level (hypergeometric, {len(dP)} pair x context tests): {int((dP.overlap_p < .05).sum())} tests with p < 0.05 (about {len(dP) * 0.05:.0f} expected by chance, no correction). "
     "Pair tests are not independent (the same one or two genes recur), so these p-values must not be presented as evidence.",
     f"- Compound level (BH within context): {int((dC.overlap_q < .05).sum())} of {len(dC)} compound x context tests have q < 0.05. Smallest raw p-values:", "",
     "| compound | context | targets tested | disease genes hit | p | q | genes |", "|---|---|---|---|---|---|---|"] + [
     f"| {r.name} | {r.context} | {int(r.n_targets_tested)} | {int(r.n_in_disease_set)} | {r.overlap_p:.3f} | {r.overlap_q:.2f} | {r.genes} |" for r in d_top.itertuples()] + [
     "", "Interpretation: the disease layer is descriptive. Individual genes (ADRA2A, HTR1A in opioid use disorder nucleus accumbens; CCL2, SELE, CXCL8, THBD, PLAUR in depression or OUD DLPFC) can be named as shared "
     "target-disease links, but no compound or pair shows enrichment that survives multiple-testing correction. The report must not claim a neuropsychiatric link for the final pairs beyond naming these genes.",
     "", "## 8. Negative results (state them in the report)", "",
     f"- Adverse-event layer (openFDA FAERS): only {ae['n_comp']} of {len(final)} compounds have a FAERS name (illicit substances and pesticides do not). "
     f"AE-term similarity AUROC: PD {f(ae['pd'])}, PK {f(ae['pk'])} ({ae['n_pairs']} pairs). Correlation of AE similarity with co-reporting (drugs listed in the same report): Spearman {f(ae['rho'])}. "
     "Not used in the score.",
     "- Pathway layer: shared pathways are generic CNS terms (neuroactive ligand-receptor interaction, serotonergic synapse, ADHD/autism...) and did not improve pharmacodynamic pairs.",
     "- CTD's automated access is protected by a bot check and was not bypassed; the user downloaded the data manually instead. Target-set Jaccard clustering of compounds was degenerate and was replaced by structure clustering.",
     "- Cheng, Kovacs, Barabasi 2019 (Nat Commun 10:1197) report that shared targets do not predict therapeutic drug combinations: our score is a hypothesis-prioritisation tool, not a validated predictor.", ""
     "", "## 9. Enzyme layer and individual differences (ClinPGx)", "",
     f"- {n_in_clinpgx} of {len(final)} compounds resolve to a ClinPGx chemical (illicit substances and pesticides mostly do not); {n_pgx_comp} have at least one PGx record ({n_pgx_rows} records: clinical annotations, CPIC/DPWG guidelines, drug-label annotations). "
     "ClinPGx evidence levels: 1A-1B high, 2A-2B moderate, 3 low, 4 preliminary (level 4 is ignored).",
     f"- Enzyme rows in the score: `substrate_of` from ClinPGx (guideline/label or level 1A-2B = tier 1; level 3 with Metabolism/PK or Dosage = tier 2) and `inhibits` from tier-1 activity on the 5 CYP-panel isoforms (CYP1A2, 2C9, 2C19, 2D6, 3A4). {n_enz_rows} rows, {n_enz_comp} compounds.",
     "- The 92 enzyme rows are NOT all ClinPGx. Split by source: " + ", ".join(f"{db} {len(g)} rows / {g.compound_id.nunique()} compounds" for db, g in pd.read_csv(D / "profiles_enzymes.csv").groupby("source_db")) + ". Do not write that the enzyme layer came from ClinPGx alone.",
     f"- Mechanism score: 1.0 if one compound inhibits an enzyme that metabolises the other, 0.5 if both are substrates of the same enzyme. {int((S.mechanism_score == 1).sum())} pairs score 1.0 and {int((S.mechanism_score == 0.5).sum())} score 0.5 (of {len(S)}).",
     "- Score rule: score = score_base (target + pathway, renormalised) unless a mechanism exists, then 0.7 x score_base + 0.3 x mechanism. A missing mechanism never lowers a pair (no data is not no interaction). `score_noenzyme` is the old score without this layer.",
     "- CIRCULARITY WARNING: enzyme data come from drug-label-based sources (ClinPGx, labels) and the reference list of documented interactions is also label-based, so the PK validation of `score` is NOT independent. Quote `score_noenzyme` as the independent test and `score` as the knowledge-assisted one (see Section 6).",
     "- Limitations: ClinPGx lists a gene when variation changes exposure; it does not list every substrate. 'inhibits' is inferred from assay activity (binding could be non-inhibitory). Pesticide substrates are unknown (they are metabolised by CYPs and esterases not covered by ClinPGx), so piperonyl butoxide + pyrethroid has mechanism 0 even though it is a documented synergist.", "",
     "Top pairs with a documented enzyme mechanism (strongest first):", "", "| pair | score | score without enzyme layer | note |", "|---|---|---|---|"] + [
     f"| {r.pair} | {f(r.score, 3)} | {f(r.score_noenzyme, 3)} | {clean_note(r.mechanism_note)} |" for r in mech_top.itertuples()] + [
     "", "Individual differences (pharmacogenomics): compounds with a CPIC/DPWG guideline and the genes involved:", "",
     "| compound | guideline genes |", "|---|---|"] + [f"| {k_} | {v_} |" for k_, v_ in sorted(guided.items())] + [
     "", f"Full table with the strongest evidence per compound-gene pair: `report/tables/table_pgx.md` ({len(pgx_tab)} rows).", 
     f"The table lists {pgx_tab.name.nunique()} compounds, not {n_pgx_comp}: a row is kept only if its strongest evidence is a guideline or a drug label, or the gene is in a pharmacogene family (CYP, UGT, ABC, SLC, HLA, DPYD, COMT, HTR, DRD, OPRM). chlorpromazine and pethidine have ClinPGx records but nothing that passes that filter, so the two counts are both right - say which one you mean.",
     "Interpretation for the report: a CYP2D6 or CYP2C19 inhibitor can make a normal metaboliser behave like a poor metaboliser (phenoconversion), so the same pair can be more or less hazardous depending on the person's genotype and co-medication. This is a hypothesis about individual differences; no doses or clinical advice.",
     "", "## 10. CTD layer (Comparative Toxicogenomics Database)", "",
     f"- Source: CTD Batch Query 'chemical-gene interactions, curated', exact terms, downloaded by the user from ctdbase.org (non-commercial terms; cite CTD). Human rows only; {n_ctd_rows} compound-gene rows for {n_ctd_comp} compounds went into the score (tier 2).",
     f"- Only direct interactions (binding, activity, reaction, response to substance, metabolic processing, transport/uptake, synthesis, hydrolysis...) are scored. {n_ctd_expr} human rows that only describe changes in expression, secretion, phosphorylation, methylation or co-treatment were set aside (`data/ctd_expression_only.csv`), "
     "to keep the CTD genes closer to 'direct chemical-gene relations' and stop a few large transcriptome studies from supplying most genes of some compounds (e.g. phenobarbital 1,225 human genes before filtering, 29 after). No paper was found that tests this exact filter; CTD itself separates expression from binding/activity actions, but this is the authors' choice. "
     f"Sensitivity (run 2026-12-14, data/ctd_filter_sensitivity.csv): adding the expression-only rows back as tier 3 changes the ranking very little (Spearman {cs.spearman_vs_used[1]:.3f}, top-50 overlap {int(cs.top50_shared_with_used[1])}/50) and does not change validation (PK AUROC {cs.PK_auroc_noenzyme[0]:.2f} vs {cs.PK_auroc_noenzyme[1]:.2f}), but it raises the number of pairs with target FDR < 0.05 from {int(cs['pairs_fdr_lt_0.05'][0])} to {int(cs['pairs_fdr_lt_0.05'][1])}. So the filter is a precaution, not a decisive step; do not claim it was needed to avoid hub artefacts. "
     "CTD genes are 'chemical-related genes', not necessarily binding targets.",
     f"- CTD genes per compound after filtering: median {int(ctd_genes_n.median())}, max {int(ctd_genes_n.max())}. Not in CTD or no human interaction: 2C-B, amineptine, cyphenothrin (not found), levorphanol and mescaline (no human gene).",
     f"- Sensitivity (with vs without CTD genes): Spearman rank correlation of the pair score {f(rho_ctd, 3)}; top-50 pairs shared {top50}/50; robust pairs kept {rob_kept}, new {rob_new}, lost {rob_lost} (i.e. {rob_kept}+{rob_lost}={rob_kept + rob_lost} robust WITHOUT CTD, {rob_kept}+{rob_new}={rob_kept + rob_new} WITH it - the {rob_kept + rob_new} of section 5; the three numbers are not meant to sum). The ranking is stable, so CTD adds coverage and evidence for existing pairs more than it creates new ones.",
     "- Limitation: CTD curation depends on how much each chemical has been studied, so well-studied compounds (cocaine, clozapine, deltamethrin) get more genes than rarely studied ones.", "",
     "## 11. Overlap with curated disease gene sets (CTD gene-disease)", "",
     "Five CTD disease pages (direct evidence only): Opioid-Related Disorders, Substance-Related Disorders, Major Depressive Disorder, Schizophrenia, Neurotoxicity Syndromes. "
     "Disease gene = direct evidence (marker/mechanism or therapeutic) only; inferred rows ignored. Analysis fixed BEFORE looking at results (`experiment/20_ctd_disease_overlap.py`): compound target genes from ChEMBL+PubChem (independent of CTD), "
     "universe = all human target genes of the 49 compounds, hypergeometric test, BH over compounds x diseases. The `nonpesticide_universe` variant was added AFTER seeing the main result (exploratory) to test the confound that psychoactive drugs target brain genes and pesticides do not.", "",
     "| disease | direct disease genes | of which in the universe |", "|---|---|---|"] + [
     f"| {r.disease} | {int(r.n_disease_genes_direct)} | {int(r.n_disease_genes_in_universe)} of {int(r.n_universe)} |" for r in cd_sets[cd_sets.variant == "profiles_only"].itertuples()] + [
     "", f"Main result: {len(cd_sig)} of {len(cd_main)} compound-disease tests have BH q < 0.05 (about {0.05 * len(cd_main):.0f} p < 0.05 would be expected by chance; {int((cd_main.p < 0.05).sum())} observed). None of the pesticides is significant. With the non-pesticide universe: {len(cd_np)} significant.", "",
     "| disease | compound | target genes | in disease set (expected) | q | disease genes among its targets |", "|---|---|---|---|---|---|"] + [
     f"| {r.disease} | {r.name} | {int(r.n_targets)} | {int(r.n_in_disease)} ({r.expected:.1f}) | {r.q:.3f} | {r.genes.replace(';', ', ')} |" for r in cd_sig.itertuples()] + [
     "", f"Pair level (shared target genes of a pair inside a disease set): {int((cd_pair_main.p < 0.05).sum())} of {len(cd_pair_main)} pair-disease tests have p < 0.05 (about {0.05 * len(cd_pair_main):.0f} expected), {int((cd_pair_main.q < 0.05).sum())} have q < 0.05. Use it only to annotate final pairs with disease context.",
     "Interpretation: the enrichment is carried by well-known aminergic and opioid genes (dopamine, serotonin, histamine, muscarinic and opioid receptors, SLC6A4), i.e. antidepressants, antipsychotics, psychedelics and methadone hit genes that the literature already links to substance use, depression and schizophrenia. "
     "This behaves like a positive control for the target profiles, not like evidence for a drug-drug interaction. Do not call it a discovery.",
     "Biases to state: curated sets favour well-studied genes and well-studied drugs have well-studied targets; the same literature feeds CTD and ChEMBL/PubChem; CTD chemical genes were NOT used here because adding them is circular (cocaine: 41 of 56 genes in the Substance-Related set).",
     "Contrast with the GEO expression layer (Section 7): none of the drug target sets overlaps significantly with genes that change in postmortem brain, so the curated link is about known disease genes, not about expression changes.",
     "", "## 12. AOP-Wiki (attempted, not usable: coverage)", "",
     "Motivation: the score cannot see 'pharmacodynamic overlap' interactions, where two compounds hit different receptors but converge on one organism-level outcome (opioid + benzodiazepine -> respiratory depression). "
     "An Adverse Outcome Pathway encodes exactly that missing link (molecular initiating event -> key events -> adverse outcome), so two compounds whose AOPs share a key event would show effect-level convergence without gene overlap. "
     "Checked with `experiment/21_aop_wiki.py` via the public AOP-Wiki JSON API (aopwiki.org, read 2026-12-14; 884 stressors, 598 AOPs indexed).", "",
     f"- Coverage: {n_aop_comp} of {len(final)} compounds are registered as AOP-Wiki stressors ("
     + ", ".join(f"{a} {v}/{int((final.arm == a).sum())}" for a, v in aop_by_arm.items())
     + "). No narcotic is covered at all.",
     f"- Those compounds give {n_aop_links} compound-AOP links over {n_aop_distinct} distinct AOPs. "
     f"Pairs in which BOTH compounds have an AOP: {n_aop_pairs} of {len(S)} ({100 * n_aop_pairs / len(S):.1f}%). "
     f"Of the {len(k)} documented interacting pairs, {n_aop_known_both} have both compounds covered (4 of them are piperonyl butoxide + pyrethroid, i.e. the weakest-sourced group).",
     "- The only key events shared by more than one of our compounds belong to the SSRI AOPs (fluoxetine, fluvoxamine, sertraline), and they are shared through the molecular initiating event 'inhibition of the serotonin transporter (5-HTT/SERT)' - a shared *target*, which the gene-overlap score already finds. "
     "Those AOPs are ecotoxicological (mussel valve movement, spawning, population growth rate), not human neurology, so they add no human effect-level link.",
     "- Decisive check: AOP-Wiki does contain the events 'Respiratory distress/arrest' (AOP 16 acetylcholinesterase inhibition; AOP 94 sodium channel inhibition) and 'N/A, sedation' (AOP 99 histamine H2 antagonism), but none of these AOPs runs through opioid or GABA-A receptors and none lists our compounds as stressors. "
     "The pathway needed to connect an opioid and a benzodiazepine at the effect level is simply not in the database.",
     "- Conclusion for the report: AOP-Wiki was tried (it is the recommended resource for this kind of question) and is reported as a negative result. The blind spot measured in Section 6 (additive-sedation pairs, AUROC below chance) could not be repaired with it. "
     "Outputs kept: `data/aop_compound_coverage.csv`, `data/aop_stressor_matches.csv`, `data/aop_compound_aops.csv`, `data/aop_compound_events.csv`.",
     "", "## 13. AOP-Wiki, second attempt: entering through the gene (experiment/22, 23)", "",
     "Section 12 entered AOP-Wiki through its stressor lists and failed on coverage. This second attempt enters through the GENE instead, which does not require our compounds to be registered: "
     "a compound 'enters' a molecular initiating event (MIE) when one of its human target genes is the protein of that MIE; the AOP's key-event relationships are then walked downstream to get the compound's effect set. "
     "A pair whose compounds share NO target gene but whose effect sets intersect is exactly the class the pair score is blind to. Criteria fixed before results were seen.", "",
     f"- This recovers coverage: {ae_.compound.nunique()} of {len(final)} compounds enter at least one AOP (vs 11 of {len(final)} by the stressor route), with all four compound classes represented, over {ae_.aop_id.nunique()} AOPs.",
     f"- Gene mapping (`22_aop_mie_genes.py`): of 1,966 AOP-Wiki events, 1,169 are molecular or cellular; only {n_ev_mapped} of them carry a Protein Ontology object that resolves to a human gene ({ag[ag.status == 'mapped'].gene.nunique()} distinct genes). "
     f"{int((au.reason == 'no event components').sum())} events have no event components at all and {int((au.reason == 'no PR protein object').sum())} have components but no protein object (e.g. event 1353 'Binding to voltage-gated sodium channel' carries only a GO process), "
     f"and {int((ag.status != 'mapped').sum())} protein terms had no human descendant in the Protein Ontology. "
     f"These are ROW counts in `data/aop_mie_unmapped.csv` ({len(au)} rows over {au.event_id.nunique()} events: an event with two protein terms gets a row per term, and a few events map through one term while another fails). "
     f"Do not add them up and expect 1,169 - count events, not rows. Mapping used PR -> human descendant (PR:<UniProt accession>, label '... (human)') -> UniProt gene symbol; protein names were never guessed.", "",
     f"- Result: {len(ap)} pairs share a downstream event, but {int(ap.same_mie.sum())} of them enter through the SAME MIE, i.e. they share a target and the pair score already finds them. Only {int((~ap.same_mie).sum())} pairs enter at genuinely different points, "
     f"and {len(ap_blind)} share no target gene at all - the blind-spot class. All {len(ap_blind_h)} of those sit on AOPs whose taxonomic applicability names human. "
     "They did not survive verification (see below), so the final count of usable effect-level candidate pairs from AOP-Wiki is ZERO.", "",
     "| pair | entry (compound -> MIE gene) | AOP | shared outcome | species |", "|---|---|---|---|---|"] + [
     f"| {r.compound_a} + {r.compound_b} | see `data/aop_compound_entry.csv` | {r.aops} | {clip(r.shared_effects, 90)} | {clip(asp.loc[asp.aop_id.astype(str) == str(r.aops).split('; ')[0], 'taxonomic_applicability'].iloc[0], 40)} |"
     for r in ap_blind_h.itertuples()] + [
     "", "**All four candidates were checked against the source assays and the literature on 2026-12-14 and all four FAILED on the direction of effect. Do not present them as findings.** "
     "AOP 58 is 'NR1I3 (CAR) SUPPRESSION leading to hepatic steatosis', so entry requires a compound that switches CAR off. "
     "In PubChem the three pesticides are the opposite: etofenprox, piperonyl butoxide and prallethrin are Active in CAR AGONIST assays (TOX21_CAR_LUC_Agonist; prallethrin's 4.27 uM value comes from ATG_PBREM_CIS, the phenobarbital-responsive-enhancer readout of CAR ACTIVATION) and Inactive or Inconclusive in every CAR antagonist assay. "
     "Published work agrees: piperonyl butoxide needs CAR to produce liver hypertrophy in mice and raises Cyp2b10, i.e. it activates CAR. "
     "Oxazepam likewise enters through the PPAR arm only as a PPARG ANTAGONIST (Active in AID 743191/743199, Inactive in every PPARG agonist assay), while the AOP's PPAR arm requires more PPAR signalling, not less; its ~5.6 uM antagonist-mode activity is also the classic cytotoxicity artefact (Judson 2016), the very thing the 10 uM filter was meant to catch.",
     "Why this happened, and why it belongs in the report: our profiles record only that a compound is 'active' at a gene, never whether it switches that gene's product ON or OFF, while an AOP's initiating event is defined by direction. "
     "This is the same agonist/antagonist problem already stated as a reason the effect layer is hard (morphine and naloxone both map to OPRM1). It is a limitation of the method, demonstrated here on a concrete case rather than asserted. "
     "Fixing it would need a direction-annotated activity source (e.g. ToxCast assay mode per call), which is future work.",
     "Clozapine keeps a literature-supported link to hepatic steatosis (a rodent study reports SREBP-, PPAR- and LXR-controlled genes up and hepatic triglyceride accumulation within 48 h, which matches this AOP's downstream key events), but its PPARG record here is tier 2 (one assay, no potency) and its entry direction is unverified, so it is not a candidate pair either.",
     "Equally important for the report: this route did NOT recover the sedation blind spot. No pair converges on respiratory depression or sedation. AOP-Wiki's 'Respiratory distress/arrest' sits only on acetylcholinesterase and sodium-channel pathways and its 'sedation' event only on a zebrafish histamine-H2 pathway, so the opioid + benzodiazepine gap stays open.",
     f"Caveats to state: entry genes are dominated by promiscuous targets (SLC6A4 {int((ae_.matched_genes == 'SLC6A4').groupby(ae_.compound).any().sum())} compounds, ADRA1A, HTR2C, KCNH2), which is why 425 of 431 pairs are trivial; "
     f"only {len(aop_human)} of the {len(asp)} AOPs behind any candidate name human in their taxonomic applicability, the rest being fish, molluscs or insects (`data/aop_candidate_species.csv`); and a shared downstream event means 'two routes to the same outcome', not a demonstrated interaction. "
     "A variant adding CTD chemical-gene rows is in `data/aop_convergence_pairs_withctd.csv` and is reported separately, never merged.",
     "", "## 14. Direction of effect for the top candidate pairs (experiment/24_pair_direction.py)", "",
     "Section 13 showed that `profiles.csv` records only that a compound is active at a gene, never whether it switches that gene's product on or off, and that this killed the AOP layer. "
     "Rebuilding every profile with direction was out of scope, so direction was looked up only for the shared genes of the top 12 cross-class robust pairs. "
     "Sources, strongest first: (0) hand-curated rows in `data/direction_curated.csv`, each carrying a verbatim quote from a document we hold - FDA labels and one PubMed abstract - added because the curated ChEMBL table covers only a drug's approved indications while an FDA label often states the receptor mechanism outright; (1) ChEMBL `mechanism` (curated action_type; the row hangs off either the molecule or its parent, so both are queried); (2) PubChem assay mode (whether the Active calls came from agonist-, antagonist- or releaser-named assays). Unresolved is reported as unknown; nothing was inferred from drug class.", "",
     "**The layer has three categories, not two: activates / blocks / releases.** The third one exists because MDMA and the amphetamines are carried BY a monoamine transporter and reverse it, so a blocker of that transporter STOPS them instead of adding to them - a fact three human SSRI + MDMA studies demonstrate, and one that a binary label cannot express. How two directions combine is stated explicitly in the script rather than inferred: activates+activates, blocks+blocks and releases+releases are SAME; activates+blocks and blocks+releases are OPPOSITE; activates+releases is left unresolved because a releaser and a receptor agonist do not act on the same axis.", "",
     f"- Coverage: {len(pdg)} (pair, shared gene) lookups, of which {int((pdg.verdict != 'unknown').sum())} resolved on both sides and {int((pdg.verdict == 'unknown').sum())} stayed unknown. Curated mechanisms are thin for illicit substances (LSD, psilocin, phencyclidine and mianserin have no ChEMBL mechanism row at all).",
     f"- Of the resolved ones, {int((pdg.verdict == 'same direction').sum())} push the shared gene the SAME way and {int((pdg.verdict == 'OPPOSITE').sum())} push it OPPOSITE ways.", "",
     "| pair | shared genes | same | opposite | unknown | reading |", "|---|---|---|---|---|---|"] + [
     f"| {r.pair} | {int(r.n_shared_genes)} | {int(r.same_direction)} | {int(r.opposite)} | {int(r.unknown)} | {r.interpretation} |"
     for r in pds.itertuples()] + [
     "", "Two readings matter for the report, because the task asks for combinations that become STRONGER **or WEAKER**:", "",
     "- **Stronger (additive) candidates:** " + ", ".join(
         f"**{r.pair_label}** ({int(r.dir_same)} shared genes where both compounds act the same way"
         + (f"; {r.robustness_caveat.split(chr(58),1)[1].strip()}" if isinstance(getattr(r, "robustness_caveat", ""), str) and r.robustness_caveat.strip() else "")
         + (f"; {r.class_caveat.split(chr(58),1)[1].strip()}" if isinstance(getattr(r, "class_caveat", ""), str) and r.class_caveat.strip() else "")
         + ")"
         for r in FP[FP.direction_verdict.str.startswith("potentiation")].itertuples())
     + ". Levorphanol is an opioid that is also an NMDA antagonist (PMID 3039122) and phencyclidine is the canonical NMDA channel blocker, so addition at that receptor is the mechanism; "
       "cocaine and mazindol both block the monoamine transporters. Both are hypotheses, and each carries the caveats quoted above - repeat them.",
     "- **Weaker (antagonising) candidates:** " + ", ".join(f"**{r.pair_label}**" for r in FP[FP.direction_verdict.str.startswith("attenuation")].itertuples())
     + ". " + ("Mixed (some shared targets add, others cancel): " + ", ".join(f"**{r.pair_label}**" for r in FP[FP.direction_verdict.str.startswith("mixed")].itertuples()) + ". " if len(FP[FP.direction_verdict.str.startswith("mixed")]) else "")
     + "Psilocin and LSD ACTIVATE 5-HT2A while mianserin and aripiprazole BLOCK it, so the 5-HT2A route in those pairs points to attenuation rather than potentiation (psilocin + mianserin stays MIXED overall: other shared genes of that pair point the other way); this is supported at class level by human studies in which the 5-HT2A antagonist ketanserin prevented the acute subjective effects of 200 ug LSD and, given after LSD, cut their duration from 8.5 h to 3.5 h without changing LSD pharmacokinetics. "
       "Our compounds are not ketanserin, so treat that as a mechanism-level, not a drug-level, confirmation. The mdma + sertraline attenuation rests on a different mechanism (transporter substrate blocked by an SSRI) and is backed by human studies of exactly that mechanism.",
     "Take these three lists from `final_pairs.csv`, never from memory: the membership changed once already when the direction layer was widened.", "",
     ] + ([
     "", "## 15. The frozen final pairs (experiment/05_freeze_findings.py)", "",
     "Four selection rules, applied in order; the report must state them instead of implying the pairs were chosen by eye:", "",
     "1. **robust** - top 100 in both the 'all' and the 'no-hub' ranking.",
     "2. **cross-class** - the two compounds come from different arms. Same-arm pairs score high trivially.",
     "3. **evidence** - score >= 0.1 and shared entities from at least 2 databases.",
     "4. **direction known** - at least one shared target gene whose direction of effect is established for BOTH compounds. "
     "Without it a pair cannot be called stronger or weaker. Direction was annotated only for the top 12 pairs surviving rules 1-3, so rule 4 selects from within those 12; it is a ranking cut-off, not a hand-picked list.", "",
     f"Funnel: {FUNNEL[0]} pairs -> robust {FUNNEL[1]} -> cross-class {FUNNEL[2]} -> evidence {FUNNEL[3]} "
     f"-> direction known {FUNNEL[4]} -> frozen top {len(FP)}.", "",
     "| rank | pair | classes | score | same | opposite | unknown | verdict | literature |", "|---|---|---|---|---|---|---|---|---|"] + [
     f"| {r.rank} | {r.pair_label} | {r.arm_a} / {r.arm_b} | {r.score:.3f} | {int(r.dir_same)} | {int(r.dir_opposite)} | "
     f"{int(r.dir_unknown)} | {r.direction_verdict} | {r.literature_relation} |" for r in FP.itertuples()] + [
     "", "Every row is a computational hypothesis. Three things must travel with this table into the report:", "",
     "- **Most shared genes have no direction** (the 'unknown' column). Fig. 3 draws that in grey on purpose. Do not describe a long bar as strong evidence of potentiation.",
     "- **mdma + sertraline carries a SUBSTRATE/RELEASER flag** (see section 14). MDMA is carried by the serotonin transporter and reverses it, so an SSRI blocking that transporter STOPS MDMA rather than adding to it, and three human studies show exactly that. "
     "Under the earlier binary activates/blocks label this pair read 'potentiation', the opposite of the human data; with the third category it reads 'attenuation' and agrees with them. Never present it as a dangerous potentiation, and keep the flag, because genes resolved only by PubChem assay mode can still carry the same mislabelling.", "",
     "- **Selection rule 2 keeps pairs whose ARMS differ, and an arm is an administrative label, not pharmacology** (which source list the compound came from). Since the class layer exists, `final_pairs.csv` carries `shared_pharm_classes` and `class_caveat` as a triviality check, Table 2 shows the column, and any non-empty caveat must be repeated in the text. "
     "It currently fires on two rows: **cocaine + mazindol**, where both compounds are Dopamine Uptake Inhibitors AND the direction layer agrees they act the same way - that pair is near-trivial in mechanism terms, exactly like the opioid+opioid pairs excluded in section 16, and it is also the only final pair with no literature at all, so write it up with both weaknesses stated; and **LSD + mianserin**, where the shared label 'Serotonin Antagonists' is contradicted by our own direction verdict (attenuation), because MeSH lists LSD as both serotonin agonist and antagonist - there the caveat is about the coarseness of class labels, not about triviality.", "",
     "Literature checked for these pairs (hand-checked PubMed records, `data/pair_literature_notes.csv`):", ""]
     + FP_LIT if FP is not None else []) + [
     "", "## 16. Pharmacological class layer: the one repair that worked (experiment/28, 29)", "",
     "The blind spot of this project is that the score asks only 'do these two compounds act on the same gene?'. An opioid and a benzodiazepine share no gene, "
     "so additive respiratory depression is invisible to it. AOP-Wiki failed twice as a repair (sections 12, 13). This layer asks a different question: "
     "**are the two compounds in the same pharmacological CATEGORY?** MeSH pharmacological classes were pulled from PubChem for every compound.", "",
     f"- Coverage: {int((mcov.has_classes == 'yes').sum())}/{len(mcov)} compounds carry at least one MeSH class ({len(mcls)} class rows). "
     + ", ".join(f"{a} {x}/{y}" for a, (x, y) in sorted(mcov_arm.items()))
     + ". Far better than AOP-Wiki's 11/49, and the narcotics are complete, which is what the blind spot needs.", "",
     "Two variants were computed, and only the second one works:", "",
     f"- `class_overlap` (IDF-weighted Jaccard of the two class sets, the same shape as the target and pathway levels): sedation pairs AUROC {f(cls_sed_ov[0])}. "
     "It FAILS, and the reason is instructive: opioids are classed as Narcotics / Analgesics, Opioid and benzodiazepines as GABA Modulators / Hypnotics and Sedatives, so the two groups share no class either. "
     "Sharing a label is just as blind as sharing a gene.",
     f"- `cns_depressant` (a PRE-SPECIFIED rule: both compounds carry a class from a fixed list of CNS-depressant classes): sedation pairs AUROC **{f(cls_sed[0])}** (p < 1e-99, n={cls_sed[2]}), "
     "The p-value is scipy mannwhitneyu's NORMAL APPROXIMATION on an almost binary rule, where the tie correction shrinks the variance; read it as 'very small', never as a calibrated number. Print it as 'p < 1e-99', never as a two-digit figure that looks calibrated. The AUROC is the result; the p is not. "
     f"against **{f(sub_auc(k.mechanism.str.contains('CNS'), 'PD')[0])}** for the main score on the same pairs. All {cls_sed[2]} sedation pairs are flagged.", "",
     "Three things must be said with this result, in the report:", "",
     "1. **It is partly circular, by construction.** The sedation pairs are in the answer key because a regulator issued a warning about an opioid CLASS combined with a benzodiazepine CLASS, and the rule asks whether both drugs belong to depressant classes. "
     "The right reading is not 'we discovered these interactions' but 'this interaction type is reachable only through human-curated pharmacological knowledge, not through molecular data'. Report it as a separate layer, never merged into the pair score (it is not).",
     f"2. **It is specific, not a blanket.** The rule flags {n_flag} of {len(PCL)} pairs ({100*n_flag/len(PCL):.1f}%), and it does nothing outside its target: PD pairs other than sedation AUROC {f(cls_pdns[0])}, PK pairs {f(cls_pk[0])} - both chance. "
     "It repairs exactly one blind spot and claims nothing else.",
     "3. **The pre-specified list has a flaw we did not foresee, and it is kept visible.** 'Anti-Anxiety Agents' is an INDICATION class, not a depressant mechanism, and it pulls SSRIs (fluvoxamine) into the flagged set. "
     f"A post-hoc variant without that class flags {n_flag_strict} pairs instead of {n_flag} and still catches all {cls_sed[2]} sedation pairs. The pre-specified rule stays the primary result; the variant is labelled post-hoc wherever it appears.", "",
     f"Output: `experiment/results/pair_class_layer.csv`. Beyond the answer key the rule flags {n_flag_new} further pairs. They are NOT of equal quality and must NOT be printed as one table - "
     "inspection splits them into three groups, and only the middle one is reportable as a candidate:", "",
     f"- **A. Trivial, {len(GRP_A)} pairs.** Both compounds are in the same arm (opioid + opioid, benzodiazepine + benzodiazepine). Two opioids together being more sedating is not a finding. Summarise in one sentence; do not list them.",
     f"- **B. Reportable, {len(GRP_B)} pairs** - the examples to use in the report. Cross-class, and they survive the post-hoc variant, so they do not depend on the flawed class discussed above. "
     f"All {len(GRP_B)} are an opioid plus phenobarbital (a barbiturate):", ""]
    + ["| pair | classes | shared target genes | main score |", "|---|---|---|---|"] + GRP_B_ROWS + ["",
     f"  {n_zero} of these {len(GRP_B)} pairs share ZERO target genes and score 0.00, tied at the bottom of the main score with the {int((S.score == 0).sum())} other zero-scoring pairs of {len(PCL)}, while both compounds are classified as CNS depressants. "
     "Use them as the concrete face of the blind spot: until now it was reported only as a number (AUROC 0.37); these pairs let the report name it. "
     "They are hypotheses of the 'may become stronger' type, they are NOT part of the frozen final pairs, and they were never selected by the rules in section 15.",
     f"- **C. Our own false positives, {len(GRP_C)} pairs.** Every one contains fluvoxamine, and every one is flagged only because of the 'Anti-Anxiety Agents' class. Report them as evidence that the pre-specified list has a flaw, not as candidates. "
     "One caveat for honesty: fluvoxamine + methadone IS a documented interaction, but through CYP inhibition raising methadone levels, not through additive CNS depression - the rule reaches a right answer for the wrong reason.", "",])
(F / "fact_sheet.md").write_text("\n".join(L), encoding="utf-8")

# ---------------- captions
_dgf = pd.read_csv(D / "pair_direction_gene.csv")
_dgf = _dgf[_dgf.pair.isin(set(FP.pair_label))]
n_dir_total = len(_dgf)
n_dir_known = int((_dgf.verdict != "unknown").sum())

cap = ["# Figure captions and reading guides (GENERATED by skill/scripts/build_fact_sheet.py - do not edit)", "",
       "Use the caption text unchanged under the figure. The report text should then add the 'take-away' in its own words, once.", "",
       "The `## Fig. N` HEADER LINE IS A NOTE TO YOU, NOT CAPTION TEXT. Everything in it - the file name, and the parenthesis saying which section the figure belongs in - is placement instruction. "
       "Print ONLY the text after `**Caption:**`. A reader of an earlier version printed a header parenthesis as a section heading. "
       "The captions are already written and are authoritative: use them whatever their length, and do not shorten one to meet a sentence count.", "",
       "## Fig. 1  `figures/fig1_selection_funnel.png`  (section: Data sources)", "",
       f"**Caption:** Flow chart of the rule-based selection of {len(final)} compounds from three pools (INCB controlled substances, WHO ATC N05A/N06A psychiatric drugs, a pesticide list). "
       "Each step is a data-availability or structure-diversity filter.", "",
       "**How to read:** One row per pool; each box is the number of compounds left after a step, left to right; the dark box on the right is the final list.",
       f"**Take-away:** {len(inc_pool)} INCB compound records (one of them a mixture, so 319 single compounds) shrink to {len(inc_sel)} because most have too little bioactivity data; keeping at most two per structure family stops one chemical family from dominating.", "",
       "## Fig. 2  `figures/fig2_top_pairs.png`  (section: Results 5.1)", "",
       f"**Caption:** The 12 strongest candidate pairs between different compound classes (of {len(cross)} that stay in the top 100 with and without hub genes), with the number of shared genes and pathways and example shared genes. "
       "Candidates, not confirmed interactions.", "",
       "**How to read:** Longer bar = higher interaction-potential score. The right-hand column names some of the shared genes, so each bar can be traced to a biological reason.",
       "**Take-away:** The top pairs are explained by recognisable shared targets (e.g. NMDA-receptor genes GRIN* for levorphanol + phencyclidine; monoamine transporters SLC6A2/3/4 for cocaine + mazindol; serotonin, dopamine and adrenergic receptors for LSD or DMT + mianserin). "
       "Some pairs rest on a few unusual genes (e.g. carbonic anhydrases for amphetamine + sulpiride - a top-100 pair that is NOT in the final six, named here only as the kind of overlap to distrust) and should be treated with more caution; each needs a literature check before being called a final pair. Fig. S2 puts these scores in the context of all pairs.", "",
       "## Fig. 3  `figures/fig3_evidence_breakdown.png`  (section: Results 5.2; exists only after the final pairs are frozen)", "",
       "**Caption:** Evidence behind each final pair. The left panel splits the shared target genes by direction of effect: blue = both compounds activate or both block the gene product (effects may add), orange = one activates and the other blocks (effects may cancel), grey = the direction could not be established for at least one of the two. The right panel counts shared pathways, for which no direction is available.", "",
       "**How to read:** Bar LENGTH is not the result. Only the colours say whether a pair is expected to get stronger or weaker; a long grey bar means many shared genes about which nothing directional is known. The word at the end of each bar is the verdict in `final_pairs.csv`.", "",
       "**Take-away:** Grey dominates every bar, so for most shared genes the direction of effect is unknown - this is the main limitation of the analysis and must be stated, not hidden. "
       + ("Where the colours are readable they split the final pairs into potentiation candidates ("
          + ", ".join(FP[FP.direction_verdict.str.startswith("potentiation")].pair_label) + "), attenuation candidates ("
          + ", ".join(FP[FP.direction_verdict.str.startswith("attenuation")].pair_label) + ") and mixed ones ("
          + ", ".join(FP[FP.direction_verdict.str.startswith("mixed")].pair_label) + "). " if FP is not None else "")
       + "Orange means one thing only: one compound activates the gene product and the other blocks it. A pair that carries a caveat is marked instead on its VERDICT, the words at the end of its bar, which turn purple and name the caveat in brackets - see the caveat block under Table 2 and fact sheet sections 14 to 16.", "",
       "## Fig. 4  `figures/fig4_pair_paths.png`  (section: Results 5.3, place it before the per-pair paragraphs)", "",
       "**Caption:** Every route between the two compounds of each final pair: shared target genes (boxes), shared CYP enzymes (purple) and shared pathways (grey dots), with link shape giving the direction of effect and box colour saying whether the two compounds push the gene the same way, opposite ways or unknown. One panel per pair; the footer of each panel counts how many shared genes have a direction on both sides.", "",
       "**How to read it:** one panel per final pair. Every node is something BOTH compounds reach - a shared target gene (box), a CYP enzyme (purple), or a shared pathway (small grey dot). Link shape gives the direction of effect: arrowhead activates, bar blocks, dashed arrow releases (substrate/releaser), dotted unknown. A green gene box means both compounds push it the same way (effects may ADD), red means opposite ways (effects may CANCEL), pale means unknown on at least one side. The layout is a spring layout with the compounds pinned left and right, so position itself carries no meaning.", "",
       f"**Take-away:** The web looks dense, but almost all of it is pale or grey: across the six pairs only {n_dir_known} of {n_dir_total} shared (pair, gene) links have a direction on both sides. "
       "The verdicts therefore rest on a handful of resolved links, not on the size of the web, and the per-panel footers give that count pair by pair. Say this when citing the figure; do not let it look like more evidence than it is.", "",
       "## Fig. 5  `figures/fig5_validation_ranks.png`  (section: Results 5.4 / Limitations)", "",
       f"**Caption:** Answer-key test. Each dot is a documented interacting pair ({len(k)} pairs; filled dot = official source found, hollow = weak or no source); its position is where our score ranks it among all {len(S)} pairs (100% = highest). Blue = metabolic, orange = pharmacodynamic.", "",
       "**How to read:** Dots to the right of the dashed line (50%) mean our score ranked the known pair higher than a random pair; dots stacked at about 10% are pairs that share no gene at all.",
       # Every AUROC here belongs to a NAMED SUBSET. The old wording listed the two
       # no-enzyme numbers in one order and the two with-enzyme numbers in the other
       # ("raises these to 0.92 and 0.86"), and gave no n for three of the four. A
       # reviewer with only the PDF read 0.80 (n=7) against 0.86 (n=14) as the same
       # quantity stated twice, and back-calculated a p-value that did not match.
       f"**Take-away:** Using the score WITHOUT the enzyme layer (an independent test): serotonergic, MAOI and QT pairs AUROC {f(pd_ns_ne[0])} (n={pd_ns_ne[2]}); metabolic pairs with official sources and no piperonyl butoxide AUROC {f(subval_ne[1][1][0])} (n={subval_ne[1][1][2]}, p={subval_ne[1][1][1]:.2g}); additive-sedation pairs (opioid or barbiturate + benzodiazepine) AUROC {f(pd_s_ne[0])} (n={pd_s_ne[2]}), at or below chance because the two drugs act on different receptors. "
       f"Adding the enzyme layer (drug-label-based, so partly circular with the answer key) lifts those SAME two subsets to {f(pd_ns[0])} (serotonergic/MAOI/QT) and {f(subval[1][1][0])} (metabolic) - in that order. "
       f"ALWAYS print the subset and its n beside an AUROC. The all-pairs figures are different numbers: all {val[('score_noenzyme', 'PK')][2]} metabolic pairs give {f(val[('score_noenzyme', 'PK')][0])} on the no-enzyme score, against {f(subval_ne[1][1][0])} for the {subval_ne[1][1][2]} with official sources. Printed bare, those two read as one number stated twice, and that is exactly how a reviewer read them. "
       f"The score finds shared-target and metabolic overlap, not every interaction; the sedation result is a built-in blind spot, and the metabolic result rests on few pairs. "
       f"That blind spot is repaired, outside the score, by the pharmacological class layer of section 16: a pre-specified CNS-depressant rule reaches AUROC {f(cls_sed[0])} on the same sedation pairs. State both numbers together, with the circularity caveat.", "",
       "## Fig. 6  `figures/fig6_pgx_matrix.png`  (section: Results 5.5 individual differences)", "",
       f"**Caption:** Individual differences. Dark cells mark genes for which a dosing guideline (CPIC, DPWG or CERSI) or a drug-label annotation exists; lighter cells are ClinPGx clinical annotations of high, moderate or low evidence. {n_pgx_comp} compounds have ClinPGx evidence.", "",
       "**How to read:** One row per compound, one column per gene (rows sorted by strongest evidence). A coloured cell means variants of that gene are documented to change a person's exposure or response; an empty cell means no ClinPGx evidence, not 'no effect'.",
       "**Take-away:** CYP2D6 is the dominant gene (guidelines for most antipsychotics, SSRIs and codeine). Because many of our top enzyme-mechanism pairs involve a CYP2D6 inhibitor and a CYP2D6 substrate, a person's genotype (poor vs ultrarapid metaboliser) and phenoconversion by the inhibitor could make the same pair more or less hazardous. Illicit substances are mostly absent, which is a data gap, not evidence of no variation. This is a hypothesis, not clinical advice.", "",
       "## Fig. S1  `figures/figS1_data_coverage.png`  (section: Data sources, or an appendix - but it must be inserted)", "",
       f"**Caption:** Records extracted per database and entity type ({len(genes)} gene rows from ChEMBL and PubChem BioAssay, {int((prof.entity_type == 'pathway').sum())} pathway rows from STRING enrichment).", "",
       "**How to read:** One bar per database and entity type; the length is the number of extracted rows, not a quality score. A short bar means that source contributed few rows here, not that it is a weak database.", "",
       "**Take-away:** The evidence is not spread evenly across the sources - gene rows from ChEMBL and PubChem BioAssay dominate the compound profiles, while the enzyme and pathway layers are much smaller. How much has been measured, not biology, is what makes some compounds easier to pair than others; say so when citing the figure.", ""
       "## Fig. S2  `figures/figS2_score_distribution.png`  (supplement)", "",
       f"**Caption:** All {len(S)} compound pairs. Panel A is the distribution of the interaction-potential score, with the six final pairs marked in red. Panel B is the same score split by which two compound classes meet.", "",
       "**How to read it:** In panel A the y-axis is a log scale, so the tall bars near zero hold hundreds of pairs and the short bars on the right hold one or two. The red stems are the final six. In panel B each row is a class combination, the box is the middle half of its pairs and the line in the box is the median.", "",
       "**Take-away:** The score is bimodal - most pairs sit near zero, but a few hundred form a second group above 0.30, so a high score is common enough that the freeze rules, not the score alone, pick the final pairs. Being in the SAME class does not by itself raise the score (same-class median 0.032 vs different-class 0.030, Mann-Whitney p = 0.52); what runs high is particular class COMBINATIONS. Do not write that same-class pairs score higher in general - that was the old heatmap caption and it is not what the numbers say.", "",]
(F / "figure_captions.md").write_text("\n".join(cap), encoding="utf-8")
print("wrote", F / "fact_sheet.md", "and", F / "figure_captions.md")


# ---------------- keep skill/ self-contained
# The grading criterion is that another model can write the report from skill/ ALONE. A reproducibility
# test showed it could not: the file list pointed at experiment/, data/ and report/tables/, so the
# reference list, the retrieval dates and Tables 1/2/PGx were unreachable. These files are therefore
# copied in on every build. They are copies, never edited here: edit the original and rerun.
import shutil
SRC = F.parent / "sources"
SRC.mkdir(exist_ok=True)
_copied = []
for rel in ["experiment/attempt_log.md", "data/README.md", "data/compounds_final.csv",
            "data/provenance_log.csv", "data/pair_literature_notes.csv", "data/direction_curated.csv",
            "data/known_interactions.csv", "data/known_interaction_documents.csv",
            "data/pair_direction_gene.csv", "data/pair_direction_summary.csv",
            "report/tables/table1_coverage.md", "report/tables/table2_final_pairs.md",
            "report/tables/table_pgx.md"]:
    src = ROOT / rel
    if src.exists():
        shutil.copy2(src, SRC / src.name)
        _copied.append(src.name)
    else:
        print(f"[warn] not copied into skill/findings/sources (missing): {rel}")
(SRC / "README.md").write_text(
    "# Copies, generated by skill/scripts/build_fact_sheet.py - do not edit\n\n"
    "These are verbatim copies of files that live outside skill/. They are here so that the report can be\n"
    "written from skill/ alone: the reference list needs `provenance_log.csv` (retrieval dates),\n"
    "`pair_literature_notes.csv` and `known_interaction*.csv` (PubMed IDs and source URLs with access dates),\n"
    "and the report needs the rendered tables. Edit the originals and rerun the build; never edit these.\n\n"
    + "\n".join(f"- `{n}`" for n in _copied) + "\n", encoding="utf-8")
print(f"synced {len(_copied)} files -> {SRC}")
