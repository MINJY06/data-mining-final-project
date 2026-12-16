# SKILL BUNDLE - VERSION 2026-12-16-solar - PART 2 OF 10

This is part 2 of 10. The instructions are incomplete until all 10 parts arrive.

If this text was PASTED to you: reply with exactly `PART 2 OF 10 RECEIVED` and nothing
else, then wait for the next part. Do not write the report, do not summarise, do not comment.

If you FETCHED this from a URL: ignore the line above - there is nobody to wait for. Fetch the
other 9 parts now and write only once you have all 10.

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
- Table 2 `table2_final_pairs.md`       final pairs with score, evidence counts, direction counts, a direction verdict and literature notes (only after freezing). Copy the table AND the caveat / literature blocks printed under it; the caveat block is mandatory. Its caption is printed at the top of the file.
- Table 3 `table_pgx.md`              compounds with a dosing guideline (CPIC, DPWG or CERSI) or a drug-label annotation (Results 5.5, bonus item). Caption it `Table 3.`, NOT `Table PGx.` - it is a numbered table like the other two.

Rules for tables: every table must be referred to by name somewhere in the body ("Table 2 lists ..."), Table 3 included - a table nobody mentions reads as decoration. A table's own rows never count towards the word limit, so put detail THERE and keep the body sentence short.

Rules for figures: insert each figure at the place named above with `![Fig. N. <caption from figure_captions.md>](figures/<file>.png)` - the NUMBER IS PART OF THE CAPTION (`![Fig. 1. Flow chart of ...]`, `![Fig. S1. Records extracted ...]`). A run that left the numbers out produced eight unnumbered images under a body that says 'Fig. 2 shows ...', pointing at nothing;
cite it in the text ("Fig. 2 shows ..."); after each figure add the take-away from `figure_captions.md` in one or two sentences of your own words;
do not describe a figure that does not exist (Fig. 3 and Table 2 exist only while the final pairs are frozen; if their files are missing, say in 5.2 that the final pairs are pending instead of describing them).
Captions: use the `**Caption:**` text of `figure_captions.md` VERBATIM, whatever its length - every figure has one, and the `## Fig. N` header line above it is a note to you, not caption text. The two-sentence rule below applies only to a caption you have to write yourself: state what is plotted and the key take-away.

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

# Database descriptions

Describe a database only if it appears below under USED. The count for the abstract is fixed in
section 1 of `fact_sheet.md`; do not recount it yourself. One or two sentences each, adapted to what
was actually extracted (retrieval dates in `provenance_log.csv`).

An earlier version of this file was one flat list in which CTD and AOP-Wiki each appeared twice, with a
short generic line and a long specific one, and readers reported it as a contradiction. The three
headings below exist so that each resource appears exactly once, under the status it actually has.

## USED - these produced results in the report

Fourteen bullets, twelve sources. STRING appears twice because the network and the enrichment
endpoint are the same resource used two ways, and MeSH pharmacological classification is reached
through PubChem. The abstract says TWELVE; do not recount from this list.

- **PubChem (NIH/NLM)** - public chemical database; used for compound identifiers (CID) and structure identity checks via PUG REST; also PubChem BioAssay for active compound-gene calls, and MeSH pharmacological classification via PUG-View (see the MeSH entry below).
- **INCB Yellow/Green Lists** - International Narcotics Control Board lists of internationally controlled narcotic drugs (1961 Convention) and psychotropic substances (1971 Convention); used as the starting compound list. Not identical to national legal lists or to all clinical psychiatric drugs.
- **WHO ATC classification** - drug classification; groups N05A (antipsychotics) and N06A (antidepressants) were used to define the psychiatric-drug pool.
- **ChEMBL** - manually curated bioactivity data of small molecules against protein targets (EMBL-EBI).
- **NCBI Gene** - gene records; used to determine the species of each PubChem gene ID.
- **STRING** - protein association network. Edges combine evidence channels (experiments, curated databases, text mining, co-expression, gene fusion, ...); a combined score is thresholded. Physical and functional networks are distinguished.
- **STRING enrichment** (the same resource, a different endpoint) - functional enrichment of a gene set against KEGG, Reactome and WikiPathways; used to turn each compound's gene list into pathways.
- **CTD (Comparative Toxicogenomics Database)** - literature-curated chemical-gene, chemical-disease and gene-disease relations (Davis et al., NAR; cite the current CTD paper and the download date). Used here: curated chemical-gene interactions from the Batch Query, human rows, direct actions only (binding, activity, reaction, response to substance, metabolism, transport), tier 2. Expression-only rows were set aside. The batch query is protected by a bot check; the user downloaded it manually under the non-commercial terms.
- **ClinPGx (formerly PharmGKB)** - pharmacogenomics knowledge: drug-metabolising genes, star-allele variants, population frequencies, drug label annotations. Used for enzyme relations and inter-individual variability.
- **GEO (NCBI)** - public repository of expression datasets, used here to derive differentially expressed genes for neurotoxicity or psychiatric disease contexts.
- **MeSH Pharmacological Classification (NLM, via PubChem PUG-View)** - the pharmacological category a drug belongs to (for example Narcotics, Hypnotics and Sedatives, GABA Modulators, Hallucinogens). Used as a separate layer that links compounds which share no gene but belong to the same pharmacological category; this is the only layer that recovers the additive-sedation blind spot (fact sheet section 16). It is human-curated, partly circular with the answer key, and never merged into the pair score. The labels also contain errors: MDMA is classified there as an antidepressant and an SSRI, which it is not.
- **PubMed / NCBI E-utilities** - bibliographic database of biomedical literature. Used to search for a primary source naming both drugs of each pair in the answer key, and to fetch the full bibliographic record (authors, journal, volume, pages) of every cited paper, so that no citation in this project is written from memory (`experiment/25_verify_known_sources.py`, `26_apply_verified_sources.py`, `data/pair_literature_notes.csv`).
- **FDA drug labels (accessdata.fda.gov) and DailyMed (NLM)** - official prescribing information. Used as the official source behind the documented interactions in the answer key and behind enzyme (CYP) substrate and inhibitor statements, so that a claim rests on a label rather than on memory. Retrieval dates are in `provenance_log.csv`.
- **WHO documents (extranet.who.int)** - World Health Organization technical documents, used here as the official source for one answer-key mechanism: the WHO Prequalification Vector Control Products assessment of piperonyl butoxide (8 June 2021), which states that it is a synergist that inhibits the oxidative and esterase-based metabolism of pyrethroids and so prolongs their insecticidal action. NOTE: the document never uses the words 'cytochrome', 'P450' or 'oxidase' (fact sheet section 6). The P450 reading is OURS, inferred from 'oxidative metabolism'; do not attribute it to WHO. Downloaded with permission.


---

END OF PART 2 OF 10. This part may stop in the middle of a file or a table; that is how it
was split, not damage. Continue with part 3 of 10.