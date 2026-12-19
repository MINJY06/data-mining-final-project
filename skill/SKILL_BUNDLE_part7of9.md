# SKILL BUNDLE - VERSION 2026-12-20f - PART 7 OF 9

This is part 7 of 9. The instructions are incomplete until all 9 parts arrive.

If this text was PASTED to you: reply with exactly `PART 7 OF 9 RECEIVED` and nothing
else, then wait for the next part. Do not write the report, do not summarise, do not comment.

If you FETCHED this from a URL: ignore the line above - there is nobody to wait for. Fetch the
other 8 parts now and write only once you have all 9.

---

## Fig. 5  `figures/fig5_validation_ranks.png`  (section: Results 5.4 / Limitations)

**Caption:** Answer-key test. Each dot is a documented interacting pair (60 pairs; filled dot = official source found, hollow = weak or no source); its position is where our score ranks it among all 1128 pairs (100% = highest). Blue = metabolic, orange = pharmacodynamic.

**How to read:** Dots to the right of the dashed line (50%) mean our score ranked the known pair higher than a random pair; dots stacked at about 10% are pairs that share no gene at all.
**Take-away:** Using the score WITHOUT the enzyme layer (an independent test): serotonergic, MAOI and QT pairs AUROC 0.76 (n=18); metabolic pairs with official sources and no piperonyl butoxide AUROC 0.80 (n=7, p=0.0027); additive-sedation pairs (opioid or barbiturate + benzodiazepine) AUROC 0.41 (n=28), at or below chance because the two drugs act on different receptors. Adding the enzyme layer (drug-label-based, so partly circular with the answer key) lifts those SAME two subsets to 0.86 (serotonergic/MAOI/QT) and 0.92 (metabolic) - in that order. ALWAYS print the subset and its n beside an AUROC. The all-pairs figures are different numbers: all 14 metabolic pairs give 0.86 on the no-enzyme score, against 0.80 for the 7 with official sources. Printed bare, those two read as one number stated twice, and that is exactly how a reviewer read them. The score finds shared-target and metabolic overlap, not every interaction; the sedation result is a built-in blind spot, and the metabolic result rests on few pairs. That blind spot is repaired, outside the score, by the pharmacological class layer of section 16: a pre-specified CNS-depressant rule reaches AUROC 0.98 on the same sedation pairs. State both numbers together, with the circularity caveat.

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

| rank | pair | classes | score | shared targets | shared pathways | DBs | same dir. | opposite | unknown | direction verdict | shared pharm. class | literature level |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | levorphanol + phencyclidine | narcotic / psychotropic | 0.69 | 8 | 49 | 5 | 3 | 0 | 5 | potentiation (hypothesis) | - | animal tissue, mechanism |
| 2 | LSD (lysergide) + mianserin | psychotropic / psychiatric | 0.53 | 16 | 36 | 7 | 0 | 1 | 15 | attenuation (hypothesis) | Serotonin Antagonists | class-level |
| 3 | LSD (lysergide) + aripiprazole | psychotropic / psychiatric | 0.50 | 23 | 39 | 7 | 0 | 1 | 22 | attenuation (hypothesis) | - | class-level |
| 4 | psilocin + mianserin | psychotropic / psychiatric | 0.48 | 14 | 34 | 7 | 1 | 4 | 9 | mixed (some targets add, some cancel) | - | class-level |
| 5 | mdma + sertraline | psychotropic / psychiatric | 0.47 | 18 | 35 | 7 | 0 | 3 | 15 | attenuation (hypothesis) | - | human, same mechanism |
| 6 | cocaine + mazindol | narcotic / psychotropic | 0.45 | 4 | 9 | 6 | 3 | 0 | 1 | potentiation (hypothesis) | Dopamine Uptake Inhibitors | none found |


TABLE 2 FOOTNOTES - the rows below are PART OF TABLE 2 and are printed under it already.
Do NOT copy them into the body. In the body, state each caveat in ONE SENTENCE OF YOUR OWN.
Table rows do not count against the word limit; body sentences do.

| pair | caveat (table content - not body text) |
|---|---|
| LSD (lysergide) + mianserin | SHARED CLASS LABEL: both compounds are classified as Serotonin Antagonists, but the direction layer finds 'attenuation (hypothesis)', so the shared label does not mean a shared... |
| mdma + sertraline | SUBSTRATE/RELEASER PAIR: mdma is carried by the transporter and reverses it rather than blocking it, so a blocker of that transporter STOPS it instead of adding... |
| cocaine + mazindol | SAME MECHANISM CLASS: both compounds are classified as Dopamine Uptake Inhibitors, and the direction layer agrees they act the same way, so this pair is far... |
| cocaine + mazindol | ROBUSTNESS CAVEAT: every shared target gene is a hub gene: the no-hub run finds zero shared targets for this pair, so its place in the robust... |

TABLE 2 FOOTNOTES, continued - literature. Same rule: these are table rows.
Each final pair's paragraph in section 5.3 says in ONE clause whether the literature
supports it and at what level. Do NOT reproduce this list in the body.

| pair | literature (table content - not body text) |
|---|---|
| levorphanol + phencyclidine | literature supports this (mechanism-level in animal tissue (not this pair in humans)): Both compounds act at the NMDA receptor and our direction layer finds both BLOCKING it (GRIN1, GRIN2A, GRIN2B) [PMID 3039122] |
| LSD (lysergide) + mianserin | literature supports this (class-level (not these two drugs)): A 5-HT2A antagonist blunts LSD in humans: ketanserin given before 100 ug LSD almost fully blocked the acute subjective response; ketanserin 40 mg given 1 h... [PMID 30355445; PMID 36342343] |
| LSD (lysergide) + aripiprazole | literature supports this (class-level (not these two drugs)): Same ketanserin evidence as above [PMID 30355445; PMID 36342343] |
| psilocin + mianserin | literature supports this (class-level (not these two drugs)): Ketanserin evidence is for LSD rather than psilocin; both act as 5-HT2A agonists so the antagonism is expected at the receptor level but was not tested... [PMID 30355445; PMID 36342343] |
| mdma + sertraline | literature supports this (human studies of the same mechanism): SSRI pretreatment REDUCES MDMA effects: citalopram 40 mg iv before 1.5 mg/kg MDMA attenuated most psychological effects and all cardiovascular/vegetative effects except body temperature; paroxetine 20... [PMID 10731626; PMID 11106307; PMID 17890444] |
| cocaine + mazindol | no human study found: No human interaction study was located for this pair; both are monoamine reuptake inhibitors (blockers), so addition is a mechanistic hypothesis only |

<!-- ===== END skill/sources/table2_final_pairs.md ===== -->

---

<!-- ===== BEGIN skill/sources/table_pgx.md ===== -->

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

<!-- ===== BEGIN skill/sources/known_interactions.csv ===== -->

﻿name_a,name_b,category,mechanism,source_to_verify,verification_status,source_url,source_note,verified_on,source_type,source_species,primary_pmid,primary_citation,decision_note,reviewed_on
codeine,diazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
codeine,alprazolam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
codeine,oxazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
codeine,nordazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
dextropropoxyphene,diazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
dextropropoxyphene,alprazolam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
dextropropoxyphene,oxazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
dextropropoxyphene,nordazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
fentanyl,diazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
fentanyl,alprazolam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,primary pair-specific but different endpoint,non-human (rhesus monkey),36153004,"Berro LF, Zamarripa CA, Rowlett JK. Self-administration of fentanyl-alprazolam combinations by rhesus monkeys responding under a progressive-ratio schedule. J Pharmacol Exp Ther. 2022;383(3):199-207.",A study of this exact combination exists but measures reinforcing effects rather than respiratory depression; the respiratory-depression claim still rests on the FDA 2016 class warning. Status left at class-level.,2026-12-14
fentanyl,oxazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
fentanyl,nordazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
levorphanol,diazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
levorphanol,alprazolam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
levorphanol,oxazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
levorphanol,nordazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
methadone,diazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
methadone,alprazolam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
methadone,oxazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
methadone,nordazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
pethidine,diazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
pethidine,alprazolam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
pethidine,oxazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
pethidine,nordazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
fluoxetine,phenelzine,PD,serotonin syndrome (SSRI + MAOI),drug labels,verified,https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/011909s036lbl.pdf,"Nardil label: contraindicated with serotonergic agents incl. this drug; serious, sometimes fatal reactions",2026-12-14,,,,,,
sertraline,phenelzine,PD,serotonin syndrome (SSRI + MAOI),drug labels,verified,https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/011909s036lbl.pdf,"Nardil label: contraindicated with serotonergic agents incl. this drug; serious, sometimes fatal reactions",2026-12-14,,,,,,
paroxetine,phenelzine,PD,serotonin syndrome (SSRI + MAOI),drug labels,verified,https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/011909s036lbl.pdf,"Nardil label: contraindicated with serotonergic agents incl. this drug; serious, sometimes fatal reactions",2026-12-14,,,,,,
citalopram,phenelzine,PD,serotonin syndrome (SSRI + MAOI),drug labels,verified,https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/011909s036lbl.pdf,"Nardil label: contraindicated with serotonergic agents incl. this drug; serious, sometimes fatal reactions",2026-12-14,,,,,,
fluvoxamine,phenelzine,PD,serotonin syndrome (SSRI + MAOI),drug labels,class-level,https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/011909s036lbl.pdf,"Nardil label contraindicates serotonergic agents in general; names fluoxetine, paroxetine, sertraline, citalopram but not fluvoxamine",2026-12-14,,,,,,

---

END OF PART 7 OF 9. This part may stop in the middle of a file or a table; that is how it
was split, not damage. Continue with part 8 of 9.