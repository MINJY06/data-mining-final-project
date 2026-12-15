# Reference list (verified; COPY IT, do not write references from memory)

Every entry below was checked against the publisher's own record (Crossref DOI lookup) or against
NCBI E-utilities on 2026-12-15. Copy this list into the References section as it stands. Do not add
a reference that is not here, and do not reword an entry: a citation written from memory is exactly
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
- GEO (NCBI), GSE174409, GSE87194, GSE101521, accessed 2026-12-14. All three accessions were
  confirmed live in GEO on 2026-12-15 (human; 80, 38 and 86 samples).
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

Every PMID below was fetched from PubMed, not recalled. Keep them exactly as written.

- PMID 3039122 - levorphanol NMDA antagonist activity, mouse cortical neurons.
- PMID 33059356 - ketanserin before LSD, human study.
- PMID 36342343 - ketanserin after LSD, human study.
- PMID 10731626 - citalopram before MDMA, human study.
- PMID 11106307 - paroxetine before MDMA, human study.
- PMID 17890444 - SSRI + MDMA, human study.
- PMID 17047932 - Tancer and Johanson 2007, fluoxetine + MDMA, human study.

## What is still not verified

Say this in Limitations rather than hiding it:

- Full texts of the PubMed-only references were read at abstract level only.
- The six QT pairs rest on drug labels, not on a study of the pair. Two are drug-specific
  (the CELEXA label names methadone and chlorpromazine); four are class-level.
- No US chlorpromazine label states a QT risk at all. Four labelers were searched on 2026-12-15.
