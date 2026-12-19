# SKILL BUNDLE - VERSION 2026-12-20b - PART 2 OF 9

This is part 2 of 9. The instructions are incomplete until all 9 parts arrive.

If this text was PASTED to you: reply with exactly `PART 2 OF 9 RECEIVED` and nothing
else, then wait for the next part. Do not write the report, do not summarise, do not comment.

If you FETCHED this from a URL: ignore the line above - there is nobody to wait for. Fetch the
other 8 parts now and write only once you have all 9.

---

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
   - Total body words <= 4,000, target 3,500 (tables and captions excluded). Paragraphs <= 5 sentences.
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

3,500 words is about 14 pages at 11 pt single-spaced and 25 pages at 14 pt double-spaced. The 20-page limit is therefore a
limit on the FORMAT as much as on the writing. `build_report.py` produces exactly this, and anything
written from this skill by hand or by another model should match it:

| element | setting |
|---|---|
| margins | 2 cm, all four sides |
| body text | Times New Roman 11 pt, single spacing |
| figure captions | 9 pt |
| headings | left at the Word theme styles, blue - a deliberate choice, not an oversight |
| table cells | 8 pt, 'Table Grid' borders, header row bold |
| figure width | fit to the text column, never wider |
| page numbers, headers, footers | none |

At these settings the report lands at 10-14 pages with all eight figures and all THREE numbered tables
(Table 1, Table 2, Table 3) in place.
If you cannot control the format (you are a model returning text, not a file), say so once and write the
body to the word budget; do NOT pad or cut the content to hit a page count you cannot measure.

Target: 10-12 pages (limit 20). Body target 3,500 words, hard ceiling 4,000 (tables/captions/references excluded). Shorter is rewarded
when quality is equal, so cut prose before cutting figures.

The 'Must contain' column is written TO YOU. Everything in it is an instruction: what to put in the
section, in what order, and what to leave out. None of it is text to copy. In particular a parenthesis
there is a note to the writer, never part of a heading - a reader of an earlier version of this file
printed a heading reading '5.3 Per-pair routes (Fig. 4 first)', which is this column leaking into the
report. Headings are the section names in the 'Section' column, nothing more.

These budgets are what the work actually takes - they are the reference report's own section lengths, rounded up, not aspirations. Earlier versions of this file published caps the reference report itself missed by 50-90%, and a writer who sees one impossible cap stops believing all of them. They now add up to 3,680 against a 3,500 target: the slack is about 180 words for the whole report, not 180 per section. Above 3,500 keep cutting only until 4,000, the hard ceiling; past one revision pass, hand the report over rather than keep shaving.

| # | Section | Budget | Must contain |
|---|---|---|---|
| 1 | Abstract | <= 130 words | question, data sources (count), method in one sentence, number of final pairs, one-line caveat |
| 2 | Introduction | <= 110 words | why interactions between psychoactive / controlled compounds and neurotoxic or psychiatric adverse effects matter; the question. Do NOT close it by restating the scope or the hypothesis caveat: the Abstract caveat and the mandatory disclaimer already carry both, and a reader who meets the caveat twice in the first half page reads the whole report as boilerplate |
| 3 | Data sources | <= 390 words + Table 1 + Fig. 1 | each database used and its role (compound list: INCB, WHO ATC, PubChem, NCBI Gene; profiles: ChEMBL, PubChem BioAssay; pathways: STRING), what was extracted, record counts (`table1_coverage.md`), the selection rule (Fig. 1, `project_record.md`) |
| 4 | Linking method | <= 620 words | identifier mapping (CID, gene symbols), species handling, the fact that an entity found in several databases is collapsed to ONE entry carrying the highest tier weight it earns and that IDF counts compounds rather than records, so the per-database counts in Table 1 are NOT added together - a reader who meets '1419 PubChem genes' beside '531 ChEMBL genes' and is told nothing assumes the overlap was counted twice, and the code has deduplicated since the first run; evidence tiers and weights, STRING expansion if used, thresholds, score formula (copy from `methods_definitions.md`), the fact that 49 compounds were SELECTED but 48 SCORED and why (our working notes give the compound and the reason; without it a reader computes C(49,2) = 1176, finds 1128 in the report and concludes the scores are wrong), and the REASON behind each cut-off you state - the top 100 and the top 12 both have one in `methods_definitions.md` and in our working notes, section 14, and a cut-off given without its reason reads as a cherry-pick to a marker |
| 5 | Results | <= 1,750 words | 5.1 (<= 100 words) overview bar chart (Fig. 2) and the robust cross-class pairs; 5.2 (<= 460 words) final pairs table (Table 2), the four selection rules (robust, cross-class, evidence, direction known) and the evidence breakdown (Fig. 3), stating that direction is unknown for most shared genes - only if frozen. Two sentences are mandatory here - see 'The two sentences 5.2 must carry' below; 5.3 (<= 440 words) titled exactly 'One paragraph per final pair' - place Fig. 4 at the top of the section, BEFORE the paragraphs (it is the map of every route between the two compounds and shows how few shared genes have a known direction), then one short paragraph per final pair (<= 90 words each): mechanism, the literature finding with its PMIDs, and the caveat. Hard rule 4d governs the opening tag and bans reprinting Table 2's counts or the trial detail behind a citation. Do NOT also write out the per-pair count of unknown-direction genes in the body: Fig. 4 prints it under each panel, and the body has no room for it; 5.4 (<= 350 words) validation against documented interactions (Fig. 5, with its caveats) AND the pharmacological class layer (described in our working notes; name the layer in the report, never the notes) - give both AUROCs on the sedation pairs (main score vs the pre-specified CNS-depressant rule), all three caveats, and PRINT THE SUBSET AND n BESIDE EVERY AUROC - the validation numbers come from several different subsets (all 14 metabolic pairs, the 7 with official sources, the 18 serotonergic/MAOI/QT pairs, the 28 sedation pairs), and a reviewer who met 0.80 and 0.86 with no subset named read them as one quantity stated twice and back-calculated a p-value that fitted neither, and name ONLY the 6 opioid + phenobarbital pairs of group B as examples (group A one sentence, group C as our own false positives); never list all 38 and never add them to the final pairs; 5.5 (<= 370 words) neuro/psychiatric link and individual variability (only if the data exist - see layer status). 5.5 MUST contain a sentence that refers to Table 3 by name. Keep the count of the PRINTED table separate from the count of the full one, e.g. 'Twenty-three compounds have ClinPGx evidence and 21 pass the guideline, label or pharmacogene-family filter; Table 3 lists the 11 with a dosing guideline.' Never attach the full table's count to the printed table. Two real runs printed Table 3 and never mentioned it |
| 6 | Limitations and counter-evidence | <= 590 words | species mixing, ID mapping, absence of experimental validation, DB coverage bias, author-chosen thresholds, unverified reference list, PD pairs not detected (Fig. 5) and the fact that only a human-curated class layer recovers them (section 16, with its circularity), every layer whose status in the fact-sheet layer table contains NOT USED, plus the never-collected resources listed at the end of db_descriptions.md, negative results (FAERS, pathways, CTD), counter-evidence (Cheng 2019), the mandatory disclaimer. ONE SENTENCE EACH, the mandatory disclaimer excepted - it is copied in full. The two rejected layers (FAERS, AOP-Wiki) get one sentence each: the reason for the rejection and the single number that carries it, never the whole rejection history - that is what the working notes are for, and a run that told it in full spent 150 words on layers that produced nothing. NEVER restate an access date, a dead URL or a re-citation in the body: the reference list carries every one of them, and a reader who wants a date looks there. A limitation that a rule already CLOSED says so with its cost in the same sentence ("...which cost no compound: all 49 resolve to one CID"), because a risk stated without its outcome reads as a problem left unsolved |
| 7 | Conclusion | <= 130 words | which pairs, why they are worth follow-up, what would falsify them |
| 8 | References | - | COPY `reference_list.md` AS IT STANDS. Every entry there was checked against the publisher's record; a reference written from memory is the one error this section cannot survive. Do not add an entry that is not in that file, and do not reword one. Retrieval dates are already in it, taken from `provenance_log.csv` |

## Say it once

Each statement below is worth making, and worth making ONCE. A reader who meets the same sentence in
four sections reads it as padding, and this project is marked on keeping the report short. Real runs
spent 100-150 words repeating exactly these.

| Statement | Belongs in | And nowhere else |
|---|---|---|
| the outputs are computational hypotheses, not validated interactions | the Abstract caveat (one line) and the mandatory disclaimer in Limitations | NOT in the Introduction and NOT in the Conclusion. The Table 2 and Fig. 2 captions keep their own short reminder, because a table or a figure is read apart from the body and captions do not count against the word limit |
| the four freeze rules, spelled out | Results 5.2 | the Abstract and Conclusion say "four stated rules" and move on |
| the definition of *robust* (top 100 in both runs), with its reason | Linking method, where the threshold is introduced | Results say "robust" and do not re-define it |
| that direction was annotated for the top 12 pairs only, with its reason | Linking method | Results 5.2 may call it a ranking cut-off in a clause, never a second explanation |
| ChEMBL holds no curated mechanism row for LSD, psilocin, phencyclidine or mianserin | Limitations, under DB coverage bias | not again in the Linking method |

Before you call the report done, SEARCH AND COUNT. Not "look over it" - count the hits, because two
of these are checked mechanically and a run that only glanced at them failed both:

| search the body for | at most | where the last run put the extras |
|---|---|---|
| `top 100` | **2** | the two are: the definition in Linking method, and the count of robust pairs in Results. Runs have put a third in Results 5.2's rule list (write "robust" there, it is already defined) and a fourth in Limitations |
| `computational hypothes` | **3** | 4x: Abstract, Introduction, Limitations, Conclusion - and the row above forbids the Introduction and the Conclusion by name |
| `robust` | - | Results re-defined it after Linking method already had |
| `top 12` | - | - |
| `four rules` | - | - |

Figure and table captions do NOT count: `![Fig. ...](...)` lines and lines beginning `Table N.` are
excluded before counting, so a caption may keep its own reminder.

Where one turns up more often than its row allows, cut the LATER ones. The first mention is the one
that was explaining something; the rest are restating it.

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
- Table 1 `table1_coverage.md`          database x entity-type counts and number of compounds covered. The file is a bare table: caption it `Table 1. Records extracted per database and entity type.` yourself.
- Table 2 `table2_final_pairs.md`       final pairs with score, evidence counts, direction counts, a direction verdict and the LEVEL of the literature behind each pair - human, class-level, animal tissue or none found (only after freezing). Copy the table AND the caveat block printed under it; the caveat block is mandatory. Do NOT copy a literature list into the report: the level is in the table and the findings belong in 5.3. Its caption is printed at the top of the file.
- Table 3 `table_pgx.md`              the 11 compounds with a dosing guideline (CPIC, DPWG or CERSI) (Results 5.5, bonus item). Caption it `Table 3.`, NOT `Table PGx.` - it is a numbered table like the other two.
  COPY THAT FILE WHOLE and caption it for what it holds: `Table 3. Compounds with a dosing guideline (CPIC, DPWG or CERSI). Drug-label annotations and clinical annotations are in the full 98-row table, `report/tables/table_pgx_full.md`.` Do not promise label annotations in the caption - there are none in these rows. An earlier version printed 33 guideline rows under a caption promising guideline OR label, with a body sentence counting 21 compounds from the full table: three different sets on one page, and a reviewer found it from the PDF alone.

Rules for tables: every table must be referred to by name somewhere in the body ("Table 2 lists ..."), Table 3 included - a table nobody mentions reads as decoration. A table's own rows never count towards the word limit, so put detail THERE and keep the body sentence short.

Rules for figures: insert each figure at the place named above with `![Fig. N. <caption from figure_captions.md>](figures/<file>.png)` - the NUMBER IS PART OF THE CAPTION (`![Fig. 1. Flow chart of ...]`, `![Fig. S1. Records extracted ...]`). A run that left the numbers out produced eight unnumbered images under a body that says 'Fig. 2 shows ...', pointing at nothing;
cite it in the text ("Fig. 2 shows ..."); after each figure add the take-away from `figure_captions.md` in ONE OR TWO SENTENCES OF YOUR OWN. The supplied take-away is written TO YOU and must not be printed: a run that printed it verbatim and then wrote its own paragraph spent 199 words on one figure where 40 would have done. One take-away per figure, yours, short;
do not describe a figure that does not exist (Fig. 3 and Table 2 exist only while the final pairs are frozen; if their files are missing, say in 5.2 that the final pairs are pending instead of describing them).
Captions: use the `**Caption:**` text of `figure_captions.md` VERBATIM, whatever its length - every figure has one, and the `## Fig. N` header line above it is a note to you, not caption text. The two-sentence rule below applies only to a caption you have to write yourself: state what is plotted and the key take-away.


## The two sentences 5.2 must carry

Both belong next to Table 2 - before it, or immediately after it.

**(a) Define the verdict words.** 'Potentiation', 'attenuation' and 'mixed' describe the direction
in which the two compounds push their shared targets, as read off public data; they are not claims
about clinical toxicity. The report used to define this only in Limitations, eleven pages after the
table where a reader first meets 'potentiation (hypothesis)' and decides what it means.

**(b) Give the rank stability of the six.** Read `rank_all` and `rank_nohub` from
`final_pairs.csv`: removing the hub genes moves the six from ranks 1, 5, 7, 10, 13 and 19 to
1, 8, 6, 26, 18 and 7. The order changes; no direction verdict does, and the membership of the six
does not. That sentence is the project's own reproducibility evidence and the report left it out.
It also earns the cocaine + mazindol robustness caveat, because that pair rises to rank 7 while
losing all four of its shared targets.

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
  State the COST of that rule, not just the rule: in the final pool it cost nothing - all 49 scored compounds
  resolve to exactly one CID (`data/compounds_final.csv`, 49 rows, 49 distinct CIDs, none missing). Written
  without the cost it reads to a marker as an unsolved problem that was left in the report.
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

    w_X(e) = evidence_weight(tier) x IDF(e),   IDF(e) = ln(N / df(e)) / ln(N)   (N = scored compounds, df = compounds containing e)
    wJaccard_L(A,B) = sum_e min(w_A(e), w_B(e)) / sum_e max(w_A(e), w_B(e))

Hypergeometric tail probability p = P(overlap >= observed) (equivalent to Fisher's exact test), Benjamini-Hochberg FDR over all pairs.
The gene universe is the union of observed genes, which makes p-values optimistic; ranks are the primary output.

    score = 0.4 x wJaccard_target + 0.3 x wJaccard_pathway + 0.3 x M
    (write multiplication as 'x', never as '*': a markdown renderer eats a bare asterisk as
     emphasis and the operators vanish from the finished document.)

M = mechanism term: 1.0 if one compound inhibits an enzyme that the other is a substrate of, 0.5 if both are substrates of one enzyme, else 0.
Enzyme data: `substrate_of` from ClinPGx (CPIC/DPWG guideline, drug-label annotation or clinical annotation level 1A-2B = tier 1; level 3 of type Metabolism/PK or Dosage = tier 2; level 4 and pseudogenes ignored; genes CYP* and UGT* only);
`inhibits` from tier-1 activity (ChEMBL pChEMBL >= 5 or PubChem potency <= 10 uM) on the five CYP-panel isoforms CYP1A2, 2C9, 2C19, 2D6, 3A4. Built by `experiment/17_collect_clinpgx.py` and `18_build_enzyme_profiles.py`.
Combination rule: score_base = 0.571 x target + 0.429 x pathway (weights 0.4 : 0.3 renormalised over the two layers that exist for every pair). If M > 0: score = 0.7 x score_base + 0.3 x M, otherwise score = score_base.
Reason: enzyme data are incomplete (illicit compounds and pesticides are mostly absent from ClinPGx), so a missing mechanism means "no data" and never lowers a pair. `score_noenzyme` (= score_base) is kept as an independent validation score because the enzyme data and the answer key are both label-based (circular).
Two runs are always made: all genes, and "no-hub" (entities present in >= 25% of compounds removed). A pair is *robust* if it is in the top 100 of both.
Where the 100 comes from, which the report must give once: it is a rank-stability test, not a significance test. The question is whether a pair survives deleting the promiscuous entities, so the cut-off was fixed before any pair was looked at; 100 is about the top 9% of the 1128 pairs and the same order as the 77 pairs passing FDR < 0.05 in the no-hub run, which keeps it from swallowing the significant set or cutting inside it. It is author-chosen, is listed as such in Limitations, and no sensitivity analysis over the cut-off was run. A threshold given with no reason reads as arbitrary even when it is not.
Weights are a modelling choice, not fitted. The score ranks candidates; it does not estimate effect size or direction.
Primary analysis uses human genes only; `--species hmr` adds mouse and rat genes collapsed to human symbols (sensitivity analysis).


---

END OF PART 2 OF 9. This part may stop in the middle of a file or a table; that is how it
was split, not damage. Continue with part 3 of 9.