<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 11차시 학습자료 (HTML 학습자료 변환본) (4/4)

> 원본: `machine_learning_for_health_science/20261118/ML4HS_20261118_study_guide.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 698개 · 객관식 0문항 · 플래시카드 0장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 녹음 전사 원문은 비공개로 분리했습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님). 수식은 HTML 렌더링에서 TeX로 복원한 근사입니다.
> [◀ 이전 부분](study_guide_summary_part03.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
### A. 판서(노트사진) ①–⑩ 모아보기

필기 노트의 "노트사진 N"이 아래 번호에 대응합니다. 원본 사진 2장에서 번호별로 잘라 명암을 보정했습니다.

| 번호 | 내용 | 본문 위치 |
| --- | --- | --- |
| ① | objective function = loss function $∑(y_i − \hat{μ}_i)^2$ (+ loss penalty $λ ∑ ∣β_j∣$) ↔ (computational) algorithm | 1.3, 1.4 |
| ② | 박스 분할, R₁|R₂로 나눈 뒤 $∑(y_i − \bar{y})^2$ 비교, 한 변수씩($X_3 ≥ C_3$), 불가능한 분할, 격자 모양 | 1.3 |
| ③ | 이진 Gini $= 2p(1 − p)$, $p = \frac{1}{2}$에서 최대 | 1.5 |
| ④ | $Var(\bar{Z}) = Var(Z_1)/B$ (독립일 때) | 1.8 |
| ⑤ | bootstrap 표본마다 트리를 $B$개 만든다 | 1.8 |
| ⑥ | $cor(Z_i, Z_j) = ρ$이면 분산이 덜 줄어든다 → 독립적 예측 필요 | 1.10 |
| ⑦ | $f = λf_1 + λf_2$, $λ$ = learning rate | 1.11 |
| ⑧ | depth 2 트리 = $I(X_1 ≥ c_1)I(X_2 ≥ c_2)$ → interaction | 1.11 |
| ⑨ | margin · 가운데 몰린 데이터는 separating hyperplane 미존재 | 2.2 |
| ⑩ | $(x_1^2, x_2^2)$로 보내면 hyperplane 가능, $ax_1^2 + bx_2^2 + c = 0$ | 2.5 |

[그림: ① objective function vs algorithm]

[그림: ③ Gini = 2p(1−p)]

[그림: ④ 평균의 분산]

[그림: ⑤ bootstrap 트리]

[그림: ⑥ 상관 ρ]

[그림: ⑦ learning rate]

[그림: ⑧ interaction]

[그림: ⑩ feature 확장]

[그림: ② 재귀적 이진 분할]

[그림: ⑨ margin / hyperplane 미존재]

### B. 강의 녹음 타임라인

각 시간은 녹음 파일 시작 기준입니다. 전체 받아쓰기는 `study_guide/transcripts/` 폴더에 있습니다(자동 인식이라 용어가 틀릴 수 있음).

#### 녹음1 · 18:36 시작 · 약 55분 · `transcripts/녹음1_20261118_1836.txt`

| 시간 | 내용 | 본문 |
| --- | --- | --- |
| 00:00 | 트리의 예측 방식(영역 평균), 구분구적법 비유, 해석의 중요성과 XAI의 한계 | 1.1–1.2 |
| 04:21 | 트리 빌딩: objective function(loss, loss+penalty) vs algorithm | 1.3 |
| 10:00 | Recursive binary splitting — RSS는 항상 감소, 한 변수씩, 정지 규칙, 무조건 과적합 | 1.3 |
| 20:00 | Pruning — 수업 중 질문 2개, short-sighted, cost complexity, α는 CV | 1.4 |
| 30:57 | 분류 트리 — loss 교체, Gini = 2p(1−p), purity measure | 1.5 |
| 37:12 | 트리 vs 선형 모형 | 1.6 |
| 40:00 | 트리 정리, 0-1 loss와 최적 결정 트리 연구("함부로 무시하지 마라") | 1.7 |
| 45:15 | Bagging — 트리 예측의 분산, Breiman, bootstrap, 큰 트리·다수결 | 1.8 |
| 55:06 | 휴식 | — |

#### 녹음2 · 19:41 시작 · 약 52분 · `transcripts/녹음2_20261118_1941.txt`

| 시간 | 내용 | 본문 |
| --- | --- | --- |
| 00:00 | OOB error — 훈련오차 보고의 문제, CV와 비교 | 1.9 |
| 03:09 | Random forest — 상관 ρ, 분할마다 변수 m개 랜덤 선택 | 1.10 |
| 10:00 | RF 튜닝 — mtry(√p, p/3), ntree 500, robust | 1.10 |
| 16:06 | 앙상블과 weak learner (황소 무게 맞히기) | 1.11 |
| 20:00 | Boosting — 틀린 문제 다시 공부, tree_depth, learn_rate | 1.11 |
| 26:20 | 학생 질문: interaction이란? 같은 변수 재사용 | 1.11 |
| 32:06 | Boosting 알고리즘, 역사, RF vs boosting | 1.11 |
| 39:11 | XAI, variable importance, permutation의 문제, SHAP | 1.12 |
| 47:06 | Ch8 요약 — 튜닝의 싸움, AI로 분석할 때 튜닝 확인 | 1.13 |
| 51:04 | 휴식 | — |

#### 녹음3 · 20:44 시작 · 약 37분 · `transcripts/녹음3_20261118_2044.txt`

| 시간 | 내용 | 본문 |
| --- | --- | --- |
| 00:00 | 강의 안내(남은 수업 2회 → 프로젝트 발표·기말고사), FDR 언급 | 0.2 |
| 01:08 | SVM의 배경, 책 읽는 법(목차), Vapnik, ±1 코딩 | 2.0 |
| 07:35 | 어떤 직선이 가장 좋은가? → margin 아이디어 | 2.2 |
| 12:08 | MMC의 한계 → slack → feature expansion(판서 ⑩) → kernel의 동기 | 2.3–2.5 |
| 18:06 | Hyperplane과 normal vector | 2.1 |
| 21:09 | Separating hyperplane, MMC 식, Σβ²=1의 이유, support vector | 2.1–2.2 |
| 26:40 | Non-separable/noisy 데이터 → SVC, slack ε, budget C | 2.3–2.4 |
| 30:00 | C의 trade-off와 CV | 2.4 |
| 32:00 | Feature expansion, "hyperplane" 표현, 다음 시간 kernel 예고 | 2.5 |

이 학습자료는 2026-11-18 강의의 슬라이드(Ch8 Tree-based Methods, Ch9 Support Vector Machines, 보충 “Why the Maximum Margin Classifier Needs Only Inner Products”), 수업 필기, 판서 사진, 강의 녹음(자동 받아쓰기)을 바탕으로 개인 학습용으로 정리한 것입니다. 녹음 받아쓰기는 자동 인식이라 표현이 정확하지 않을 수 있으니, 중요한 부분은 표시된 녹음 시간대를 직접 다시 들어 보세요.
