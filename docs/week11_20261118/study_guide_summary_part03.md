<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 11차시 학습자료 (HTML 학습자료 변환본) (3/4)

> 원본: `machine_learning_for_health_science/20261118/ML4HS_20261118_study_guide.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 674개
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님). 수식은 HTML 렌더링에서 TeX로 복원한 근사입니다.
> [◀ 이전 부분](study_guide_summary_part02.md) · [다음 부분 ▶](study_guide_summary_part04.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
### 2.8 클래스가 3개 이상일 때 — OVA vs OVO (다음 시간 예습)

[그림: Ch9 · 22 SVMs: more than 2 classes?]

|  | OVA (One versus All) | OVO (One versus One) |
| --- | --- | --- |
| 적합하는 분류기 수 | $K$개: 클래스 $k$ vs 나머지 | $\binom{K}{2}$개: 모든 쌍 |
| 새 관측치 $x^∗$ 분류 | $\hat{f}_k(x^∗)$가 가장 큰 클래스 | 쌍별 대결에서 가장 많이 이긴 클래스 |

어느 쪽? $K$가 너무 크지 않으면 **OVO**.

### 2.9 SVM vs 로지스틱 회귀 — hinge loss (다음 시간 예습)

[그림: Ch9 · 23 Support Vector versus Logistic Regression?]

$f(X) = β_0 + β_1X_1 + ⋯ + β_pX_p$일 때 support vector classifier의 최적화 문제는 **loss + penalty** 꼴로 다시 쓸 수 있습니다.

$$
\operatorname{minimize}_{β_0,β_1,…,β_p} \{ \underbrace{∑_{i=1}^n \max [0, 1 − y_if(x_i)]}_{\text{hinge loss}} + \underbrace{λ ∑_{j=1}^p β_j^2}_{\text{ridge penalty}} \}
$$

- **Hinge loss**: $y_if(x_i) ≥ 1$(margin 바깥 올바른 쪽)이면 손실이 **정확히 0** → 그런 점은 해에 영향 없음 = **support vector만 중요**하다는 사실의 다른 표현.
- 로지스틱 회귀의 손실(음의 로그우도) $\log (1 + e^{−y_if(x_i)})$과 모양이 매우 비슷하다(정확히 0이 되지는 않음).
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

선형 분리 가능한 훈련 데이터 $\{(x_i, y_i)\}_{i=1}^n, x_i ∈ \mathbb{R}^d, y_i ∈ \{−1, +1\}$. 분류기 $f(x) = w^⊤x + b, \hat{y} = \operatorname{sign} f(x)$. 점 $i$의 거리 $d_i = \frac{y_i(w^⊤x_i + b)}{∥w∥}$, margin $γ = \min _i d_i$.

[그림: 보충 · 3 The primal optimization problem]

[그림: 보충 · 4 Introduce Lagrange multipliers]

##### Step 2. Primal 문제

1. margin 최대화: $\max_{w,b} \min_i \frac{y_i(w^⊤x_i + b)}{∥w∥}$
2. 스케일 고정: $(w, b)$를 상수배 해도 hyperplane은 같으므로 가장 가까운 점에서 $\min _i y_i(w^⊤x_i + b) = 1$로 둔다 → $γ = 1/∥w∥$.
3. $1/∥w∥$ 최대화 = $\frac{1}{2}∥w∥^2$ 최소화 → **convex quadratic program**:
   

$$
\min_{w,b} \frac{1}{2}∥w∥^2 \quad \text{s.t.} \quad y_i(w^⊤x_i + b) ≥ 1, i = 1, … , n
$$

##### Step 3. Lagrangian과 쌍대(dual)

제약(훈련점)마다 multiplier $α_i ≥ 0$ 하나씩:

$$
L(w, b, α) = \frac{1}{2}∥w∥^2 − ∑_{i=1}^n α_i[y_i(w^⊤x_i + b) − 1]
$$

- Primal: $p^∗ = \min _{w,b} \max _{α≥0} L$ — 안쪽 max는 $(w, b)$가 제약을 만족하면 $\frac{1}{2}∥w∥^2$, 아니면 $+∞$.
- Dual: $d^∗ = \max _{α≥0} \min _{w,b} L$ — 목적함수가 convex이고 제약이 affine이므로 **strong duality**($p^∗ = d^∗$)가 성립 → $w, b$에 대해 먼저 최소화해도 된다.

[그림: 보충 · 5 Stationarity pins w to the data]

[그림: 보충 · 6 Substitute w back into L]

##### Step 4. 정상성(stationarity) 조건

$$
\begin{aligned} \frac{∂L}{∂w} & = w − ∑_i α_iy_ix_i = 0 & & ⇒ \quad w = ∑_{i=1}^n α_iy_ix_i \\ \frac{∂L}{∂b} & = − ∑_i α_iy_i = 0 & & ⇒ \quad ∑_{i=1}^n α_iy_i = 0 \end{aligned}
$$

**최적의 $w$는 훈련점들의 가중합**이다. 이제부터 모든 $w^⊤x$는 데이터 점들 사이의 내적의 합이 된다.

##### Step 5. 대입

$$
L = \underbrace{\frac{1}{2}∥w∥^2}_{(1)} − \underbrace{∑_i α_iy_iw^⊤x_i}_{(2)} − \underbrace{b ∑_i α_iy_i}_{(3)} + ∑_i α_i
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
\begin{aligned} & \max_α ∑_{i=1}^n α_i − \frac{1}{2} ∑_{i=1}^n ∑_{j=1}^n α_iα_jy_iy_j⟨x_i, x_j⟩ \\ & \text{s.t.} α_i ≥ 0 (i = 1, … , n), \quad ∑_{i=1}^n α_iy_i = 0 \end{aligned}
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

1. $w = w_∥ + w_⊥$, $w_∥ ∈ \operatorname{span} \{x_i\}$, $w_⊥^⊤x_i = 0$으로 분해.
2. 제약은 $w_⊥$를 무시한다: $y_i(w^⊤x_i + b) = y_i(w_∥^⊤x_i + b)$.
3. 목적함수만 그 값을 치른다: $∥w∥^2 = ∥w_∥∥^2 + ∥w_⊥∥^2 ≥ ∥w_∥∥^2$.

→ 최적에서는 $w_⊥ = 0$, 즉 $w^∗ ∈ \operatorname{span} \{x_1, … , x_n\}$. 내적 형태는 $∥w∥$를 최소화한다는 사실만으로 따라나온다.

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
| 분류 오류율 | $E = 1 − \max _k \hat{p}_{mk}$ | 트리 키우기엔 둔감 |
| Gini index | $G = ∑_{k=1}^K \hat{p}_{mk}(1 − \hat{p}_{mk})$; 이진: $2p(1 − p)$ | node purity, 최대 0.5 ($p = \frac{1}{2}$) |
| Cross-entropy (deviance) | $D = − ∑_{k=1}^K \hat{p}_{mk} \log \hat{p}_{mk}$ | Gini와 수치적으로 비슷 |
| Bagging | $\hat{f}_{\text{bag}}(x) = \frac{1}{B} ∑_{b=1}^B \hat{f}^{∗b}(x)$ (분류: 다수결) | 평균 → variance ↓ |
| 평균의 분산 (독립) | $\operatorname{Var} (\bar{Z}) = σ^2/B$ | 판서 ④ |
| 평균의 분산 (상관 $ρ$) | $\operatorname{Var} (\bar{Z}) = ρσ^2 + \frac{1 − ρ}{B}σ^2$ | $B → ∞$여도 $ρσ^2$가 남음 → RF가 $ρ$를 낮춤 (판서 ⑥) |
| OOB 비율 | $P(i \notin \text{bootstrap}) = (1 − \frac{1}{n})^n → e^{−1} ≈ 0.368$ | 트리마다 약 1/3이 OOB |
| Random forest | 분할마다 $m ≈ \sqrt{p}$개 변수만 후보 | $m = p$이면 bagging |
| Boosting 업데이트 | $\hat{f}(x) ← \hat{f}(x) + λ\hat{f}^b(x), \quad r_i ← r_i − λ\hat{f}^b(x_i)$ | 잔차에 작은 트리를 천천히 |
| Boosting 최종 모형 | $\hat{f}(x) = ∑_{b=1}^B λ\hat{f}^b(x)$ | 판서 ⑦ |
| Hyperplane | $β_0 + β_1X_1 + ⋯ + β_pX_p = 0$ | $β$ = normal vector |
| 점–평면 거리 | $\frac{∣β_0 + β^⊤x∣}{∥β∥}$ | $∥β∥ = 1$이면 $∣f(x)∣$ |
| Maximal margin | $\max M \text{s.t.} ∑ β_j^2 = 1, y_if(x_i) ≥ M$ | ⇔ $\min \frac{1}{2}∥w∥^2 \text{s.t.} y_i(w^⊤x_i + b) ≥ 1$ |
| Support vector classifier | $y_if(x_i) ≥ M(1 − ϵ_i), ϵ_i ≥ 0, ∑ ϵ_i ≤ C$ | slack + budget |
| 내적 표현 | $f(x) = β_0 + ∑_{i∈\mathcal{S}} \hat{α}_i⟨x, x_i⟩$ | support vector만 $\hat{α}_i \not = 0$ |
| Kernel SVM | $f(x) = β_0 + ∑_{i∈\mathcal{S}} \hat{α}_iK(x, x_i)$ | 내적 → kernel |
| Polynomial kernel | $K(x_i, x_{i^′}) = (1 + ∑_j x_{ij}x_{i^′j})^d$ | $\binom{p+d}{d}$개 기저 |
| Radial kernel | $K(x_i, x_{i^′}) = \exp ( − γ ∑_j(x_{ij} − x_{i^′j})^2)$ | 무한 차원, 국소적; $γ ↑$ 유연 |
| Hinge loss + ridge | $∑_i \max [0, 1 − y_if(x_i)] + λ ∑_j β_j^2$ | SVM = loss + penalty |
| Dual (MMC) | $\max _α ∑ α_i − \frac{1}{2} ∑_{i,j} α_iα_jy_iy_j⟨x_i, x_j⟩, α_i ≥ 0, ∑ α_iy_i = 0$ | 데이터는 Gram matrix로만 |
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
