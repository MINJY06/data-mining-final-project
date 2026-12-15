# data/

DB 전체를 받지 않고 **분석에 필요한 부분만** 추출해 둔 파일들입니다. 모든 파일은 UTF-8 CSV.
`data/examples/`는 파이프라인 테스트용 **가짜(toy) 데이터**이며 실제 결과가 아닙니다.

## compounds.csv  (분석 대상 물질과 식별자)

| column | meaning |
|---|---|
| compound_id | 이 프로젝트 내부 ID (예: C001). 모든 파일에서 공통 키 |
| name | 물질 이름 |
| arm | `pesticide` / `narcotic`(INCB Yellow) / `psychotropic`(INCB Green) / `psychiatric`(임상 정신과 약물) |
| priority | `core`(먼저 수집) / `extended`(여유 있으면) |
| source_list | INCB Yellow / INCB Green / 교수님 정신성 의약품 공지 / 직접 추가 |
| ids_code | INCB IDS 코드 (없으면 빈칸) |
| schedule | INCB Schedule |
| incb_page | 원문 페이지 |
| pubchem_cid | PubChem CID |
| cid_status | `confirmed` / `ambiguous` / `unmatched` (모호한 것은 분석에서 제외하거나 따로 표시) |
| query_date | 조회일 |
| why_included | 후보로 넣은 이유 (사전 가정이며 DB 데이터로 검증해야 함) |
| notes | 염/입체이성질체/혼합물 여부 등 |

## profiles.csv  (물질 -> 표적/유전자/pathway/효소 관계, 모든 DB 공통 형식)

| column | meaning |
|---|---|
| compound_id | compounds.csv의 키 |
| entity_type | `gene` `protein` `pathway` `KE` `enzyme` 중 하나 |
| entity_id | DB 원래 ID (Ensembl, UniProt, Reactome, AOP-Wiki KE 번호 등) |
| entity_symbol | 공식 symbol (사람 유전자는 HGNC 기준으로 통일) |
| relation | `binds` `differentially_expressed` `curated_association` `substrate_of` `inhibits` `induces` `in_pathway` 등 |
| source_db | ChEMBL / BindingDB / LINCS / CTD / AOP-Wiki / ClinPGx / STRING ... |
| evidence_type | experimental / curated / text_mining / predicted |
| evidence_tier | 1 = 실험/큐레이션, 2 = 문헌 텍스트마이닝, 3 = 예측/이웃 확장 |
| species | human / rat / mouse ... (종이 다르면 보고서에 명시) |
| value | 활성값, log2FC 등 원래 수치 (선택) |
| retrieval_date | 추출일 |

## disease_genes.csv  (신경독성/신경질환/정신질환 쪽 유전자)

`gene_symbol, context, source_db, log2fc, fdr, species, dataset_id`
- GEO 유래는 log2fc, fdr를 채운다 (기준: |log2FC| >= 1, FDR <= 0.05 를 기본으로 하되 보고서에 명시).
- CTD처럼 수치가 없는 큐레이션 자료는 log2fc/fdr를 비워 둔다.
- microarray와 RNA-seq은 측정 방식이 달라 한 context 안에서 그대로 합치지 않는다.

## string_neighbors.csv  (02_fetch_string.py 출력)
`seed_gene, neighbor, score, escore, dscore, tscore, network_type, species, retrieval_date`

## provenance_log.csv  (자동 기록)
스크립트가 실행될 때마다 `timestamp, script, source, query, n_rows, output_file, note`를 한 줄씩 추가한다.
보고서의 "어떤 DB에서 무엇을 얼마나 가져왔나" 근거 자료다.

## 주의
- 식별자 연결은 이름만으로 확정하지 말고 원문 화학명과 PubChem 구조를 함께 확인한다.
- "No match"는 PubChem 미등록의 증거가 아니라 이번 조회에서 못 찾았다는 뜻이다.
- DMA / DOC / PMA 같은 약어는 전체 화학명으로 조회한다 (CID 62787 / 542036 / 31721).
- INCB 4-methylaminorex(PM 017), THC(PT 002)는 일대일 구조 매핑으로 쓰지 않는다.

## INCB compound selection (rule-based, confirmed 2026-12-14; eligibility rule revised same day, 28 compounds)

`compounds_incb_selected.csv` is the objective INCB selection and supersedes the hand-picked narcotic/psychotropic
rows in `compounds.csv` (those 18 were chosen from memory; `compounds.csv` is kept as a record only).

Rule (code: `experiment/00b` -> `00d` -> `00f_final_incb_selection.py`):
1. pool = INCB Yellow + Green rows with a PubChem CID (320 unique CIDs; 33 no-CID rows are mixtures/measurement codes)
2. exclude mixtures / plant extracts (CANNABIS, OPIUM, POPPY, COCA LEAF); strip INCB footnote digits from names
3. eligible = max(ChEMBL human targets, PubChem active target genes) >= 10 AND min(...) >= 5 (at least one DB data-rich, the other not empty)
4. group by structure: Morgan r=2/2048 bits, Tanimoto, average linkage, cut distance 0.7
5. keep at most 2 per group, ranked by mean percentile of the two availability metrics

Limits: CTD was not used (bot check, not bypassed); PubChem gene counts are not species-filtered; ChEMBL target counts include
selectivity panels. Thresholds (10/5, 0.7, cap 2) are our choices; see the sensitivity table printed by `--sensitivity`.
Pesticide and psychiatric arms are NOT covered by this rule yet.

## FINAL compound list (2026-12-14): `compounds_final.csv` (49 compounds, 1,176 pairs)

Supersedes `compounds.csv` (hand-picked draft) and `compounds_incb_selected_FROZEN_28.csv` (pre-species-filter).
Availability = ChEMBL human targets and PubChem BioAssay target genes, where PubChem genes are species-filtered with NCBI Gene
(`experiment/00h_species_filter.py`) and counted as human + mouse + rat, rodent genes collapsed to human by upper-case symbol
(`pubchem_n_genes_hmr_orth`). Human-only counts are kept in `candidate_pool_availability.csv` for sensitivity checks.
Analysis should treat human genes as the primary result and rodent-derived genes as supporting evidence.

| arm | n | rule | script |
|---|---|---|---|
| narcotic / psychotropic (INCB) | 7 / 21 | max>=10 & min>=5, structure cut 0.7, cap 2 per group | 00f |
| psychiatric | 12 | WHO ATC N05A/N06A pool; max>=10 & min>=5; structure cut 0.8, 1 per group, top 12 by availability | 00g, 00i |
| pesticide | 9 | course pyrethroid/synergist list; PubChem genes >= 10 (ChEMBL does not cover these; documented exception) | 00g, 00i |

Known effects of the rules: morphine is not in the INCB list because codeine and levorphanol (same structure group) ranked higher under the cap of 2;
in the psychiatric arm risperidone sits in haloperidol's group, olanzapine/quetiapine in clozapine's, and amitriptyline/imipramine in chlorpromazine's group (tricyclics cluster with phenothiazines), so only the top-ranked member of each is kept.
