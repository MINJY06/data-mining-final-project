# Compound Interaction Candidates from Public Databases: A Cross-Database Mining Report

## Abstract

**Question:** Which compounds among controlled narcotics, psychotropics, psychiatric drugs, and pesticides may interact - strengthening or weakening each other's effects - judged from public databases? **Data sources:** Twelve public sources were used (INCB, WHO ATC, PubChem, NCBI Gene, ChEMBL, STRING, ClinPGx, CTD, GEO, PubMed, FDA/DailyMed labels, WHO documents); two additional sources (openFDA FAERS, AOP-Wiki) were queried but rejected as negative results. **Method:** Target genes, pathways, and enzyme relations were extracted per compound; pairs were scored by weighted Jaccard overlap with IDF down-weighting, a hypergeometric test with BH-FDR correction, and a separate pharmacological-class layer. **Final pairs:** Six computational hypotheses were frozen by four stated rules (robust, cross-class, evidence from >= 2 databases, direction known). **Caveat:** Results are candidate hypotheses derived from public data; they do not establish clinical effects and must not be used for medical decisions.

## Introduction

Interactions between psychoactive and controlled compounds and neurotoxic or psychiatric adverse effects matter because combined exposure - whether intentional (co-prescription) or accidental (polydrug use) - can change the effect of each drug. The question here is more specific: can publicly available molecular, pharmacological, and disease data point to *which* pairs of such compounds may interact, and in which direction (stronger or weaker), before any clinical study of the combination exists? The scope is public data only, and every output is a computational hypothesis - not a validated interaction, not a therapeutic recommendation, and not guidance for poisoning response. The project does not address dosage, acquisition, or use.

## Data sources

Twelve distinct public sources were actually used in the analysis. Two further sources (openFDA FAERS, AOP-Wiki) were queried but rejected and are reported as negative results in Section 6.

**Compound list.** The starting point was the INCB Yellow and Green Lists of internationally controlled narcotic drugs (1961 Convention) and psychotropic substances (1971 Convention), matched to PubChem CIDs. The INCB lists are not identical to national legal lists or to all clinically used psychiatric drugs; unmatched or ambiguous PubChem links were excluded rather than guessed. Two additional pools were added: WHO ATC classification groups N05A (antipsychotics) and N06A (antidepressants) for a psychiatric-drug pool, and a course pesticide list. From 320 INCB compounds with a confirmed CID, the rule-based funnel selected 28 (Figure 1); the psychiatric arm contributed 12 and the pesticide arm 9, giving 49 compounds in total (21 psychotropic, 12 psychiatric, 9 pesticide, 7 narcotic). The selection rule was: enough data (max(ChEMBL human targets, PubChem genes) >= 10 and min >= 5), then structure diversity (Morgan fingerprint r=2, 2048 bits, Tanimoto, average linkage, cut 0.7 for INCB, 0.8 for psychiatric, at most 2 per group ranked by data availability). Psychiatric drugs were cut at 0.8 with one per group, top 12. Pesticides required PubChem genes >= 10 because ChEMBL has almost no pesticide data. Every threshold (10, 5, 0.7, 0.8, cap 2) is the authors' choice, not taken from the literature.

**Target genes and evidence tiers.** For each compound, human target genes were collected from ChEMBL (pChEMBL >= 5, tier 1) and from PubChem BioAssay. PubChem BioAssay active outcomes with potency <= 10 uM were tier 1; active without a potency value were tier 2; potency above 10 uM was dropped as a cytotoxic-burst control (Judson et al. 2016). The potency filter also removed generic hub genes (genes present in >= 20 of the 48 compounds fell from 11 to 1 as a descriptive count; the pipeline's hub definition is presence in >= 25% of compounds). Evidence tiers were: 1 = experimental or expert-curated (weight 1.0); 2 = literature text-mining-derived (weight 0.6); 3 = predicted or neighbour expansion (weight 0.3). PubChem BioAssay includes ChEMBL records, so agreement between the two is not independent confirmation.

**Pathways.** STRING enrichment of each compound's human gene set against KEGG, Reactome, and WikiPathways (FDR <= 0.05, >= 2 genes, tier 2) produced 2503 pathway rows for 42 compounds.

**Additional layers.** Enzyme/metabolism relations and individual differences came from ClinPGx (formerly PharmGKB): 92 enzyme rows for 31 compounds and 495 ClinPGx PGx records for 23 compounds. CTD (Comparative Toxicogenomics Database) curated chemical-gene interactions were downloaded manually by the user under non-commercial terms (the automated batch query is protected by a bot check that was not bypassed); 732 compound-gene rows for 44 compounds entered the score as tier 2, with expression-only rows set aside. Disease gene sets came from three GEO bulk RNA-seq series (opioid use disorder, schizophrenia, major depressive disorder) and from five CTD disease pages. GEO differential expression used PyDESeq2 per dataset with |log2FC| >= 1 and FDR <= 0.05. NCBI Gene was used to determine the species of each PubChem gene ID; human is the primary analysis, mouse and rat genes were collapsed to human symbols for eligibility only.

Table 1 lists the extracted record counts.

Table 1. Database x entity-type counts and number of compounds covered.

| Database | gene | pathway | total | compounds |
|---|---|---|---|---|
| ChEMBL | 531 | 0 | 531 | 39 |
| PubChem BioAssay | 1419 | 0 | 1419 | 48 |
| STRING enrichment | 0 | 2503 | 2503 | 42 |

![Fig. 1. Flow chart of the rule-based selection of 49 compounds from three pools (INCB controlled substances, WHO ATC N05A/N06A psychiatric drugs, a pesticide list). Each step is a data-availability or structure-diversity filter; no compound was picked by hand.](figures/fig1_selection_funnel.png)

*Figure 1 shows the rule-based funnel: 320 INCB compounds shrink to 28 because most have too little bioactivity data; keeping at most two per structure family stops one chemical family from dominating.*

![Fig. S1. Records extracted per database and entity type (1950 gene rows from ChEMBL and PubChem BioAssay, 2503 pathway rows from STRING enrichment).](figures/figS1_data_coverage.png)

## Linking method

**Identifier mapping.** Compounds are identified by INCB IDS code (when available) and PubChem CID; compounds with a `cid_status` other than `confirmed` were excluded. Genes are compared by upper-cased official symbol. Entities from other species were compared by symbol only and flagged in `species`; this is an approximation and a stated limitation. The primary analysis uses human genes only; a `--species hmr` option adds mouse and rat genes collapsed to human symbols as a sensitivity analysis.

**Score formula.** For each pair of compounds A and B and each level L in {target (gene/protein), pathway}:

```
w_X(e) = evidence_weight(tier) * IDF(e),   IDF(e) = ln(N / df(e)) / ln(N)
wJaccard_L(A,B) = sum_e min(w_A(e), w_B(e)) / sum_e max(w_A(e), w_B(e))
```

where N is the number of scored compounds and df(e) is the number of compounds containing entity e. IDF weighting is borrowed from information retrieval (Sparck Jones 1972); its use for chemical-gene overlap is an adaptation with no peer-reviewed validation, so a hub-excluded run (entities present in >= 25% of compounds removed) is always reported next to it. A pair is *robust* if it is in the top 100 of both runs.

The hypergeometric tail probability p = P(overlap >= observed) (equivalent to Fisher's exact test; Rivals et al. 2007) is computed per level and corrected over all pairs with the Benjamini-Hochberg procedure (Benjamini and Hochberg 1995). The gene universe is the union of observed genes (about 400, pharmacologically biased), so p-values are optimistic; ranks are the primary output.

The pair score is:

```
score = 0.4 * wJaccard_target + 0.3 * wJaccard_pathway + 0.3 * M
```

where M (mechanism term) = 1.0 if one compound inhibits an enzyme that the other is a substrate of, 0.5 if both are substrates of one enzyme, else 0. Enzyme data come from ClinPGx `substrate_of` (CPIC/DPWG guideline, drug-label annotation, or clinical annotation level 1A-2B = tier 1; level 3 of type Metabolism/PK or Dosage = tier 2; level 4 and pseudogenes ignored) and `inhibits` from tier-1 activity on the five CYP-panel isoforms (CYP1A2, 2C9, 2C19, 2D6, 3A4). Because enzyme data are incomplete (illicit compounds and pesticides are mostly absent), a missing mechanism never lowers a pair. The combination rule is: score_base = 0.571 x target + 0.429 x pathway (the 0.4:0.3 weights renormalised over the two layers that exist for every pair); if M > 0 then score = 0.7 x score_base + 0.3 x M, otherwise score = score_base. `score_noenzyme` (= score_base) is kept as an independent validation score because the enzyme data and the answer key are both label-based (circular). Weights are a modelling choice, not fitted. The score ranks candidates; it does not estimate effect size or direction.

**Direction of effect.** `profiles.csv` records only that a compound is active at a gene, never whether it switches that gene's product on or off. Direction was therefore looked up only for the shared genes of the top 12 cross-class robust pairs. Sources, strongest first: (0) hand-curated rows in `data/direction_curated.csv`, each carrying a verbatim quote from a document in hand (FDA labels and one PubMed abstract); (1) ChEMBL curated `mechanism` (queried off both the molecule and its parent); (2) PubChem assay mode (agonist-, antagonist- or releaser-named assay in which the compound is Active). Unresolved is reported as unknown; nothing was inferred from drug class. The layer has three categories, not two: activates / blocks / releases. The third exists because MDMA and the amphetamines are carried by a monoamine transporter and reverse it, so a blocker of that transporter stops them instead of adding to them. How two directions combine is stated in the script: activates+activates, blocks+blocks, releases+releases = same; activates+blocks and blocks+releases = opposite; activates+releases is unresolved. Annotated only for the top 12 robust cross-class pairs; coverage is low (22 of 147 resolved) and that is itself a result: ChEMBL holds no curated mechanism row for LSD, psilocin, phencyclidine, or mianserin.

## Results

### 5.1 Overview: top cross-class pairs

Figure 2 shows the 12 strongest candidate pairs between different compound classes (of 40 that stay in the top 100 with and without hub genes), with the number of shared genes and pathways and example shared genes.

![Fig. 2. The 12 strongest candidate pairs between different compound classes (of 40 that stay in the top 100 with and without hub genes), with the number of shared genes and pathways and example shared genes. Candidates, not confirmed interactions.](figures/fig2_top_pairs.png)

*Figure 2 shows that the top pairs are explained by recognisable shared targets: NMDA-receptor genes (GRIN*) for levorphanol + phencyclidine; monoamine transporters SLC6A2/3/4 for cocaine + mazindol; serotonin, dopamine, and adrenergic receptors for LSD or DMT + mianserin. Some pairs rest on a few unusual genes (e.g. carbonic anhydrases for amphetamine + sulpiride) and should be treated with more caution; each needs a literature check before being called a final pair. The full 46 x 46 overview is in Figure S2.*

![Fig. S2. Interaction-potential score for all 1128 pairs of 48 compounds, grouped by class; red boxes mark the 8 strongest robust cross-class pairs.](figures/figS2_pair_heatmap.png)

*Figure S2 shows bright blocks on the diagonal: same-class pairs score high trivially (similar drugs hit similar targets) and are expected.*

Of 1128 scored pairs, 325 had target-overlap FDR < 0.05 (all genes) and 77 with hub genes removed; 82 were robust (top 100 in both runs). The strongest robust cross-class pairs (different arms) include levorphanol + phencyclidine (score 0.686, 8 shared targets, 49 shared pathways), LSD + mianserin (0.526, 16, 36), LSD + aripiprazole (0.499, 23, 39), psilocin + mianserin (0.477, 14, 34), mdma + sertraline (0.470, 18, 35), and cocaine + mazindol (0.450, 4, 9). These are candidates, not confirmed interactions.

### 5.2 Final pairs

The final pairs were frozen by four rules applied in order: (1) *robust* - top 100 in both the all-gene and no-hub ranking; (2) *cross-class* - the two compounds come from different arms; (3) *evidence* - score >= 0.1 and shared entities from at least 2 databases; (4) *direction known* - at least one shared target gene whose direction of effect is established for both compounds. Funnel: 1128 pairs -> 82 robust -> 40 cross-class -> 40 evidence -> 9 direction known -> frozen top 6. Direction was annotated only for the top 12 pairs surviving rules 1-3, so rule 4 selects from within those 12; it is a ranking cut-off, not a hand-picked list.

Table 2 lists the six final pairs. Most shared genes have no direction (the 'unknown' column and the grey part of every bar in Figure 3). Bar length is not evidence of potentiation; only the colours say whether a pair is expected to become stronger or weaker.

Table 2. Final compound pairs. All rows are computational hypotheses, not validated interactions. 'same dir.' / 'opposite' / 'unknown' count the shared target genes whose direction of effect could be established for both compounds; 'unknown' is the dominant category and is the main limitation of this analysis. 'shared pharm. class' is a triviality check: the pairs were required to come from different source arms, but an arm is an administrative label, so a pair that also shares a MeSH pharmacological class is less cross-mechanism than its arms suggest.

| rank | pair | classes | score | shared targets | shared pathways | DBs | same dir. | opposite | unknown | direction verdict | shared pharm. class | literature |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | levorphanol + phencyclidine | narcotic / psychotropic | 0.69 | 8 | 49 | 5 | 3 | 0 | 5 | potentiation (hypothesis) | - | supports |
| 2 | LSD (lysergide) + mianserin | psychotropic / psychiatric | 0.53 | 16 | 36 | 7 | 0 | 1 | 15 | attenuation (hypothesis) | Serotonin Antagonists | supports |
| 3 | LSD (lysergide) + aripiprazole | psychotropic / psychiatric | 0.50 | 23 | 39 | 7 | 0 | 1 | 22 | attenuation (hypothesis) | - | supports |
| 4 | psilocin + mianserin | psychotropic / psychiatric | 0.48 | 14 | 34 | 7 | 1 | 4 | 9 | mixed (some targets add, some cancel) | - | supports |
| 5 | mdma + sertraline | psychotropic / psychiatric | 0.47 | 18 | 35 | 7 | 0 | 3 | 15 | attenuation (hypothesis) | - | supports |
| 6 | cocaine + mazindol | narcotic / psychotropic | 0.45 | 4 | 9 | 6 | 3 | 0 | 1 | potentiation (hypothesis) | Dopamine Uptake Inhibitors | none |

![Fig. 3. Evidence behind each final pair. The left panel splits the shared target genes by direction of effect: blue = both compounds activate or both block the gene product (effects may add), orange = one activates and the other blocks (effects may cancel), grey = the direction could not be established for at least one of the two. The right panel counts shared pathways, for which no direction is available.](figures/fig3_evidence_breakdown.png)

*Figure 3 shows that grey dominates every bar, so for most shared genes the direction of effect is unknown - this is the main limitation of the analysis and must be stated, not hidden. Where the colours are readable they split the final pairs into potentiation candidates (levorphanol + phencyclidine, cocaine + mazindol), attenuation candidates (LSD + mianserin, LSD + aripiprazole, mdma + sertraline), and mixed ones (psilocin + mianserin). Bars whose row carries a caveat are marked in orange.*

### 5.3 One paragraph per final pair

**Levorphanol + phencyclidine** (rank 1, score 0.69, potentiation hypothesis, literature supports). Both compounds act at the NMDA receptor and the direction layer finds both blocking it (GRIN1, GRIN2A, GRIN2B). Levorphanol was shown to block NMDA-receptor-mediated neurotoxicity in cultured mouse cortical neurons; phencyclidine is a canonical NMDA channel blocker. No study of the two given together was located, and the levorphanol evidence is mouse neurons in vitro, not humans. The direction calls rest on PubChem assay mode with as little as one active call per gene, so this is the thinnest evidence of the six pairs. [PMID 3039122]. Shared pharm. class: none. Five of eight shared target genes have unknown direction.

**LSD (lysergide) + mianserin** (rank 2, score 0.53, attenuation hypothesis, literature supports). A 5-HT2A antagonist blunts LSD in humans: ketanserin 40 mg before 200 ug LSD prevented the acute response; ketanserin 40 mg given 1 h after 100 ug LSD cut the duration of subjective effects from 8.5 h to 3.5 h without changing LSD pharmacokinetics (pharmacodynamic antagonism). Mianserin is a 5-HT2A antagonist but was not the drug tested. [PMID 33059356; PMID 36342343]. Caveat: both compounds are classified as Serotonin Antagonists in MeSH, but the direction layer finds attenuation, so the shared label does not mean a shared mechanism here; MeSH class labels are coarse and a compound can carry both agonist and antagonist labels. Fifteen of 16 shared target genes have unknown direction. Mechanism note: LSD inhibits CYP2D6, which metabolises mianserin (hypothesis: higher exposure to mianserin).

**LSD (lysergide) + aripiprazole** (rank 3, score 0.50, attenuation hypothesis, literature supports). Same ketanserin evidence as above. Aripiprazole is a 5-HT2A antagonist / partial agonist but was not the drug tested. [PMID 33059356; PMID 36342343]. Twenty-two of 23 shared target genes have unknown direction. Mechanism note: LSD inhibits CYP2D6, which metabolises aripiprazole (hypothesis: higher exposure to aripiprazole).

**Psilocin + mianserin** (rank 4, score 0.48, mixed verdict, literature supports). Ketanserin evidence is for LSD rather than psilocin; both act as 5-HT2A agonists so the antagonism is expected at the receptor level but was not tested for this pair. [PMID 33059356; PMID 36342343]. One shared gene pushes the same way, four opposite, nine unknown. Mechanism note: psilocin inhibits CYP2D6, which metabolises mianserin (hypothesis: higher exposure to mianserin).

**Mdma + sertraline** (rank 5, score 0.47, attenuation hypothesis, literature supports). SSRI pretreatment reduces MDMA effects: citalopram 40 mg iv before 1.5 mg/kg MDMA attenuated most psychological effects and all cardiovascular/vegetative effects except body temperature; paroxetine 20 mg/day for 3 days before 100 mg MDMA markedly decreased physiological and subjective effects despite ~30% higher MDMA plasma levels. MDMA is a transporter substrate/releaser, so blocking SLC6A4 blocks MDMA rather than adding to it. This row read 'contradicts' until the direction layer gained a third category (activates / blocks / releases); with the binary label the verdict was 'potentiation', the opposite of the human data. It now reads 'attenuation' and agrees with these studies. [PMID 10731626; PMID 11106307; PMID 17890444]. Caveat: SUBSTRATE/RELEASER PAIR - MDMA is carried by the transporter and reverses it rather than blocking it, so a blocker of that transporter stops it instead of adding to it. The direction layer now has a third category and gets this right; under the earlier binary activates/blocks label the verdict was the opposite of the human data. Where a gene here is resolved only by PubChem assay mode, the same mislabelling can still occur. Fifteen of 18 shared target genes have unknown direction. Mechanism notes: mdma and sertraline are both substrates of CYP2B6 (possible competition); sertraline inhibits CYP2C19, which metabolises mdma (hypothesis: higher exposure to mdma); mdma and sertraline are both substrates of CYP2C19 (possible competition); mdma inhibits CYP2D6, which metabolises sertraline (hypothesis: higher exposure to sertraline).

**Cocaine + mazindol** (rank 6, score 0.45, potentiation hypothesis, no literature). No human interaction study was located for this pair; both are monoamine reuptake inhibitors (blockers), so addition is a mechanistic hypothesis only. Both compounds are classified as Dopamine Uptake Inhibitors, and the direction layer agrees they act the same way, so this pair is far less cross-mechanism than the differing source arms suggest - treat it as near-trivial. Caveat: every shared target gene is a hub gene: the no-hub run finds zero shared targets for this pair, so its place in the robust set rests on the pathway term alone; the pathway overlap is degenerate: the narrower compound has only 9 pathways and all of them are shared, so a Jaccard of 1.0 carries no information. One of four shared target genes has unknown direction. This is the only final pair with no literature at all.

### 5.4 Validation against documented interactions

The reference list (`data/known_interactions.csv`) contains 60 pairs (46 pharmacodynamic, 14 metabolic). Sources were searched and graded in three steps: a PubMed search for a paper naming both drugs, a hand review whose verdicts are stored and applied by script, and finally reading the cited documents themselves. Final grades (2026-12-14): verified 13, class-level 40, secondary-only 7, not-found 0. The honest result of that search is itself a limitation: for the additive-sedation pairs no pair-specific primary study was found, so that part of the answer key is class-level by nature, and the PD AUROC is measured against regulatory class labels rather than against pair-specific evidence.

Figure 4 shows the answer-key test: where each documented pair ranks among all 1128 pairs. Using the score without the enzyme layer (an independent test), pairs whose drugs share targets or enzymes rank high (serotonergic, MAOI and QT pairs: AUROC 0.76; metabolic pairs with official sources and no piperonyl butoxide: AUROC 0.80, n=7), while additive-sedation pairs (opioid or barbiturate + benzodiazepine) rank at or below chance (AUROC 0.41). Adding the enzyme layer (drug-label-based, so partly circular with the answer key) raises these to 0.92 and 0.86. The metabolic result in the full list is helped by the 7 piperonyl-butoxide pairs, which have the weakest sources; without them PK has only 7 pairs and the estimate is unstable.

![Fig. 4. Answer-key test. Each dot is a documented interacting pair (60 pairs; filled dot = official source found, hollow = weak or no source); its position is where our score ranks it among all 1128 pairs (100% = highest). Blue = metabolic, orange = pharmacodynamic.](figures/fig4_validation_ranks.png)

*Figure 4 shows that using the score without the enzyme layer, pairs that share targets or enzymes rank high (serotonergic, MAOI, QT: AUROC 0.76; metabolic with official sources and no piperonyl butoxide: AUROC 0.80, n=7), while additive-sedation pairs rank at or below chance (AUROC 0.41) because the two drugs act on different receptors. Adding the enzyme layer (partly circular) raises these to 0.92 and 0.86. The score finds shared-target and metabolic overlap, not every interaction; the sedation result is a built-in blind spot.*

That blind spot - additive-sedation pairs invisible to the gene-overlap score - was repaired outside the score by a pharmacological class layer (Section 16 of the fact sheet, reported separately and never merged into the pair score). MeSH pharmacological classes were pulled from PubChem for every compound (43/49 compounds, 123 class rows). Two variants were computed: IDF-weighted class overlap (fails on the blind spot, AUROC 0.55) and a pre-specified CNS-depressant rule (both compounds carry a class from a fixed list). The pre-specified rule reaches AUROC **0.98** on the 28 sedation pairs, against **0.37** for the main score on the same pairs, and flags all 28. Three things must be stated: (1) it is partly circular, by construction - the sedation pairs are in the answer key because a regulator issued a class-level warning, and the rule asks whether both drugs belong to depressant classes; (2) it is specific, not a blanket - it flags 66 of 1128 pairs (5.9%) and is chance-level everywhere else (PD-except-sedation AUROC 0.48, PK 0.48); (3) the rule's own pre-specified class list has a flaw that was left visible: "Anti-Anxiety Agents" is an indication class and pulls fluvoxamine in; a post-hoc variant without it flags 55 pairs and still catches 28/28.

Beyond the answer key, the rule flags 38 further pairs, split into three groups: 21 trivial (same arm), 11 false positives (all fluvoxamine, all via the flawed class), and 6 reportable (opioid + phenobarbital) - of which 3 share no gene at all and score 0.00. These 6 are used here as the concrete face of the blind spot, never as final pairs: for example, three opioid + phenobarbital pairs share no target gene and score 0.00, exactly the class the pair score cannot see. Group A (21 trivial same-arm pairs) need one sentence: they are expected and uninformative. Group C (11 fluvoxamine false positives) are our own false positives, not candidates. The class data were also turned back on the final pairs as a triviality check (`shared_pharm_classes`, `class_caveat` in Table 2); every non-empty caveat appears above in Section 5.3.

### 5.5 Neuro/psychiatric link and individual variability

**Disease gene sets (GEO).** Three GEO bulk RNA-seq case-control series were analysed separately with PyDESeq2 (covariates in `experiment/15_geo_deg.py`); a gene is a disease gene if |log2FC| >= 1 and FDR <= 0.05. Opioid use disorder (GSE174409, nucleus accumbens) yielded 272 genes at FDR <= 0.05 and |log2FC| >= 1; the DLPFC region yielded 170; major depressive disorder (GSE101521, BA9) yielded 29; schizophrenia (GSE87194, DLPFC) yielded 0 at FDR <= 0.05 (26 at FDR <= 0.1, so do not describe schizophrenia-related overlap). No dataset is a toxicant- or drug-exposure experiment: opioid use disorder samples reflect drug exposure, comorbidity, and medication together.

Pair-level overlap (hypergeometric, 3584 pair x context tests): 55 tests had p < 0.05 (about 179 expected by chance, no correction). Pair tests are not independent (the same one or two genes recur), so these p-values must not be presented as evidence. Compound-level (BH within context): 0 of 192 compound x context tests had q < 0.05. The smallest raw p-values were for aripiprazole in OUD nucleus accumbens (p = 0.004, q = 0.21; genes ADRA2A, C1R, HTR1A, IL6, THBS1, TNFRSF10C), mescaline (p = 0.017, q = 0.40), and fluoxetine (p = 0.056, q = 0.70). The disease layer is descriptive only: individual genes (ADRA2A, HTR1A in opioid use disorder nucleus accumbens; CCL2, SELE, CXCL8, THBD, PLAUR in depression or OUD DLPFC) can be named as shared target-disease links, but no compound or pair shows enrichment that survives multiple-testing correction. The report must not claim a neuropsychiatric link for the final pairs beyond naming these genes.

**CTD curated disease gene sets.** Five CTD disease pages (downloaded manually by the user; direct evidence only): Opioid-Related Disorders (21 direct disease genes, 4 in the universe), Substance-Related Disorders (413, 55), Major Depressive Disorder (25, 4), Schizophrenia (174, 26), Neurotoxicity Syndromes (134, 17). Main result: 11 of 230 compound-disease tests had BH q < 0.05 (about 12 p < 0.05 expected by chance; 54 observed). The significant compounds - fluoxetine, mianserin, methadone, paroxetine, LSD, clozapine, citalopram, haloperidol - are driven by well-known aminergic and opioid genes (dopamine, serotonin, histamine, muscarinic and opioid receptors, SLC6A4), i.e. antidepressants, antipsychotics, psychedelics, and methadone hit genes that the literature already links to substance use, depression, and schizophrenia. This behaves like a positive control for the target profiles, not like evidence for a drug-drug interaction. Do not call it a discovery. Bias to state: curated sets favour well-studied genes, and well-studied drugs have well-studied targets; the same literature feeds CTD and ChEMBL/PubChem.

**Individual differences (ClinPGx, Figure 5).** Twenty-three compounds have ClinPGx evidence (495 records: clinical annotations, CPIC/DPWG guidelines, drug-label annotations). CYP2D6 is the dominant gene (guidelines for most antipsychotics, SSRIs, and codeine). Because many of the top enzyme-mechanism pairs involve a CYP2D6 inhibitor and a CYP2D6 substrate, a person's genotype (poor vs ultrarapid metaboliser) and phenoconversion by the inhibitor could make the same pair more or less hazardous. This is a hypothesis about individual differences; no doses or clinical advice.

![Fig. 5. Individual differences. Dark cells mark genes for which a CPIC/DPWG dosing guideline or a drug-label annotation exists; lighter cells are ClinPGx clinical annotations of high, moderate or low evidence. 23 compounds have ClinPGx evidence.](figures/fig5_pgx_matrix.png)

*Figure 5 shows that CYP2D6 is the dominant gene. Because many top enzyme-mechanism pairs involve a CYP2D6 inhibitor and a CYP2D6 substrate, a person's genotype and phenoconversion by the inhibitor could make the same pair more or less hazardous. Illicit substances are mostly absent, which is a data gap, not evidence of no variation. This is a hypothesis, not clinical advice. Full list in Table PGx.*

Table PGx. Compounds with a CPIC/DPWG guideline or drug-label annotation and the genes involved (strongest evidence per compound-gene pair).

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

## Limitations and counter-evidence

**Species mixing.** Genes from mouse and rat were collapsed to human symbols for eligibility; the primary analysis uses human genes only. Symbol-only matching across species is an approximation.

**ID-mapping ambiguity.** Compounds with a PubChem CID status other than `confirmed` were excluded rather than guessed (INCB list caveats: list rows are not unique compounds; INCB lists differ from national legal lists and from all clinically used psychiatric drugs).

**Absence of experimental validation.** All results are computational hypotheses from public databases. They do not establish clinical effects.

**DB coverage bias.** CTD curation depends on how much each chemical has been studied, so well-studied compounds (cocaine, clozapine, deltamethrin) get more genes than rarely studied ones. ChEMBL holds no curated mechanism row for LSD, psilocin, phencyclidine, or mianserin; mianserin is an approved phase-4 drug. The enzyme layer's 'inhibits' is inferred from assay activity (binding could be non-inhibitory). Pesticide substrates are unknown (they are metabolised by CYPs and esterases not covered by ClinPGx), so piperonyl butoxide + pyrethroid has mechanism 0 even though it is a documented synergist.

**Author-chosen thresholds.** Every threshold (gene count 10/5, structure-cut 0.7/0.8, potency 10 uM, FDR 0.05, evidence weights 1.0/0.6/0.3, score weights 0.4/0.3/0.3) is the authors' choice, not taken from the literature. The selection rule itself (availability + diversity) is reproducible but the thresholds are not literature-based.

**Unverified reference list.** Sources for the 60-pair answer key were searched and graded, but the full texts of the PubMed-only references were not read (abstract level). Two stored URLs were dead (the 2016 FDA Drug Safety Communication, HTTP 404, marked ARCHIVED; the FDA CYP2D6 page, HTTP 404); live replacements are in the document table and are cited with access date 2026-12-14. Three QT pairs (haloperidol + chlorpromazine, haloperidol + citalopram, chlorpromazine + citalopram) cite the methadone label, which names neither drug; their claim rests on each drug's own labelling, which was not read. The methadone label documents QT prolongation for methadone alone, never an additive effect, so all six QT pairs are class-level reasoning. Scope caveat: the FDA 2016 opioid + benzodiazepine action covers US-marketed products, but dextropropoxyphene was withdrawn in the US and nordazepam is not US-marketed, so two compounds fall outside the document cited for their pairs. The WHO piperonyl-butoxide document (8 June 2021) never writes 'cytochrome P450'; it says 'oxidative and esterase-based metabolism' and is about insecticidal action plus human exposure to treated nets, so the 'CYP inhibition' wording is an interpretation, and these 7 pairs stay secondary-only.

**Pharmacodynamic pairs not detected.** The score asks only 'do these two compounds act on the same gene?'. An opioid and a benzodiazepine share no gene, so additive respiratory depression is invisible to it (sedation pairs AUROC 0.37 with the main score, 0.41 with the independent score). Only a human-curated pharmacological class layer reaches AUROC 0.98 on those same pairs, and that layer is partly circular (the answer key is class-level by nature for sedation) and specific to one blind spot. It is reported separately and never merged into the pair score.

**Layers not used.** openFDA FAERS was tested but not used: only 22 of 49 compounds have a FAERS name; AE-term similarity AUROC was chance-level for PD pairs (0.53) and strongly correlated with co-reporting (Spearman 0.69). AOP-Wiki was queried twice and both routes failed: the stressor route covered only 11 of 49 compounds (narcotic 0/7) and was rejected on coverage; the gene route lifted coverage to 41/49 but produced 4 candidate pairs (oxazepam + etofenprox, oxazepam + piperonyl butoxide, oxazepam + prallethrin, clozapine + etofenprox, all on AOP 58 liver steatosis), all of which were REJECTED on direction of effect because the compounds act in the opposite direction to what the AOP requires (the pesticides are CAR AGONISTS, not suppressors; oxazepam enters only as a PPARG antagonist at cytotoxic-prone concentrations). AOP-Wiki contributes no pair, and neither route fixes the additive-sedation blind spot. Root cause: profiles record only that a compound is 'active' at a gene, never whether it switches that gene's product ON or OFF, while an AOP's initiating event is defined by direction. Fixing it would need a direction-annotated activity source (e.g. ToxCast assay mode per call).

**Negative results.** The pathway layer (STRING enrichment) yielded shared pathways that are generic CNS terms (neuroactive ligand-receptor interaction, serotonergic synapse) and did not improve pharmacodynamic pairs. The GEO disease-gene overlap was a null result at the pair level (no compound reached significance after correction). Cheng, Kovacs, and Barabasi (2019, Nat Commun 10:1197) report that shared targets do not predict therapeutic drug combinations; the score is a hypothesis-prioritisation tool, not a validated predictor.

**Counter-evidence.** Cheng F, Kovacs IA, Barabasi AL. Network-based prediction of drug combinations. Nat Commun 2019;10:1197.

**Mandatory disclaimer.** These results are computational hypotheses derived from public databases. They do not establish clinical effects, are not validated antidotes or therapies, and must not be used for medical decisions or for responding to poisoning.

## Conclusion

Six computational hypotheses were frozen by four stated rules from twelve public databases: levorphanol + phencyclidine and cocaine + mazindol as potentiation candidates; LSD (lysergide) + mianserin, LSD (lysergide) + aripiprazole, and mdma + sertraline as attenuation candidates; and psilocin + mianserin as mixed. They are worth follow-up because each is supported by at least class-level literature and by a plausible shared mechanism (NMDA blockade, 5-HT2A antagonism, transporter substrate/releaser blocked by an SSRI, monoamine reuptake inhibition). They would be falsified by a human interaction study showing no effect, by direction annotations that reverse the verdict for a majority of shared genes, or by evidence that the shared targets are generic hubs with no pair-specific meaning. The cocaine + mazindol pair in particular carries three stated weaknesses (same mechanism class, robustness resting on a vacuous pathway Jaccard, and no literature) and should be treated as near-trivial.

## References

1. Rivals I, Personnaz L, Taing L, Potier MC. Enrichment or depletion of a GO category within a class of genes: which test? Bioinformatics 2007;23(4):401-407.
2. Benjamini Y, Hochberg Y. Controlling the false discovery rate. J R Stat Soc B 1995;57(1):289-300.
3. Judson RS, et al. Analysis of the effects of cell stress and cytotoxicity on in vitro assay activity across a diverse chemical and assay space. Toxicol Sci 2016;152(2):323-339.
4. Cheng F, Kovacs IA, Barabasi AL. Network-based prediction of drug combinations. Nat Commun 2019;10:1197.
5. Sparck Jones K. A statistical interpretation of term specificity and its application in retrieval. J Documentation 1972;28(1):11-21.

Database citations (retrieval dates from `data/provenance_log.csv`):

- PubChem (NIH/NLM), PUG REST and PUG-View, accessed 2026-12-14.
- ChEMBL (EMBL-EBI), accessed 2026-12-14.
- STRING (EMBL-EBI), enrichment against KEGG, Reactome, WikiPathways, accessed 2026-12-14.
- NCBI Gene, accessed 2026-12-14.
- ClinPGx (formerly PharmGKB), accessed 2026-12-14.
- CTD (Comparative Toxicogenomics Database, https:// CTD), Batch Query downloaded manually by the user under non-commercial terms, accessed 2026-12-14.
- GEO (NCBI), GSE174409, GSE87194, GSE101521, accessed with the user's permission.
- PubMed / NCBI E-utilities, accessed 2026-12-14.
- INCB Yellow and Green Lists of internationally controlled substances.
- WHO ATC classification, N05A and N06A.
- FDA/DailyMed labels (accessible via the FDA and DailyMed websites, accessed 2026-12-14).
- WHO documents (piperonyl butoxide, 8 June 2021; accessed 2026-12-14).

Literature cited in the pair notes:

- PMID 3039122 (levorphanol NMDA antagonist activity, mouse cortical neurons).
- PMID 33059356 (ketanserin before LSD, human study).
- PMID 36342343 (ketanserin after LSD, human study).
- PMID 10731626 (citalopram before MDMA, human study).
- PMID 11106307 (paroxetine before MDMA, human study).
- PMID 17890444 (SSRI + MDMA, human study).
- PMID 17047932 (Tancer and Johanson 2007, fluoxetine + MDMA, human study).
