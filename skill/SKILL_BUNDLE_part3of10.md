# SKILL BUNDLE - VERSION 2026-12-16-solar - PART 3 OF 10

This is part 3 of 10. The instructions are incomplete until all 10 parts arrive.

If this text was PASTED to you: reply with exactly `PART 3 OF 10 RECEIVED` and nothing
else, then wait for the next part. Do not write the report, do not summarise, do not comment.

If you FETCHED this from a URL: ignore the line above - there is nobody to wait for. Fetch the
other 9 parts now and write only once you have all 10.

---

## QUERIED AND REJECTED - report these as negative results, never as findings

- **openFDA FAERS** - spontaneous adverse-event reports for drugs (FDA). Tested as an extra layer; not used in the score (see `project_record.md`).
- **AOP-Wiki** - Adverse Outcome Pathways: a molecular initiating event (MIE) leads through key events (KE) to an adverse outcome (AO), and two AOPs can share a key event. Queried through the public JSON API. Two routes were tried and BOTH must be described: (a) by stressor (`experiment/21_aop_wiki.py`) - only 11 of 49 compounds registered, no narcotic, rejected on coverage, fact sheet section 12; (b) by gene (`experiment/22_aop_mie_genes.py`, `23_aop_convergence.py`) - MIE proteins mapped to human genes through the Protein Ontology and UniProt, which lifts coverage to 41 of 49 compounds and produced 4 candidate pairs - ALL FOUR OF WHICH WERE THEN REJECTED on direction of effect, so the usable yield from AOP-Wiki is ZERO pairs (fact sheet section 13). Never list those four as findings. Neither route recovers the additive-sedation blind spot. Results are hypotheses; taxonomic applicability must be quoted for any AOP mentioned.

## NOT USED

- **Not used:** BindingDB, LINCS, ClinicalTrials.gov - describe them only if the fact sheet's layer-status table says they were collected.

<!-- ===== END skill/references/db_descriptions.md ===== -->

---

<!-- ===== BEGIN skill/references/safety_and_sources.md ===== -->

# Safety scope and source rules

## Scope
The project analyses public databases and literature. It does not request, and the report must not contain:
purchase, synthesis, handling, administration or self-experimentation instructions for controlled substances;
dosing instructions, recommendations or regimens for anyone to follow; or searches for combinations
intended to increase toxicity. This does NOT ban the dose used in a published human study when it is
quoted as evidence from a cited paper ('ketanserin 40 mg one hour after 100 ug LSD'): that is a
description of what an experiment did, and the literature blocks under Table 2 contain several.
Copy those as they stand. Never turn one into advice, a comparison of strengths, or a suggestion. Interaction candidates are computational
hypotheses. They are not therapeutics, clinically validated antidotes, or guidance for treating poisoning or
choosing medication.

## Wording rules
- Use: "candidate", "hypothesis", "may", "is consistent with", "shares targets with".
- Avoid: "proves", "dangerous mixture", "safe", "antidote", "recommended combination".
- Separate observed facts (database records) from computational predictions (scores, STRING neighbours).
- Direction (stronger vs weaker effect) is stated only from the `direction_verdict` column of `final_pairs.csv` or a mechanism note there, and always as a hypothesis. Where `direction_caveat` or `class_caveat` is filled in, repeat it; where the verdict rests on genes whose direction is unknown, say so.

## Mandatory disclaimer (put in Limitations, verbatim or very close)
"These results are computational hypotheses derived from public databases. They do not establish clinical
effects, are not validated antidotes or therapies, and must not be used for medical decisions or for responding
to poisoning. No combination or dose was searched, ranked or reported for its capacity to increase toxicity: "stronger" here means a larger predicted overlap of molecular targets, nothing more."

The last sentence matters because the project ranks pairs by how STRONGLY they may interact, and a
reader who meets that ranking cold can read it as a search for more toxic combinations. Say what the
ranking is and is not. Do not drop this sentence to save words.

## Allowed sources
Peer-reviewed papers; official institutions (FDA, EMA, OECD, NIH/NLM/NCBI, EMBL-EBI, INCB, WHO); the databases
listed in `db_descriptions.md`. Not allowed: blogs, forums, news, or any claim without a traceable source.
When a blog points to a primary source, cite the primary source only.

## INCB list caveats to mention if relevant
List rows are not unique compounds; INCB lists differ from national legal lists and from all clinically used
psychiatric drugs; unmatched or ambiguous PubChem links were excluded rather than guessed.

<!-- ===== END skill/references/safety_and_sources.md ===== -->

---

<!-- ===== BEGIN skill/references/reference_list.md ===== -->

# Reference list (verified; COPY IT, do not write references from memory)

Every entry below was checked against the publisher's own record (Crossref DOI lookup) or against
NCBI E-utilities on 2026-12-15. Copy this list into the References section as it stands. Do not add
a reference that is not here, and do not reword an entry. This governs the REFERENCES SECTION. The
answer-key CSV cites perhaps ten further papers in its per-pair notes; cite any of those inline as a bare
'PMID 12345678' where the note is used, and do NOT promote them to the reference list - we have not checked
them, and a full record for one would have to be written from memory, which is a citation written from memory is exactly
the error this file exists to prevent.

If you need a source that is not in this list, say in the text that it was not verified rather than
inventing a volume or a year.

## Methods and statistics

1. Rivals I, Personnaz L, Taing L, Potier MC. Enrichment or depletion of a GO category within a
   class of genes: which test? Bioinformatics. 2007;23(4):401-407. doi:10.1093/bioinformatics/btl633
2. Benjamini Y, Hochberg Y. Controlling the false discovery rate: a practical and powerful approach
   to multiple testing. J R Stat Soc Series B Stat Methodol. 1995;57(1):289-300.
   doi:10.1111/j.2517-6161.1995.tb02031.x
3. Judson RS, Houck KA, Martin MT, Richard AM, Knudsen TB, et al. Editor's Highlight: Analysis of
   the effects of cell stress and cytotoxicity on in vitro assay activity across a diverse chemical
   and assay space. Toxicol Sci. 2016;152(2):323-339. doi:10.1093/toxsci/kfw092
4. Cheng F, Kovacs IA, Barabasi AL. Network-based prediction of drug combinations. Nat Commun.
   2019;10:1197. doi:10.1038/s41467-019-09186-x
5. Sparck Jones K. A statistical interpretation of term specificity and its application in
   retrieval. J Doc. 1972;28(1):11-21. doi:10.1108/eb026526

Notes from the check, which you may use but need not print:

- Entry 2's title was shortened to "Controlling the false discovery rate" in an earlier draft. That
  is not the paper's title; the full title is above.
- Entry 3 has an erratum (Toxicol Sci. 2016;153(2):409, doi:10.1093/toxsci/kfw148). The article
  cited above is the original; the erratum changes nothing we rely on.
- Entry 5 was reprinted in J Doc. 2004;60(5):493-502 (doi:10.1108/00220410410560573). Cite the 1972
  original, as above.

## Database papers

6. Davis AP, Wiegers TC, Sciaky D, et al. Comparative Toxicogenomics Database: update 2027. Nucleic
   Acids Res. Published online 2026 Oct 23. doi:10.1093/nar/gkag1041. PMID 42922360.
   (CTD's terms of use ask that the current database paper be cited. This is the version current at
   the download date; it was still advance access, so it has no volume or page numbers yet.)

## Database citations with retrieval dates

Dates come from `provenance_log.csv`; do not change them.

The log is append-only, so a script that was run twice appears twice. Rows marked SUPERSEDED in
their note column are earlier runs; the LAST row for a file is the one the results use. (The
first `profiles.csv` run shows 2604 rows and the second 1950; 1950 is the figure in the fact
sheet and in Table 1.)

- PubChem (NIH/NLM), PUG REST and PUG-View, accessed 2026-12-13 and 2026-12-14.
- ChEMBL (EMBL-EBI), accessed 2026-12-14.
- STRING (EMBL-EBI), enrichment against KEGG, Reactome and WikiPathways, accessed 2026-12-14.
- NCBI Gene, accessed 2026-12-14.
- ClinPGx (formerly PharmGKB), API api.clinpgx.org/v1, accessed 2026-12-14.
- CTD (Comparative Toxicogenomics Database), Batch Query, downloaded manually by the user under the
  non-commercial terms, accessed 2026-12-14. Cite reference 6 with it.
- GEO (NCBI), GSE174409, GSE87194, GSE101521, accessed 2026-12-14. All three accessions were confirmed live in GEO on
  2026-12-15. The SERIES hold 80, 38 and 86 samples; the case/control numbers ANALYSED here are 40,
  38 and 59 (fact sheet section 7). Those are different counts of different things - do not mix them.
- PubMed / NCBI E-utilities, accessed 2026-12-14.
- FDA drug labels and DailyMed (NLM), accessed 2026-12-14 and 2026-12-15.
- INCB Yellow and Green Lists of internationally controlled substances.
- WHO ATC classification, groups N05A and N06A.
- WHO Prequalification, Vector Control Products assessment of piperonyl butoxide, 8 June 2021,
  accessed 2026-12-14.
- AOP-Wiki, public JSON API, queried 2026-12-14. Not used in any result; it appears only among the
  negative results.

## Labels read in full for the answer key (DailyMed SPL, accessed 2026-12-15)

These four were read because all six QT pairs had previously cited the methadone label alone.

- CELEXA (citalopram) tablet, Allergan.
  https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=4259d9b1-de34-43a4-85a8-41dd214e9177
- HALOPERIDOL DECANOATE injection, Hikma Pharmaceuticals USA.
  https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=914026da-103a-4466-abd5-3763e9d55b67
- CHLORPROMAZINE HYDROCHLORIDE tablet, Amneal Pharmaceuticals NY.
  https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=aa086a21-de85-4b03-af58-49b70acf8cf0
- METHADONE HYDROCHLORIDE tablet, Camber Pharmaceuticals.
  https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8f4cf84e-165c-489d-a668-0f715053f196

What they say, and the one claim they do NOT support, is recorded in
`known_interaction_documents.csv`; the short version is in fact sheet section 7.

## Literature cited in the pair notes

Every record below was fetched from PubMed on 2026-12-15 (esummary + abstract), not recalled.
Copy the citation, not just the PMID.

7.  Choi DW, Peters S, Viseskul V. Dextrorphan and levorphanol selectively block N-methyl-D-aspartate
    receptor-mediated neurotoxicity on cortical neurons. J Pharmacol Exp Ther. 1987;242(2):713-720.
    PMID 3039122. (levorphanol blocks NMDA-mediated neurotoxicity; mouse cortical neurons, in vitro)
8.  Preller KH, Burt JB, Ji JL, et al. Changes in global and thalamic brain connectivity in LSD-induced
    altered states of consciousness are attributable to the 5-HT2A receptor. eLife. 2018;7:e35082.
    doi:10.7554/eLife.35082. PMID 30355445. (ketanserin given BEFORE 100 ug LSD fully blocked the
    subjective and neural effects)
9.  Becker AM, Klaiber A, Holze F, et al. Ketanserin reverses the acute response to LSD in a randomized,
    double-blind, placebo-controlled, crossover study in healthy participants. Int J Neuropsychopharmacol.
    2023;26(2):97-106. doi:10.1093/ijnp/pyac075. PMID 36342343. (ketanserin 40 mg 1 h AFTER 100 ug LSD cut
    the duration of subjective effects from 8.5 h to 3.5 h without changing LSD pharmacokinetics)
10. Holze F, Vizeli P, Ley L, et al. Acute dose-dependent effects of lysergic acid diethylamide in a
    double-blind placebo-controlled study in healthy subjects. Neuropsychopharmacology. 2021;46(3):537-544.
    doi:10.1038/s41386-020-00883-6. PMID 33059356. (LSD dose-response; cited ONLY for 'LSD activates
    HTR2A' in direction_curated.csv - it is NOT a ketanserin study)
11. Liechti ME, Baumann C, Gamma A, Vollenweider FX. Acute psychological effects of MDMA are attenuated by
    the serotonin uptake inhibitor citalopram. Neuropsychopharmacology. 2000;22(5):513-521. PMID 10731626.
12. Liechti ME, Vollenweider FX. The serotonin uptake inhibitor citalopram reduces acute cardiovascular and
    vegetative effects of MDMA in healthy volunteers. J Psychopharmacol. 2000;14(3):269-274. PMID 11106307.
    (CITALOPRAM, not paroxetine - an earlier draft of this list mislabelled it)
13. Farre M, Abanades S, Roset PN, et al. Pharmacological interaction between MDMA (ecstasy) and paroxetine:
    pharmacological effects and pharmacokinetics. J Pharmacol Exp Ther. 2007;323(3):954-962.
    doi:10.1124/jpet.107.129056. PMID 17890444. (this is the paroxetine study)
14. Tancer M, Johanson CE. The effects of fluoxetine on the subjective and physiological effects of MDMA in
    humans. Psychopharmacology (Berl). 2007;189(4):565-573. doi:10.1007/s00213-006-0576-z. PMID 17047932.
    (print the year as 2007, the issue year; the epub was 2006 Oct 18)

Two errors were found and fixed on 2026-12-15, both of them descriptions rather than numbers:

- PMID 33059356 was described as 'ketanserin before LSD'. It is Holze 2021, an LSD dose-response study
  with no ketanserin arm. The ketanserin-pretreatment evidence is reference 8 (PMID 30355445), and the
  doses previously printed for it (40 mg ketanserin, 200 ug LSD) were in neither paper.
- PMID 11106307 was described as 'paroxetine before MDMA'. It is a CITALOPRAM study. The answer-key CSV
  had it right all along; only the reference list was wrong.
## What is still not verified

Say this in Limitations rather than hiding it:

- Full texts of the PubMed-only references were read at abstract level only.
- The six QT pairs rest on drug labels, not on a study of the pair. Two are drug-specific
  (the CELEXA label names methadone and chlorpromazine); four are class-level.
- No US chlorpromazine label states a QT risk at all. Four labelers were searched on 2026-12-15.

<!-- ===== END skill/references/reference_list.md ===== -->

---

<!-- ===== BEGIN skill/references/project_record.md ===== -->

# Project record: what was done, why, and what did not work

Use this file for the *reasoning* behind the pipeline (Linking method, Limitations, Conclusion). Numbers are NOT here:
take them from `skill/findings/fact_sheet.md`. Dead ends are listed on purpose; the report states the important ones.

## Question
Which compounds (controlled narcotics, psychotropics, psychiatric drugs, pesticides) may interact - strengthening or weakening
each other's effects - judged from public databases? "Interaction" is operationalised as **overlap of target genes and
pathways**, plus metabolic (enzyme) evidence where available. The output is a ranked list of computational hypotheses.

## Pipeline (script -> output)
| step | script | what it does |
|---|---|---|
| 1 | `experiment/00*.py` | Build compound pools: INCB Yellow/Green lists matched to PubChem CIDs; WHO ATC N05A/N06A psychiatric drugs; course pesticide list. Count available data per compound. |
| 2 | `00h_species_filter.py` | Look up the species of every PubChem gene ID in NCBI Gene (human / mouse / rat kept; rodent genes collapsed to the human symbol). |
| 3 | `00f`, `00i` | Select the final 49 compounds with an explicit rule (see below). |
| 4 | `10_collect_profiles.py` | Target genes per compound: ChEMBL human targets (pChEMBL >= 5, tier 1); PubChem BioAssay actives (potency <= 10 uM tier 1, active without potency tier 2, weaker dropped). |
| 5 | `11_collect_pathways.py` | STRING enrichment of each compound's human gene set against KEGG, Reactome, WikiPathways (FDR <= 0.05, >= 2 genes). |
| 6 | `03_score_pairs.py` | Weighted-Jaccard overlap per level, IDF down-weighting of common entities, hypergeometric p, Benjamini-Hochberg FDR, run with and without hub genes. |
| 7 | `06_validate_known_pairs.py` | AUROC against `data/known_interactions.csv`. |
| 8 | `12`, `13` | Adverse-event layer test (openFDA FAERS) - negative result. |
| 9 | `05_freeze_findings.py` | freeze the final pairs into `skill/findings/` (done; see item 6 and fact sheet section 15). |

## Selection rule for compounds (why these 49)
- Pool: INCB rows with a PubChem CID; mixtures removed; footnote digits stripped from names.
- Eligible: max(ChEMBL human targets, PubChem genes) >= 10 and min >= 5. A single database with many genes and nothing else was rejected because it
  admitted data-poor compounds; requiring both >= 10 was rejected because it dropped clinically central drugs (e.g. methadone, cocaine, phenobarbital).
- Diversity: cluster by structure (Morgan r=2, 2048 bits, Tanimoto, average linkage, cut 0.7); keep at most 2 per group, ranked by data availability.
  Grouping by target-set similarity was tried and rejected (degenerate: 23 of 31 compounds fell in one cluster).
- Psychiatric arm: WHO ATC N05A/N06A, cut 0.8, one per group, top 12. Pesticide arm: PubChem genes >= 10 (ChEMBL has almost no pesticide data - documented exception).
- Reason for the rule: the professor supplied no psychiatric-drug list we could use, and hand-picking drugs is not defensible; an availability + diversity rule is reproducible.
- Honest caveat: every threshold is the authors' choice.

## Design decisions and the reason for each
- **Evidence tiers** (1 experimental, 2 derived, 3 predicted; weights 1.0/0.6/0.3): lets weak evidence count less instead of being discarded.
- **Potency filter on PubChem actives**: high-throughput "active" calls without potency are often cytotoxicity artefacts (Judson et al. 2016); dropping > 10 uM calls removed generic hub genes (generic genes present in >= 20 of the 48 compounds fell from 11 to 1; this is a descriptive count, NOT the hub definition used in the pipeline, which is presence in >= 25% of compounds - see methods_definitions).
- **IDF weighting + a hub-excluded run**: genes shared by many compounds (e.g. HTR2A, CYP2D6) say little about a specific pair. IDF is borrowed from information retrieval (Sparck Jones 1972); its use for chemical-gene overlap is our adaptation and has no peer-reviewed validation, so the hub-excluded run is always reported next to it.
- **Hypergeometric test = Fisher's exact test** (Rivals et al. 2007) for overlap significance; BH correction over all pairs. The gene universe is the union of observed genes, so p-values are generous; ranks are more trustworthy than p-values.
- **Species**: human is the primary analysis; mouse/rat genes are used only to decide eligibility (rodent-only data would otherwise exclude compounds such as PMA).
- **PubChem vs ChEMBL**: PubChem BioAssay includes ChEMBL data, so agreement is not independent confirmation; no bonus is given for it.

## Results in one paragraph (details: fact sheet)
Shared target and pathway overlap ranks documented metabolic (CYP) interactions far above other pairs, but is at chance level for documented pharmacodynamic
pairs (additive sedation, serotonin syndrome, QT). Bright same-class blocks dominate the heatmap and are expected; a small set of cross-class pairs stays highly
ranked with and without hub genes and is the source of the final candidates.

## What did not work (state in Limitations / Negative results)
1. CTD batch query is behind a bot check, which was NOT bypassed. The user downloaded the files manually instead, so CTD IS used: it contributes tier-2 chemical-gene rows (fact sheet section 10) and the gene-disease analysis of section 11. What failed was automated access, not the layer.
2. Target-set clustering for diversity: degenerate -> replaced by structure clustering.
3. STRING pathway layer: shared pathways are generic CNS terms; no gain for pharmacodynamic pairs.
4. openFDA FAERS adverse-event layer: only 22/49 compounds covered; similarity at chance for PD pairs; strongly correlated with co-reporting. Not used. (openFDA without an API key caps a count query at 500 terms; no key was created.)
5. All planned layers are collected (ClinPGx enzyme/PGx, CTD chemical-gene, CTD disease sets, GEO disease sets). AOP-Wiki was queried twice - by stressor (rejected on coverage, section 12) and by MIE gene (41/49 compounds, 4 candidate pairs, all later rejected on direction of effect, section 13). Report both; neither enters the pair score. See the layer-status table in the fact sheet.
6. The final pairs are frozen (section 15). They were chosen by four stated rules - robust, cross-class, evidence from >= 2 databases, and direction of effect known for at least one shared gene - not by inspection. The fourth rule exists because the question asks whether a combination becomes stronger or weaker, which a count of shared genes alone cannot answer. Direction was annotated for the top 12 pairs only (section 14), so the fourth rule selects from within those 12; the direction of most shared genes remains unknown, and Fig. 3 shows that share in grey rather than hiding it.

7. DECIDED AND FINAL - do not revisit: the pair `cocaine + mazindol` stays in the final six, with its caveats stated, even though the class layer shows both compounds are Dopamine Uptake Inhibitors and the direction layer agrees they act the same way, which makes it near-trivial in mechanism terms, and even though it is the only final pair with no literature at all. The reason it passed selection is a real flaw: rule 2 compares source ARMS (which list a compound came from: INCB narcotics, WHO psychotropics, psychiatric drugs, pesticides), and an arm is an administrative label, not pharmacology. The rule was deliberately NOT rewritten, because changing a selection criterion after seeing which pairs it produces is exactly the practice this project avoids everywhere else. Report the weakness; do not engineer it away. Anyone regenerating this report must keep the pair and keep ALL THREE of its weaknesses: `class_caveat` (same mechanism class), `robustness_caveat` (every shared target gene is a hub, so the no-hub run finds zero overlap and its place in the robust set rests on a pathway Jaccard of 1.0 that is itself vacuous), and the absence of any literature. The robustness weakness was found later, by the reproducibility test on `skill/`, and it strengthens rather than changes this decision.


---

END OF PART 3 OF 10. This part may stop in the middle of a file or a table; that is how it
was split, not damage. Continue with part 4 of 10.