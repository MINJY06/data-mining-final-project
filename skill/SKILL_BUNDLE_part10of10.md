# SKILL BUNDLE - VERSION 2026-12-16-solar - PART 10 OF 10

This is the LAST part (10 of 10). You now have the complete instruction set.

Do NOT write the report yet. First reply with ONLY these three lines, so the paste
can be checked before you spend a long answer on a truncated instruction set:
1. `SKILL VERSION: 2026-12-16-solar`
2. the LAST line of THIS message, copied verbatim. (Do not answer from memory or from an
   earlier part: part 1 quotes the end marker in its own instructions, so saying you can
   'see' it proves nothing. Scroll to the bottom of this message and copy what is there.)
3. the eight figure file names listed in part 1, in order

Then STOP and wait. Write the report only after the next message says `GO`.

If you FETCHED the parts from URLs rather than being given them, there is nobody to say `GO`.
Check those three things yourself, say in one line that they check out, and write the report.

---

<!-- ===== BEGIN skill/sources/provenance_log.csv ===== -->

﻿timestamp,script,source,query,n_rows,output_file,note
2026-12-13T23:10:01,01_pubchem_lookup.py,PubChem PUG REST,40 names,40,data/compounds.csv,
2026-12-14T02:19:04,10_collect_profiles.py,ChEMBL activity+target; PubChem assaysummary; NCBI Gene (species),pchembl>=5.0; species 9606/10090/10116,2604,data/profiles.csv,SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T02:38:43,10_collect_profiles.py,ChEMBL activity+target; PubChem assaysummary; NCBI Gene (species),pchembl>=5.0; species 9606/10090/10116,1950,data/profiles.csv,
2026-12-14T02:46:09,11_collect_pathways.py,STRING enrichment API,KEGG/Reactome/WikiPathways FDR<=0.05,2503,data/profiles_pathways.csv,
2026-12-14T02:55:08,12_collect_adverse_events.py,openFDA drug/event,"count>=30, ratio>=2.0, suspect_only=False",3829,data/profiles_adverse.csv,
2026-12-14T03:57:12,15_geo_deg.py,"NCBI GEO (GSE174409, GSE87194, GSE101521); mygene.info (Ensembl->symbol)","PyDESeq2, |log2FC|>=1.0, FDR<=0.05",471,data/disease_genes.csv,
2026-12-14T03:58:48,download (user-approved),NCBI GEO FTP (ftp.ncbi.nlm.nih.gov/geo/series),GSE174409_raw_counts_02102020.csv.gz 3.9MB; GSE87194_raw_counts.txt.gz 1.9MB; GSE101521_totalRNA_counts.csv.gz 12MB; 4 series_matrix files,7,cache/geo_files/,downloaded 2026-12-14 with explicit user permission
2026-12-14T03:58:48,14_geo_search.py,NCBI E-utilities gds (read-only),4 saved queries,93,data/geo_candidates.csv,
2026-12-14T16:15:56,17_collect_clinpgx.py,"ClinPGx API api.clinpgx.org/v1 (clinicalAnnotation, guidelineAnnotation, label)","read-only, 0.6 s between calls",495,data/pgx_annotations.csv,
2026-12-14T16:16:42,18_build_enzyme_profiles.py,ClinPGx (data/pgx_annotations.csv) + CYP panel rows of data/profiles.csv,substrate_of: guideline/label/LOE<=2B or LOE3 PK/dosage; inhibits: tier-1 activity on 5 CYP panel isoforms,92,data/profiles_enzymes.csv,
2026-12-14T16:42:09,19_ctd_profiles.py,"CTD Batch Query chemical-gene interactions (manual download, non-commercial terms)","curated, exact terms, human rows",122,data/profiles_ctd.csv,user downloaded CTD_chem_cgixns_1797233740112.csv SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T16:46:18,19_ctd_profiles.py,"CTD Batch Query chemical-gene interactions (manual download, non-commercial terms)","curated, exact terms, human rows",3835,data/profiles_ctd.csv,"user downloaded CTD_chem_cgixns_1797233740112.csv, CTD_chem_cgixns_1797234355165.csv SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use."
2026-12-14T16:46:41,19_ctd_profiles.py,"CTD Batch Query chemical-gene interactions (manual download, non-commercial terms)","curated, exact terms, human rows",732,data/profiles_ctd.csv,"user downloaded CTD_chem_cgixns_1797233740112.csv, CTD_chem_cgixns_1797234355165.csv"
2026-12-14T21:38:56,25_verify_known_sources.py,PubMed E-utilities,esearch/esummary/efetch per known pair,12,data/known_interaction_source_candidates.csv,candidate primary sources; statuses are NOT set here SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T21:44:01,25_verify_known_sources.py,PubMed E-utilities,esearch/esummary/efetch per known pair,265,data/known_interaction_source_candidates.csv,candidate primary sources; statuses are NOT set here
2026-12-14T21:47:26,26_apply_verified_sources.py,PubMed E-utilities + hand review,known_interaction_source_decisions.csv,11,data/known_interactions.csv,5 status changes; 11 pairs with a PMID SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T21:48:19,26_apply_verified_sources.py,PubMed E-utilities + hand review,known_interaction_source_decisions.csv,11,data/known_interactions.csv,0 status changes; 11 pairs with a PMID SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T21:56:52,26_apply_verified_sources.py,PubMed E-utilities + hand review,known_interaction_source_decisions.csv,12,data/known_interactions.csv,0 status changes; 12 pairs with a PMID SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T22:31:38,27_read_source_documents.py,source document,https://extranet.who.int/prequal/sites/default/files/document_files/WHO_VCP_GRA%20_ITN-PIPERONYL-BUTOXIDE.pdf,46071,data/source_documents/who_pbo_gra_itn.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:31:39,27_read_source_documents.py,source document,https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/011909s036lbl.pdf,39356,data/source_documents/fda_label_phenelzine_011909s036.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:31:41,27_read_source_documents.py,source document,https://www.accessdata.fda.gov/drugsatfda_docs/label/2023/017058s028lbl.pdf,110405,data/source_documents/fda_label_017058s028.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:31:46,27_read_source_documents.py,source document,https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/005010s055lbl.pdf,95180,data/source_documents/fda_label_005010s055.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:31:52,27_read_source_documents.py,source document,https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/021303s032lbl.pdf,86768,data/source_documents/fda_label_021303s032.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:31:58,27_read_source_documents.py,source document,"https://www.accessdata.fda.gov/drugsatfda_docs/label/2010/021436s030,021866s017,021713s022,021729s015lbl.pdf",174080,data/source_documents/fda_label_021436s030_etc.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:32:03,27_read_source_documents.py,source document,https://www.accessdata.fda.gov/drugsatfda_docs/label/2022/021436s048lbledit.pdf,195362,data/source_documents/fda_label_021436s048.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:32:05,27_read_source_documents.py,source document,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=069b92ce-0061-4724-8c25-08d8596770a2,48194,data/source_documents/dailymed_phenobarbital.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:32:09,27_read_source_documents.py,source document,https://link.springer.com/content/pdf/10.1007/s00213-006-0576-z.pdf,38912,data/source_documents/springer_s00213_006_0576_z.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:33:58,26_apply_verified_sources.py,PubMed E-utilities + hand review,known_interaction_source_decisions.csv,19,data/known_interactions.csv,2 status changes; 18 pairs with a PMID SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T22:34:11,26_apply_verified_sources.py,PubMed E-utilities + hand review,known_interaction_source_decisions.csv,19,data/known_interactions.csv,5 status changes; 12 pairs with a PMID
2026-12-14T22:50:06,28_pharm_classes.py,PubChem PUG-View (MeSH Pharmacological Classification),one request per compound CID,123,data/compound_mesh_classes.csv,coverage 43/49 compounds
2026-12-14T22:51:08,29_class_layer_eval.py,derived,MeSH class overlap + pre-specified CNS rule,1128,experiment/results/pair_class_layer.csv,evaluated separately; NOT added to the pair score SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T22:51:57,29_class_layer_eval.py,derived,MeSH class overlap + pre-specified CNS rule,1128,experiment/results/pair_class_layer.csv,evaluated separately; NOT added to the pair score
2026-12-15T22:05:00,"(manual, DailyMed API)",DailyMed SPL full text (NLM),CELEXA citalopram; HALOPERIDOL DECANOATE; CHLORPROMAZINE HCl x4 labelers; METHADONE HCl,7,data/known_interaction_documents.csv,Re-citation of the six QT pairs. Each label read in full; four chlorpromazine labels searched for QT and none has it.
2026-12-15T22:40:00,"(manual, Crossref + NCBI E-utilities)",Crossref API; PubMed esummary/efetch; GEO esummary,5 method references + CTD paper + 8 PMIDs + GSE174409/GSE87194/GSE101521,16,skill/references/reference_list.md,"Every citation checked against the publisher record. Two description errors found: PMID 33059356 is not a ketanserin study, PMID 11106307 is citalopram not paroxetine."

<!-- ===== END skill/sources/provenance_log.csv ===== -->

---

Bundle complete: 16 files, version 2026-12-16-solar.

=== END OF SKILL BUNDLE ===
