# SKILL BUNDLE - VERSION 2026-12-15-fig6 - PART 2 OF 3

STOP. This is part 2 of 3. The instructions are incomplete until all 3 parts arrive.
Reply with exactly `PART 2 OF 3 RECEIVED` and nothing else. Do NOT write the report yet,
do not summarise, do not comment on the content.

---

<!-- ===== BEGIN skill/references/safety_and_sources.md ===== -->

# Safety scope and source rules

## Scope
The project analyses public databases and literature. It does not request, and the report must not contain:
purchase, synthesis, handling, administration or self-experimentation instructions for controlled substances;
doses; or searches for combinations intended to increase toxicity. Interaction candidates are computational
hypotheses. They are not therapeutics, clinically validated antidotes, or guidance for treating poisoning or
choosing medication.

## Wording rules
- Use: "candidate", "hypothesis", "may", "is consistent with", "shares targets with".
- Avoid: "proves", "dangerous mixture", "safe", "antidote", "recommended combination".
- Separate observed facts (database records) from computational predictions (scores, STRING neighbours).
- Direction (stronger vs weaker effect) is stated only from the `direction_verdict` column of `final_pairs.csv` or a mechanism note there, and always as a hypothesis. Where `direction_caveat` or `class_caveat` is filled in, repeat it; where the verdict rests on genes whose direction is unknown, say so.

## Mandatory disclaimer (put in Limitations, verbatim or very close)
"These results are computational hypotheses derived from public databases. They do not establish clinical
effects, are not validated antidotes or therapies, and must not be used for medical decisions or for responding
to poisoning."

## Allowed sources
Peer-reviewed papers; official institutions (FDA, EMA, OECD, NIH/NLM/NCBI, EMBL-EBI, INCB, WHO); the databases
listed in `db_descriptions.md`. Not allowed: blogs, forums, news, or any claim without a traceable source.
When a blog points to a primary source, cite the primary source only.

## INCB list caveats to mention if relevant
List rows are not unique compounds; INCB lists differ from national legal lists and from all clinically used
psychiatric drugs; unmatched or ambiguous PubChem links were excluded rather than guessed.

<!-- ===== END skill/references/safety_and_sources.md ===== -->

---

<!-- ===== BEGIN skill/references/project_record.md ===== -->

# Project record: what was done, why, and what did not work

Use this file for the *reasoning* behind the pipeline (Linking method, Limitations, Conclusion). Numbers are NOT here:
take them from `skill/findings/fact_sheet.md`. Dead ends are listed on purpose; the report states the important ones.

## Question
Which compounds (controlled narcotics, psychotropics, psychiatric drugs, pesticides) may interact - strengthening or weakening
each other's effects - judged from public databases? "Interaction" is operationalised as **overlap of target genes and
pathways**, plus metabolic (enzyme) evidence where available. The output is a ranked list of computational hypotheses.

## Pipeline (script -> output)
| step | script | what it does |
|---|---|---|
| 1 | `experiment/00*.py` | Build compound pools: INCB Yellow/Green lists matched to PubChem CIDs; WHO ATC N05A/N06A psychiatric drugs; course pesticide list. Count available data per compound. |
| 2 | `00h_species_filter.py` | Look up the species of every PubChem gene ID in NCBI Gene (human / mouse / rat kept; rodent genes collapsed to the human symbol). |
| 3 | `00f`, `00i` | Select the final 49 compounds with an explicit rule (see below). |
| 4 | `10_collect_profiles.py` | Target genes per compound: ChEMBL human targets (pChEMBL >= 5, tier 1); PubChem BioAssay actives (potency <= 10 uM tier 1, active without potency tier 2, weaker dropped). |
| 5 | `11_collect_pathways.py` | STRING enrichment of each compound's human gene set against KEGG, Reactome, WikiPathways (FDR <= 0.05, >= 2 genes). |
| 6 | `03_score_pairs.py` | Weighted-Jaccard overlap per level, IDF down-weighting of common entities, hypergeometric p, Benjamini-Hochberg FDR, run with and without hub genes. |
| 7 | `06_validate_known_pairs.py` | AUROC against `data/known_interactions.csv`. |
| 8 | `12`, `13` | Adverse-event layer test (openFDA FAERS) - negative result. |
| 9 | `05_freeze_findings.py` | freeze the final pairs into `skill/findings/` (done; see item 6 and fact sheet section 15). |

## Selection rule for compounds (why these 49)
- Pool: INCB rows with a PubChem CID; mixtures removed; footnote digits stripped from names.
- Eligible: max(ChEMBL human targets, PubChem genes) >= 10 and min >= 5. A single database with many genes and nothing else was rejected because it
  admitted data-poor compounds; requiring both >= 10 was rejected because it dropped clinically central drugs (e.g. methadone, cocaine, phenobarbital).
- Diversity: cluster by structure (Morgan r=2, 2048 bits, Tanimoto, average linkage, cut 0.7); keep at most 2 per group, ranked by data availability.
  Grouping by target-set similarity was tried and rejected (degenerate: 23 of 31 compounds fell in one cluster).
- Psychiatric arm: WHO ATC N05A/N06A, cut 0.8, one per group, top 12. Pesticide arm: PubChem genes >= 10 (ChEMBL has almost no pesticide data - documented exception).
- Reason for the rule: the professor supplied no psychiatric-drug list we could use, and hand-picking drugs is not defensible; an availability + diversity rule is reproducible.
- Honest caveat: every threshold is the authors' choice.

## Design decisions and the reason for each
- **Evidence tiers** (1 experimental, 2 derived, 3 predicted; weights 1.0/0.6/0.3): lets weak evidence count less instead of being discarded.
- **Potency filter on PubChem actives**: high-throughput "active" calls without potency are often cytotoxicity artefacts (Judson et al. 2016); dropping > 10 uM calls removed generic hub genes (generic genes present in >= 20 of the 48 compounds fell from 11 to 1; this is a descriptive count, NOT the hub definition used in the pipeline, which is presence in >= 25% of compounds - see methods_definitions).
- **IDF weighting + a hub-excluded run**: genes shared by many compounds (e.g. HTR2A, CYP2D6) say little about a specific pair. IDF is borrowed from information retrieval (Sparck Jones 1972); its use for chemical-gene overlap is our adaptation and has no peer-reviewed validation, so the hub-excluded run is always reported next to it.
- **Hypergeometric test = Fisher's exact test** (Rivals et al. 2007) for overlap significance; BH correction over all pairs. The gene universe is the union of observed genes, so p-values are generous; ranks are more trustworthy than p-values.
- **Species**: human is the primary analysis; mouse/rat genes are used only to decide eligibility (rodent-only data would otherwise exclude compounds such as PMA).
- **PubChem vs ChEMBL**: PubChem BioAssay includes ChEMBL data, so agreement is not independent confirmation; no bonus is given for it.

## Results in one paragraph (details: fact sheet)
Shared target and pathway overlap ranks documented metabolic (CYP) interactions far above other pairs, but is at chance level for documented pharmacodynamic
pairs (additive sedation, serotonin syndrome, QT). Bright same-class blocks dominate the heatmap and are expected; a small set of cross-class pairs stays highly
ranked with and without hub genes and is the source of the final candidates.

## What did not work (state in Limitations / Negative results)
1. CTD batch query is behind a bot check, which was NOT bypassed. The user downloaded the files manually instead, so CTD IS used: it contributes tier-2 chemical-gene rows (fact sheet section 10) and the gene-disease analysis of section 11. What failed was automated access, not the layer.
2. Target-set clustering for diversity: degenerate -> replaced by structure clustering.
3. STRING pathway layer: shared pathways are generic CNS terms; no gain for pharmacodynamic pairs.
4. openFDA FAERS adverse-event layer: only 22/49 compounds covered; similarity at chance for PD pairs; strongly correlated with co-reporting. Not used. (openFDA without an API key caps a count query at 500 terms; no key was created.)
5. All planned layers are collected (ClinPGx enzyme/PGx, CTD chemical-gene, CTD disease sets, GEO disease sets). AOP-Wiki was queried twice - by stressor (rejected on coverage, section 12) and by MIE gene (41/49 compounds, 4 candidate pairs, all later rejected on direction of effect, section 13). Report both; neither enters the pair score. See the layer-status table in the fact sheet.
6. The final pairs are frozen (section 15). They were chosen by four stated rules - robust, cross-class, evidence from >= 2 databases, and direction of effect known for at least one shared gene - not by inspection. The fourth rule exists because the question asks whether a combination becomes stronger or weaker, which a count of shared genes alone cannot answer. Direction was annotated for the top 12 pairs only (section 14), so the fourth rule selects from within those 12; the direction of most shared genes remains unknown, and Fig. 3 shows that share in grey rather than hiding it.

7. DECIDED AND FINAL - do not revisit: the pair `cocaine + mazindol` stays in the final six, with its caveats stated, even though the class layer shows both compounds are Dopamine Uptake Inhibitors and the direction layer agrees they act the same way, which makes it near-trivial in mechanism terms, and even though it is the only final pair with no literature at all. The reason it passed selection is a real flaw: rule 2 compares source ARMS (which list a compound came from: INCB narcotics, WHO psychotropics, psychiatric drugs, pesticides), and an arm is an administrative label, not pharmacology. The rule was deliberately NOT rewritten, because changing a selection criterion after seeing which pairs it produces is exactly the practice this project avoids everywhere else. Report the weakness; do not engineer it away. Anyone regenerating this report must keep the pair and keep ALL THREE of its weaknesses: `class_caveat` (same mechanism class), `robustness_caveat` (every shared target gene is a hub, so the no-hub run finds zero overlap and its place in the robust set rests on a pathway Jaccard of 1.0 that is itself vacuous), and the absence of any literature. The robustness weakness was found later, by the reproducibility test on `skill/`, and it strengthens rather than changes this decision.

## Corrections made during the project (keep out of the results, may appear in the Methods as caveats)
- "Genes confirmed by both ChEMBL and PubChem deserve a bonus" was retracted (not independent).
- The first 18 narcotic/psychotropic compounds were picked from memory and then replaced by the rule above.

## Literature available for citation (peer-reviewed; check exact bibliographic details before submission)
- Rivals I, Personnaz L, Taing L, Potier MC. Enrichment or depletion of a GO category within a class of genes: which test? Bioinformatics 2007;23(4):401-407. (hypergeometric = Fisher's exact test)
- Benjamini Y, Hochberg Y. Controlling the false discovery rate. J R Stat Soc B 1995;57(1):289-300. (not re-checked in this project)
- Judson RS, et al. Analysis of the effects of cell stress and cytotoxicity on in vitro assay activity across a diverse chemical and assay space. Toxicol Sci 2016;152(2):323-339. (cytotoxic burst)
- Cheng F, Kovacs IA, Barabasi AL. Network-based prediction of drug combinations. Nat Commun 2019;10:1197. (shared targets do not predict therapeutic combinations; use as the counter-evidence citation)
- Sparck Jones K. A statistical interpretation of term specificity and its application in retrieval. J Documentation 1972;28(1):11-21. (IDF)
Database citations (ChEMBL, PubChem, STRING, NCBI Gene, openFDA, INCB, WHO ATC) use the retrieval dates in the `retrieval_date` column of `data/profiles*.csv`.
Do not cite anything that is not in this list or in a provided file.

<!-- ===== END skill/references/project_record.md ===== -->

---

<!-- ===== BEGIN skill/findings/fact_sheet.md ===== -->

# Fact sheet (GENERATED by skill/scripts/build_fact_sheet.py - do not edit)

Every number below comes from a file in data/ or experiment/results/. Quote only these numbers.

## 1. Layer status

**Database count for the abstract** (report_spec section 1 asks for a count, so it is fixed here rather than left to the writer). Distinct public sources actually USED - INCB, WHO ATC, PubChem (compound records, BioAssay and MeSH pharmacological classification), NCBI Gene, ChEMBL, STRING, ClinPGx, CTD, GEO, PubMed, FDA/DailyMed labels, WHO documents: **12**. Queried but NOT used in any result: openFDA FAERS and AOP-Wiki - 2, both reported as negative results. Use 12 in the abstract and name the two rejected ones in Limitations.

| Layer | Status | Note |
|---|---|---|
| Compound list (INCB, WHO ATC, pesticides) | done | 49 compounds |
| Target genes (ChEMBL, PubChem BioAssay) | done | 1950 rows |
| Pathways (STRING enrichment: KEGG, Reactome, WikiPathways) | done | 2503 rows |
| Adverse events (openFDA FAERS) | tested, NOT used in score | chance-level and confounded, see Section 'Negative results' |
| Enzyme / metabolism + individual differences (ClinPGx API, CYP-panel assays) | done | 92 enzyme rows for 31 compounds; 495 ClinPGx PGx records for 23 compounds; 260 pairs have a documented enzyme mechanism |
| Pharmacological classes (PubChem / MeSH) | done, reported SEPARATELY (never in the score) | 43/49 compounds, 123 class rows; pre-specified CNS-depressant rule reaches AUROC 0.98 on the sedation pairs that the score misses (section 16). Partly circular: report with that caveat |
| AOP-Wiki key events | collected twice, NOT used in score | stressor route rejected on coverage (section 12); MIE-gene route gave 41/49 compounds but its 4 candidates were rejected on direction of effect (sections 13, 14). Report as a negative result, not as a missing layer |
| Disease gene sets (GEO: GSE174409 OUD, GSE87194 schizophrenia, GSE101521 depression) | done | 471 rows; no neurotoxicity-exposure set |
| CTD (curated chemical-gene interactions, direct actions only) | done | 732 rows for 44 compounds; downloaded manually by the user (non-commercial terms); the bot check was never bypassed |
| Final pairs frozen (skill/findings/final_pairs.csv) | done |  |

A layer marked NOT collected / NOT used must be named in Limitations and must not be described as part of the results.

## 2. Compounds

- Final list: 49 compounds = 21 psychotropic, 12 psychiatric, 9 pesticide, 7 narcotic (`data/compounds_final.csv`).
- Scored with human genes: 48 compounds, 1128 pairs. No human gene after the potency filter (excluded from scoring): cyphenothrin.
- Names by arm:
  - narcotic: cocaine, codeine, dextropropoxyphene, fentanyl, levorphanol, methadone, pethidine
  - psychotropic: 2c-b, GHB, LSD (lysergide), MDA (tenamfetamine), alprazolam, amineptine, amphetamine, carisoprodol, diazepam, dmt, mazindol, mdma, mescaline, nordazepam, oxazepam, pentobarbital, phencyclidine, phenobarbital, pma, psilocin, zolpidem
  - psychiatric: aripiprazole, chlorpromazine, citalopram, clozapine, fluoxetine, fluvoxamine, haloperidol, mianserin, paroxetine, phenelzine, sertraline, sulpiride
  - pesticide: bifenthrin, cypermethrin, cyphenothrin, deltamethrin, etofenprox, permethrin, phenothrin, piperonyl butoxide, prallethrin

## 3. Selection funnel (Fig. 1)

- INCB rows with a PubChem CID: 320 unique CIDs; mixtures removed (cannabis, opium, poppy, coca leaf): 1; single compounds 319.
- Enough data (one database >= 10 genes and the other >= 5): 44; structure groups: 19; kept (max 2 per group): 28.
- Psychiatric (WHO ATC N05A/N06A): 134 resolved to a CID; enough data 103; structure groups 21; kept 1 per group, top 12 = 12.
- Pesticides (course list): 13 with a CID; PubChem genes >= 10: 9.
- Structure grouping: Morgan fingerprint radius 2, 2048 bits, Tanimoto distance, average linkage; cut 0.7 (INCB) and 0.8 (psychiatric).
- All thresholds (10, 5, 0.7, 0.8, cap 2) are the authors' choices, not taken from the literature.

## 4. Extracted records (Table 1, Fig. S1)

- Target-gene rows: 1950 (ChEMBL 531; PubChem BioAssay 1419). Pathway rows: 2503.
- Median distinct genes per compound by arm: narcotic 7, pesticide 20, psychiatric 44, psychotropic 18.
- Evidence tiers (rows): ChEMBL: tier 1=531; PubChem BioAssay: tier 1=1326, tier 2=93.
- PubChem rule: active with potency <= 10 uM = tier 1; active without potency = tier 2; potency > 10 uM dropped.
- Hub genes removed in the 'no-hub' run (present in >= 25% of compounds): 25 (ABCB1, ADRA1A, ADRA2A, ADRA2B, ADRA2C, AR, CYP2B6, CYP2C19, CYP2C9, CYP2D6, CYP3A4, DRD1, DRD3, HTR1A, HTR2A ...).
- PubChem BioAssay contains ChEMBL records, so agreement of the two sources is NOT independent confirmation.

## 5. Pair scores (Fig. 2)

- score = 0.4 x target weighted-Jaccard + 0.3 x pathway weighted-Jaccard + 0.3 x mechanism; weights renormalised over layers that have data (target 0.571, pathway 0.429, mechanism 0) for the MAJORITY of pairs, which have no documented enzyme relation. Where one exists the score becomes 0.7 x score_base + 0.3 x mechanism - see section 9 and its CIRCULARITY WARNING; `score_noenzyme` is the enzyme-free, independent score. Entity weights = evidence weight x IDF.
- Pairs with target-overlap FDR < 0.05: 325 (all genes), 77 (hub genes removed). Robust (top 100 in both runs): 82.
- The hypergeometric background is the union of observed genes (~400, pharmacologically biased), so p-values are optimistic; rely on ranks and the no-hub run.

Top 10 pairs by score:

| pair | score | shared targets | shared pathways | robust |
|---|---|---|---|---|
| levorphanol + phencyclidine | 0.686 | 8 | 49 | True |
| 2c-b + dmt | 0.577 | 12 | 30 | True |
| alprazolam + zolpidem | 0.564 | 9 | 14 | True |
| 2c-b + mescaline | 0.539 | 8 | 27 | False |
| LSD (lysergide) + mianserin | 0.526 | 16 | 36 | True |
| dmt + mescaline | 0.516 | 8 | 25 | False |
| LSD (lysergide) + aripiprazole | 0.499 | 23 | 39 | True |
| 2c-b + psilocin | 0.486 | 14 | 33 | True |
| clozapine + fluoxetine | 0.481 | 45 | 87 | True |
| psilocin + mianserin | 0.477 | 14 | 34 | True |

Robust pairs between different arms (red boxes in Fig. 2), 40 total, strongest first:

| pair | score | shared targets | shared pathways |
|---|---|---|---|
| levorphanol + phencyclidine | 0.686 | 8 | 49 |
| LSD (lysergide) + mianserin | 0.526 | 16 | 36 |
| LSD (lysergide) + aripiprazole | 0.499 | 23 | 39 |
| psilocin + mianserin | 0.477 | 14 | 34 |
| mdma + sertraline | 0.470 | 18 | 35 |
| mdma + mianserin | 0.462 | 14 | 29 |
| cocaine + mazindol | 0.450 | 4 | 9 |
| psilocin + aripiprazole | 0.428 | 17 | 36 |
| psilocin + sertraline | 0.423 | 11 | 35 |
| LSD (lysergide) + citalopram | 0.413 | 7 | 24 |

## 6. Validation against documented interactions (Fig. 4)

- Reference list `data/known_interactions.csv`: 60 pairs (46 pharmacodynamic, 14 metabolic). Sources were searched but only partly verified (see status counts below); the report must cite the URLs in the CSV and say which pairs are class-level only.
- Metric: AUROC of documented pairs vs all other pairs (other pairs include unknown interactions, so AUROC is conservative). 0.5 = chance.

| score | PK AUROC (p) | PD AUROC (p) |
|---|---|---|
| target_wjaccard | 0.86 (1e-06) | 0.58 (0.038) |
| pathway_wjaccard | 0.85 (2e-06) | 0.49 (0.55) |
| score_noenzyme | 0.86 (1e-06) | 0.55 (0.15) |
| mechanism_score | 0.64 (0.006) | 0.57 (0.012) |
| score | 0.83 (1e-05) | 0.56 (0.086) |
| score_nohub | 0.84 (4e-06) | 0.53 (0.28) |

- n: PK 14, PD 46 (as scored pairs).

Median percentile of the combined score per mechanism group (1.0 = best of all pairs):

| mechanism | n | median percentile |
|---|---|---|
| CYP2D6 inhibition changes exposure to substrate | 6 | 0.96 |
| serotonergic interaction (MDMA + SSRI) | 4 | 0.96 |
| serotonin syndrome (SSRI + MAOI) | 5 | 0.91 |
| CYP1A2 inhibition raises clozapine exposure | 1 | 0.90 |
| additive QT prolongation (hERG) | 6 | 0.86 |
| CYP inhibition raises pyrethroid exposure (synergist) | 7 | 0.73 |
| serotonin syndrome / hypertensive crisis with MAOI | 3 | 0.59 |
| additive CNS/respiratory depression (opioid + benzodiazepine) | 24 | 0.43 |
| additive CNS depression (barbiturate + benzodiazepine) | 4 | 0.24 |

Source check of the reference list (`verification_status`, searched 2026-12-14; details, URLs and PubMed IDs per pair in the CSV): verified (drug-specific label or paper) 13, class-level (official warning or study covers the drug class, not the named pair) 40, secondary-only 7, not found 0.

A PubMed source search over all 60 pairs (experiment/25, 26) looked for a paper naming BOTH drugs. 12 pairs now carry a PubMed ID with a full bibliographic record fetched from PubMed rather than typed from memory; the remaining pairs rest on the class-level documents already cited. Statuses changed for five pairs: MDMA + paroxetine not-found -> verified (a controlled human study of exactly that pair); MDMA + sertraline, MDMA + phenelzine and paroxetine + haloperidol not-found -> class-level; and paroxetine + aripiprazole class-level -> verified (the aripiprazole label names paroxetine). **The honest result of that search is itself a limitation: for the additive-sedation pairs no pair-specific primary study was found, so that part of the answer key is class-level by nature, and the PD AUROC is measured against regulatory class labels rather than against pair-specific evidence.** The AUROC values did not change, because the pairs did not change - only their evidence grades did.

The source DOCUMENTS were then opened one by one (`data/known_interaction_documents.csv`), not just their URLs. State all of this in Limitations:

- The FDA 2016 opioid + benzodiazepine action was read and CONFIRMED: on 31 August 2016 the FDA required class-wide boxed warnings and Medication Guides for prescription opioid analgesics, opioid-containing cough products and benzodiazepines (nearly 400 products), naming extreme sleepiness, respiratory depression, coma and death. It names example drugs, never individual pairs.
- Two URLs stored in the answer key are DEAD: the 2016 Drug Safety Communication itself (HTTP 404; the FDA marks it ARCHIVED) and the FDA CYP2D6 page (HTTP 404). Live replacements are in the document table. Cite the live URLs with the access date 2026-12-14.
- Scope caveat: the FDA action applies to US-marketed products, but dextropropoxyphene was withdrawn in the US and nordazepam is not US-marketed, so two of our compounds sit outside the document cited for their pairs.
- The WHO piperonyl-butoxide document (8 June 2021) says PBO inhibits the oxidative and esterase-based metabolism of pyrethroids, prolonging their INSECTICIDAL action. It never writes 'cytochrome P450' (the words cytochrome, P450 and oxidase do not occur in it), and the rest is a human EXPOSURE assessment for treated nets, not a human interaction study. Our mechanism wording 'CYP inhibition' is therefore an interpretation, and these 7 pairs stay secondary-only.
- The phenelzine (NARDIL) and meperidine (DEMEROL) labels both name the other drug, so pethidine + phenelzine is drug-specific, not class-level. The aripiprazole (ABILIFY) label names fluoxetine AND paroxetine as the CYP2D6 inhibitors requiring a dose cut, which upgraded paroxetine + aripiprazole to verified.
- The phenobarbital label supports additive CNS depression but never writes 'benzodiazepine' (it says alcohol or other CNS depressants), so those 4 pairs stay class-level.
- **A mis-citation in our own answer key, found by reading the document:** three QT pairs (haloperidol + chlorpromazine, haloperidol + citalopram, chlorpromazine + citalopram) cite the methadone label, which names neither drug. Their claim rests on each drug's own labelling, which was NOT read. The methadone label also documents QT prolongation for methadone alone, never an additive effect, so all six QT pairs are class-level reasoning.
- **An error of ours that a document corrected:** MDMA + fluoxetine was briefly downgraded to class-level because the PubMed search missed the relevant paper. The study cited in the answer key turned out to be a controlled human study of exactly that pair (Tancer and Johanson 2007, PMID 17047932: fluoxetine attenuated most positive subjective effects of MDMA). It was restored to verified, and it adds a third SSRI to the human evidence that SSRIs BLUNT MDMA - the evidence against our own direction label for MDMA pairs (section 14).

Combined-score AUROC by evidence quality of the reference pairs (n = pairs; top10% = pairs ranked in the top 10% of all pairs; chance = 10%):

| reference subset | PK AUROC (p), n, top10% | PD AUROC (p), n, top10% |
|---|---|---|
| all listed pairs | 0.83 (1.1e-05), n=14, 4 | 0.56 (0.086), n=46, 9 |
| verified + class-level (drop 'secondary-only' and 'not-found') | 0.92 (5.1e-05), n=7, 4 | 0.56 (0.086), n=46, 9 |
| verified only (drug-specific primary source) | 0.95 (0.00084), n=4, 3 | 0.81 (0.00061), n=9, 5 |
| all except the 7 piperonyl-butoxide pairs | 0.92 (5.1e-05), n=7, 4 | 0.56 (0.086), n=46, 9 |

Split of the PD pairs: sedation pairs (opioid/barbiturate + benzodiazepine, 28 pairs) AUROC 0.37; serotonergic, MAOI and QT pairs (18 pairs) AUROC 0.86 (p 1.1e-07), top10% 9. The SAME split on `score_noenzyme`, which is what the Fig. 4 take-away quotes because that is the independent score: sedation 0.41, serotonergic/MAOI/QT 0.76; and PK on verified+class-level pairs without the piperonyl-butoxide rows 0.80. So the PD failure is concentrated in additive-sedation pairs (the two drugs act on different targets: opioid receptors vs GABA-A); pairs that share serotonin or monoamine targets are ranked well. All these pairs are class-level or verified, but the split was chosen after seeing the data (exploratory).

Note: the high PK result in the full list is helped by the 7 piperonyl-butoxide pairs, which have the weakest sources; without them PK has only 7 pairs and the estimate is unstable. State this in the report.

Interpretation: shared-gene evidence (and the enzyme layer) separates metabolic (CYP) pairs, but not pharmacodynamic pairs. Do not claim the score predicts interactions in general.

## 7. Disease gene sets and overlap with drug targets

Three GEO bulk RNA-seq case-control series (human postmortem brain, downloaded with the user's permission; files listed in `data/provenance_log.csv`). Each was analysed separately with PyDESeq2 (covariates in `experiment/15_geo_deg.py`); a gene is a disease gene if |log2FC| >= 1 and FDR <= 0.05. Microarray and RNA-seq were not merged.

| context | series | cases / controls | genes tested | FDR <= 0.05 | + |log2FC| >= 1 | FDR <= 0.1 |
|---|---|---|---|---|---|---|
| opioid use disorder, NAC | GSE174409 | 20 / 20 | 22048 | 2210 | 272 | 3216 |
| opioid use disorder, DLPFC | GSE174409 | 20 / 20 | 21548 | 1592 | 170 | 2498 |
| schizophrenia, DLPFC | GSE87194 | 19 / 19 | 27779 | 0 | 0 | 26 |
| major depressive disorder, BA9 (DLPFC) | GSE101521 | 30 / 29 | 21305 | 31 | 29 | 33 |

Consistency check: the GSE101521 GEO summary reports 35 genes at adjusted P < 0.1 for depression; this re-analysis finds 33 at FDR <= 0.1 (similar order of magnitude, not identical pipeline).
- The schizophrenia set (GSE87194) has NO gene passing FDR <= 0.05; do not describe schizophrenia-related overlap.
- No dataset is a toxicant- or drug-exposure experiment: opioid use disorder samples reflect drug exposure, comorbidity and medication together.

Overlap of drug targets with disease genes. Universe = compound-profile human genes that were also tested in the dataset:

| context | universe genes | disease genes inside universe |
|---|---|---|
| OUD_NAC_GSE174409 | 448 | 12 |
| OUD_DLPFC_GSE174409 | 445 | 10 |
| SCZ_DLPFC_GSE87194 | 463 | 0 |
| MDD_BA9_GSE101521 | 450 | 9 |

- Pair level (hypergeometric, 3584 pair x context tests): 55 tests with p < 0.05 (about 179 expected by chance, no correction). Pair tests are not independent (the same one or two genes recur), so these p-values must not be presented as evidence.
- Compound level (BH within context): 0 of 192 compound x context tests have q < 0.05. Smallest raw p-values:

| compound | context | targets tested | disease genes hit | p | q | genes |
|---|---|---|---|---|---|---|
| aripiprazole | OUD_NAC_GSE174409 | 68 | 6 | 0.004 | 0.21 | ADRA2A;C1R;HTR1A;IL6;THBS1;TNFRSF10C |
| mescaline | OUD_NAC_GSE174409 | 8 | 2 | 0.017 | 0.40 | ADRA2A;HTR1A |
| fluoxetine | OUD_NAC_GSE174409 | 58 | 4 | 0.056 | 0.70 | ADRA2A;BDNF;CDKN1A;HTR1A |
| 2c-b | OUD_NAC_GSE174409 | 16 | 2 | 0.064 | 0.70 | ADRA2A;HTR1A |
| MDA (tenamfetamine) | OUD_NAC_GSE174409 | 18 | 2 | 0.079 | 0.70 | ADRA2A;HTR1A |
| dmt | OUD_NAC_GSE174409 | 19 | 2 | 0.087 | 0.70 | ADRA2A;HTR1A |

Interpretation: the disease layer is descriptive. Individual genes (ADRA2A, HTR1A in opioid use disorder nucleus accumbens; CCL2, SELE, CXCL8, THBD, PLAUR in depression or OUD DLPFC) can be named as shared target-disease links, but no compound or pair shows enrichment that survives multiple-testing correction. The report must not claim a neuropsychiatric link for the final pairs beyond naming these genes.

## 8. Negative results (state them in the report)

- Adverse-event layer (openFDA FAERS): only 22 of 49 compounds have a FAERS name (illicit substances and pesticides do not). AE-term similarity AUROC: PD 0.53, PK 0.56 (231 pairs). Correlation of AE similarity with co-reporting (drugs listed in the same report): Spearman 0.69. Not used in the score.
- Pathway layer: shared pathways are generic CNS terms (neuroactive ligand-receptor interaction, serotonergic synapse, ADHD/autism...) and did not improve pharmacodynamic pairs.
- CTD's automated access is protected by a bot check and was not bypassed; the user downloaded the data manually instead. Target-set Jaccard clustering of compounds was degenerate and was replaced by structure clustering.
- Cheng, Kovacs, Barabasi 2019 (Nat Commun 10:1197) report that shared targets do not predict therapeutic drug combinations: our score is a hypothesis-prioritisation tool, not a validated predictor.

## 9. Enzyme layer and individual differences (ClinPGx)

- 34 of 49 compounds resolve to a ClinPGx chemical (illicit substances and pesticides mostly do not); 23 have at least one PGx record (495 records: clinical annotations, CPIC/DPWG guidelines, drug-label annotations). ClinPGx evidence levels: 1A-1B high, 2A-2B moderate, 3 low, 4 preliminary (level 4 is ignored).
- Enzyme rows in the score: `substrate_of` from ClinPGx (guideline/label or level 1A-2B = tier 1; level 3 with Metabolism/PK or Dosage = tier 2) and `inhibits` from tier-1 activity on the 5 CYP-panel isoforms (CYP1A2, 2C9, 2C19, 2D6, 3A4). 92 rows, 31 compounds.
- Mechanism score: 1.0 if one compound inhibits an enzyme that metabolises the other, 0.5 if both are substrates of the same enzyme. 250 pairs score 1.0 and 10 score 0.5 (of 1128).
- Score rule: score = score_base (target + pathway, renormalised) unless a mechanism exists, then 0.7 x score_base + 0.3 x mechanism. A missing mechanism never lowers a pair (no data is not no interaction). `score_noenzyme` is the old score without this layer.
- CIRCULARITY WARNING: enzyme data come from drug-label-based sources (ClinPGx, labels) and the reference list of documented interactions is also label-based, so the PK validation of `score` is NOT independent. Quote `score_noenzyme` as the independent test and `score` as the knowledge-assisted one (see Section 6).
- Limitations: ClinPGx lists a gene when variation changes exposure; it does not list every substrate. 'inhibits' is inferred from assay activity (binding could be non-inhibitory). Pesticide substrates are unknown (they are metabolised by CYPs and esterases not covered by ClinPGx), so piperonyl butoxide + pyrethroid has mechanism 0 even though it is a documented synergist.

Top pairs with a documented enzyme mechanism (strongest first):

| pair | score | score without enzyme layer | note |
|---|---|---|---|
| alprazolam + zolpidem | 0.564 | 0.377 | zolpidem inhibits CYP3A4, which metabolises alprazolam (hypothesis: higher exposure to alprazolam) |
| LSD (lysergide) + mianserin | 0.526 | 0.323 | LSD (lysergide) inhibits CYP2D6, which metabolises mianserin (hypothesis: higher exposure to mianserin) |
| LSD (lysergide) + aripiprazole | 0.499 | 0.284 | LSD (lysergide) inhibits CYP2D6, which metabolises aripiprazole (hypothesis: higher exposure to aripiprazole) |
| clozapine + fluoxetine | 0.481 | 0.259 | fluoxetine inhibits CYP2D6, which metabolises clozapine (hypothesis: higher exposure to clozapine); clozapine inhibits CYP2D6, which metabolises fluox |
| psilocin + mianserin | 0.477 | 0.253 | psilocin inhibits CYP2D6, which metabolises mianserin (hypothesis: higher exposure to mianserin) |
| aripiprazole + mianserin | 0.477 | 0.252 | mianserin inhibits CYP2D6, which metabolises aripiprazole (hypothesis: higher exposure to aripiprazole); aripiprazole inhibits CYP2D6, which metabolis |
| clozapine + haloperidol | 0.473 | 0.248 | haloperidol inhibits CYP2D6, which metabolises clozapine (hypothesis: higher exposure to clozapine); clozapine inhibits CYP2D6, which metabolises halo |
| mdma + sertraline | 0.470 | 0.242 | mdma and sertraline are both substrates of CYP2B6 (possible competition); sertraline inhibits CYP2C19, which metabolises mdma (hypothesis: higher expo |
| mdma + mianserin | 0.462 | 0.231 | mdma inhibits CYP2D6, which metabolises mianserin (hypothesis: higher exposure to mianserin) |
| fluvoxamine + phenelzine | 0.453 | 0.219 | phenelzine inhibits CYP2C19, which metabolises fluvoxamine (hypothesis: higher exposure to fluvoxamine); phenelzine inhibits CYP2D6, which metabolises |

Individual differences (pharmacogenomics): compounds with a CPIC/DPWG guideline and the genes involved:

| compound | guideline genes |
|---|---|
| aripiprazole | CYP2D6 |
| citalopram | CYP2C19, CYP2D6, HTR2A, SLC6A4 |
| clozapine | ACKR1, CYP1A2, CYP2D6 |
| codeine | COMT, CYP2D6, OPRM1 |
| fentanyl | COMT, OPRM1 |
| fluoxetine | CYP2D6, HTR2A, SLC6A4 |
| fluvoxamine | CYP2C19, CYP2D6, HTR2A, SLC6A4 |
| haloperidol | CYP2D6 |
| methadone | COMT, CYP2B6, CYP2D6, OPRM1 |
| paroxetine | CYP2D6, HTR2A, SLC6A4 |
| sertraline | CYP2B6, CYP2C19, CYP2D6, HTR2A, SLC6A4 |

Full table with the strongest evidence per compound-gene pair: `report/tables/table_pgx.md` (98 rows).
Interpretation for the report: a CYP2D6 or CYP2C19 inhibitor can make a normal metaboliser behave like a poor metaboliser (phenoconversion), so the same pair can be more or less hazardous depending on the person's genotype and co-medication. This is a hypothesis about individual differences; no doses or clinical advice.

## 10. CTD layer (Comparative Toxicogenomics Database)

- Source: CTD Batch Query 'chemical-gene interactions, curated', exact terms, downloaded by the user from ctdbase.org (non-commercial terms; cite CTD). Human rows only; 732 compound-gene rows for 44 compounds went into the score (tier 2).
- Only direct interactions (binding, activity, reaction, response to substance, metabolic processing, transport/uptake, synthesis, hydrolysis...) are scored. 3545 human rows that only describe changes in expression, secretion, phosphorylation, methylation or co-treatment were set aside (`data/ctd_expression_only.csv`), to keep the CTD genes closer to 'direct chemical-gene relations' and stop a few large transcriptome studies from supplying most genes of some compounds (e.g. phenobarbital 1,225 human genes before filtering, 29 after). No paper was found that tests this exact filter; CTD itself separates expression from binding/activity actions, but this is the authors' choice. Sensitivity (run 2026-12-14, data/ctd_filter_sensitivity.csv): adding the expression-only rows back as tier 3 changes the ranking very little (Spearman 0.988, top-50 overlap 45/50) and does not change validation (PK AUROC 0.86 vs 0.85), but it raises the number of pairs with target FDR < 0.05 from 325 to 580. So the filter is a precaution, not a decisive step; do not claim it was needed to avoid hub artefacts. CTD genes are 'chemical-related genes', not necessarily binding targets.
- CTD genes per compound after filtering: median 9, max 68. Not in CTD or no human interaction: 2C-B, amineptine, cyphenothrin (not found), levorphanol and mescaline (no human gene).
- Sensitivity (with vs without CTD genes): Spearman rank correlation of the pair score 0.969; top-50 pairs shared 45/50; robust pairs kept 76, new 6, lost 4. The ranking is stable, so CTD adds coverage and evidence for existing pairs more than it creates new ones.
- Limitation: CTD curation depends on how much each chemical has been studied, so well-studied compounds (cocaine, clozapine, deltamethrin) get more genes than rarely studied ones.
