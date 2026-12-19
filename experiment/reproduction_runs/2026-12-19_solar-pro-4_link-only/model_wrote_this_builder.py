#!/usr/bin/env python3
"""Data Mining Final Project report -> DOCX.
본문 텍스트는 SKILL_BUNDLE 9개 파트에서 복사했으며, 모든 수치는 해당 파트를 출처로 한다.
그림 파일(fig1~figS2)은 report/figures/ 아래 실제 파일이 있으면 삽입하고, 없으면 캡션만 남긴다.
표 1·2·3은 본문에 마크다운 표로 이미 포함되어 있으므로 여기서 재구성한다.
"""

import os
import re
import docx
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.section import WD_SECTION

# ----------------------------------------------------------------------
# 경로 설정
# ----------------------------------------------------------------------
BASE = os.path.expanduser("~")
FIG_DIR = os.path.join(BASE, "DM_repro3", "report", "figures")
# 그림 파일이 DM_repro3/report/figures 에 없으면 현재 작업 디렉터리도 확인
if not os.path.isdir(FIG_DIR):
    FIG_DIR = os.path.join(BASE, "report", "figures")
if not os.path.isdir(FIG_DIR):
    FIG_DIR = "report/figures"

OUT = os.path.join(BASE, "DM_repro3", "report", "data_mining_final_report.docx")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

# ----------------------------------------------------------------------
# 헬퍼
# ----------------------------------------------------------------------
def set_cell_border(cell, **kwargs):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for edge, val in kwargs.items():
        tag = 'w:' + edge
        element = OxmlElement(tag)
        for k, v in val.items():
            element.set(qn(k), str(v))
        tcBorders.append(element)
    tcPr.append(tcBorders)

def set_table_grid(table):
    """모든 셀에 얇은 테두리."""
    for row in table.rows:
        for cell in row.cells:
            set_cell_border(cell,
                top={"w:val": "single", "w:sz": "4", "w:space": "0", "w:color": "000000"},
                bottom={"w:val": "single", "w:sz": "4", "w:space": "0", "w:color": "000000"},
                left={"w:val": "single", "w:sz": "4", "w:space": "0", "w:color": "000000"},
                right={"w:val": "single", "w:sz": "4", "w:space": "0", "w:color": "000000"},
            )

def cell_text(cell, text, bold=False, size=8, align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    run.bold = bold

def add_figure(doc, caption_text, fig_file):
    """그림을 삽입하거나, 파일이 없으면 캡션 문단만 추가."""
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    path = os.path.join(FIG_DIR, fig_file)
    if os.path.isfile(path):
        run = p_img.add_run()
        run.add_picture(path, width=Inches(5.5))
    # 이미지가 없어도 캡션은 항상 출력 (번들 지침: "Writing that line IS inserting the figure")
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(8)
    p_cap.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    r = p_cap.add_run(caption_text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(9)
    r.italic = True

def add_body(doc, text, bold=False, size=11, italic=False, indent=None):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.space_before = Pt(0)
    if indent:
        p.paragraph_format.left_indent = Cm(indent)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    return p

def add_heading(doc, text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10 if level == 1 else 6)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)  # Word 테마 파란색
    r.bold = True
    if level == 1:
        r.font.size = Pt(13)
    elif level == 2:
        r.font.size = Pt(11.5)
    else:
        r.font.size = Pt(11)
    return p

def add_table_caption(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(9)
    r.bold = True
    r.italic = True

def markdown_to_docx_table(doc, md_text, col_widths_cm=None):
    """간단한 마크다운 표를docx테이블로 변환."""
    lines = [l for l in md_text.strip().split("\n") if l.strip()]
    if not lines:
        return
    rows = []
    for line in lines:
        cells = [c.strip() for c in re.split(r"\|", line.strip())]
        cells = [c for c in cells if c or c == ""]  # leading/trailing 빈 것 정리
        if cells and cells[0] == "":
            cells = cells[1:]
        if cells and cells[-1] == "":
            cells = cells[:-1]
        rows.append(cells)
    if len(rows) < 2:
        return
    header_row = rows[0]
    data_rows = rows[1:]
    # 구분선 행(|---|---|...) 건너뛰기
    if data_rows and set(data_rows[0]) <= {"-", ":", "", "—"}:
        data_rows = data_rows[1:]
    n_cols = len(header_row)
    table = doc.add_table(rows=1 + len(data_rows), cols=n_cols)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = True
    set_table_grid(table)
    # 헤더
    for i, h in enumerate(header_row):
        cell_text(table.rows[0].cells[i], h, bold=True, size=8,
                  align=WD_ALIGN_PARAGRAPH.CENTER)
        table.rows[0].cells[i].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    # 데이터
    for ri, row in enumerate(data_rows, start=1):
        for ci in range(n_cols):
            val = row[ci] if ci < len(row) else ""
            cell_text(table.rows[ri].cells[ci], val, bold=False, size=8)
            table.rows[ri].cells[ci].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    # 열 너비 (선택)
    if col_widths_cm:
        for ri in range(len(table.rows)):
            for ci, w in enumerate(col_widths_cm):
                if ci < len(table.rows[ri].cells):
                    table.rows[ri].cells[ci].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table

# ----------------------------------------------------------------------
# 문서 생성
# ----------------------------------------------------------------------
doc = Document()

# 페이지 설정: 여백 2cm
sec = doc.sections[0]
sec.top_margin = Cm(2)
sec.bottom_margin = Cm(2)
sec.left_margin = Cm(2)
sec.right_margin = Cm(2)

# 기본 스타일
style = doc.styles['Normal']
style.font.name = "Times New Roman"
style.font.size = Pt(11)
style.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

# ---------- 제목 ----------
add_body(doc, "Data Mining Final Project: Compound Interaction Candidates from Public Databases",
         bold=True, size=13)
doc.add_paragraph().paragraph_format.space_after = Pt(2)

# ---------- Abstract ----------
add_heading(doc, "Abstract", 1)
add_body(doc,
    "Which pairs of controlled narcotics, psychotropic substances, psychiatric drugs, and pesticides "
    "may interact—strengthening or weakening each other's effects—is a question that spans pharmacology, "
    "toxicology, and public health. This project addresses it computationally, by mining public databases "
    "for shared molecular targets and pathways. Twelve distinct public sources were used (INCB controlled-"
    "substance lists, WHO ATC, PubChem, NCBI Gene, ChEMBL, STRING, ClinPGx, CTD, GEO, PubMed, "
    "FDA/DailyMed labels, WHO documents). A weighted Jaccard overlap score with inverse-document-frequency "
    "weighting, a hypergeometric test with Benjamini-Hochberg correction, and a metabolic enzyme term were "
    "computed over 1,128 compound pairs from 48 scorable compounds. Four stated selection rules distilled "
    "the list to six final candidate pairs. These are computational hypotheses, not validated interactions; "
    "they prioritise pairs for follow-up and do not estimate effect size or clinical risk.")

# ---------- 1. Introduction ----------
add_heading(doc, "1. Introduction", 1)
add_body(doc,
    "Controlled narcotics and psychotropic substances are frequently combined—clinically, recreationally, "
    "or accidentally—and psychiatric drugs are prescribed alongside other agents whose interactions are "
    "incompletely mapped. Additive sedation, serotonin toxicity, QT prolongation, and CYP-mediated exposure "
    "changes are all documented harm patterns, yet most compound pairs have never been studied together. "
    "The question is whether public molecular data can nominate candidate pairs before dedicated experiments "
    "exist. This project operationalises \"interaction\" as overlap of target genes and pathways plus available "
    "metabolic evidence, and reports six cross-class pairs whose predicted molecular overlap is high, robust "
    "to removal of promiscuous genes, and directionally interpretable. The output is a ranked hypothesis list, "
    "not a validated interaction catalogue.")

# ---------- 2. Data sources ----------
add_heading(doc, "2. Data sources", 1)
add_heading(doc, "2.1 Compound selection", 2)
add_body(doc,
    "The compound pool was built from three sources. The International Narcotics Control Board (INCB) Yellow "
    "and Green Lists of internationally controlled substances supplied narcotics and psychotropics; the WHO "
    "Anatomical Therapeutic Chemical (ATC) classification, groups N05A (antipsychotics) and N06A "
    "(antidepressants), supplied psychiatric drugs; and a short pesticide list supplied the environmental arm. "
    "Compound names were matched to PubChem CIDs by structure identity (PubChem PUG REST, accessed 2026-12-13 "
    "and 2026-12-14). Mixtures were removed and footnote digits stripped from names.")
add_body(doc,
    "Selection was rule-based, not hand-picked, because no psychiatric-drug list suitable for computational use "
    "was supplied and hand-selection is not reproducible. The eligibility rule required that a compound have at "
    "least 10 distinct target genes in one database and at least 5 in the other (ChEMBL human targets with "
    "pChEMBL ≥ 5 vs PubChem BioAssay actives). Compounds passing eligibility were clustered by structure "
    "(Morgan fingerprint radius 2, 2048 bits, Tanimoto distance, average linkage) and at most two were kept per "
    "cluster, ranked by data availability. Psychiatric drugs were cut at Tanimoto 0.8 with one per group, top 12. "
    "The full selection funnel appears in Figure 1.")

add_figure(doc,
    "Fig. 1. Flow chart of the rule-based selection of 49 compounds from three pools (INCB controlled substances, "
    "WHO ATC N05A/N06A psychiatric drugs, a pesticide list). Each step is a data-availability or structure-"
    "diversity filter.",
    "fig1_selection_funnel.png")

add_body(doc,
    "The final list holds 49 compounds: 21 psychotropic, 12 psychiatric, 9 pesticide, 7 narcotic. One compound "
    "(cyphenothrin) entered the pool on mouse/rat gene count but has no human target gene after the potency "
    "filter; it is listed but not scored, so the scored set is 48 compounds and the number of pairs is "
    "C(48,2) = 1,128. This matters because a reader who computes C(49,2) = 1,176 and finds 1,128 in the results "
    "would otherwise conclude the scores are wrong. All four selection thresholds (10 genes, 5 genes, structure "
    "cut 0.7/0.8, cap 2 per group) are the authors' choices, not literature-derived values.")

add_heading(doc, "2.2 Profile extraction", 2)
add_body(doc,
    "Compound profiles were built from several databases, each contributing a specific entity type.")

add_table_caption(doc, "Table 1. Records extracted per database and entity type.")
markdown_to_docx_table(doc, """
| Database | entity type | rows | compounds |
|---|---|---|---|
| STRING enrichment (KEGG, Reactome, WikiPathways) | pathway | 2503 | 42 |
| PubChem BioAssay | gene | 1419 | 48 |
| CTD | gene | 732 | 44 |
| ChEMBL | gene | 531 | 39 |
| PubChem BioAssay | enzyme | 38 | 18 |
| ClinPGx | enzyme | 31 | 17 |
| ChEMBL | enzyme | 23 | 9 |
| **total** | | **5277** | |
""")

add_body(doc,
    "Target genes came from two sources. ChEMBL supplied manually curated bioactivity data (EMBL-EBI, accessed "
    "2026-12-14): human targets with pChEMBL ≥ 5 were taken as tier-1 evidence (531 rows, 39 compounds). PubChem "
    "BioAssay supplied active compound-gene calls (NIH/NLM, accessed 2026-12-14): active outcomes with potency "
    "≤ 10 μM were tier 1 (1,326 rows), active without a potency value tier 2 (93 rows), and potency above "
    "10 μM was dropped as a cytotoxic-burst control (Judson et al. 2016). The two sources together gave 1,950 "
    "gene rows. Because PubChem BioAssay includes ChEMBL records, agreement between them is not independent "
    "confirmation, and no bonus is given for it.")
add_body(doc,
    "Pathways were derived by STRING enrichment (EMBL-EBI, accessed 2026-12-14) of each compound's human gene "
    "set against KEGG, Reactome, and WikiPathways at FDR ≤ 0.05 and ≥ 2 genes, yielding 2,503 pathway rows "
    "across 42 compounds. STRING is also used for the network neighbourhood expansion described in the Linking "
    "method.")
add_body(doc,
    "Enzyme data came from three sources: ChEMBL tier-1 activity on the five CYP-panel isoforms (CYP1A2, 2C9, "
    "2C19, 2D6, 3A4; 23 rows, 9 compounds), ClinPGx substrate and inhibitor annotations from drug labels, "
    "CPIC/DPWG guidelines, and clinical annotations (31 rows, 17 compounds; API api.clinpgx.org/v1, accessed "
    "2026-12-14), and PubChem BioAssay tier-1 activity on the same CYP isoforms (38 rows, 18 compounds). "
    "Altogether 92 enzyme rows cover 31 compounds; 260 pairs have at least one documented enzyme mechanism.")
add_body(doc,
    "The Comparative Toxicogenomics Database (CTD; Davis et al. 2027, Nucleic Acids Res, advance access; current "
    "database paper cited as reference 6) contributed curated chemical-gene interactions via the Batch Query, "
    "downloaded manually by the user under the non-commercial terms (accessed 2026-12-14). Only human, direct-"
    "action rows were kept (binding, activity, reaction, response to substance, metabolic processing, transport): "
    "732 rows for 44 compounds, tier 2. Expression-only rows (3,545 human rows describing changes in expression, "
    "secretion, phosphorylation, methylation, or co-treatment) were set aside to keep the CTD genes closer to "
    "direct chemical-gene relations. The CTD batch query is protected by a bot check; automated access was not "
    "attempted and the data were downloaded by hand. This is a provenance note, not a scoring limitation—the layer "
    "is used.")
add_body(doc,
    "NCBI Gene (accessed 2026-12-14) was used to assign each PubChem gene ID to a species; human genes were used "
    "for the primary analysis, and mouse and rat genes were collapsed to the human symbol for eligibility and for "
    "a sensitivity run (--species hmr).")
add_body(doc,
    "MeSH pharmacological classification was obtained from PubChem PUG-View for every compound (123 class rows, "
    "43 of 49 compounds). It was used as a separate layer, described in Results 4.4 and never merged into the pair "
    "score.")
add_body(doc,
    "Figure S1 shows the records extracted per database and entity type.")

add_figure(doc,
    "Fig. S1. Records extracted per database and entity type (1950 gene rows from ChEMBL and PubChem BioAssay, "
    "2503 pathway rows from STRING enrichment).",
    "figS1_data_coverage.png")

add_body(doc,
    "The evidence is not evenly distributed: gene rows from ChEMBL and PubChem BioAssay dominate the compound "
    "profiles, while the enzyme and pathway layers are much smaller. How much has been measured, not biology, "
    "is what makes some compounds easier to pair than others.")

# ---------- 3. Linking method ----------
add_heading(doc, "3. Linking method", 1)
add_heading(doc, "3.1 Identifiers and species", 2)
add_body(doc,
    "Compounds are identified by INCB IDs where available and by PubChem CID otherwise. Compounds whose CID status "
    "is not confirmed are excluded from scoring and listed as ambiguous or unmatched; in the final pool this cost "
    "nothing—all 49 scored compounds resolve to exactly one CID, with 49 distinct CIDs and none missing. Genes and "
    "proteins are compared by upper-cased official symbol. Entities from other species are compared by symbol only "
    "and flagged in a species column; this is an approximation and a stated limitation.")

add_heading(doc, "3.2 Evidence tiers and weights", 2)
add_body(doc, "Each record is assigned an evidence tier and a weight:")

markdown_to_docx_table(doc, """
| tier | meaning | weight |
|---|---|---|
| 1 | experimental or expert-curated (ChEMBL/BindingDB assay, ClinPGx, AOP-Wiki) | 1.0 |
| 2 | literature text mining | 0.6 |
| 3 | predicted or neighbour expansion (STRING neighbour) | 0.3 |
""")

add_body(doc,
    "Weights let weak evidence count less rather than be discarded.")

add_heading(doc, "3.3 Pair score formula", 2)
add_body(doc,
    "For compounds A and B, per level L in {target (gene/protein), pathway}:")
add_body(doc,
    "w_X(e) = evidence_weight(tier) × IDF(e)",
    indent=1.0)
add_body(doc,
    "IDF(e) = ln(N / df(e)) / ln(N), where N = number of scored compounds (48) and df(e) = number of compounds "
    "containing entity e.",
    indent=1.0)
add_body(doc,
    "wJaccard_L(A,B) = Σ_e min(w_A(e), w_B(e)) / Σ_e max(w_A(e), w_B(e))",
    indent=1.0)
add_body(doc,
    "The inverse-document-frequency term down-weights entities shared by many compounds (for example HTR2A, "
    "CYP2D6), which say little about a specific pair. IDF weighting is borrowed from information retrieval "
    "(Spärck Jones 1972); its use for chemical-gene overlap is an adaptation with no peer-reviewed validation, "
    "so a hub-excluded run is always reported alongside it.")
add_body(doc,
    "The hypergeometric tail probability p = P(overlap ≥ observed) (equivalent to Fisher's exact test; Rivals "
    "et al. 2007) is computed per pair, and Benjamini-Hochberg FDR (Benjamini and Hochberg 1995) is applied over "
    "all pairs. The gene universe is the union of observed genes (~400, pharmacologically biased), so p-values are "
    "generous; ranks are the primary output and are more trustworthy than p-values.")
add_body(doc,
    "The pair score is:")
add_body(doc,
    "score = 0.4 × wJaccard_target + 0.3 × wJaccard_pathway + 0.3 × M",
    indent=1.0)
add_body(doc,
    "where M is the mechanism term: 1.0 if one compound inhibits an enzyme that the other is a substrate of, "
    "0.5 if both are substrates of one enzyme, else 0. Enzyme data are built from substrate_of in ClinPGx "
    "(guideline/label or level 1A-2B = tier 1; level 3 of type Metabolism/PK or Dosage = tier 2; level 4 and "
    "pseudogenes ignored; CYP* and UGT* genes only) and inhibits from tier-1 activity on the five CYP-panel "
    "isoforms.")
add_body(doc,
    "Because enzyme data are incomplete (illicit compounds and pesticides are mostly absent from ClinPGx), a "
    "missing mechanism means \"no data\" and never lowers a pair. Where a mechanism exists, the score is "
    "renormalised: score = 0.7 × score_base + 0.3 × M, with score_base = 0.571 × target + 0.429 × pathway "
    "(the 0.4:0.3 weights renormalised over the two layers that exist for every pair). A separate score_noenzyme "
    "(the score without the mechanism term) is kept as an independent validation score, because the enzyme data "
    "and the answer key are both label-based and the PK validation of the full score is therefore partly circular. "
    "Two runs are always made: all genes, and \"no-hub\" (entities present in ≥ 25% of compounds removed). A pair "
    "is robust if it is in the top 100 of both runs.")
add_body(doc,
    "The top-100 cut-off is a rank-stability test, not a significance test: the question is whether a pair survives "
    "deleting the promiscuous entities, so the cut-off was fixed before any pair was examined. One hundred is about "
    "the top 9% of the 1,128 pairs and the same order as the 77 pairs passing FDR < 0.05 in the no-hub run, which "
    "keeps it from swallowing the significant set or cutting inside it. It is author-chosen, is listed as such in "
    "Limitations, and no sensitivity analysis over the cut-off was run. A threshold given without its reason reads "
    "as arbitrary.")
add_body(doc,
    "The direction of effect was annotated for the top 12 robust cross-class pairs only. The reason is scope: "
    "rebuilding every profile with direction was out of reach, and the top 12 is where direction matters for the "
    "final selection. This is a ranking cut-off, not a hand-picked list.")

# ---------- 4. Results ----------
add_heading(doc, "4. Results", 1)
add_heading(doc, "4.1 Overview (5.1)", 2)
add_body(doc,
    "The score separates metabolic interactions from chance but not pharmacodynamic ones. Of the 1,128 pairs, "
    "325 have target-overlap FDR < 0.05 in the all-genes run and 77 in the no-hub run; 82 are robust (top 100 "
    "in both). Forty of the robust pairs cross class boundaries (the two compounds come from different source "
    "arms); same-arm pairs score high trivially.")
add_body(doc,
    "Figure 2 shows the 12 strongest cross-class candidate pairs with their shared genes and pathways.")

add_figure(doc,
    "Fig. 2. The 12 strongest candidate pairs between different compound classes (of 40 that stay in the top 100 "
    "with and without hub genes), with the number of shared genes and pathways and example shared genes. "
    "Candidates, not confirmed interactions.",
    "fig2_top_pairs.png")

add_body(doc,
    "The top pairs are explained by recognisable shared targets: NMDA-receptor genes (GRIN1, GRIN2A, GRIN2B) "
    "for levorphanol + phencyclidine; monoamine transporters (SLC6A2/3/4) for cocaine + mazindol; and serotonin, "
    "dopamine, and adrenergic receptors for the LSD- and DMT-based pairs with mianserin. Some pairs rest on a few "
    "unusual genes (for example carbonic anhydrases for amphetamine + sulpiride, a top-100 pair that is not in the "
    "final six); such overlaps need a literature check before being called final. Figure S2 places these scores in "
    "the context of all pairs.")

add_figure(doc,
    "Fig. S2. All 1128 compound pairs. Panel A is the distribution of the interaction-potential score, with the "
    "six final pairs marked in red. Panel B is the same score split by which two compound classes meet.",
    "figS2_score_distribution.png")

add_body(doc,
    "The score is bimodal: most pairs sit near zero, but a few hundred form a second group above 0.30, so a high "
    "score is common enough that the freeze rules, not the score alone, pick the final pairs. Being in the same "
    "class does not by itself raise the score (same-class median 0.032 vs different-class 0.030, Mann-Whitney "
    "p = 0.52); what runs high is particular class combinations.")

add_heading(doc, "4.2 Final pairs and evidence breakdown (5.2)", 2)
add_body(doc,
    "The final pairs were chosen by four rules, applied in order: robust (top 100 in both runs), cross-class "
    "(different source arms), evidence (score ≥ 0.1 and shared entities from ≥ 2 databases), and direction known "
    "(at least one shared target gene whose direction of effect is established for both compounds). Direction was "
    "annotated only for the top 12 pairs that passed the first three rules, so the fourth rule selects from within "
    "those 12; it is a ranking cut-off, not a hand-picked list. The funnel is 1,128 → 82 robust → 40 cross-class "
    "→ 40 evidence → 9 direction-known → 6 frozen.")
add_body(doc,
    "Table 2 lists the six final pairs. All rows are computational hypotheses, not validated interactions. "
    "\"same dir.\" / \"opposite\" / \"unknown\" count the shared target genes whose direction of effect could be "
    "established for both compounds; \"unknown\" is the dominant category and is the main limitation of this "
    "analysis. \"shared pharm. class\" is a triviality check: the pairs were required to come from different source "
    "arms, but an arm is an administrative label, so a pair that also shares a MeSH pharmacological class is less "
    "cross-mechanism than its arms suggest.")

add_table_caption(doc,
    "Table 2. Final compound pairs. All rows are computational hypotheses, not validated interactions. "
    "'same dir.' / 'opposite' / 'unknown' count the shared target genes whose direction of effect could be "
    "established for both compounds; 'unknown' is the dominant category and is the main limitation of this "
    "analysis. 'shared pharm. class' is a triviality check: the pairs were required to come from different source "
    "arms, but an arm is an administrative label, so a pair that also shares a MeSH pharmacological class is less "
    "cross-mechanism than its arms suggest.")

markdown_to_docx_table(doc, """
| rank | pair | classes | score | shared targets | shared pathways | DBs | same dir. | opposite | unknown | direction verdict | shared pharm. class | literature |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | levorphanol + phencyclidine | narcotic / psychotropic | 0.69 | 8 | 49 | 5 | 3 | 0 | 5 | potentiation (hypothesis) | - | supports |
| 2 | LSD (lysergide) + mianserin | psychotropic / psychiatric | 0.53 | 16 | 36 | 7 | 0 | 1 | 15 | attenuation (hypothesis) | Serotonin Antagonists | supports |
| 3 | LSD (lysergide) + aripiprazole | psychotropic / psychiatric | 0.50 | 23 | 39 | 7 | 0 | 1 | 22 | attenuation (hypothesis) | - | supports |
| 4 | psilocin + mianserin | psychotropic / psychiatric | 0.48 | 14 | 34 | 7 | 1 | 4 | 9 | mixed (some targets add, some cancel) | - | supports |
| 5 | mdma + sertraline | psychotropic / psychiatric | 0.47 | 18 | 35 | 7 | 0 | 3 | 15 | attenuation (hypothesis) | - | supports |
| 6 | cocaine + mazindol | narcotic / psychotropic | 0.45 | 4 | 9 | 6 | 3 | 0 | 1 | potentiation (hypothesis) | Dopamine Uptake Inhibitors | none |
""")

add_body(doc,
    "The mdma + sertraline row carries a substrate/releaser flag: MDMA is carried by the serotonin transporter and "
    "reverses it rather than blocking it, so a blocker of that transporter stops MDMA instead of adding to it. Under "
    "an earlier binary activates/blocks label this pair read \"potentiation,\" the opposite of the human data; with "
    "the three-category layer it reads \"attenuation\" and agrees with three human studies. It must not be presented "
    "as a dangerous potentiation.")
add_body(doc,
    "The cocaine + mazindol pair has two further caveats that appear in Table 2 and must be repeated in the text. "
    "First, both compounds are classified as Dopamine Uptake Inhibitors, and the direction layer agrees they act the "
    "same way, so this pair is far less cross-mechanism than its differing source arms suggest—it is near-trivial in "
    "mechanism terms. Second, every shared target gene is a hub gene: the no-hub run finds zero shared targets for "
    "this pair, so its place in the robust set rests on the pathway term alone, and the pathway overlap is degenerate "
    "(the narrower compound has only 9 pathways and all of them are shared, so a Jaccard of 1.0 carries no "
    "information). It is also the only final pair with no literature at all.")
add_body(doc,
    "The LSD (lysergide) + mianserin row lists \"Serotonin Antagonists\" as a shared class, but the direction "
    "verdict is attenuation, so the shared label does not mean a shared mechanism: MeSH lists LSD as both serotonin "
    "agonist and antagonist, and the class label is coarse here rather than indicative of triviality.")
add_body(doc,
    "Figure 3 shows the evidence behind each final pair.")

add_figure(doc,
    "Fig. 3. Evidence behind each final pair. The left panel splits the shared target genes by direction of effect: "
    "blue = both compounds activate or both block the gene product (effects may add), orange = one activates and the "
    "other blocks (effects may cancel), grey = the direction could not be established for at least one of the two. "
    "The right panel counts shared pathways, for which no direction is available.",
    "fig3_evidence_breakdown.png")

add_body(doc,
    "Grey dominates every bar, so for most shared genes the direction of effect is unknown. Bar length is not "
    "evidence of potentiation; only the colours say whether a pair is expected to get stronger or weaker. Where the "
    "colours are readable, they split the final pairs into potentiation candidates (levorphanol + phencyclidine, "
    "cocaine + mazindol), attenuation candidates (LSD + mianserin, LSD + aripiprazole, mdma + sertraline), and a "
    "mixed one (psilocin + mianserin). Three pairs are expected to become weaker (attenuation): LSD + mianserin, "
    "LSD + aripiprazole, and mdma + sertraline. Two are expected to become stronger (potentiation): levorphanol + "
    "phencyclidine and cocaine + mazindol. One is mixed: psilocin + mianserin. The ketanserin evidence supports the "
    "5-HT2A pairs at class level only: ketanserin is not one of the compounds in the pairs.")

add_heading(doc, "4.3 One paragraph per final pair (5.3)", 2)
add_body(doc,
    "Figure 4 maps every route between the two compounds of each final pair: shared target genes (boxes), shared "
    "CYP enzymes (purple), and shared pathways (grey dots), with link shape giving the direction of effect. It is "
    "placed here before the per-pair paragraphs because it shows how few shared genes have a known direction.")

add_figure(doc,
    "Fig. 4. Every route between the two compounds of each final pair: shared target genes (boxes), shared CYP "
    "enzymes (purple) and shared pathways (grey dots), with link shape giving the direction of effect and box colour "
    "saying whether the two compounds push the gene the same way, opposite ways or unknown. One panel per pair; the "
    "footer of each panel counts how many shared genes have a direction on both sides.",
    "fig4_pair_paths.png")

add_body(doc,
    "Across the six pairs only 16 of 83 shared (pair, gene) links have a direction on both sides, and each panel's "
    "footer gives that count. The verdicts therefore rest on a handful of resolved links, not on the size of the web.")
add_body(doc,
    "Levorphanol + phencyclidine (rank 1, score 0.69, potentiation). Both compounds act at the NMDA receptor, and "
    "the direction layer finds both blocking it (GRIN1, GRIN2A, GRIN2B). Levorphanol is an opioid that is also an "
    "NMDA antagonist—shown to block NMDA-receptor-mediated neurotoxicity in cultured mouse cortical neurons "
    "(Choi, Peters and Viseskul 1987, PMID 3039122)—and phencyclidine is the canonical NMDA channel blocker, so "
    "addition at that receptor is the mechanism. This is the thinnest evidence of the six pairs: the direction calls "
    "rest on PubChem assay mode with as little as one active call per gene, the levorphanol evidence is mouse neurons "
    "in vitro rather than humans, and no study of the two given together was located. Literature supports this at "
    "mechanism level in animal tissue, not for this pair in humans.")
add_body(doc,
    "LSD (lysergide) + mianserin (rank 2, score 0.53, attenuation). LSD activates 5-HT2A while mianserin blocks it, "
    "so the 5-HT2A route points to attenuation. This is supported at class level by human studies in which the "
    "5-HT2A antagonist ketanserin given before 100 μg LSD almost fully blocked the acute subjective response, and "
    "ketanserin 40 mg given 1 hour after 100 μg LSD cut the duration of subjective effects from 8.5 hours to 3.5 "
    "hours without changing LSD pharmacokinetics (Preller et al. 2018, PMID 30355445; Becker et al. 2023, "
    "PMID 36342343). Mianserin was not the drug tested, so this is a mechanism-level, not a drug-level, confirmation. "
    "The shared class label \"Serotonin Antagonists\" does not override the attenuation verdict.")
add_body(doc,
    "LSD (lysergide) + aripiprazole (rank 3, score 0.50, attenuation). The same 5-HT2A antagonism logic applies: "
    "LSD activates 5-HT2A and aripiprazole is a 5-HT2A antagonist/partial agonist. The ketanserin evidence above "
    "supports the class-level mechanism; aripiprazole was not the drug tested. Literature supports this at class "
    "level, not for these two drugs.")
add_body(doc,
    "Psilocin + mianserin (rank 4, score 0.48, mixed). Psilocin activates 5-HT2A and mianserin blocks it, so the "
    "5-HT2A route points to attenuation; other shared genes of this pair point the other way, so the overall verdict "
    "is mixed (some targets add, some cancel). The ketanserin evidence is for LSD rather than psilocin, but both act "
    "as 5-HT2A agonists, so the antagonism is expected at the receptor level and was not tested for this pair. "
    "Literature supports this at class level.")
add_body(doc,
    "MDMA + sertraline (rank 5, score 0.47, attenuation). MDMA is a serotonin transporter substrate/releaser and "
    "sertraline blocks the transporter, so blocking SLC6A4 stops MDMA rather than adding to it. Three human studies "
    "show exactly this mechanism: citalopram 40 mg intravenously before 1.5 mg/kg MDMA attenuated most psychological "
    "effects and all cardiovascular/vegetative effects except body temperature (Liechti, Baumann, Gamma and "
    "Vollenweider 2000, PMID 10731626); paroxetine 20 mg/day for 3 days before 100 mg MDMA markedly decreased "
    "physiological and subjective effects despite about 30% higher MDMA plasma levels (Farre et al. 2007, "
    "PMID 17890444); and citalopram reduced the acute cardiovascular and vegetative effects of MDMA (Liechti and "
    "Vollenweider 2000, PMID 11106307). This pair reads \"attenuation\" and agrees with them; it must not be "
    "presented as a dangerous potentiation. Literature supports this at human-study level for the same mechanism.")
add_body(doc,
    "Cocaine + mazindol (rank 6, score 0.45, potentiation). Both compounds block the monoamine transporters, so "
    "addition is the mechanistic hypothesis. Both are classified as Dopamine Uptake Inhibitors, the direction layer "
    "agrees they act the same way, and every shared target gene is a hub gene—the no-hub run finds zero shared "
    "targets, so the pair's place in the robust set rests on the pathway term alone (a Jaccard of 1.0 that is itself "
    "vacuous). It is also the only final pair with no literature at all. The pair stays in the final six because "
    "selection rule 2 compares source arms, which are administrative labels, not pharmacology; the rule was "
    "deliberately not rewritten after seeing the result. The three weaknesses—same mechanism class, robustness "
    "caveat, no literature—must all be stated. No human interaction study was located for this pair; addition is a "
    "mechanistic hypothesis only.")

add_heading(doc, "4.4 Validation against documented interactions (5.4)", 2)
add_body(doc,
    "The score was tested against a reference list of 60 documented interacting pairs (46 pharmacodynamic, 14 "
    "metabolic; data/known_interactions.csv). The metric is AUROC of documented pairs vs all other scored pairs, "
    "where other pairs include unknown interactions and so the AUROC is conservative (0.5 = chance).")
add_body(doc,
    "Figure 5 shows where each documented pair ranks in the full list.")

add_figure(doc,
    "Fig. 5. Answer-key test. Each dot is a documented interacting pair (60 pairs; filled dot = official source "
    "found, hollow = weak or no source); its position is where our score ranks it among all 1128 pairs (100% = "
    "highest). Blue = metabolic, orange = pharmacodynamic.",
    "fig5_validation_ranks.png")

add_body(doc,
    "Using the score without the enzyme layer (the independent test, score_noenzyme): serotonergic, MAOI, and QT "
    "pairs AUROC 0.76 (n = 18); metabolic pairs with official sources and no piperonyl butoxide AUROC 0.80 "
    "(n = 7, p = 0.0027); additive-sedation pairs (opioid or barbiturate + benzodiazepine) AUROC 0.41 (n = 28), "
    "at or below chance because the two drugs act on different receptors. Adding the enzyme layer (drug-label-based, "
    "so partly circular with the answer key) lifts those same two subsets to 0.86 (serotonergic/MAOI/QT) and 0.92 "
    "(metabolic): the all-pairs figures are different numbers (all 14 metabolic pairs give 0.86 on the no-enzyme "
    "score, against 0.80 for the 7 with official sources), and printed bare they read as one number stated twice. "
    "The score finds shared-target and metabolic overlap, not every interaction; the sedation result is a built-in "
    "blind spot, and the metabolic result rests on few pairs. The 7 piperonyl butoxide pairs hold the PK result down, "
    "not up: dropping them raises PK AUROC from 0.83 to 0.92, but without them PK has only 7 pairs and the estimate "
    "is unstable.")
add_body(doc,
    "The pharmacodynamic failure is concentrated in additive-sedation pairs. Split on the no-enzyme score: sedation "
    "pairs (28 pairs) AUROC 0.41; serotonergic, MAOI, and QT pairs (18 pairs) AUROC 0.76 (p = 1.1e-07). The same "
    "split on score_noenzyme: sedation 0.41, serotonergic/MAOI/QT 0.76. On the full score: sedation 0.37, "
    "serotonergic/MAOI/QT 0.86. The all-pairs figures are different: full score all 14 metabolic pairs 0.83 "
    "(p = 1.1e-05), full score all 46 PD pairs 0.56 (p = 0.086). Always print the subset and its n beside an AUROC.")
add_body(doc,
    "This blind spot is repaired, outside the score, by a pharmacological class layer built from PubChem MeSH "
    "pharmacological classification (43 of 49 compounds, 123 class rows). A pre-specified CNS-depressant rule—that "
    "both compounds carry a class from a fixed list (Narcotics; Analgesics, Opioid; Hypnotics and Sedatives; GABA "
    "Modulators; Anti-Anxiety Agents; Anesthetics, Intravenous; Adjuvants, Anesthesia; Central Nervous System "
    "Depressants; Barbiturates)—reaches AUROC 0.98 on the same 28 sedation pairs that the main score scores at "
    "0.37 (p < 1e-99, n = 28). The rule flags 66 of 1,128 pairs (5.9%), does nothing outside its target (PD pairs "
    "other than sedation AUROC 0.48, PK pairs 0.48—both chance), and repairs exactly one blind spot. It is partly "
    "circular by construction: the sedation pairs are in the answer key because a regulator issued a class-level "
    "warning, and the rule asks whether both drugs belong to depressant classes. The right reading is not \"we "
    "discovered these interactions\" but \"this interaction type is reachable only through human-curated "
    "pharmacological knowledge, not through molecular data.\" The rule is reported separately, never merged into the "
    "pair score.")
add_body(doc,
    "The pre-specified class list has a flaw that was not foreseen and is kept visible: \"Anti-Anxiety Agents\" is "
    "an indication class, not a depressant mechanism, and it pulls SSRIs (fluvoxamine) into the flagged set. A "
    "post-hoc variant without that class flags 55 pairs instead of 66 and still catches all 28 sedation pairs; the "
    "pre-specified rule stays the primary result and the variant is labelled post-hoc.")
add_body(doc,
    "Beyond the answer key the rule flags 38 further pairs, and they are not of equal quality. They split into three "
    "groups, and only the middle one is reportable: group A (21 trivial pairs, both compounds in the same arm—opioid "
    "+ opioid, benzodiazepine + benzodiazepine—summarised in one sentence, not listed); group B (6 reportable pairs, "
    "all an opioid plus phenobarbital: methadone + phenobarbital, score 0.04, 6 shared genes; fentanyl + "
    "phenobarbital, 0.01, 3 shared genes; codeine + phenobarbital, 0.01, 2 shared genes; dextropropoxyphene + "
    "phenobarbital, 0.00, 0 shared genes; levorphanol + phenobarbital, 0.00, 0 shared genes; pethidine + "
    "phenobarbital, 0.00, 0 shared genes)—three of these six share zero target genes and score 0.00, yet both "
    "compounds are classified as CNS depressants, and they are the concrete face of the blind spot. They are "
    "hypotheses of the \"may become stronger\" type, are not part of the frozen final pairs, and were never selected "
    "by the rules in section 4.2; group C (11 pairs, all containing fluvoxamine, flagged only because of the "
    "\"Anti-Anxiety Agents\" class—our own false positives, reported as evidence that the list has a flaw, not as "
    "candidates). One caveat for honesty: fluvoxamine + methadone is a documented interaction, but through CYP "
    "inhibition raising methadone levels, not additive CNS depression—the rule reaches a right answer for the wrong "
    "reason.")
add_body(doc,
    "As examples of the blind spot, name only the 6 opioid + phenobarbital pairs of group B. Group A gets one "
    "sentence; group C is presented as our own false positives. Never list all 38 and never add any of them to the "
    "frozen final pairs.")

add_heading(doc, "4.5 Individual differences (5.5)", 2)
add_body(doc,
    "ClinPGx (formerly PharmGKB; API api.clinpgx.org/v1, accessed 2026-12-14) holds pharmacogenomic evidence "
    "linking gene variants to drug exposure or response. Twenty-three of the 49 compounds have at least one ClinPGx "
    "record (495 records: clinical annotations, CPIC/DPWG guidelines, drug-label annotations). Twenty-one compounds "
    "pass the filter that keeps a row only if its strongest evidence is a guideline or a drug label, or the gene is "
    "in a pharmacogene family (CYP, UGT, ABC, SLC, HLA, DPYD, COMT, HTR, DRD, OPRM); chlorpromazine and pethidine "
    "have ClinPGx records but nothing that passes that filter, so the two counts are both correct—say which one is "
    "meant.")
add_body(doc,
    "Figure 6 shows the ClinPGx evidence matrix.")

add_figure(doc,
    "Fig. 6. Individual differences. Dark cells mark genes for which a dosing guideline (CPIC, DPWG or CERSI) or a "
    "drug-label annotation exists; lighter cells are ClinPGx clinical annotations of high, moderate or low evidence. "
    "23 compounds have ClinPGx evidence.",
    "fig6_pgx_matrix.png")

add_body(doc,
    "CYP2D6 is the dominant gene, with dosing guidelines for most antipsychotics, SSRIs, and codeine. Because many "
    "of the top enzyme-mechanism pairs involve a CYP2D6 inhibitor and a CYP2D6 substrate, a person's genotype (poor "
    "vs ultrarapid metaboliser) and phenoconversion by the inhibitor could make the same pair more or less hazardous. "
    "This is a hypothesis about individual differences; no doses or clinical advice are given. Illicit substances are "
    "mostly absent from ClinPGx, which is a data gap, not evidence of no variation.")
add_body(doc,
    "Table 3 lists the 11 compounds with a dosing guideline (CPIC, DPWG, or CERSI). Drug-label annotations and "
    "clinical annotations are in the full 98-row table.")

add_table_caption(doc,
    "Table 3. Compounds with a dosing guideline (CPIC, DPWG or CERSI). Drug-label annotations and clinical "
    "annotations are in the full 98-row table, report/tables/table_pgx_full.md.")

markdown_to_docx_table(doc, """
| compound | gene | strongest ClinPGx evidence | type |
|---|---|---|---|
| aripiprazole | CYP2D6 | guideline (DPWG) | DPWG |
| citalopram | CYP2C19 | guideline (DPWG) | DPWG |
| citalopram | CYP2D6 | guideline (DPWG) | DPWG |
| citalopram | SLC6A4 | guideline (CPIC) | CPIC |
| citalopram | HTR2A | guideline (CPIC) | CPIC |
| clozapine | ACKR1 | guideline (CERSI) | CERSI |
| clozapine | CYP1A2 | guideline (DPWG) | DPWG |
| clozapine | CYP2D6 | guideline (DPWG) | DPWG |
| codeine | CYP2D6 | guideline (CPIC) | CPIC |
| codeine | COMT | guideline (CPIC) | CPIC |
| codeine | OPRM1 | guideline (CPIC) | CPIC |
| fentanyl | COMT | guideline (CPIC) | CPIC |
| fentanyl | OPRM1 | guideline (CPIC) | CPIC |
| fluoxetine | HTR2A | guideline (CPIC) | CPIC |
| fluoxetine | CYP2D6 | guideline (DPWG) | DPWG |
| fluoxetine | SLC6A4 | guideline (CPIC) | CPIC |
| fluvoxamine | CYP2D6 | guideline (DPWG) | DPWG |
| fluvoxamine | HTR2A | guideline (CPIC) | CPIC |
| fluvoxamine | SLC6A4 | guideline (CPIC) | CPIC |
| fluvoxamine | CYP2C19 | guideline (DPWG) | DPWG |
| haloperidol | CYP2D6 | guideline (DPWG) | DPWG |
| methadone | OPRM1 | guideline (CPIC) | CPIC |
| methadone | CYP2B6 | guideline (CPIC) | CPIC |
| methadone | CYP2D6 | guideline (CPIC) | CPIC |
| methadone | COMT | guideline (CPIC) | CPIC |
| paroxetine | HTR2A | guideline (CPIC) | CPIC |
| paroxetine | SLC6A4 | guideline (CPIC) | CPIC |
| paroxetine | CYP2D6 | guideline (CPIC) | CPIC |
| sertraline | HTR2A | guideline (CPIC) | CPIC |
| sertraline | SLC6A4 | guideline (CPIC) | CPIC |
| sertraline | CYP2C19 | guideline (CPIC) | CPIC |
| sertraline | CYP2B6 | guideline (CPIC) | CPIC |
| sertraline | CYP2D6 | guideline (DPWG) | DPWG |
""")

add_body(doc,
    "Twenty-three compounds have ClinPGx evidence, and 21 pass the guideline/label/pharmacogene-family filter; "
    "Table 3 lists the 11 with a dosing guideline. No compound or pair shows enrichment of drug targets in disease "
    "gene sets that survives multiple-testing correction. A GEO expression analysis of three human postmortem brain "
    "series (GSE174409 opioid use disorder, GSE87194 schizophrenia, GSE101521 major depressive disorder) found no "
    "compound with q < 0.05 in any context after Benjamini-Hochberg correction; individual genes (ADRA2A, HTR1A in "
    "opioid use disorder nucleus accumbens) can be named descriptively, but the pair-level overlap test is a null "
    "result (no compound reaches significance, and the pair-level p-values are not evidence). A CTD curated gene-"
    "disease overlap analysis likewise found enrichment carried by well-known aminergic and opioid genes—behaving "
    "like a positive control for the target profiles rather than evidence for a drug-drug interaction. The "
    "neuropsychiatric link is therefore descriptive, not confirmatory.")

# ---------- 5. Limitations ----------
add_heading(doc, "5. Limitations and counter-evidence", 1)
add_body(doc,
    "Species mixing: genes from different species are compared by symbol only, which is an approximation. Identifier "
    "mapping ambiguity: INCB list rows are not unique compounds, the INCB lists differ from national legal lists and "
    "from all clinically used psychiatric drugs, and unmatched or ambiguous PubChem links were excluded rather than "
    "guessed. Absence of experimental validation: every final pair is a computational hypothesis; no pair was tested "
    "in a dedicated interaction experiment for this project. Database coverage bias: well-studied compounds (cocaine, "
    "clozapine, deltamethrin) get more genes than rarely studied ones; ChEMBL holds no curated mechanism row for LSD, "
    "psilocin, phencyclidine, or mianserin, and mianserin is an approved phase-4 drug, so the gap is database coverage "
    "rather than the compounds being illicit. Author-chosen thresholds: all selection and score thresholds (10 genes, "
    "5 genes, structure cut 0.7/0.8, cap 2, min-score 0.1, top-100 robustness, top-12 direction cut-off) are the "
    "authors' choices, listed as such and not sensitivity-analysed. Unverified reference list: the answer-key sources "
    "were searched and partly verified—a PubMed search looked for a paper naming both drugs of each pair (12 pairs now "
    "carry a PMID with a full bibliographic record fetched from PubMed), and the source documents were read one by one, "
    "which exposed three defects: three QT pairs had cited a methadone label that names neither of their drugs (re-cited "
    "from the most relevant label on 2026-12-15), two stored URLs were dead (the 2016 FDA Drug Safety Communication, now "
    "archived at HTTP 404, and the FDA CYP2D6 page, HTTP 404—live replacements are in the document table), and four US "
    "chlorpromazine labels contain no QT, torsades, or ECG statement at all, so chlorpromazine's QT attribution rests on "
    "the citalopram (CELEXA) label naming it, not on its own labelling. Full texts of the PubMed-only references were "
    "read at abstract level only. The pharmacodynamic pairs were not detected by the score: additive-sedation pairs score "
    "at or below chance (AUROC 0.37 on the full score, 0.41 on the independent no-enzyme score), and only a human-curated "
    "pharmacological class layer recovers them (AUROC 0.98 on the same 28 pairs)—a result that is partly circular, repairs "
    "only that one case, and rests on a pre-specified class list with a flaw (the \"Anti-Anxiety Agents\" class pulls "
    "fluvoxamine in, fixed in a post-hoc variant that still catches all 28 sedation pairs).")
add_body(doc,
    "Layers not used: openFDA FAERS was tested as an extra layer but not used in the score—only 22 of 49 compounds have "
    "a FAERS name (illicit substances and pesticides do not), adverse-event-term similarity is at chance for PD pairs "
    "(AUROC 0.53) and confounded by co-reporting (Spearman 0.69 with co-reporting), and the no-api-key cap limits a count "
    "query to 500 terms. AOP-Wiki was queried twice and both routes failed: the stressor route covered only 11 of 49 "
    "compounds and no narcotic at all, so it was rejected on coverage; the gene route (entering through molecular "
    "initiating event proteins mapped to human genes via the Protein Ontology and UniProt) recovered 41 of 49 compounds "
    "and produced 4 candidate pairs, all of which were then rejected on the direction of effect—AOP 58 (NR1I3/CAR "
    "suppression leading to hepatic steatosis) requires a compound that switches CAR off, but the three pesticides are "
    "active in CAR agonist assays and inactive in every CAR antagonist assay, and oxazepam enters through the PPAR arm "
    "only as a PPARG antagonist while the AOP requires more PPAR signalling. The usable yield from AOP-Wiki is zero pairs; "
    "neither route recovers the additive-sedation blind spot. BindingDB, LINCS, and ClinicalTrials.gov were collected but "
    "are not used in any result and are listed as future work. Negative results: the pathway layer's shared pathways are "
    "generic CNS terms (neuroactive ligand-receptor interaction, serotonergic synapse, ADHD/autism) and did not improve "
    "pharmacodynamic pairs; the GEO disease-gene overlap is a null result at the pair level; the CTD automated access is "
    "protected by a bot check that was not bypassed (data were downloaded manually); and target-set Jaccard clustering of "
    "compounds was degenerate (23 of 31 compounds in one cluster) and was replaced by structure clustering. "
    "Counter-evidence: Cheng, Kovacs, and Barabasi (2019, Nature Communications 10:1197) report that shared targets do "
    "not predict therapeutic drug combinations; the score is a hypothesis-prioritisation tool, not a validated predictor.")
add_body(doc,
    "These results are computational hypotheses derived from public databases. They do not establish clinical effects, are "
    "not validated antidotes or therapies, and must not be used for medical decisions or for responding to poisoning. No "
    "combination or dose was searched, ranked, or reported for its capacity to increase toxicity: \"stronger\" here means "
    "a larger predicted overlap of molecular targets, nothing more.")

# ---------- 6. Conclusion ----------
add_heading(doc, "6. Conclusion", 1)
add_body(doc,
    "Six cross-class compound pairs were nominated by a rule-based pipeline that mined 12 public databases for shared "
    "target genes, shared pathways, and available enzyme data, and then applied four stated filters (robust to hub-gene "
    "removal, cross-class, multi-database evidence, and direction of effect known for at least one shared gene). Two are "
    "hypothesised to become stronger (levorphanol + phencyclidine at the NMDA receptor; cocaine + mazindol at the "
    "monoamine transporters—the latter with the serious caveats that it is near-trivial in mechanism, rests on a vacuous "
    "pathway Jaccard for its robustness, and has no literature). Three are hypothesised to become weaker (LSD + mianserin, "
    "LSD + aripiprazole, and mdma + sertraline, all through 5-HT2A or transporter antagonism, supported at class level or "
    "by human studies of the same mechanism). One is mixed (psilocin + mianserin). What would falsify them: a directed "
    "interaction study of the pair showing no potentiation or attenuation; a direction-annotated activity source confirming "
    "opposite actions at the key shared targets; or a pharmacovigilance signal contradicting the predicted direction. The "
    "pipeline's blind spot—additive sedation between drugs that share no gene—is real and is repaired only by a partly "
    "circular, human-curated pharmacological class layer, which itself flags the opioid + phenobarbital pairs as the "
    "clearest example. The score ranks candidates; it does not estimate effect size or clinical risk.")

# ---------- 7. References ----------
add_heading(doc, "7. References", 1)
refs = [
    "1. Rivals I, Personnaz L, Taing L, Potier MC. Enrichment or depletion of a GO category within a class of genes: "
    "which test? Bioinformatics. 2007;23(4):401-407. doi:10.1093/bioinformatics/btl633",
    "2. Benjamini Y, Hochberg Y. Controlling the false discovery rate: a practical and powerful approach to multiple "
    "testing. J R Stat Soc Series B Stat Methodol. 1995;57(1):289-300. "
    "doi:10.1111/j.2517-6161.1995.tb02031.x",
    "3. Judson RS, Houck KA, Martin MT, Richard AM, Knudsen TB, et al. Editor's Highlight: Analysis of the effects of "
    "cell stress and cytotoxicity on in vitro assay activity across a diverse chemical and assay space. Toxicol Sci. "
    "2016;152(2):323-339. doi:10.1093/toxsci/kfw092",
    "4. Cheng F, Kovacs IA, Barabasi AL. Network-based prediction of drug combinations. Nat Commun. 2019;10:1197. "
    "doi:10.1038/s41467-019-09186-x",
    "5. Sparck Jones K. A statistical interpretation of term specificity and its application in retrieval. J Doc. "
    "1972;28(1):11-21. doi:10.1108/eb026526",
    "6. Davis AP, Wiegers TC, Sciaky D, et al. Comparative Toxicogenomics Database: update 2027. Nucleic Acids Res. "
    "Published online 2026 Oct 23. doi:10.1093/nar/gkag1041. PMID 42922360.",
    "7. Choi DW, Peters S, Viseskul V. Dextrorphan and levorphanol selectively block N-methyl-D-aspartate receptor-"
    "mediated neurotoxicity on cortical neurons. J Pharmacol Exp Ther. 1987;242(2):713-720. PMID 3039122.",
    "8. Preller KH, Burt JB, Ji JL, et al. Changes in global and thalamic brain connectivity in LSD-induced altered "
    "states of consciousness are attributable to the 5-HT2A receptor. eLife. 2018;7:e35082. "
    "doi:10.7554/eLife.35082. PMID 30355445.",
    "9. Becker AM, Klaiber A, Holze F, et al. Ketanserin reverses the acute response to LSD in a randomized, double-"
    "blind, placebo-controlled, crossover study in healthy participants. Int J Neuropsychopharmacol. 2023;26(2):97-106. "
    "doi:10.1093/ijnp/pyac075. PMID 36342343.",
    "10. Holze F, Vizeli P, Ley L, et al. Acute dose-dependent effects of lysergic acid diethylamide in a double-blind "
    "placebo-controlled study in healthy subjects. Neuropsychopharmacology. 2021;46(3):537-544. "
    "doi:10.1038/s41386-020-00883-6. PMID 33059356.",
    "11. Liechti ME, Baumann C, Gamma A, Vollenweider FX. Acute psychological effects of MDMA are attenuated by the "
    "serotonin uptake inhibitor citalopram. Neuropsychopharmacology. 2000;22(5):513-521. PMID 10731626.",
    "12. Liechti ME, Vollenweider FX. The serotonin uptake inhibitor citalopram reduces acute cardiovascular and "
    "vegetative effects of MDMA in healthy volunteers. J Psychopharmacol. 2000;14(3):269-274. PMID 11106307.",
    "13. Farre M, Abanades S, Roset PN, et al. Pharmacological interaction between MDMA (ecstasy) and paroxetine: "
    "pharmacological effects and pharmacokinetics. J Pharmacol Exp Ther. 2007;323(3):954-962. "
    "doi:10.1124/jpet.107.129056. PMID 17890444.",
    "14. Tancer M, Johanson CE. The effects of fluoxetine on the subjective and physiological effects of MDMA in humans. "
    "Psychopharmacology (Berl). 2007;189(4):565-573. doi:10.1007/s00213-006-0576-z. PMID 17047932.",
]
for r in refs:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Cm(1.0)
    p.paragraph_format.first_line_indent = Cm(-1.0)
    run = p.add_run(r)
    run.font.name = "Times New Roman"
    run.font.size = Pt(10)

add_body(doc,
    "Database retrieval dates (from provenance_log.csv): PubChem PUG REST and PUG-View, accessed 2026-12-13 and "
    "2026-12-14; ChEMBL (EMBL-EBI), accessed 2026-12-14; STRING (EMBL-EBI), enrichment against KEGG, Reactome, and "
    "WikiPathways, accessed 2026-12-14; NCBI Gene, accessed 2026-12-14; ClinPGx (formerly PharmGKB), API "
    "api.clinpgx.org/v1, accessed 2026-12-14; CTD Batch Query, downloaded manually by the user under the non-commercial "
    "terms, accessed 2026-12-14 (cite reference 6); GEO (NCBI), GSE174409, GSE87194, GSE101521, accessed 2026-12-14 "
    "(all three accessions confirmed live on 2026-12-15); PubMed / NCBI E-utilities, accessed 2026-12-14; FDA drug "
    "labels and DailyMed (NLM), accessed 2026-12-14 and 2026-12-15; INCB Yellow and Green Lists; WHO ATC classification, "
    "groups N05A and N06A; WHO Prequalification, Vector Control Products assessment of piperonyl butoxide, 8 June 2021, "
    "accessed 2026-12-14; AOP-Wiki, public JSON API, queried 2026-12-14 (not used in any result).",
    size=9, italic=True)

doc.save(OUT)
print(f"Saved: {OUT}")
print(f"Figures dir used: {FIG_DIR}")
print(f"Figure files found: {sorted(os.listdir(FIG_DIR)) if os.path.isdir(FIG_DIR) else 'NOT FOUND'}")
