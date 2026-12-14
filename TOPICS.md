# 주제별 찾기 — 키워드 → 어느 차시, 어느 문서

> 각 차시 「시험대비 학습자료(요약본)」의 절 번호(§)를 기준으로 정리했습니다. 2차시 요약본은 전체판에서 새로 작성한 것(2026-10-25)이고, 9차시 요약본도 같은 방식으로 작성했습니다(2026-12-12). 전체판·슬라이드·코드 등 **(비공개)** 표시 자료는 GitHub에 없고 로컬 `private/` 폴더에만 있습니다. ChatGPT에 물을 때는 [llms.txt](llms.txt) URL 하나만 주면 됩니다. 2026-10-28 중간고사 대비 문서(예상 질문·프롬프트 북·채점표)는 14절 첫 세 행에, 기말(2026-12-16) 일정·형식 관련 행은 그 아래에 있습니다. 9~13차시 행(6~12절·14절)은 2026-12-12에 추가했고, 10~13차시는 HTML 학습자료 변환본이라 절 번호(§1.4 · §1-3 · §11.4)나 「슬라이드 제목」으로 가리킵니다. 학기 전체를 한 파일로 보려면 [docs/compiled/](docs/compiled/)(용어집·예상문제·강조 포인트·체크리스트·요약표)를 쓰세요. 작성 2026-10-24.

표기: `요약본 §2.3` = 해당 주차 `study_guide_summary.md`의 2.3절 · `전체판` = `study_guide_full/` · `S0xx/M0x/B0x/T0x/V0x/AB0x/OP0x` = 전체판의 슬라이드 번호(S=Ch.4, M=Ch.6 ModelSelection, B=Binary classifier, T=Bootstrap, V=CV, AB=AIC/BIC, OP=Other penalties)

## 1. 통계적 학습의 기초 (ISLR Ch.1–2)

| 키워드 | 차시 | 어디에 | 함께 볼 것 |
|---|---|---|---|
| 통계학 vs 기계학습, Two cultures, Breiman | 1 | [요약본 §2.1](docs/week01_20260902/study_guide_summary.md) | Intro 슬라이드 (비공개) |
| 보건학에서 ML이 주목받는 이유, 공정성·프라이버시 | 1 | [요약본 §2.2](docs/week01_20260902/study_guide_summary.md) | |
| supervised / unsupervised / reinforcement learning | 1 | [요약본 §2.3](docs/week01_20260902/study_guide_summary.md) | Chap1 슬라이드 (비공개) |
| 통계적 학습 = f 추정, Prediction vs Inference | 1 · 2 | [1차시 요약본 §2.4–2.5](docs/week01_20260902/study_guide_summary.md) · [2차시 요약본 §2.1](docs/week02_20260909/study_guide_summary.md) | Chap2 Part1 슬라이드 (비공개) |
| 손실함수, 최적 예측자 E[Y\|X] | 1 | [요약본 §2.6](docs/week01_20260902/study_guide_summary.md) | |
| Parametric vs Non-parametric | 1 · 2 | [1차시 요약본 §2.7](docs/week01_20260902/study_guide_summary.md) · [2차시 요약본 §2.2](docs/week02_20260909/study_guide_summary.md) | |
| KNN 회귀, 차원의 저주(curse of dimensionality) | 1 · 2 | [1차시 요약본 §2.8](docs/week01_20260902/study_guide_summary.md) · [2차시 요약본 §2.3](docs/week02_20260909/study_guide_summary.md) | R: KNN 회귀 데모 (비공개) |
| 예측 정확도 vs 해석력 trade-off | 1 · 2 | [1차시 요약본 §2.9](docs/week01_20260902/study_guide_summary.md) · [2차시 요약본 §2.4](docs/week02_20260909/study_guide_summary.md) | |
| MSE, training vs test error, overfitting | 2 · 3 | [2차시 요약본 §2.5](docs/week02_20260909/study_guide_summary.md) · [3차시 요약본 §2.1](docs/week03_20260916/study_guide_summary.md) | Chap2 Part2 슬라이드 (비공개) |
| Bias–Variance trade-off, 분해식 | 2 · 3 | [2차시 요약본 §2.6](docs/week02_20260909/study_guide_summary.md) · [3차시 요약본 §2.1](docs/week03_20260916/study_guide_summary.md) | |
| 0-1 loss, Bayes classifier, Bayes error, KNN 분류 | 2 | [2차시 요약본 §2.7](docs/week02_20260909/study_guide_summary.md) | |
| Double descent (Belkin et al. 2019) | 3 | [요약본 §2.2](docs/week03_20260916/study_guide_summary.md) | 참고 링크 (비공개) |

## 2. 선형회귀 (ISLR Ch.3)

| 키워드 | 차시 | 어디에 | 함께 볼 것 |
|---|---|---|---|
| 선형회귀를 보는 두 관점(최소제곱 vs 확률모형) | 3 | [요약본 §2.3](docs/week03_20260916/study_guide_summary.md) | Chap3 슬라이드 (비공개) |
| Likelihood — 통계학의 핵심 엔진 | 3 | [요약본 §2.4](docs/week03_20260916/study_guide_summary.md) | |
| 회귀 추론, 변수선택, R², KNN과 비교 | 3 | [요약본 §2.5](docs/week03_20260916/study_guide_summary.md) | |
| One Idea, Many Models — 제곱오차 → 경사하강 → 신경망 | 3 | [요약본 §2.6](docs/week03_20260916/study_guide_summary.md) | regression_to_neural_nets (비공개) · logistic_to_neural_nets (비공개) |

## 3. 분류: 로지스틱 회귀와 판별분석 (ISLR Ch.4)

| 키워드 | 차시 | 어디에 | 함께 볼 것 |
|---|---|---|---|
| 분류 문제의 정의, risk | 3 | [요약본 §2.7](docs/week03_20260916/study_guide_summary.md) | Chap4 슬라이드 (비공개) |
| 선형회귀 vs 로지스틱 회귀, link 함수, 해석 | 3 · 4 | [3차시 요약본 §2.8](docs/week03_20260916/study_guide_summary.md) · [4차시 요약본 §2.1](docs/week04_20260923/study_guide_summary.md) | |
| MLE → cross-entropy, 0-1 loss와 surrogate loss | 3 · 4 | [3차시 요약본 §2.9](docs/week03_20260916/study_guide_summary.md) · [4차시 요약본 §2.2](docs/week04_20260923/study_guide_summary.md) | |
| 표준오차·z·p-value, Newton–Raphson | 4 | [요약본 §2.3](docs/week04_20260923/study_guide_summary.md) | |
| 예측, odds ratio, confounding | 4 | [요약본 §2.4](docs/week04_20260923/study_guide_summary.md) | |
| 유병률 vs 환자 비율, 코호트 vs 환자-대조군(남아공 심장병 자료) | 4 | [요약본 §2.5](docs/week04_20260923/study_guide_summary.md) | |
| 환자-대조군 로지스틱 회귀의 정당화(선택지표 S) | 4 | [요약본 §2.6](docs/week04_20260923/study_guide_summary.md) | |
| 다항 로지스틱, baseline category logit | 4 | [요약본 §2.7](docs/week04_20260923/study_guide_summary.md) | |
| 판별분석의 출발점 — Bayes 정리로 뒤집기, complete separation | 4 · 5 | [4차시 요약본 §2.8–2.9](docs/week04_20260923/study_guide_summary.md) · [5차시 요약본 §2.1](docs/week05_20260930/study_guide_summary.md) | |
| LDA (p=1): 정규밀도 대입, 판별점수, 모수 추정 | 5 | [요약본 §2.2](docs/week05_20260930/study_guide_summary.md) | |
| LDA (p>1), 왜 다변량 정규인가, GEE·mixed effect 언급 | 5 | [요약본 §2.3](docs/week05_20260930/study_guide_summary.md) | |
| 다변량 정규분포(밀도식, Σ, 기하, 성질) | 5 | [요약본 §2.4](docs/week05_20260930/study_guide_summary.md) | Multivariate Gaussian 슬라이드 (비공개) |
| Naive Bayes, Laplace 평활 | 5 · 6 | [5차시 요약본 §2.5](docs/week05_20260930/study_guide_summary.md) · [6차시 요약본 §2.8](docs/week06_20261007/study_guide_summary.md) | R: naive Bayes (비공개) |
| K=3 분류, Fisher의 붓꽃, 확률로의 변환 | 5 | [요약본 §2.6](docs/week05_20260930/study_guide_summary.md) | |
| QDA, KNN 분류 등 Ch.4 후반(교재 요약) | 3 · 4 · 5 | [3차시 §2.10](docs/week03_20260916/study_guide_summary.md) · [4차시 §2.10](docs/week04_20260923/study_guide_summary.md) · [5차시 §2.9](docs/week05_20260930/study_guide_summary.md) | |

## 4. 분류기 성능 평가

| 키워드 | 차시 | 어디에 | 함께 볼 것 |
|---|---|---|---|
| 정확도의 함정, 오류 비용, 임계값 | 5 | [요약본 §2.7](docs/week05_20260930/study_guide_summary.md) | Binary Classifier Performance 슬라이드 (비공개) |
| 민감도·특이도, ROC 곡선, AUC, 임계값 선택 | 5 · 6 | [5차시 요약본 §2.8](docs/week05_20260930/study_guide_summary.md) · [6차시 요약본 §2.1](docs/week06_20261007/study_guide_summary.md) | |
| c-통계량(쌍의 확률, 동점 ½, 순위 불변), AUC = c-통계량 증명 | 6 | [요약본 §2.2–2.3](docs/week06_20261007/study_guide_summary.md) | |
| Discrimination vs Calibration | 6 | [요약본 §2.4](docs/week06_20261007/study_guide_summary.md) | |
| AUC의 네 가지 한계 | 6 | [요약본 §2.5](docs/week06_20261007/study_guide_summary.md) | |
| 민감도·특이도 vs PPV·NPV — 유병률의 영향 | 6 | [요약본 §2.6](docs/week06_20261007/study_guide_summary.md) | |
| 학습 손실 vs 평가지표, 보고 세트 | 6 | [요약본 §2.7](docs/week06_20261007/study_guide_summary.md) | |
| TRIPOD, PROBAST (예측모형 보고·편향 평가) | 4 | [요약본 §2.11](docs/week04_20260923/study_guide_summary.md) | |

## 5. Resampling: Bootstrap과 Cross-Validation (ISLR Ch.5)

| 키워드 | 차시 | 어디에 | 함께 볼 것 |
|---|---|---|---|
| 부트스트랩의 원리 — F 대신 F̂ | 6 | [요약본 §2.9](docs/week06_20261007/study_guide_summary.md) | bootstrap 슬라이드 (비공개) |
| 부트스트랩 알고리즘, B=1000, 두 가지 신뢰구간 | 6 | [요약본 §2.10](docs/week06_20261007/study_guide_summary.md) | |
| 회귀에서의 부트스트랩, resampling unit | 6 | [요약본 §2.11](docs/week06_20261007/study_guide_summary.md) | |
| 부트스트랩으로 예측오차? (1−1/n)ⁿ, OOB | 6 | [요약본 §2.12](docs/week06_20261007/study_guide_summary.md) | |
| 교차검증 대원칙, 검증셋 접근 | 6 · 7 | [6차시 요약본 §2.13](docs/week06_20261007/study_guide_summary.md) · [7차시 요약본 §2.1](docs/week07_20261014/study_guide_summary.md) | CrossValidation 슬라이드 (비공개) |
| k-fold CV, CV₍ₖ₎ 식, 10-fold의 안정성 | 6 · 7 | [6차시 §2.14](docs/week06_20261007/study_guide_summary.md) · [7차시 §2.2](docs/week07_20261014/study_guide_summary.md) | |
| LOOCV, 지름길 공식(hᵢ), 항등식과 AIC, k의 편향–분산 | 6 · 7 | [6차시 §2.14](docs/week06_20261007/study_guide_summary.md) · [7차시 §2.3](docs/week07_20261014/study_guide_summary.md) | |
| CV 곡선 vs 참 검정곡선, 분류 문제의 CV, 1-SE 규칙 | 7 | [요약본 §2.4](docs/week07_20261014/study_guide_summary.md) | |
| 올바른 CV vs 틀린 CV (p=5000, n=50, 변수 선택을 CV 밖에서 하면) | 7 | [요약본 §2.5](docs/week07_20261014/study_guide_summary.md) | |

## 6. 모형 선택과 정규화 (ISLR Ch.6)

| 키워드 | 차시 | 어디에 | 함께 볼 것 |
|---|---|---|---|
| 왜 모형 선택인가 — 세 방법군, AIC vs BIC의 철학 | 7 | [요약본 §2.6](docs/week07_20261014/study_guide_summary.md) | ModelSelection 슬라이드 (비공개) |
| Best subset, forward/backward stepwise | 7 | [요약본 §2.7](docs/week07_20261014/study_guide_summary.md) | |
| RSS·R²로 고르면 안 되는 이유 | 7 | [요약본 §2.8](docs/week07_20261014/study_guide_summary.md) | |
| Cp, AIC, BIC, adjusted R² — 식, d, 2 vs log n | 7 · 8 | [7차시 §2.9](docs/week07_20261014/study_guide_summary.md) · [8차시 §2.1](docs/week08_20261022/study_guide_summary.md) | |
| 변환한 y의 AIC와 자코비안, Credit 자료의 CV | 7 | [요약본 §2.10](docs/week07_20261014/study_guide_summary.md) | |
| AIC 유도 — KL 발산, tr(J⁻¹I) → p | 8 | [요약본 §2.2–2.3](docs/week08_20261022/study_guide_summary.md) | AIC/BIC 유도 슬라이드 (비공개) |
| BIC 유도 — 사후 모형확률의 Laplace 근사 → p·log n | 8 | [요약본 §2.4](docs/week08_20261022/study_guide_summary.md) | |
| 축소(shrinkage)의 발상 — 편향을 내주고 분산을 줄인다; 제약 ⟺ 벌점(라그랑지안) | 7 · 8 | [7차시 §2.11–2.12](docs/week07_20261014/study_guide_summary.md) · [8차시 §2.5](docs/week08_20261022/study_guide_summary.md) | |
| 능형회귀(ridge) — 해, 해 경로, 척도와 표준화, λ의 CV 선택 | 7 · 8 | [7차시 §2.12](docs/week07_20261014/study_guide_summary.md) · [8차시 §2.6](docs/week08_20261022/study_guide_summary.md) | |
| 1차원 능형 β̂ = y/(1+λ) — 편향↑ 분산↓ | 8 | [요약본 §2.8](docs/week08_20261022/study_guide_summary.md) | |
| 라쏘(lasso) — ℓ1 벌점, 정확한 0, sparse vs dense, oracle property | 7 · 8 | [7차시 §2.13](docs/week07_20261014/study_guide_summary.md) · [8차시 §2.9](docs/week08_20261022/study_guide_summary.md) | |
| 1차원 라쏘의 해 — soft thresholding | 8 | [요약본 §2.12](docs/week08_20261022/study_guide_summary.md) | 기타 벌점 함수 슬라이드 (비공개) |
| Elastic net, 튜닝 파라미터 2개, grouping effect | 8 | [요약본 §2.10, §2.13](docs/week08_20261022/study_guide_summary.md) | |
| Bridge 벌점, generalized·fused lasso | 8 | [요약본 §2.11, §2.13](docs/week08_20261022/study_guide_summary.md) | |
| 차원축소 PCR·PLS (교재 기준 예고) | 7 · 8 | [7차시 §2.14](docs/week07_20261014/study_guide_summary.md) · [8차시 §2.15](docs/week08_20261022/study_guide_summary.md) | 실제 강의는 9차시 (아래 행) |
| 차원축소의 발상 Z = αᵀX, 비용은 정보 손실 · PCA = 투영 분산 최대화 = 공분산행렬의 첫 고유벡터(라그랑주) · 설명 비율 90%·표준화 | 9 | [9차시 요약본 §2.1–2.4](docs/week09_20261104/study_guide_summary.md) | [요약표 모음 「9차시」](docs/compiled/summary_tables.md) · 9차시 전체판 M40–M48 (비공개) |
| PCR(주성분회귀) — 성분 수는 CV, 상관이 높을 때 효과적, Y를 보지 않는 본질적 한계 · PLS — Cor²(Y, αᵀX)·Var 최대화 | 9 | [9차시 요약본 §2.5–2.6](docs/week09_20261104/study_guide_summary.md) | [용어 정리 모음 「9차시」](docs/compiled/glossary.md) · 9차시 전체판 M49–M53 (비공개) |
| 6장 정리 — 제약 없이 쓰는 CV, sparse → 라쏘 · dense → 릿지, 라쏘 vs 오라클 시뮬레이션 과제, "목적함수를 이해하는 게 100배, 1000배 중요" | 9 | [9차시 요약본 §2.7·§5.2](docs/week09_20261104/study_guide_summary.md) | [강조 포인트 모음 「9차시」](docs/compiled/key_points.md) |
| 면담형(구술) 대비 — 2~3분 안에 말로 설명해 보기 | 9 | [9차시 요약본 §6.4](docs/week09_20261104/study_guide_summary.md) · [기말 면담 대비 문서](docs/compiled/final_interview.md) | [예상문제 모음 「면담형」](docs/compiled/exam_questions.md) |

## 7. 비선형 모형 (ISLR Ch.7 Moving Beyond Linearity)

> 9차시에 도입(다항회귀까지), 10차시에 Ch7 전체와 환경보건 응용(BKMR·DLNM·mgcv)을 다뤘습니다. 10차시 학습자료는 슬라이드 단위라 「…」 안 글자가 든 슬라이드 제목을 찾으면 됩니다.

| 키워드 | 차시 | 어디에 | 함께 볼 것 |
|---|---|---|---|
| 선형 가정을 넘어서는 다섯 도구(기저함수 확장), 기온–사망률 예("환경역학 모델의 이론적인 코어") | 9 · 10 | [9차시 요약본 §2.8](docs/week09_20261104/study_guide_summary.md) · [10차시 「선형 가정이 충분하지 않을 때」](docs/week10_20261111/study_guide_summary.md) | [강조 포인트 모음 「9차시」](docs/compiled/key_points.md) |
| 다항회귀·다항 로지스틱 회귀(전역 모형의 한계), 계단함수(더미변수) | 9 · 10 | [9차시 요약본 §2.9–2.10](docs/week09_20261104/study_guide_summary.md) · [10차시 「다항회귀 (Polynomial Regression)」·「계단함수 (Step Functions)」](docs/week10_20261111/study_guide_summary.md) | |
| 구간별 다항식, 3차 스플라인(K+4 자유도), 절단 거듭제곱 기저 | 10 | [10차시 「구간별 다항식」·「3차 스플라인 (Cubic Splines)」](docs/week10_20261111/study_guide_summary.md) | |
| 자연 3차 스플라인(경계 선형), R `bs()`·`ns()`, knot 배치와 자유도 | 10 | [10차시 「자연 3차 스플라인」·「Knot 배치와 자유도」](docs/week10_20261111/study_guide_summary.md) | |
| 평활 스플라인 — RSS + λ∫g''², 유효자유도 tr(S_λ), λ 고르기(LOOCV 공식) | 10 | [10차시 「평활 스플라인 (Smoothing Splines)」·「λ 고르기」](docs/week10_20261111/study_guide_summary.md) | |
| 국소회귀(loess) | 10 | [10차시 「국소회귀 (Local Regression」](docs/week10_20261111/study_guide_summary.md) | |
| GAM(일반화 가법모형) — 가법 구조, backfitting, 로지스틱 GAM | 10 | [10차시 「일반화 가법모형 (GAM)」·「분류를 위한 GAM」](docs/week10_20261111/study_guide_summary.md) | |
| GAM 실습(mgcv) — `s()`·`te()`, k 점검(`gam.check`), 포아송·음이항, AIC로 모형 선택 | 10 | [10차시 「GAM in practice」](docs/week10_20261111/study_guide_summary.md) | |
| BKMR — 혼합 노출, 가우시안 커널, KMR = 혼합모형, spike-and-slab·계층적 변수선택(PIP) | 10 | [10차시 「Bayesian Kernel Machine Regression」](docs/week10_20261111/study_guide_summary.md) | |
| DLM/DLNM — 지연효과, cross-basis, 노출-지연-반응 곡면 | 10 | [10차시 「Distributed Lag Linear」](docs/week10_20261111/study_guide_summary.md) | |
| Ch7 핵심 공식 모음 · 종합 예상 문제 · 용어집 (Claude 정리) | 10 | [10차시 「핵심 공식 모음」](docs/week10_20261111/study_guide_summary.md) | |

## 8. 트리 기반 방법 (ISLR Ch.8)

| 키워드 | 차시 | 어디에 | 함께 볼 것 |
|---|---|---|---|
| 목적함수(loss + penalty) vs 알고리즘 — 새 방법을 보는 순서 | 11 | [11차시 §1.3](docs/week11_20261118/study_guide_summary.md) | |
| 회귀 트리 — RSS 최소 박스, 재귀적 이진 분할(top-down·greedy), "무조건 과적합" | 10 · 11 | [11차시 §1.2–1.3](docs/week11_20261118/study_guide_summary.md) · [10차시 「재귀적 이진 분할」](docs/week10_20261111/study_guide_summary.md) | |
| 비용-복잡도 가지치기 RSS + α\|T\|, α는 CV | 10 · 11 | [11차시 §1.4](docs/week11_20261118/study_guide_summary.md) · [10차시 「비용-복잡도 가지치기」](docs/week10_20261111/study_guide_summary.md) | |
| 분류 트리 — 오류율·Gini·cross-entropy(이진 Gini 2p(1−p)) | 10 · 11 | [11차시 §1.5](docs/week11_20261118/study_guide_summary.md) · [10차시 「지니 지수와 교차엔트로피」](docs/week10_20261111/study_guide_summary.md) | |
| 트리 vs 선형 모형, 트리의 장단점 | 10 · 11 | [11차시 §1.6–1.7](docs/week11_20261118/study_guide_summary.md) · [10차시 「트리의 장점과 단점」](docs/week10_20261111/study_guide_summary.md) | |
| 배깅(평균은 분산을 줄인다), OOB 오차 | 10 · 11 | [11차시 §1.8–1.9](docs/week11_20261118/study_guide_summary.md) · [10차시 「OOB(Out-of-Bag) 오차 추정」](docs/week10_20261111/study_guide_summary.md) | |
| 랜덤포레스트 — m ≈ √p로 트리 간 상관↓, Var = ρσ² + (1−ρ)σ²/B | 10 · 11 | [11차시 §1.10](docs/week11_20261118/study_guide_summary.md) · [10차시 「랜덤포레스트」](docs/week10_20261111/study_guide_summary.md) | |
| 부스팅 — 작은 트리·shrinkage λ·B·d, B가 크면 과적합 | 10 · 11 | [11차시 §1.11](docs/week11_20261118/study_guide_summary.md) · [10차시 「부스팅의 튜닝 모수」](docs/week10_20261111/study_guide_summary.md) | |
| 변수 중요도·SHAP·XAI (예측 기여 ≠ 인과) | 10 · 11 | [11차시 §1.12](docs/week11_20261118/study_guide_summary.md) · [10차시 「변수 중요도」](docs/week10_20261111/study_guide_summary.md) | |
| Ch8 요약("튜닝의 싸움"), 튜닝 파라미터와 R 함수, 헷갈리기 쉬운 포인트 TOP 15 | 11 | [11차시 §1.13](docs/week11_20261118/study_guide_summary.md) · [11차시 §3.3–3.4](docs/week11_20261118/study_guide_summary.md) | |

## 9. 서포트 벡터 머신 (ISLR Ch.9)

| 키워드 | 차시 | 어디에 | 함께 볼 것 |
|---|---|---|---|
| 초평면, maximal margin classifier | 11 · 12 | [11차시 §2.1–2.2](docs/week11_20261118/study_guide_summary.md) · [12차시 §1-1](docs/week12_20261125/study_guide_summary.md) | |
| support vector classifier(soft margin) — slack·budget C, ISLR의 C와 소프트웨어 cost는 반대 | 11 | [11차시 §2.3–2.4](docs/week11_20261118/study_guide_summary.md) · [11차시 §3.4](docs/week11_20261118/study_guide_summary.md) | |
| primal → dual(라그랑주 승수), w = Σαᵢyᵢxᵢ, 해가 내적에만 의존, KKT 상보성(support vector만 αᵢ > 0) | 11 · 12 | [12차시 §1-2](docs/week12_20261125/study_guide_summary.md) · [11차시 §2.10](docs/week11_20261118/study_guide_summary.md) | |
| feature expansion → 커널 트릭: 다항 커널(p=2, d=2 → 6차원), radial 커널(무한 차원, γ) | 11 · 12 | [12차시 §1-3](docs/week12_20261125/study_guide_summary.md) · [11차시 §2.5–2.6](docs/week11_20261118/study_guide_summary.md) | |
| Heart 데이터·ROC, 다중클래스(OVA vs OVO), SVM = hinge loss + ridge, 로지스틱 회귀와 비교 | 11 · 12 | [12차시 §1-4](docs/week12_20261125/study_guide_summary.md) · [11차시 §2.7–2.9](docs/week11_20261118/study_guide_summary.md) | |

## 10. 딥러닝 (ISLR Ch.10)

| 키워드 | 차시 | 어디에 | 함께 볼 것 |
|---|---|---|---|
| 단층 신경망, 활성함수(sigmoid → ReLU), "설명변수를 스스로 만드는 모형" | 12 · 13 | [13차시 §10.1](docs/week13_20261202/study_guide_summary.md) · [12차시 §2-2](docs/week12_20261125/study_guide_summary.md) | 회귀→경사하강→신경망: 3차시 |
| 다층 신경망, MNIST(모수 ≫ 표본), softmax·cross-entropy | 12 · 13 | [13차시 §10.2](docs/week13_20261202/study_guide_summary.md) · [12차시 §2-3](docs/week12_20261125/study_guide_summary.md) | |
| CNN — 합성곱·풀링 | 12 · 13 | [13차시 §10.3](docs/week13_20261202/study_guide_summary.md) · [12차시 §2-4](docs/week12_20261125/study_guide_summary.md) | |
| 문서 분류(bag-of-words + 라쏘 로지스틱), RNN, 단어 임베딩 | 12 · 13 | [13차시 §10.4](docs/week13_20261202/study_guide_summary.md) · [12차시 §2-5·2-6](docs/week12_20261125/study_guide_summary.md) | |
| 시계열 예측 — RNN vs AR(NYSE) | 12 · 13 | [13차시 §10.5](docs/week13_20261202/study_guide_summary.md) · [12차시 §2-7](docs/week12_20261125/study_guide_summary.md) | |
| 언제 딥러닝을 쓰나 — tabular·낮은 SNR·작은 표본, Occam's razor | 12 · 13 | [13차시 §10.6](docs/week13_20261202/study_guide_summary.md) · [12차시 §2-8](docs/week12_20261125/study_guide_summary.md) | |
| 경사하강법·역전파·SGD | 12 · 13 | [13차시 §10.7](docs/week13_20261202/study_guide_summary.md) · [12차시 §2-9](docs/week12_20261125/study_guide_summary.md) | |
| 정규화 요령 — dropout·데이터 증강·early stopping = ridge의 친척 | 12 · 13 | [13차시 §10.8](docs/week13_20261202/study_guide_summary.md) · [12차시 §2-10](docs/week12_20261125/study_guide_summary.md) | |
| 증명: Dropout = ridge penalty, 입력 잡음 = ridge penalty | 12 | [12차시 §3-1·3-2](docs/week12_20261125/study_guide_summary.md) | |
| Double descent, 최소 노름 해 | 12 · 13 | [13차시 §10.9](docs/week13_20261202/study_guide_summary.md) · [12차시 §2-11](docs/week12_20261125/study_guide_summary.md) | Belkin et al.: 3차시 §2.2 |

## 11. 생존분석 (ISLR Ch.11)

| 키워드 | 차시 | 어디에 | 함께 볼 것 |
|---|---|---|---|
| 생존분석이 의료보건의 핵심 모델인 이유, time zero·outcome 정의 | 13 | [13차시 §11.1](docs/week13_20261202/study_guide_summary.md) | |
| 중도절단(censoring) 종류, (Y, δ), 비정보적(non-informative) 중도절단 가정 | 13 | [13차시 §11.2](docs/week13_20261202/study_guide_summary.md) | |
| 생존함수 S(t)·위험함수 h(t) — hazard는 확률이 아니라 순간 율 | 13 | [13차시 §11.3](docs/week13_20261202/study_guide_summary.md) | |
| Kaplan–Meier 추정량(risk set의 곱) | 13 | [13차시 §11.4](docs/week13_20261202/study_guide_summary.md) | |
| Log-rank 검정(Mantel–Haenszel), 교차하는 곡선에서 약함 | 13 | [13차시 §11.5](docs/week13_20261202/study_guide_summary.md) | |
| LRT·Wald·Score 검정 "3대장", log-rank = Cox의 score test | 13 | [13차시 §11.6](docs/week13_20261202/study_guide_summary.md) | |
| Cox 비례위험 모형(semi-parametric), HR = e^β, PH 가정 | 13 | [13차시 §11.7](docs/week13_20261202/study_guide_summary.md) | |
| Partial likelihood — h0 소거, 생존분석의 loss function | 13 | [13차시 §11.8](docs/week13_20261202/study_guide_summary.md) | |
| Cox 결과 해석(BrainCancer·Publication) | 13 | [13차시 §11.9](docs/week13_20261202/study_guide_summary.md) | |
| Cox 축소추정(−log PL + λ), 모형 평가 C-index·Uno's C, LOOCV 불가 | 13 | [13차시 §11.10–11.11](docs/week13_20261202/study_guide_summary.md) | |
| HR 논쟁, immortal time bias, time-dependent covariate, survival ML 확장 | 13 | [13차시 §11.12](docs/week13_20261202/study_guide_summary.md) | |

## 12. 다중검정 (ISLR Ch.13)

| 키워드 | 차시 | 어디에 | 함께 볼 것 |
|---|---|---|---|
| 가설검정 빠른 복습 — p-value는 귀무분포에서 | 13 | [13차시 §13.1](docs/week13_20261202/study_guide_summary.md) | |
| 다중검정 문제, FWER | 13 | [13차시 §13.2](docs/week13_20261202/study_guide_summary.md) | |
| Bonferroni 보정(p × m) | 13 | [13차시 §13.3](docs/week13_20261202/study_guide_summary.md) | |
| Holm의 방법 | 13 | [13차시 §13.4](docs/week13_20261202/study_guide_summary.md) | |
| FDR과 Benjamini–Hochberg 절차 | 13 | [13차시 §13.5](docs/week13_20261202/study_guide_summary.md) | |
| 재표본(permutation) p-value, bootstrap 꼬리 확률이 틀린 이유 | 13 | [13차시 §13.6](docs/week13_20261202/study_guide_summary.md) | |
| 고차원 연구 사례, 유전체 연구의 FWER ↔ FDR 역사, 재현성 | 13 | [13차시 §13.7](docs/week13_20261202/study_guide_summary.md) | |

## 13. 논문 읽기·발표

| 키워드 | 차시 | 어디에 | 함께 볼 것 |
|---|---|---|---|
| Efron (2020) Prediction, Estimation, and Attribution | 1 · 2 | 2차시 논문읽기과제 (비공개) — 발표 슬라이드(최종, 발표자 노트), 발제문, 3쪽 요약, 완전요약본, 입문자용 해설 | DOI (비공개) |
| Shmueli (2010) To Explain or to Predict? | 1 · 2 | [1차시 요약본 §1](docs/week01_20260902/study_guide_summary.md)(읽기 과제 안내) · 동료 발표자료 (비공개) | |
| Belkin et al. (2019) Double descent | 3 | [요약본 §2.2](docs/week03_20260916/study_guide_summary.md) | |
| TRIPOD / PROBAST 발표 | 4 | [요약본 §2.11](docs/week04_20260923/study_guide_summary.md) | |

## 14. 수업 운영·시험·AI 도구

| 키워드 | 차시 | 어디에 |
|---|---|---|
| **기말(2026-12-16) 예상 질문 Top 45 — 답안 핵심·면담 꼬리 질문·근거 §·프롬프트 번호, 형식별 전략** | 9~13 | [docs/compiled/final_predictions.md](docs/compiled/final_predictions.md) |
| **기말 면담(구술) 대비 — 주제별 2분 설명 I1~I21·꼬리 질문·말하기 틀·ChatGPT 면접관 프롬프트** | 9~13 | [docs/compiled/final_interview.md](docs/compiled/final_interview.md) |
| **기말 프롬프트 북 — 시험 프롬프트 P0(한 줄)·짧은 명령어(이어서·보완·검증·정리·채점·면접관), 템플릿 P1~P9, F1~F45, 스플라인·트리·SVM·생존·다중검정 코드, AI 사용 리포트** | 9~13 | [docs/compiled/final_prompt_book.md](docs/compiled/final_prompt_book.md) |
| **기말 채점표·모의고사 — 서술 10점·면담 평가 5항목·모의고사 A/B·모의 면담 C·채점 프롬프트** | 9~13 | [docs/compiled/final_rubric.md](docs/compiled/final_rubric.md) |
| 프롬프트 입력 횟수 제한 대비 — 여러 문항을 한 번에(요약표 → 문항별 답 → 남은 일), 횟수별 배분표, 로그 평가용 첫 프롬프트 | 9~13 | [기말 프롬프트 북 §7](docs/compiled/final_prompt_book.md) |
| 시험 당일 조건별 대처(프롬프트만 입력·횟수 제한·문항별 AI 표시·로그 제출·웹 검색 꺼짐·AI 금지 문항·손글씨·그림 해석·면담)와 당일 판단 순서 | 9~13 | [기말 프롬프트 북 §8](docs/compiled/final_prompt_book.md) |
| ChatGPT가 URL을 열지 못하거나 파트를 안 열 때 — 문제 상황별 대처, 링크 따라가기 리허설(카나리 질문), 맞춤 지침(선택) | 9~13 | [기말 프롬프트 북 §5, §6, §9](docs/compiled/final_prompt_book.md) |
| R 코드 실행 규칙(실행하지 않은 숫자는 '미실행', 손계산은 'Python 검산', 주어진 출력만 해석) | 9~13 | [기말 프롬프트 북 §3](docs/compiled/final_prompt_book.md) |
| 그림·출력 읽기 점검표와 그림을 글로 옮기는 틀(CV 곡선·validationplot·gam.check·RF 오차 곡선·SVM 히트맵·ROC·KM·cox.zph·BH 그림) | 9~13 | [기말 예상 질문 §13](docs/compiled/final_predictions.md) |
| 한 장 요약(목적함수·조절모수 표, 핵심 공식, 흔한 실수, 그림 읽기) — 시험 직전 훑어보기 | 9~13 | [기말 예상 질문 §14](docs/compiled/final_predictions.md) |
| 조별 프로젝트 면담 질문 틀, 칠판·종이 유도 연습(PCA 라그랑주·SVM dual·KM 표) | 9~13 | [기말 면담 대비 §8, §9](docs/compiled/final_interview.md) |
| (지난 시험) 중간고사(2026-10-28) 예상 질문 Top 42 — 답안 핵심·근거 §·프롬프트 번호 | 1~8 | [docs/compiled/exam_predictions.md](docs/compiled/exam_predictions.md) |
| (지난 시험) 중간고사 프롬프트 북 — P0 세션 설정, 유형별 템플릿, 능형·라쏘 CV 코드, AI 사용 리포트 템플릿 | 1~8 | [docs/compiled/prompt_book.md](docs/compiled/prompt_book.md) |
| (지난 시험) 중간고사 채점표·모의고사 — 10점 기준, AI 답 검증, 모의고사 A/B, 채점 프롬프트 | 1~8 | [docs/compiled/rubric.md](docs/compiled/rubric.md) |
| 시험 공지 원문(일시·장소·AI 사용 규칙·AI 사용 리포트), AI 사용 경고 | 8 | [요약본 §1 시험·과제 공지, §5-0](docs/week08_20261022/study_guide_summary.md) |
| 평가 방식(중간·기말·프로젝트), AI 도구 사용 보고 원칙, 필요한 수학 | 1 | [요약본 §1 수업 운영 메모](docs/week01_20260902/study_guide_summary.md) · Intro 슬라이드(강의계획서) (비공개) |
| 수업 운영·평가 관련 발언(3차시) | 3 | [요약본 §4.1](docs/week03_20260916/study_guide_summary.md) |
| AI(LLM)로 능형·라쏘를 돌릴 때 — "시험 볼 때 주의하세요", 시험장 점검표 | 8 | [요약본 §2.7, §2.16](docs/week08_20261022/study_guide_summary.md) |
| **기말고사 일정 — 12/9(수) 조별 프로젝트 발표, 12/16(수) 기말고사** (10·11·13차시 녹음 공지, 형식은 ETL 확인) | 10 · 11 · 13 | [10차시 「수업 진행」](docs/week10_20261111/study_guide_summary.md) · [13차시 「강의 타임라인」](docs/week13_20261202/study_guide_summary.md) |
| 기말고사 형식 고심("면담으로 시험을 대신할까?"), 중간고사 출제 방식(AI가 잘 푸는 문제는 뺐다), 평가하려는 능력(목적함수를 스스로 세우기) | 9 | [9차시 요약본 §5.1](docs/week09_20261104/study_guide_summary.md) · [강조 포인트 모음 「9차시」](docs/compiled/key_points.md) |
| 교수님 강조 Top 14 · 말투로 보는 우선순위 · 수업 중 던진 질문(생존분석·다중검정·딥러닝) | 13 | [13차시 「교수님이 특히 강조한 것」](docs/week13_20261202/study_guide_summary.md) |
| 기말 범위 예상문제·계산 문제·객관식 퀴즈(정답·해설 포함) | 9~13 | [9차시 요약본 §6](docs/week09_20261104/study_guide_summary.md) · [12차시 §4-3](docs/week12_20261125/study_guide_summary.md) · [13차시 「계산 연습문제」](docs/week13_20261202/study_guide_summary.md) |
| 교수님이 강조한 포인트(전 차시) | 전체 | [docs/compiled/key_points.md](docs/compiled/key_points.md) |
| 예상 시험 문제와 모범 답안(전 차시) | 전체 | [docs/compiled/exam_questions.md](docs/compiled/exam_questions.md) |
| 용어집(전 차시) | 전체 | [docs/compiled/glossary.md](docs/compiled/glossary.md) |

## 15. 자료 유형으로 찾기

| 찾는 것 | 어디에 |
|---|---|
| 교수님이 말한 원문(강의노트 그대로) | 각 주차 전체판의 `**교수님 말씀 · 강의노트 p.N**` 박스, 또는 전체판 끝 '부록 A 강의노트 원문' |
| 녹음에서 확인된 발언(시각 포함) | 전체판의 `**교수님 말씀 · 녹음k mm:ss**` 박스 → `transcripts/reck.md` 같은 시각 절 |
| 영문 슬라이드의 번역·요약 | 전체판의 `**슬라이드 원문**` 박스 |
| 교재 대응 쪽수 | 전체판의 `**교재 보충 · ISLR p.N**` 박스 (1판 기준) |
| 슬라이드 원문(영문) 텍스트 | 각 주차 `slides/*.md` (이미지 슬라이드는 OCR) |
| 수업 R 코드 | `private/docs/week02_20260909/code/knn_regression_demo.R`, `private/docs/week04_20260923/code/naive_bayes_default.R` (비공개, 로컬 전용) |
| 10~13차시 HTML 학습자료의 퀴즈 정답·플래시카드 | 각 차시 학습자료 변환본(문항 아래 **정답: X** 줄, 플래시카드는 "앞면 — 뒷면") · 모아보기 [용어집](docs/compiled/glossary.md)의 플래시카드 절 |
| 10·12차시 녹음 전사 원문(HTML 학습자료 부록·슬라이드별 녹음 클립) | `private/docs/week10_20261111/transcripts/`, `private/docs/week12_20261125/transcripts/` (비공개, 로컬 전용) |
| 9차시 전체판 | `private/docs/week09_20261104/study_guide_full/` (비공개) — 공개본은 [9차시 요약본](docs/week09_20261104/study_guide_summary.md)(전체판에서 2026-12-12 작성) |
| 학습자료를 만들 때 쓴 프롬프트 | `private/docs/common/study_material_prompt.md` (비공개, 로컬 전용) |
