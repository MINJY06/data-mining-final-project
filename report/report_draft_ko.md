# 공개 데이터베이스에서 찾은 화합물 상호작용 후보: 교차 DB 마이닝 보고서

> **이 파일은 제출용이 아닙니다.** 제출본은 영문 `report/report_draft.md`(및 `final_report.docx`/`.pdf`)이며,
> 이 문서는 내용 확인용 한국어 대역본입니다. 영문본이 바뀌면 이 파일도 다시 번역해야 합니다.
> 숫자·유전자 기호·PMID·DOI는 영문본과 글자 단위로 같습니다.

## 초록 (Abstract)

**질문:** 국제 통제 마약, 향정신성 물질, 정신과 약물, 농약 가운데 **어떤 조합이 서로의 효과를 강화하거나 약화시킬 수 있는가**를 공개 데이터베이스만으로 판단할 수 있는가? **데이터 출처:** 공개 출처 12개를 사용했다(INCB, WHO ATC, PubChem, NCBI Gene, ChEMBL, STRING, ClinPGx, CTD, GEO, PubMed, FDA/DailyMed 라벨, WHO 문서). 두 개(openFDA FAERS, AOP-Wiki)는 조회했으나 기각하고 음성 결과로 보고한다. **방법:** 화합물별로 표적 유전자·pathway·효소 관계를 추출하고, IDF 하향 가중을 적용한 가중 Jaccard 중첩, BH-FDR 보정을 거친 초기하 검정, 그리고 별도의 약리 계열(class) 레이어로 쌍을 점수화했다. **최종 조합:** 네 가지 명시 규칙(robust, 교차 계열, DB 2개 이상 근거, 방향성 확인)으로 **여섯 쌍**을 확정했다. **주의:** 결과는 공개 데이터에서 나온 후보 가설이다.

## 서론 (Introduction)

향정신성·통제 물질 간 상호작용과 신경독성·정신과적 부작용이 중요한 이유는, 함께 노출될 경우 각 약물의 효과 자체가 달라질 수 있기 때문이다. 여기서 던지는 질문은 더 구체적이다 — **조합에 대한 임상 연구가 나오기 전에**, 공개된 분자·약리·질환 데이터만으로 *어떤* 쌍이 상호작용할 수 있고 그 **방향(더 강해지는지 약해지는지)**까지 짚어낼 수 있는가?



## 데이터 출처 (Data sources)

실제로 사용한 공개 출처는 **12개**다. 두 개(openFDA FAERS, AOP-Wiki)는 조회했으나 기각했고 6장에서 음성 결과로 보고한다.

**화합물 목록.** 출발점은 INCB Yellow List(1961년 협약, 마약)와 Green List(1971년 협약, 향정신성 물질)이며 PubChem CID에 매칭했다. INCB 목록은 각국 법정 목록이나 임상에서 쓰이는 정신과 약물 전체와 동일하지 않다. 매칭되지 않거나 모호한 PubChem 연결은 **추측하지 않고 제외**했다. 두 개 풀을 추가했다 — WHO ATC 분류 **N05A(항정신병약)**·**N06A(항우울제)**로 정신과 약물 풀을, 그리고 수업에서 제공한 농약 목록을 썼다.

CID가 확인된 INCB 화합물 320개에서 규칙 기반 깔때기를 거쳐 28개를 선별했고(그림 1), 정신과 계열 12개와 농약 계열 9개를 더해 **총 49개**가 되었다(향정신성 21, 정신과 12, 농약 9, 마약 7).

선별 규칙은 두 단계다. (1) **데이터 충분성** — max(ChEMBL 인간 표적 수, PubChem 유전자 수) ≥ 10이고 min ≥ 5. (2) **구조 다양성** — Morgan fingerprint(r=2, 2048비트), Tanimoto 거리, average linkage 군집화, 절단값 INCB 0.7 / 정신과 0.8, 한 군집당 데이터 가용성 상위 **최대 2개**.

**표적 유전자.** 인간 표적 유전자는 ChEMBL(pChEMBL ≥ 5, 등급 1)과 PubChem BioAssay에서 수집했다. PubChem BioAssay에서 active이면서 역가 ≤ 10 µM인 것은 등급 1, 역가 없이 active인 것은 등급 2로 두었고, **역가 10 µM 초과는 세포독성 버스트 대조로 간주해 버렸다**(Judson 외 2016). 근거 등급은 1 = 실험(가중치 1.0), 2 = 문헌 기반(0.6), 3 = 예측(0.3)이다. **PubChem BioAssay는 ChEMBL 레코드를 포함하므로, 둘의 일치는 독립적인 확증이 아니다.**

**Pathway 및 추가 레이어.** 각 화합물의 인간 유전자 집합을 STRING으로 KEGG·Reactome·WikiPathways에 대해 농축 분석(FDR ≤ 0.05, 유전자 2개 이상, 등급 2)하여 42개 화합물에 대해 pathway 행 2,503개를 얻었다. 효소 관계는 ClinPGx(구 PharmGKB)에서 가져왔다 — 31개 화합물에 효소 행 92개, 23개 화합물에 PGx 레코드 495개. CTD의 큐레이션된 화학물질-유전자 상호작용(직접 작용만)에서 44개 화합물에 대해 732개 행이 등급 2로 점수에 들어갔다. 질환 유전자 집합은 GEO bulk RNA-seq 3건과 CTD 질환 페이지 5건에서 얻었다. 종(species) 판정에는 NCBI Gene을 썼고, 인간을 기준으로 하되 마우스·랫 유전자는 자격 판정 단계에서만 인간 기호로 접어 넣었다.

추출한 레코드 수는 표 1에 있다.

**표 1. 데이터베이스 × 엔티티 유형별 레코드 수와 포함 화합물 수.**

| 데이터베이스 | 엔티티 유형 | 행 수 | 화합물 수 |
|---|---|---|---|
| STRING 농축분석 (KEGG, Reactome, WikiPathways) | pathway | 2503 | 42 |
| PubChem BioAssay | 유전자 | 1419 | 48 |
| CTD | 유전자 | 732 | 44 |
| ChEMBL | 유전자 | 531 | 39 |
| PubChem BioAssay | 효소 | 38 | 18 |
| ClinPGx | 효소 | 31 | 17 |
| ChEMBL | 효소 | 23 | 9 |
| **합계** | | **5277** | |

![그림 1. 세 개 풀(INCB 통제물질, WHO ATC N05A/N06A 정신과 약물, 농약 목록)에서 49개 화합물을 규칙 기반으로 선별한 흐름도. 각 단계는 데이터 가용성 또는 구조 다양성 필터다.](figures/fig1_selection_funnel.png)

![그림 S1. 데이터베이스·엔티티 유형별 추출 레코드 수(ChEMBL과 PubChem BioAssay에서 유전자 행 1,950개, STRING 농축분석에서 pathway 행 2,503개).](figures/figS1_data_coverage.png)

## 데이터 연결 방법 (Linking method)

**식별자 매핑.** 화합물은 INCB IDS 코드(있는 경우)와 PubChem CID로 식별하며, `cid_status`가 `confirmed`가 아닌 화합물은 제외했다. 유전자는 대문자 공식 기호로 비교한다. 타 종 엔티티는 기호만으로 비교하고 `species` 열에 표시했는데, 이는 **근사(approximation)**다. 주 분석은 인간 유전자만 사용하며, `--species hmr` 옵션으로 마우스·랫 유전자를 인간 기호로 접어 넣은 민감도 분석을 따로 돌린다.

**점수 공식.** 화합물 쌍 A, B와 레벨 L ∈ {표적(유전자/단백질), pathway}에 대해:

```
w_X(e) = evidence_weight(tier) x IDF(e),   IDF(e) = ln(N / df(e)) / ln(N)
wJaccard_L(A,B) = sum_e min(w_A(e), w_B(e)) / sum_e max(w_A(e), w_B(e))
```

여기서 N은 점수화 대상 화합물 수, df(e)는 엔티티 e를 가진 화합물 수다. **N은 49가 아니라 48이다.** cyphenothrin은 마우스·쥐 유전자 수로 선정 기준을 통과했지만 인간 표적 유전자가 하나도 없어, 인간 전용 주분석에서 빠진다. 그래서 쌍 수는 C(48,2) = **1,128**이다. IDF 가중은 정보검색에서 빌려온 것으로(Spärck Jones 1972), **화학물질-유전자 중첩에 쓰는 것은 동료심사된 검증이 없는 응용**이다. 그래서 허브 제외 실행(화합물의 25% 이상에 등장하는 엔티티를 제거)을 **항상 나란히 보고한다**. 두 실행 모두에서 상위 100위 안에 드는 쌍을 *robust*라 부른다. 이 100이라는 수는 **유의성 기준이 아니라 순위 안정성 기준**이다. 허브 엔티티를 지워도 그 쌍이 살아남는지를 묻는 것이므로, 어떤 쌍도 들여다보기 전에 먼저 고정했다. 1,128쌍의 상위 약 9%에 해당하고, 허브 제외 실행에서 FDR < 0.05를 통과한 77쌍과 같은 자릿수라서 유의 집합을 통째로 삼키지도, 그 안을 잘라 들어가지도 않는다. 이 값에 대한 민감도 분석은 하지 않았다.

초기하 꼬리 확률 p = P(중첩 ≥ 관측값)(Fisher 정확검정과 동치; Rivals 외 2007)을 레벨별로 계산하고, 전체 쌍에 대해 Benjamini-Hochberg 절차로 보정한다(Benjamini & Hochberg 1995). 유전자 전체집합은 관측된 유전자의 합집합(약 400개, 약리학적으로 편향)이므로 **p값은 낙관적**이며, 주된 산출물은 **순위**다.

쌍 점수는 다음과 같다.

```
score = 0.4 x wJaccard_target + 0.3 x wJaccard_pathway + 0.3 x M
```

M(메커니즘 항)은 한 화합물이 다른 화합물의 기질(substrate)인 효소를 저해하면 1.0, 둘 다 같은 효소의 기질이면 0.5, 그 외 0이다. 효소 데이터는 ClinPGx `substrate_of`(CPIC/DPWG 가이드라인, 약물 라벨 주석, 또는 임상 주석 1A–2B = 등급 1; Metabolism/PK 또는 Dosage 유형의 level 3 = 등급 2)와, CYP 패널 5종(CYP1A2, 2C9, 2C19, 2D6, 3A4)에 대한 등급 1 활성에서 온 `inhibits`에서 나온다. **메커니즘 정보가 없다고 해서 점수를 깎지는 않는다** — 효소 데이터가 불완전하기 때문이다(불법 물질과 농약은 대부분 없음).

결합 규칙은 이렇다. `score_base = 0.571 x target + 0.429 x pathway`(모든 쌍에 존재하는 두 레이어에 대해 가중치 재정규화). M > 0이면 `score = 0.7 x score_base + 0.3 x M`, 아니면 `score = score_base`. `score_noenzyme`(= score_base)는 **독립 검증 점수**로 따로 보관하는데, 효소 데이터와 정답 목록이 둘 다 라벨 기반이라 **순환 논리**가 되기 때문이다. 가중치는 모델링 선택이다.

**작용 방향(Direction of effect).** `profiles.csv`는 화합물이 어떤 유전자에 **활성이 있다**는 것만 기록할 뿐, 그 유전자 산물을 **켜는지 끄는지**는 담지 않는다. 모든 프로파일을 방향성까지 포함해 다시 만드는 일은 범위 밖이었다. 그래서 방향성은 **레이어가 아니라 순위 위에 얹는 주석**으로 처리해, 교차 계열 robust 상위 12쌍의 공유 유전자에 대해서만 조사했다 — 화합물-유전자 조회 147건을 하나씩 수작업으로 확인한 양이다. 12는 **선별이 아니라 순위 절단**이다. 규칙 1–3이 이미 만들어 놓은 목록의 윗부분일 뿐이다. 출처는 (0) 직접 확보한 문서(FDA 라벨, PubMed 초록 1건)에서 원문 인용과 함께 손으로 큐레이션한 `data/direction_curated.csv`, (1) ChEMBL의 큐레이션된 `mechanism`(분자와 모분자 양쪽으로 조회), (2) PubChem assay mode(agonist/antagonist/releaser로 명명된 assay에서 Active인 경우)다.

레이어는 **활성화(activates) / 차단(blocks) / 방출(releases)** 세 범주를 갖는다. 세 번째가 존재하는 이유는, MDMA와 암페타민류가 모노아민 수송체에 **실려 들어가 수송체를 역전시키기** 때문이다. 즉 그 수송체를 차단하는 약물은 이들에게 **더해지는 게 아니라 막는다**.

두 방향이 어떻게 결합하는지는 스크립트에 명시돼 있다 — activates+activates, blocks+blocks, releases+releases = **같은 방향**; activates+blocks, blocks+releases = **반대**; activates+releases는 **미해결**. **커버리지가 낮고(147개 중 22개 해결)**, 그 낮은 커버리지 자체가 하나의 결과다.

## 결과 (Results)

### 5.1 개요: 상위 교차 계열 쌍

그림 2는 robust 교차 계열 40쌍 가운데 가장 강한 12쌍을 공유 유전자·pathway 수와 함께 보여준다.

![그림 2. 서로 다른 화합물 계열 간 가장 강한 후보 12쌍(허브 유전자 포함·제외 양쪽에서 상위 100위를 유지하는 40쌍 중). 공유 유전자 수, 공유 pathway 수, 대표 공유 유전자를 함께 표시했다. 확정된 상호작용이 아니라 후보다.](figures/fig2_top_pairs.png)

![그림 S2. 전체 1,128개 화합물 쌍. 패널 A는 상호작용 가능성 점수의 분포(로그 카운트 축)이며 최종 6쌍을 빨간색으로 표시했다. 대부분의 쌍은 0 근처에 몰려 있으나 269쌍이 0.30 이상이다. 패널 B는 같은 점수를 어느 두 계열이 만나는지로 나눈 것이다. 같은 계열이라는 사실만으로 점수가 올라가지는 않는다(동일 계열 중앙값 0.032, 상이 계열 0.030, Mann-Whitney p = 0.52). 점수를 끌어올리는 것은 특정 계열 조합이다.](figures/figS2_score_distribution.png)

점수화한 1,128쌍 중 표적 중첩 FDR < 0.05인 쌍은 전체 유전자 기준 325개, 허브 제외 시 77개였고, **82쌍이 robust**였다. 가장 강한 robust 교차 계열 쌍은 levorphanol + phencyclidine (0.686), LSD + mianserin (0.526), LSD + aripiprazole (0.499), psilocin + mianserin (0.477), mdma + sertraline (0.470), cocaine + mazindol (0.450)이다.

### 5.2 최종 조합

최종 쌍은 네 가지 규칙으로 확정했다. (1) *robust*. (2) *교차 계열* — 두 화합물이 서로 다른 계열에서 올 것. (3) *근거* — 점수 ≥ 0.1이고 공유 엔티티가 **DB 2개 이상**에서 나올 것. (4) *방향성 확인* — 공유 표적 유전자 중 **양쪽 화합물 모두에서 방향이 확인된 것이 최소 1개**.

깔때기: 1,128쌍 → robust 82 → 교차 계열 40 → 근거 충족 40 → 방향성 확인 9 → **상위 6쌍 확정**.

표 2에 최종 6쌍이 있다. **공유 유전자 대부분은 방향을 알 수 없다**(표의 'unknown' 열, 그림 3에서 모든 막대의 회색 부분). **막대 길이는 상승작용의 근거가 아니다.** 어떤 쌍이 강해질지 약해질지를 말해주는 것은 **색깔뿐**이다.

**표 2. 최종 화합물 조합.** 모든 행은 검증된 상호작용이 아니라 계산상의 가설이다. 'same dir.' / 'opposite' / 'unknown'은 **양쪽 화합물 모두에서 방향이 확인된** 공유 표적 유전자를 센 것이며, 'unknown'이 지배적이고 이것이 본 분석의 주된 한계다. 'shared pharm. class'는 **자명성 점검**이다 — 쌍은 서로 다른 출처 계열에서 오도록 요구했지만 계열은 행정적 라벨이므로, MeSH 약리 계열까지 공유하는 쌍은 겉보기만큼 교차 메커니즘적이지 않다.

| 순위 | 조합 | 계열 | 점수 | 공유 표적 | 공유 pathway | DB 수 | 같은 방향 | 반대 | 미상 | 방향 판정 | 공유 약리 계열 | 문헌 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | levorphanol + phencyclidine | 마약 / 향정신성 | 0.69 | 8 | 49 | 5 | 3 | 0 | 5 | 상승작용 (가설) | - | 지지 |
| 2 | LSD (lysergide) + mianserin | 향정신성 / 정신과 | 0.53 | 16 | 36 | 7 | 0 | 1 | 15 | 감쇠 (가설) | Serotonin Antagonists | 지지 |
| 3 | LSD (lysergide) + aripiprazole | 향정신성 / 정신과 | 0.50 | 23 | 39 | 7 | 0 | 1 | 22 | 감쇠 (가설) | - | 지지 |
| 4 | psilocin + mianserin | 향정신성 / 정신과 | 0.48 | 14 | 34 | 7 | 1 | 4 | 9 | 혼재 (일부는 더해지고 일부는 상쇄) | - | 지지 |
| 5 | mdma + sertraline | 향정신성 / 정신과 | 0.47 | 18 | 35 | 7 | 0 | 3 | 15 | 감쇠 (가설) | - | 지지 |
| 6 | cocaine + mazindol | 마약 / 향정신성 | 0.45 | 4 | 9 | 6 | 3 | 0 | 1 | 상승작용 (가설) | Dopamine Uptake Inhibitors | 없음 |

![그림 3. 최종 쌍별 근거 분해. 왼쪽 패널은 공유 표적 유전자를 작용 방향으로 나눈 것이다. 파랑 = 두 화합물이 모두 활성화하거나 모두 차단(효과가 더해질 수 있음), 주황 = 한쪽은 활성화하고 다른 쪽은 차단(효과가 상쇄될 수 있음), 회색 = 둘 중 최소 한쪽의 방향을 확인할 수 없음. 오른쪽 패널은 공유 pathway 수이며, 이쪽은 방향 정보가 없다.](figures/fig3_evidence_breakdown.png)

**본문에서 반드시 반복해야 할 주의사항:**

- **LSD + mianserin — 공유 계열 라벨 주의.** 두 화합물 모두 Serotonin Antagonists로 분류되지만 방향 레이어는 '감쇠'로 판정한다. 즉 **라벨을 공유한다고 메커니즘을 공유하는 것이 아니다.** MeSH 계열 라벨은 거칠다.
- **mdma + sertraline — 기질/방출제 쌍 주의.** MDMA는 수송체에 실려 들어가 수송체를 역전시키므로, 그 수송체를 차단하는 약물은 **더해지는 게 아니라 막는다**. 방향 레이어에 세 번째 범주가 생기면서 이 쌍을 제대로 잡았다. 이전의 이분법 라벨에서는 판정이 **사람 데이터와 정반대**였다.
- **cocaine + mazindol — 동일 메커니즘 계열 주의.** 둘 다 Dopamine Uptake Inhibitors이고 방향 레이어도 같은 방향으로 작용한다고 본다. 따라서 출처 계열이 다르다는 사실이 시사하는 것보다 **훨씬 덜 교차 메커니즘적**이며, **거의 자명한 쌍으로 취급해야 한다.**
- **cocaine + mazindol — 견고성 주의.** 공유 표적 유전자가 **전부 허브 유전자**다. 허브 제외 실행에서는 공유 표적이 0개이므로, 이 쌍이 robust 집합에 든 근거는 **pathway 항 하나뿐**이다. 그런데 그 pathway 중첩도 퇴화해 있다(pathway 9개 전부 공유, Jaccard 1.0).

### 5.3 최종 조합별 설명

그림 4는 각 최종 쌍에서 두 화합물 사이의 **모든 경로**를 보여준다 — 공유 표적 유전자, CYP 효소, 공유 pathway이며, 연결선 모양이 작용 방향을 나타낸다. 각 패널 아래 찍힌 **미상(unknown) 개수가 핵심 한계**다. 공유 유전자 대부분은 방향을 모른다.

![그림 4. 각 최종 쌍에서 두 화합물 사이의 모든 경로: 공유 표적 유전자(사각형), 공유 CYP 효소(보라), 공유 pathway(회색 점). 연결선 모양이 작용 방향을, 사각형 색이 두 화합물이 그 유전자를 같은 방향으로 미는지, 반대로 미는지, 알 수 없는지를 나타낸다. 쌍당 패널 하나이며, 각 패널 하단에 양쪽 모두에서 방향이 확인된 공유 유전자 수를 적었다.](figures/fig4_pair_paths.png)

**Levorphanol + phencyclidine** (1위, 점수 0.69, 상승작용 가설, 문헌 지지). 두 화합물 모두 NMDA 수용체에 작용하며, 방향 레이어는 둘 다 이를 **차단**한다고 본다(GRIN1, GRIN2A, GRIN2B). Levorphanol은 배양한 마우스 대뇌피질 뉴런에서 NMDA 수용체 매개 신경독성을 차단하는 것으로 보고됐고, phencyclidine은 전형적인 NMDA 채널 차단제다. **두 물질을 함께 투여한 연구는 찾지 못했고**, levorphanol 근거는 사람이 아니라 **마우스 뉴런 in vitro**다. 방향 판정이 유전자당 active 호출 **단 한 건**에 기대는 경우도 있어, 여섯 쌍 중 근거가 가장 얇다. [PMID 3039122]

**LSD + mianserin** (2위, 점수 0.53, 감쇠 가설, 문헌 지지). 5-HT2A 길항제가 사람에서 LSD 효과를 둔화시킨다 — ketanserin을 LSD 100 µg **투여 전**에 주면 급성 주관적 반응이 거의 완전히 차단됐고, ketanserin 40 mg을 LSD 100 µg **투여 1시간 후**에 주면 주관적 효과 지속시간이 8.5시간에서 3.5시간으로 줄었으며 LSD 약동학은 변하지 않았다. **Mianserin은 5-HT2A 길항제이지만 실제로 시험된 약물은 아니다.** [PMID 30355445; PMID 36342343]

**LSD + aripiprazole** (3위, 점수 0.50, 감쇠 가설, 문헌 지지). 위와 동일한 ketanserin 근거. Aripiprazole은 5-HT2A 길항제/부분작용제이지만 **시험된 약물은 아니다.** [PMID 30355445; PMID 36342343]

**Psilocin + mianserin** (4위, 점수 0.48, 혼재 판정, 문헌 지지). Ketanserin 근거는 psilocin이 아니라 **LSD에 대한 것**이다. 둘 다 5-HT2A 작용제로 작용하므로 수용체 수준에서 길항이 예상되지만, **이 쌍으로는 시험되지 않았다.** [PMID 30355445; PMID 36342343]

**Mdma + sertraline** (5위, 점수 0.47, 감쇠 가설, 문헌 지지). SSRI 전처치는 MDMA 효과를 **줄인다** — citalopram 40 mg을 MDMA 1.5 mg/kg 전에 정맥 투여하면 체온을 제외한 대부분의 심리적·심혈관계 효과가 약해졌고, paroxetine 20 mg/일을 3일간 투여한 뒤 MDMA 100 mg을 주면 MDMA 혈중 농도가 약 30% **더 높았음에도** 생리적·주관적 효과가 뚜렷이 감소했다. MDMA는 수송체 기질/방출제이므로 SLC6A4를 차단하면 MDMA에 **더해지는 게 아니라 MDMA를 막는다**. 이 행은 방향 레이어에 세 번째 범주(활성화/차단/방출)가 생기기 전까지 '모순'으로 읽혔다 — 이분법 라벨에서는 판정이 '상승작용'으로, **사람 데이터와 정반대**였다. 지금은 '감쇠'로 나오며 이 연구들과 일치한다. [PMID 10731626; PMID 11106307; PMID 17890444]

**Cocaine + mazindol** (6위, 점수 0.45, 상승작용 가설, 문헌 없음). 사람 대상 상호작용 연구를 **찾지 못했다**. 둘 다 모노아민 재흡수 억제제(차단제)이므로 효과가 더해진다는 것은 **메커니즘적 가설일 뿐**이다. 두 화합물 모두 Dopamine Uptake Inhibitors로 분류되고 방향 레이어도 같은 방향이라고 보므로, 출처 계열이 다르다는 점이 시사하는 것보다 훨씬 덜 교차 메커니즘적이다 — **거의 자명한 쌍으로 취급해야 한다.** 최종 쌍 중 **문헌이 전혀 없는 유일한 쌍**이다.

### 5.4 문서화된 상호작용에 대한 검증

정답 목록은 **60쌍**(약력학 46, 대사 14)으로 구성했다. 출처는 세 단계로 검색·등급화했다 — 두 약물을 모두 명시한 논문의 PubMed 검색, 수작업 검토, 인용 문서 직접 읽기. 최종 등급(2026-12-15 기준): **검증됨 15, 계열 수준 38, 2차 출처만 7, 미발견 0**. 가산적 진정 작용 쌍에 대해서는 **쌍 특이적 1차 연구를 찾지 못했으므로**, 정답 목록의 그 부분은 본질적으로 계열 수준이다.

그림 5는 정답 목록 검증 결과다. **아래 AUROC는 모두 각자의 부분집합에 대한 값이다.** 부분집합이 서로 다르므로 라벨 없이 비교하면 안 된다. 효소 레이어를 뺀 점수(**독립 검증**) 기준: 세로토닌성·MAOI·QT 쌍 0.76(n=18); 공식 출처가 있고 piperonyl butoxide를 제외한 대사 쌍 0.80(n=7, p=0.003); 가산적 진정 작용 쌍 0.41(n=28)로 **우연 수준 이하**. 대사 쌍 14개 전체로 보면 같은 점수에서 0.86이 나오는데, 이는 **다른 부분집합이지 같은 값의 두 번째 추정이 아니다**. 효소 레이어를 더하면(약물 라벨 기반이라 부분적으로 순환) 앞의 두 부분집합이 각각 0.86과 0.92가 된다. 출처가 가장 약한 piperonyl butoxide 7쌍을 빼면 대사 쪽 결과가 두 점수에서 **반대 방향**으로 움직이고(효소 레이어 없이는 0.86 → 0.80, 있으면 0.83 → 0.92) 남는 쌍이 7개뿐이라, 어느 쪽이든 추정이 불안정하다.

![그림 5. 정답 목록 검증. 각 점은 문서화된 상호작용 쌍이다(60쌍, 채운 점 = 공식 출처 확보, 빈 점 = 출처가 약하거나 없음). 위치는 전체 1,128쌍 중 우리 점수가 매긴 순위다(100% = 최상위). 파랑 = 대사, 주황 = 약력학.](figures/fig5_validation_ranks.png)

이 **맹점**은 점수 바깥의 **약리 계열 레이어**로 보완했다(별도로 보고하며 쌍 점수에 **절대 합치지 않는다**). MeSH 약리 계열을 PubChem에서 가져왔다(49개 중 43개, 계열 행 123개). 두 변형을 계산했다 — IDF 가중 계열 중첩(맹점에서 **실패**, AUROC 0.55)과 **사전 지정(pre-specified) CNS 억제제 규칙**.

사전 지정 규칙은 진정 작용 28쌍에서 **AUROC 0.98**에 도달하며, 같은 쌍에 대한 주 점수의 **0.37**과 대비된다. 28쌍 전부를 잡아낸다. 반드시 함께 말해야 할 것이 셋이다.

1. **부분적으로 순환이다.** 진정 작용 쌍이 정답 목록에 들어간 이유 자체가 규제기관이 **계열 수준 경고**를 냈기 때문이고, 이 규칙은 두 약물이 억제제 계열에 속하는지를 묻는다.
2. **특이적이다.** 1,128쌍 중 66쌍(5.9%)만 표시하며, 그 외 영역에서는 우연 수준이다(진정 제외 PD AUROC 0.48, PK 0.48).
3. **규칙의 계열 목록에 결함을 남겨뒀다.** "Anti-Anxiety Agents"가 fluvoxamine을 끌어들인다. 이를 뺀 사후 변형은 55쌍을 표시하면서도 여전히 28/28을 잡는다.

정답 목록 밖에서 이 규칙은 38쌍을 추가로 표시한다 — **자명 21쌍**(같은 계열), **위양성 11쌍**(전부 fluvoxamine), **보고할 만한 6쌍**(오피오이드 + phenobarbital). 이 6쌍 중 3쌍은 **공유 유전자가 하나도 없고 점수가 0.00**이다.

### 5.5 신경·정신 질환 연관성과 개인차

**질환 유전자 집합 (GEO).** GEO bulk RNA-seq 환자-대조군 3건을 PyDESeq2로 각각 분석했고, |log2FC| ≥ 1이고 FDR ≤ 0.05인 유전자를 질환 유전자로 정의했다. 오피오이드 사용 장애(GSE174409, 측좌핵)에서 272개, DLPFC에서 170개, 주요우울장애(GSE101521, BA9)에서 29개가 나왔다. **조현병(GSE87194, DLPFC)은 FDR ≤ 0.05에서 0개**였다(FDR ≤ 0.1에서 26개). 따라서 **조현병 관련 중첩은 서술하지 않는다.**

쌍 수준 중첩(초기하, 3,584개 쌍 × 맥락 검정): 55개 검정에서 p < 0.05였다(보정 없이 기대값 약 179). **쌍 검정은 독립이 아니므로 이 p값들을 근거로 제시해서는 안 된다.** 화합물 수준(맥락 내 BH 보정): 192개 검정 중 **q < 0.05인 것은 0개**. 가장 작은 원시 p값은 OUD 측좌핵의 aripiprazole(p = 0.004, q = 0.21; ADRA2A, C1R, HTR1A, IL6, THBS1, TNFRSF10C), mescaline(p = 0.017, q = 0.40), fluoxetine(p = 0.056, q = 0.70)이었다.

**질환 레이어는 서술적 용도에 그친다.** 개별 유전자(OUD 측좌핵의 ADRA2A, HTR1A; 우울증 또는 OUD DLPFC의 CCL2, SELE, CXCL8, THBD, PLAUR)는 표적-질환 공유 연결로 언급할 수 있지만, **다중검정 보정을 통과하는 농축을 보이는 화합물이나 쌍은 하나도 없다.**

**CTD 큐레이션 질환 유전자 집합.** CTD 질환 페이지 5건(수동 다운로드, 직접 근거만): 오피오이드 관련 장애(유전자 21개, 전체집합 내 4개), 물질 관련 장애(413, 55), 주요우울장애(25, 4), 조현병(174, 26), 신경독성 증후군(134, 17). 주된 결과는 **230개 화합물-질환 검정 중 11개가 BH q < 0.05**였다는 것이다(p < 0.05 기대값 약 12, 관측 54). 유의한 화합물들(fluoxetine, mianserin, methadone, paroxetine, LSD, clozapine, citalopram, haloperidol)은 잘 알려진 아민성·오피오이드 유전자(도파민·세로토닌·히스타민·무스카린·오피오이드 수용체, SLC6A4)가 끌고 간다. 이는 **약물-약물 상호작용의 근거라기보다 표적 프로파일에 대한 양성 대조처럼 행동한다.**

**개인차 (ClinPGx, 그림 6).** 23개 화합물에 ClinPGx 근거가 있다(레코드 495개). 그중 **21개**가 가이드라인·라벨·약물유전자 계열 필터를 통과하며, 표 3은 **복용량 가이드라인이 있는 11개**를 나열한다. **CYP2D6가 지배적인 유전자**다(대부분의 항정신병약, SSRI, codeine에 가이드라인 존재). 효소 메커니즘 점수가 높은 쌍 상당수가 **CYP2D6 저해제와 CYP2D6 기질의 조합**이므로, 개인의 유전형과 저해제에 의한 표현형 전환(phenoconversion)이 **같은 조합을 더 위험하게도, 덜 위험하게도** 만들 수 있다.

![그림 6. 개인차. 진한 칸은 복용량 가이드라인(CPIC, DPWG 또는 CERSI)이나 약물 라벨 주석이 존재하는 유전자를, 연한 칸은 높음·중간·낮음 근거 수준의 ClinPGx 임상 주석을 나타낸다. 23개 화합물에 ClinPGx 근거가 있다.](figures/fig6_pgx_matrix.png)

**표 3. 복용량 가이드라인(CPIC, DPWG 또는 CERSI)이 있는 11개 화합물.** 약물 라벨 주석과 임상 주석은 98행 전체표 `report/tables/table_pgx_full.md`에 있다.

| 화합물 | 유전자 | 가장 강한 ClinPGx 근거 | 유형 |
|---|---|---|---|
| aripiprazole | CYP2D6 | guideline (DPWG) | DPWG |
| citalopram | CYP2C19 | guideline (DPWG) | DPWG |
| citalopram | CYP2D6 | guideline (DPWG) | DPWG |
| citalopram | SLC6A4 | guideline (CPIC) | CPIC |
| citalopram | HTR2A | guideline (CPIC) | CPIC |
| clozapine | ACKR1 | guideline (CERSI) | CERSI |
| clozapine | CYP1A2 | guideline (DPWG) | DPWG |
| clozapine | CYP2D6 | guideline (DPWG) | DPWG |
| codeine | CYP2D6 | guideline (CPIC) | CPIC |
| codeine | COMT | guideline (CPIC) | CPIC |
| codeine | OPRM1 | guideline (CPIC) | CPIC |
| fentanyl | COMT | guideline (CPIC) | CPIC |
| fentanyl | OPRM1 | guideline (CPIC) | CPIC |
| fluoxetine | HTR2A | guideline (CPIC) | CPIC |
| fluoxetine | CYP2D6 | guideline (DPWG) | DPWG |
| fluoxetine | SLC6A4 | guideline (CPIC) | CPIC |
| fluvoxamine | CYP2D6 | guideline (DPWG) | DPWG |
| fluvoxamine | HTR2A | guideline (CPIC) | CPIC |
| fluvoxamine | SLC6A4 | guideline (CPIC) | CPIC |
| fluvoxamine | CYP2C19 | guideline (DPWG) | DPWG |
| haloperidol | CYP2D6 | guideline (DPWG) | DPWG |
| methadone | OPRM1 | guideline (CPIC) | CPIC |
| methadone | CYP2B6 | guideline (CPIC) | CPIC |
| methadone | CYP2D6 | guideline (CPIC) | CPIC |
| methadone | COMT | guideline (CPIC) | CPIC |
| paroxetine | HTR2A | guideline (CPIC) | CPIC |
| paroxetine | SLC6A4 | guideline (CPIC) | CPIC |
| paroxetine | CYP2D6 | guideline (CPIC) | CPIC |
| sertraline | HTR2A | guideline (CPIC) | CPIC |
| sertraline | SLC6A4 | guideline (CPIC) | CPIC |
| sertraline | CYP2C19 | guideline (CPIC) | CPIC |
| sertraline | CYP2B6 | guideline (CPIC) | CPIC |
| sertraline | CYP2D6 | guideline (DPWG) | DPWG |

## 한계와 반대 근거 (Limitations and counter-evidence)

**종 혼합.** 마우스·랫 유전자를 자격 판정 단계에서 인간 기호로 접어 넣었다. 주 분석은 인간 유전자만 쓴다. 종을 가로지르는 **기호 기반 매칭은 근사**다.

**ID 매핑 모호성.** PubChem CID 상태가 `confirmed`가 아닌 화합물은 **추측하지 않고 제외**했다. 최종 풀에서 이 규칙 때문에 잃은 화합물은 **없다** — 49개 전부가 서로 다른 CID 하나씩에 대응한다.

**실험 검증 부재.** **어떤 쌍도 세포·동물·사람에서 시험되지 않았다.**

**DB 커버리지 편향.** CTD 큐레이션은 각 화학물질이 얼마나 연구됐는지에 좌우되므로, 많이 연구된 화합물(cocaine, clozapine, deltamethrin)이 드물게 연구된 것보다 많은 유전자를 갖는다. ChEMBL에는 LSD, psilocin, phencyclidine, mianserin에 대한 큐레이션된 메커니즘 행이 **없다**.

**저자가 고른 임계값.** 모든 임계값(유전자 수 10/5, 구조 절단 0.7/0.8, 역가 10 µM, FDR 0.05, 근거 가중치 1.0/0.6/0.3, 점수 가중치 0.4/0.3/0.3)은 **우리의 선택**이다.

**검증되지 않은 참고문헌.** 60쌍 정답 목록은 등급화했으나 PubMed만 있는 참고문헌은 **초록 수준에서** 읽었다. QT 6쌍 중 3쌍은 어느 쪽 약물도 명시하지 않는 라벨을 인용하고 있었고, 다시 인용한 뒤에도 두 약물을 모두 명시한 라벨이 없어 **계열 수준으로 남는다**. Dextropropoxyphene은 미국에서 철수했고 nordazepam은 미국에서 판매되지 않으므로, 두 화합물은 그 쌍에 인용된 2016년 FDA 조치 범위 밖이다. WHO의 piperonyl butoxide 문서는 'cytochrome P450'이 아니라 'oxidative and esterase-based metabolism'이라고 적으므로, 'CYP 저해'라는 표현은 **우리의 해석**이며 해당 7쌍은 2차 출처만으로 남는다.

**약력학적 쌍 미탐지.** 이 점수는 '두 화합물이 같은 유전자에 작용하는가'만 묻는다. 오피오이드와 벤조디아제핀은 **공유 유전자가 없으므로 가산적 호흡억제가 보이지 않는다**(진정 쌍 AUROC: 주 점수 0.37, 독립 점수 0.41). 같은 쌍들에서 AUROC 0.98에 도달하는 것은 **사람이 큐레이션한 약리 계열 레이어**뿐이며, 그 레이어는 부분적으로 순환이고 이 맹점 하나에 특화돼 있다. 별도로 보고하며 쌍 점수에 **합치지 않는다**.

**사용하지 않은 레이어.** openFDA FAERS는 시험했으나, 부작용 용어 유사도가 문서화된 쌍을 우연 이상으로 가려내지 못해(AUROC 0.53) 버렸다. AOP-Wiki는 두 경로로 조회했지만 어떤 쌍에도 기여하지 않는다 — 후보 4개가 전부 작용 방향에서 기각됐고, 이는 방향성 레이어를 손으로 만들어야 했던 것과 **같은 이유**다. 프로파일은 화합물이 유전자에 '활성'이라는 것만 기록하고 **켜는지 끄는지**는 담지 않는 반면, AOP의 개시 사건은 **방향으로 정의**되기 때문이다.

**음성 결과.** Pathway 레이어가 내놓은 공유 pathway는 일반적인 CNS 용어들이었고 약력학적 쌍을 개선하지 못했다. GEO 질환 유전자 중첩은 쌍 수준에서 **귀무 결과**였다. Cheng, Kovacs, Barabasi(2019, Nat Commun 10:1197)는 **공유 표적이 치료적 약물 조합을 예측하지 못한다**고 보고한다.

**필수 고지.** 본 결과는 공개 데이터베이스에서 도출한 **계산상의 가설**이다. 임상적 효과를 입증하지 않으며, 검증된 해독제나 치료법이 아니고, **의료 결정이나 중독 대응에 사용해서는 안 된다.** 어떤 조합이나 용량도 **독성을 증가시키는 능력을 기준으로 탐색·순위화·보고되지 않았다.** 여기서 "더 강하다(stronger)"는 **분자 표적의 예측된 중첩이 크다**는 뜻이며, 그 이상이 아니다.

## 결론 (Conclusion)

공개 데이터베이스 12개에서 네 가지 명시 규칙으로 여섯 개의 계산상 가설을 확정했다 — **상승작용 후보**로 levorphanol + phencyclidine과 cocaine + mazindol, **감쇠 후보**로 LSD (lysergide) + mianserin, LSD (lysergide) + aripiprazole, mdma + sertraline, 그리고 **혼재**로 psilocin + mianserin.

후속 연구 가치가 있는 이유는 각각이 **최소한 계열 수준의 문헌**과 **그럴듯한 공유 메커니즘**으로 뒷받침되기 때문이다. 이들은 다음과 같은 경우 **반증될 것이다** — 사람 대상 상호작용 연구에서 효과가 없는 것으로 나올 때, 방향 주석이 공유 유전자 과반에서 판정을 뒤집을 때, 또는 공유 표적이 일반적인 허브에 불과하다는 근거가 나올 때.

**cocaine + mazindol 쌍은 명시된 약점 세 가지**(동일 메커니즘 계열, 공허한 pathway Jaccard에 기댄 견고성, 문헌 전무)를 안고 있으므로 **거의 자명한 쌍으로 취급해야 한다.**

## 참고문헌 (References)

1. Rivals I, Personnaz L, Taing L, Potier MC. Enrichment or depletion of a GO category within a class of genes: which test? Bioinformatics. 2007;23(4):401-407. doi:10.1093/bioinformatics/btl633
2. Benjamini Y, Hochberg Y. Controlling the false discovery rate: a practical and powerful approach to multiple testing. J R Stat Soc Series B Stat Methodol. 1995;57(1):289-300. doi:10.1111/j.2517-6161.1995.tb02031.x
3. Judson RS, Houck KA, Martin MT, Richard AM, Knudsen TB, et al. Editor's Highlight: Analysis of the effects of cell stress and cytotoxicity on in vitro assay activity across a diverse chemical and assay space. Toxicol Sci. 2016;152(2):323-339. doi:10.1093/toxsci/kfw092
4. Cheng F, Kovacs IA, Barabasi AL. Network-based prediction of drug combinations. Nat Commun. 2019;10:1197. doi:10.1038/s41467-019-09186-x
5. Sparck Jones K. A statistical interpretation of term specificity and its application in retrieval. J Doc. 1972;28(1):11-21. doi:10.1108/eb026526
6. Davis AP, Wiegers TC, Sciaky D, et al. Comparative Toxicogenomics Database: update 2027. Nucleic Acids Res. Published online 2026 Oct 23. doi:10.1093/nar/gkag1041. PMID 42922360.

위 항목은 모두 2026-12-15에 출판사 기록(Crossref DOI 조회) 또는 NCBI E-utilities로 대조했다. **기억에 의존해 작성한 항목은 없다.**

**데이터베이스 인용** (접근일은 `data/provenance_log.csv` 기준):

- PubChem (NIH/NLM), PUG REST 및 PUG-View, 접근 2026-12-13, 2026-12-14.
- ChEMBL (EMBL-EBI), 접근 2026-12-14.
- STRING (EMBL-EBI), KEGG·Reactome·WikiPathways 대상 농축분석, 접근 2026-12-14.
- NCBI Gene, 접근 2026-12-14.
- ClinPGx (구 PharmGKB), API api.clinpgx.org/v1, 접근 2026-12-14.
- CTD (Comparative Toxicogenomics Database), Batch Query를 비상업적 이용 조건으로 수동 다운로드, 접근 2026-12-14; 참고문헌 6 인용.
- GEO (NCBI), GSE174409, GSE87194, GSE101521, 접근 2026-12-14; 세 건 모두 2026-12-15에 접속 확인.
- PubMed / NCBI E-utilities, 접근 2026-12-14.
- FDA 약물 라벨 및 DailyMed (NLM), 접근 2026-12-14, 2026-12-15.
- INCB Yellow List 및 Green List.
- WHO ATC 분류, N05A 및 N06A.
- WHO Prequalification, Vector Control Products의 piperonyl butoxide 평가, 2021년 6월 8일, 접근 2026-12-14.
- AOP-Wiki, 공개 JSON API, 2026-12-14 조회; **어떤 결과에도 사용하지 않음**.

**정답 목록을 위해 전문을 읽은 약물 라벨** (DailyMed SPL, 접근 2026-12-15): CELEXA (citalopram, Allergan); HALOPERIDOL DECANOATE (Hikma); CHLORPROMAZINE HYDROCHLORIDE (Amneal); METHADONE HYDROCHLORIDE (Camber). URL은 `data/known_interaction_documents.csv`에 있다.

**조합별 설명에 인용한 문헌:**

- PMID 3039122 (Choi 1987, levorphanol의 NMDA 길항 활성, 마우스 대뇌피질 뉴런).
- PMID 30355445 (Preller 2018, LSD 투여 전 ketanserin, 사람 대상 연구).
- PMID 33059356 (Holze 2021, LSD 용량-반응; 'LSD가 HTR2A를 활성화한다'는 서술에만 인용, ketanserin 근거 아님).
- PMID 36342343 (Becker 2023, LSD 투여 후 ketanserin, 사람 대상 연구).
- PMID 10731626 (Liechti 2000, MDMA 전 citalopram, 사람 대상 연구).
- PMID 11106307 (Liechti & Vollenweider 2000, MDMA 전 citalopram, 사람 대상 연구).
- PMID 17890444 (Farre 2007, paroxetine + MDMA, 사람 대상 연구).
- PMID 17047932 (Tancer & Johanson 2007, fluoxetine + MDMA, 사람 대상 연구).
