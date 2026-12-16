# SKILL BUNDLE - VERSION 2026-12-16-solar - PART 1 OF 10

This is part 1 of 10. The instructions are incomplete until all 10 parts arrive.

If this text was PASTED to you: reply with exactly `PART 1 OF 10 RECEIVED` and nothing
else, then wait for the next part. Do not write the report, do not summarise, do not comment.

If you FETCHED this from a URL: ignore the line above - there is nobody to wait for. Fetch the
other 9 parts now and write only once you have all 10.

---

# SKILL BUNDLE - VERSION 2026-12-16-solar

This single file is the COMPLETE instruction set. You are reading it because you have no access
to the project's files: everything you are allowed to use is below, and nothing else exists for you.

Before you write anything, do these three things in your reply:
1. State the version: `SKILL VERSION: 2026-12-16-solar`.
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

Every file in the list above EXISTS. You are not asked to verify it and you cannot, so inserting
it is not a claim you have checked. The rule elsewhere in these instructions against mentioning a
figure whose file does not exist means: never invent a NINTH figure, and never describe what an
image looks like. It does not mean leave one of these eight out.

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
that you cannot open. Fetch this instead:

    https://github.com/MINJY06/data-mining-final-project

and follow the `READ THIS FIRST` block at the top of that page. It lists the current part
URLs. Do not guess them: they are regenerated whenever the bundle is re-split, and an old
guess returns 404 with no fallback.

(If you are already reading this inside the bundle, ignore this section - you have everything.)

## Give this your full reasoning budget

This is a long task: nine parts of instructions, six frozen pairs, EIGHT figures with fixed captions,
four tables to rebuild and about twenty numbers that must be copied EXACTLY. Work that is done at low
effort loses the back half of the instructions and starts paraphrasing numbers instead of copying them.
If you can raise your own reasoning or thinking effort, raise it now, before you read further. If that
setting belongs to the person who gave you this, the README asks them to set it to maximum first - and
if you can tell that you are running at low effort, say so in your reply rather than writing a worse
report silently.

## SKILL VERSION: 2026-12-16-solar

Before writing anything, state this version string once in your REPLY (not in the report): `SKILL VERSION: 2026-12-16-solar`. If you cannot see that line at the top of this file, you are reading an OLD COPY of the skill and must say so instead of writing the report. This version requires EIGHT figures; a report with seven is wrong.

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
8. `skill/references/reference_list.md` - the VERIFIED reference list. The References section is a copy of it. Never write a citation from memory, and never add one that is not in that file.
9. `skill/findings/final_pairs.csv` and `evidence_table.csv` - the FROZEN final pairs, with direction counts, verdict, caveats and literature notes (`evidence_table.csv` also carries the per-gene direction)
10. `skill/sources/attempt_log.md`        - table of attempts, failures and decisions (use for Limitations and Methods)
11. `skill/sources/` also holds everything else the report needs, copied in on every build so that this skill is
    self-contained. IF YOU ARE READING THE BUNDLE rather than the repository, you hold only the files the bundle
    lists in its header - that is the complete set you are expected to write from, and nothing else is needed.
    Do not go looking for a file the bundle does not carry, and do not report its absence as a defect:
    - `provenance_log.csv` - retrieval dates for the database citations in the References section
    - `pair_literature_notes.csv`, `direction_curated.csv` - the PubMed IDs and document quotes behind the pairs and the direction calls
    - `known_interactions.csv`, `known_interaction_documents.csv` - the reference pairs, their source URLs, verification grades and access dates
    - `compounds_final.csv`, `README.md` - the compound list and the data dictionary
    - `table1_coverage.md`, `table2_final_pairs.md`, `table_pgx.md` - the rendered tables, copy unchanged.
      They are Table 1, Table 2 and Table 3 in the report. The third one's FILE is called table_pgx.md;
      its CAPTION is `Table 3.` Never write `Table PGx.` as a caption.
    - `pair_direction_gene.csv`, `pair_direction_summary.csv` - the per-gene direction calls behind Fig. 3
11. Figures are in `report/figures/*.png`. You are NOT expected to open them, and in most runs you cannot - if you are reading this through a pasted bundle there is no file system at all. That changes nothing: insert each figure as a markdown image line `![Caption](figures/<name>.png)`, taking the caption from `figure_captions.md`, which is written for exactly this purpose. Writing that line IS inserting the figure. Never skip a figure, and never write that a figure is unavailable, because you cannot see the image. What you must not do is INVENT a description: say only what the caption and take-away say. (An earlier version of this rule said to leave figures out when the folder could not be opened; that was wrong and produced reports with figures missing.)

# Hard rules

1. **Do not choose or change the conclusions.** The final pairs are exactly the rows of `final_pairs.csv`, in that order. The overall conclusion (which layers work, which do not) is the one in `fact_sheet.md`; do not soften or reverse it.
2. **Every number must come from a file** listed above, preferably `fact_sheet.md` (counts, scores, p-values, thresholds). Never estimate or invent numbers, genes, pathways, trials or citations.
3. Describe as *used* only the databases listed as done in the layer-status table of `fact_sheet.md`. Layers whose status in that table says they were not used (the string reads `NOT used in score`; FAERS and AOP-Wiki are the two) go into Limitations or Negative results, never into Results. No layer is marked 'NOT collected'; resources that were never collected at all are listed at the end of `db_descriptions.md` and belong in Limitations as future work.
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

## Never name our working files in the report

This bundle points you at its own sections - 'our working notes, section 16', 'fact_sheet.md', 'final_pairs.csv', 'the answer key'. They are addresses INSIDE this instruction set. Your reader has none of them. A real run wrote `...repaired by a separate pharmacological-class layer (fact sheet section 16).` into the finished report, which tells the reader nothing and shows them our scaffolding. Name the thing itself ('the pharmacological class layer'), never where we keep it. The strings `fact sheet`, `fact_sheet.md` and `section 16` must not appear in the report at all.

## Before you call the report done, COUNT

Two real Solar Pro 4 runs of this bundle wrote correct reports of **7,900** and **5,100** words against the 3,500 limit; Results alone was 4,236 and then 3,293 against its 1,400 cap. Telling a writer to count once was not enough, so here are the budgets as a list you can tick off:

| section | words |
|---|---|
| Abstract | <= 200 |
| Introduction | <= 250 |
| Data sources | <= 450 |
| Linking method | <= 600 |
| **Results (5.1-5.5)** | **<= 1,750** |
| Limitations | <= 350 |
| Conclusion | <= 150 |
| **body total** | **<= 3,500** |

**Results is the one that runs away, and here is why.** The caveat and literature blocks under Table 2 are printed IN THE TABLE, and a table's rows do not count against the limit. One real run repeated those blocks as body prose and spent about 1,200 words on 5.3 alone. Do not do that. State each caveat in ONE sentence of your own and leave the full wording in the table. The reference version of this report fits 5.1 to 5.5 into 1,708 words, split roughly 90 / 415 / 485 / 345 / 380 - if a section of yours is twice one of those numbers, that section is where the overrun is, and duplicated table content is almost always the reason. Nothing in the text stopped it, because the caps sit in a table column that reads like advice. They are not advice. Do this before you hand the report over:

1. **Count the body words** (tables, captions and the reference list do not count). Over 3,500, cut until it is under. Cut from Results first, then Linking method: those are where a long run puts the excess. Do NOT cut a figure, a table, a caveat, the disclaimer or a frozen number to make room - cut sentences that restate what a table already shows.
2. **Tick off the eight figure files one by one** - fig1_selection_funnel, fig2_top_pairs, fig3_evidence_breakdown, fig4_pair_paths, fig5_validation_ranks, fig6_pgx_matrix, figS1_data_coverage, figS2_score_distribution. figS1 is the one that gets dropped; a real run dropped it. Each one carries its NUMBER in the caption.
3. **Check that every table is referred to in the body**, Table 3 included. A real run printed Table 3 and never mentioned it.

```

# State of the project (everything named here is FINISHED - nothing is pending)

The old heading said 'Pending parts' while the text said everything was done; two readers reported
it as a contradiction. Nothing in this section is waiting on anything.

The compound list, target/pathway profiles, pair scores, validation and figures 1, 2, 5, 6, S1, S2 are finished. Figures 3 and 4 exist as well (both need the frozen pairs, which are frozen): Fig. 3 goes in Results 5.2 and Fig. 4 in Results 5.3. There are EIGHT figures in total (1, 2, 3, 4, 5, 6, S1, S2) and every one of them must appear in the report. The enzyme + pharmacogenomics layer (ClinPGx) is finished (our working notes, section 9, Fig. 6, Table 3); mind its CIRCULARITY WARNING.
The CTD chemical-gene layer (section 10), the CTD disease-gene analysis (section 11) and the GEO disease layer (section 7) are finished too. Frame section 7 exactly as the fact sheet does: the pair-level overlap test is a NULL result (no compound reaches significance) and must be reported as such, while the individual genes it names may still be listed descriptively, together with the explicit statement that no pair-level association was found and that the pair-level p-values are not evidence. AOP-Wiki was tried twice: the stressor route failed on coverage (section 12) and the gene route (section 13) gave 41/49 coverage and 4 effect-level candidates, all of which were then REJECTED because the direction of effect was opposite to what the AOP requires. Describe both routes and the rejection; AOP-Wiki contributes no pair, and neither route fixes the additive-sedation blind spot. Never list the four AOP-58 pairs as findings.
The pharmacological class layer (our working notes, section 16) is the one repair of the blind spot that worked: a pre-specified CNS-depressant rule reaches AUROC 0.98 on the sedation pairs the score misses (0.37). Whenever the blind spot or Fig. 5 is discussed, give BOTH numbers and the three caveats in section 16 - it is partly circular, it fixes only that one case, and our own pre-specified class list has a flaw we left visible. Never merge it into the pair score and never call it a discovery. The pairs the rule flags beyond the answer key are split into three groups in section 16 and must be written up that way: list ONLY the 6 opioid + phenobarbital pairs of group B, as the concrete face of the blind spot (three of them share no gene at all and score 0.00); give group A one sentence as trivial; present group C as our own false positives, not as candidates. Never print all 38 as one table and never add any of them to the frozen final pairs. The same class data is also attached to the final pairs as a triviality check (`shared_pharm_classes`, `class_caveat`): every non-empty `class_caveat` must appear in the text of 5.3, and cocaine + mazindol must be written up as near-trivial in mechanism (both dopamine uptake inhibitors, direction layer agreeing) as well as the only final pair with no literature.
Direction of effect (our working notes, section 14) annotates the top 12 cross-class pairs only: use it whenever those pairs are discussed, and ALWAYS repeat the MDMA + SSRI correction stated there (high score does not mean potentiation).
The final pairs are now FROZEN (our working notes, section 15, `skill/findings/final_pairs.csv`, Fig. 3, Fig. 4, Table 2). Write Results 5.2 and 5.3 from them, and:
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

## Document format - the page target means nothing without this

3,500 words is 8 pages at 10 pt and 25 pages at 14 pt double-spaced. The 20-page limit is therefore a
limit on the FORMAT as much as on the writing. `build_report.py` produces exactly this, and anything
written from this skill by hand or by another model should match it:

| element | setting |
|---|---|
| margins | 2 cm, all four sides |
| body text | Calibri 10 pt, single spacing |
| figure captions | 9 pt |
| table cells | 8 pt, 'Table Grid' borders, header row bold |
| figure width | fit to the text column, never wider |
| page numbers, headers, footers | none |

At these settings the report lands at 10-14 pages with all eight figures and all THREE numbered tables
(Table 1, Table 2, Table 3) in place.
If you cannot control the format (you are a model returning text, not a file), say so once and write the
body to the word budget; do NOT pad or cut the content to hit a page count you cannot measure.

Target: 10-12 pages (limit 20). Body <= 3,500 words (tables/captions/references excluded). Shorter is rewarded
when quality is equal, so cut prose before cutting figures.

The 'Must contain' column is written TO YOU. Everything in it is an instruction: what to put in the
section, in what order, and what to leave out. None of it is text to copy. In particular a parenthesis
there is a note to the writer, never part of a heading - a reader of an earlier version of this file
printed a heading reading '5.3 Per-pair routes (Fig. 4 first)', which is this column leaking into the
report. Headings are the section names in the 'Section' column, nothing more.

| # | Section | Budget | Must contain |
|---|---|---|---|
| 1 | Abstract | <= 150 words | question, data sources (count), method in one sentence, number of final pairs, one-line caveat |
| 2 | Introduction | <= 200 words | why interactions between psychoactive / controlled compounds and neurotoxic or psychiatric adverse effects matter; the question; scope (public data, hypotheses only) |
| 3 | Data sources | <= 300 words + Table 1 + Fig. 1 | each database used and its role (compound list: INCB, WHO ATC, PubChem, NCBI Gene; profiles: ChEMBL, PubChem BioAssay; pathways: STRING), what was extracted, record counts (`table1_coverage.md`), the selection rule (Fig. 1, `project_record.md`) |
| 4 | Linking method | <= 400 words | identifier mapping (CID, gene symbols), species handling, evidence tiers and weights, STRING expansion if used, thresholds, score formula (copy from `methods_definitions.md`) |
| 5 | Results | <= 1,750 words | 5.1 overview bar chart (Fig. 2) and the robust cross-class pairs; 5.2 final pairs table (Table 2), the four selection rules (robust, cross-class, evidence, direction known) and the evidence breakdown (Fig. 3), stating that direction is unknown for most shared genes - only if frozen; 5.3 titled exactly 'One paragraph per final pair' - place Fig. 4 at the top of the section, BEFORE the paragraphs (it is the map of every route between the two compounds and shows how few shared genes have a known direction), then one short paragraph per final pair (<= 120 words each): shared targets/pathways, mechanism, the direction verdict and whether literature supports or contradicts it, sources, caveat. Do NOT also write out the per-pair count of unknown-direction genes in the body: Fig. 4 prints it under each panel, and the body has no room for it; 5.4 validation against documented interactions (Fig. 5, with its caveats) AND the pharmacological class layer (described in our working notes; name the layer in the report, never the notes) - give both AUROCs on the sedation pairs (main score vs the pre-specified CNS-depressant rule), all three caveats, and name ONLY the 6 opioid + phenobarbital pairs of group B as examples (group A one sentence, group C as our own false positives); never list all 38 and never add them to the final pairs; 5.5 neuro/psychiatric link and individual variability (only if the data exist - see layer status). 5.5 MUST contain a sentence that refers to Table 3 by name, e.g. 'Table 3 lists the 21 compounds with guideline, label or pharmacogene-family evidence.' Two real runs printed Table 3 and never mentioned it |
| 6 | Limitations and counter-evidence | <= 300 words | species mixing, ID mapping, absence of experimental validation, DB coverage bias, author-chosen thresholds, unverified reference list, PD pairs not detected (Fig. 5) and the fact that only a human-curated class layer recovers them (section 16, with its circularity), every layer whose status in the fact-sheet layer table contains NOT USED, plus the never-collected resources listed at the end of db_descriptions.md, negative results (FAERS, pathways, CTD), counter-evidence (Cheng 2019), the mandatory disclaimer |
| 7 | Conclusion | <= 120 words | which pairs, why they are worth follow-up, what would falsify them |
| 8 | References | - | COPY `reference_list.md` AS IT STANDS. Every entry there was checked against the publisher's record; a reference written from memory is the one error this section cannot survive. Do not add an entry that is not in that file, and do not reword one. Retrieval dates are already in it, taken from `provenance_log.csv` |


---

END OF PART 1 OF 10. This part may stop in the middle of a file or a table; that is how it
was split, not damage. Continue with part 2 of 10.