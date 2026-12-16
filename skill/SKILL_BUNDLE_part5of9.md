# SKILL BUNDLE - VERSION 2026-12-16-solar - PART 5 OF 9

This is part 5 of 9. The instructions are incomplete until all 9 parts arrive.

If this text was PASTED to you: reply with exactly `PART 5 OF 9 RECEIVED` and nothing
else, then wait for the next part. Do not write the report, do not summarise, do not comment.

If you FETCHED this from a URL: ignore the line above - there is nobody to wait for. Fetch the
other 8 parts now and write only once you have all 9.

---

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
- **Weaker (antagonising) candidates:** **LSD (lysergide) + mianserin**, **LSD (lysergide) + aripiprazole**, **mdma + sertraline**. Mixed (some shared targets add, others cancel): **psilocin + mianserin**. Psilocin and LSD ACTIVATE 5-HT2A while mianserin and aripiprazole BLOCK it, so the 5-HT2A route in those pairs points to attenuation rather than potentiation (psilocin + mianserin stays MIXED overall: other shared genes of that pair point the other way); this is supported at class level by human studies in which the 5-HT2A antagonist ketanserin prevented the acute subjective effects of 200 ug LSD and, given after LSD, cut their duration from 8.5 h to 3.5 h without changing LSD pharmacokinetics. Our compounds are not ketanserin, so treat that as a mechanism-level, not a drug-level, confirmation. The mdma + sertraline attenuation rests on a different mechanism (transporter substrate blocked by an SSRI) and is backed by human studies of exactly that mechanism.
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
- **LSD (lysergide) + mianserin** (supports; class-level (not these two drugs)): A 5-HT2A antagonist blunts LSD in humans: ketanserin given before 100 ug LSD almost fully blocked the acute subjective response; ketanserin 40 mg given 1 h after 100 ug LSD cut the duration of subjective effects from 8.5 h to 3.5 h without changing LSD pharmacokinetics (pharmacodynamic antagonism). Mianserin is a 5-HT2A antagonist but was not the drug tested. [PMID 30355445; PMID 36342343]
- **LSD (lysergide) + aripiprazole** (supports; class-level (not these two drugs)): Same ketanserin evidence as above. Aripiprazole is a 5-HT2A antagonist / partial agonist but was not the drug tested. [PMID 30355445; PMID 36342343]
- **psilocin + mianserin** (supports; class-level (not these two drugs)): Ketanserin evidence is for LSD rather than psilocin; both act as 5-HT2A agonists so the antagonism is expected at the receptor level but was not tested for this pair. [PMID 30355445; PMID 36342343]
- **mdma + sertraline** (supports; human studies of the same mechanism): SSRI pretreatment REDUCES MDMA effects: citalopram 40 mg iv before 1.5 mg/kg MDMA attenuated most psychological effects and all cardiovascular/vegetative effects except body temperature; paroxetine 20 mg/day for 3 days before 100 mg MDMA markedly decreased physiological and subjective effects despite ~30% higher MDMA plasma levels. MDMA is a transporter substrate/releaser, so blocking SLC6A4 blocks MDMA rather than adding to it. This row read 'contradicts' until the direction layer gained a third category (activates / blocks / releases); with the binary label our verdict was 'potentiation', the opposite of the human data. It now reads 'attenuation' and agrees with these studies, which is why the relation was changed. [PMID 10731626; PMID 11106307; PMID 17890444]
- **cocaine + mazindol** (none; none found): No human interaction study was located for this pair; both are monoamine reuptake inhibitors (blockers), so addition is a mechanistic hypothesis only.


---

END OF PART 5 OF 9. This part may stop in the middle of a file or a table; that is how it
was split, not damage. Continue with part 6 of 9.