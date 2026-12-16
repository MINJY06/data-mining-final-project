# SKILL BUNDLE - VERSION 2026-12-16-solar - PART 7 OF 10

This is part 7 of 10. The instructions are incomplete until all 10 parts arrive.

If this text was PASTED to you: reply with exactly `PART 7 OF 10 RECEIVED` and nothing
else, then wait for the next part. Do not write the report, do not summarise, do not comment.

If you FETCHED this from a URL: ignore the line above - there is nobody to wait for. Fetch the
other 9 parts now and write only once you have all 10.

---

## Fig. 4  `figures/fig4_pair_paths.png`  (section: Results 5.3, place it before the per-pair paragraphs)

**Caption:** Every route between the two compounds of each final pair: shared target genes (boxes), shared CYP enzymes (purple) and shared pathways (grey dots), with link shape giving the direction of effect and box colour saying whether the two compounds push the gene the same way, opposite ways or unknown. One panel per pair; the footer of each panel counts how many shared genes have a direction on both sides.

**How to read it:** one panel per final pair. Every node is something BOTH compounds reach - a shared target gene (box), a CYP enzyme (purple), or a shared pathway (small grey dot). Link shape gives the direction of effect: arrowhead activates, bar blocks, dashed arrow releases (substrate/releaser), dotted unknown. A green gene box means both compounds push it the same way (effects may ADD), red means opposite ways (effects may CANCEL), pale means unknown on at least one side. The layout is a spring layout with the compounds pinned left and right, so position itself carries no meaning.

**Take-away:** The web looks dense, but almost all of it is pale or grey: across the six pairs only 16 of 83 shared (pair, gene) links have a direction on both sides. The verdicts therefore rest on a handful of resolved links, not on the size of the web, and the per-panel footers give that count pair by pair. Say this when citing the figure; do not let it look like more evidence than it is.

## Fig. 5  `figures/fig5_validation_ranks.png`  (section: Results 5.4 / Limitations)

**Caption:** Answer-key test. Each dot is a documented interacting pair (60 pairs; filled dot = official source found, hollow = weak or no source); its position is where our score ranks it among all 1128 pairs (100% = highest). Blue = metabolic, orange = pharmacodynamic.

**How to read:** Dots to the right of the dashed line (50%) mean our score ranked the known pair higher than a random pair; dots stacked at about 10% are pairs that share no gene at all.
**Take-away:** Using the score WITHOUT the enzyme layer (an independent test), pairs whose drugs share targets or enzymes rank high (serotonergic, MAOI and QT pairs: AUROC 0.76; metabolic pairs with official sources and no piperonyl butoxide: AUROC 0.80, n=7), while additive-sedation pairs (opioid or barbiturate + benzodiazepine) rank at or below chance (AUROC 0.41) because the two drugs act on different receptors. Adding the enzyme layer (drug-label-based, so partly circular with the answer key) raises these to 0.92 and 0.86. The score finds shared-target and metabolic overlap, not every interaction; the sedation result is a built-in blind spot, and the metabolic result rests on few pairs. That blind spot is repaired, outside the score, by the pharmacological class layer of section 16: a pre-specified CNS-depressant rule reaches AUROC 0.98 on the same sedation pairs. State both numbers together, with the circularity caveat.

## Fig. 6  `figures/fig6_pgx_matrix.png`  (section: Results 5.5 individual differences)

**Caption:** Individual differences. Dark cells mark genes for which a dosing guideline (CPIC, DPWG or CERSI) or a drug-label annotation exists; lighter cells are ClinPGx clinical annotations of high, moderate or low evidence. 23 compounds have ClinPGx evidence.

**How to read:** One row per compound, one column per gene (rows sorted by strongest evidence). A coloured cell means variants of that gene are documented to change a person's exposure or response; an empty cell means no ClinPGx evidence, not 'no effect'.
**Take-away:** CYP2D6 is the dominant gene (guidelines for most antipsychotics, SSRIs and codeine). Because many of our top enzyme-mechanism pairs involve a CYP2D6 inhibitor and a CYP2D6 substrate, a person's genotype (poor vs ultrarapid metaboliser) and phenoconversion by the inhibitor could make the same pair more or less hazardous. Illicit substances are mostly absent, which is a data gap, not evidence of no variation. This is a hypothesis, not clinical advice.

## Fig. S1  `figures/figS1_data_coverage.png`  (section: Data sources, or an appendix - but it must be inserted)

**Caption:** Records extracted per database and entity type (1950 gene rows from ChEMBL and PubChem BioAssay, 2503 pathway rows from STRING enrichment).

**How to read:** One bar per database and entity type; the length is the number of extracted rows, not a quality score. A short bar means that source contributed few rows here, not that it is a weak database.

**Take-away:** The evidence is not spread evenly across the sources - gene rows from ChEMBL and PubChem BioAssay dominate the compound profiles, while the enzyme and pathway layers are much smaller. How much has been measured, not biology, is what makes some compounds easier to pair than others; say so when citing the figure.
## Fig. S2  `figures/figS2_score_distribution.png`  (supplement)

**Caption:** All 1128 compound pairs. Panel A is the distribution of the interaction-potential score, with the six final pairs marked in red. Panel B is the same score split by which two compound classes meet.

**How to read it:** In panel A the y-axis is a log scale, so the tall bars near zero hold hundreds of pairs and the short bars on the right hold one or two. The red stems are the final six. In panel B each row is a class combination, the box is the middle half of its pairs and the line in the box is the median.

**Take-away:** The score is bimodal - most pairs sit near zero, but a few hundred form a second group above 0.30, so a high score is common enough that the freeze rules, not the score alone, pick the final pairs. Being in the SAME class does not by itself raise the score (same-class median 0.032 vs different-class 0.030, Mann-Whitney p = 0.52); what runs high is particular class COMBINATIONS. Do not write that same-class pairs score higher in general - that was the old heatmap caption and it is not what the numbers say.

<!-- ===== END skill/findings/figure_captions.md ===== -->

---

<!-- ===== BEGIN skill/sources/table1_coverage.md ===== -->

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

<!-- ===== END skill/sources/table1_coverage.md ===== -->

---

<!-- ===== BEGIN skill/sources/table2_final_pairs.md ===== -->


Table 2. Final compound pairs. All rows are computational hypotheses, not validated
interactions. 'same dir.' / 'opposite' / 'unknown' count the shared target genes whose direction
of effect could be established for both compounds; 'unknown' is the dominant category and is the
main limitation of this analysis. 'shared pharm. class' is a triviality check: the pairs were
required to come from different source arms, but an arm is an administrative label, so a pair
that also shares a MeSH pharmacological class is less cross-mechanism than its arms suggest.

| rank | pair | classes | score | shared targets | shared pathways | DBs | same dir. | opposite | unknown | direction verdict | shared pharm. class | literature |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | levorphanol + phencyclidine | narcotic / psychotropic | 0.69 | 8 | 49 | 5 | 3 | 0 | 5 | potentiation (hypothesis) | - | supports |
| 2 | LSD (lysergide) + mianserin | psychotropic / psychiatric | 0.53 | 16 | 36 | 7 | 0 | 1 | 15 | attenuation (hypothesis) | Serotonin Antagonists | supports |
| 3 | LSD (lysergide) + aripiprazole | psychotropic / psychiatric | 0.50 | 23 | 39 | 7 | 0 | 1 | 22 | attenuation (hypothesis) | - | supports |
| 4 | psilocin + mianserin | psychotropic / psychiatric | 0.48 | 14 | 34 | 7 | 1 | 4 | 9 | mixed (some targets add, some cancel) | - | supports |
| 5 | mdma + sertraline | psychotropic / psychiatric | 0.47 | 18 | 35 | 7 | 0 | 3 | 15 | attenuation (hypothesis) | - | supports |
| 6 | cocaine + mazindol | narcotic / psychotropic | 0.45 | 4 | 9 | 6 | 3 | 0 | 1 | potentiation (hypothesis) | Dopamine Uptake Inhibitors | none |


**Caveats. Each one must be STATED in the body, but in ONE SENTENCE of your own - the full wording below stays here in the table, which does not count against the word limit. Do not paste these paragraphs into the body:**

- **LSD (lysergide) + mianserin** - SHARED CLASS LABEL: both compounds are classified as Serotonin Antagonists, but the direction layer finds 'attenuation (hypothesis)', so the shared label does not mean a shared mechanism here; MeSH class labels are coarse and a compound can carry both agonist and antagonist labels
- **mdma + sertraline** - SUBSTRATE/RELEASER PAIR: mdma is carried by the transporter and reverses it rather than blocking it, so a blocker of that transporter STOPS it instead of adding to it. The direction layer now has a third category and gets this right; under the earlier binary activates/blocks label the verdict for this pair was the opposite of the human data. Where a gene here is resolved only by PubChem assay mode, the same mislabelling can still occur
- **cocaine + mazindol** - SAME MECHANISM CLASS: both compounds are classified as Dopamine Uptake Inhibitors, and the direction layer agrees they act the same way, so this pair is far less cross-mechanism than the differing source arms suggest - treat it as near-trivial
- **cocaine + mazindol** - ROBUSTNESS CAVEAT: every shared target gene is a hub gene: the no-hub run finds zero shared targets for this pair, so its place in the robust set rests on the pathway term alone; the pathway overlap is degenerate: the narrower compound has only 9 pathways and all of them are shared, so a Jaccard of 1.0 carries no information

**Literature checked for these pairs:**

- **levorphanol + phencyclidine** - literature supports this (mechanism-level in animal tissue (not this pair in humans)): Both compounds act at the NMDA receptor and our direction layer finds both BLOCKING it (GRIN1, GRIN2A, GRIN2B). Levorphanol was shown to block NMDA-receptor-mediated neurotoxicity in cultured mouse cortical neurons; phencyclidine is a canonical NMDA channel blocker. No study of the two given together was located, and the levorphanol evidence is mouse neurons in vitro, not humans. The direction calls rest on PubChem assay mode with as little as one active call per gene, so this is the thinnest evidence of the six pairs. [PMID 3039122]
- **LSD (lysergide) + mianserin** - literature supports this (class-level (not these two drugs)): A 5-HT2A antagonist blunts LSD in humans: ketanserin given before 100 ug LSD almost fully blocked the acute subjective response; ketanserin 40 mg given 1 h after 100 ug LSD cut the duration of subjective effects from 8.5 h to 3.5 h without changing LSD pharmacokinetics (pharmacodynamic antagonism). Mianserin is a 5-HT2A antagonist but was not the drug tested. [PMID 30355445; PMID 36342343]
- **LSD (lysergide) + aripiprazole** - literature supports this (class-level (not these two drugs)): Same ketanserin evidence as above. Aripiprazole is a 5-HT2A antagonist / partial agonist but was not the drug tested. [PMID 30355445; PMID 36342343]
- **psilocin + mianserin** - literature supports this (class-level (not these two drugs)): Ketanserin evidence is for LSD rather than psilocin; both act as 5-HT2A agonists so the antagonism is expected at the receptor level but was not tested for this pair. [PMID 30355445; PMID 36342343]
- **mdma + sertraline** - literature supports this (human studies of the same mechanism): SSRI pretreatment REDUCES MDMA effects: citalopram 40 mg iv before 1.5 mg/kg MDMA attenuated most psychological effects and all cardiovascular/vegetative effects except body temperature; paroxetine 20 mg/day for 3 days before 100 mg MDMA markedly decreased physiological and subjective effects despite ~30% higher MDMA plasma levels. MDMA is a transporter substrate/releaser, so blocking SLC6A4 blocks MDMA rather than adding to it. This row read 'contradicts' until the direction layer gained a third category (activates / blocks / releases); with the binary label our verdict was 'potentiation', the opposite of the human data. It now reads 'attenuation' and agrees with these studies, which is why the relation was changed. [PMID 10731626; PMID 11106307; PMID 17890444]
- **cocaine + mazindol** - no human study found: No human interaction study was located for this pair; both are monoamine reuptake inhibitors (blockers), so addition is a mechanistic hypothesis only.

<!-- ===== END skill/sources/table2_final_pairs.md ===== -->

---

<!-- ===== BEGIN skill/sources/table_pgx.md ===== -->

| compound | gene | strongest ClinPGx evidence | type |
|---|---|---|---|
| GHB | ALDH5A1 | drug label | PGx testing not specified in the label |
| alprazolam | CYP3A4 | clinical annotation, level 3 | Toxicity |
| amphetamine | DRD2 | clinical annotation, level 3 | Other |
| amphetamine | OPRM1 | clinical annotation, level 3 | Efficacy |
| aripiprazole | CYP2D6 | guideline (DPWG) | DPWG |
| aripiprazole | CYP3A4 | drug label | PGx testing not specified in the label |
| aripiprazole | DRD2 | clinical annotation, level 3 | Efficacy |
| aripiprazole | ABCB1 | clinical annotation, level 3 | Metabolism/PK |
| carisoprodol | CYP2C19 | drug label | PGx testing not specified in the label |
| citalopram | CYP2C19 | guideline (DPWG) | DPWG |
| citalopram | CYP2D6 | guideline (DPWG) | DPWG |
| citalopram | SLC6A4 | guideline (CPIC) | CPIC |
| citalopram | HTR2A | guideline (CPIC) | CPIC |
| citalopram | ABCB1 | clinical annotation, level 3 | Efficacy |
| citalopram | HTR1B | clinical annotation, level 3 | Toxicity |
| clozapine | ACKR1 | guideline (CERSI) | CERSI |
| clozapine | CYP1A2 | guideline (DPWG) | DPWG |
| clozapine | CYP2D6 | guideline (DPWG) | DPWG |
| clozapine | HTR3A | clinical annotation, level 3 | Efficacy |
| clozapine | DRD3 | clinical annotation, level 3 | Efficacy |
| clozapine | ABCB1 | clinical annotation, level 3 | Efficacy |
| clozapine | HTR2C | clinical annotation, level 3 | Toxicity |
| clozapine | DRD2 | clinical annotation, level 3 | Toxicity |
| clozapine | COMT | clinical annotation, level 3 | Efficacy |
| clozapine | DRD1 | clinical annotation, level 3 | Efficacy |
| clozapine | HLA-DRB3 | clinical annotation, level 3 | Toxicity |
| clozapine | HTR1A | clinical annotation, level 3 | Efficacy |
| clozapine | HLA-DRB1 | clinical annotation, level 3 | Toxicity |
| clozapine | UGT1A1 | clinical annotation, level 3 | Metabolism/PK |
| clozapine | SLC6A3 | clinical annotation, level 3 | Efficacy |
| cocaine | OPRM1 | clinical annotation, level 3 | Toxicity |
| cocaine | DRD2 | clinical annotation, level 3 | Other |
| codeine | CYP2D6 | guideline (CPIC) | CPIC |
| codeine | COMT | guideline (CPIC) | CPIC |
| codeine | OPRM1 | guideline (CPIC) | CPIC |
| codeine | ABCB1 | clinical annotation, level 3 | Toxicity |
| codeine | UGT2B7 | clinical annotation, level 3 | Dosage |
| diazepam | CYP2C19 | clinical annotation, level 3 | Metabolism/PK |
| fentanyl | COMT | guideline (CPIC) | CPIC |
| fentanyl | OPRM1 | guideline (CPIC) | CPIC |
| fentanyl | CYP3A4 | clinical annotation, level 2A | Dosage |
| fentanyl | CYP2D6 | clinical annotation, level 3 | Dosage |
| fentanyl | ABCB1 | clinical annotation, level 3 | Dosage; Efficacy |
| fentanyl | CYP3A5 | clinical annotation, level 3 | Toxicity |
| fentanyl | UGT2B7 | clinical annotation, level 3 | Efficacy |
| fluoxetine | HTR2A | guideline (CPIC) | CPIC |
| fluoxetine | CYP2D6 | guideline (DPWG) | DPWG |
| fluoxetine | SLC6A4 | guideline (CPIC) | CPIC |
| fluoxetine | ABCB1 | clinical annotation, level 3 | Efficacy |
| fluoxetine | HTR1A | clinical annotation, level 3 | Efficacy |
| fluoxetine | HTR1B | clinical annotation, level 3 | Efficacy |
| fluvoxamine | CYP2D6 | guideline (DPWG) | DPWG |
| fluvoxamine | HTR2A | guideline (CPIC) | CPIC |
| fluvoxamine | SLC6A4 | guideline (CPIC) | CPIC |
| fluvoxamine | CYP2C19 | guideline (DPWG) | DPWG |
| fluvoxamine | HTR1A | clinical annotation, level 3 | Efficacy |
| fluvoxamine | ABCB1 | clinical annotation, level 3 | Efficacy |
| fluvoxamine | COMT | clinical annotation, level 3 | Efficacy |
| haloperidol | CYP2D6 | guideline (DPWG) | DPWG |
| haloperidol | ABCB5 | clinical annotation, level 3 | Toxicity |
| haloperidol | COMT | clinical annotation, level 3 | Toxicity |
| haloperidol | SLC6A5 | clinical annotation, level 3 | Toxicity |
| mdma | SLC6A2 | clinical annotation, level 3 | Other |
| mdma | CYP2C19 | clinical annotation, level 3 | Toxicity |
| mdma | CYP2B6 | clinical annotation, level 3 | Metabolism/PK |
| methadone | OPRM1 | guideline (CPIC) | CPIC |
| methadone | CYP2B6 | guideline (CPIC) | CPIC |
| methadone | CYP2D6 | guideline (CPIC) | CPIC |
| methadone | COMT | guideline (CPIC) | CPIC |
| methadone | DRD2 | clinical annotation, level 3 | Dosage |
| methadone | ABCB1 | clinical annotation, level 3 | Metabolism/PK |
| methadone | UGT2B7 | clinical annotation, level 3 | Efficacy; Toxicity |
| methadone | CYP3A4 | clinical annotation, level 3 | Toxicity |
| methadone | SLC6A4 | clinical annotation, level 3 | Efficacy |
| methadone | CYP2A7P1 | clinical annotation, level 3 | Toxicity |
| methadone | DRD1 | clinical annotation, level 3 | Dosage |
| mianserin | CYP2D6 | clinical annotation, level 3 | Metabolism/PK |
| oxazepam | UGT2B15 | clinical annotation, level 3 | Metabolism/PK |
| paroxetine | HTR2A | guideline (CPIC) | CPIC |
| paroxetine | SLC6A4 | guideline (CPIC) | CPIC |
| paroxetine | CYP2D6 | guideline (CPIC) | CPIC |
| paroxetine | ABCB1 | clinical annotation, level 3 | Efficacy |
| paroxetine | HTR1A | clinical annotation, level 3 | Efficacy |
| paroxetine | CYP1A2 | clinical annotation, level 3 | Efficacy |
| paroxetine | DRD3 | clinical annotation, level 3 | Efficacy |
| paroxetine | HTR1B | clinical annotation, level 3 | Other |
| paroxetine | HTR7 | clinical annotation, level 3 | Efficacy |
| paroxetine | COMT | clinical annotation, level 3 | Efficacy |
| phenobarbital | CYP1A1 | clinical annotation, level 3 | Efficacy |
| phenobarbital | ABCB1 | clinical annotation, level 3 | Efficacy |
| phenobarbital | HLA-B | clinical annotation, level 3 | Toxicity |
| sertraline | HTR2A | guideline (CPIC) | CPIC |
| sertraline | SLC6A4 | guideline (CPIC) | CPIC |
| sertraline | CYP2C19 | guideline (CPIC) | CPIC |
| sertraline | CYP2B6 | guideline (CPIC) | CPIC |
| sertraline | CYP2D6 | guideline (DPWG) | DPWG |
| sertraline | ABCB1 | clinical annotation, level 3 | Efficacy |
| sertraline | HTR1A | clinical annotation, level 3 | Efficacy |

<!-- ===== END skill/sources/table_pgx.md ===== -->

---

<!-- ===== BEGIN skill/sources/pair_literature_notes.csv ===== -->

﻿pair_label,relation,level_of_evidence,literature_note,literature_refs
LSD (lysergide) + mianserin,supports,class-level (not these two drugs),A 5-HT2A antagonist blunts LSD in humans: ketanserin given before 100 ug LSD almost fully blocked the acute subjective response; ketanserin 40 mg given 1 h after 100 ug LSD cut the duration of subjective effects from 8.5 h to 3.5 h without changing LSD pharmacokinetics (pharmacodynamic antagonism). Mianserin is a 5-HT2A antagonist but was not the drug tested.,PMID 30355445; PMID 36342343
LSD (lysergide) + aripiprazole,supports,class-level (not these two drugs),Same ketanserin evidence as above. Aripiprazole is a 5-HT2A antagonist / partial agonist but was not the drug tested.,PMID 30355445; PMID 36342343
psilocin + mianserin,supports,class-level (not these two drugs),Ketanserin evidence is for LSD rather than psilocin; both act as 5-HT2A agonists so the antagonism is expected at the receptor level but was not tested for this pair.,PMID 30355445; PMID 36342343
psilocin + aripiprazole,supports,class-level (not these two drugs),Same as above.,PMID 30355445; PMID 36342343
psilocin + sertraline,none,none found,No human interaction study was located for this pair.,
mdma + sertraline,supports,human studies of the same mechanism,"SSRI pretreatment REDUCES MDMA effects: citalopram 40 mg iv before 1.5 mg/kg MDMA attenuated most psychological effects and all cardiovascular/vegetative effects except body temperature; paroxetine 20 mg/day for 3 days before 100 mg MDMA markedly decreased physiological and subjective effects despite ~30% higher MDMA plasma levels. MDMA is a transporter substrate/releaser, so blocking SLC6A4 blocks MDMA rather than adding to it. This row read 'contradicts' until the direction layer gained a third category (activates / blocks / releases); with the binary label our verdict was 'potentiation', the opposite of the human data. It now reads 'attenuation' and agrees with these studies, which is why the relation was changed.",PMID 10731626; PMID 11106307; PMID 17890444
mdma + paroxetine,supports,human study of this exact pair,"Paroxetine 20 mg/day for 3 days before 100 mg oral MDMA markedly decreased both physiological and subjective MDMA effects, despite a ~30% increase in MDMA plasma concentrations. With the three-category direction layer our verdict for this pair is also attenuation, so the model and the human study now agree; under the earlier binary label they disagreed.",PMID 17890444
levorphanol + phencyclidine,supports,mechanism-level in animal tissue (not this pair in humans),"Both compounds act at the NMDA receptor and our direction layer finds both BLOCKING it (GRIN1, GRIN2A, GRIN2B). Levorphanol was shown to block NMDA-receptor-mediated neurotoxicity in cultured mouse cortical neurons; phencyclidine is a canonical NMDA channel blocker. No study of the two given together was located, and the levorphanol evidence is mouse neurons in vitro, not humans. The direction calls rest on PubChem assay mode with as little as one active call per gene, so this is the thinnest evidence of the six pairs.",PMID 3039122
cocaine + mazindol,none,none found,"No human interaction study was located for this pair; both are monoamine reuptake inhibitors (blockers), so addition is a mechanistic hypothesis only.",

<!-- ===== END skill/sources/pair_literature_notes.csv ===== -->

---


---

END OF PART 7 OF 10. This part may stop in the middle of a file or a table; that is how it
was split, not damage. Continue with part 8 of 10.