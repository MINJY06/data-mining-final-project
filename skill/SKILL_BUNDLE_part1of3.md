# SKILL BUNDLE - VERSION 2026-12-15-renum - PART 1 OF 3

STOP. This is part 1 of 3. The instructions are incomplete until all 3 parts arrive.
Reply with exactly `PART 1 OF 3 RECEIVED` and nothing else. Do NOT write the report yet,
do not summarise, do not comment on the content.

---

# SKILL BUNDLE - VERSION 2026-12-15-renum

This single file is the COMPLETE instruction set. You are reading it because you have no access
to the project's files: everything you are allowed to use is below, and nothing else exists for you.

Before you write anything, do these three things in your reply:
1. State the version: `SKILL VERSION: 2026-12-15-renum`.
2. Confirm you can see the line `=== END OF SKILL BUNDLE ===` at the very bottom. If you cannot,
   the paste was cut off - say so and do NOT write the report, because the parts you need are missing.
3. List the 8 figure files named below. A finished report contains all 8.

The figure files that must each appear once in the report, inserted AND cited in the text:
  - figures/fig1_selection_funnel.png
  - figures/fig2_top_pairs.png
  - figures/fig3_evidence_breakdown.png
  - figures/fig4_pair_paths.png
  - figures/fig5_validation_ranks.png
  - figures/fig6_pgx_matrix.png
  - figures/figS1_data_coverage.png
  - figures/figS2_score_distribution.png

You cannot open these image files, and you are not expected to. Insert each one as a markdown image
line - `![Caption](figures/<name>.png)` - using the caption given for it in the figure-captions section
at the end of this bundle. Writing the line IS inserting the figure; do not say a figure is unavailable.

---

<!-- ===== BEGIN skill/SKILL.md ===== -->

---
name: interaction-network-report
description: Writes the English final report of the multi-database compound-interaction mining project, using the frozen conclusions in skill/findings, the extracted data in data/, the analysis results in experiment/results, and the figures/tables produced by skill/scripts. Use when asked to write, regenerate or revise the final report.
---

<!-- 한국어 메모: 이 파일은 Solar Pro4가 읽는 지침서입니다. 영문 보고서 품질을 위해 본문은 영어로 둡니다.
     보고서 문장이 마음에 안 들면 report/ 파일을 고치지 말고 이 파일(또는 references/)의 지침을 고치세요. -->

## IF YOU FETCHED THIS FILE FROM A URL, STOP

This file alone is NOT enough. It points at other files (`references/`, `findings/`, `sources/`)
that you cannot open. Fetch this instead, which contains this file and all of them:

    https://raw.githubusercontent.com/MINJY06/data-mining-final-project/main/skill/SKILL_BUNDLE.md

(If you are already reading this inside SKILL_BUNDLE.md, ignore this section - you have everything.)

## SKILL VERSION: 2026-12-15-renum

Before writing anything, state this version string once in your REPLY (not in the report): `SKILL VERSION: 2026-12-15-renum`. If you cannot see that line at the top of this file, you are reading an OLD COPY of the skill and must say so instead of writing the report. This version requires EIGHT figures; a report with seven is wrong.

# Purpose

Write a concise English report (target 10-12 pages, hard limit 20) that explains how compound pairs with
possible interaction were identified from several public databases, and why each final pair may interact.
The report is graded on: database diversity, how databases were linked, figure/table readability,
reproducibility from this skill, and brevity. Prefer figures and tables over prose.

# Files to read, in this order

1. `skill/findings/fact_sheet.md`        - GENERATED: every number you may quote, the layer-status table, top pairs, validation, negative results
2. `skill/findings/figure_captions.md`   - GENERATED: caption, reading guide and take-away for each figure
3. `skill/references/project_record.md`  - what was done, the reason for each design choice, what did not work, citable literature
4. `skill/references/report_spec.md`     - section list, word budgets, where each figure and table goes
5. `skill/references/methods_definitions.md` - exact wording of formulas, thresholds, evidence tiers
6. `skill/references/db_descriptions.md` - one-paragraph description of each database
7. `skill/references/safety_and_sources.md` - wording rules, allowed sources, mandatory disclaimer
8. `skill/findings/final_pairs.csv` and `evidence_table.csv` - the FROZEN final pairs, with direction counts, verdict, caveats and literature notes (`evidence_table.csv` also carries the per-gene direction)
9. `skill/sources/attempt_log.md`        - table of attempts, failures and decisions (use for Limitations and Methods)
10. `skill/sources/` also holds everything else the report needs, copied in on every build so that this skill is self-contained:
    - `provenance_log.csv` - retrieval dates for the database citations in the References section
    - `pair_literature_notes.csv`, `direction_curated.csv` - the PubMed IDs and document quotes behind the pairs and the direction calls
    - `known_interactions.csv`, `known_interaction_documents.csv` - the reference pairs, their source URLs, verification grades and access dates
    - `compounds_final.csv`, `README.md` - the compound list and the data dictionary
    - `table1_coverage.md`, `table2_final_pairs.md`, `table_pgx.md` - the rendered tables, copy unchanged
    - `pair_direction_gene.csv`, `pair_direction_summary.csv` - the per-gene direction calls behind Fig. 3
11. Figures are in `report/figures/*.png`. You are NOT expected to open them, and in most runs you cannot - if you are reading this through a pasted bundle there is no file system at all. That changes nothing: insert each figure as a markdown image line `![Caption](figures/<name>.png)`, taking the caption from `figure_captions.md`, which is written for exactly this purpose. Writing that line IS inserting the figure. Never skip a figure, and never write that a figure is unavailable, because you cannot see the image. What you must not do is INVENT a description: say only what the caption and take-away say. (An earlier version of this rule said to leave figures out when the folder could not be opened; that was wrong and produced reports with figures missing.)

# Hard rules

1. **Do not choose or change the conclusions.** The final pairs are exactly the rows of `final_pairs.csv`, in that order. The overall conclusion (which layers work, which do not) is the one in `fact_sheet.md`; do not soften or reverse it.
2. **Every number must come from a file** listed above, preferably `fact_sheet.md` (counts, scores, p-values, thresholds). Never estimate or invent numbers, genes, pathways, trials or citations.
3. Describe as *used* only the databases listed as done in the layer-status table of `fact_sheet.md`. Layers whose status in that table contains NOT USED (for example FAERS, AOP-Wiki) go into Limitations or Negative results, never into Results. No layer is marked 'NOT collected'; resources that were never collected at all are listed at the end of `db_descriptions.md` and belong in Limitations as future work.
4. Use the generated figures and tables unchanged (`report/figures/*.png`; the tables are copied into `skill/sources/`). THERE ARE EIGHT FIGURE FILES - fig1_selection_funnel, fig2_top_pairs, fig3_evidence_breakdown, fig4_pair_paths, fig5_validation_ranks, fig6_pgx_matrix, figS1_data_coverage, figS2_score_distribution - and a finished report contains all eight. Count them before you finish. Every figure that exists must be inserted with the caption from `figure_captions.md`, cited in the text, and followed by its take-away in your own words. Do not mention a figure whose file does not exist.
5. Language: English only. Neutral, concise academic style. Call results *candidates* or *hypotheses*; never "proven", "dangerous combination" or "antidote".
6. No dosage, synthesis, acquisition or use instructions. Include the mandatory disclaimer from `safety_and_sources.md`.
7. Outside sources: only peer-reviewed papers or official institutions (e.g. FDA, OECD, NIH). No blogs or sources without provenance. If a claim has no source in the provided files, omit it.
8. Never edit the draft by hand to fix style. Style problems are fixed in this skill, then the report is regenerated.

# Workflow

```powershell
python skill/scripts/make_figures.py        # writes report/figures/*.png and report/tables/*.md  (Fig. 1, 2, 4, S1, Table 1; Fig. 3 and Table 2 after freezing)
python skill/scripts/make_pair_path_figure.py   # writes report/figures/fig4_pair_paths.png (needs networkx; run after freezing)
python skill/scripts/build_fact_sheet.py    # writes skill/findings/fact_sheet.md and figure_captions.md
# write report/report_draft.md following report_spec.md
python skill/scripts/build_report.py --max-words 3500   # writes report/final_report.docx and warns on length
python experiment/check_report.py            # checks the draft: all eight figures inserted AND cited, Fig. 4 opening 5.3,
                                             # every frozen pair and caveat present, word count. Run it before calling the report done.
```

# Pending parts (state of the project when this skill was written)

The compound list, target/pathway profiles, pair scores, validation and figures 1, 2, 5, 6, S1, S2 are finished. Figures 3 and 4 exist as well (both need the frozen pairs, which are frozen): Fig. 3 goes in Results 5.2 and Fig. 4 in Results 5.3. There are EIGHT figures in total (1, 2, 3, 4, 5, 6, S1, S2) and every one of them must appear in the report. The enzyme + pharmacogenomics layer (ClinPGx) is finished (fact sheet section 9, Fig. 6, Table PGx); mind its CIRCULARITY WARNING.
The CTD chemical-gene layer (section 10), the CTD disease-gene analysis (section 11) and the GEO disease layer (section 7). Frame section 7 exactly as the fact sheet does: the pair-level overlap test is a NULL result (no compound reaches significance) and must be reported as such, while the individual genes it names may still be listed descriptively, together with the explicit statement that no pair-level association was found and that the pair-level p-values are not evidence are finished. AOP-Wiki was tried twice: the stressor route failed on coverage (section 12) and the gene route (section 13) gave 41/49 coverage and 4 effect-level candidates, all of which were then REJECTED because the direction of effect was opposite to what the AOP requires. Describe both routes and the rejection; AOP-Wiki contributes no pair, and neither route fixes the additive-sedation blind spot. Never list the four AOP-58 pairs as findings.
The pharmacological class layer (fact sheet section 16) is the one repair of the blind spot that worked: a pre-specified CNS-depressant rule reaches AUROC 0.98 on the sedation pairs the score misses (0.37). Whenever the blind spot or Fig. 5 is discussed, give BOTH numbers and the three caveats in section 16 - it is partly circular, it fixes only that one case, and our own pre-specified class list has a flaw we left visible. Never merge it into the pair score and never call it a discovery. The pairs the rule flags beyond the answer key are split into three groups in section 16 and must be written up that way: list ONLY the 6 opioid + phenobarbital pairs of group B, as the concrete face of the blind spot (three of them share no gene at all and score 0.00); give group A one sentence as trivial; present group C as our own false positives, not as candidates. Never print all 38 as one table and never add any of them to the frozen final pairs. The same class data is also attached to the final pairs as a triviality check (`shared_pharm_classes`, `class_caveat`): every non-empty `class_caveat` must appear in the text of 5.3, and cocaine + mazindol must be written up as near-trivial in mechanism (both dopamine uptake inhibitors, direction layer agreeing) as well as the only final pair with no literature.
Direction of effect (fact sheet section 14) annotates the top 12 cross-class pairs only: use it whenever those pairs are discussed, and ALWAYS repeat the MDMA + SSRI correction stated there (high score does not mean potentiation).
The final pairs are now FROZEN (fact sheet section 15, `skill/findings/final_pairs.csv`, Fig. 3, Fig. 4, Table 2). Write Results 5.2 and 5.3 from them, and:
- OPEN 5.3 WITH Fig. 4 (`figures/fig4_pair_paths.png`), before the per-pair paragraphs. It is the map of every route between the two compounds of a pair, and it prints each pair's unknown-direction count under its panel. A report that reaches the per-pair paragraphs without this figure is INCOMPLETE. Because the figure prints those counts, do NOT also write them out pair by pair in the body - there is no word budget for both;
- state the four selection rules (robust, cross-class, evidence, direction known) and the funnel given in section 15;
- state that the direction of effect is UNKNOWN for most shared genes (the grey part of every Fig. 3 bar). Bar length is not evidence of potentiation;
- copy the caveat block printed under Table 2. The `mdma + sertraline` row is flagged SUBSTRATE/RELEASER and must never be presented as a dangerous potentiation - its verdict is attenuation and it agrees with three human studies;
- say which pairs are expected to become STRONGER and which WEAKER. Take the membership from the `direction_verdict` column of `final_pairs.csv` and from the two bullets in fact sheet section 14 - never from memory and never from an older version of this file, because the frozen set changed once when the direction layer was widened. Note that one pair is 'mixed', not weaker, and that the ketanserin evidence supports the 5-HT2A pairs at class level only.
- Check the layer-status table in `fact_sheet.md` before writing. If `final_pairs.csv` is ever missing, write Results 5.1 and 5.4 only, say in 5.2 that the final pairs are pending, and do not invent pairs.
- If a layer is NOT collected, describe it once in Limitations as future work.

# Writing procedure

1. Read the files above. Build a fact sheet in your head: number of compounds, databases, records per database, thresholds, final pairs.
2. Write `report/report_draft.md` section by section using the budgets in `report_spec.md`.
3. Insert figures as `![Caption text](figures/<file>.png)` and tables as a `Table N. ...` line followed by the markdown table (copy from `report/tables/`).
4. Self-check before finishing:
   - Each final pair has: shared targets, shared pathways/key events, mechanism note (if any), source databases, and at least one limitation or counter-evidence sentence.
   - Total body words <= 3,500 (tables and captions excluded). Paragraphs <= 5 sentences.
   - No table repeats information that a figure already shows.
   - The Limitations section states: species mixing, ID-mapping ambiguity, author-chosen thresholds, unverified reference list, that pharmacodynamic pairs were not detected (Fig. 5), the layers not collected, the negative results, and the non-clinical nature.
   - Disclaimer present.
   - All EIGHT figures in `report/figures/` appear once each, in the section named in `report_spec.md`, with their captions, and each is cited in the text. Count the image lines in your draft: fewer than eight means one is missing, and the one most often forgotten is Fig. 4 in Results 5.3.
   - The Methods text mentions: the selection rule (Fig. 1), evidence tiers, potency filter, IDF + hub-excluded run, FDR, and that PubChem includes ChEMBL data.

<!-- ===== END skill/SKILL.md ===== -->

---

<!-- ===== BEGIN skill/references/report_spec.md ===== -->

# Report specification

Target: 10-12 pages (limit 20). Body <= 3,500 words (tables/captions/references excluded). Shorter is rewarded
when quality is equal, so cut prose before cutting figures.

| # | Section | Budget | Must contain |
|---|---|---|---|
| 1 | Abstract | <= 150 words | question, data sources (count), method in one sentence, number of final pairs, one-line caveat |
| 2 | Introduction | <= 200 words | why interactions between psychoactive / controlled compounds and neurotoxic or psychiatric adverse effects matter; the question; scope (public data, hypotheses only) |
| 3 | Data sources | <= 300 words + Table 1 + Fig. 1 | each database used and its role (compound list: INCB, WHO ATC, PubChem, NCBI Gene; profiles: ChEMBL, PubChem BioAssay; pathways: STRING), what was extracted, record counts (`table1_coverage.md`), the selection rule (Fig. 1, `project_record.md`) |
| 4 | Linking method | <= 400 words | identifier mapping (CID, gene symbols), species handling, evidence tiers and weights, STRING expansion if used, thresholds, score formula (copy from `methods_definitions.md`) |
| 5 | Results | <= 1,400 words | 5.1 overview heatmap (Fig. 2) and the robust cross-class pairs; 5.2 final pairs table (Table 2), the four selection rules (robust, cross-class, evidence, direction known) and the evidence breakdown (Fig. 3), stating that direction is unknown for most shared genes - only if frozen; 5.3 Fig. 4 FIRST (it is the map of every route between the two compounds and shows how few shared genes have a known direction), then one short paragraph per final pair (<= 120 words each): shared targets/pathways, mechanism, the direction verdict and whether literature supports or contradicts it, sources, caveat. Do NOT also write out the per-pair count of unknown-direction genes in the body: Fig. 4 prints it under each panel, and the body has no room for it; 5.4 validation against documented interactions (Fig. 5, with its caveats) AND the pharmacological class layer of fact-sheet section 16 - give both AUROCs on the sedation pairs (main score vs the pre-specified CNS-depressant rule), all three caveats, and name ONLY the 6 opioid + phenobarbital pairs of group B as examples (group A one sentence, group C as our own false positives); never list all 38 and never add them to the final pairs; 5.5 neuro/psychiatric link and individual variability (only if the data exist - see layer status) |
| 6 | Limitations and counter-evidence | <= 300 words | species mixing, ID mapping, absence of experimental validation, DB coverage bias, author-chosen thresholds, unverified reference list, PD pairs not detected (Fig. 5) and the fact that only a human-curated class layer recovers them (section 16, with its circularity), every layer whose status in the fact-sheet layer table contains NOT USED, plus the never-collected resources listed at the end of db_descriptions.md, negative results (FAERS, pathways, CTD), counter-evidence (Cheng 2019), the mandatory disclaimer |
| 7 | Conclusion | <= 120 words | which pairs, why they are worth follow-up, what would falsify them |
| 8 | References | - | peer-reviewed or official sources only; database citations with retrieval dates from `provenance_log.csv` |

## Figures and tables (generated, do not redraw)

Figures live in `report/figures/` (made by `skill/scripts/make_figures.py`); captions and take-aways are in `skill/findings/figure_captions.md`.

- Fig. 1  `fig1_selection_funnel.png`   flow chart: how 49 compounds were selected by rule (Data sources)
- Fig. 2  `fig2_top_pairs.png`          strongest cross-class candidate pairs with their shared genes (Results 5.1)
- Fig. 3  `fig3_evidence_breakdown.png` shared target genes per FINAL pair, split by direction of effect (Results 5.2; only after final pairs are frozen)
- Fig. 4  `fig4_pair_paths.png`         every connection between the two compounds of each final pair: shared target genes, CYP enzymes and shared pathways, with link shape giving the direction of effect (Results 5.3)
- Fig. 5  `fig5_validation_ranks.png`   answer-key test: where documented pairs rank in our list (Results 5.4 and Limitations)
- Fig. 6  `fig6_pgx_matrix.png`         individual differences: genes with PGx evidence per compound (Results 5.5, bonus item); full list in `report/tables/table_pgx.md`
- Fig. S1 `figS1_data_coverage.png`     records per database. It is generated on every run, so by hard rule 4 it must be inserted, in the Data sources section or an appendix. 'Optional' here means it may go in an appendix, NOT that it may be omitted.
- Fig. S2 `figS2_score_distribution.png` supplement: the score over all 1128 pairs, and split by class combination (being in the same class does NOT raise the score: p = 0.52)
- Table 1 `table1_coverage.md`          database x entity-type counts and number of compounds covered
- Table 2 `table2_final_pairs.md`       final pairs with score, evidence counts, direction counts, a direction verdict and literature notes (only after freezing). Copy the table AND the caveat / literature blocks printed under it; the caveat block is mandatory.

Rules for figures: insert each figure at the place named above with `![<caption from figure_captions.md>](figures/<file>.png)`;
cite it in the text ("Fig. 2 shows ..."); after each figure add the take-away from `figure_captions.md` in one or two sentences of your own words;
do not describe a figure that does not exist (Fig. 3 and Table 2 exist only while the final pairs are frozen; if their files are missing, say in 5.2 that the final pairs are pending instead of describing them).
Captions: at most two sentences, state what is plotted and the key take-away.

## Style

- Active voice, present tense for methods ("We map ..."), past tense for what was found.
- One idea per paragraph, <= 5 sentences. Prefer "Table 2 lists ..." over repeating its numbers.
- Use gene symbols in italics only if the symbol is a real HGNC symbol.
- Report uncertainty explicitly ("candidate", "may", "consistent with").

<!-- ===== END skill/references/report_spec.md ===== -->

---

<!-- ===== BEGIN skill/references/methods_definitions.md ===== -->

# Methods definitions (use this wording; thresholds must match the scripts)

## Identifiers
- Compounds are identified by INCB IDS code (when available) and PubChem CID (`data/compounds.csv`).
  Compounds with `cid_status` other than `confirmed` are excluded from scoring and listed as ambiguous/unmatched.
- Genes/proteins are compared by upper-cased official symbol. Entities from other species are compared by symbol only
  and flagged in `species`; this is an approximation and a stated limitation.

## Evidence tiers and weights (`experiment/common.py`)
| tier | meaning | weight |
|---|---|---|
| 1 | experimental or expert-curated (e.g. ChEMBL/BindingDB assay, ClinPGx, AOP-Wiki) | 1.0 |
| 2 | literature text mining | 0.6 |
| 3 | predicted or neighbour expansion (e.g. STRING neighbour) | 0.3 |

## Differentially expressed genes (disease / neurotoxicity sets)
A gene is retained if |log2 fold change| >= 1 (about a two-fold difference between treated and control)
and FDR <= 0.05 (false discovery rate; the expected share of false positives among the retained genes).
Records without these values (curated associations) are kept as given.
Microarray and RNA-seq datasets are not merged within one context.

## Evidence from PubChem BioAssay (`experiment/10_collect_profiles.py`)
Active outcomes with potency <= 10 uM are tier 1; active without a potency value tier 2; potency above 10 uM is dropped (cytotoxic-burst control).
ChEMBL: human targets with pChEMBL >= 5, tier 1. Pathways: STRING enrichment (KEGG, Reactome, WikiPathways), FDR <= 0.05, >= 2 genes, tier 2.

## Pair score (`experiment/03_score_pairs.py`)
For compounds A and B, per level L in {target (gene/protein), pathway}:

    w_X(e) = evidence_weight(tier) * IDF(e),   IDF(e) = ln(N / df(e)) / ln(N)   (N = scored compounds, df = compounds containing e)
    wJaccard_L(A,B) = sum_e min(w_A(e), w_B(e)) / sum_e max(w_A(e), w_B(e))

Hypergeometric tail probability p = P(overlap >= observed) (equivalent to Fisher's exact test), Benjamini-Hochberg FDR over all pairs.
The gene universe is the union of observed genes, which makes p-values optimistic; ranks are the primary output.

    score = 0.4 * wJaccard_target + 0.3 * wJaccard_pathway + 0.3 * M

M = mechanism term: 1.0 if one compound inhibits an enzyme that the other is a substrate of, 0.5 if both are substrates of one enzyme, else 0.
Enzyme data: `substrate_of` from ClinPGx (CPIC/DPWG guideline, drug-label annotation or clinical annotation level 1A-2B = tier 1; level 3 of type Metabolism/PK or Dosage = tier 2; level 4 and pseudogenes ignored; genes CYP* and UGT* only);
`inhibits` from tier-1 activity (ChEMBL pChEMBL >= 5 or PubChem potency <= 10 uM) on the five CYP-panel isoforms CYP1A2, 2C9, 2C19, 2D6, 3A4. Built by `experiment/17_collect_clinpgx.py` and `18_build_enzyme_profiles.py`.
Combination rule: score_base = 0.571 x target + 0.429 x pathway (weights 0.4 : 0.3 renormalised over the two layers that exist for every pair). If M > 0: score = 0.7 x score_base + 0.3 x M, otherwise score = score_base.
Reason: enzyme data are incomplete (illicit compounds and pesticides are mostly absent from ClinPGx), so a missing mechanism means "no data" and never lowers a pair. `score_noenzyme` (= score_base) is kept as an independent validation score because the enzyme data and the answer key are both label-based (circular).
Two runs are always made: all genes, and "no-hub" (entities present in >= 25% of compounds removed). A pair is *robust* if it is in the top 100 of both.
Weights are a modelling choice, not fitted. The score ranks candidates; it does not estimate effect size or direction.
Primary analysis uses human genes only; `--species hmr` adds mouse and rat genes collapsed to human symbols (sensitivity analysis).

## Validation (`experiment/06_validate_known_pairs.py`)
AUROC (Mann-Whitney) of documented interacting pairs vs all other scored pairs, separately for metabolic (PK) and pharmacodynamic (PD) pairs.
Other pairs contain unknown interactions, so AUROC is conservative. The reference list is `data/known_interactions.csv`.
Its sources were graded in three steps: a PubMed search for a paper naming both drugs (`25_verify_known_sources.py`),
a hand review whose verdicts are stored in `data/known_interaction_source_decisions.csv` and applied by
`26_apply_verified_sources.py`, and finally reading the cited documents themselves (`27_read_source_documents.py`,
results per document in `data/known_interaction_documents.csv`). Grades: `verified` = a label or paper naming both drugs,
`class-level` = an official warning or study covering the drug class, `secondary-only` = a secondary document (all
piperonyl butoxide + pyrethroid pairs). No pair is left without a source; the current counts are in the fact sheet, which
also reports AUROC by evidence grade. For the additive-sedation pairs no pair-specific primary study exists, so that part
of the key is class-level by nature. Reading the documents also exposed two defects that the report must state: three QT
pairs cite a methadone label that names neither of their drugs, and two stored URLs were dead.

## Disease linkage (`experiment/04_disease_link.py`)
For each pair and disease context, we count shared target genes that belong to the disease gene set and report a
hypergeometric p-value (background = distinct genes in profiles plus disease genes).

## Direction of effect (`experiment/24_pair_direction.py`)
For each shared target gene of a candidate pair we ask whether each compound ACTIVATES, BLOCKS or is RELEASED BY
(is a substrate of) that gene product. The third category is not cosmetic: MDMA and the amphetamines are carried by
a monoamine transporter and reverse it, so a blocker of that transporter stops them instead of adding to them.
Sources in order: (0) `data/direction_curated.csv`, hand-entered rows that each carry a verbatim quote from a
document in hand (FDA labels, one PubMed abstract); (1) ChEMBL curated mechanism (`action_type`, queried off both
the molecule and its parent); (2) PubChem assay mode (agonist-, antagonist- or releaser-named assay in which the
compound is Active); otherwise `unknown`. Direction is never guessed from the drug class.
How two directions combine is stated in the script, not inferred: activates+activates, blocks+blocks and
releases+releases give `same`; activates+blocks and blocks+releases give `opposite`; activates+releases is left
unresolved, because a releaser and a receptor agonist do not act on the same axis. Annotated only for the top 12
robust cross-class pairs. Coverage is low and that is itself a result: ChEMBL holds no curated mechanism row for
LSD, psilocin, phencyclidine or mianserin, and mianserin is an approved phase-4 drug, so the gap is database
coverage rather than the compounds being illicit.

## Pharmacological class layer (`experiment/28_pharm_classes.py`, `29_class_layer_eval.py`)
MeSH pharmacological classes per compound from PubChem PUG-View. Two pair-level variants:
`class_overlap` = IDF-weighted Jaccard of the two class sets (fails on the blind spot: opioids and
benzodiazepines share no class either); `cns_depressant` = a PRE-SPECIFIED rule that both compounds
carry a class from a fixed CNS-depressant list (Narcotics; Analgesics, Opioid; Hypnotics and Sedatives;
GABA Modulators; Anti-Anxiety Agents; Anesthetics, Intravenous; Adjuvants, Anesthesia; Central Nervous
System Depressants; Barbiturates). The list was fixed before any AUROC was computed; Anticonvulsants and
Antipsychotic Agents were deliberately excluded. A post-hoc sensitivity variant drops "Anti-Anxiety
Agents" and is always labelled post-hoc. NEITHER variant is added to the pair score: both are
label-based and the sedation pairs in the answer key come from a class-level regulatory warning, so the
test is partly circular. Report the layer separately, with that caveat, exactly as the enzyme layer.

Triviality check on the final pairs: selection rule 2 requires the two compounds to come from
different source arms, but an arm records which list a compound came from, not its pharmacology.
`05_freeze_findings.py` therefore attaches `shared_pharm_classes` and `class_caveat` to every final
pair from the class layer. A shared class plus a `potentiation` verdict means the pair is close to
trivial; a shared class with an `attenuation` or `mixed` verdict means the class label is coarse,
not that the mechanism is shared. Repeat any non-empty caveat in the report text.

## Final pair selection (`experiment/05_freeze_findings.py`)
Four rules, applied in this order and printed as a funnel when the script runs:
1. `robust` - top 100 in both the "all" and the "no-hub" ranking.
2. cross-class - the two compounds belong to different arms (same-arm pairs score high trivially).
3. evidence - score >= min-score (0.1) and shared entities from >= 2 databases.
4. direction known - at least one shared target gene whose direction of effect is established for BOTH compounds.
   Without this a pair cannot be called stronger or weaker, which is the question the project asks. Because
   direction was annotated only for the top 12 pairs of rule 1-3, this rule selects from within those 12; it is a
   ranking cut-off, not a hand-picked list.
The top N by score (default 6) are frozen in `skill/findings/final_pairs.csv`, with per-pair counts of same /
opposite / unknown shared genes, a `direction_verdict`, a `direction_caveat` (substrate-releaser rule), and
hand-checked literature notes from `data/pair_literature_notes.csv`. `evidence_table.csv` carries the per-gene
direction, which Fig. 3 stacks by colour.

<!-- ===== END skill/references/methods_definitions.md ===== -->

---

<!-- ===== BEGIN skill/references/db_descriptions.md ===== -->

# Database descriptions (general; describe only the databases present in the data)

Adapt wording to what was actually extracted (see `data/provenance_log.csv`). One or two sentences each.

- **PubChem (NIH/NLM)** - public chemical database; used for compound identifiers (CID) and structure identity checks via PUG REST.
- **INCB Yellow/Green Lists** - International Narcotics Control Board lists of internationally controlled narcotic drugs (1961 Convention) and psychotropic substances (1971 Convention); used as the starting compound list. Not identical to national legal lists or to all clinical psychiatric drugs.
- **AOP-Wiki** - knowledge base of Adverse Outcome Pathways: a molecular initiating event (MIE) leads through key events (KE) to an adverse outcome (AO). Key events can be shared between AOPs.
- **ChEMBL** - manually curated bioactivity data of small molecules against protein targets (EMBL-EBI).
- **BindingDB** - measured binding affinities between proteins and small molecules.
- **LINCS (L1000)** - gene-expression signatures: sets of genes whose expression changes after chemical treatment of cell lines.
- **GEO (NCBI)** - public repository of expression datasets, used here to derive differentially expressed genes for neurotoxicity or psychiatric disease contexts.
- **CTD (Comparative Toxicogenomics Database)** - literature-curated chemical-gene-disease relationships.
- **STRING** - protein association network. Edges combine evidence channels (experiments, curated databases, text mining, co-expression, gene fusion, ...); a combined score is thresholded. Physical and functional networks are distinguished.
- **ClinPGx (formerly PharmGKB)** - pharmacogenomics knowledge: drug-metabolising genes, star-allele variants, population frequencies, drug label annotations. Used for enzyme relations and inter-individual variability.
- **ClinicalTrials.gov** - registry of clinical studies; used only to check whether a combination has been studied clinically.
- **WHO ATC classification** - drug classification; groups N05A (antipsychotics) and N06A (antidepressants) were used to define the psychiatric-drug pool.
- **NCBI Gene** - gene records; used to determine the species of each PubChem gene ID.
- **openFDA FAERS** - spontaneous adverse-event reports for drugs (FDA). Tested as an extra layer; not used in the score (see `project_record.md`).
- **STRING enrichment** - functional enrichment of a gene set against KEGG, Reactome and WikiPathways; used to turn each compound's gene list into pathways.
- **CTD (Comparative Toxicogenomics Database)** - literature-curated chemical-gene, chemical-disease and gene-disease relations (Davis et al., NAR; cite the current CTD paper and the download date). Used here: curated chemical-gene interactions from the Batch Query, human rows, direct actions only (binding, activity, reaction, response to substance, metabolism, transport), tier 2. Expression-only rows were set aside. The batch query is protected by a bot check; the user downloaded it manually under the non-commercial terms.
- **AOP-Wiki** - Adverse Outcome Pathways: a molecular initiating event (MIE) leads through key events (KE) to an adverse outcome (AO), and two AOPs can share a key event. Queried through the public JSON API. Two routes were tried and BOTH must be described: (a) by stressor (`experiment/21_aop_wiki.py`) - only 11 of 49 compounds registered, no narcotic, rejected on coverage, fact sheet section 12; (b) by gene (`experiment/22_aop_mie_genes.py`, `23_aop_convergence.py`) - MIE proteins mapped to human genes through the Protein Ontology and UniProt, which lifts coverage to 41 of 49 compounds and produced 4 candidate pairs - ALL FOUR OF WHICH WERE THEN REJECTED on direction of effect, so the usable yield from AOP-Wiki is ZERO pairs (fact sheet section 13). Never list those four as findings. Neither route recovers the additive-sedation blind spot. Results are hypotheses; taxonomic applicability must be quoted for any AOP mentioned.
- **MeSH Pharmacological Classification (NLM, via PubChem PUG-View)** - the pharmacological category a drug belongs to (for example Narcotics, Hypnotics and Sedatives, GABA Modulators, Hallucinogens). Used as a separate layer that links compounds which share no gene but belong to the same pharmacological category; this is the only layer that recovers the additive-sedation blind spot (fact sheet section 16). It is human-curated, partly circular with the answer key, and never merged into the pair score. The labels also contain errors: MDMA is classified there as an antidepressant and an SSRI, which it is not.
- **PubMed / NCBI E-utilities** - bibliographic database of biomedical literature. Used to search for a primary source naming both drugs of each pair in the answer key, and to fetch the full bibliographic record (authors, journal, volume, pages) of every cited paper, so that no citation in this project is written from memory (`experiment/25_verify_known_sources.py`, `26_apply_verified_sources.py`, `data/pair_literature_notes.csv`).
- **Not used:** BindingDB, LINCS, ClinicalTrials.gov - describe them only if the fact sheet's layer-status table says they were collected.

<!-- ===== END skill/references/db_descriptions.md ===== -->

---
