# SKILL BUNDLE - VERSION 2026-12-16-solar - PART 4 OF 9

This is part 4 of 9. The instructions are incomplete until all 9 parts arrive.

If this text was PASTED to you: reply with exactly `PART 4 OF 9 RECEIVED` and nothing
else, then wait for the next part. Do not write the report, do not summarise, do not comment.

If you FETCHED this from a URL: ignore the line above - there is nobody to wait for. Fetch the
other 8 parts now and write only once you have all 9.

---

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
| CTD (curated chemical-gene interactions, direct actions only) | done | 732 rows for 44 compounds; downloaded manually under CTD non-commercial terms; the bot check was never bypassed. PUT THIS PROVENANCE IN THE CTD CITATION LINE, NOT IN THE BODY: a sentence about what entered the score should say what the rows are, not who fetched them |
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

COPY THE TABLE BELOW INTO THE REPORT AS Table 1, EVERY ROW. It must name every database whose
rows enter the pair score, not only the target-gene ones: a Table 1 with three rows understates
the database diversity. Counts come straight from the profile files.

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

## 6. Validation against documented interactions (Fig. 5)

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

Source check of the reference list (`verification_status`, searched 2026-12-14; details, URLs and PubMed IDs per pair in the CSV): verified (drug-specific label or paper) 15, class-level (official warning or study covers the drug class, not the named pair) 38, secondary-only 7, not found 0.

A PubMed source search over all 60 pairs (experiment/25, 26) looked for a paper naming BOTH drugs. 12 pairs now carry a PubMed ID with a full bibliographic record fetched from PubMed rather than typed from memory; the remaining pairs rest on the class-level documents already cited. Statuses changed for five pairs: MDMA + paroxetine not-found -> verified (a controlled human study of exactly that pair); MDMA + sertraline, MDMA + phenelzine and paroxetine + haloperidol not-found -> class-level; and paroxetine + aripiprazole class-level -> verified (the aripiprazole label names paroxetine). **The honest result of that search is itself a limitation: for the additive-sedation pairs no pair-specific primary study was found, so that part of the answer key is class-level by nature, and the PD AUROC is measured against regulatory class labels rather than against pair-specific evidence.** The AUROC values did not change, because the pairs did not change - only their evidence grades did.

The source DOCUMENTS were then opened one by one (`data/known_interaction_documents.csv`), not just their URLs. State all of this in Limitations:

- The FDA 2016 opioid + benzodiazepine action was read and CONFIRMED: on 31 August 2016 the FDA required class-wide boxed warnings and Medication Guides for prescription opioid analgesics, opioid-containing cough products and benzodiazepines (nearly 400 products), naming extreme sleepiness, respiratory depression, coma and death. It names example drugs, never individual pairs.
- Two URLs stored in the answer key are DEAD: the 2016 Drug Safety Communication itself (HTTP 404; the FDA marks it ARCHIVED) and the FDA CYP2D6 page (HTTP 404). Live replacements are in the document table. Cite the live URLs with the access date 2026-12-14.
- Scope caveat: the FDA action applies to US-marketed products, but dextropropoxyphene was withdrawn in the US and nordazepam is not US-marketed, so two of our compounds sit outside the document cited for their pairs.
- The WHO piperonyl-butoxide document (8 June 2021) says PBO inhibits the oxidative and esterase-based metabolism of pyrethroids, prolonging their INSECTICIDAL action. It never writes 'cytochrome P450' (the words cytochrome, P450 and oxidase do not occur in it), and the rest is a human EXPOSURE assessment for treated nets, not a human interaction study. Our mechanism wording 'CYP inhibition' is therefore an interpretation, and these 7 pairs stay secondary-only.
- The phenelzine (NARDIL) and meperidine (DEMEROL) labels both name the other drug, so pethidine + phenelzine is drug-specific, not class-level. The aripiprazole (ABILIFY) label names fluoxetine AND paroxetine as the CYP2D6 inhibitors requiring a dose cut, which upgraded paroxetine + aripiprazole to verified.
- The phenobarbital label supports additive CNS depression but never writes 'benzodiazepine' (it says alcohol or other CNS depressants), so those 4 pairs stay class-level.
- **A mis-citation in our own answer key, found by reading the document, and since repaired:** all six QT pairs cited the methadone label; it names neither drug in three of them (haloperidol + chlorpromazine, haloperidol + citalopram, chlorpromazine + citalopram). On 2026-12-15 each of the six was re-cited from the label most relevant to it, read in full. That did NOT give all six a label naming both drugs, and the grades say which is which: the CELEXA (citalopram) label names BOTH methadone and chlorpromazine in its list of QTc-prolonging drugs to avoid and states that concomitant use 'can cause additional QT prolongation compared to the use of CELEXA alone', so methadone + citalopram and chlorpromazine + citalopram moved class-level -> verified; the haloperidol label warns against concomitant QTc-prolonging drugs without naming any of them, so the three haloperidol pairs stay class-level. A further finding: FOUR US chlorpromazine labels (Amneal, Chartwell, Henry Schein, Aurobindo) were searched and contain NO QT, torsades or ECG statement at all, so chlorpromazine's QT attribution rests on the CELEXA label naming it, not on its own labelling. Grades moved verified 13 -> 15, class-level 40 -> 38; no AUROC in the report changed (the PD 'verified only' subset went n=9 -> 11, AUROC 0.81 either way).
- **An error of ours that a document corrected:** MDMA + fluoxetine was briefly downgraded to class-level because the PubMed search missed the relevant paper. The study cited in the answer key turned out to be a controlled human study of exactly that pair (Tancer and Johanson 2007, PMID 17047932: fluoxetine attenuated most positive subjective effects of MDMA). It was restored to verified, and it adds a third SSRI to the human evidence that SSRIs BLUNT MDMA - the evidence against our own direction label for MDMA pairs (section 14).

Combined-score AUROC by evidence quality of the reference pairs (n = pairs; top10% = pairs ranked in the top 10% of all pairs; chance = 10%):

| reference subset | PK AUROC (p), n, top10% | PD AUROC (p), n, top10% |
|---|---|---|
| all listed pairs | 0.83 (1.1e-05), n=14, 4 | 0.56 (0.086), n=46, 9 |
| verified + class-level (drop 'secondary-only' and 'not-found') | 0.92 (5.1e-05), n=7, 4 | 0.56 (0.086), n=46, 9 |
| verified only (drug-specific primary source) | 0.95 (0.00084), n=4, 3 | 0.81 (0.00017), n=11, 5 |
| all except the 7 piperonyl-butoxide pairs | 0.92 (5.1e-05), n=7, 4 | 0.56 (0.086), n=46, 9 |

Split of the PD pairs: sedation pairs (opioid/barbiturate + benzodiazepine, 28 pairs) AUROC 0.37; serotonergic, MAOI and QT pairs (18 pairs) AUROC 0.86 (p 1.1e-07), top10% 9. The SAME split on `score_noenzyme`, which is what the Fig. 5 take-away quotes because that is the independent score: sedation 0.41, serotonergic/MAOI/QT 0.76; and PK on verified+class-level pairs without the piperonyl-butoxide rows 0.80. So the PD failure is concentrated in additive-sedation pairs (the two drugs act on different targets: opioid receptors vs GABA-A); pairs that share serotonin or monoamine targets are ranked well. All these pairs are class-level or verified, but the split was chosen after seeing the data (exploratory).

Note: the 7 piperonyl-butoxide pairs HOLD THE PK RESULT DOWN, they do not prop it up - dropping them raises PK AUROC from 0.83 to 0.92. They also have the weakest sources. But without them PK has only 7 pairs and the estimate is unstable. State this in the report.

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
- The 92 enzyme rows are NOT all ClinPGx. Split by source: ChEMBL 23 rows / 9 compounds, ClinPGx 31 rows / 17 compounds, PubChem BioAssay 38 rows / 18 compounds. Do not write that the enzyme layer came from ClinPGx alone.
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
| clozapine + fluoxetine | 0.481 | 0.259 | fluoxetine inhibits CYP2D6, which metabolises clozapine (hypothesis: higher exposure to clozapine); clozapine inhibits CYP2D6, which metabolises fluoxetine (hypothesis: higher exposure to fluoxetine); clozapine and fluoxetine are both substrates of CYP2D6 (possible competition) |
| psilocin + mianserin | 0.477 | 0.253 | psilocin inhibits CYP2D6, which metabolises mianserin (hypothesis: higher exposure to mianserin) |
| aripiprazole + mianserin | 0.477 | 0.252 | mianserin inhibits CYP2D6, which metabolises aripiprazole (hypothesis: higher exposure to aripiprazole); aripiprazole inhibits CYP2D6, which metabolises mianserin (hypothesis: higher exposure to mianserin); aripiprazole and mianserin are both substrates of CYP2D6 (possible competition) |
| clozapine + haloperidol | 0.473 | 0.248 | haloperidol inhibits CYP2D6, which metabolises clozapine (hypothesis: higher exposure to clozapine); clozapine inhibits CYP2D6, which metabolises haloperidol (hypothesis: higher exposure to haloperidol); clozapine and haloperidol are both substrates of CYP2D6 (possible competition) |
| mdma + sertraline | 0.470 | 0.242 | mdma and sertraline are both substrates of CYP2B6 (possible competition); sertraline inhibits CYP2C19, which metabolises mdma (hypothesis: higher exposure to mdma); mdma and sertraline are both substrates of CYP2C19 (possible competition); mdma inhibits CYP2D6, which metabolises sertraline (hypothesis: higher exposure to sertraline) |
| mdma + mianserin | 0.462 | 0.231 | mdma inhibits CYP2D6, which metabolises mianserin (hypothesis: higher exposure to mianserin) |
| fluvoxamine + phenelzine | 0.453 | 0.219 | phenelzine inhibits CYP2C19, which metabolises fluvoxamine (hypothesis: higher exposure to fluvoxamine); phenelzine inhibits CYP2D6, which metabolises fluvoxamine (hypothesis: higher exposure to fluvoxamine) |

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
The table lists 21 compounds, not 23: a row is kept only if its strongest evidence is a guideline or a drug label, or the gene is in a pharmacogene family (CYP, UGT, ABC, SLC, HLA, DPYD, COMT, HTR, DRD, OPRM). chlorpromazine and pethidine have ClinPGx records but nothing that passes that filter, so the two counts are both right - say which one you mean.
Interpretation for the report: a CYP2D6 or CYP2C19 inhibitor can make a normal metaboliser behave like a poor metaboliser (phenoconversion), so the same pair can be more or less hazardous depending on the person's genotype and co-medication. This is a hypothesis about individual differences; no doses or clinical advice.


---

END OF PART 4 OF 9. This part may stop in the middle of a file or a table; that is how it
was split, not damage. Continue with part 5 of 9.