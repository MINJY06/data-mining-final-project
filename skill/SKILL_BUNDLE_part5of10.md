# SKILL BUNDLE - VERSION 2026-12-16-solar - PART 5 OF 10

This is part 5 of 10. The instructions are incomplete until all 10 parts arrive.

If this text was PASTED to you: reply with exactly `PART 5 OF 10 RECEIVED` and nothing
else, then wait for the next part. Do not write the report, do not summarise, do not comment.

If you FETCHED this from a URL: ignore the line above - there is nobody to wait for. Fetch the
other 9 parts now and write only once you have all 10.

---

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

## 10. CTD layer (Comparative Toxicogenomics Database)

- Source: CTD Batch Query 'chemical-gene interactions, curated', exact terms, downloaded by the user from ctdbase.org (non-commercial terms; cite CTD). Human rows only; 732 compound-gene rows for 44 compounds went into the score (tier 2).
- Only direct interactions (binding, activity, reaction, response to substance, metabolic processing, transport/uptake, synthesis, hydrolysis...) are scored. 3545 human rows that only describe changes in expression, secretion, phosphorylation, methylation or co-treatment were set aside (`data/ctd_expression_only.csv`), to keep the CTD genes closer to 'direct chemical-gene relations' and stop a few large transcriptome studies from supplying most genes of some compounds (e.g. phenobarbital 1,225 human genes before filtering, 29 after). No paper was found that tests this exact filter; CTD itself separates expression from binding/activity actions, but this is the authors' choice. Sensitivity (run 2026-12-14, data/ctd_filter_sensitivity.csv): adding the expression-only rows back as tier 3 changes the ranking very little (Spearman 0.988, top-50 overlap 45/50) and does not change validation (PK AUROC 0.86 vs 0.85), but it raises the number of pairs with target FDR < 0.05 from 325 to 580. So the filter is a precaution, not a decisive step; do not claim it was needed to avoid hub artefacts. CTD genes are 'chemical-related genes', not necessarily binding targets.
- CTD genes per compound after filtering: median 9, max 68. Not in CTD or no human interaction: 2C-B, amineptine, cyphenothrin (not found), levorphanol and mescaline (no human gene).
- Sensitivity (with vs without CTD genes): Spearman rank correlation of the pair score 0.969; top-50 pairs shared 45/50; robust pairs kept 76, new 6, lost 4 (i.e. 76+4=80 robust WITHOUT CTD, 76+6=82 WITH it - the 82 of section 5; the three numbers are not meant to sum). The ranking is stable, so CTD adds coverage and evidence for existing pairs more than it creates new ones.
- Limitation: CTD curation depends on how much each chemical has been studied, so well-studied compounds (cocaine, clozapine, deltamethrin) get more genes than rarely studied ones.

## 11. Overlap with curated disease gene sets (CTD gene-disease)

Five CTD disease pages (direct evidence only): Opioid-Related Disorders, Substance-Related Disorders, Major Depressive Disorder, Schizophrenia, Neurotoxicity Syndromes. Disease gene = direct evidence (marker/mechanism or therapeutic) only; inferred rows ignored. Analysis fixed BEFORE looking at results (`experiment/20_ctd_disease_overlap.py`): compound target genes from ChEMBL+PubChem (independent of CTD), universe = all human target genes of the 49 compounds, hypergeometric test, BH over compounds x diseases. The `nonpesticide_universe` variant was added AFTER seeing the main result (exploratory) to test the confound that psychoactive drugs target brain genes and pesticides do not.

| disease | direct disease genes | of which in the universe |
|---|---|---|
| Opioid-Related Disorders | 21 | 4 of 299 |
| Substance-Related Disorders | 413 | 55 of 299 |
| Major Depressive Disorder | 25 | 4 of 299 |
| Schizophrenia | 174 | 26 of 299 |
| Neurotoxicity Syndromes | 134 | 17 of 299 |

Main result: 11 of 230 compound-disease tests have BH q < 0.05 (about 12 p < 0.05 would be expected by chance; 54 observed). None of the pesticides is significant. With the non-pesticide universe: 14 significant.

| disease | compound | target genes | in disease set (expected) | q | disease genes among its targets |
|---|---|---|---|---|---|
| Substance-Related Disorders | fluoxetine | 44 | 19 (8.1) | 0.005 | ACHE, CCKBR, CHRM5, CNR1, CYP2D6, DRD1, DRD2, FOS, HRH1, HRH2, HTR1A, HTR2A, HTR2C, HTR6, OPRK1, SIGMAR1, SLC6A3, SLC6A4, SMAD3 |
| Substance-Related Disorders | mianserin | 38 | 17 (7.0) | 0.005 | CHRM2, CHRM5, CNR1, CYP2D6, DRD1, DRD2, DRD3, DRD4, HRH1, HRH2, HTR1A, HTR2A, HTR2C, HTR3A, HTR6, OPRK1, SLC6A4 |
| Substance-Related Disorders | methadone | 7 | 6 (1.3) | 0.014 | ABCB1, CYP2B6, DRD3, OPRD1, OPRK1, OPRM1 |
| Major Depressive Disorder | paroxetine | 40 | 4 (0.5) | 0.016 | CACNA1C, HTR2A, MPO, SLC6A4 |
| Schizophrenia | mianserin | 38 | 10 (3.3) | 0.019 | CNR1, DRD1, DRD2, DRD3, DRD4, HRH1, HTR2A, HTR6, HTR7, SLC6A4 |
| Schizophrenia | LSD (lysergide) | 28 | 8 (2.4) | 0.041 | DRD1, DRD2, DRD3, DRD4, HRH1, HTR2A, HTR6, HTR7 |
| Substance-Related Disorders | LSD (lysergide) | 28 | 12 (5.2) | 0.046 | CYP2D6, DRD1, DRD2, DRD3, DRD4, ESR1, HRH1, HTR1A, HTR1B, HTR2A, HTR2C, HTR6 |
| Substance-Related Disorders | paroxetine | 40 | 15 (7.4) | 0.048 | CHRM2, CHRM5, CNR1, CYP2D6, HRH2, HTR2A, HTR6, MPO, OPRD1, OPRK1, OPRM1, SIGMAR1, SLC6A3, SLC6A4, TACR1 |
| Substance-Related Disorders | clozapine | 66 | 21 (12.1) | 0.049 | CHRM2, CHRM5, CYP2D6, DRD1, DRD2, DRD3, DRD4, HRH1, HRH2, HTR1A, HTR1B, HTR2A, HTR2C, HTR3A, HTR6, NR3C1, OPRD1, OPRK1, SIGMAR1, SLC6A4, SMAD3 |
| Substance-Related Disorders | citalopram | 22 | 10 (4.0) | 0.049 | CHRM2, COMT, DRD1, DRD3, HRH1, HRH2, HTR2A, HTR2C, SIGMAR1, SLC6A4 |
| Substance-Related Disorders | haloperidol | 76 | 23 (14.0) | 0.049 | ABCB1, BCHE, CHRM2, CHRM5, CXCL8, CYP2D6, DRD1, DRD2, DRD3, DRD4, ESR1, HRH1, HRH2, HTR1A, HTR2A, HTR2C, HTR6, NR3C1, OPRM1, SIGMAR1, SLC6A3, SLC6A4, TACR1 |

Pair level (shared target genes of a pair inside a disease set): 545 of 3420 pair-disease tests have p < 0.05 (about 171 expected), 77 have q < 0.05. Use it only to annotate final pairs with disease context.
Interpretation: the enrichment is carried by well-known aminergic and opioid genes (dopamine, serotonin, histamine, muscarinic and opioid receptors, SLC6A4), i.e. antidepressants, antipsychotics, psychedelics and methadone hit genes that the literature already links to substance use, depression and schizophrenia. This behaves like a positive control for the target profiles, not like evidence for a drug-drug interaction. Do not call it a discovery.
Biases to state: curated sets favour well-studied genes and well-studied drugs have well-studied targets; the same literature feeds CTD and ChEMBL/PubChem; CTD chemical genes were NOT used here because adding them is circular (cocaine: 41 of 56 genes in the Substance-Related set).
Contrast with the GEO expression layer (Section 7): none of the drug target sets overlaps significantly with genes that change in postmortem brain, so the curated link is about known disease genes, not about expression changes.

## 12. AOP-Wiki (attempted, not usable: coverage)

Motivation: the score cannot see 'pharmacodynamic overlap' interactions, where two compounds hit different receptors but converge on one organism-level outcome (opioid + benzodiazepine -> respiratory depression). An Adverse Outcome Pathway encodes exactly that missing link (molecular initiating event -> key events -> adverse outcome), so two compounds whose AOPs share a key event would show effect-level convergence without gene overlap. Checked with `experiment/21_aop_wiki.py` via the public AOP-Wiki JSON API (aopwiki.org, read 2026-12-14; 884 stressors, 598 AOPs indexed).

- Coverage: 11 of 49 compounds are registered as AOP-Wiki stressors (narcotic 0/7, pesticide 5/9, psychiatric 5/12, psychotropic 1/21). No narcotic is covered at all.
- Those compounds give 14 compound-AOP links over 11 distinct AOPs. Pairs in which BOTH compounds have an AOP: 55 of 1128 (4.9%). Of the 60 documented interacting pairs, 6 have both compounds covered (4 of them are piperonyl butoxide + pyrethroid, i.e. the weakest-sourced group).
- The only key events shared by more than one of our compounds belong to the SSRI AOPs (fluoxetine, fluvoxamine, sertraline), and they are shared through the molecular initiating event 'inhibition of the serotonin transporter (5-HTT/SERT)' - a shared *target*, which the gene-overlap score already finds. Those AOPs are ecotoxicological (mussel valve movement, spawning, population growth rate), not human neurology, so they add no human effect-level link.
- Decisive check: AOP-Wiki does contain the events 'Respiratory distress/arrest' (AOP 16 acetylcholinesterase inhibition; AOP 94 sodium channel inhibition) and 'N/A, sedation' (AOP 99 histamine H2 antagonism), but none of these AOPs runs through opioid or GABA-A receptors and none lists our compounds as stressors. The pathway needed to connect an opioid and a benzodiazepine at the effect level is simply not in the database.
- Conclusion for the report: AOP-Wiki was tried (it is the recommended resource for this kind of question) and is reported as a negative result. The blind spot measured in Section 6 (additive-sedation pairs, AUROC below chance) could not be repaired with it. Outputs kept: `data/aop_compound_coverage.csv`, `data/aop_stressor_matches.csv`, `data/aop_compound_aops.csv`, `data/aop_compound_events.csv`.

## 13. AOP-Wiki, second attempt: entering through the gene (experiment/22, 23)

Section 12 entered AOP-Wiki through its stressor lists and failed on coverage. This second attempt enters through the GENE instead, which does not require our compounds to be registered: a compound 'enters' a molecular initiating event (MIE) when one of its human target genes is the protein of that MIE; the AOP's key-event relationships are then walked downstream to get the compound's effect set. A pair whose compounds share NO target gene but whose effect sets intersect is exactly the class the pair score is blind to. Criteria fixed before results were seen.

- This recovers coverage: 41 of 49 compounds enter at least one AOP (vs 11 of 49 by the stressor route), with all four compound classes represented, over 94 AOPs.
- Gene mapping (`22_aop_mie_genes.py`): of 1,966 AOP-Wiki events, 1,169 are molecular or cellular; only 184 of them carry a Protein Ontology object that resolves to a human gene (148 distinct genes). 607 events have no event components at all and 357 have components but no protein object (e.g. event 1353 'Binding to voltage-gated sodium channel' carries only a GO process), and 30 protein terms had no human descendant in the Protein Ontology. These are ROW counts in `data/aop_mie_unmapped.csv` (994 rows over 990 events: an event with two protein terms gets a row per term, and a few events map through one term while another fails). Do not add them up and expect 1,169 - count events, not rows. Mapping used PR -> human descendant (PR:<UniProt accession>, label '... (human)') -> UniProt gene symbol; protein names were never guessed.

- Result: 431 pairs share a downstream event, but 425 of them enter through the SAME MIE, i.e. they share a target and the pair score already finds them. Only 6 pairs enter at genuinely different points, and 4 share no target gene at all - the blind-spot class. All 4 of those sit on AOPs whose taxonomic applicability names human. They did not survive verification (see below), so the final count of usable effect-level candidate pairs from AOP-Wiki is ZERO.

| pair | entry (compound -> MIE gene) | AOP | shared outcome | species |
|---|---|---|---|---|
| oxazepam + etofenprox | see `data/aop_compound_entry.csv` | 58 | KE Accumulation, Fatty acid; KE Increased, Triglyceride formation; KE Activation, SREBF1 ... | human, mouse, rat; human, mouse, rat ... |
| oxazepam + piperonyl butoxide | see `data/aop_compound_entry.csv` | 58 | KE Accumulation, Fatty acid; KE Increased, Triglyceride formation; KE Activation, SREBF1 ... | human, mouse, rat; human, mouse, rat ... |
| oxazepam + prallethrin | see `data/aop_compound_entry.csv` | 58 | KE Accumulation, Fatty acid; KE Increased, Triglyceride formation; KE Activation, SREBF1 ... | human, mouse, rat; human, mouse, rat ... |
| clozapine + etofenprox | see `data/aop_compound_entry.csv` | 58 | KE Accumulation, Fatty acid; KE Increased, Triglyceride formation; KE Activation, SREBF1 ... | human, mouse, rat; human, mouse, rat ... |

**All four candidates were checked against the source assays and the literature on 2026-12-14 and all four FAILED on the direction of effect. Do not present them as findings.** AOP 58 is 'NR1I3 (CAR) SUPPRESSION leading to hepatic steatosis', so entry requires a compound that switches CAR off. In PubChem the three pesticides are the opposite: etofenprox, piperonyl butoxide and prallethrin are Active in CAR AGONIST assays (TOX21_CAR_LUC_Agonist; prallethrin's 4.27 uM value comes from ATG_PBREM_CIS, the phenobarbital-responsive-enhancer readout of CAR ACTIVATION) and Inactive or Inconclusive in every CAR antagonist assay. Published work agrees: piperonyl butoxide needs CAR to produce liver hypertrophy in mice and raises Cyp2b10, i.e. it activates CAR. Oxazepam likewise enters through the PPAR arm only as a PPARG ANTAGONIST (Active in AID 743191/743199, Inactive in every PPARG agonist assay), while the AOP's PPAR arm requires more PPAR signalling, not less; its ~5.6 uM antagonist-mode activity is also the classic cytotoxicity artefact (Judson 2016), the very thing the 10 uM filter was meant to catch.
Why this happened, and why it belongs in the report: our profiles record only that a compound is 'active' at a gene, never whether it switches that gene's product ON or OFF, while an AOP's initiating event is defined by direction. This is the same agonist/antagonist problem already stated as a reason the effect layer is hard (morphine and naloxone both map to OPRM1). It is a limitation of the method, demonstrated here on a concrete case rather than asserted. Fixing it would need a direction-annotated activity source (e.g. ToxCast assay mode per call), which is future work.
Clozapine keeps a literature-supported link to hepatic steatosis (a rodent study reports SREBP-, PPAR- and LXR-controlled genes up and hepatic triglyceride accumulation within 48 h, which matches this AOP's downstream key events), but its PPARG record here is tier 2 (one assay, no potency) and its entry direction is unverified, so it is not a candidate pair either.
Equally important for the report: this route did NOT recover the sedation blind spot. No pair converges on respiratory depression or sedation. AOP-Wiki's 'Respiratory distress/arrest' sits only on acetylcholinesterase and sodium-channel pathways and its 'sedation' event only on a zebrafish histamine-H2 pathway, so the opioid + benzodiazepine gap stays open.
Caveats to state: entry genes are dominated by promiscuous targets (SLC6A4 20 compounds, ADRA1A, HTR2C, KCNH2), which is why 425 of 431 pairs are trivial; only 23 of the 71 AOPs behind any candidate name human in their taxonomic applicability, the rest being fish, molluscs or insects (`data/aop_candidate_species.csv`); and a shared downstream event means 'two routes to the same outcome', not a demonstrated interaction. A variant adding CTD chemical-gene rows is in `data/aop_convergence_pairs_withctd.csv` and is reported separately, never merged.


---

END OF PART 5 OF 10. This part may stop in the middle of a file or a table; that is how it
was split, not damage. Continue with part 6 of 10.