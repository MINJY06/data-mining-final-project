# SKILL BUNDLE - VERSION 2026-12-20c - PART 4 OF 9

This is part 4 of 9. The instructions are incomplete until all 9 parts arrive.

If this text was PASTED to you: reply with exactly `PART 4 OF 9 RECEIVED` and nothing
else, then wait for the next part. Do not write the report, do not summarise, do not comment.

If you FETCHED this from a URL: ignore the line above - there is nobody to wait for. Fetch the
other 8 parts now and write only once you have all 9.

---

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

## Corrections made during the project (keep out of the results, may appear in the Methods as caveats)
- "Genes confirmed by both ChEMBL and PubChem deserve a bonus" was retracted (not independent).
- The first 18 narcotic/psychotropic compounds were picked from memory and then replaced by the rule above.

## Literature available for citation

The list used to live here, with the warning 'check exact bibliographic details before submission'
and a note that Benjamini & Hochberg 1995 was 'not re-checked'. Both are obsolete, and a reader
holding this file and `reference_list.md` at the same time saw them contradict each other.

**Every citation now lives in `skill/references/reference_list.md`, already checked** against the
publisher's record (Crossref) or NCBI E-utilities on 2026-12-15, with DOIs. Copy that file into the
References section. What was found while checking, for the record:

- Benjamini & Hochberg 1995 HAS been re-checked. Its title was shortened here to 'Controlling the
  false discovery rate'; the paper's title continues ': a practical and powerful approach to
  multiple testing'. Fixed in `reference_list.md`.
- Judson 2016 has an erratum at a different volume and page; the original is what we cite.
- Spärck Jones 1972 was reprinted in 2004 at a different volume and page; the 1972 original is what
  we cite.
- The CTD database paper was added, because CTD's terms of use ask for it.

Why each is cited: Rivals 2007 (hypergeometric = Fisher's exact test); Benjamini & Hochberg 1995
(BH FDR); Judson 2016 (cytotoxic burst); Cheng, Kovács & Barabási 2019 (shared targets do NOT
predict therapeutic combinations - this is the counter-evidence citation, not a supporting one);
Spärck Jones 1972 (IDF).

Database retrieval dates are in `reference_list.md`, taken from `provenance_log.csv`.
Do not cite anything that is not in this list or in a provided file.

<!-- ===== END skill/references/project_record.md ===== -->

---

<!-- ===== BEGIN skill/findings/fact_sheet.md ===== -->

# Fact sheet (GENERATED by skill/scripts/build_fact_sheet.py - do not edit)

Every number below comes from a file in data/ or experiment/results/. Quote only these numbers.

## 1. Layer status

**Compounds selected vs scored** (say BOTH in the report, with the reason). Selected into the final pool: **49**. Actually scored: **48**, giving C(48,2) = **1128** pairs. The difference is cyphenothrin (F043): it entered the pool on its mouse/rat gene count, has no human target gene, and the primary analysis is human-only. So N in the IDF formula is 48, not 49. A report that writes "1128 pairs from 49 compounds" with no explanation invites the reader to compute C(49,2) = 1176 and conclude the scores are wrong.

**Database count for the abstract** (report_spec section 1 asks for a count, so it is fixed here rather than left to the writer). Distinct public sources actually USED - INCB, WHO ATC, PubChem (compound records, BioAssay and MeSH pharmacological classification), NCBI Gene, ChEMBL, STRING, ClinPGx, CTD, GEO, PubMed, FDA/DailyMed labels, WHO documents: **12**. Queried but NOT used in any result: openFDA FAERS and AOP-Wiki - 2, both reported as negative results. Use 12 in the abstract and name the two rejected ones in Limitations.

| Layer | Status | Note |
|---|---|---|
| Compound list (INCB, WHO ATC, pesticides) | done | 49 compounds |
| Target genes (ChEMBL, PubChem BioAssay) | done | 1950 rows |
| Pathways (STRING enrichment: KEGG, Reactome, WikiPathways) | done | 2503 rows |
| Adverse events (openFDA FAERS) | tested, NOT used in score | chance-level and confounded, see Section 'Negative results' |
| Enzyme / metabolism + individual differences (ClinPGx API, CYP-panel assays) | done | 92 enzyme rows for 31 compounds; 495 ClinPGx PGx records for 23 compounds; 260 pairs have a documented enzyme mechanism |
| Pharmacological classes (PubChem / MeSH) | done, reported SEPARATELY (never in the score) | 43/49 compounds, 123 class rows; pre-specified CNS-depressant rule reaches AUROC 0.98 on the sedation pairs that the score misses (section 16). Partly circular: report with that caveat |
| AOP-Wiki key events | collected twice, NOT used in score | stressor route rejected on coverage (section 12); MIE-gene route gave 41/49 compounds but its 4 candidates were rejected on direction of effect (sections 13, 14). Report as a negative result, not as a missing layer |
| Disease gene sets (GEO: GSE174409 OUD, GSE87194 schizophrenia, GSE101521 depression) | done | 471 rows; no neurotoxicity-exposure set |
| CTD (curated chemical-gene interactions, direct actions only) | done | 732 rows for 44 compounds; downloaded manually under CTD non-commercial terms; the bot check was never bypassed. PUT THIS PROVENANCE IN THE CTD CITATION LINE, NOT IN THE BODY: a sentence about what entered the score should say what the rows are, not who fetched them |
| Final pairs frozen (skill/findings/final_pairs.csv) | done |  |

A layer marked NOT collected / NOT used must be named in Limitations and must not be described as part of the results.

## 2. Compounds

- Final list: 49 compounds = 21 psychotropic, 12 psychiatric, 9 pesticide, 7 narcotic (`data/compounds_final.csv`).
- Scored with human genes: 48 compounds, 1128 pairs. No human gene after the potency filter (excluded from scoring): cyphenothrin.
- Names by arm:
  - narcotic: cocaine, codeine, dextropropoxyphene, fentanyl, levorphanol, methadone, pethidine
  - psychotropic: 2c-b, GHB, LSD (lysergide), MDA (tenamfetamine), alprazolam, amineptine, amphetamine, carisoprodol, diazepam, dmt, mazindol, mdma, mescaline, nordazepam, oxazepam, pentobarbital, phencyclidine, phenobarbital, pma, psilocin, zolpidem
  - psychiatric: aripiprazole, chlorpromazine, citalopram, clozapine, fluoxetine, fluvoxamine, haloperidol, mianserin, paroxetine, phenelzine, sertraline, sulpiride
  - pesticide: bifenthrin, cypermethrin, cyphenothrin, deltamethrin, etofenprox, permethrin, phenothrin, piperonyl butoxide, prallethrin

## 3. Selection funnel (Fig. 1)

- INCB rows with a PubChem CID: 320 unique CIDs; mixtures removed (cannabis, opium, poppy, coca leaf): 1; single compounds 319.
- Enough data (one database >= 10 genes and the other >= 5): 44; structure groups: 19; kept (max 2 per group): 28.
- Psychiatric (WHO ATC N05A/N06A): 134 resolved to a CID; enough data 103; structure groups 21; kept 1 per group, top 12 = 12.
- Pesticides (course list): 13 with a CID; PubChem genes >= 10: 9.
- Structure grouping: Morgan fingerprint radius 2, 2048 bits, Tanimoto distance, average linkage; cut 0.7 (INCB) and 0.8 (psychiatric).
- All thresholds (10, 5, 0.7, 0.8, cap 2) are the authors' choices, not taken from the literature.

## 4. Extracted records (Table 1, Fig. S1)

COPY THE TABLE BELOW INTO THE REPORT AS Table 1, EVERY ROW. It must name every database whose
rows enter the pair score, not only the target-gene ones: a Table 1 with three rows understates
the database diversity. Counts come straight from the profile files.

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

- Target-gene rows: 1950 (ChEMBL 531; PubChem BioAssay 1419). Pathway rows: 2503.
- Median distinct genes per compound by arm: narcotic 7, pesticide 20, psychiatric 44, psychotropic 18.
- Evidence tiers (rows): ChEMBL: tier 1=531; PubChem BioAssay: tier 1=1326, tier 2=93.
- PubChem rule: active with potency <= 10 uM = tier 1; active without potency = tier 2; potency > 10 uM dropped.
- Hub genes removed in the 'no-hub' run (present in >= 25% of compounds): 25 (ABCB1, ADRA1A, ADRA2A, ADRA2B, ADRA2C, AR, CYP2B6, CYP2C19, CYP2C9, CYP2D6, CYP3A4, DRD1, DRD3, HTR1A, HTR2A ...).
- PubChem BioAssay contains ChEMBL records, so agreement of the two sources is NOT independent confirmation.

## 5. Pair scores (Fig. 2)

- score = 0.4 x target weighted-Jaccard + 0.3 x pathway weighted-Jaccard + 0.3 x mechanism; weights renormalised over layers that have data (target 0.571, pathway 0.429, mechanism 0) for the MAJORITY of pairs, which have no documented enzyme relation. Where one exists the score becomes 0.7 x score_base + 0.3 x mechanism - see section 9 and its CIRCULARITY WARNING; `score_noenzyme` is the enzyme-free, independent score. Entity weights = evidence weight x IDF.
- Pairs with target-overlap FDR < 0.05: 325 (all genes), 77 (hub genes removed). Robust (top 100 in both runs): 82.
- The hypergeometric background is the union of observed genes (~400, pharmacologically biased), so p-values are optimistic; rely on ranks and the no-hub run.

Top 10 pairs by score:

| pair | score | shared targets | shared pathways | robust |
|---|---|---|---|---|
| levorphanol + phencyclidine | 0.686 | 8 | 49 | True |
| 2c-b + dmt | 0.577 | 12 | 30 | True |
| alprazolam + zolpidem | 0.564 | 9 | 14 | True |
| 2c-b + mescaline | 0.539 | 8 | 27 | False |
| LSD (lysergide) + mianserin | 0.526 | 16 | 36 | True |
| dmt + mescaline | 0.516 | 8 | 25 | False |
| LSD (lysergide) + aripiprazole | 0.499 | 23 | 39 | True |
| 2c-b + psilocin | 0.486 | 14 | 33 | True |
| clozapine + fluoxetine | 0.481 | 45 | 87 | True |
| psilocin + mianserin | 0.477 | 14 | 34 | True |

Robust pairs between different arms (red boxes in Fig. 2), 40 total, strongest first:

| pair | score | shared targets | shared pathways |
|---|---|---|---|
| levorphanol + phencyclidine | 0.686 | 8 | 49 |
| LSD (lysergide) + mianserin | 0.526 | 16 | 36 |
| LSD (lysergide) + aripiprazole | 0.499 | 23 | 39 |
| psilocin + mianserin | 0.477 | 14 | 34 |
| mdma + sertraline | 0.470 | 18 | 35 |
| mdma + mianserin | 0.462 | 14 | 29 |
| cocaine + mazindol | 0.450 | 4 | 9 |
| psilocin + aripiprazole | 0.428 | 17 | 36 |
| psilocin + sertraline | 0.423 | 11 | 35 |
| LSD (lysergide) + citalopram | 0.413 | 7 | 24 |


---

END OF PART 4 OF 9. This part may stop in the middle of a file or a table; that is how it
was split, not damage. Continue with part 5 of 9.