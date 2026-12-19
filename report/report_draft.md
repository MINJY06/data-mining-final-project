# Compound Interaction Candidates from Public Databases: A Cross-Database Mining Report

## Abstract

**Question:** Which compounds among controlled narcotics, psychotropics, psychiatric drugs, and pesticides may interact - strengthening or weakening each other's effects - judged from public databases? **Data sources:** Twelve public sources were used (INCB, WHO ATC, PubChem, NCBI Gene, ChEMBL, STRING, ClinPGx, CTD, GEO, PubMed, FDA/DailyMed labels, WHO documents); two additional sources (openFDA FAERS, AOP-Wiki) were queried but rejected as negative results. **Method:** Target genes, pathways, and enzyme relations were extracted per compound; pairs were scored by weighted Jaccard overlap with IDF down-weighting, a hypergeometric test with BH-FDR correction, and a separate pharmacological-class layer. **Final pairs:** Six computational hypotheses were frozen by four stated rules (robust, cross-class, evidence from >= 2 databases, direction known). **Caveat:** Results are candidate hypotheses from public data.

## Introduction

Interactions between psychoactive and controlled compounds and neurotoxic or psychiatric adverse effects matter because combined exposure can change the effect of each drug. The question here is more specific: can publicly available molecular, pharmacological, and disease data point to *which* pairs of such compounds may interact, and in which direction (stronger or weaker), before any clinical study of the combination exists?

## Data sources

Twelve distinct public sources were actually used. Two further sources (openFDA FAERS, AOP-Wiki) were queried but rejected and are reported as negative results in Section 6.

**Compound list.** The starting point was the INCB Yellow and Green Lists of internationally controlled narcotic drugs (1961 Convention) and psychotropic substances (1971 Convention), matched to PubChem CIDs. The INCB lists are not identical to national legal lists or to all clinically used psychiatric drugs; unmatched or ambiguous PubChem links were excluded rather than guessed. Two additional pools were added: WHO ATC classification groups N05A (antipsychotics) and N06A (antidepressants) for a psychiatric-drug pool, and a course pesticide list. From 320 INCB compounds with a confirmed CID, the rule-based funnel selected 28 (Figure 1); the psychiatric arm contributed 12 and the pesticide arm 9, giving 49 compounds (21 psychotropic, 12 psychiatric, 9 pesticide, 7 narcotic). The selection rule was: enough data (max(ChEMBL human targets, PubChem genes) >= 10 and min >= 5), then structure diversity (Morgan fingerprint r=2, 2048 bits, Tanimoto, average linkage, cut 0.7 for INCB, 0.8 for psychiatric, at most 2 per group ranked by data availability).

**Target genes.** Human target genes were collected from ChEMBL (pChEMBL >= 5, tier 1) and from PubChem BioAssay. PubChem BioAssay active outcomes with potency <= 10 uM were tier 1; active without potency were tier 2; potency above 10 uM was dropped as a cytotoxic-burst control (Judson et al. 2016). Evidence tiers: 1 = experimental (weight 1.0); 2 = literature-derived (weight 0.6); 3 = predicted (weight 0.3). PubChem BioAssay includes ChEMBL records, so agreement is not independent confirmation.

**Pathways and additional layers.** STRING enrichment of each compound's human gene set against KEGG, Reactome, and WikiPathways (FDR <= 0.05, >= 2 genes, tier 2) produced 2503 pathway rows for 42 compounds. Enzyme relations came from ClinPGx (formerly PharmGKB): 92 enzyme rows for 31 compounds and 495 PGx records for 23 compounds. CTD curated chemical-gene interactions (direct actions only) contributed 732 compound-gene rows for 44 compounds entered the score as tier 2. Disease gene sets came from three GEO bulk RNA-seq series and five CTD disease pages. NCBI Gene was used to determine species; human is primary, mouse/rat genes collapsed to human symbols for eligibility.

Table 1 lists the extracted record counts.

Table 1. Database x entity-type counts and number of compounds covered.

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

![Fig. 1. Flow chart of the rule-based selection of 49 compounds from three pools (INCB controlled substances, WHO ATC N05A/N06A psychiatric drugs, a pesticide list). Each step is a data-availability or structure-diversity filter.](figures/fig1_selection_funnel.png)

![Fig. S1. Records extracted per database and entity type (1950 gene rows from ChEMBL and PubChem BioAssay, 2503 pathway rows from STRING enrichment).](figures/figS1_data_coverage.png)

## Linking method

**Identifier mapping.** Compounds are identified by INCB IDS code (when available) and PubChem CID; compounds with a `cid_status` other than `confirmed` were excluded. Genes are compared by upper-cased official symbol. Entities from other species were compared by symbol only and flagged in `species`; this is an approximation. The primary analysis uses human genes only; a `--species hmr` option adds mouse and rat genes collapsed to human symbols as a sensitivity analysis.

**Score formula.** For each pair of compounds A and B and each level L in {target (gene/protein), pathway}:

```
w_X(e) = evidence_weight(tier) x IDF(e),   IDF(e) = ln(N / df(e)) / ln(N)
wJaccard_L(A,B) = sum_e min(w_A(e), w_B(e)) / sum_e max(w_A(e), w_B(e))
```

where N is the number of scored compounds and df(e) the number of compounds containing entity e. N is 48, not 49: cyphenothrin entered the pool on its mouse and rat gene count, has no human target gene, and so drops out of the human-only analysis. Hence C(48,2) = 1128 pairs. IDF weighting is borrowed from information retrieval (Sparck Jones 1972); its use for chemical-gene overlap has no peer-reviewed validation, so a hub-excluded run (entities in >= 25% of compounds removed) is always reported beside it. A pair is *robust* if it is in the top 100 of both runs. The 100 tests rank stability, not significance - whether a pair survives deleting the promiscuous entities - and was fixed before any pair was inspected. It is the top 9% of 1128 and the same order as the 77 pairs passing FDR < 0.05 in the no-hub run. No sensitivity analysis over it was run.

The hypergeometric tail probability p = P(overlap >= observed) (equivalent to Fisher's exact test; Rivals et al. 2007) is computed per level and corrected over all pairs with the Benjamini-Hochberg procedure (Benjamini and Hochberg 1995). The gene universe is the union of observed genes (about 400, pharmacologically biased), so p-values are optimistic; ranks are the primary output.

The pair score is:

```
score = 0.4 x wJaccard_target + 0.3 x wJaccard_pathway + 0.3 x M
```

where M (mechanism term) = 1.0 if one compound inhibits an enzyme that the other is a substrate of, 0.5 if both are substrates of one enzyme, else 0. Enzyme data come from ClinPGx `substrate_of` (CPIC/DPWG guideline, drug-label annotation, or clinical annotation level 1A-2B = tier 1; level 3 of type Metabolism/PK or Dosage = tier 2) and `inhibits` from tier-1 activity on the five CYP-panel isoforms (CYP1A2, 2C9, 2C19, 2D6, 3A4). A missing mechanism never lowers a pair because enzyme data are incomplete (illicit compounds and pesticides are mostly absent). The combination rule is: score_base = 0.571 x target + 0.429 x pathway (weights renormalised over the two layers that exist for every pair); if M > 0 then score = 0.7 x score_base + 0.3 x M, otherwise score = score_base. `score_noenzyme` (= score_base) is kept as an independent validation score because the enzyme data and the answer key are both label-based (circular). Weights are a modelling choice.

**Direction of effect.** `profiles.csv` records only that a compound is active at a gene, never whether it switches that gene's product on or off. Rebuilding every profile with a direction was out of scope, so direction was annotated on top of the ranking rather than built as a layer: 147 compound-gene lookups, done one at a time, covering the shared genes of the top 12 cross-class robust pairs. The 12 is a ranking cut-off, not a selection - the top of the list rules 1-3 had already produced. Sources: (0) hand-curated rows in `data/direction_curated.csv` with verbatim quotes from documents in hand (FDA labels and one PubMed abstract); (1) ChEMBL curated `mechanism` (queried off both molecule and parent); (2) PubChem assay mode (agonist-, antagonist- or releaser-named assay in which the compound is Active). Three categories: activates / blocks / releases. The third exists because MDMA and the amphetamines are carried by a monoamine transporter and reverse it, so a blocker of it stops them instead of adding to them. How they combine is in the script: activates+activates, blocks+blocks, releases+releases = same; activates+blocks and blocks+releases = opposite; activates+releases unresolved. Coverage is low - 22 of 147 resolved - and that is itself a result.

## Results

### 5.1 Overview: top cross-class pairs

Figure 2 shows the 12 strongest of the 40 robust cross-class pairs, with their shared genes and pathways.

![Fig. 2. The 12 strongest candidate pairs between different compound classes (of 40 that stay in the top 100 with and without hub genes), with the number of shared genes and pathways and example shared genes. Candidates, not confirmed interactions.](figures/fig2_top_pairs.png)

![Fig. S2. All 1128 compound pairs. Panel A is the distribution of the interaction-potential score on a log count axis, with the six final pairs marked in red; most pairs sit near zero but 269 score 0.30 or more. Panel B is the same score split by which two compound classes meet. Being in the same class does not by itself raise the score (same-class median 0.032, different-class 0.030, Mann-Whitney p = 0.52); particular class combinations do.](figures/figS2_score_distribution.png)

Of 1128 scored pairs, 325 had target-overlap FDR < 0.05 (all genes) and 77 with hub genes removed; 82 were robust. The strongest robust cross-class pairs include levorphanol + phencyclidine (0.686), LSD + mianserin (0.526), LSD + aripiprazole (0.499), psilocin + mianserin (0.477), mdma + sertraline (0.470), and cocaine + mazindol (0.450).

### 5.2 Final pairs

The final pairs were frozen by four rules: (1) *robust*; (2) *cross-class* - the two compounds come from different arms; (3) *evidence* - score >= 0.1 and shared entities from at least 2 databases; (4) *direction known* - at least one shared target gene whose direction of effect is established for both compounds. Funnel: 1128 pairs -> 82 robust -> 40 cross-class -> 40 evidence -> 9 direction known -> frozen top 6.

'Potentiation', 'attenuation' and 'mixed' below describe the direction in which the two compounds push their shared targets, as read off public data; they are not claims about clinical toxicity. Table 2 lists the six final pairs. Most shared genes have no direction (the 'unknown' column and the grey part of every bar in Figure 3). Bar length is not evidence of potentiation; only the colours say whether a pair is expected to become stronger or weaker.

Table 2. Final compound pairs. All rows are computational hypotheses, not validated interactions. 'same dir.' / 'opposite' / 'unknown' count the shared target genes whose direction of effect could be established for both compounds; 'unknown' is the dominant category and is the main limitation. 'shared pharm. class' is a triviality check: the pairs were required to come from different source arms, but an arm is an administrative label, so a pair that also shares a MeSH pharmacological class is less cross-mechanism than its arms suggest.

| rank | pair | classes | score | shared targets | shared pathways | DBs | same dir. | opposite | unknown | direction verdict | shared pharm. class | literature |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | levorphanol + phencyclidine | narcotic / psychotropic | 0.69 | 8 | 49 | 5 | 3 | 0 | 5 | potentiation (hypothesis) | - | supports |
| 2 | LSD (lysergide) + mianserin | psychotropic / psychiatric | 0.53 | 16 | 36 | 7 | 0 | 1 | 15 | attenuation (hypothesis) | Serotonin Antagonists | supports |
| 3 | LSD (lysergide) + aripiprazole | psychotropic / psychiatric | 0.50 | 23 | 39 | 7 | 0 | 1 | 22 | attenuation (hypothesis) | - | supports |
| 4 | psilocin + mianserin | psychotropic / psychiatric | 0.48 | 14 | 34 | 7 | 1 | 4 | 9 | mixed (some targets add, some cancel) | - | supports |
| 5 | mdma + sertraline | psychotropic / psychiatric | 0.47 | 18 | 35 | 7 | 0 | 3 | 15 | attenuation (hypothesis) | - | supports |
| 6 | cocaine + mazindol | narcotic / psychotropic | 0.45 | 4 | 9 | 6 | 3 | 0 | 1 | potentiation (hypothesis) | Dopamine Uptake Inhibitors | none |

![Fig. 3. Evidence behind each final pair. The left panel splits the shared target genes by direction of effect: blue = both compounds activate or both block the gene product (effects may add), orange = one activates and the other blocks (effects may cancel), grey = the direction could not be established for at least one of the two. The right panel counts shared pathways, for which no direction is available.](figures/fig3_evidence_breakdown.png)

**Caveats that must be repeated in the text:**

- **LSD + mianserin** - SHARED CLASS LABEL: both compounds are classified as Serotonin Antagonists, but the direction layer finds 'attenuation', so the shared label does not mean a shared mechanism here; MeSH class labels are coarse.
- **mdma + sertraline** - SUBSTRATE/RELEASER PAIR: mdma is carried by the transporter and reverses it, so a blocker of that transporter STOPS it instead of adding to it. The direction layer now has a third category and gets this right; under the earlier binary label the verdict was the opposite of the human data.
- **cocaine + mazindol** - SAME MECHANISM CLASS: both compounds are Dopamine Uptake Inhibitors, and the direction layer agrees they act the same way, so this pair is far less cross-mechanism than the differing source arms suggest - treat it as near-trivial.
- **cocaine + mazindol** - ROBUSTNESS CAVEAT: every shared target gene is a hub gene: the no-hub run finds zero shared targets, so its place in the robust set rests on the pathway term alone; the pathway overlap is degenerate (9 pathways, all shared, Jaccard 1.0).

### 5.3 One paragraph per final pair

Figure 4 shows every connection between the two compounds of each final pair: shared target genes, CYP enzymes and shared pathways, with link shape giving the direction of effect. The unknown-direction count printed under each panel is the main limitation - most shared genes have no known direction.

![Fig. 4. Every route between the two compounds of each final pair: shared target genes (boxes), shared CYP enzymes (purple) and shared pathways (grey dots), with link shape giving the direction of effect and box colour saying whether the two compounds push the gene the same way, opposite ways or unknown. One panel per pair; the footer of each panel counts how many shared genes have a direction on both sides.](figures/fig4_pair_paths.png)

**Levorphanol + phencyclidine** (rank 1, score 0.69, potentiation hypothesis, literature supports). Both compounds act at the NMDA receptor and the direction layer finds both blocking it (GRIN1, GRIN2A, GRIN2B). Levorphanol was shown to block NMDA-receptor-mediated neurotoxicity in cultured mouse cortical neurons; phencyclidine is a canonical NMDA channel blocker. No study of the two given together was located, and the levorphanol evidence is mouse neurons in vitro, not humans. Direction calls rest on PubChem assay mode with as little as one active call per gene, so this is the thinnest evidence. [PMID 3039122].

**LSD + mianserin** (rank 2, score 0.53, attenuation hypothesis, literature supports). A 5-HT2A antagonist blunts LSD in humans: ketanserin given before 100 ug LSD almost fully blocked the acute subjective response; ketanserin 40 mg given 1 h after 100 ug LSD cut the duration of subjective effects from 8.5 h to 3.5 h without changing LSD pharmacokinetics. Mianserin is a 5-HT2A antagonist but was not the drug tested. [PMID 30355445; PMID 36342343].

**LSD + aripiprazole** (rank 3, score 0.50, attenuation hypothesis, literature supports). Same ketanserin evidence as above. Aripiprazole is a 5-HT2A antagonist / partial agonist but was not the drug tested. [PMID 30355445; PMID 36342343].

**Psilocin + mianserin** (rank 4, score 0.48, mixed verdict, literature supports). Ketanserin evidence is for LSD rather than psilocin; both act as 5-HT2A agonists so the antagonism is expected at the receptor level but was not tested for this pair. [PMID 30355445; PMID 36342343].

**Mdma + sertraline** (rank 5, score 0.47, attenuation hypothesis, literature supports). SSRI pretreatment reduces MDMA effects: citalopram 40 mg iv before 1.5 mg/kg MDMA attenuated most psychological and cardiovascular/vegetative effects except body temperature; paroxetine 20 mg/day for 3 days before 100 mg MDMA markedly decreased physiological and subjective effects despite ~30% higher MDMA plasma levels. MDMA is a transporter substrate/releaser, so blocking SLC6A4 blocks MDMA rather than adding to it. This row read 'contradicts' until the direction layer gained a third category (activates / blocks / releases); with the binary label the verdict was 'potentiation', the opposite of the human data. It now reads 'attenuation' and agrees with these studies. [PMID 10731626; PMID 11106307; PMID 17890444].

**Cocaine + mazindol** (rank 6, score 0.45, potentiation hypothesis, no literature). No human interaction study was located; both are monoamine reuptake inhibitors (blockers), so addition is a mechanistic hypothesis only. Both compounds are classified as Dopamine Uptake Inhibitors, and the direction layer agrees they act the same way, so this pair is far less cross-mechanism than the differing source arms suggest - treat it as near-trivial. This is the only final pair with no literature at all.

### 5.4 Validation against documented interactions

The reference list contains 60 pairs (46 pharmacodynamic, 14 metabolic). Sources were searched and graded in three steps: a PubMed search for a paper naming both drugs, a hand review, and reading the cited documents. Final grades (2026-12-15): verified 15, class-level 38, secondary-only 7, not-found 0. For the additive-sedation pairs no pair-specific primary study was found, so that part of the answer key is class-level by nature.

Figure 5 shows the answer-key test. Every AUROC here names its subset; the subsets differ and the numbers do not compare without them. Without the enzyme layer (the independent test): serotonergic, MAOI and QT pairs 0.76 (n=18); metabolic pairs with official sources and no piperonyl butoxide 0.80 (n=7, p=0.003); additive-sedation pairs 0.41 (n=28), at or below chance. All 14 metabolic pairs give 0.86 on that score - a different subset, not a second estimate. With the enzyme layer (drug-label-based, so partly circular) those two subsets reach 0.86 and 0.92. Dropping the 7 weakest-sourced piperonyl-butoxide pairs moves the metabolic result opposite ways on the two scores (0.86 to 0.80 without the enzyme layer, 0.83 to 0.92 with) and leaves 7 pairs, so it is unstable either way.

![Fig. 5. Answer-key test. Each dot is a documented interacting pair (60 pairs; filled dot = official source found, hollow = weak or no source); its position is where our score ranks it among all 1128 pairs (100% = highest). Blue = metabolic, orange = pharmacodynamic.](figures/fig5_validation_ranks.png)

That blind spot was repaired outside the score by a pharmacological class layer (reported separately and never merged into the pair score). MeSH pharmacological classes were pulled from PubChem (43/49 compounds, 123 class rows). Two variants were computed: IDF-weighted class overlap (fails on the blind spot, AUROC 0.55) and a pre-specified CNS-depressant rule. The pre-specified rule reaches AUROC **0.98** on the 28 sedation pairs, against **0.37** for the main score on the same pairs, and flags all 28. Three things must be stated: (1) it is partly circular - the sedation pairs are in the answer key because a regulator issued a class-level warning; (2) it is specific - it flags 66 of 1128 pairs (5.9%) and is chance-level elsewhere (PD-except-sedation AUROC 0.48, PK 0.48); (3) the rule's own class list has a flaw left visible: "Anti-Anxiety Agents" pulls fluvoxamine in; a post-hoc variant without it flags 55 pairs and still catches 28/28. Beyond the answer key, the rule flags 38 further pairs: 21 trivial (same arm), 11 false positives (all fluvoxamine), and 6 reportable (opioid + phenobarbital) - of which 3 share no gene and score 0.00.

### 5.5 Neuro/psychiatric link and individual variability

**Disease gene sets (GEO).** Three GEO bulk RNA-seq case-control series were analysed separately with PyDESeq2; a gene is a disease gene if |log2FC| >= 1 and FDR <= 0.05. Opioid use disorder (GSE174409, nucleus accumbens) yielded 272 genes; DLPFC yielded 170; major depressive disorder (GSE101521, BA9) yielded 29; schizophrenia (GSE87194, DLPFC) yielded 0 at FDR <= 0.05 (26 at FDR <= 0.1, so do not describe schizophrenia-related overlap). Pair-level overlap (hypergeometric, 3584 pair x context tests): 55 tests had p < 0.05 (about 179 expected, no correction). Pair tests are not independent, so these p-values must not be presented as evidence. Compound-level (BH within context): 0 of 192 tests had q < 0.05. The smallest raw p-values were for aripiprazole in OUD nucleus accumbens (p = 0.004, q = 0.21; genes ADRA2A, C1R, HTR1A, IL6, THBS1, TNFRSF10C), mescaline (p = 0.017, q = 0.40), and fluoxetine (p = 0.056, q = 0.70). The disease layer is descriptive only: individual genes (ADRA2A, HTR1A in OUD nucleus accumbens; CCL2, SELE, CXCL8, THBD, PLAUR in depression or OUD DLPFC) can be named as shared target-disease links, but no compound or pair shows enrichment that survives multiple-testing correction.

**CTD curated disease gene sets.** Five CTD disease pages (downloaded manually; direct evidence only): Opioid-Related Disorders (21 genes, 4 in the universe), Substance-Related Disorders (413, 55), Major Depressive Disorder (25, 4), Schizophrenia (174, 26), Neurotoxicity Syndromes (134, 17). Main result: 11 of 230 compound-disease tests had BH q < 0.05 (about 12 p < 0.05 expected; 54 observed). The significant compounds - fluoxetine, mianserin, methadone, paroxetine, LSD, clozapine, citalopram, haloperidol - are driven by well-known aminergic and opioid genes (dopamine, serotonin, histamine, muscarinic and opioid receptors, SLC6A4). This behaves like a positive control for the target profiles, not like evidence for a drug-drug interaction.

**Individual differences (ClinPGx, Figure 6).** Twenty-three compounds have ClinPGx evidence (495 records); 21 pass the guideline, label or pharmacogene-family filter, and Table 3 lists the 11 with a dosing guideline. CYP2D6 is the dominant gene (guidelines for most antipsychotics, SSRIs, and codeine). Because many top enzyme-mechanism pairs involve a CYP2D6 inhibitor and a CYP2D6 substrate, a person's genotype and phenoconversion by the inhibitor could make the same pair more or less hazardous.

![Fig. 6. Individual differences. Dark cells mark genes for which a dosing guideline (CPIC, DPWG or CERSI) or a drug-label annotation exists; lighter cells are ClinPGx clinical annotations of high, moderate or low evidence. 23 compounds have ClinPGx evidence.](figures/fig6_pgx_matrix.png)

Table 3. The 11 compounds with a dosing guideline (CPIC, DPWG or CERSI). Drug-label and clinical annotations are in the full 98-row table, `report/tables/table_pgx_full.md`.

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

**Species mixing.** Mouse and rat genes were collapsed to human symbols for eligibility; the primary analysis uses human genes only. Symbol-only matching across species is an approximation.

**ID-mapping ambiguity.** Compounds with a PubChem CID status other than `confirmed` were excluded rather than guessed; in the final pool that rule cost no compound, since all 49 resolve to one distinct CID.

**Absence of experimental validation.** No pair was tested in cells, animals or people.

**DB coverage bias.** CTD curation depends on how much each chemical has been studied, so well-studied compounds (cocaine, clozapine, deltamethrin) get more genes than rarely studied ones. ChEMBL holds no curated mechanism row for LSD, psilocin, phencyclidine, or mianserin.

**Author-chosen thresholds.** Every threshold (gene count 10/5, structure-cut 0.7/0.8, potency 10 uM, FDR 0.05, evidence weights 1.0/0.6/0.3, score weights 0.4/0.3/0.3) is our choice.

**Unverified reference list.** The 60-pair answer key was graded, but PubMed-only references were read at abstract level. Three of the six QT pairs had cited a label naming neither drug and stay class-level after re-citation, because no label names both. Dextropropoxyphene was withdrawn in the US and nordazepam is not US-marketed, so two compounds fall outside the FDA 2016 action cited for their pairs. The WHO piperonyl-butoxide document writes 'oxidative and esterase-based metabolism', never 'cytochrome P450', so the 'CYP inhibition' reading is ours and those 7 pairs stay secondary-only.

**Pharmacodynamic pairs not detected.** The score asks only 'do these two compounds act on the same gene?'. An opioid and a benzodiazepine share no gene, so additive respiratory depression is invisible (sedation pairs AUROC 0.37 with the main score, 0.41 with the independent score). Only a human-curated pharmacological class layer reaches AUROC 0.98 on those same pairs, and that layer is partly circular and specific to one blind spot. It is reported separately and never merged into the pair score.

**Layers not used.** openFDA FAERS was tested and dropped because adverse-event-term similarity separated the documented pairs no better than chance (AUROC 0.53). AOP-Wiki was queried twice and contributes no pair: its four candidates were all rejected on direction of effect, for the same reason the direction layer had to be built by hand - a profile records that a compound is active at a gene, never whether it switches that gene's product on or off, while an AOP's initiating event is defined by direction.

**Negative results.** The pathway layer yielded shared pathways that are generic CNS terms and did not improve pharmacodynamic pairs. The GEO disease-gene overlap was a null result at the pair level. Cheng, Kovacs, and Barabasi (2019, Nat Commun 10:1197) report that shared targets do not predict therapeutic drug combinations.

**Mandatory disclaimer.** These results are computational hypotheses derived from public databases. They do not establish clinical effects, are not validated antidotes or therapies, and must not be used for medical decisions or for responding to poisoning. No combination or dose was searched, ranked or reported for its capacity to increase toxicity: "stronger" here means a larger predicted overlap of molecular targets, nothing more.

## Conclusion

Six computational hypotheses were frozen by four stated rules from twelve public databases: levorphanol + phencyclidine and cocaine + mazindol as potentiation candidates; LSD (lysergide) + mianserin, LSD (lysergide) + aripiprazole, and mdma + sertraline as attenuation candidates; and psilocin + mianserin as mixed. They are worth follow-up because each is supported by at least class-level literature and by a plausible shared mechanism. They would be falsified by a human interaction study showing no effect, by direction annotations that reverse the verdict for a majority of shared genes, or by evidence that the shared targets are generic hubs. The cocaine + mazindol pair carries three stated weaknesses (same mechanism class, robustness resting on a vacuous pathway Jaccard, and no literature) and should be treated as near-trivial.

## References

1. Rivals I, Personnaz L, Taing L, Potier MC. Enrichment or depletion of a GO category within a class of genes: which test? Bioinformatics. 2007;23(4):401-407. doi:10.1093/bioinformatics/btl633
2. Benjamini Y, Hochberg Y. Controlling the false discovery rate: a practical and powerful approach to multiple testing. J R Stat Soc Series B Stat Methodol. 1995;57(1):289-300. doi:10.1111/j.2517-6161.1995.tb02031.x
3. Judson RS, Houck KA, Martin MT, Richard AM, Knudsen TB, et al. Editor's Highlight: Analysis of the effects of cell stress and cytotoxicity on in vitro assay activity across a diverse chemical and assay space. Toxicol Sci. 2016;152(2):323-339. doi:10.1093/toxsci/kfw092
4. Cheng F, Kovacs IA, Barabasi AL. Network-based prediction of drug combinations. Nat Commun. 2019;10:1197. doi:10.1038/s41467-019-09186-x
5. Sparck Jones K. A statistical interpretation of term specificity and its application in retrieval. J Doc. 1972;28(1):11-21. doi:10.1108/eb026526
6. Davis AP, Wiegers TC, Sciaky D, et al. Comparative Toxicogenomics Database: update 2027. Nucleic Acids Res. Published online 2026 Oct 23. doi:10.1093/nar/gkag1041. PMID 42922360.

Every entry above was checked against the publisher's record (Crossref DOI lookup) or NCBI E-utilities on 2026-12-15; none was written from memory.

Database citations (retrieval dates from `data/provenance_log.csv`):

- PubChem (NIH/NLM), PUG REST and PUG-View, accessed 2026-12-13 and 2026-12-14.
- ChEMBL (EMBL-EBI), accessed 2026-12-14.
- STRING (EMBL-EBI), enrichment against KEGG, Reactome, WikiPathways, accessed 2026-12-14.
- NCBI Gene, accessed 2026-12-14.
- ClinPGx (formerly PharmGKB), API api.clinpgx.org/v1, accessed 2026-12-14.
- CTD (Comparative Toxicogenomics Database), Batch Query downloaded manually under non-commercial terms, accessed 2026-12-14; cite reference 6.
- GEO (NCBI), GSE174409, GSE87194, GSE101521, accessed 2026-12-14; all three confirmed live 2026-12-15.
- PubMed / NCBI E-utilities, accessed 2026-12-14.
- FDA drug labels and DailyMed (NLM), accessed 2026-12-14 and 2026-12-15.
- INCB Yellow and Green Lists of internationally controlled substances.
- WHO ATC classification, N05A and N06A.
- WHO Prequalification, Vector Control Products assessment of piperonyl butoxide, 8 June 2021, accessed 2026-12-14.
- AOP-Wiki, public JSON API, queried 2026-12-14; not used in any result.

Drug labels read in full for the answer key (DailyMed SPL, accessed 2026-12-15): CELEXA (citalopram, Allergan); HALOPERIDOL DECANOATE (Hikma); CHLORPROMAZINE HYDROCHLORIDE (Amneal); METHADONE HYDROCHLORIDE (Camber). URLs in `data/known_interaction_documents.csv`.

Literature cited in the pair notes:

- PMID 3039122 (Choi 1987, levorphanol NMDA antagonist activity, mouse cortical neurons).
- PMID 30355445 (Preller 2018, ketanserin before LSD, human study).
- PMID 33059356 (Holze 2021, LSD dose-response; cited for 'LSD activates HTR2A', not for ketanserin).
- PMID 36342343 (Becker 2023, ketanserin after LSD, human study).
- PMID 10731626 (Liechti 2000, citalopram before MDMA, human study).
- PMID 11106307 (Liechti and Vollenweider 2000, citalopram before MDMA, human study).
- PMID 17890444 (Farre 2007, paroxetine + MDMA, human study).
- PMID 17047932 (Tancer and Johanson 2007, fluoxetine + MDMA, human study).
