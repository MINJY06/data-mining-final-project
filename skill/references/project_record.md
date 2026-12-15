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
