# Data Mining Final Project: Compound Interaction Candidates from Public Databases

한 줄 요약: 공개 DB 여러 개에서 물질별 표적/유전자/pathway/대사효소 정보를 모아 연결하고,
상호작용 가능성이 있는 물질 조합을 근거와 함께 찾는 프로젝트입니다.
(결과는 "계산상 가설"이며 치료제/해독제/복약 지침이 아닙니다.)

## Folder layout

```
data/         DB에서 추출한 정보 (분석에 필요한 부분만) + 추출 이력(provenance_log.csv)
experiment/   데이터 수집/연결/점수화/질환 연관성 분석 스크립트와 결과
skill/        보고서 작성용 AI 지침서 (SKILL.md) + 고정된 최종 결과(findings) + 그림/문서 생성 스크립트
report/       최종 보고서 (영문, docx/pdf) + figures/ tables/
```

## Pipeline (실제 분석 순서)

| Step | Script | Output |
|---|---|---|
| 1 | `experiment/01_pubchem_lookup.py` | `data/compounds.csv` (이름 -> CID, 확정/모호/미매칭 표시) |
| 2 | (직접 수집) ChEMBL/BindingDB/LINCS/CTD/AOP-Wiki/ClinPGx 등 | `data/profiles.csv` |
| 2b | `experiment/02_fetch_string.py` | `data/string_neighbors.csv` |
| 2c | (직접 수집) GEO / CTD 질환 유전자 | `data/disease_genes.csv` |
| 3 | `experiment/02b_expand_profiles.py` (선택) | `data/profiles_expanded.csv` |
| 4 | `experiment/03_score_pairs.py` | `experiment/results/pair_scores.csv`, `shared_entities.csv` |
| 5 | `experiment/04_disease_link.py` | `experiment/results/pair_disease_overlap.csv` |
| 6 | `experiment/05_freeze_findings.py` | `skill/findings/final_pairs.csv`, `evidence_table.csv` (결론 고정) |
| 7 | `skill/scripts/make_figures.py` | `report/figures/*.png`, `report/tables/*.md` |
| 8 | (Solar Pro4가 skill을 읽고 작성) | `report/report_draft.md` |
| 9 | `skill/scripts/build_report.py` | `report/final_report.docx` |

데이터 형식은 `data/README.md` 참고. 예시(가짜) 데이터로 전체 흐름을 돌려보려면:

```powershell
python data/examples/make_toy.py
python experiment/03_score_pairs.py --data-dir data/examples --profiles toy_profiles.csv --out-dir experiment/results_toy
python experiment/04_disease_link.py --data-dir data/examples --profiles toy_profiles.csv --disease toy_disease_genes.csv --results experiment/results_toy
```

## How the report is reproduced (graders)

1. Solar Pro4에게 `skill/SKILL.md`를 읽고 보고서를 작성하라고 지시한다.
2. 모델은 `skill/findings/`(고정된 결론), `data/`, `experiment/results/`를 근거로 `report/report_draft.md`를 쓴다.
3. `python skill/scripts/make_figures.py` 로 그림/표를 재생성하고, `python skill/scripts/build_report.py` 로 docx를 만든다.
4. 보고서 문장을 고치고 싶으면 보고서를 직접 고치지 말고 `skill/` 안의 지침을 고친다.

## Setup

```powershell
pip install -r requirements.txt
```

## Safety scope

공개 데이터와 문헌만 사용한다. 통제물질의 구매/합성/취급/투여, 용량 탐색, 독성 강화 조합의 실행은
다루지 않는다. 모든 후보는 계산상 가설이다. 자세한 문구 규칙은 `skill/references/safety_and_sources.md`.
