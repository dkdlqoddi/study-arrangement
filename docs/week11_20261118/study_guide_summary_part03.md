<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 11차시 학습자료 (HTML 학습자료 변환본) (3/4)

> 원본: `machine_learning_for_health_science/20261118/ML4HS_20261118_study_guide.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 698개 · 객관식 0문항 · 플래시카드 0장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 녹음 전사 원문은 비공개로 분리했습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님). 수식은 HTML 렌더링에서 TeX로 복원한 근사입니다.
> [◀ 이전 부분](study_guide_summary_part02.md) · [다음 부분 ▶](study_guide_summary_part04.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
### 2.9 SVM vs 로지스틱 회귀 — hinge loss (다음 시간 예습)

[그림: Ch9 · 23 Support Vector versus Logistic Regression?]

$f(X) = β_0 + β_1X_1 + ⋯ + β_pX_p$일 때 support vector classifier의 최적화 문제는 **loss + penalty** 꼴로 다시 쓸 수 있습니다.

$$
\text{minimize}_{β_0,β_1,…,β_p} \{ \text{hinge loss}∑_{i=1}^n max [0, 1 − y_if(x_i)] + \text{ridge penalty}λ ∑_{j=1}^p β_j^2 \}
$$

- **Hinge loss**: $y_if(x_i) ≥ 1$(margin 바깥 올바른 쪽)이면 손실이 **정확히 0** → 그런 점은 해에 영향 없음 = **support vector만 중요**하다는 사실의 다른 표현.
- 로지스틱 회귀의 손실(음의 로그우도) $log (1 + e^{−y_if(x_i)})$과 모양이 매우 비슷하다(정확히 0이 되지는 않음).
- $λ$가 크면 ↔ 교재의 $C$가 크면: margin 넓음, 침범 많이 허용, bias ↑ variance ↓.

[그림: Ch9 · 24 Which to use: SVM or Logistic Regression]

| 상황 | 추천 |
| --- | --- |
| 클래스가 (거의) 분리 가능 | SVM이 LR보다 낫다 (LDA도 마찬가지) |
| 분리 불가능 | LR(ridge penalty)과 SVM이 매우 비슷 |
| 확률을 추정하고 싶다 | LR |
| 비선형 경계 | kernel SVM이 인기 (LR·LDA에도 kernel 가능하지만 계산이 더 비쌈) |

### 2.10 보충 자료 — 왜 maximal margin classifier는 내적만 필요한가 (다음 시간 예습)

교수님 보충 슬라이드 *“Why the Maximum Margin Classifier Needs Only Inner Products — From the primal problem to the dual, one step at a time”*. 이 절은 $y_i ∈ \{−1, +1\}$, $f(x) = w^⊤x + b$ 표기를 씁니다 (ISLR의 $β$ ↔ $w$, $β_0$ ↔ $b$).

[그림: 보충 · 1 결론: $f(x) = ∑_{i∈S} α_iy_i⟨x_i, x⟩ + b$]

[그림: 보충 · 2 Setup: a separating hyperplane]

##### Step 1. 설정

선형 분리 가능한 훈련 데이터 ${(x_i, y_i)\}_{i=1}^n, x_i ∈ \mathbb{R}^d, y_i ∈ \{−1, +1\}$. 분류기 $f(x) = w^⊤x + b, \hat{y} = sign f(x)$. 점 $i$의 거리 $d_i = \frac{y_i(w^⊤x_i + b)}{∥w∥}$, margin $γ = min_i d_i$.

[그림: 보충 · 3 The primal optimization problem]

[그림: 보충 · 4 Introduce Lagrange multipliers]

##### Step 2. Primal 문제

1. margin 최대화: $\max_{w,b} \min_i \frac{y_i(w^⊤x_i + b)}{∥w∥}$
2. 스케일 고정: $(w, b)$를 상수배 해도 hyperplane은 같으므로 가장 가까운 점에서 $min_i y_i(w^⊤x_i + b) = 1$로 둔다 → $γ = 1/∥w∥$.
3. $1/∥w∥$ 최대화 = $\frac{1}{2}∥w∥^2$ 최소화 → **convex quadratic program**:
   

$$
\min_{w,b} \frac{1}{2}∥w∥^2 \text{s.t.} y_i(w^⊤x_i + b) ≥ 1, i = 1, … , n
$$

##### Step 3. Lagrangian과 쌍대(dual)

제약(훈련점)마다 multiplier $α_i ≥ 0$ 하나씩:

$$
L(w, b, α) = \frac{1}{2}∥w∥^2 − ∑_{i=1}^n α_i[y_i(w^⊤x_i + b) − 1]
$$

- Primal: $p^∗ = min_{w,b} max_{α≥0} L$ — 안쪽 max는 $(w, b)$가 제약을 만족하면 $\frac{1}{2}∥w∥^2$, 아니면 $+∞$.
- Dual: $d^∗ = max_{α≥0} min_{w,b} L$ — 목적함수가 convex이고 제약이 affine이므로 **strong duality**($p^∗ = d^∗$)가 성립 → $w, b$에 대해 먼저 최소화해도 된다.

[그림: 보충 · 5 Stationarity pins w to the data]

[그림: 보충 · 6 Substitute w back into L]

##### Step 4. 정상성(stationarity) 조건

$$
\begin{aligned} \frac{∂L}{∂w} & = w − ∑_i α_iy_ix_i = 0 & & ⇒ w = ∑_{i=1}^n α_iy_ix_i \\ \frac{∂L}{∂b} & = − ∑_i α_iy_i = 0 & & ⇒ ∑_{i=1}^n α_iy_i = 0 \end{aligned}
$$

**최적의 $w$는 훈련점들의 가중합**이다. 이제부터 모든 $w^⊤x$는 데이터 점들 사이의 내적의 합이 된다.

##### Step 5. 대입

$$
L = (1)\frac{1}{2}∥w∥^2 − (2)∑_i α_iy_iw^⊤x_i − (3)b ∑_i α_iy_i + ∑_i α_i
$$

- (1) $\frac{1}{2}∥w∥^2 = \frac{1}{2}( ∑_i α_iy_ix_i)^⊤( ∑_j α_jy_jx_j) = \frac{1}{2} ∑_{i,j} α_iα_jy_iy_j⟨x_i, x_j⟩$
- (2) $∑_i α_iy_iw^⊤x_i = ∑_{i,j} α_iα_jy_iy_j⟨x_i, x_j⟩$
- (3) $b ∑_i α_iy_i = 0$ (정상성 조건)

따라서 남는 것은

$$
\min_{w,b} L = W(α) = ∑_i α_i − \frac{1}{2} ∑_{i,j} α_iα_jy_iy_j⟨x_i, x_j⟩
$$

[그림: 보충 · 7 The dual sees only inner products]

[그림: 보충 · 8 KKT: only support vectors count]

##### Step 6. Dual 문제 — 데이터는 내적으로만 등장

$$
\begin{aligned} & \max_α ∑_{i=1}^n α_i − \frac{1}{2} ∑_{i=1}^n ∑_{j=1}^n α_iα_jy_iy_j⟨x_i, x_j⟩ \\ & \text{s.t.} α_i ≥ 0 (i = 1, … , n), ∑_{i=1}^n α_iy_i = 0 \end{aligned}
$$

- **미지수 $n$개**(훈련점마다 $α_i$ 하나) — 특징 차원 $d$는 더 이상 나타나지 않는다.
- 데이터는 $n × n$ **Gram matrix** $G_{ij} = ⟨x_i, x_j⟩$를 통해서만 들어온다.
- 오목(concave) 2차 목적함수 + 선형 제약 = convex QP → **전역 최적해 하나**.

##### Step 7. KKT — support vector만 중요하다

- Complementary slackness: $α_i[y_i(w^⊤x_i + b) − 1] = 0 ∀i$
- $α_i > 0 ⇒ y_i(w^⊤x_i + b) = 1$: **margin 위의 점(support vector)**
- $y_i(w^⊤x_i + b) > 1 ⇒ α_i = 0$: **영향 없음**
- 임의의 support vector $s$로 bias 계산: $b = y_s − ∑_{i∈S} α_iy_i⟨x_i, x_s⟩$, $S = \{i : α_i > 0\}$. 데이터에 대한 모든 합이 $S$에 대한 합으로 줄어든다.

[그림: 보충 · 9 Prediction uses inner products too]

[그림: 보충 · 10 Why w must lie in the data span]

##### Step 8. 예측도 내적으로

$$
f(x) = w^⊤x + b = ∑_{i∈S} α_iy_i⟨x_i, x⟩ + b
$$

훈련(모든 쌍 $⟨x_i, x_j⟩$), bias($⟨x_i, x_s⟩$), 예측($⟨x_i, x⟩$) — **데이터는 언제나 내적 안에서만 등장**한다.

##### Step 9. 왜 $w$는 데이터의 span 안에 있어야 하나 (직관)

1. $w = w_∥ + w_⊥$, $w_∥ ∈ span\{x_i\}$, $w_⊥^⊤x_i = 0$으로 분해.
2. 제약은 $w_⊥$를 무시한다: $y_i(w^⊤x_i + b) = y_i(w_∥^⊤x_i + b)$.
3. 목적함수만 그 값을 치른다: $∥w∥^2 = ∥w_∥∥^2 + ∥w_⊥∥^2 ≥ ∥w_∥∥^2$.

→ 최적에서는 $w_⊥ = 0$, 즉 $w^∗ ∈ span\{x_1, … , x_n\}$. 내적 형태는 $∥w∥$를 최소화한다는 사실만으로 따라나온다.

[그림: 보충 · 11 Consequence: the kernel trick]

##### Step 10. 결론 — kernel trick

$⟨x_i, x_j⟩ ⟶ k(x_i, x_j) = ⟨ϕ(x_i), ϕ(x_j)⟩$. 알고리즘은 $x$ 자체를 읽지 않으므로 내적을 아무 kernel $k$로 바꿔도 되고, 그러면 분류기는 **한 번도 계산하지 않는 특징 공간 $ϕ$**에서 작동한다:

$$
f(x) = ∑_{i∈S} α_iy_i k(x_i, x) + b
$$

**세 줄 요약**

1. Stationarity가 $w$를 훈련점들의 span 안에 고정시킨다.
2. 대입하면 $∥w∥^2$과 $w^⊤x$가 내적의 합이 된다.
3. Dual, bias, 예측 모두 Gram matrix만 읽는다 → 내적을 kernel로 바꿀 수 있다.

PART 3 · 시험 대비

### 정리 · 비교 · 셀프 테스트

### 3.1 핵심 공식 한 장 정리

| 개념 | 식 | 한 줄 의미 |
| --- | --- | --- |
| 회귀 트리 목적함수 | $∑_{j=1}^J ∑_{i∈R_j} (y_i − \hat{y}_{R_j})^2$ | 박스 $R_1..R_J$를 찾아 RSS 최소화 |
| 분할 기준 | $\min_{j,s} ∑_{x_i∈R_1(j,s)} (y_i − \hat{y}_{R_1})^2 + ∑_{x_i∈R_2(j,s)} (y_i − \hat{y}_{R_2})^2$ | 한 변수·한 절단점씩, RSS 감소 최대 |
| Cost complexity pruning | $∑_{m=1}^{∣T∣} ∑_{x_i∈R_m} (y_i − \hat{y}_{R_m})^2 + α∣T∣$ | loss + penalty, $α$는 CV |
| 분류 오류율 | $E = 1 − max_k \hat{p}_{mk}$ | 트리 키우기엔 둔감 |
| Gini index | $G = ∑_{k=1}^K \hat{p}_{mk}(1 − \hat{p}_{mk})$; 이진: $2p(1 − p)$ | node purity, 최대 0.5 ($p = \frac{1}{2}$) |
| Cross-entropy (deviance) | $D = − ∑_{k=1}^K \hat{p}_{mk} log \hat{p}_{mk}$ | Gini와 수치적으로 비슷 |
| Bagging | $\hat{f}_{\text{bag}}(x) = \frac{1}{B} ∑_{b=1}^B \hat{f}^{∗b}(x)$ (분류: 다수결) | 평균 → variance ↓ |
| 평균의 분산 (독립) | $Var(\bar{Z}) = σ^2/B$ | 판서 ④ |
| 평균의 분산 (상관 $ρ$) | $Var(\bar{Z}) = ρσ^2 + \frac{1 − ρ}{B}σ^2$ | $B → ∞$여도 $ρσ^2$가 남음 → RF가 $ρ$를 낮춤 (판서 ⑥) |
| OOB 비율 | $P(i ∈/ \text{bootstrap}) = (1 − \frac{1}{n})^n → e^{−1} ≈ 0.368$ | 트리마다 약 1/3이 OOB |
| Random forest | 분할마다 $m ≈ \sqrt{p}$개 변수만 후보 | $m = p$이면 bagging |
| Boosting 업데이트 | $\hat{f}(x) ← \hat{f}(x) + λ\hat{f}^b(x), r_i ← r_i − λ\hat{f}^b(x_i)$ | 잔차에 작은 트리를 천천히 |
| Boosting 최종 모형 | $\hat{f}(x) = ∑_{b=1}^B λ\hat{f}^b(x)$ | 판서 ⑦ |
| Hyperplane | $β_0 + β_1X_1 + ⋯ + β_pX_p = 0$ | $β$ = normal vector |
| 점–평면 거리 | $\frac{∣β_0 + β^⊤x∣}{∥β∥}$ | $∥β∥ = 1$이면 $∣f(x)∣$ |
| Maximal margin | $max M \text{s.t.} ∑ β_j^2 = 1, y_if(x_i) ≥ M$ | ⇔ $min \frac{1}{2}∥w∥^2 \text{s.t.} y_i(w^⊤x_i + b) ≥ 1$ |
| Support vector classifier | $y_if(x_i) ≥ M(1 − ϵ_i), ϵ_i ≥ 0, ∑ ϵ_i ≤ C$ | slack + budget |
| 내적 표현 | $f(x) = β_0 + ∑_{i∈\mathcal{S}} \hat{α}_i⟨x, x_i⟩$ | support vector만 $\hat{α}_i = 0$ |
| Kernel SVM | $f(x) = β_0 + ∑_{i∈\mathcal{S}} \hat{α}_iK(x, x_i)$ | 내적 → kernel |
| Polynomial kernel | $K(x_i, x_{i^′}) = (1 + ∑_j x_{ij}x_{i^′j})^d$ | $\binom{p+d}{d}$개 기저 |
| Radial kernel | $K(x_i, x_{i^′}) = exp ( − γ ∑_j(x_{ij} − x_{i^′j})^2)$ | 무한 차원, 국소적; $γ ↑$ 유연 |
| Hinge loss + ridge | $∑_i max[0, 1 − y_if(x_i)] + λ ∑_j β_j^2$ | SVM = loss + penalty |
| Dual (MMC) | $max_α ∑ α_i − \frac{1}{2} ∑_{i,j} α_iα_jy_iy_j⟨x_i, x_j⟩, α_i ≥ 0, ∑ α_iy_i = 0$ | 데이터는 Gram matrix로만 |
| KKT | $α_i[y_i(w^⊤x_i + b) − 1] = 0$ | $α_i > 0$ ⇔ margin 위 |

### 3.2 한눈에 비교

#### 트리 앙상블

|  | 단일 트리 | Bagging | Random forest | Boosting |
| --- | --- | --- | --- | --- |
| 트리 만드는 방식 | 전체 데이터로 1개 | bootstrap 표본마다 독립적으로 | bootstrap + 분할마다 변수 $m$개만 후보 | **순차적**: 이전 모형의 잔차에 적합 |
| 개별 트리 크기 | 크게 → pruning | 크게, **pruning 안 함** | 크게, pruning 안 함 | **작게** ($d$=1~2 split) |
| 주로 줄이는 것 | — | variance (평균) | variance + 트리 간 상관 $ρ$ | bias (천천히 학습) |
| $B$가 너무 크면? | — | 과적합 X | 과적합 X | **과적합 가능**(느리게) |
| 주요 tuning | $α$ (CV) | $B$ | `mtry`($m$), `ntree`($B$) | $B$, $λ$(learning rate), $d$(depth) |
| 해석 | 매우 쉬움 | 어려움 → VIP | 어려움 → VIP | 어려움 → VIP |
| 튜닝 민감도 | — | — | **robust** (적당히 크게) | 튜닝 잘하면 성능 ↑, 튜닝 복잡 |

#### SVM 계열

|  | Maximal margin classifier | Support vector classifier | Support vector machine |
| --- | --- | --- | --- |
| 데이터 가정 | 완벽히 분리 가능 | 겹쳐도 됨 | 비선형 경계 필요 |
| 경계 | 선형, hard margin | 선형, soft margin | 원래 공간에서 비선형 |
| tuning | 없음 | $C$ | $C$ + kernel($d$, $γ$) |
| 결정하는 점 | margin 위 support vector | margin 위 + 침범한 점 | support vector (kernel 공간) |

### 3.3 튜닝 파라미터와 R 함수

| 모형 | 파라미터 | 커지면? | R 예시 |
| --- | --- | --- | --- |
| Pruned tree | $α$ (cost complexity) | 트리가 작아짐 | `rpart(cp=)`, `tree::cv.tree` |
| Random forest | $m$ = `mtry` | 트리 간 상관 ↑ ($m = p$이면 bagging) | `randomForest(mtry=, ntree=)` 기본값: `mtry` = $\sqrt{p}$(분류) · $p/3$(회귀), `ntree` = 500 |
|  | $B$ = `ntree` | 오차가 줄다 안정 (≈500이면 충분) |  |
| Boosting | $B$ = `trees` | 너무 크면 과적합 (CV로) | `gbm(n.trees=, interaction.depth=, shrinkage=)` |
|  | $λ$ = `learn_rate` | 빨리 배우지만 구석구석 못 봄 (보통 0.01, 0.001) | tidymodels `boost_tree(trees=, tree_depth=, learn_rate=)` |
|  | $d$ = `tree_depth` | 상호작용 차수 ↑ ($d = 1$: additive) |  |
| SVC / SVM | $C$ (교재: budget) | margin 넓어짐, SV ↑, bias ↑ variance ↓ | `e1071::svm(cost=)` — **cost는 반대 방향!** |
|  | $γ$ (radial), $d$ (polynomial) | 더 유연, 과적합 위험 | `svm(kernel="radial", gamma=)` |

### 3.4 헷갈리기 쉬운 포인트 TOP 15

1. 트리 분할은 RSS를 **항상** 줄인다(작거나 같게). 기준은 "줄어드는가"가 아니라 "얼마나 줄어드는가".
2. Recursive binary splitting은 top-down·greedy라서 **전역 최적 트리를 보장하지 않는다**.
3. RSS 감소가 작으면 일찍 멈추는 전략은 **short-sighted** → 크게 키운 뒤 가지치기.
4. $α = 0$이면 가장 큰 트리 $T_0$, $α ↑$이면 작은 subtree. $α$는 CV로.
5. 분류 트리를 **키울 때**는 Gini·entropy(오류율은 둔감), 이진 Gini = $2p(1 − p)$는 $p = 0.5$에서 최대 0.5.
6. Bagging의 개별 트리는 **가지치기하지 않은 큰 트리**(low bias, high variance) — 평균으로 variance를 잡는다.
7. Random forest에서 $m = p$이면 bagging과 동일. 보통 $m ≈ \sqrt{p}$ (R 기본값: 분류 $\sqrt{p}$, 회귀 $p/3$).
8. Bagging·RF는 $B$를 키워도 과적합되지 않지만, **boosting은 $B$가 너무 크면 과적합**될 수 있다.
9. OOB 관측치는 트리마다 약 1/3. $B$가 크면 OOB error ≈ LOOCV error. 그래도 가장 정확한 것은 CV라고 보는 사람이 많다.
10. Boosting은 **작은 트리**를 쓴다. $d = 1$(stump)이면 additive model, $d$는 interaction depth.
11. $λ$가 작을수록 좋은 성능을 내기 위해 더 큰 $B$가 필요하다.
12. Variable importance(impurity·permutation)·SHAP은 **예측 기여도**이지 인과 효과가 아니다.
13. Maximal margin classifier는 **분리 가능할 때만** 해가 있다. noisy하면 지나치게 민감.
14. ISLR의 $C$(budget)는 클수록 margin이 넓다 ↔ 소프트웨어의 cost는 클수록 margin이 좁다.
15. Hinge loss는 $y_if(x_i) ≥ 1$이면 0 → support vector만 해에 영향. Kernel은 확장 공간의 내적을 **특징을 직접 만들지 않고** 계산한다.

**녹음에서 교수님이 반복·강조한 것 (시험 대비 우선순위)**

1. 새 방법은 **objective function(loss + penalty)**을 먼저 보고, **algorithm**과 구분하라. 녹음1 05:45
2. 트리 분할은 RSS를 **항상** 줄인다 → 감소폭 기준. greedy라서 최적이 아니고 결과는 **무조건 과적합**. 녹음1 11:12
3. 끝까지 키우고 가지치기(short-sighted 회피), $\text{RSS} + α∣T∣$는 AIC 스타일 penalty, $α$는 CV. 녹음1 20:00
4. Gini $= 2p(1 − p)$를 줄이는 것 = 한쪽 라벨만 있는 순수한 노드 만들기 → 기준이 **타당한지 따져 보는 습관**. 녹음1 34:09
5. 트리의 약점은 예측의 **분산** → bagging(평균) → 상관 $ρ$ 때문에 한계 → RF(분할마다 $m$개). 녹음1 45:15 · 녹음2 03:09
6. RF는 튜닝에 robust(`mtry`, `ntree`만), boosting은 depth·learning rate·트리 수 3차원 튜닝. 녹음2 10:00 · 32:06
7. 트리의 depth = interaction(지시함수의 곱). 녹음2 26:20
8. VIP·permutation·SHAP은 **인과가 아니다**; permutation은 불가능한 조합을 만든다. 녹음2 40:00
9. ML 결과(특히 AI가 해 준 분석)는 **튜닝과 CV 최적값의 위치(grid 경계?)**를 확인. 녹음2 47:06
10. SVM: margin = 최소 거리의 최대화, $∑ β_j^2 = 1$은 유일성을 위한 조건, $ϵ_i > 1$은 오분류, $C$는 trade-off(CV), 비선형은 feature expansion. 녹음3

### 3.5 셀프 테스트

문제를 먼저 풀어 보고 펼쳐서 확인하세요. (PDF에는 정답이 펼쳐진 상태로 들어 있습니다.)

#### A. O / X (개념 확인)

**▸ A1. 트리에서 한 노드를 둘로 나누면 RSS는 늘어날 수도 있다.**

**X.** 각 자식 노드가 자기 평균으로 예측하므로 두 자식 RSS의 합은 부모 RSS보다 작거나 같다. 그래서 "감소폭"으로 분할을 고른다.

**▸ A2. Recursive binary splitting은 RSS를 최소화하는 최적의 박스 분할을 찾아 준다.**

**X.** 모든 분할을 고려하는 것은 computationally infeasible해서, 각 단계의 최선만 고르는 greedy 근사(현실과의 타협)이다.

**▸ A3. Cost complexity pruning에서 $α$ 가 커질수록 선택되는 subtree의 terminal node 수는 줄어든다.**

**O.** $α∣T∣$가 leaf 수에 대한 벌점이기 때문.

**▸ A4. Bagging에서는 각 bootstrap 트리를 CV로 가지치기한 뒤 평균한다.**

**X.** 크게 키운 트리를 가지치기 없이 쓴다. 각 트리는 bias가 작고 variance가 큰데, 평균이 variance를 줄여 준다. (트리마다 best tree를 찾으려면 계산이 너무 복잡하기도 하다.)

**▸ A5. Random forest에서 $m = p$ 로 두면 bagging과 같다.**

**O.**

**▸ A6. Random forest는 트리 수 $B$ 를 너무 크게 하면 과적합된다.**

**X.** $B$를 늘리면 오차가 어느 수준에서 안정될 뿐 과적합되지 않는다. (boosting은 과적합 가능)

**▸ A7. Boosting에서 $d = 1$ 인 stump를 쓰면 변수 간 상호작용이 없는 additive model이 된다.**

**O.** 각 트리가 변수 하나만 쓰므로 $\hat{f}(x) = ∑_j f_j(x_j)$ 꼴이 된다.

**▸ A8. Variable importance가 큰 변수는 결과 $y$ 의 원인이다.**

**X.** 예측에 대한 기여도일 뿐 인과성을 담보하지 않는다. permutation은 물리적으로 불가능한 조합을 만들 수도 있다.

**▸ A9. Maximal margin classifier는 어떤 데이터에서도 해가 존재한다.**

**X.** 선형 분리가 가능할 때만 존재한다. (판서 ⑨ 아래 그림: hyperplane 미존재)

**▸ A10. ISLR의 support vector classifier에서 $C$ 를 키우면 support vector의 수가 늘어난다.**

**O.** 침범 허용 예산이 커져 margin이 넓어지고, margin 위·안의 점(=support vector)이 늘어난다. bias ↑, variance ↓.

**▸ A11. margin 바깥의 (support vector가 아닌) 점을 조금 움직여도 SVC의 hyperplane은 변하지 않는다.**

**O.** 해는 support vector에만 의존한다 (hinge loss = 0, KKT에서 $α_i = 0$).

**▸ A12. Radial kernel에서 $γ$ 를 크게 하면 training ROC는 좋아지지만 test 성능은 나빠질 수 있다.**

**O.** Heart 데이터 예제(슬라이드 20–21)의 $γ = 10^{−1}$.

**▸ A13. 클래스 확률을 추정하는 것이 목적이면 SVM이 로지스틱 회귀보다 낫다.**

**X.** 확률이 필요하면 로지스틱 회귀.

**▸ A14. $B$ 가 충분히 크면 bagging의 OOB error는 LOOCV error와 거의 같다.**

**O.** 각 관측치를 그 관측치를 쓰지 않은 트리들(약 $B/3$개)로만 예측하기 때문.

#### B. 계산 문제

**▸ B1. 한 노드에 클래스 A 60개, B 20개가 있다. 분류 오류율, Gini index, cross-entropy(자연로그)를 구하라.**

$\hat{p}_A = 0.75, \hat{p}_B = 0.25$

- 오류율 $E = 1 − 0.75 = 0.25$
- Gini $= 2(0.75)(0.25) = 0.375$
- Entropy $= −(0.75 ln 0.75 + 0.25 ln 0.25) = 0.216 + 0.347 ≈ 0.562$

**▸ B2. 부모 노드 (400, 400). 분할 A → (300,100) | (100,300), 분할 B → (200,400) | (200,0). 오류율과 Gini(노드 크기로 가중)로 각각 비교하라.**

- 오류율: A = $\frac{400}{800}(0.25) + \frac{400}{800}(0.25) = 0.25$, B = $\frac{600}{800} ⋅ \frac{1}{3} + \frac{200}{800} ⋅ 0 = 0.25$ → **똑같다**.
- Gini: A = $0.5(0.375) + 0.5(0.375) = 0.375$, B = $0.75 ⋅ 2 ⋅ \frac{1}{3} ⋅ \frac{2}{3} + 0.25 ⋅ 0 ≈ 0.333$ → **B가 더 좋다**(부모 0.5에서 더 많이 감소).

교훈: 오류율은 순수(pure) 노드를 만드는 분할을 구별하지 못한다. 그래서 트리를 키울 때는 Gini/entropy를 쓴다.

**▸ B3. 분산이 $σ^2 = 1$ 인 예측값 $B = 100$ 개를 평균낸다. 쌍별 상관이 $ρ = 0$ , $0.1$ , $0.5$ 일 때 평균의 분산은?**

$Var(\bar{Z}) = ρσ^2 + \frac{1 − ρ}{B}σ^2$

- $ρ = 0$: $0.01$
- $ρ = 0.1$: $0.1 + 0.009 = 0.109$
- $ρ = 0.5$: $0.5 + 0.005 = 0.505$

$B$를 아무리 키워도 $ρσ^2$ 아래로는 못 내려간다 → bagging 트리들은 강한 변수(예: 늘 맨 위에 나오는 $X_1$) 때문에 상관이 높고, random forest는 분할 후보를 $m$개로 제한해 $ρ$를 낮춘다.

유도: $Var (\frac{1}{B} ∑ Z_b) = \frac{1}{B^2}[Bσ^2 + B(B − 1)ρσ^2] = ρσ^2 + \frac{1−ρ}{B}σ^2$

**▸ B4. 크기 $n$ 인 데이터에서 bootstrap 표본(복원추출 $n$ 개)에 특정 관측치가 한 번도 뽑히지 않을 확률은? $n = 10$ 과 $n → ∞$ 일 때 값은?**

$(1 − 1/n)^n$. $n = 10$: $0.9^{10} ≈ 0.349$. $n → ∞$: $e^{−1} ≈ 0.368$. → 트리마다 약 1/3이 OOB, 약 2/3(63.2%)가 사용된다.

**▸ B5. Subtree 후보: $T_a$ ( $∣T∣ = 8$ , RSS=100), $T_b$ ( $∣T∣ = 5$ , RSS=120), $T_c$ ( $∣T∣ = 2$ , RSS=200). $α = 5, 10, 30$ 일 때 각각 어떤 트리가 선택되나?**

| $α$ | $T_a$ | $T_b$ | $T_c$ | 선택 |
| --- | --- | --- | --- | --- |
| 5 | 140 | 145 | 210 | $T_a$ |
| 10 | 180 | 170 | 220 | $T_b$ |
| 30 | 340 | 270 | 260 | $T_c$ |

$α$가 커질수록 작은 트리가 선택된다.

**▸ B6. Boosting ( $λ = 0.1$ ): 관측치 1의 $y_1 = 10$ , 첫 번째 트리의 예측 $\hat{f}^1(x_1) = 8$ 이다. 첫 단계 후 $\hat{f}(x_1)$ 과 잔차 $r_1$ 은?**

처음 $\hat{f} = 0, r_1 = y_1 = 10$. 업데이트: $\hat{f}(x_1) = 0 + 0.1 × 8 = 0.8$, $r_1 = 10 − 0.1 × 8 = 9.2$. 다음 트리는 $r$을 반응변수로 적합한다 → **조금씩(slowly)** 배운다.

**▸ B7. Hyperplane $2X_1 + X_2 − 4 = 0$ 과 점 $(3, 3)$ 사이의 거리는? 점은 어느 쪽에 있나?**

$f(3, 3) = 6 + 3 − 4 = 5 > 0$ → 양(+)의 쪽. 거리 $= \frac{∣5∣}{\sqrt{2^2 + 1^2}} = \frac{5}{\sqrt{5}} = \sqrt{5} ≈ 2.24$.

**▸ B8. $p = 2, d = 2$ 인 polynomial kernel $K(x, z) = (1 + x_1z_1 + x_2z_2)^2$ 이 어떤 특징 사상 $ϕ$ 의 내적 $⟨ϕ(x), ϕ(z)⟩$ 임을 보여라. 기저함수는 몇 개인가?**

$$
\begin{aligned} (1 + x_1z_1 + x_2z_2)^2 & = 1 + 2x_1z_1 + 2x_2z_2 \\ & + x_1^2z_1^2 + x_2^2z_2^2 + 2x_1x_2z_1z_2 \end{aligned}
$$

$ϕ(x) = (1, \sqrt{2}x_1, \sqrt{2}x_2, x_1^2, x_2^2, \sqrt{2}x_1x_2)$로 두면 정확히 $⟨ϕ(x), ϕ(z)⟩$. 기저 6개 $= \binom{p+d}{d} = \binom{4}{2}$. Kernel은 6차원 특징을 만들지 않고도 그 공간의 내적을 계산한다.

**▸ B9. 클래스가 $K = 4$ 개일 때 OVA와 OVO는 각각 몇 개의 이진 SVM을 적합하나?**

OVA: 4개, OVO: $\binom{4}{2} = 6$개.

**▸ B10. Hinge loss $max[0, 1 − y_if(x_i)]$ 를 $y_if(x_i) = 2, 1, 0.5, −1$ 일 때 계산하고, 어떤 점이 해에 영향을 주는지 말하라.**

각각 0, 0, 0.5, 2. $y_if(x_i) ≥ 1$인 점(앞의 둘)은 손실이 0이라 해에 영향이 없고, margin 위($= 1$, 경계)·안쪽·반대쪽 점이 support vector로서 해를 결정한다.

**▸ B11. SVC에서 $ϵ_i = 0, 0.4, 1.7$ 은 각각 어떤 상황인가? 예산 $C = 3$ 이면 오분류는 최대 몇 개인가?**

$ϵ_i = 0$: margin 바깥 올바른 쪽. $0.4$: margin 침범, hyperplane 기준으로는 올바른 쪽. $1.7$: hyperplane 반대쪽(오분류). 오분류 점은 각각 예산을 1보다 많이($ϵ_i > 1$) 쓰므로 오분류 개수는 $C$를 넘을 수 없다 — 교재 표현: "최대 $C$개". (엄밀히 따지면 $∑ ϵ_i ≤ 3$에서 $ϵ_i > 1$인 점은 최대 2개)

#### C. 서술형

**▸ C1. Decision tree에서 objective function과 computational algorithm을 구분해 설명하라.**

**목적함수:** 예측변수 공간을 박스 $R_1, … , R_J$로 나누어 $∑_j ∑_{i∈R_j}(y_i − \hat{y}_{R_j})^2$를 최소화(가지치기까지 포함하면 $+α∣T∣$ 벌점). **알고리즘:** 가능한 모든 분할을 보는 것은 계산 불가능하므로 top-down·greedy한 recursive binary splitting으로 근사 — 각 단계에서 한 변수·한 절단점씩 RSS 감소가 최대인 분할을 고른다. 즉 목적은 전역 최적이지만 알고리즘은 현실과 타협한 것이고, 그래서 결과 트리는 최적을 보장하지 않으며 과적합되기 쉽다. 새 방법을 볼 때는 "무엇을 최적화하는가"를 먼저 확인해야 한다.

**▸ C2. 트리를 일찍 멈추지 않고 크게 키운 다음 가지치기하는 이유는?**

"RSS 감소가 임계값 이상일 때만 분할"은 short-sighted하다. 지금은 쓸모없어 보이는 분할 뒤에 RSS를 크게 줄이는 좋은 분할이 올 수 있다. 그래서 $T_0$를 끝까지 키운 뒤 cost complexity pruning으로 $α$마다 최적 subtree를 얻고, CV로 $α$를 고른다.

**▸ C3. Bagging이 예측을 개선하는 원리와, random forest가 bagging을 개선하는 이유를 분산 식으로 설명하라.**

단일 트리는 작은 데이터 변화에도 분할 임계값이 바뀌어 예측이 크게 흔들린다(high variance). 독립인 예측 $B$개를 평균하면 분산이 $σ^2/B$로 줄지만, 여러 훈련 데이터가 없으므로 bootstrap으로 대신한다. 그러나 bootstrap 트리들은 같은 강한 변수로 비슷하게 분할해 상관 $ρ$가 높고, 평균의 분산은 $ρσ^2 + \frac{1−ρ}{B}σ^2$이라 $ρσ^2$ 밑으로 내려가지 않는다. RF는 분할마다 $m$개 변수만 후보로 허락해 트리 간 상관을 낮춘다(decorrelate) → 분산이 더 줄어든다.

**▸ C4. Boosting의 아이디어와 세 tuning parameter의 역할을 설명하고 random forest와 비교하라.**

큰 트리 하나로 데이터를 "세게(hard)" 맞추는 대신, 현재 모형의 잔차에 **작은 트리**를 적합하고 $λ$만큼만 더해 가며 **천천히(slowly)** 배운다. 잘 못 맞추는 영역을 다음 트리가 공략한다. $B$: 트리 수(너무 크면 과적합 → CV), $λ$: learning rate(작을수록 천천히, 큰 $B$ 필요), $d$: 트리당 분할 수 = 상호작용 깊이($d = 1$이면 additive). RF는 튜닝에 robust하지만 boosting보다 약간 성능이 낮다는 보고가 많고, boosting은 튜닝을 잘하면 더 좋지만 튜닝이 복잡하다.

**▸ C5. Maximal margin classifier → support vector classifier → support vector machine의 흐름을, 각 단계가 해결하는 문제 중심으로 설명하라.**

MMC: 분리 가능한 데이터에서 margin을 최대화하는 separating hyperplane. 한계: 분리 불가능하면 해가 없고, noisy하면 점 하나에 지나치게 민감. SVC: slack $ϵ_i$와 budget $C$로 일부 침범·오분류를 허락하는 soft margin → robust, $C$로 bias–variance 조절. 한계: 경계가 선형. SVM: feature를 확장하면 고차원의 hyperplane이 원래 공간의 비선형 경계가 되는데, SVC가 내적만으로 풀리므로 내적을 kernel로 바꿔 확장을 암묵적으로(무한 차원까지) 처리한다.

**▸ C6. Maximal margin classifier가 내적만 필요하다는 것을 primal → dual 유도로 보여라.**

Primal $min \frac{1}{2}∥w∥^2 \text{s.t.} y_i(w^⊤x_i + b) ≥ 1$. Lagrangian $L = \frac{1}{2}∥w∥^2 − ∑ α_i[y_i(w^⊤x_i + b) − 1]$. 정상성: $w = ∑ α_iy_ix_i$, $∑ α_iy_i = 0$. 대입하면 dual $max_α ∑ α_i − \frac{1}{2} ∑_{i,j} α_iα_jy_iy_j⟨x_i, x_j⟩$ ($α_i ≥ 0, ∑ α_iy_i = 0$) — 데이터는 Gram matrix로만 등장. KKT로 $α_i > 0$인 점은 margin 위(support vector)뿐이고, $b = y_s − ∑_{i∈S} α_iy_i⟨x_i, x_s⟩$, 예측 $f(x) = ∑_{i∈S} α_iy_i⟨x_i, x⟩ + b$. 모든 곳에서 내적만 쓰므로 $k(x_i, x_j) = ⟨ϕ(x_i), ϕ(x_j)⟩$로 바꾸는 kernel trick이 가능하다.

**▸ C7. Support vector classifier를 loss + penalty 형태로 쓰고, 로지스틱 회귀와 비교하라. 언제 무엇을 쓰나?**

$min ∑_i max[0, 1 − y_if(x_i)] + λ ∑_j β_j^2$ = hinge loss + ridge penalty. Hinge loss는 $y_if(x_i) ≥ 1$이면 0이라 support vector만 해에 영향을 주고, 로지스틱 손실(음의 로그우도)은 모양이 비슷하지만 0이 되지 않는다. 클래스가 (거의) 분리 가능하면 SVM이 유리, 아니면 ridge LR과 비슷, 확률이 필요하면 LR, 비선형 경계는 kernel SVM이 흔히 쓰인다.

**▸ C8. (보건의료 맥락) 랜덤 포레스트로 질병 위험을 예측한 결과를 임상 연구자에게 설명할 때 주의할 점은?**

예측 성능은 좋아도 개별 변수의 역할을 설명하기 어렵다. Variable importance(RSS/Gini 감소, permutation)나 SHAP은 **예측 기여도**이지 인과 효과가 아니며, 도메인 상식과 충돌할 수 있다. permutation은 비현실적인 변수 조합을 만들 수 있다. 결과를 "이 변수를 바꾸면 위험이 줄어든다"로 해석하면 안 되고, 튜닝(어떤 grid에서 CV를 했는지)과 검증 방법도 함께 보고해야 한다.

#### D. 교수님이 수업 중 던진 질문

수업에서 교수님이 학생들에게 직접 물어본 질문들입니다. 답을 소리 내어 설명해 보세요.

**▸ D1. 트리가 과적합되었다. 예측력이 좋도록 "중간에" 멈추려면 어떻게 해야 할까? 녹음1 21:02**

미리 분할 수를 정하거나 RSS 감소폭이 작으면 멈추는 방식은 short-sighted하다(뒤에 큰 감소가 올 수 있음). 그래서 **끝까지 키운 다음 불필요한 가지를 잘라내는** 방식(backward 선택과 비슷)을 쓴다.

**▸ D2. 그럼 불필요한 가지는 어떻게 없앨까? 저장된 RSS만 보면 안 되는 이유는? 녹음1 24:06**

RSS만 보면 무조건 쪼개는 쪽이 낫다. 합치는 것을 정당화하려면 새 데이터에서의 예측오차를 봐야 하는데(CV), 가지마다 CV를 하는 것은 너무 번거롭다 → AIC처럼 복잡도에 벌점을 주는 $\text{RSS} + α∣T∣$를 쓰고, $α$ 하나만 CV로 고른다.

**▸ D3. Gini index를 가장 많이 줄이는 분할을 고르는 것은 말이 되는 기준인가? 녹음1 34:09**

$2p(1 − p)$는 $p = \frac{1}{2}$에서 최대, $p = 0$이나 $1$에서 0. Gini를 빠르게 줄인다는 것은 자식 노드를 1이나 0 한쪽으로 가득 채운다는 뜻 → 그 노드의 클래스를 정확히 알 수 있으므로 타당하다(purity measure).

**▸ D4. 변수의 중요도를 어떻게 재면 좋을까? permutation 방식의 심각한 문제는? 녹음2 40:57**

예측력 기준 — 변수를 넣었을 때와 뺐을 때의 정확도 차이. permutation은 그 변수만 섞어서 재적합 없이 예측 저하를 본다. 문제: 변수들이 서로 연관되어 있으면(평수와 화장실 크기) 섞는 순간 "15평 집에 30평 화장실" 같은 **불가능한 조합**으로 평가하게 된다. 또 어떤 VIP도 인과성을 담보하지 않는다.

**▸ D5. 두 클래스를 가르는 직선이 수백 개 있다. 가장 좋은 것을 고르고 그 이유를 수학적으로 표현하라. 녹음3 07:35**

각 점과 직선 사이 거리의 **최솟값(margin)**을 **최대화**하는 직선 — 가장 가까운 점이 가장 멀리 떨어지게. 계수의 상수배는 같은 직선이므로 $∑ β_j^2 = 1$로 정규화해 유일하게 만들면 $max M \text{s.t.} y_i(β_0 + β^⊤x_i) ≥ M$.

**▸ D6. 슬랙을 줘도 안 되는 경우(+가 가운데, −가 바깥)는 어떻게 풀까? 녹음3 14:05**

축을 $x_1^2, x_2^2$로 바꾸면(feature expansion) 직선으로 분리된다. 그 직선 $ax_1^2 + bx_2^2 + c = 0$은 원래 공간의 원·타원. 어떤 축이 필요한지 모를 때는 무한 차원으로 보내는 효과를 계산 없이 내 주는 kernel을 쓴다(다음 시간).

**▸ D7. $ϵ_i = 2$ 를 SVC 제약식에 넣으면 무슨 뜻이 되나? 녹음3 28:45**

$y_if(x_i) ≥ M(1 − 2) = −M$ → $y_if(x_i)$가 음수여도 허락 = hyperplane으로는 +로 예측했지만 실제는 −1인 **오분류**를 허락. 모든 $ϵ_i = 0$이면 maximal margin classifier와 같다.

APPENDIX

### 판서 모아보기 · 녹음 타임라인
