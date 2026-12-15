# 보고서 작성 가이드 (한국어 작업용)

이 파일은 **직접 영문 보고서를 쓸 때 옆에 두고 보는 작업 노트**입니다.
제출물 명세가 아니라 개인 작업 보조 문서이고, 보고서 본문은 영어로 씁니다.

> **숫자 출처 원칙**
> 아래 숫자는 `skill/findings/fact_sheet.md`(2026-12-15 생성본)에서 그대로 옮긴 것입니다.
> 분석을 다시 돌리면 팩트시트가 바뀔 수 있으니, **쓰기 직전에 팩트시트를 한 번 열어 대조**하세요.
> 팩트시트에 없는 숫자는 쓰지 않습니다. 기억으로 숫자를 채우지 않습니다.

---

## 0. 전체 설계

| 항목 | 기준 |
|---|---|
| 분량 | 본문 **3,500 단어 이하** (표·캡션·참고문헌 제외), 10–12쪽 목표, 상한 20쪽 |
| 언어 | 영어만 |
| 그림 | Fig. 1–5 + Fig. S1, S2 — **모두 이미 생성됨. 다시 그리지 말 것** |
| 표 | Table 1, Table 2 + `table_pgx.md` |

**짧게 쓰는 게 유리합니다.** 채점 기준에 가독성이 20점 있습니다.

### 절별 단어 배분 (합계 3,420)

```
1. Abstract                    150
2. Introduction                200
3. Data sources                300   + Table 1 + Fig. 1 + Fig. S1
4. Linking method              400
5. Results                   1,400   + Fig. 2, 3, 4, 5 + Table 2 + Fig. S2
6. Limitations               　 300
7. Conclusion                  120
```

### 그림 넣는 규칙

생성된 그림은 **전부 본문에 넣고**, 각각 **본문에서 번호로 인용**해야 합니다 (`Fig. 2 shows ...`).
그림 아래에는 `skill/findings/figure_captions.md`의 take-away를 **자기 문장으로 바꿔서** 한두 줄 답니다.

---

## 1. Abstract (150단어)

반드시 들어갈 5가지:

| 요소 | 내용 |
|---|---|
| 질문 | 공개 DB를 엮어서 상호작용 가능성이 있는 물질 조합을 찾을 수 있는가 |
| **DB 개수** | **12개 사용** (별도로 2개는 시도 후 폐기) |
| 방법 한 문장 | 공유 표적 유전자 + 공유 pathway + 대사효소 관계로 1,128쌍 점수화 |
| **최종 조합 수** | **6쌍** |
| 한 줄 한계 | 아래 중 **하나만** 고르기 |

한 줄 한계는 이걸 추천합니다 (가장 정직하고 핵심적):

> The score ranks metabolic interactions well (PK AUROC 0.86) but fails on additive
> pharmacodynamic pairs (sedation AUROC 0.37), so the results are prioritisation
> hypotheses, not predictions.

---

## 2. Introduction (200단어)

세 가지만:

1. **왜 중요한가** — 향정신성·통제 물질과 정신과 약물이 함께 노출되는 상황은 실제로 흔하고, 신경독성·정신과적 이상반응이 조합에서 증폭되거나 상쇄될 수 있다
2. **질문** — 어떤 조합이 상호작용 가능성이 높고, 그 근거는 무엇인가
3. **범위** — 공개 데이터와 문헌만 사용, 결과는 계산상 가설

마지막 문장에 범위 제한을 못 박으세요. 뒤에서 반복할 필요가 없어집니다.

---

## 3. Data sources (300단어) + Table 1 + Fig. 1 + Fig. S1

### 써야 할 DB와 역할

| 역할 | DB |
|---|---|
| 물질 목록 | INCB, WHO ATC (N05A/N06A), 수업 농약 목록 |
| ID 매핑 | PubChem (CID), NCBI Gene |
| 표적 유전자 | ChEMBL, PubChem BioAssay |
| Pathway | STRING (KEGG, Reactome, WikiPathways) |
| 대사효소·개인차 | ClinPGx |
| 화학물질–유전자 | CTD |
| 질환 유전자 | GEO (3개 시리즈) |
| 약리 분류 | PubChem / MeSH |
| 문헌·공식문서 | PubMed, FDA/DailyMed 라벨, WHO 문서 |

### 핵심 숫자

```
최종 물질           49개 = 향정신성 21 + 정신과 12 + 농약 9 + 마약 7
점수화된 물질        48개 (cyphenothrin은 potency 필터 후 인간 유전자 0 → 제외)
→ 쌍                1,128개
표적 유전자 행       1,950 (ChEMBL 531 + PubChem BioAssay 1,419)
Pathway 행          2,503
```

### 선정 규칙 (Fig. 1)

```
INCB      CID 있는 320개 → 혼합물 1 제거 → 319
          데이터 충분(한쪽 ≥10, 다른쪽 ≥5) 44 → 구조군 19 → 군당 최대 2개 = 28
정신과약   ATC N05A/N06A 134 → 충분 103 → 구조군 21 → 군당 1개, 상위 12 = 12
농약      13 → PubChem 유전자 ≥10 = 9
```

구조 군집: Morgan fingerprint (radius 2, 2048 bit), Tanimoto, average linkage, cut 0.7 / 0.8.

> **꼭 쓸 것:** 임계값 10, 5, 0.7, 0.8, 군당 2개 상한은 **저자가 정한 값이고 문헌 근거가 아닙니다.**

---

## 4. Linking method (400단어)

### 연결 방식

- 물질은 **PubChem CID**로 통일, 유전자는 **HGNC 심볼**로 통일
- **종(species) 처리**: 인간 유전자만 사용. 마이크로어레이와 RNA-seq은 **병합하지 않음**

### 근거 등급과 가중치

| 등급 | 조건 | 가중치 |
|---|---|---|
| tier 1 | ChEMBL 전체 / PubChem active + potency ≤ 10 µM | 1.0 |
| tier 2 | PubChem active, potency 값 없음 / CTD | 0.6 |
| tier 3 | (민감도 분석용) | 0.3 |

potency > 10 µM는 버립니다 (고농도 "active"는 세포독성 artefact인 경우가 많음, Judson 2016).

유전자 가중치 = **등급 가중치 × IDF**. 흔한 유전자일수록 적게 칩니다.

### 점수식

```
score_base = 0.571 × target_wJaccard + 0.429 × pathway_wJaccard
효소 관계가 문서화된 쌍만:  score = 0.7 × score_base + 0.3 × mechanism
mechanism = 1.0 (한쪽이 다른 쪽 대사효소를 억제) / 0.5 (같은 효소의 기질)
```

- 효소 근거가 **없다고 점수를 깎지 않습니다** (데이터 없음 ≠ 상호작용 없음)
- `score_noenzyme` = 효소층을 뺀 **독립 점수**

### 유의성

겹침은 **초기하 검정 + BH FDR**. 두 가지로 돌립니다:

- **all** — 전체 유전자
- **nohub** — 전체 물질의 25% 이상에 등장하는 **hub 유전자 25개 제거**

**robust = 두 조건 모두에서 상위 100위** → **82쌍**

> **꼭 쓸 것:** 초기하 배경집합이 관측된 유전자 합집합(~400개)이라 **p값은 낙관적**입니다. 순위와 no-hub 결과를 믿으세요.
> **그리고:** PubChem BioAssay는 ChEMBL 레코드를 포함하므로 **두 소스의 일치는 독립 검증이 아닙니다.**

---

## 5. Results (1,400단어) — 가장 중요

### 5.1 개요 (Fig. 2, 보조로 Fig. S2) — 약 200단어

```
target FDR < 0.05       325쌍 (전체) / 77쌍 (hub 제거)
robust                   82쌍
그중 서로 다른 arm        40쌍  ← Fig. 2의 빨간 박스
```

상위 조합이 알아볼 수 있는 표적으로 설명된다는 점을 쓰세요: NMDA 수용체(GRIN*), 모노아민 수송체(SLC6A2/3/4), 세로토닌·도파민·아드레날린 수용체.

주의 사례도 하나: `amphetamine + sulpiride`는 공유 유전자가 **carbonic anhydrase** 계열이라 assay 패널 artefact일 수 있습니다.

### 5.2 최종 조합 선정 (Table 2, Fig. 3) — 약 250단어

**4단계 규칙**을 순서대로 쓰고 숫자를 붙이세요:

```
1,128쌍
  → robust (두 조건 상위 100)            82
  → 서로 다른 arm (cross-class)          40
  → 문헌 근거 확인                        40
  → 방향(direction)이 알려진 쌍            9
  → 상위 6쌍
```

**Table 2는 캡션 아래 caveat 블록까지 통째로 옮겨야 합니다.** caveat 생략은 감점 요인입니다.

> **반드시 쓸 것:** 공유 유전자 **147개 (pair, gene) 조합 중 방향이 확인된 건 22개뿐**이고 125개는 unknown입니다. 방향 정보는 대부분 없습니다.

### 5.3 최종 6쌍, 각 120단어 이하 — 약 720단어

각 문단 구성: **공유 표적/pathway → 기전 → 방향 판정 → 문헌이 지지하는가 → 출처 → caveat**

| # | 조합 | 점수 | 방향 | 문헌 |
|---|---|---|---|---|
| 1 | levorphanol + phencyclidine | 0.686 | 강해짐 | 지지 (PMID 3039122, 생쥐 신경세포) |
| 2 | LSD + mianserin | 0.526 | 약해짐 | 지지 (계열 수준) |
| 3 | LSD + aripiprazole | 0.499 | 약해짐 | 지지 (계열 수준) |
| 4 | psilocin + mianserin | 0.477 | **혼합** | 지지 (계열 수준) |
| 5 | mdma + sertraline | 0.470 | 약해짐 | 지지 |
| 6 | cocaine + mazindol | 0.450 | 강해짐 | **없음** |

**"강해짐"은 1번과 6번 두 개, "약해짐"은 2·3·5번, 4번은 혼합입니다.**
4번을 "약해짐"에 넣지 마세요 — 일부 표적은 더해지고 일부는 상쇄됩니다.

**빠뜨리면 안 되는 caveat 3개** (`final_pairs.csv`의 해당 컬럼을 그대로 반영):

- **mdma + sertraline** — `direction_caveat`: MDMA는 수송체 **기질/방출제**라 단순 차단제와 다른 축입니다
- **LSD + mianserin**, **cocaine + mazindol** — `class_caveat`: 같은 MeSH 약리 분류를 공유합니다
- **cocaine + mazindol** — `robustness_caveat`: **공유 표적이 전부 hub 유전자**라 no-hub 분석에서는 겹침이 0이고, pathway Jaccard 1.0도 좁은 쪽 물질의 pathway가 9개뿐이라 정보가 없습니다

> **cocaine + mazindol은 빼지 말고, 약점을 다 쓰면서 남기세요.** 이게 중요합니다.
> 선정 규칙 2(서로 다른 arm)가 **행정적 분류**를 비교하기 때문에 통과한 쌍입니다. 결과를 본 뒤 규칙을 바꾸는 것이 이 프로젝트가 피하는 행위라 규칙을 고치지 않았습니다. **약점을 보고하되, 손대서 없애지 않습니다.**

2·3번의 문헌 근거는 ketanserin(5-HT2A 길항제)이 LSD 200 µg의 주관적 효과를 막고, 투여 후에는 지속시간을 8.5시간 → 3.5시간으로 줄였다는 인체 연구입니다. **우리 물질은 ketanserin이 아니므로 "기전 수준" 확인이지 "약물 수준"이 아닙니다.**

### 5.4 검증 (Fig. 5) + 약리 분류층 — 약 180단어

정답셋 60쌍 (PK 14 / PD 46) 대비 AUROC:

| 점수 | PK | PD |
|---|---|---|
| score (효소층 포함) | 0.83 | 0.56 |
| **score_noenzyme (독립)** | **0.86** | 0.55 |
| target_wjaccard | 0.86 | 0.58 |

**PD를 쪼개면 실패가 어디 있는지 보입니다:**

```
진정 작용 쌍 (오피오이드/바르비투르 + 벤조디아제핀, 28쌍)   0.37   ← 우연보다 나쁨
세로토닌·MAOI·QT 쌍 (18쌍)                              0.86
```

> **순환성 경고 — 반드시:** 효소 데이터(ClinPGx, 라벨)와 정답셋이 **둘 다 라벨 기반**이라 `score`의 PK 검증은 독립적이지 않습니다. **독립 결과는 `score_noenzyme`** 로 인용하세요.

**약리 분류층** (fact sheet 16절) — AUROC **두 개를 모두** 쓰고, caveat **세 개를 모두** 씁니다:

```
사전 지정 CNS depressant 규칙  →  진정 쌍 AUROC 0.98 (p 9.9e-100, n=28), 28/28 적발
같은 쌍에 대한 본 점수          →  0.37
```

| caveat | 내용 |
|---|---|
| 1 | **부분적으로 순환적** — 정답셋 자체가 "계열 대 계열" 규제 경고이고 규칙도 계열을 봅니다. "발견했다"가 아니라 **"이 유형은 분자 데이터가 아니라 사람이 정리한 약리 지식으로만 닿는다"** 가 올바른 해석 |
| 2 | **특이적이고 만능이 아님** — 1,128쌍 중 66쌍(5.9%)만 적발. 진정 외 PD 0.48, PK 0.48로 **둘 다 우연 수준** |
| 3 | **우리 목록의 결함을 그대로 노출** — `Anti-Anxiety Agents`는 기전이 아니라 **적응증** 분류라 SSRI(fluvoxamine)가 끌려 들어옵니다. 이걸 뺀 사후 변형은 55쌍을 적발하고 여전히 28/28. **사전 지정 규칙이 주 결과이고, 변형은 "사후(post-hoc)"라고 표시** |

정답셋 밖에서 추가로 적발된 38쌍은 **세 그룹으로 나눠서만** 씁니다. **38개를 한 표로 내지 말고, 최종 6쌍에 넣지도 마세요.**

| 그룹 | 수 | 처리 |
|---|---|---|
| A 같은 arm | 21 | **한 문장**으로 요약. 오피오이드 둘이 더 졸린 건 발견이 아님 |
| **B 보고 대상** | **6** | **이것만 예시로 제시.** 전부 오피오이드 + phenobarbital |
| C 우리 위양성 | 11 | 전부 fluvoxamine, 전부 `Anti-Anxiety Agents` 때문. **후보가 아니라 결함의 증거로** |

B 그룹이 사각지대의 구체적 얼굴입니다:

```
methadone + phenobarbital          공유 유전자 6, 점수 0.04
fentanyl + phenobarbital                      3,      0.01
codeine + phenobarbital                       2,      0.01
dextropropoxyphene + phenobarbital            0,      0.00
levorphanol + phenobarbital                   0,      0.00
pethidine + phenobarbital                     0,      0.00
```

**3쌍은 공유 유전자가 0이고 점수 0.00** — 나머지 163개 0점 쌍과 같은 바닥에 있습니다. 그런데 둘 다 CNS 억제제입니다. 지금까지 사각지대는 "AUROC 0.37"이라는 숫자였는데, 이 쌍들로 **이름을 붙여** 말할 수 있습니다.

C 그룹 정직성 한 줄: `fluvoxamine + methadone`은 **실제 문서화된 상호작용**이지만, 기전은 CYP 억제로 메타돈 농도가 오르는 것이지 CNS 억제 가산이 아닙니다. **맞는 답을 틀린 이유로 맞힌 것.**

### 5.5 신경·정신과 연관과 개인차 (Fig. 6, `table_pgx.md`) — 약 50단어

> **GEO 질환층은 쌍 수준에서 null입니다.** 192개 물질×맥락 검정 중 **q < 0.05가 0개**. 쌍 수준 p값은 근거로 제시하면 안 됩니다.
> 다만 **유전자 이름은 서술적으로 언급 가능**: OUD 측좌핵의 ADRA2A·HTR1A, 우울증/OUD DLPFC의 CCL2·SELE·CXCL8·THBD·PLAUR. 조현병 세트(GSE87194)는 **FDR ≤ 0.05 통과 유전자가 0개**라 조현병 연관은 쓰지 마세요.

**개인차(보너스)** — CPIC/DPWG 가이드라인이 있는 물질과 유전자는 `table_pgx.md` (98행). 핵심 해석 한 문장:

> CYP2D6나 CYP2C19 억제제는 정상 대사자를 저대사자처럼 행동하게 만들 수 있고(phenoconversion), 따라서 같은 조합이라도 개인의 유전형과 병용약에 따라 위험이 달라집니다.

**용량이나 복약 지침은 절대 쓰지 않습니다.**

---

## 6. Limitations (300단어)

빠짐없이 다 넣으세요. 여기가 점수를 지키는 곳입니다.

- **종 혼합** — 인간 유전자만 썼지만 일부 문헌 근거는 동물 (1번 조합의 PMID 3039122는 생쥐 신경세포)
- **ID 매핑** 손실
- **실험 검증 없음** — 전부 계산상 가설
- **DB 편향** — CTD 큐레이션은 많이 연구된 물질에 유리 (cocaine, clozapine, deltamethrin)
- **임계값이 저자 선택** — 10 µM, ≥10/≥5, 0.7/0.8, 군당 2개, hub 25%
- **PD 쌍 미검출** — 특히 진정 가산 (0.37). 그걸 회복하는 건 **사람이 만든 분류층뿐**이고 그것도 부분적으로 순환적
- **NOT USED 레이어 전부 명시**:
  - openFDA FAERS — 49개 중 22개만 커버, PD 0.53 / PK 0.56 (우연 수준), 동시보고와 Spearman 0.69로 교란. **미사용**
  - AOP-Wiki — 두 번 시도. stressor 경로는 11/49 커버리지로 기각, MIE-유전자 경로는 41/49까지 올렸지만 **후보 4쌍이 전부 방향 불일치로 기각 → 최종 수확 0쌍**
  - Pathway 층 — 공유 pathway가 일반적인 CNS 용어뿐이라 PD 쌍 개선 실패
- **참고문헌 미검증** — 정답셋 60쌍 중 **verified 13 / class-level 40 / secondary-only 7**
- **우리 정답셋의 오인용** — QT 3쌍(haloperidol+chlorpromazine, haloperidol+citalopram, chlorpromazine+citalopram)이 **두 약 어느 쪽도 언급하지 않는 methadone 라벨**을 인용. 각 약 자체 라벨은 읽지 않았음. **QT 6쌍 전부 계열 수준 추론**
- **죽은 URL 2개** — 2016 FDA Drug Safety Communication(404, ARCHIVED 표시), FDA CYP2D6 페이지(404). 대체 URL을 접근일 **2026-12-14**와 함께 인용
- **적용 범위 불일치** — FDA 조치는 미국 유통 제품 대상인데 dextropropoxyphene은 미국 철수, nordazepam은 미유통
- **WHO PBO 문서 해석** — 그 문서는 "cytochrome P450"이라는 단어를 쓰지 않습니다. 우리의 "CYP 억제" 표현은 **해석**이고, 해당 7쌍은 secondary-only
- **PK AUROC 불안정** — PBO 7쌍을 빼면 PK가 7쌍만 남아 추정이 불안정
- **진정 쌍은 본질적으로 계열 수준** — 쌍 특이적 1차 연구를 못 찾았으므로 PD AUROC는 **규제 계열 라벨 대비** 측정값
- **반대 근거** — Cheng, Kovács, Barabási 2019 (Nat Commun 10:1197): 공유 표적은 치료적 약물 조합을 예측하지 못함. **우리 점수는 검증된 예측기가 아니라 가설 우선순위 도구**

### 안전 문구 (필수, 그대로 취지 유지)

> This analysis uses public data and literature only. It does not involve the purchase,
> synthesis, handling or administration of controlled substances, self-experimentation,
> or any search for combinations or doses that would increase toxicity. The computational
> candidates are not therapeutics or clinically validated antidotes and must not be used
> for poisoning response or medication decisions.

---

## 7. Conclusion (120단어)

- 어떤 조합인지 (6쌍, 방향별로)
- 왜 후속 연구 가치가 있는지
- **무엇이 이 가설을 반증할 것인지** — 이 항목을 빼먹기 쉽습니다

반증 조건 예시: 해당 조합의 공유 표적에서 기능적 길항/상가 작용이 세포 수준에서 재현되지 않으면, 혹은 방향 판정이 틀렸다면 가설은 무너집니다.

---

## 절대 하면 안 되는 것

| 금지 | 이유 |
|---|---|
| 팩트시트에 없는 숫자 쓰기 | 출처 없는 숫자가 됨 |
| 블로그 인용 | 채점에서 **감점** |
| 38쌍을 한 표로 내기 | A/B/C로 나눠야 함 |
| B 그룹 6쌍을 최종 조합에 넣기 | 최종은 6쌍 그대로 |
| cocaine + mazindol 빼기 | 약점을 쓰되 남기기로 **확정** |
| Table 2 caveat 블록 생략 | 필수 |
| 용량·합성·입수 정보 | 안전 범위 위반 |
| 조현병 연관 주장 | 유의 유전자 0개 |
| 쌍 수준 GEO p값을 근거로 제시 | 검정이 독립이 아님 |
| 분류층을 점수에 합치기 | 절대 금지, 실제로도 안 합쳐져 있음 |
| 분류층을 "발견"이라 부르기 | 부분적으로 순환적 |

---

## 쓰기 전 체크리스트

- [ ] `skill/findings/fact_sheet.md`를 열어 숫자 대조했다
- [ ] `report/tables/table2_final_pairs.md`의 caveat 블록을 통째로 넣었다
- [ ] Fig. 1–5, S1, S2를 전부 넣고 본문에서 번호로 인용했다
- [ ] 각 그림 아래 take-away를 내 문장으로 한두 줄 달았다
- [ ] AUROC을 쓸 때 `score`와 `score_noenzyme`을 구분했다
- [ ] 분류층 AUROC을 0.98과 0.37 **둘 다** 썼다
- [ ] caveat 3종(direction / class / robustness)이 5.3 본문에 다 나온다
- [ ] Limitations에 NOT USED 레이어가 다 들어갔다
- [ ] 안전 문구가 들어갔다
- [ ] 본문이 3,500단어 이하다
