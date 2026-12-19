# Compound Interaction Candidates from Public Databases: A Cross-Database Mining Study

## Abstract

Which pairs of controlled narcotics, psychotropics, psychiatric drugs, and pesticides may interact—strengthening or weakening each other's effects—was investigated by mining twelve public databases. Compounds were selected by a reproducible rule (49 entered, 48 scored, 1128 pairs), target genes and pathways were extracted from ChEMBL, PubChem BioAssay, STRING, CTD, and ClinPGx, and pairs were ranked by weighted Jaccard overlap with an enzyme-mechanism term. Four freeze rules (robust, cross-class, evidence from ≥2 databases, direction of effect known) yielded six final candidate pairs. The outputs are computational hypotheses, not validated interactions; no combination was searched for toxicity.

## 1. Introduction

Psychoactive and controlled compounds can interact with neurotoxic or psychiatric adverse-effect drugs, yet most documented pairs are known only through regulatory class warnings rather than systematic screening. This project asks which compound pairs, drawn from controlled-substance, psychiatric-drug, and pesticide lists, share enough molecular targets or pathways to be plausible interaction candidates, and whether each combination may become stronger or weaker.

## 2. Data sources

Twelve public sources were used: INCB Yellow/Green Lists (compound pool), WHO ATC N05A/N06A (psychiatric-drug pool), PubChem (CIDs, BioAssay, MeSH pharmacological classification), NCBI Gene (species), ChEMBL (curated bioactivity), STRING (protein network and enrichment), CTD (curated chemical-gene interactions), ClinPGx (enzyme/PGx records), GEO (disease gene sets), PubMed (literature verification), FDA/DailyMed labels, and WHO documents. Two tested layers—openFDA FAERS and AOP-Wiki—were rejected (see Section 6).

Compounds were selected by a rule-based funnel (Fig. 1): from 320 INCB records, 319 single compounds were filtered by data availability (≥10 genes in one database and ≥5 in another) and structure diversity (Morgan fingerprint, Tanimoto 0.7, max two per group) to 28; WHO ATC N05A/N06A yielded 12; a pesticide list yielded 9. The final 49 were scored as 48 (cyphenothrin lacked a human target gene), producing 1128 pairs. Target-gene rows totalled 1950 (ChEMBL 531 tier 1; PubChem BioAssay 1326 tier 1, 93 tier 2); pathway rows (STRING enrichment, KEGG/Reactome/WikiPathways, FDR ≤ 0.05, ≥2 genes) totalled 2503 (Table 1, Fig. S1).

![Fig. 1. Flow chart of the rule-based selection of 49 compounds from three pools (INCB controlled substances, WHO ATC N05A/N06A psychiatric drugs, a pesticide list). Each step is a data-availability or structure-diversity filter.](figures/fig1_selection_funnel.png)

**Take-away:** 320 INCB records shrink to 28 after data-availability and structure-diversity filters; most compounds have too little bioactivity data, and capping at two per structure family prevents one chemical family from dominating.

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

**Table 1. Records extracted per database and entity type.**

![Fig. S1. Records extracted per database and entity type (1950 gene rows from ChEMBL and PubChem BioAssay, 2503 pathway rows from STRING enrichment).](figures/figS1_data_coverage.png)

**Take-away:** The evidence is not spread evenly across the sources—gene rows from ChEMBL and PubChem BioAssay dominate the compound profiles, while the enzyme and pathway layers are much smaller. How much has been measured, not biology, is what makes some compounds easier to pair than others.

## 3. Linking method

Compounds were identified by INCB codes and PubChem CIDs; those without a confirmed CID were excluded (cost: none—all 49 resolve to one CID). Genes were compared by upper-cased official human symbol; rodent genes were collapsed to the human symbol and flagged.

Evidence tiers and weights were: tier 1 (experimental or expert-curated, e.g. ChEMBL pChEMBL ≥ 5, PubChem potency ≤ 10 µM, ClinPGx guideline/label), weight 1.0; tier 2 (literature text mining or derived, e.g. CTD curated interactions, STRING enrichment), weight 0.6; tier 3 (predicted/neighbour expansion), weight 0.3. PubChem BioAssay actives with potency ≤ 10 µM were tier 1; active without potency tier 2; potency > 10 µM was dropped as a cytotoxicity control (Judson et al. 2016).

For compounds A and B, per level L in {target, pathway}:

```
w_X(e) = evidence_weight(tier) x IDF(e),   IDF(e) = ln(N / df(e)) / ln(N)
wJaccard_L(A,B) = sum_e min(w_A(e), w_B(e)) / sum_e max(w_A(e), w_B(e))
```

```
score = 0.4 x wJaccard_target + 0.3 x wJaccard_pathway + 0.3 x M
```

M is the mechanism term: 1.0 if one compound inhibits an enzyme that metabolises the other, 0.5 if both are substrates of one enzyme, else 0. Enzyme data came from ClinPGx (substrate_of, tier 1–2) and tier-1 activity on the five CYP-panel isoforms (CYP1A2, 2C9, 2C19, 2D6, 3A4). Weights were renormalised over existing layers (target 0.571, pathway 0.429) when no mechanism was documented; where one existed, score = 0.7 × score_base + 0.3 × M. A missing mechanism never lowers a pair (no data ≠ no interaction); `score_noenzyme` is the independent, enzyme-free score.

The hypergeometric tail probability (equivalent to Fisher's exact test; Rivals et al. 2007) was computed per pair and corrected by the Benjamini-Hochberg procedure (Benjamini & Hochberg 1995) over all pairs. The gene universe is the union of observed genes (~400, pharmacologically biased), making p-values optimistic; ranks and the no-hub run are the primary outputs. The "no-hub" run removed entities present in ≥25% of compounds (25 hub genes, including HTR2A and CYP2D6). A pair was **robust** if it appeared in the top 100 of both runs—this is a rank-stability test, not a significance test, fixed before any pair was examined (about the top 9% of 1128 pairs; the same order as the 77 pairs passing FDR < 0.05 in the no-hub run).

Direction of effect (activates / blocks / releases) was annotated for the shared genes of the top 12 robust cross-class pairs only, using curated FDA-label rows, ChEMBL mechanism, and PubChem assay mode. Sources: (0) hand-curated rows with verbatim document quotes, (1) ChEMBL action_type, (2) PubChem assay mode. The three categories matter: MDMA is a transporter substrate/releaser, so an SSRI blocking SLC6A4 stops MDMA rather than adding to it. Two directions combine as stated: activates+activates, blocks+blocks, releases+releases = same; activates+blocks and blocks+releases = opposite; activates+releases = unresolved. A pair without at least one shared gene whose direction is known for both compounds cannot be called stronger or weaker, which is the question asked. Because direction was annotated only for the top 12, the fourth freeze rule selects from within those 12.

## 4. Results

### 4.1 Overview

Of 1128 scored pairs, 325 had target-overlap FDR < 0.05 (all genes) and 77 in the no-hub run; 82 were robust (top 100 in both runs), and 40 of those crossed compound classes. The 12 strongest cross-class robust pairs (Fig. 2) are led by levorphanol + phencyclidine (score 0.686, 8 shared targets, 49 pathways) and LSD + mianserin (0.526, 16 targets, 36 pathways). Shared-gene evidence separates metabolic (CYP) pairs well but is at chance level for pharmacodynamic pairs (see 5.4).

![Fig. 2. The 12 strongest candidate pairs between different compound classes (of 40 that stay in the top 100 with and without hub genes), with the number of shared genes and pathways and example shared genes. Candidates, not confirmed interactions.](figures/fig2_top_pairs.png)

**Take-away:** The top pairs are explained by recognisable shared targets (NMDA-receptor genes GRIN* for levorphanol + phencyclidine; monoamine transporters SLC6A2/3/4 for cocaine + mazindol; serotonin, dopamine and adrenergic receptors for LSD or DMT + mianserin). Some pairs rest on unusual genes (e.g. carbonic anhydrases) and need a literature check before being called final.

### 4.2 Final pairs

Four selection rules, applied in order, yielded the frozen six (Table 2): (1) robust—top 100 in both runs; (2) cross-class—the two compounds come from different arms; (3) evidence—score ≥ 0.1 and shared entities from ≥2 databases; (4) direction known—at least one shared target gene with established direction for both compounds. Funnel: 1128 → 82 robust → 40 cross-class → 40 evidence → 9 direction known → 6 frozen.

![Fig. 3. Evidence behind each final pair. The left panel splits the shared target genes by direction of effect: blue = both compounds activate or both block the gene product (effects may add), orange = one activates and the other blocks (effects may cancel), grey = the direction could not be established for at least one of the two. The right panel counts shared pathways, for which no direction is available.](figures/fig3_evidence_breakdown.png)

**Take-away:** Grey dominates every bar: for most shared genes the direction of effect is unknown—this is the main limitation of the analysis and must be stated, not hidden. Where colours are readable, they split the final pairs into potentiation candidates (levorphanol + phencyclidine, cocaine + mazindol), attenuation candidates (LSD + mianserin, LSD + aripiprazole, mdma + sertraline), and mixed (psilocin + mianserin). Orange means one compound activates the gene product and the other blocks it.

**Table 2. Final compound pairs.** All rows are computational hypotheses, not validated interactions. 'same dir.' / 'opposite' / 'unknown' count the shared target genes whose direction of effect could be established for both compounds; 'unknown' is the dominant category and is the main limitation of this analysis. 'shared pharm. class' is a triviality check: the pairs were required to come from different source arms, but an arm is an administrative label, so a pair that also shares a MeSH pharmacological class is less cross-mechanism than its arms suggest.

| rank | pair | classes | score | shared targets | shared pathways | DBs | same dir. | opposite | unknown | direction verdict | shared pharm. class | literature |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | levorphanol + phencyclidine | narcotic / psychotropic | 0.69 | 8 | 49 | 5 | 3 | 0 | 5 | potentiation (hypothesis) | - | supports |
| 2 | LSD (lysergide) + mianserin | psychotropic / psychiatric | 0.53 | 16 | 36 | 7 | 0 | 1 | 15 | attenuation (hypothesis) | Serotonin Antagonists | supports |
| 3 | LSD (lysergide) + aripiprazole | psychotropic / psychiatric | 0.50 | 23 | 39 | 7 | 0 | 1 | 22 | attenuation (hypothesis) | - | supports |
| 4 | psilocin + mianserin | psychotropic / psychiatric | 0.48 | 14 | 34 | 7 | 1 | 4 | 9 | mixed (some targets add, some cancel) | - | supports |
| 5 | mdma + sertraline | psychotropic / psychiatric | 0.47 | 18 | 35 | 7 | 0 | 3 | 15 | attenuation (hypothesis) | - | supports |
| 6 | cocaine + mazindol | narcotic / psychotropic | 0.45 | 4 | 9 | 6 | 3 | 0 | 1 | potentiation (hypothesis) | Dopamine Uptake Inhibitors | none |

**Table 2 footnotes (table content, not body text):**

| pair | caveat |
|---|---|
| LSD (lysergide) + mianserin | SHARED CLASS LABEL: both compounds are classified as Serotonin Antagonists, but the direction layer finds 'attenuation (hypothesis)', so the shared label does not mean a shared mechanism. |
| mdma + sertraline | SUBSTRATE/RELEASER PAIR: mdma is carried by the transporter and reverses it rather than blocking it, so a blocker of that transporter STOPS it instead of adding to it. Three human studies confirm this. |
| cocaine + mazindol | SAME MECHANISM CLASS: both compounds are classified as Dopamine Uptake Inhibitors, and the direction layer agrees they act the same way, so this pair is far less cross-mechanism than its differing source arms suggest. |
| cocaine + mazindol | ROBUSTNESS CAVEAT: every shared target gene is a hub gene: the no-hub run finds zero shared targets for this pair, so its place in the robust set rests on the pathway term alone; the pathway overlap is degenerate (Jaccard 1.0 carries no information). |

**Table 2 literature (table content, not body text):**

| pair | literature |
|---|---|
| levorphanol + phencyclidine | literature supports this (mechanism-level in animal tissue (not this pair in humans)): Both compounds act at the NMDA receptor and our direction layer finds both BLOCKING it (GRIN1, GRIN2A, GRIN2B) [PMID 3039122]. |
| LSD (lysergide) + mianserin | literature supports this (class-level (not these two drugs)): A 5-HT2A antagonist blunts LSD in humans: ketanserin given before 100 µg LSD almost fully blocked the acute subjective response; ketanserin 40 mg given 1 h after 100 µg LSD cut the duration of subjective effects from 8.5 h to 3.5 h without changing LSD pharmacokinetics [PMID 30355445; PMID 36342343]. |
| LSD (lysergide) + aripiprazole | literature supports this (class-level (not these two drugs)): Same ketanserin evidence as above [PMID 30355445; PMID 36342343]. |
| psilocin + mianserin | literature supports this (class-level (not these two drugs)): Ketanserin evidence is for LSD rather than psilocin; both act as 5-HT2A agonists so the antagonism is expected at the receptor level but was not tested for this pair [PMID 30355445; PMID 36342343]. |
| mdma + sertraline | literature supports this (human studies of the same mechanism): SSRI pretreatment REDUCES MDMA effects: citalopram 40 mg iv before 1.5 mg/kg MDMA attenuated most psychological effects; paroxetine 20 mg/day for 3 days before 100 mg MDMA markedly decreased physiological and subjective effects despite ~30% higher MDMA plasma levels [PMID 10731626; PMID 11106307; PMID 17890444]. |
| cocaine + mazindol | no human study found: No human interaction study was located for this pair; both are monoamine reuptake inhibitors (blockers), so addition is a mechanistic hypothesis only. |

### 4.3 One paragraph per final pair

![Fig. 4. Every route between the two compounds of each final pair: shared target genes (boxes), shared CYP enzymes (purple) and shared pathways (grey dots), with link shape giving the direction of effect and box colour saying whether the two compounds push the gene the same way, opposite ways or unknown. One panel per pair; the footer of each panel counts how many shared genes have a direction on both sides.](figures/fig4_pair_paths.png)

**Take-away:** The web looks dense, but across the six pairs only 16 of 83 shared (pair, gene) links have a direction on both sides. The verdicts rest on a handful of resolved links, not on the size of the web; the per-panel footers give that count pair by pair. Dark blue boxes (same direction) support potentiation; orange-red (opposite direction) supports attenuation.

**Levorphanol + phencyclidine (potentiation, hypothesis).** Both compounds are NMDA-receptor antagonists: levorphanol blocks NMDA-receptor-mediated neurotoxicity in cultured mouse cortical neurons (PMID 3039122), and phencyclidine is the canonical NMDA channel blocker. The direction layer finds both blocking GRIN1, GRIN2A, and GRIN2B (same direction, 3 genes). Five shared genes remain unknown. Shared pathways include neuroactive ligand-receptor interaction. This is the thinnest evidence of the six pairs: the direction calls rest on PubChem assay mode with as little as one active call per gene, and no human study of the two given together was located. The verdict is a computational hypothesis, not an established interaction.

**LSD (lysergide) + mianserin (attenuation, hypothesis).** LSD activates 5-HT2A while mianserin blocks it, so the 5-HT2A route points to attenuation (opposite direction on HTR2A, 1 gene resolved opposite). The shared class label 'Serotonin Antagonists' is contradicted by the direction verdict: MeSH lists LSD as both agonist and antagonist, so the shared label reflects coarse classification rather than mechanism. Fifteen of 16 shared genes have unknown direction. Human studies support the mechanism at class level: ketanserin (a 5-HT2A antagonist) given before 100 µg LSD almost fully blocked the acute subjective response, and given 1 h after cut the duration from 8.5 h to 3.5 h without changing LSD pharmacokinetics (PMID 30355445; PMID 36342343). Mianserin was not the drug tested, so this is mechanism-level, not drug-level, confirmation.

**LSD (lysergide) + aripiprazole (attenuation, hypothesis).** Same 5-HT2A mechanism as above: LSD activates, aripiprazole is a 5-HT2A antagonist/partial agonist (opposite direction, 1 gene). Twenty-two of 23 shared genes have unknown direction. The ketanserin evidence (PMID 30355445; PMID 36342343) supports the receptor-level antagonism at class level. Aripiprazole was not the drug tested. CYP2D6 is also shared: LSD inhibits CYP2D6, which metabolises aripiprazole, so a metabolic potentiation of aripiprazole exposure is a separate hypothesis (score 0.50, score without enzyme layer 0.284).

**Psilocin + mianserin (mixed).** Psilocin activates 5-HT2A; mianserin blocks it—opposite direction on 4 shared genes. One shared gene pushes the same way. Nine shared genes are unknown. The verdict is mixed: some targets add, some cancel. Ketanserin evidence (PMID 30355445; PMID 36342343) is for LSD rather than psilocin, but both are 5-HT2A agonists, so antagonism is expected at the receptor level. CYP2D6 is also shared: psilocin inhibits CYP2D6, which metabolises mianserin (score 0.48, score without enzyme layer 0.253).

**Mdma + sertraline (attenuation, hypothesis).** This pair carries a substrate/releaser flag: MDMA is carried by the serotonin transporter SLC6A4 and reverses it, so an SSRI blocking that transporter stops MDMA rather than adding to it. Three human studies confirm exactly this mechanism: citalopram attenuated most psychological and cardiovascular effects of MDMA (PMID 10731626; PMID 11106307); paroxetine 20 mg/day for 3 days before 100 mg MDMA markedly decreased physiological and subjective effects despite ~30% higher MDMA plasma levels (PMID 17890444). Under the earlier binary activates/blocks label the verdict was 'potentiation', the opposite of the human data; the three-category direction layer corrects this to 'attenuation', which agrees with the studies. Fifteen of 18 shared genes have unknown direction. CYP2D6 and CYP2C19 are also shared (sertraline inhibits both, MDMA is a substrate of both).

**Cocaine + mazindol (potentiation, hypothesis).** Both compounds are dopamine reuptake inhibitors (blockers): the direction layer finds both blocking SLC6A2, SLC6A3, and SLC6A4 (same direction, 3 genes), with one gene unknown. Both are classified as Dopamine Uptake Inhibitors in MeSH, and the direction layer agrees they act the same way, so this pair is far less cross-mechanism than its differing source arms (narcotic vs psychotropic) suggest. No human interaction study was located. A robustness caveat applies: every shared target gene is a hub gene (≥25% of compounds), so the no-hub run finds zero shared targets for this pair, and its place in the robust set rests on the pathway term alone, where the Jaccard is 1.0 (the narrower compound has only 9 pathways, all shared)—a degenerate value that carries no information. This pair is kept in the frozen set with all three weaknesses stated, because changing a selection criterion after seeing the pairs it produces is exactly the practice this project avoids elsewhere.

### 4.4 Validation against documented interactions

The score was validated against 60 documented interacting pairs (14 metabolic, 46 pharmacodynamic; Fig. 5). AUROC of documented pairs versus all other scored pairs (other pairs include unknown interactions, so AUROC is conservative; 0.5 = chance) was computed with the independent `score_noenzyme` and with the full `score` (which includes the partly circular enzyme layer).

![Fig. 5. Answer-key test. Each dot is a documented interacting pair (60 pairs; filled dot = official source found, hollow = weak or no source); its position is where our score ranks it among all 1128 pairs (100% = highest). Blue = metabolic, orange = pharmacodynamic.](figures/fig5_validation_ranks.png)

**Take-away:** Using the score WITHOUT the enzyme layer (an independent test): serotonergic, MAOI and QT pairs AUROC 0.76 (n=18); metabolic pairs with official sources and no piperonyl butoxide AUROC 0.80 (n=7, p=0.0027); additive-sedation pairs (opioid or barbiturate + benzodiazepine) AUROC 0.41 (n=28), at or below chance because the two drugs act on different receptors. Adding the enzyme layer (drug-label-based, so partly circular with the answer key) lifts those same two subsets to 0.86 (serotonergic/MAOI/QT) and 0.92 (metabolic). ALWAYS print the subset and its n beside an AUROC.

On the independent score, metabolic pairs (all 14) gave AUROC 0.86 (p=1e-06); the 7 with official sources and no piperonyl butoxide gave 0.80 (p=0.0027). The 7 piperonyl butoxide pairs hold the PK result down (dropping them raises AUROC from 0.83 to 0.92 on the full score) but have the weakest sources; without them PK has only 7 pairs and the estimate is unstable. Pharmacodynamic pairs split sharply: the 18 serotonergic/MAOI/QT pairs gave AUROC 0.76 on the independent score and 0.86 on the full score (p=1.1e-07); the 28 additive-sedation pairs gave AUROC 0.41 (independent) and 0.37 (full score)—at or below chance, the built-in blind spot. The 6 opioid + phenobarbital pairs that the pharmacological class layer flags (group B, below) make this blind spot concrete: three of them share zero target genes and score 0.00.

The enzyme layer is partly circular: enzyme data come from drug-label-based sources (ClinPGx, FDA labels), and the answer key is also label-based, so the PK validation of the full `score` is not independent. `score_noenzyme` is the independent test. For the additive-sedation pairs no pair-specific primary study exists, so that part of the answer key is class-level by nature; the PD AUROC is measured against regulatory class labels rather than pair-specific evidence.

The pharmacological class layer (Section 6) repairs this blind spot outside the score: a pre-specified CNS-depressant rule (both compounds carry a class from a fixed list: Narcotics; Analgesics, Opioid; Hypnotics and Sedatives; GABA Modulators; Anti-Anxiety Agents; Anesthetics, Intravenous; Adjuvants, Anesthesia; Central Nervous System Depressants; Barbiturates) reaches AUROC 0.98 on the same 28 sedation pairs (p < 1e-99), against 0.37 for the main score. The rule is partly circular (the answer key's sedation pairs come from a class-level regulatory warning), specific (it flags 66 of 1128 pairs and does nothing outside sedation: PD other than sedation AUROC 0.48, PK 0.48), and carries a flaw (the 'Anti-Anxiety Agents' class pulls fluvoxamine into the flagged set; a post-hoc variant without it flags 55 pairs and still catches all 28). The 6 opioid + phenobarbital pairs (methadone, fentanyl, codeine, dextropropoxyphene, levorphanol, pethidine + phenobarbital) are the reportable face of the blind spot: cross-class, they survive the post-hoc variant, three share zero target genes and score 0.00.

### 4.5 Individual differences

Twenty-three compounds have ClinPGx pharmacogenomics evidence (495 records); 21 pass the guideline, label, or pharmacogene-family filter. Table 3 lists the 11 with a dosing guideline (CPIC, DPWG, or CERSI). CYP2D6 is the dominant gene: guidelines exist for most antipsychotics, SSRIs, and codeine. Because many top enzyme-mechanism pairs involve a CYP2D6 inhibitor and a CYP2D6 substrate, a person's genotype (poor versus ultrarapid metaboliser) and phenoconversion by the inhibitor could make the same pair more or less hazardous—a hypothesis about individual differences, not clinical advice. Illicit substances are mostly absent from ClinPGx, a data gap rather than evidence of no variation.

![Fig. 6. Individual differences. Dark cells mark genes for which a dosing guideline (CPIC, DPWG or CERSI) or a drug-label annotation exists; lighter cells are ClinPGx clinical annotations of high, moderate or low evidence. 23 compounds have ClinPGx evidence.](figures/fig6_pgx_matrix.png)

**Take-away:** CYP2D6 is the dominant gene (guidelines for most antipsychotics, SSRIs and codeine). Because many of our top enzyme-mechanism pairs involve a CYP2D6 inhibitor and a CYP2D6 substrate, a person's genotype and phenoconversion by the inhibitor could make the same pair more or less hazardous. Illicit substances are mostly absent, which is a data gap, not evidence of no variation. This is a hypothesis, not clinical advice.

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

**Table 3. Compounds with a dosing guideline (CPIC, DPWG or CERSI).** Drug-label annotations and clinical annotations are in the full 98-row table, `report/tables/table_pgx_full.md`.

## 5. Limitations and counter-evidence

Species mixing: rodent genes were collapsed to human symbols, an approximation; the primary analysis is human-only.

Identifier mapping: compounds without a confirmed PubChem CID were excluded (cost: none—all 49 resolve to one CID).

No experimental validation: all outputs are computational hypotheses derived from public databases. They do not establish clinical effects, are not validated antidotes or therapies, and must not be used for medical decisions or for responding to poisoning. No combination or dose was searched, ranked, or reported for its capacity to increase toxicity: "stronger" here means a larger predicted overlap of molecular targets, nothing more.

Database coverage bias: ChEMBL holds no curated mechanism row for LSD, psilocin, phencyclidine, or mianserin; illicit substances and pesticides are mostly absent from ClinPGx. CTD curation depends on how much each chemical has been studied, so well-studied compounds (cocaine, clozapine, deltamethrin) get more genes. The CTD batch query is behind a bot check that was not bypassed; the user downloaded the data manually under non-commercial terms.

Author-chosen thresholds: the selection rule (data-availability cut-offs 10 and 5, structure-diversity Tanimoto 0.7/0.8, cap two per group), evidence tiers and weights, the 10 µM potency filter, the top-100 robustness cut-off (a rank-stability test, not a significance test; about the top 9% of 1128 pairs, the same order as the 77 pairs passing FDR < 0.05 in the no-hub run), and the direction-annotation cut-off at the top 12 are all the authors' choices, not taken from the literature.

Pharmacodynamic pairs were not detected by the score (Fig. 5): the additive-sedation pairs (opioid/barbiturate + benzodiazepine) gave AUROC 0.37–0.41, at or below chance, because the two drugs act on different receptors. Only a human-curated pharmacological class layer recovers them (AUROC 0.98 on 28 pairs), and that layer is partly circular with the answer key and carries its own flaw (the 'Anti-Anxiety Agents' class). The two layers that were tested and rejected—openFDA FAERS (only 22/49 compounds covered; PD similarity AUROC 0.53; confounded by co-reporting, Spearman 0.69) and AOP-Wiki (stressor route: 11/49 compounds, no narcotic; MIE-gene route: 41/49 compounds but its 4 candidate pairs were all rejected on direction of effect)—contributed no pairs and did not repair the blind spot.

Negative results: FAERS was not used in the score. AOP-Wiki was queried twice and rejected both times; neither route recovered the sedation blind spot. The pathway layer's shared pathways are generic CNS terms and did not improve pharmacodynamic pairs. GEO disease-gene overlap: no compound or pair showed enrichment that survived multiple-testing correction (0 of 192 compound × context tests with q < 0.05); the disease layer is descriptive only. CTD disease-gene overlap enrichment is carried by well-known aminergic and opioid genes and behaves like a positive control for the target profiles, not like evidence for a drug-drug interaction.

Counter-evidence: Cheng, Kovács, and Barabási (2019, Nat Commun 10:1197) report that shared targets do not predict therapeutic drug combinations; the score is a hypothesis-prioritisation tool, not a validated predictor.

Unverified reference list: full texts of PubMed-only references were read at abstract level only; the six QT pairs rest on drug labels, not on a study of the pair (two are drug-specific: the CELEXA label names methadone and chlorpromazine; four are class-level). No US chlorpromazine label states a QT risk at all (four labelers searched on 2026-12-15).

## 6. Conclusion

Six compound pairs were identified as computational interaction candidates by four stated rules from twelve public databases: levorphanol + phencyclidine and cocaine + mazindol (potentiation hypotheses, both acting on the same receptor/transporter), LSD (lysergide) + mianserin, LSD + aripiprazole, and mdma + sertraline (attenuation hypotheses, where one compound blocks the receptor or transporter the other uses), and psilocin + mianserin (mixed). They are worth follow-up because they are ranked highly by shared-target and pathway overlap with and without hub genes, and several are supported at mechanism or class level by human studies. What would falsify them: a direction-annotated activity source showing the shared genes act in opposite directions for the potentiation pairs, or a human study showing no interaction for the attenuation pairs. The score finds shared-target and metabolic overlap but not pharmacodynamic pairs; that blind spot is reachable only through human-curated pharmacological knowledge.

## References

1. Rivals I, Personnaz L, Taing L, Potier MC. Enrichment or depletion of a GO category within a class of genes: which test? Bioinformatics. 2007;23(4):401-407. doi:10.1093/bioinformatics/btl633
2. Benjamini Y, Hochberg Y. Controlling the false discovery rate: a practical and powerful approach to multiple testing. J R Stat Soc Series B Stat Methodol. 1995;57(1):289-300. doi:10.1111/j.2517-6161.1995.tb02031.x
3. Judson RS, Houck KA, Martin MT, Richard AM, Knudsen TB, et al. Editor's Highlight: Analysis of the effects of cell stress and cytotoxicity on in vitro assay activity across a diverse chemical and assay space. Toxicol Sci. 2016;152(2):323-339. doi:10.1093/toxsci/kfw092
4. Cheng F, Kovacs IA, Barabasi AL. Network-based prediction of drug combinations. Nat Commun. 2019;10:1197. doi:10.1038/s41467-019-09186-x
5. Sparck Jones K. A statistical interpretation of term specificity and its application in retrieval. J Doc. 1972;28(1):11-21. doi:10.1108/eb026526
6. Davis AP, Wiegers TC, Sciaky D, et al. Comparative Toxicogenomics Database: update 2027. Nucleic Acids Res. Published online 2026 Oct 23. doi:10.1093/nar/gkag1041. PMID 42922360.

Database citations with retrieval dates:
- PubChem (NIH/NLM), PUG REST and PUG-View, accessed 2026-12-13 and 2026-12-14.
- ChEMBL (EMBL-EBI), accessed 2026-12-14.
- STRING (EMBL-EBI), enrichment against KEGG, Reactome and WikiPathways, accessed 2026-12-14.
- NCBI Gene, accessed 2026-12-14.
- ClinPGx (formerly PharmGKB), API api.clinpgx.org/v1, accessed 2026-12-14.
- CTD (Comparative Toxicogenomics Database), Batch Query, downloaded manually by the user under the non-commercial terms, accessed 2026-12-14. Cite reference 6 with it.
- GEO (NCBI), GSE174409, GSE87194, GSE101521, accessed 2026-12-14.
- PubMed / NCBI E-utilities, accessed 2026-12-14.
- FDA drug labels and DailyMed (NLM), accessed 2026-12-14 and 2026-12-15.
- INCB Yellow and Green Lists of internationally controlled substances.
- WHO ATC classification, groups N05A and N06A.
- WHO Prequalification, Vector Control Products assessment of piperonyl butoxide, 8 June 2021, accessed 2026-12-14.
- AOP-Wiki, public JSON API, queried 2026-12-14. Not used in any result; it appears only among the negative results.

Literature cited in the pair notes:
7. Choi DW, Peters S, Viseskul V. Dextrorphan and levorphanol selectively block N-methyl-D-aspartate receptor-mediated neurotoxicity on cortical neurons. J Pharmacol Exp Ther. 1987;242(2):713-720. PMID 3039122.
8. Preller KH, Burt JB, Ji JL, et al. Changes in global and thalamic brain connectivity in LSD-induced altered states of consciousness are attributable to the 5-HT2A receptor. eLife. 2018;7:e35082. doi:10.7554/eLife.35082. PMID 30355445.
9. Becker AM, Klaiber A, Holze F, et al. Ketanserin reverses the acute response to LSD in a randomized, double-blind, placebo-controlled, crossover study in healthy participants. Int J Neuropsychopharmacol. 2023;26(2):97-106. doi:10.1093/ijnp/pyac075. PMID 36342343.
10. Holze F, Vizeli P, Ley L, et al. Acute dose-dependent effects of lysergic acid diethylamide in a double-blind placebo-controlled study in healthy subjects. Neuropsychopharmacology. 2021;46(3):537-544. doi:10.1038/s41386-020-00883-6. PMID 33059356.
11. Liechti ME, Baumann C, Gamma A, Vollenweider FX. Acute psychological effects of MDMA are attenuated by the serotonin uptake inhibitor citalopram. Neuropsychopharmacology. 2000;22(5):513-521. PMID 10731626.
12. Liechti ME, Vollenweider FX. The serotonin uptake inhibitor citalopram reduces acute cardiovascular and vegetative effects of MDMA in healthy volunteers. J Psychopharmacol. 2000;14(3):269-274. PMID 11106307.
13. Farre M, Abanades S, Roset PN, et al. Pharmacological interaction between MDMA (ecstasy) and paroxetine: pharmacological effects and pharmacokinetics. J Pharmacol Exp Ther. 2007;323(3):954-962. doi:10.1124/jpet.107.129056. PMID 17890444.
14. Tancer M, Johanson CE. The effects of fluoxetine on the subjective and physiological effects of MDMA in humans. Psychopharmacology (Berl). 2007;189(4):565-573. doi:10.1007/s00213-006-0576-z. PMID 17047932.

## Supplementary figures

![Fig. S2. All 1128 compound pairs. Panel A is the distribution of the interaction-potential score, with the six final pairs marked in red. Panel B is the same score split by which two compound classes meet.](figures/figS2_score_distribution.png)

**Take-away:** The score is bimodal—most pairs sit near zero, but a few hundred form a second group above 0.30, so a high score is common enough that the freeze rules, not the score alone, pick the final pairs. Being in the same class does not by itself raise the score (same-class median 0.032 vs different-class 0.030, Mann-Whitney p = 0.52); what runs high is particular class combinations.
