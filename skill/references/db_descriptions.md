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
