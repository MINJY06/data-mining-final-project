# Methods definitions (use this wording; thresholds must match the scripts)

## Identifiers
- Compounds are identified by INCB IDS code (when available) and PubChem CID (`data/compounds.csv`).
  Compounds with `cid_status` other than `confirmed` are excluded from scoring and listed as ambiguous/unmatched.
  State the COST of that rule, not just the rule: in the final pool it cost nothing - all 49 scored compounds
  resolve to exactly one CID (`data/compounds_final.csv`, 49 rows, 49 distinct CIDs, none missing). Written
  without the cost it reads to a marker as an unsolved problem that was left in the report.
- Genes/proteins are compared by upper-cased official symbol. Entities from other species are compared by symbol only
  and flagged in `species`; this is an approximation and a stated limitation.

## Evidence tiers and weights (`experiment/common.py`)
| tier | meaning | weight |
|---|---|---|
| 1 | experimental or expert-curated (e.g. ChEMBL/BindingDB assay, ClinPGx, AOP-Wiki) | 1.0 |
| 2 | literature text mining | 0.6 |
| 3 | predicted or neighbour expansion (e.g. STRING neighbour) | 0.3 |

## Differentially expressed genes (disease / neurotoxicity sets)
A gene is retained if |log2 fold change| >= 1 (about a two-fold difference between treated and control)
and FDR <= 0.05 (false discovery rate; the expected share of false positives among the retained genes).
Records without these values (curated associations) are kept as given.
Microarray and RNA-seq datasets are not merged within one context.

## Evidence from PubChem BioAssay (`experiment/10_collect_profiles.py`)
Active outcomes with potency <= 10 uM are tier 1; active without a potency value tier 2; potency above 10 uM is dropped (cytotoxic-burst control).
ChEMBL: human targets with pChEMBL >= 5, tier 1. Pathways: STRING enrichment (KEGG, Reactome, WikiPathways), FDR <= 0.05, >= 2 genes, tier 2.

## Pair score (`experiment/03_score_pairs.py`)
For compounds A and B, per level L in {target (gene/protein), pathway}:

    w_X(e) = evidence_weight(tier) x IDF(e),   IDF(e) = ln(N / df(e)) / ln(N)   (N = scored compounds, df = compounds containing e)
    wJaccard_L(A,B) = sum_e min(w_A(e), w_B(e)) / sum_e max(w_A(e), w_B(e))

Hypergeometric tail probability p = P(overlap >= observed) (equivalent to Fisher's exact test), Benjamini-Hochberg FDR over all pairs.
The gene universe is the union of observed genes, which makes p-values optimistic; ranks are the primary output.

    score = 0.4 x wJaccard_target + 0.3 x wJaccard_pathway + 0.3 x M
    (write multiplication as 'x', never as '*': a markdown renderer eats a bare asterisk as
     emphasis and the operators vanish from the finished document.)

M = mechanism term: 1.0 if one compound inhibits an enzyme that the other is a substrate of, 0.5 if both are substrates of one enzyme, else 0.
Enzyme data: `substrate_of` from ClinPGx (CPIC/DPWG guideline, drug-label annotation or clinical annotation level 1A-2B = tier 1; level 3 of type Metabolism/PK or Dosage = tier 2; level 4 and pseudogenes ignored; genes CYP* and UGT* only);
`inhibits` from tier-1 activity (ChEMBL pChEMBL >= 5 or PubChem potency <= 10 uM) on the five CYP-panel isoforms CYP1A2, 2C9, 2C19, 2D6, 3A4. Built by `experiment/17_collect_clinpgx.py` and `18_build_enzyme_profiles.py`.
Combination rule: score_base = 0.571 x target + 0.429 x pathway (weights 0.4 : 0.3 renormalised over the two layers that exist for every pair). If M > 0: score = 0.7 x score_base + 0.3 x M, otherwise score = score_base.
Reason: enzyme data are incomplete (illicit compounds and pesticides are mostly absent from ClinPGx), so a missing mechanism means "no data" and never lowers a pair. `score_noenzyme` (= score_base) is kept as an independent validation score because the enzyme data and the answer key are both label-based (circular).
Two runs are always made: all genes, and "no-hub" (entities present in >= 25% of compounds removed). A pair is *robust* if it is in the top 100 of both.
Where the 100 comes from, which the report must give once: it is a rank-stability test, not a significance test. The question is whether a pair survives deleting the promiscuous entities, so the cut-off was fixed before any pair was looked at; 100 is about the top 9% of the 1128 pairs and the same order as the 77 pairs passing FDR < 0.05 in the no-hub run, which keeps it from swallowing the significant set or cutting inside it. It is author-chosen, is listed as such in Limitations, and no sensitivity analysis over the cut-off was run. A threshold given with no reason reads as arbitrary even when it is not.
Weights are a modelling choice, not fitted. The score ranks candidates; it does not estimate effect size or direction.
Primary analysis uses human genes only; `--species hmr` adds mouse and rat genes collapsed to human symbols (sensitivity analysis).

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
