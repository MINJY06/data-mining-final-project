# GEO candidate comparison (read-only metadata search, 2026-12-14)

Search: NCBI E-utilities `db=gds`, four saved queries in `experiment/14_geo_search.py`
(substance use brain; drug exposure neural; psychiatric postmortem; neurotoxicity). 93 series found, metadata in `data/geo_candidates.csv`.
Nothing was downloaded. Selection criteria: human, bulk expression with a count matrix (no raw-read or single-cell files), disease vs control,
context related to our compound classes, file small enough to process locally.

| Context for our compounds | Series | Design | Samples | Data file (size) | Verdict |
|---|---|---|---|---|---|
| Opioid use disorder (narcotics: fentanyl, methadone, ...) | GSE174409 | postmortem DLPFC and nucleus accumbens, bulk RNA-seq | 20 control, 20 OUD per region | raw counts 3.9 MB | **use** |
| Schizophrenia (antipsychotics: haloperidol, clozapine, ...) | GSE87194 | postmortem DLPFC, bulk RNA-seq | 19 control, 19 SCZ | raw counts 1.9 MB | **use** |
| Depression (SSRIs, mianserin, phenelzine) | GSE101521 | postmortem BA9, bulk RNA-seq | 29 control, 21 MDD suicide, 9 MDD non-suicide | raw counts 12 MB | **use** |
| Cocaine use disorder (cocaine, mazindol) | GSE99349 | dlPFC neurons, total RNA-seq | 19 cocaine, 17 control | authors' DEG table 0.2 MB (matrix is 20 MB xlsx) | optional, authors' DEGs only |
| Alcohol use disorder | GSE182223 / GSE182173 | NAc / PFC bulk RNA-seq | 12 vs 12 each | counts 1.2 MB each | not relevant to our list |
| Heroin users | GSE87823 | NAc, Affymetrix array | 49 | 161 MB CEL files | skip (microarray, large) |
| OUD (OFC) | GSE280431 | OFC, FPKM only | 100 | 22 MB FPKM | skip (no raw counts) |
| OUD striatum / AUD cortex | GSE225158, GSE247416 | single-nucleus | 24 / 73 | 1.7-10 GB | skip (too large) |
| Depression single-nucleus | GSE144136 | snRNA-seq | 34 | 413 MB matrix | skip |
| Drug-treated animal brain | e.g. GSE315204 (clozapine, risperidone, mouse), GSE194289 (fluoxetine, rat) | animal | - | - | skip for now (other species; possible later supplement) |

Caveats to state in the report: postmortem case-control expression reflects disease, drug exposure, medication, age and cause of death together;
it supports "overlaps with genes altered in the condition", not causation. Microarray and RNA-seq are not merged (all chosen sets are RNA-seq, each analysed separately).
