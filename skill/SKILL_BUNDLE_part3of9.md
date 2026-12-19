# SKILL BUNDLE - VERSION 2026-12-19i-solar - PART 3 OF 9

This is part 3 of 9. The instructions are incomplete until all 9 parts arrive.

If this text was PASTED to you: reply with exactly `PART 3 OF 9 RECEIVED` and nothing
else, then wait for the next part. Do not write the report, do not summarise, do not comment.

If you FETCHED this from a URL: ignore the line above - there is nobody to wait for. Fetch the
other 8 parts now and write only once you have all 9.

---

## Validation (`experiment/06_validate_known_pairs.py`)
AUROC (Mann-Whitney) of documented interacting pairs vs all other scored pairs, separately for metabolic (PK) and pharmacodynamic (PD) pairs.
Other pairs contain unknown interactions, so AUROC is conservative. The reference list is `data/known_interactions.csv`.
Its sources were graded in three steps: a PubMed search for a paper naming both drugs (`25_verify_known_sources.py`),
a hand review whose verdicts are stored in `data/known_interaction_source_decisions.csv` and applied by
`26_apply_verified_sources.py`, and finally reading the cited documents themselves (`27_read_source_documents.py`,
results per document in `data/known_interaction_documents.csv`). Grades: `verified` = a label or paper naming both drugs,
`class-level` = an official warning or study covering the drug class, `secondary-only` = a secondary document (all
piperonyl butoxide + pyrethroid pairs). No pair is left without a source; the current counts are in the fact sheet, which
also reports AUROC by evidence grade. For the additive-sedation pairs no pair-specific primary study exists, so that part
of the key is class-level by nature. Reading the documents also exposed two defects that the report must state: three QT
pairs cite a methadone label that names neither of their drugs, and two stored URLs were dead.

## Disease linkage (`experiment/04_disease_link.py`)
For each pair and disease context, we count shared target genes that belong to the disease gene set and report a
hypergeometric p-value (background = distinct genes in profiles plus disease genes).

## Direction of effect (`experiment/24_pair_direction.py`)
For each shared target gene of a candidate pair we ask whether each compound ACTIVATES, BLOCKS or is RELEASED BY
(is a substrate of) that gene product. The third category is not cosmetic: MDMA and the amphetamines are carried by
a monoamine transporter and reverse it, so a blocker of that transporter stops them instead of adding to them.
Sources in order: (0) `data/direction_curated.csv`, hand-entered rows that each carry a verbatim quote from a
document in hand (FDA labels, one PubMed abstract); (1) ChEMBL curated mechanism (`action_type`, queried off both
the molecule and its parent); (2) PubChem assay mode (agonist-, antagonist- or releaser-named assay in which the
compound is Active); otherwise `unknown`. Direction is never guessed from the drug class.
How two directions combine is stated in the script, not inferred: activates+activates, blocks+blocks and
releases+releases give `same`; activates+blocks and blocks+releases give `opposite`; activates+releases is left
unresolved, because a releaser and a receptor agonist do not act on the same axis. Annotated only for the top 12
robust cross-class pairs. Coverage is low and that is itself a result: ChEMBL holds no curated mechanism row for
LSD, psilocin, phencyclidine or mianserin, and mianserin is an approved phase-4 drug, so the gap is database
coverage rather than the compounds being illicit.

## Pharmacological class layer (`experiment/28_pharm_classes.py`, `29_class_layer_eval.py`)
MeSH pharmacological classes per compound from PubChem PUG-View. Two pair-level variants:
`class_overlap` = IDF-weighted Jaccard of the two class sets (fails on the blind spot: opioids and
benzodiazepines share no class either); `cns_depressant` = a PRE-SPECIFIED rule that both compounds
carry a class from a fixed CNS-depressant list (Narcotics; Analgesics, Opioid; Hypnotics and Sedatives;
GABA Modulators; Anti-Anxiety Agents; Anesthetics, Intravenous; Adjuvants, Anesthesia; Central Nervous
System Depressants; Barbiturates). The list was fixed before any AUROC was computed; Anticonvulsants and
Antipsychotic Agents were deliberately excluded. A post-hoc sensitivity variant drops "Anti-Anxiety
Agents" and is always labelled post-hoc. NEITHER variant is added to the pair score: both are
label-based and the sedation pairs in the answer key come from a class-level regulatory warning, so the
test is partly circular. Report the layer separately, with that caveat, exactly as the enzyme layer.

Triviality check on the final pairs: selection rule 2 requires the two compounds to come from
different source arms, but an arm records which list a compound came from, not its pharmacology.
`05_freeze_findings.py` therefore attaches `shared_pharm_classes` and `class_caveat` to every final
pair from the class layer. A shared class plus a `potentiation` verdict means the pair is close to
trivial; a shared class with an `attenuation` or `mixed` verdict means the class label is coarse,
not that the mechanism is shared. Repeat any non-empty caveat in the report text.

## Final pair selection (`experiment/05_freeze_findings.py`)
Four rules, applied in this order and printed as a funnel when the script runs:
1. `robust` - top 100 in both the "all" and the "no-hub" ranking.
2. cross-class - the two compounds belong to different arms (same-arm pairs score high trivially).
3. evidence - score >= min-score (0.1) and shared entities from >= 2 databases.
4. direction known - at least one shared target gene whose direction of effect is established for BOTH compounds.
   Without this a pair cannot be called stronger or weaker, which is the question the project asks. Because
   direction was annotated only for the top 12 pairs of rule 1-3, this rule selects from within those 12; it is a
   ranking cut-off, not a hand-picked list.
The top N by score (default 6) are frozen in `skill/findings/final_pairs.csv`, with per-pair counts of same /
opposite / unknown shared genes, a `direction_verdict`, a `direction_caveat` (substrate-releaser rule), and
hand-checked literature notes from `data/pair_literature_notes.csv`. `evidence_table.csv` carries the per-gene
direction, which Fig. 3 stacks by colour.

<!-- ===== END skill/references/methods_definitions.md ===== -->

---

<!-- ===== BEGIN skill/references/db_descriptions.md ===== -->

# Database descriptions

Describe a database only if it appears below under USED. The count for the abstract is fixed in
section 1 of `fact_sheet.md`; do not recount it yourself. One or two sentences each, adapted to what
was actually extracted (retrieval dates in `provenance_log.csv`).

An earlier version of this file was one flat list in which CTD and AOP-Wiki each appeared twice, with a
short generic line and a long specific one, and readers reported it as a contradiction. The three
headings below exist so that each resource appears exactly once, under the status it actually has.

## USED - these produced results in the report

Fourteen bullets, twelve sources. STRING appears twice because the network and the enrichment
endpoint are the same resource used two ways, and MeSH pharmacological classification is reached
through PubChem. The abstract says TWELVE; do not recount from this list.

- **PubChem (NIH/NLM)** - public chemical database; used for compound identifiers (CID) and structure identity checks via PUG REST; also PubChem BioAssay for active compound-gene calls, and MeSH pharmacological classification via PUG-View (see the MeSH entry below).
- **INCB Yellow/Green Lists** - International Narcotics Control Board lists of internationally controlled narcotic drugs (1961 Convention) and psychotropic substances (1971 Convention); used as the starting compound list. Not identical to national legal lists or to all clinical psychiatric drugs.
- **WHO ATC classification** - drug classification; groups N05A (antipsychotics) and N06A (antidepressants) were used to define the psychiatric-drug pool.
- **ChEMBL** - manually curated bioactivity data of small molecules against protein targets (EMBL-EBI).
- **NCBI Gene** - gene records; used to determine the species of each PubChem gene ID.
- **STRING** - protein association network. Edges combine evidence channels (experiments, curated databases, text mining, co-expression, gene fusion, ...); a combined score is thresholded. Physical and functional networks are distinguished.
- **STRING enrichment** (the same resource, a different endpoint) - functional enrichment of a gene set against KEGG, Reactome and WikiPathways; used to turn each compound's gene list into pathways.
- **CTD (Comparative Toxicogenomics Database)** - literature-curated chemical-gene, chemical-disease and gene-disease relations (Davis et al., NAR; cite the current CTD paper and the download date). Used here: curated chemical-gene interactions from the Batch Query, human rows, direct actions only (binding, activity, reaction, response to substance, metabolism, transport), tier 2. Expression-only rows were set aside. The batch query is protected by a bot check; the user downloaded it manually under the non-commercial terms.
- **ClinPGx (formerly PharmGKB)** - pharmacogenomics knowledge: drug-metabolising genes, star-allele variants, population frequencies, drug label annotations. Used for enzyme relations and inter-individual variability.
- **GEO (NCBI)** - public repository of expression datasets, used here to derive differentially expressed genes for neurotoxicity or psychiatric disease contexts.
- **MeSH Pharmacological Classification (NLM, via PubChem PUG-View)** - the pharmacological category a drug belongs to (for example Narcotics, Hypnotics and Sedatives, GABA Modulators, Hallucinogens). Used as a separate layer that links compounds which share no gene but belong to the same pharmacological category; this is the only layer that recovers the additive-sedation blind spot (fact sheet section 16). It is human-curated, partly circular with the answer key, and never merged into the pair score. The labels also contain errors: MDMA is classified there as an antidepressant and an SSRI, which it is not.
- **PubMed / NCBI E-utilities** - bibliographic database of biomedical literature. Used to search for a primary source naming both drugs of each pair in the answer key, and to fetch the full bibliographic record (authors, journal, volume, pages) of every cited paper, so that no citation in this project is written from memory (`experiment/25_verify_known_sources.py`, `26_apply_verified_sources.py`, `data/pair_literature_notes.csv`).
- **FDA drug labels (accessdata.fda.gov) and DailyMed (NLM)** - official prescribing information. Used as the official source behind the documented interactions in the answer key and behind enzyme (CYP) substrate and inhibitor statements, so that a claim rests on a label rather than on memory. Retrieval dates are in `provenance_log.csv`.
- **WHO documents (extranet.who.int)** - World Health Organization technical documents, used here as the official source for one answer-key mechanism: the WHO Prequalification Vector Control Products assessment of piperonyl butoxide (8 June 2021), which states that it is a synergist that inhibits the oxidative and esterase-based metabolism of pyrethroids and so prolongs their insecticidal action. NOTE: the document never uses the words 'cytochrome', 'P450' or 'oxidase' (fact sheet section 6). The P450 reading is OURS, inferred from 'oxidative metabolism'; do not attribute it to WHO. Downloaded with permission.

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

---

END OF PART 3 OF 9. This part may stop in the middle of a file or a table; that is how it
was split, not damage. Continue with part 4 of 9.