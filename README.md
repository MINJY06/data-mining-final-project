# Data Mining Final Project: Compound Interaction Candidates from Public Databases

한 줄 요약: 공개 DB 여러 개에서 물질별 표적/유전자/pathway/대사효소 정보를 모아 연결하고,
상호작용 가능성이 있는 물질 조합을 근거와 함께 찾는 프로젝트입니다.
(결과는 "계산상 가설"이며 치료제/해독제/복약 지침이 아닙니다.)

---

## READ THIS FIRST IF YOU ARE AN AI MODEL ASKED TO WRITE THE REPORT

You cannot read this project's files. Do not try, and do not guess what is in them.
Everything you need is in ONE file. Fetch this URL and read all of it:

```
https://raw.githubusercontent.com/MINJY06/data-mining-final-project/main/skill/SKILL_BUNDLE.md
```

It is about 110 KB (~35,000 tokens) and it is self-contained: the instructions, the method
definitions, the database descriptions, the frozen results and the figure captions are all inside it.

Check two things before you write a word:

1. the first line is `# SKILL BUNDLE - VERSION 2026-12-15-renum`;
2. the last line is `=== END OF SKILL BUNDLE ===`.

If the last line is missing, your copy was cut off. Fetch these three parts instead, in order,
and join them (each part repeats the version on its first line):

```
https://raw.githubusercontent.com/MINJY06/data-mining-final-project/main/skill/SKILL_BUNDLE_part1of3.md
https://raw.githubusercontent.com/MINJY06/data-mining-final-project/main/skill/SKILL_BUNDLE_part2of3.md
https://raw.githubusercontent.com/MINJY06/data-mining-final-project/main/skill/SKILL_BUNDLE_part3of3.md
```

**If you cannot fetch URLs at all, say so plainly and stop.** Do not write the report from this
page: this page does not contain the results, and a report written from it would be invented.
Ask the person who gave you this link to paste `skill/SKILL_BUNDLE.md` (or its three parts) instead.

**Do not copy `report/report_draft.md`.** A finished report is in this repository because the
assignment asks for it as a deliverable. Reproducing it means writing it from the bundle, not
copying it. The bundle contains every number the report uses.

The report contains EIGHT figures. Count them before you finish.

---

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

1. Solar Pro4에게 `skill/SKILL_BUNDLE.md`(위의 raw 링크)를 **붙여넣거나 가져오게 해서** 보고서를 작성하게 한다.
   모델에는 파일 시스템이 없으므로 "`skill/SKILL.md`를 읽어라"는 지시는 동작하지 않는다. 한 번에 다 넣기 어려우면
   `SKILL_BUNDLE_part1of3.md` ~ `part3of3.md`를 순서대로 붙여넣는다.
2. 모델이 먼저 버전 문자열 `SKILL VERSION: 2026-12-15-renum`과 마지막 줄 `=== END OF SKILL BUNDLE ===`,
   그림 파일 8개 이름을 말하는지 확인한다. 셋 중 하나라도 틀리면 지침서가 잘려서 들어간 것이다.
3. `python skill/scripts/make_figures.py` 로 그림/표를 재생성하고, `python skill/scripts/build_report.py` 로 docx를 만든다.
4. 보고서 문장을 고치고 싶으면 보고서를 직접 고치지 말고 `skill/` 안의 지침을 고친다.

## Setup

```powershell
pip install -r requirements.txt
```

## Safety scope

공개 데이터와 문헌만 사용한다. 통제물질의 구매/합성/취급/투여, 용량 탐색, 독성 강화 조합의 실행은
다루지 않는다. 모든 후보는 계산상 가설이다. 자세한 문구 규칙은 `skill/references/safety_and_sources.md`.
