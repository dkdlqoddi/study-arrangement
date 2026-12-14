<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 핵심 개념 한 장 요약표 모음 (4/4)

> 원본: `docs/week*/study_guide_*.md` · 변환 방식: compiled · 생성일: 2026-12-14 · 11개 차시
> [◀ 이전 부분](summary_tables_part03.md) · [주차 인덱스](../../INDEX.md) · [전체 인덱스](../../INDEX.md)
> AI용 전체 URL — 이전 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/summary_tables_part03.md · 허브 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt

---
## 11차시 (2026-11-18) — Ch8 트리 기반 방법(회귀·분류 트리, 가지치기, 배깅·OOB, 랜덤포레스트, 부스팅, 변수 중요도·XAI) · Ch9 SVM 1부(초평면, maximal margin, support vector classifier, feature expansion)

_출처: [study_guide_summary_part01.md](../week11_20261118/study_guide_summary_part01.md) · [주차 인덱스](../week11_20261118/README.md)_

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


## 12차시 (2026-11-25) — SVM 2부(primal → dual, 내적만 필요한 이유, KKT, 커널 트릭, 다중클래스, hinge loss + ridge) · Ch10 딥러닝(신경망·CNN·RNN·SGD·double descent) · Dropout·입력 잡음 = ridge 증명

_출처: [study_guide_summary_part01.md](../week12_20261125/study_guide_summary_part01.md) · [주차 인덱스](../week12_20261125/README.md)_

### 4-1. 한 장 요약 노트

**① SVM · 커널**

- 코딩 $y_i\in\{+1,-1\}$, $f(x)=\beta_0+\beta^\top x$, 정분류 ⇔ $y_if(x_i)>0$, 점–초평면 거리 $=y_if(x_i)/\|\beta\|$.
- MMC primal: $\max M$ s.t. $\|\beta\|=1,\ y_if(x_i)\ge M$ ⇔ $\min\frac12\|w\|^2$ s.t. $y_i(w^\top x_i+b)\ge1$ (마진 $=1/\|w\|$).
- Lagrangian: $L=\frac12\|w\|^2-\sum_i\alpha_i\big[y_i(w^\top x_i+b)-1\big]$, $\alpha_i\ge0$.
- Stationarity: $w=\sum_i\alpha_iy_ix_i$, $\ \sum_i\alpha_iy_i=0$. → $w$는 데이터의 span 안.
- Dual: $\max_\alpha\sum_i\alpha_i-\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\langle x_i,x_j\rangle$ s.t. $\alpha_i\ge0,\ \sum\alpha_iy_i=0$ — **Gram 행렬(내적)만 필요**. 강쌍대성 $p^*=d^*$.
- KKT 상보성: $\alpha_i[y_i(w^\top x_i+b)-1]=0$ → $\alpha_i>0$은 마진 위의 **support vector**뿐.
- 예측: $f(x)=\sum_{i\in S}\alpha_iy_i\langle x_i,x\rangle+b$ → 커널 $K(x_i,x)=\langle\phi(x_i),\phi(x)\rangle$로 치환 = **커널 트릭**.
- 커널: 선형 $\langle x,x'\rangle$ · 다항 $(1+\langle x,x'\rangle)^d$ (기저 $\binom{p+d}{d}$개) · radial $\exp(-\gamma\|x-x'\|^2)$ (무한 차원, 기본값).
- SVC: slack $\epsilon_i$, budget C (C↑ → 마진↑, SV↑, 분산↓ 편향↑). = **hinge loss + ridge**: $\sum\max(0,1-y_if(x_i))+\lambda\|\beta\|^2$.
- 다중클래스: OVA K개(최대 $\hat f_k$) / OVO $\binom K2$개(다수결) — K가 크지 않으면 OVO.

**② 딥러닝**

- 단층: $f(X)=\beta_0+\sum_k\beta_kg(w_{k0}+\sum_jw_{kj}X_j)$ — 파생 특징 $A_k$의 선형회귀. g가 선형이면 선형회귀로 붕괴.
- 활성함수: sigmoid $1/(1+e^{-z})$ ($\sigma'\le1/4$ → 기울기 소실), ReLU $\max(0,z)$ (양수에서 기울기 1).
- 모수 수 $=\sum_\ell(d_{\ell-1}+1)d_\ell$ — MNIST 784–256–128–10: **235,146**.
- softmax $f_m=e^{Z_m}/\sum_\ell e^{Z_\ell}$, cross-entropy $-\sum_i\sum_my_{im}\log f_m(x_i)$, one-hot.
- CNN: convolution(필터와 내적, $n-k+1$) + pooling(2×2 max, 1/4, 위치 불변) 반복 → flatten → softmax. 필터 = 학습되는 모수, 위치마다 공유.
- RNN: $A_\ell=g(W X_\ell+U A_{\ell-1})$, $O_\ell=\beta_0+\beta^\top A_\ell$, 같은 W, U, B 공유. 모수 $K(p+1)+K^2+(K+1)$. LSTM = 장기 기억.
- 성적표: MNIST NN+dropout 1.8% · IMDB lasso 88% ≈ LSTM 87% > RNN 76% · NYSE AR(5) R² 0.41 ≈ RNN 0.42.
- 언제 DL? **signal-to-noise ratio 높고** 데이터 클 때. 아니면 단순 모형(Occam's razor, 해석).
- 적합: $\theta^{t+1}=\theta^t-\rho\nabla R(\theta^t)$, 역전파 = 연쇄법칙, SGD 미니배치, epoch $=n/\text{batch}$ (MNIST 60K/128 ≈ 469).
- Double descent: d < n 고전 U자 → d = n 폭발 → d > n 최소 노름 해로 다시 하강.

**③ 규제 = ridge**

- Ridge: $\hat\beta=(X^\top X+\lambda I)^{-1}X^\top y$.
- Dropout(탈락 확률 q, 남은 값 ×1/(1−q)): $\mathbb{E}\|y-\tilde X\beta\|^2=\|y-X\beta\|^2+\frac{q}{1-q}\beta^\top D\beta$, $D=\operatorname{diag}(\sum_ix_{ij}^2)$ → $\hat\beta=(X^\top X+\frac q{1-q}D)^{-1}X^\top y$. 표준화($\sum_ix_{ij}^2=n$)면 $\lambda=n\frac q{1-q}$.
- 입력 잡음 $\tilde x_i=x_i+\varepsilon_i$, $\varepsilon_i\sim(0,\sigma^2I)$: $\mathbb{E}\|y-\tilde X\beta\|^2=\|y-X\beta\|^2+n\sigma^2\|\beta\|^2$ → $\lambda=n\sigma^2$.
- 핵심 원리: 교차항은 기댓값 0(잡음 평균 0), 남는 건 잡음의 **분산 항** = penalty.
- 대응: $\sigma^2\leftrightarrow q/(1-q)$. q = 0.5면 $q/(1-q)=1$.


## 13차시 (2026-12-02) — Ch10 딥러닝 정리(신경망·CNN·RNN·역전파·정규화 요령·double descent) · Ch11 생존분석(중도절단, S(t)·h(t), Kaplan–Meier, log-rank, Cox PH, partial likelihood, C-index) · Ch13 다중검정(FWER·Bonferroni·Holm·FDR·BH·permutation)

_출처: [study_guide_summary_part01.md](../week13_20261202/study_guide_summary_part01.md) · [주차 인덱스](../week13_20261202/README.md)_

### 공식 요약 & 자주 틀리는 포인트

세 챕터의 핵심 식만 모았습니다. 각 카드의 의미를 말로 설명할 수 있으면 합격선입니다. (인쇄하면 이 부분이 한 장짜리 정리본이 됩니다)

#### Ch10 Deep Learning

###### 단일 은닉층 신경망

$$
f(X)=\beta_0+\sum_{k=1}^{K}\beta_k\,g\Big(w_{k0}+\sum_{j=1}^{p}w_{kj}X_j\Big)
$$

g 선형 → X의 선형모형으로 붕괴

###### 활성화 함수

$$
\text{sigmoid } g(z)=\frac{1}{1+e^{-z}},\qquad \text{ReLU } g(z)=\max(0,z)
$$

###### Softmax & cross-entropy

$$
f_m(X)=\frac{e^{Z_m}}{\sum_{\ell}e^{Z_\ell}},\qquad -\sum_i\sum_m y_{im}\log f_m(x_i)
$$

###### 파라미터 수 (완전연결)

$$
(p+1)K_1+(K_1+1)K_2+(K_2+1)M
$$

MNIST 784→256→128→10 = 235,146 (+1 = bias)

###### Convolution 출력 크기 · Pooling

$$
\text{output}=\frac{n-f}{s}+1
$$

2×2 max pool → 가로·세로 1/2 (원소 1/4), locational invariance

###### RNN (가중치 공유)

$$
A_{\ell k}=g\Big(w_{k0}+\sum_j w_{kj}X_{\ell j}+\sum_s u_{ks}A_{\ell-1,s}\Big),\quad O_\ell=\beta_0+\sum_k\beta_kA_{\ell k}
$$

###### 경사하강법

$$
\theta^{t+1}\leftarrow\theta^{t}-\rho\,\nabla R(\theta^{t})
$$

ρ = learning rate, 비볼록 → 초기값 따라 local min

###### Backpropagation (chain rule)

$$
\frac{\partial R_i}{\partial\beta_k}=-(y_i-f)\,g(z_{ik}),\qquad \frac{\partial R_i}{\partial w_{kj}}=-(y_i-f)\,\beta_k\,g'(z_{ik})\,x_{ij}
$$

###### SGD · Dropout

$$
\text{epoch}=\frac{n}{\text{minibatch}}\ \text{updates},\qquad \text{dropout 보정}=\frac{1}{1-\phi}
$$

60,000/128 ≈ 469. dropout·augmentation·early stopping ≈ ridge

#### Ch11 Survival Analysis

###### 관측 데이터 (n × 2)

$$
Y=\min(T,C),\qquad \delta=1(T\le C)
$$

δ=1 사건 관측, δ=0 censored (T > Y)

###### 생존함수 · 위험함수

$$
S(t)=\Pr(T\gt t),\qquad h(t)=\lim_{\Delta t\to0}\frac{\Pr(t\lt T\le t+\Delta t\mid T\gt t)}{\Delta t}
$$

###### f, S, h 관계

$$
h(t)=\frac{f(t)}{S(t)},\qquad S(t)=\exp\Big(-\int_0^t h(u)\,du\Big)
$$

상수 hazard λ → S(t)=e^{−λt}, 중앙값 ln2/λ

###### Kaplan–Meier

$$
\hat S(d_k)=\prod_{j=1}^{k}\frac{r_j-q_j}{r_j}
$$

r = risk set 크기, q = 사망 수. censoring은 곡선을 떨어뜨리지 않음

###### Log-rank 통계량

$$
W=\frac{\sum_k\big(q_{1k}-\frac{q_k}{r_k}r_{1k}\big)}{\sqrt{\sum_k\frac{q_k(r_{1k}/r_k)(1-r_{1k}/r_k)(r_k-q_k)}{r_k-1}}}\ \approx N(0,1)
$$

###### Cox PH 모형

$$
h(t\mid x)=h_0(t)\exp\Big(\sum_j x_j\beta_j\Big),\qquad \mathrm{HR}=e^{\beta}
$$

절편 없음 (h₀에 흡수), semi-parametric, HR은 t와 무관

###### Cox의 생존곡선

$$
S(t\mid x)=S_0(t)^{\exp(x\beta)}
$$

PH 성립 → 생존곡선이 교차하지 않음

###### Partial likelihood

$$
PL(\beta)=\prod_{i:\delta_i=1}\frac{\exp(x_i\beta)}{\sum_{i':y_{i'}\ge y_i}\exp(x_{i'}\beta)}
$$

h₀(yᵢ)가 분자·분모에서 소거. 동점: Breslow / Efron(기본) / Exact

###### 검정·신뢰구간

$$
z=\frac{\hat\beta}{\mathrm{SE}},\quad \text{Wald}=z^2,\quad 95\%\ \text{CI for HR}=e^{\hat\beta\pm1.96\,\mathrm{SE}}
$$

LRT ≈ Wald ≈ Score (점근 동치), Score = log-rank (단일 이진 x)

###### 정규화 Cox

$$
-\log PL(\beta)+\lambda P(\beta)
$$

lasso Σ|β|, ridge Σβ². glmnet(family="cox"), CV는 fold 크게

###### Harrell's C-index

$$
C=\frac{\sum_{y_i\gt y_{i'}}I(\hat\eta_{i'}\gt\hat\eta_i)\,\delta_{i'}}{\sum_{y_i\gt y_{i'}}\delta_{i'}}
$$

먼저 사건(δ=1) 난 쪽의 위험점수가 더 높은 쌍의 비율. 0.5 = 무작위

###### Weibull형 (모수적 대안, 칠판)

$$
h_0(t)=\alpha t^{\gamma}\ \Rightarrow\ h(t\mid x)=\alpha t^{\gamma}e^{x\beta}
$$

h₀를 지정 → 맞으면 효율적, 틀리면 편향 (trade-off)

#### Ch13 Multiple Testing

###### Two-sample t

$$
T=\frac{\hat\mu_t-\hat\mu_c}{s\sqrt{\frac{1}{n_t}+\frac{1}{n_c}}}
$$

T=2.33 → 양측 p ≈ 0.02

###### FWER

$$
\mathrm{FWER}=\Pr(V\ge1)=1-(1-\alpha)^m\ \ (\text{독립, 모든 }H_0\text{ 참})
$$

α=0.05: m=10 → 0.40, m=20 → 0.64, m=100 → 0.99

###### Bonferroni

$$
\text{reject } H_{0j}\ \text{if}\ p_j\lt\frac{\alpha}{m}\ \Rightarrow\ \mathrm{FWER}\le\alpha
$$

###### Holm (step-down)

$$
L=\min\Big\{j:\ p_{(j)}\gt\frac{\alpha}{m+1-j}\Big\},\ \ \text{reject } p_j\lt p_{(L)}
$$

###### FDR

$$
\mathrm{FDR}=E\Big(\frac{V}{R}\Big)
$$

기각한 것 중 거짓의 (기대) 비율

###### Benjamini–Hochberg (step-up)

$$
L=\max\Big\{j:\ p_{(j)}\lt\frac{qj}{m}\Big\},\ \ \text{reject } p_j\le p_{(L)}
$$

###### Permutation p-value

$$
p=\frac{1}{B}\sum_{b=1}^{B}1\big(|T^{*b}|\ge|T|\big)
$$

###### GWAS genome-wide significance

$$
\frac{0.05}{10^{6}}=5\times10^{-8}
$$

≈ 100만 개 독립 검정에 대한 Bonferroni

#### ⚠️ 자주 틀리는 포인트

| 헷갈리는 것 | 정확히는 |
| --- | --- |
| hazard = 확률? | 아니다. **순간 위험률(rate)** — 1보다 클 수 있음. $h(t)\Delta t$ 가 근사 확률. |
| censored 관측은 KM 곡선을 떨어뜨린다? | 아니다. 사망 시점에서만 떨어짐. censoring은 **이후 risk set에서 빠질 뿐**. |
| S(20)를 "20개월 넘게 관측된 비율"로? | censored를 사망 취급 → **과소추정** (55% vs KM 71%). |
| Cox 모형의 절편 | 없다 — baseline hazard $h_0(t)$에 흡수. |
| HR = 2 이면 사망확률 2배? | 매 순간의 **hazard가 2배**. 생존확률은 $S_0(t)^2$. |
| log-rank와 Cox score test | 단일 이진 공변량이면 **정확히 같음**. LRT·Wald는 점근적으로 같음. |
| Cox에서 LOOCV | held-out에 risk set이 없어 partial likelihood 계산 불가 → **큰 fold**, C-index·deviance로 평가. |
| C-index에서 censored가 먼저인 쌍 | 비교 불가 → 제외 ($\delta_{i'}=1$인 쌍만). |
| p-value = H₀가 참일 확률? | 아니다. **H₀가 참이라는 가정 하에서** 이만큼 극단적인 결과가 나올 확률. |
| Holm과 BH의 L | Holm = **min**(처음 실패에서 멈춤, step-down), BH = **max**(기준선 아래 가장 큰 j, step-up). |
| Bonferroni vs Holm | 둘 다 FWER ≤ α, Holm이 항상 같거나 더 많이 기각 → Holm이 낫다. |
| FWER vs FDR | FWER = 하나라도 틀릴 확률(엄격), FDR = 기각 중 틀린 비율(관대, 탐색용). |
| Dropout 보정 | 남은 가중치 × $1/(1-\phi)$. |
| Data augmentation | noise는 **x에만**, y(라벨)는 그대로. |
| g가 선형인 신경망 | 층을 쌓아도 **선형모형**. |

PRACTICE · 손으로 풀어 보기
