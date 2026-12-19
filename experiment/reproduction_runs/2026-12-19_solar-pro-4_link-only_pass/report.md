# Data Mining Final Project: Compound Interaction Candidates from Public Databases

## Abstract

This project asked which controlled narcotics, psychotropics, psychiatric drugs, and pesticides may interact—strengthening or weakening each other's effects—judged from public databases. We combined compound identifiers (INCB, WHO ATC, PubChem), target-gene profiles (ChEMBL, PubChem BioAssay), pathways (STRING enrichment), enzyme data (ClinPGx, CYP-panel assays), pharmacogenomic annotations (ClinPGx), disease-gene sets (GEO, CTD), and pharmacological classes (MeSH via PubChem) from twelve public sources. Pair scores were computed as a weighted Jaccard overlap of target genes and pathways, down-weighted by inverse document frequency, plus a metabolic mechanism term where available. Of 1128 scored pairs from 48 compounds, six cross-class pairs survived four freeze rules (robust in both hub and no-hub runs, different source arms, evidence from at least two databases, and at least one shared gene with direction of effect established for both compounds). These six are computational hypotheses, not validated interactions.

## Introduction

Psychoactive and controlled compounds can interact with each other and with psychiatric medications, producing stronger or weaker effects than either drug alone. Opioid-benzodiazepine combinations, serotonin syndrome from SSRI-MAOI pairs, and QT prolongation from drug combinations are established examples, but most possible pairs have never been tested. This project asks, using public database evidence only, which compound pairs may interact—strengthening or weakening each other's effects—judged from shared molecular targets, shared pathways, and documented enzyme relationships. The output is a ranked list of computational hypotheses for follow-up, not clinical guidance.

## Data sources

We assembled compound and bioactivity data from twelve public sources (Fig. 1). The compound list came from three pools: INCB Yellow and Green Lists of internationally controlled substances matched to PubChem CIDs; WHO ATC classification groups N05A (antipsychotics) and N06A (antidepressants) defining the psychiatric-drug pool; and a course pesticide list. Of 320 INCB rows with a PubChem CID, one was a mixture and was removed, leaving 319 single compounds; structure clustering (Morgan fingerprint radius 2, 2048 bits, Tanimoto, average linkage, cut 0.7) kept at most two per cluster, yielding 28. The psychiatric arm resolved 134 CIDs, of which 103 had enough data; structure clustering at cut 0.8 gave 21 groups, and the top 12 by data availability were kept. Nine pesticides had a PubChem CID and at least 10 PubChem genes. The final pool was 49 compounds: 21 psychotropic, 12 psychiatric, 9 pesticide, and 7 narcotic.

Target-gene profiles came from ChEMBL (human targets, pChEMBL >= 5, tier 1) and PubChem BioAssay (active outcomes with potency <= 10 uM = tier 1; active without potency = tier 2; potency > 10 uM dropped as a cytotoxic-burst control). Pathway profiles came from STRING enrichment of each compound's human gene set against KEGG, Reactome, and WikiPathways (FDR <= 0.05, >= 2 genes). Enzyme data came from ClinPGx (`substrate_of` from guideline/label or evidence level 1A-2B = tier 1; level 3 with Metabolism/PK or Dosage = tier 2) and `inhibits` from tier-1 activity on the five CYP-panel isoforms CYP1A2, 2C9, 2C19, 2D6, 3A4. Pharmacogenomic annotations came from ClinPGx. Disease-gene sets came from CTD curated chemical-gene interactions (human, direct actions only: binding, activity, reaction, response to substance, metabolism, transport) and from three GEO bulk RNA-seq case-control series (GSE174409 opioid use disorder, GSE87194 schizophrenia, GSE101521 major depressive disorder), each analysed separately with PyDESeq2 (|log2FC| >= 1 and FDR <= 0.05). Pharmacological classes came from PubChem PUG-View MeSH classification. Literature searches used PubMed/NCBI E-utilities; FDA drug labels and DailyMed provided official prescribing information; WHO documents supplied one answer-key mechanism. Table 1 lists the extracted records; Fig. 1 shows the selection funnel.

![Fig. 1. Flow chart of the rule-based selection of 49 compounds from three pools (INCB controlled substances, WHO ATC N05A/N06A psychiatric drugs, a pesticide list). Each step is a data-availability or structure-diversity filter.](figures/fig1_selection_funnel.png)

![Fig. S1. Records extracted per database and entity type (1950 gene rows from ChEMBL and PubChem BioAssay, 2503 pathway rows from STRING enrichment).](figures/figS1_data_coverage.png)

**Table 1. Records extracted per database and entity type.**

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

## Linking method

Compounds are identified by INCB IDS code when available and by PubChem CID; compounds whose CID status is not confirmed are excluded. In the final pool this cost nothing—all 49 scored compounds resolve to exactly one CID. Genes are compared by upper-cased official symbol; entities from other species are compared by symbol only and flagged as a limitation. The primary analysis uses human genes only; a sensitivity analysis adds mouse and rat genes collapsed to human symbols.

Evidence tiers and weights:

| Tier | Meaning | Weight |
|---|---|---|
| 1 | Experimental or expert-curated (ChEMBL/BindingDB assay, ClinPGx, AOP-Wiki) | 1.0 |
| 2 | Literature text mining | 0.6 |
| 3 | Predicted or neighbour expansion (STRING neighbour) | 0.3 |

For compounds A and B, per level L in {target (gene/protein), pathway}:

w_X(e) = evidence_weight(tier) x IDF(e), where IDF(e) = ln(N / df(e)) / ln(N), with N = scored compounds and df(e) = compounds containing entity e.

wJaccard_L(A,B) = sum_e min(w_A(e), w_B(e)) / sum_e max(w_A(e), w_B(e))

The hypergeometric tail probability p = P(overlap >= observed), equivalent to Fisher's exact test (Rivals et al. 2007), with Benjamini-Hochberg FDR correction over all pairs. The gene universe is the union of observed genes, which makes p-values optimistic; ranks are the primary output.

The pair score is:

score = 0.4 x wJaccard_target + 0.3 x wJaccard_pathway + 0.3 x M

where M is the mechanism term: 1.0 if one compound inhibits an enzyme that the other is a substrate of, 0.5 if both are substrates of one enzyme, else 0. For the majority of pairs that have no documented enzyme relation, weights are renormalised over the two existing layers (target 0.571, pathway 0.429), and score = 0.571 x target + 0.429 x pathway. Where a mechanism exists, score = 0.7 x score_base + 0.3 x M; otherwise score = score_base. Enzyme data are incomplete—illicit compounds and pesticides are mostly absent from ClinPGx—so a missing mechanism means "no data" and never lowers a pair. A parallel score without the enzyme layer (`score_noenzyme`) is kept as an independent validation score because the enzyme data and the answer key are both label-based.

Two runs are always made: all genes, and "no-hub" (entities present in >= 25% of compounds removed). A pair is robust if it is in the top 100 of both. The 100 is a rank-stability cut-off, not a significance test: it asks whether a pair survives deleting promiscuous entities, the cut-off was fixed before any pair was looked at, 100 is about the top 9% of 1128 pairs, and the same order as the 77 pairs passing FDR < 0.05 in the no-hub run keeps it from swallowing or cutting inside the significant set. It is author-chosen and listed as such in Limitations; no sensitivity analysis over the cut-off was run. Weights are a modelling choice, not fitted; the score ranks candidates, it does not estimate effect size or direction.

Direction of effect was annotated for the top 12 robust cross-class pairs only, because rebuilding every profile with direction was out of scope. Sources in order: (0) hand-curated rows from FDA labels and one PubMed abstract; (1) ChEMBL curated mechanism (action_type, queried off both the molecule and its parent); (2) PubChem assay mode (agonist-, antagonist- or releaser-named assay in which the compound is active). Direction has three categories, not two: activates, blocks, and releases (the third exists because MDMA and amphetamines are carried by a monoamine transporter and reverse it, so a blocker stops them instead of adding to them). How two directions combine is stated explicitly: activates+activates, blocks+blocks, and releases+releases give same; activates+blocks and blocks+releases give opposite; activates+releases is unresolved. Annotated only for the top 12 pairs; coverage is low and that is itself a result—ChEMBL holds no curated mechanism row for LSD, psilocin, phencyclidine, or mianserin.

## Results

### 5.1 Overview

Of 1128 scored pairs from 48 compounds, 325 had target-overlap FDR < 0.05 in the all-genes run and 77 in the no-hub run; 82 were robust (top 100 in both). Forty of these robust pairs came from different source arms; same-arm pairs score high trivially. Fig. 2 shows the 12 strongest cross-class pairs. The top pairs are explained by recognisable shared targets: NMDA-receptor genes GRIN* for levorphanol + phencyclidine; monoamine transporters SLC6A2/3/4 for cocaine + mazindol; serotonin, dopamine, and adrenergic receptors for LSD or DMT + mianserin. Some pairs rest on a few unusual genes and need a literature check before being called a final pair. Fig. S2 shows these scores in the context of all pairs.

![Fig. 2. The 12 strongest candidate pairs between different compound classes (of 40 that stay in the top 100 with and without hub genes), with the number of shared genes and pathways and example shared genes. Candidates, not confirmed interactions.](figures/fig2_top_pairs.png)

![Fig. S2. All 1128 compound pairs. Panel A is the distribution of the interaction-potential score, with the six final pairs marked in red. Panel B is the same score split by which two compound classes meet.](figures/figS2_score_distribution.png)

The score is bimodal—most pairs sit near zero, but a few hundred form a second group above 0.30, so a high score is common enough that the freeze rules, not the score alone, pick the final pairs. Being in the same class does not by itself raise the score (same-class median 0.032 vs different-class 0.030, Mann-Whitney p = 0.52); what runs high is particular class combinations.

The score is bimodal—most pairs sit near zero, but a few hundred form a second group above 0.30, so a high score is common enough that the freeze rules, not the score alone, pick the final pairs. Being in the same class does not by itself raise the score (same-class median 0.032 vs different-class 0.030, Mann-Whitney p = 0.52); what runs high is particular class combinations.

### 5.2 Final pairs

Four selection rules, applied in order, produced the final six pairs (Table 2): (1) robust—top 100 in both the all-genes and no-hub rankings; (2) cross-class—the two compounds come from different source arms; (3) evidence—score >= 0.1 and shared entities from at least two databases; (4) direction known—at least one shared target gene whose direction of effect is established for both compounds, so the pair can be called stronger or weaker. Funnel: 1128 pairs → robust 82 → cross-class 40 → evidence 40 → direction known 9 → frozen top 6. Direction was annotated for the top 12 pairs only, so rule 4 selects from within those 12; it is a ranking cut-off, not a hand-picked list.

**Table 2. Final compound pairs.** All rows are computational hypotheses, not validated interactions. 'same dir.' / 'opposite' / 'unknown' count the shared target genes whose direction of effect could be established for both compounds; 'unknown' is the dominant category and is the main limitation of this analysis. 'shared pharm. class' is a triviality check: the pairs were required to come from different source arms, but an arm is an administrative label, so a pair that also shares a MeSH pharmacological class is less cross-mechanism than its arms suggest.

| rank | pair | classes | score | shared targets | shared pathways | DBs | same dir. | opposite | unknown | direction verdict | shared pharm. class | literature |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | levorphanol + phencyclidine | narcotic / psychotropic | 0.69 | 8 | 49 | 5 | 3 | 0 | 5 | potentiation (hypothesis) | - | supports |
| 2 | LSD (lysergide) + mianserin | psychotropic / psychiatric | 0.53 | 16 | 36 | 7 | 0 | 1 | 15 | attenuation (hypothesis) | Serotonin Antagonists | supports |
| 3 | LSD (lysergide) + aripiprazole | psychotropic / psychiatric | 0.50 | 23 | 39 | 7 | 0 | 1 | 22 | attenuation (hypothesis) | - | supports |
| 4 | psilocin + mianserin | psychotropic / psychiatric | 0.48 | 14 | 34 | 7 | 1 | 4 | 9 | mixed (some targets add, some cancel) | - | supports |
| 5 | mdma + sertraline | psychotropic / psychiatric | 0.47 | 18 | 35 | 7 | 0 | 3 | 15 | attenuation (hypothesis) | - | supports |
| 6 | cocaine + mazindol | narcotic / psychotropic | 0.45 | 4 | 9 | 6 | 3 | 0 | 1 | potentiation (hypothesis) | Dopamine Uptake Inhibitors | none |

Most shared genes have no direction (the 'unknown' column). Fig. 3 draws that in grey on purpose; do not describe a long bar as strong evidence of potentiation. Grey dominates every bar, so for most shared genes the direction of effect is unknown—this is the main limitation of the analysis. Where the colours are readable they split the final pairs into potentiation candidates (levorphanol + phencyclidine, cocaine + mazindol), attenuation candidates (LSD (lysergide) + mianserin, LSD (lysergide) + aripiprazole, mdma + sertraline), and mixed ones (psilocin + mianserin).

![Fig. 3. Evidence behind each final pair. The left panel splits the shared target genes by direction of effect: blue = both compounds activate or both block the gene product (effects may add), orange = one activates and the other blocks (effects may cancel), grey = the direction could not be established for at least one of the two. The right panel counts shared pathways, for which no direction is available.](figures/fig3_evidence_breakdown.png)

The dominant grey share means that for most shared genes the direction of effect is unknown, which is the main limitation of this analysis.

### 5.3 One paragraph per final pair

Fig. 4 maps every route between the two compounds of each final pair: shared target genes (boxes), shared CYP enzymes (purple), and shared pathways (grey dots), with link shape giving the direction of effect. The web looks dense, but almost all of it is pale or grey: across the six pairs only 16 of 83 shared (pair, gene) links have a direction on both sides. The verdicts therefore rest on a handful of resolved links, not on the size of the web.

![Fig. 4. Every route between the two compounds of each final pair: shared target genes (boxes), shared CYP enzymes (purple) and shared pathways (grey dots), with link shape giving the direction of effect and box colour saying whether the two compounds push the gene the same way, opposite ways or unknown. One panel per pair; the footer of each panel counts how many shared genes have a direction on both sides.](figures/fig4_pair_paths.png)

**Levorphanol + phencyclidine** (narcotic / psychotropic, score 0.69, potentiation hypothesis, literature supports): Both compounds act at the NMDA receptor and the direction layer finds both blocking it (GRIN1, GRIN2A, GRIN2B). Levorphanol blocks NMDA-receptor-mediated neurotoxicity in cultured mouse cortical neurons; phencyclidine is a canonical NMDA channel blocker. No study of the two given together was located, and the levorphanol evidence is mouse neurons in vitro, not humans. The direction calls rest on PubChem assay mode with as little as one active call per gene, so this is the thinnest evidence of the six pairs (PMID 3039122).

**LSD (lysergide) + mianserin** (psychotropic / psychiatric, score 0.53, attenuation hypothesis, literature supports): A 5-HT2A antagonist blunts LSD in humans—ketanserin given before 100 ug LSD almost fully blocked the acute subjective response, and ketanserin 40 mg given 1 h after 100 ug LSD cut the duration of subjective effects from 8.5 h to 3.5 h without changing LSD pharmacokinetics. Mianserin is a 5-HT2A antagonist but was not the drug tested. The shared MeSH label 'Serotonin Antagonists' is contradicted by the direction verdict (attenuation), because MeSH lists LSD as both agonist and antagonist—there the caveat is about the coarseness of class labels (PMID 30355445; PMID 36342343).

**LSD (lysergide) + aripiprazole** (psychotropic / psychiatric, score 0.50, attenuation hypothesis, literature supports): Same ketanserin evidence as above. Aripiprazole is a 5-HT2A antagonist/partial agonist but was not the drug tested. The evidence supports the direction verdict at class level only (PMID 30355445; PMID 36342343).

**Psilocin + mianserin** (psychotropic / psychiatric, score 0.48, mixed verdict, literature supports): Ketanserin evidence is for LSD rather than psilocin; both act as 5-HT2A agonists, so the antagonism is expected at the receptor level but was not tested for this pair. The pair is mixed overall: psilocin activates 5-HT2A while mianserin blocks it (pointing to attenuation), but other shared genes point the other way (PMID 30355445; PMID 36342343).

**MDMA + sertraline** (psychotropic / psychiatric, score 0.47, attenuation hypothesis, literature supports): SSRI pretreatment reduces MDMA effects—citalopram 40 mg iv before 1.5 mg/kg MDMA attenuated most psychological effects and all cardiovascular/vegetative effects except body temperature, and paroxetine 20 mg/day for 3 days before 100 mg MDMA markedly decreased physiological and subjective effects despite about 30% higher MDMA plasma levels. MDMA is a transporter substrate/releaser, so blocking SLC6A4 blocks MDMA rather than adding to it. This row read 'contradicts' until the direction layer gained a third category; with the binary label the verdict was 'potentiation', the opposite of the human data. It now reads 'attenuation' and agrees with these studies (PMID 10731626; PMID 11106307; PMID 17890444).

**Cocaine + mazindol** (narcotic / psychotropic, score 0.45, potentiation hypothesis, no literature): No human interaction study was located for this pair. Both are monoamine reuptake inhibitors (blockers), so addition is a mechanistic hypothesis only. Two caveats apply: both compounds are classified as Dopamine Uptake Inhibitors and the direction layer agrees they act the same way, so the pair is far less cross-mechanism than the differing source arms suggest; and every shared target gene is a hub gene, so the no-hub run finds zero shared targets and its place in the robust set rests on the pathway term alone, where the narrower compound has only 9 pathways and all are shared, giving a Jaccard of 1.0 that carries no information. This is the only final pair with no literature at all.

### 5.4 Validation

The pair score was tested against a reference list of 60 documented interacting pairs (46 pharmacodynamic, 14 metabolic; Fig. 5). The metric is AUROC of documented pairs versus all other scored pairs; other pairs include unknown interactions, so the AUROC is conservative. The enzyme layer is drug-label-based, and the reference list is also label-based, so the PK validation of the full score is not independent; quote `score_noenzyme` as the independent test.

Using the score without the enzyme layer (independent test): serotonergic, MAOI, and QT pairs AUROC 0.76 (n=18); metabolic pairs with official sources and no piperonyl butoxide AUROC 0.80 (n=7, p=0.0027); additive-sedation pairs (opioid or barbiturate + benzodiazepine) AUROC 0.41 (n=28), at or below chance because the two drugs act on different receptors. Adding the enzyme layer lifts those same two subsets to 0.86 (serotonergic/MAOI/QT) and 0.92 (metabolic). The all-pairs figures differ: all 14 metabolic pairs give 0.86 on the no-enzyme score, against 0.80 for the 7 with official sources—printed bare, those two read as one number stated twice. The seven piperonyl-butoxide pairs hold the PK result down, not up: dropping them raises PK AUROC from 0.83 to 0.92, but without them PK has only 7 pairs and the estimate is unstable.

![Fig. 5. Answer-key test. Each dot is a documented interacting pair (60 pairs; filled dot = official source found, hollow = weak or no source); its position is where our score ranks it among all 1128 pairs (100% = highest). Blue = metabolic, orange = pharmacodynamic.](figures/fig5_validation_ranks.png)

The score finds shared-target and metabolic overlap, not every interaction: serotonergic, MAOI, and QT pairs rank well (AUROC 0.76 without the enzyme layer, n=18), metabolic pairs with official sources rank well (0.80, n=7), but additive-sedation pairs rank at or below chance (0.41, n=28) because the two drugs act on different receptors. The enzyme layer lifts the same subsets to 0.86 and 0.92, but is partly circular.

That blind spot is repaired, outside the score, by the pharmacological class layer. MeSH pharmacological classes were pulled from PubChem for every compound (43/49 compounds). An IDF-weighted Jaccard of the two class sets fails on the blind spot: opioids are classed as Narcotics/Analgesics, Opioid and benzodiazepines as GABA Modulators/Hypnotics and Sedatives, so the two groups share no class either (sedation pairs AUROC 0.55). A pre-specified rule—both compounds carry a class from a fixed CNS-depressant list—reaches sedation-pairs AUROC 0.98 (p < 1e-99, n=28) against 0.37 for the main score on the same pairs. Three things must be said: it is partly circular by construction (the sedation pairs are in the answer key because a regulator issued a class-level warning), it is specific not a blanket (flags 66 of 1128 pairs, 5.9%, and does nothing outside its target: PD pairs other than sedation AUROC 0.48, PK pairs 0.48—both chance), and the pre-specified list has a flaw ("Anti-Anxiety Agents" is an indication class, not a depressant mechanism, and pulls fluvoxamine into the flagged set; a post-hoc variant without that class flags 55 pairs and still catches all 28 sedation pairs; the pre-specified rule stays primary).

The rule flags 38 further pairs beyond the answer key: 21 trivial (same arm), 6 reportable as the concrete face of the blind spot (all an opioid plus phenobarbital, three sharing zero target genes and scoring 0.00), and 11 our own false positives (all contain fluvoxamine, flagged only because of "Anti-Anxiety Agents"). The six opioid + phenobarbital pairs are hypotheses of the "may become stronger" type, are NOT part of the frozen final pairs, and were never selected by the rules.

| pair | classes | shared target genes | main score |
|---|---|---|---|
| methadone + phenobarbital | narcotic + psychotropic | 6 | 0.04 |
| fentanyl + phenobarbital | narcotic + psychotropic | 3 | 0.01 |
| codeine + phenobarbital | narcotic + psychotropic | 2 | 0.01 |
| dextropropoxyphene + phenobarbital | narcotic + psychotropic | 0 | 0.00 |
| levorphanol + phenobarbital | narcotic + psychotropic | 0 | 0.00 |
| pethidine + phenobarbital | narcotic + psychotropic | 0 | 0.00 |

### 5.5 Individual differences

Fig. 6 shows genes with pharmacogenomic evidence per compound. Twenty-three compounds have ClinPGx evidence; 21 pass the guideline, label, or pharmacogene-family filter. CYP2D6 is the dominant gene, with guidelines for most antipsychotics, SSRIs, and codeine. Because many top enzyme-mechanism pairs involve a CYP2D6 inhibitor and a CYP2D6 substrate, a person's genotype (poor vs. ultrarapid metaboliser) and phenoconversion by the inhibitor could make the same pair more or less hazardous. Illicit substances are mostly absent from ClinPGx, which is a data gap, not evidence of no variation. This is a hypothesis, not clinical advice.

![Fig. 6. Individual differences. Dark cells mark genes for which a dosing guideline (CPIC, DPWG or CERSI) or a drug-label annotation exists; lighter cells are ClinPGx clinical annotations of high, moderate or low evidence. 23 compounds have ClinPGx evidence.](figures/fig6_pgx_matrix.png)

CYP2D6 is the dominant gene; Table 3 lists the 11 compounds with a dosing guideline.

**Table 3. Compounds with a dosing guideline (CPIC, DPWG or CERSI).** Drug-label annotations and clinical annotations are in the full 98-row table, `report/tables/table_pgx_full.md`.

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

No disease-gene overlap survived multiple-testing correction. Three GEO series were analysed (GSE174409 opioid use disorder, GSE87194 schizophrenia, GSE101521 major depressive disorder); the schizophrenia set had no gene passing FDR <= 0.05. At the pair level, 55 of 3584 pair x context tests had p < 0.05 (about 179 expected by chance), but pair tests are not independent and these p-values are not evidence. Individual genes can be named descriptively (ADRA2A, HTR1A in opioid use disorder nucleus accumbens), but no pair-level association was found.

## Limitations

This analysis mixes species: human is primary, but mouse and rat genes were used to decide eligibility (rodent-only data would otherwise exclude compounds such as PMA), and genes from other species are compared by symbol only, an approximation. Identifier mapping is ambiguous: INCB list rows are not unique compounds, the lists differ from national legal lists and from all clinically used psychiatric drugs, and unmatched or ambiguous PubChem links were excluded rather than guessed. In the final pool all 49 scored compounds resolve to exactly one CID, so the rule cost nothing, but the ambiguity is real for the broader pool.

There is no experimental validation. The outputs are computational hypotheses derived from public databases; they do not establish clinical effects, are not validated antidotes or therapies, and must not be used for medical decisions or for responding to poisoning. No combination or dose was searched, ranked, or reported for its capacity to increase toxicity: "stronger" here means a larger predicted overlap of molecular targets, nothing more.

Database coverage is biased toward well-studied compounds. ChEMBL holds no curated mechanism row for LSD, psilocin, phencyclidine, or mianserin (mianserin is an approved phase-4 drug, so the gap is database coverage rather than the compounds being illicit). CTD curation depends on how much each chemical has been studied, so cocaine, clozapine, and deltamethrin get more genes than rarely studied ones. The CTD batch query is behind a bot check that was not bypassed; the user downloaded the data manually under the non-commercial terms, so CTD is used (732 curated human rows for 44 compounds, tier 2) but automated access failed. CTD genes are "chemical-related genes," not necessarily binding targets, and only direct interactions were scored (3545 expression-only rows set aside; the filter is a precaution, not decisive: adding them back as tier 3 changes the ranking very little, Spearman 0.988, and does not change validation).

Several thresholds are the authors' choice, not from the literature: the gene-availability cut-offs (one database >= 10 genes and the other >= 5), the structure-clustering cuts (0.7 for INCB, 0.8 for psychiatric), the maximum two per cluster, the 10 uM potency filter, the FDR <= 0.05 and |log2FC| >= 1 cut-offs for disease genes, the robust cut-off (top 100), and the score weights. No sensitivity analysis was run over the robust cut-off. The reference list was verified against publisher records (Crossref, NCBI E-utilities) on 2026-12-15, but full texts of PubMed-only references were read at abstract level only. Two stored URLs were dead (the 2016 Drug Safety Communication, now archived at HTTP 404; the FDA CYP2D6 page, HTTP 404); live replacements are cited with the access date. Two defects were found by reading the source documents: three QT pairs cited a methadone label that names neither of their drugs (repaired on 2026-12-15 by re-citing each from the most relevant label), and four US chlorpromazine labels contain no QT, torsades, or ECG statement at all, so chlorpromazine's QT attribution rests on the CELEXA label naming it.

Pharmacodynamic pairs were not detected by the score. The AUROC for pharmacodynamic pairs is 0.56 (all) and 0.41 for additive-sedation pairs specifically (n=28, opioid or barbiturate + benzodiazepine), at or below chance, because the two drugs act on different receptors and the score asks only whether they share a gene. Only a human-curated pharmacological-class layer recovers these (AUROC 0.98 on the same sedation pairs), and that layer is partly circular with the answer key and specific to one blind spot. Two layers were queried and rejected as negative results: openFDA FAERS (only 22/49 compounds covered, PD similarity AUROC 0.53, confounded by co-reporting, Spearman 0.69; not used in the score) and AOP-Wiki (queried twice—by stressor, rejected on coverage with only 11/49 compounds registered and no narcotic; by MIE gene, 41/49 compounds but its four effect-level candidates were all rejected on direction of effect, so usable yield is zero pairs; neither route recovered the sedation blind spot). The never-collected resources (BindingDB, LINCS, ClinicalTrials.gov) are listed as future work.

The pathway layer did not improve pharmacodynamic pairs: shared pathways are generic CNS terms (neuroactive ligand-receptor interaction, serotonergic synapse) and carry no pair-specific signal. Cheng, Kovács, and Barabási (2019, Nat Commun 10:1197) report that shared targets do not predict therapeutic drug combinations; our score is a hypothesis-prioritisation tool, not a validated predictor.

## Conclusion

Six cross-class compound pairs were identified as computational hypotheses for possible interaction, selected by four stated rules from 1128 scored pairs. Two are potentiation candidates (levorphanol + phencyclidine, both NMDA antagonists; cocaine + mazindol, both monoamine reuptake inhibitors, though near-trivial in mechanism), three are attenuation candidates (LSD + mianserin, LSD + aripiprazole, MDMA + sertraline—all supported by human studies of the same mechanism), and one is mixed (psilocin + mianserin). The score validates metabolic (CYP) interactions and serotonergic/MAOI/QT pairs but fails on additive-sedation pairs, a blind spot repaired only by a separately reported, partly circular pharmacological-class layer. These pairs are hypotheses for follow-up, not clinical guidance. They would be falsified by a controlled study of the specific pair showing no interaction, or by direction-annotated activity data showing the two compounds act on the same target in opposite directions.

## References

1. Rivals I, Personnaz L, Taing L, Potier MC. Enrichment or depletion of a GO category within a class of genes: which test? Bioinformatics. 2007;23(4):401-407. doi:10.1093/bioinformatics/btl633
2. Benjamini Y, Hochberg Y. Controlling the false discovery rate: a practical and powerful approach to multiple testing. J R Stat Soc Series B Stat Methodol. 1995;57(1):289-300. doi:10.1111/j.2517-6161.1995.tb02031.x
3. Judson RS, Houck KA, Martin MT, Richard AM, Knudsen TB, et al. Editor's Highlight: Analysis of the effects of cell stress and cytotoxicity on in vitro assay activity across a diverse chemical and assay space. Toxicol Sci. 2016;152(2):323-339. doi:10.1093/toxsci/kfw092
4. Cheng F, Kovacs IA, Barabasi AL. Network-based prediction of drug combinations. Nat Commun. 2019;10:1197. doi:10.1038/s41467-019-09186-x
5. Sparck Jones K. A statistical interpretation of term specificity and its application in retrieval. J Doc. 1972;28(1):11-21. doi:10.1108/eb026526
6. Davis AP, Wiegers TC, Sciaky D, et al. Comparative Toxicogenomics Database: update 2027. Nucleic Acids Res. Published online 2026 Oct 23. doi:10.1093/nar/gkag1041. PMID 42922360.
7. Choi DW, Peters S, Viseskul V. Dextrorphan and levorphanol selectively block N-methyl-D-aspartate receptor-mediated neurotoxicity on cortical neurons. J Pharmacol Exp Ther. 1987;242(2):713-720. PMID 3039122.
8. Preller KH, Burt JB, Ji JL, et al. Changes in global and thalamic brain connectivity in LSD-induced altered states of consciousness are attributable to the 5-HT2A receptor. eLife. 2018;7:e35082. doi:10.7554/eLife.35082. PMID 30355445.
9. Becker AM, Klaiber A, Holze F, et al. Ketanserin reverses the acute response to LSD in a randomized, double-blind, placebo-controlled, crossover study in healthy participants. Int J Neuropsychopharmacol. 2023;26(2):97-106. doi:10.1093/ijnp/pyac075. PMID 36342343.
10. Holze F, Vizeli P, Ley L, et al. Acute dose-dependent effects of lysergic acid diethylamide in a double-blind placebo-controlled study in healthy subjects. Neuropsychopharmacology. 2021;46(3):537-544. doi:10.1038/s41386-020-00883-6. PMID 33059356.
11. Liechti ME, Baumann C, Gamma A, Vollenweider FX. Acute psychological effects of MDMA are attenuated by the serotonin uptake inhibitor citalopram. Neuropsychopharmacology. 2000;22(5):513-521. PMID 10731626.
12. Liechti ME, Vollenweider FX. The serotonin uptake inhibitor citalopram reduces acute cardiovascular and vegetative effects of MDMA in healthy volunteers. J Psychopharmacol. 2000;14(3):269-274. PMID 11106307.
13. Farre M, Abanades S, Roset PN, et al. Pharmacological interaction between MDMA (ecstasy) and paroxetine: pharmacological effects and pharmacokinetics. J Pharmacol Exp Ther. 2007;323(3):954-962. doi:10.1124/jpet.107.129056. PMID 17890444.
14. Tancer M, Johanson CE. The effects of fluoxetine on the subjective and physiological effects of MDMA in humans. Psychopharmacology (Berl). 2007;189(4):565-573. doi:10.1007/s00213-006-0576-z. PMID 17047932.

Database citations (retrieval dates from provenance_log.csv): PubChem (NIH/NLM), PUG REST and PUG-View, accessed 2026-12-13 and 2026-12-14. ChEMBL (EMBL-EBI), accessed 2026-12-14. STRING (EMBL-EBI), enrichment against KEGG, Reactome and WikiPathways, accessed 2026-12-14. NCBI Gene, accessed 2026-12-14. ClinPGx (formerly PharmGKB), API api.clinpgx.org/v1, accessed 2026-12-14. CTD (Comparative Toxicogenomics Database), Batch Query, downloaded manually by the user under the non-commercial terms, accessed 2026-12-14. GEO (NCBI), GSE174409, GSE87194, GSE101521, accessed 2026-12-14. PubMed / NCBI E-utilities, accessed 2026-12-14. FDA drug labels and DailyMed (NLM), accessed 2026-12-14 and 2026-12-15. INCB Yellow and Green Lists of internationally controlled substances. WHO ATC classification, groups N05A and N06A. WHO Prequalification, Vector Control Products assessment of piperonyl butoxide, 8 June 2021, accessed 2026-12-14. AOP-Wiki, public JSON API, queried 2026-12-14 (not used in any result).
