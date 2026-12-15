# SKILL BUNDLE - VERSION 2026-12-15-renum - PART 3 OF 3

This is the LAST part (3 of 3). You now have the complete instruction set.

Do NOT write the report yet. First reply with ONLY these three lines, so the paste
can be checked before you spend a long answer on a truncated instruction set:
1. `SKILL VERSION: 2026-12-15-renum`
2. the LAST line of THIS message, copied verbatim. (Do not answer from memory or from an
   earlier part: part 1 quotes the end marker in its own instructions, so saying you can
   'see' it proves nothing. Scroll to the bottom of this message and copy what is there.)
3. the eight figure file names listed in part 1, in order

Then STOP and wait. Write the report only after the next message says `GO`.

---

## 10. CTD layer (Comparative Toxicogenomics Database)

- Source: CTD Batch Query 'chemical-gene interactions, curated', exact terms, downloaded by the user from ctdbase.org (non-commercial terms; cite CTD). Human rows only; 732 compound-gene rows for 44 compounds went into the score (tier 2).
- Only direct interactions (binding, activity, reaction, response to substance, metabolic processing, transport/uptake, synthesis, hydrolysis...) are scored. 3545 human rows that only describe changes in expression, secretion, phosphorylation, methylation or co-treatment were set aside (`data/ctd_expression_only.csv`), to keep the CTD genes closer to 'direct chemical-gene relations' and stop a few large transcriptome studies from supplying most genes of some compounds (e.g. phenobarbital 1,225 human genes before filtering, 29 after). No paper was found that tests this exact filter; CTD itself separates expression from binding/activity actions, but this is the authors' choice. Sensitivity (run 2026-12-14, data/ctd_filter_sensitivity.csv): adding the expression-only rows back as tier 3 changes the ranking very little (Spearman 0.988, top-50 overlap 45/50) and does not change validation (PK AUROC 0.86 vs 0.85), but it raises the number of pairs with target FDR < 0.05 from 325 to 580. So the filter is a precaution, not a decisive step; do not claim it was needed to avoid hub artefacts. CTD genes are 'chemical-related genes', not necessarily binding targets.
- CTD genes per compound after filtering: median 9, max 68. Not in CTD or no human interaction: 2C-B, amineptine, cyphenothrin (not found), levorphanol and mescaline (no human gene).
- Sensitivity (with vs without CTD genes): Spearman rank correlation of the pair score 0.969; top-50 pairs shared 45/50; robust pairs kept 76, new 6, lost 4. The ranking is stable, so CTD adds coverage and evidence for existing pairs more than it creates new ones.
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
- Gene mapping (`22_aop_mie_genes.py`): of 1,966 AOP-Wiki events, 1,169 are molecular or cellular; only 184 of them carry a Protein Ontology object that resolves to a human gene (148 distinct genes). 607 events have no event components at all and 357 have components but no protein object (e.g. event 1353 'Binding to voltage-gated sodium channel' carries only a GO process), and 30 protein terms had no human descendant in the Protein Ontology. All are listed in `data/aop_mie_unmapped.csv`. Mapping used PR -> human descendant (PR:<UniProt accession>, label '... (human)') -> UniProt gene symbol; protein names were never guessed.

- Result: 431 pairs share a downstream event, but 425 of them enter through the SAME MIE, i.e. they share a target and the pair score already finds them. Only 6 pairs enter at genuinely different points, and 4 share no target gene at all - the blind-spot class. All 4 of those sit on AOPs whose taxonomic applicability names human. They did not survive verification (see below), so the final count of usable effect-level candidate pairs from AOP-Wiki is ZERO.

| pair | entry (compound -> MIE gene) | AOP | shared outcome | species |
|---|---|---|---|---|
| oxazepam + etofenprox | see `data/aop_compound_entry.csv` | 58 | KE Accumulation, Fatty acid; KE Increased, Triglyceride formation; KE Activation, SREBF1;  | human, mouse, rat; human, mouse, rat; Mo |
| oxazepam + piperonyl butoxide | see `data/aop_compound_entry.csv` | 58 | KE Accumulation, Fatty acid; KE Increased, Triglyceride formation; KE Activation, SREBF1;  | human, mouse, rat; human, mouse, rat; Mo |
| oxazepam + prallethrin | see `data/aop_compound_entry.csv` | 58 | KE Accumulation, Fatty acid; KE Increased, Triglyceride formation; KE Activation, SREBF1;  | human, mouse, rat; human, mouse, rat; Mo |
| clozapine + etofenprox | see `data/aop_compound_entry.csv` | 58 | KE Accumulation, Fatty acid; KE Increased, Triglyceride formation; KE Activation, SREBF1;  | human, mouse, rat; human, mouse, rat; Mo |

**All four candidates were checked against the source assays and the literature on 2026-12-14 and all four FAILED on the direction of effect. Do not present them as findings.** AOP 58 is 'NR1I3 (CAR) SUPPRESSION leading to hepatic steatosis', so entry requires a compound that switches CAR off. In PubChem the three pesticides are the opposite: etofenprox, piperonyl butoxide and prallethrin are Active in CAR AGONIST assays (TOX21_CAR_LUC_Agonist; prallethrin's 4.27 uM value comes from ATG_PBREM_CIS, the phenobarbital-responsive-enhancer readout of CAR ACTIVATION) and Inactive or Inconclusive in every CAR antagonist assay. Published work agrees: piperonyl butoxide needs CAR to produce liver hypertrophy in mice and raises Cyp2b10, i.e. it activates CAR. Oxazepam likewise enters through the PPAR arm only as a PPARG ANTAGONIST (Active in AID 743191/743199, Inactive in every PPARG agonist assay), while the AOP's PPAR arm requires more PPAR signalling, not less; its ~5.6 uM antagonist-mode activity is also the classic cytotoxicity artefact (Judson 2016), the very thing the 10 uM filter was meant to catch.
Why this happened, and why it belongs in the report: our profiles record only that a compound is 'active' at a gene, never whether it switches that gene's product ON or OFF, while an AOP's initiating event is defined by direction. This is the same agonist/antagonist problem already stated as a reason the effect layer is hard (morphine and naloxone both map to OPRM1). It is a limitation of the method, demonstrated here on a concrete case rather than asserted. Fixing it would need a direction-annotated activity source (e.g. ToxCast assay mode per call), which is future work.
Clozapine keeps a literature-supported link to hepatic steatosis (a rodent study reports SREBP-, PPAR- and LXR-controlled genes up and hepatic triglyceride accumulation within 48 h, which matches this AOP's downstream key events), but its PPARG record here is tier 2 (one assay, no potency) and its entry direction is unverified, so it is not a candidate pair either.
Equally important for the report: this route did NOT recover the sedation blind spot. No pair converges on respiratory depression or sedation. AOP-Wiki's 'Respiratory distress/arrest' sits only on acetylcholinesterase and sodium-channel pathways and its 'sedation' event only on a zebrafish histamine-H2 pathway, so the opioid + benzodiazepine gap stays open.
Caveats to state: entry genes are dominated by promiscuous targets (SLC6A4 20 compounds, ADRA1A, HTR2C, KCNH2), which is why 425 of 431 pairs are trivial; only 23 of the 71 AOPs behind any candidate name human in their taxonomic applicability, the rest being fish, molluscs or insects (`data/aop_candidate_species.csv`); and a shared downstream event means 'two routes to the same outcome', not a demonstrated interaction. A variant adding CTD chemical-gene rows is in `data/aop_convergence_pairs_withctd.csv` and is reported separately, never merged.

## 14. Direction of effect for the top candidate pairs (experiment/24_pair_direction.py)

Section 13 showed that `profiles.csv` records only that a compound is active at a gene, never whether it switches that gene's product on or off, and that this killed the AOP layer. Rebuilding every profile with direction was out of scope, so direction was looked up only for the shared genes of the top 12 cross-class robust pairs. Sources, strongest first: (0) hand-curated rows in `data/direction_curated.csv`, each carrying a verbatim quote from a document we hold - FDA labels and one PubMed abstract - added because the curated ChEMBL table covers only a drug's approved indications while an FDA label often states the receptor mechanism outright; (1) ChEMBL `mechanism` (curated action_type; the row hangs off either the molecule or its parent, so both are queried); (2) PubChem assay mode (whether the Active calls came from agonist-, antagonist- or releaser-named assays). Unresolved is reported as unknown; nothing was inferred from drug class.

**The layer has three categories, not two: activates / blocks / releases.** The third one exists because MDMA and the amphetamines are carried BY a monoamine transporter and reverse it, so a blocker of that transporter STOPS them instead of adding to them - a fact three human SSRI + MDMA studies demonstrate, and one that a binary label cannot express. How two directions combine is stated explicitly in the script rather than inferred: activates+activates, blocks+blocks and releases+releases are SAME; activates+blocks and blocks+releases are OPPOSITE; activates+releases is left unresolved because a releaser and a receptor agonist do not act on the same axis.

- Coverage: 147 (pair, shared gene) lookups, of which 22 resolved on both sides and 125 stayed unknown. Curated mechanisms are thin for illicit substances (LSD, psilocin, phencyclidine and mianserin have no ChEMBL mechanism row at all).
- Of the resolved ones, 9 push the shared gene the SAME way and 13 push it OPPOSITE ways.

| pair | shared genes | same | opposite | unknown | reading |
|---|---|---|---|---|---|
| levorphanol + phencyclidine | 8 | 3 | 0 | 5 | effects may add |
| LSD (lysergide) + mianserin | 16 | 0 | 1 | 15 | may partly cancel |
| LSD (lysergide) + aripiprazole | 23 | 0 | 1 | 22 | may partly cancel |
| psilocin + mianserin | 14 | 1 | 4 | 9 | mixed |
| mdma + sertraline | 18 | 0 | 3 | 15 | may partly cancel |
| mdma + mianserin | 14 | 0 | 0 | 14 | cannot tell |
| cocaine + mazindol | 4 | 3 | 0 | 1 | effects may add |
| psilocin + aripiprazole | 17 | 1 | 2 | 14 | mixed |
| psilocin + sertraline | 11 | 1 | 0 | 10 | effects may add |
| LSD (lysergide) + citalopram | 7 | 0 | 0 | 7 | cannot tell |
| mdma + paroxetine | 12 | 0 | 2 | 10 | may partly cancel |
| fluvoxamine + etofenprox | 3 | 0 | 0 | 3 | cannot tell |

Two readings matter for the report, because the task asks for combinations that become STRONGER **or WEAKER**:

- **Stronger (additive) candidates:** **levorphanol + phencyclidine** (3 shared genes where both compounds act the same way), **cocaine + mazindol** (3 shared genes where both compounds act the same way; every shared target gene is a hub gene: the no-hub run finds zero shared targets for this pair, so its place in the robust set rests on the pathway term alone; the pathway overlap is degenerate: the narrower compound has only 9 pathways and all of them are shared, so a Jaccard of 1.0 carries no information; both compounds are classified as Dopamine Uptake Inhibitors, and the direction layer agrees they act the same way, so this pair is far less cross-mechanism than the differing source arms suggest - treat it as near-trivial (fact sheet section 16)). Levorphanol is an opioid that is also an NMDA antagonist (PMID 3039122) and phencyclidine is the canonical NMDA channel blocker, so addition at that receptor is the mechanism; cocaine and mazindol both block the monoamine transporters. Both are hypotheses, and each carries the caveats quoted above - repeat them.
- **Weaker (antagonising) candidates:** **LSD (lysergide) + mianserin**, **LSD (lysergide) + aripiprazole**, **mdma + sertraline**. Mixed (some shared targets add, others cancel): **psilocin + mianserin**. Psilocin and LSD ACTIVATE 5-HT2A while mianserin and aripiprazole BLOCK it, so those pairs should attenuate rather than potentiate; this is supported at class level by human studies in which the 5-HT2A antagonist ketanserin prevented the acute subjective effects of 200 ug LSD and, given after LSD, cut their duration from 8.5 h to 3.5 h without changing LSD pharmacokinetics. Our compounds are not ketanserin, so treat that as a mechanism-level, not a drug-level, confirmation. The mdma + sertraline attenuation rests on a different mechanism (transporter substrate blocked by an SSRI) and is backed by human studies of exactly that mechanism.
Take these three lists from `final_pairs.csv`, never from memory: the membership changed once already when the direction layer was widened.


## 15. The frozen final pairs (experiment/05_freeze_findings.py)

Four selection rules, applied in order; the report must state them instead of implying the pairs were chosen by eye:

1. **robust** - top 100 in both the 'all' and the 'no-hub' ranking.
2. **cross-class** - the two compounds come from different arms. Same-arm pairs score high trivially.
3. **evidence** - score >= 0.1 and shared entities from at least 2 databases.
4. **direction known** - at least one shared target gene whose direction of effect is established for BOTH compounds. Without it a pair cannot be called stronger or weaker. Direction was annotated only for the top 12 pairs surviving rules 1-3, so rule 4 selects from within those 12; it is a ranking cut-off, not a hand-picked list.

Funnel: 1128 pairs -> robust 82 -> cross-class 40 -> evidence 40 -> direction known 9 -> frozen top 6.

| rank | pair | classes | score | same | opposite | unknown | verdict | literature |
|---|---|---|---|---|---|---|---|---|
| 1 | levorphanol + phencyclidine | narcotic / psychotropic | 0.686 | 3 | 0 | 5 | potentiation (hypothesis) | supports |
| 2 | LSD (lysergide) + mianserin | psychotropic / psychiatric | 0.526 | 0 | 1 | 15 | attenuation (hypothesis) | supports |
| 3 | LSD (lysergide) + aripiprazole | psychotropic / psychiatric | 0.499 | 0 | 1 | 22 | attenuation (hypothesis) | supports |
| 4 | psilocin + mianserin | psychotropic / psychiatric | 0.477 | 1 | 4 | 9 | mixed (some targets add, some cancel) | supports |
| 5 | mdma + sertraline | psychotropic / psychiatric | 0.470 | 0 | 3 | 15 | attenuation (hypothesis) | supports |
| 6 | cocaine + mazindol | narcotic / psychotropic | 0.450 | 3 | 0 | 1 | potentiation (hypothesis) | none |

Every row is a computational hypothesis. Three things must travel with this table into the report:

- **Most shared genes have no direction** (the 'unknown' column). Fig. 3 draws that in grey on purpose. Do not describe a long bar as strong evidence of potentiation.
- **mdma + sertraline carries a SUBSTRATE/RELEASER flag** (see section 14). MDMA is carried by the serotonin transporter and reverses it, so an SSRI blocking that transporter STOPS MDMA rather than adding to it, and three human studies show exactly that. Under the earlier binary activates/blocks label this pair read 'potentiation', the opposite of the human data; with the third category it reads 'attenuation' and agrees with them. Never present it as a dangerous potentiation, and keep the flag, because genes resolved only by PubChem assay mode can still carry the same mislabelling.

- **Selection rule 2 keeps pairs whose ARMS differ, and an arm is an administrative label, not pharmacology** (which source list the compound came from). Since the class layer exists, `final_pairs.csv` carries `shared_pharm_classes` and `class_caveat` as a triviality check, Table 2 shows the column, and any non-empty caveat must be repeated in the text. It currently fires on two rows: **cocaine + mazindol**, where both compounds are Dopamine Uptake Inhibitors AND the direction layer agrees they act the same way - that pair is near-trivial in mechanism terms, exactly like the opioid+opioid pairs excluded in section 16, and it is also the only final pair with no literature at all, so write it up with both weaknesses stated; and **LSD + mianserin**, where the shared label 'Serotonin Antagonists' is contradicted by our own direction verdict (attenuation), because MeSH lists LSD as both serotonin agonist and antagonist - there the caveat is about the coarseness of class labels, not about triviality.

Literature checked for these pairs (hand-checked PubMed records, `data/pair_literature_notes.csv`):

- **levorphanol + phencyclidine** (supports; mechanism-level in animal tissue (not this pair in humans)): Both compounds act at the NMDA receptor and our direction layer finds both BLOCKING it (GRIN1, GRIN2A, GRIN2B). Levorphanol was shown to block NMDA-receptor-mediated neurotoxicity in cultured mouse cortical neurons; phencyclidine is a canonical NMDA channel blocker. No study of the two given together was located, and the levorphanol evidence is mouse neurons in vitro, not humans. The direction calls rest on PubChem assay mode with as little as one active call per gene, so this is the thinnest evidence of the six pairs. [PMID 3039122]
- **LSD (lysergide) + mianserin** (supports; class-level (not these two drugs)): A 5-HT2A antagonist blunts LSD in humans: ketanserin 40 mg before 200 ug LSD prevented the acute response; ketanserin 40 mg given 1 h after 100 ug LSD cut the duration of subjective effects from 8.5 h to 3.5 h without changing LSD pharmacokinetics (pharmacodynamic antagonism). Mianserin is a 5-HT2A antagonist but was not the drug tested. [PMID 33059356; PMID 36342343]
- **LSD (lysergide) + aripiprazole** (supports; class-level (not these two drugs)): Same ketanserin evidence as above. Aripiprazole is a 5-HT2A antagonist / partial agonist but was not the drug tested. [PMID 33059356; PMID 36342343]
- **psilocin + mianserin** (supports; class-level (not these two drugs)): Ketanserin evidence is for LSD rather than psilocin; both act as 5-HT2A agonists so the antagonism is expected at the receptor level but was not tested for this pair. [PMID 33059356; PMID 36342343]
- **mdma + sertraline** (supports; human studies of the same mechanism): SSRI pretreatment REDUCES MDMA effects: citalopram 40 mg iv before 1.5 mg/kg MDMA attenuated most psychological effects and all cardiovascular/vegetative effects except body temperature; paroxetine 20 mg/day for 3 days before 100 mg MDMA markedly decreased physiological and subjective effects despite ~30% higher MDMA plasma levels. MDMA is a transporter substrate/releaser, so blocking SLC6A4 blocks MDMA rather than adding to it. This row read 'contradicts' until the direction layer gained a third category (activates / blocks / releases); with the binary label our verdict was 'potentiation', the opposite of the human data. It now reads 'attenuation' and agrees with these studies, which is why the relation was changed. [PMID 10731626; PMID 11106307; PMID 17890444]
- **cocaine + mazindol** (none; none found): No human interaction study was located for this pair; both are monoamine reuptake inhibitors (blockers), so addition is a mechanistic hypothesis only.

## 16. Pharmacological class layer: the one repair that worked (experiment/28, 29)

The blind spot of this project is that the score asks only 'do these two compounds act on the same gene?'. An opioid and a benzodiazepine share no gene, so additive respiratory depression is invisible to it. AOP-Wiki failed twice as a repair (sections 12, 13). This layer asks a different question: **are the two compounds in the same pharmacological CATEGORY?** MeSH pharmacological classes were pulled from PubChem for every compound.

- Coverage: 43/49 compounds carry at least one MeSH class (123 class rows). narcotic 7/7, pesticide 5/9, psychiatric 12/12, psychotropic 19/21. Far better than AOP-Wiki's 11/49, and the narcotics are complete, which is what the blind spot needs.

Two variants were computed, and only the second one works:

- `class_overlap` (IDF-weighted Jaccard of the two class sets, the same shape as the target and pathway levels): sedation pairs AUROC 0.55. It FAILS, and the reason is instructive: opioids are classed as Narcotics / Analgesics, Opioid and benzodiazepines as GABA Modulators / Hypnotics and Sedatives, so the two groups share no class either. Sharing a label is just as blind as sharing a gene.
- `cns_depressant` (a PRE-SPECIFIED rule: both compounds carry a class from a fixed list of CNS-depressant classes): sedation pairs AUROC **0.98** (p 9.9e-100, n=28), against **0.37** for the main score on the same pairs. All 28 sedation pairs are flagged.

Three things must be said with this result, in the report:

1. **It is partly circular, by construction.** The sedation pairs are in the answer key because a regulator issued a warning about an opioid CLASS combined with a benzodiazepine CLASS, and the rule asks whether both drugs belong to depressant classes. The right reading is not 'we discovered these interactions' but 'this interaction type is reachable only through human-curated pharmacological knowledge, not through molecular data'. Report it as a separate layer, never merged into the pair score (it is not).
2. **It is specific, not a blanket.** The rule flags 66 of 1128 pairs (5.9%), and it does nothing outside its target: PD pairs other than sedation AUROC 0.48, PK pairs 0.48 - both chance. It repairs exactly one blind spot and claims nothing else.
3. **The pre-specified list has a flaw we did not foresee, and it is kept visible.** 'Anti-Anxiety Agents' is an INDICATION class, not a depressant mechanism, and it pulls SSRIs (fluvoxamine) into the flagged set. A post-hoc variant without that class flags 55 pairs instead of 66 and still catches all 28 sedation pairs. The pre-specified rule stays the primary result; the variant is labelled post-hoc wherever it appears.

Output: `experiment/results/pair_class_layer.csv`. Beyond the answer key the rule flags 38 further pairs. They are NOT of equal quality and must NOT be printed as one table - inspection splits them into three groups, and only the middle one is reportable as a candidate:

- **A. Trivial, 21 pairs.** Both compounds are in the same arm (opioid + opioid, benzodiazepine + benzodiazepine). Two opioids together being more sedating is not a finding. Summarise in one sentence; do not list them.
- **B. Reportable, 6 pairs** - the examples to use in the report. Cross-class, and they survive the post-hoc variant, so they do not depend on the flawed class discussed above. All 6 are an opioid plus phenobarbital (a barbiturate):

| pair | classes | shared target genes | main score |
|---|---|---|---|
| methadone + phenobarbital | narcotic + psychotropic | 6 | 0.04 |
| fentanyl + phenobarbital | narcotic + psychotropic | 3 | 0.01 |
| codeine + phenobarbital | narcotic + psychotropic | 2 | 0.01 |
| dextropropoxyphene + phenobarbital | narcotic + psychotropic | 0 | 0.00 |
| levorphanol + phenobarbital | narcotic + psychotropic | 0 | 0.00 |
| pethidine + phenobarbital | narcotic + psychotropic | 0 | 0.00 |

  3 of these 6 pairs share ZERO target genes and score 0.00, tied at the bottom of the main score with the 163 other zero-scoring pairs of 1128, while both compounds are classified as CNS depressants. Use them as the concrete face of the blind spot: until now it was reported only as a number (AUROC 0.37); these pairs let the report name it. They are hypotheses of the 'may become stronger' type, they are NOT part of the frozen final pairs, and they were never selected by the rules in section 15.
- **C. Our own false positives, 11 pairs.** Every one contains fluvoxamine, and every one is flagged only because of the 'Anti-Anxiety Agents' class. Report them as evidence that the pre-specified list has a flaw, not as candidates. One caveat for honesty: fluvoxamine + methadone IS a documented interaction, but through CYP inhibition raising methadone levels, not through additive CNS depression - the rule reaches a right answer for the wrong reason.

<!-- ===== END skill/findings/fact_sheet.md ===== -->

---

<!-- ===== BEGIN skill/findings/figure_captions.md ===== -->

# Figure captions and reading guides (GENERATED by skill/scripts/build_fact_sheet.py - do not edit)

Use the caption text unchanged under the figure. The report text should then add the 'take-away' in its own words, once.

## Fig. 1  `figures/fig1_selection_funnel.png`  (section: Data sources)

**Caption:** Flow chart of the rule-based selection of 49 compounds from three pools (INCB controlled substances, WHO ATC N05A/N06A psychiatric drugs, a pesticide list). Each step is a data-availability or structure-diversity filter.

**How to read:** One row per pool; each box is the number of compounds left after a step, left to right; the dark box on the right is the final list.
**Take-away:** 320 INCB compounds shrink to 28 because most have too little bioactivity data; keeping at most two per structure family stops one chemical family from dominating.

## Fig. 2  `figures/fig2_top_pairs.png`  (section: Results 5.1)

**Caption:** The 12 strongest candidate pairs between different compound classes (of 40 that stay in the top 100 with and without hub genes), with the number of shared genes and pathways and example shared genes. Candidates, not confirmed interactions.

**How to read:** Longer bar = higher interaction-potential score. The right-hand column names some of the shared genes, so each bar can be traced to a biological reason.
**Take-away:** The top pairs are explained by recognisable shared targets (e.g. NMDA-receptor genes GRIN* for levorphanol + phencyclidine; monoamine transporters SLC6A2/3/4 for cocaine + mazindol; serotonin, dopamine and adrenergic receptors for LSD or DMT + mianserin). Some pairs rest on a few unusual genes (e.g. carbonic anhydrases for amphetamine + sulpiride) and should be treated with more caution; each needs a literature check before being called a final pair. Fig. S2 puts these scores in the context of all pairs.

## Fig. 3  `figures/fig3_evidence_breakdown.png`  (section: Results 5.2; exists only after the final pairs are frozen)

**Caption:** Evidence behind each final pair. The left panel splits the shared target genes by direction of effect: blue = both compounds activate or both block the gene product (effects may add), orange = one activates and the other blocks (effects may cancel), grey = the direction could not be established for at least one of the two. The right panel counts shared pathways, for which no direction is available.

**How to read:** Bar LENGTH is not the result. Only the colours say whether a pair is expected to get stronger or weaker; a long grey bar means many shared genes about which nothing directional is known. The word at the end of each bar is the verdict in `final_pairs.csv`.

**Take-away:** Grey dominates every bar, so for most shared genes the direction of effect is unknown - this is the main limitation of the analysis and must be stated, not hidden. Where the colours are readable they split the final pairs into potentiation candidates (levorphanol + phencyclidine, cocaine + mazindol), attenuation candidates (LSD (lysergide) + mianserin, LSD (lysergide) + aripiprazole, mdma + sertraline) and mixed ones (psilocin + mianserin). Bars whose row carries a caveat are marked in orange: see the caveat block under Table 2 and fact sheet sections 14 to 16.

## Fig. 4  `figures/fig4_pair_paths.png`  (section: Results 5.3, place it before the per-pair paragraphs)

**How to read it:** one panel per final pair. Every node is something BOTH compounds reach - a shared target gene (box), a CYP enzyme (purple), or a shared pathway (small grey dot). Link shape gives the direction of effect: arrowhead activates, bar blocks, dashed arrow releases (substrate/releaser), dotted unknown. A green gene box means both compounds push it the same way (effects may ADD), red means opposite ways (effects may CANCEL), pale means unknown on at least one side. The layout is a spring layout with the compounds pinned left and right, so position itself carries no meaning.

**Take-away:** The web looks dense, but almost all of it is pale or grey: across the six pairs only 16 of 83 shared (pair, gene) links have a direction on both sides. The verdicts therefore rest on a handful of resolved links, not on the size of the web, and the per-panel footers give that count pair by pair. Say this when citing the figure; do not let it look like more evidence than it is.

## Fig. 5  `figures/fig5_validation_ranks.png`  (section: Results 5.4 / Limitations)

**Caption:** Answer-key test. Each dot is a documented interacting pair (60 pairs; filled dot = official source found, hollow = weak or no source); its position is where our score ranks it among all 1128 pairs (100% = highest). Blue = metabolic, orange = pharmacodynamic.

**How to read:** Dots to the right of the dashed line (50%) mean our score ranked the known pair higher than a random pair; dots stacked at about 10% are pairs that share no gene at all.
**Take-away:** Using the score WITHOUT the enzyme layer (an independent test), pairs whose drugs share targets or enzymes rank high (serotonergic, MAOI and QT pairs: AUROC 0.76; metabolic pairs with official sources and no piperonyl butoxide: AUROC 0.80, n=7), while additive-sedation pairs (opioid or barbiturate + benzodiazepine) rank at or below chance (AUROC 0.41) because the two drugs act on different receptors. Adding the enzyme layer (drug-label-based, so partly circular with the answer key) raises these to 0.92 and 0.86. The score finds shared-target and metabolic overlap, not every interaction; the sedation result is a built-in blind spot, and the metabolic result rests on few pairs. That blind spot is repaired, outside the score, by the pharmacological class layer of section 16: a pre-specified CNS-depressant rule reaches AUROC 0.98 on the same sedation pairs. State both numbers together, with the circularity caveat.

## Fig. 6  `figures/fig6_pgx_matrix.png`  (section: Results 5.5 individual differences)

**Caption:** Individual differences. Dark cells mark genes for which a CPIC/DPWG dosing guideline or a drug-label annotation exists; lighter cells are ClinPGx clinical annotations of high, moderate or low evidence. 23 compounds have ClinPGx evidence.

**How to read:** One row per compound, one column per gene (rows sorted by strongest evidence). A coloured cell means variants of that gene are documented to change a person's exposure or response; an empty cell means no ClinPGx evidence, not 'no effect'.
**Take-away:** CYP2D6 is the dominant gene (guidelines for most antipsychotics, SSRIs and codeine). Because many of our top enzyme-mechanism pairs involve a CYP2D6 inhibitor and a CYP2D6 substrate, a person's genotype (poor vs ultrarapid metaboliser) and phenoconversion by the inhibitor could make the same pair more or less hazardous. Illicit substances are mostly absent, which is a data gap, not evidence of no variation. This is a hypothesis, not clinical advice.

## Fig. S1  `figures/figS1_data_coverage.png`  (section: Data sources, or an appendix - but it must be inserted)

**Caption:** Records extracted per database and entity type (1950 gene rows from ChEMBL and PubChem BioAssay, 2503 pathway rows from STRING enrichment).
## Fig. S2  `figures/figS2_score_distribution.png`  (supplement)

**Caption:** All 1128 compound pairs. Panel A is the distribution of the interaction-potential score, with the six final pairs marked in red. Panel B is the same score split by which two compound classes meet.

**How to read it:** In panel A the y-axis is a log scale, so the tall bars near zero hold hundreds of pairs and the short bars on the right hold one or two. The red stems are the final six. In panel B each row is a class combination, the box is the middle half of its pairs and the line in the box is the median.

**Take-away:** The score is bimodal - most pairs sit near zero, but a few hundred form a second group above 0.30, so a high score is common enough that the freeze rules, not the score alone, pick the final pairs. Being in the SAME class does not by itself raise the score (same-class median 0.032 vs different-class 0.030, Mann-Whitney p = 0.52); what runs high is particular class COMBINATIONS. Do not write that same-class pairs score higher in general - that was the old heatmap caption and it is not what the numbers say.

<!-- ===== END skill/findings/figure_captions.md ===== -->

---

Bundle complete: 8 files, version 2026-12-15-renum.

=== END OF SKILL BUNDLE ===
