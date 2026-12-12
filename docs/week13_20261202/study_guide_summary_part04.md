<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 13차시 학습자료 (HTML 학습자료 변환본) (4/6)

> 원본: `machine_learning_for_health_science/20261202/20261202_study_guide.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 522개 · 객관식 49문항 · 플래시카드 56장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님).
> [◀ 이전 부분](study_guide_summary_part03.md) · [다음 부분 ▶](study_guide_summary_part05.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
#### 교수님이 특히 강조한 것 Top 14

반복해서 말하거나 “양보할 수 없다 · 치명적 · 무조건”처럼 강하게 표현한 내용 순서입니다. 각 항목 끝 링크 = 본문 위치.

1. **생존분석은 의료보건의 핵심 모델** — “단일 모델 가운데 의료보건 영역에서 가장 중요한 게 survival”, 모르면 “진짜 치명적인 약점”. 실제 연구에서 가장 어려운 것은 time zero·outcome·노출의 정의. 11.1
2. **hazard는 “양보할 수 없는” 개념** — 순간 사망 **율**(intensity)이지 확률이 아니다. ‘위험률’ 번역 때문에 risk와 헷갈리지 말 것. HR = e^β는 시간과 무관한 비(PH 가정). 11.3 11.7
3. **censoring을 버리지 않는다 — (Y, δ)** — outcome이 2차원. KM·log-rank·Cox는 모두 non-informative censoring 가정 위에 있고, 부작용으로 잠적한 자발적 이탈은 이를 깬다. 11.2
4. **KM과 log-rank의 원리** — KM: 사건 시점마다 risk set 기준으로 곱한다, censoring은 떨어지는 폭에만 영향. log-rank: “t-test의 survival 버전”, 교차하는 곡선에서는 상쇄되어 약하다. 11.4 11.5
5. **log-rank = Cox의 score test** — 그래서 교수님은 log-rank를 따로 안 하고 Cox를 돌린다. LRT·Wald·Score “3대장”은 표본이 크면 같아진다. 11.6
6. **Cox PH = semi-parametric** — h_0(t)를 정하지 않아 분포 가정 없이 β를 구한다(PH만 맞으면 일치추정). Weibull 등 모수 모형은 맞으면 더 정확, 틀리면 편향 — trade-off. 11.7 11.8
7. **partial likelihood = survival의 loss function** — “누가 죽었는지”의 조건부 확률의 곱, h_0 소거. 학습·정규화(−log PL + λ)·평가(held-out PL) 모두 여기서 출발. 11.8 11.10
8. **survival ML의 큰 그림** — loss = PL + regularization, 평가 = C-index(→ Uno’s C). LOOCV 불가, fold마다 사건이 충분해야. “무엇을 maximize/minimize하는지가 제일 궁금해야 한다.” 11.10 11.11 11.12
9. **HR 논쟁과 immortal time bias** — HR은 인과 효과 측도가 아니다 → survival curve로 비교(Cox는 버리지 않음). 이식군 vs 비이식군 같은 단순 비교는 immortal time bias → time-dependent covariate. 11.7 11.12
10. **딥러닝 = 설명변수를 스스로 만드는 모형** — 비선형 g가 핵심(선형이면 “새로운 게 아무것도 없다”), 마지막 층은 선형회귀. 대가는 해석의 어려움(XAI). 10.1
11. **정규화는 하나의 원리** — early stopping·입력 noise·augmentation·slow learning·dropout — “결과적으로 loss function을 regularization하는 것” (ridge와 연결). 10.8
12. **딥러닝이 늘 이기지는 않는다** — tabular 데이터, 낮은 SNR, 작은 표본에서는 전통 모형과 접전 — Occam’s razor. 10.6
13. **FWER vs FDR — Ch13의 결론** — “필요한 얘기는 FDR과 FWER 정도의 개념.” FWER = 하나라도 잘못 기각할 확률(Bonferroni: p × m), FDR = 기각한 것 중 틀린 비율(BH). 유전체 연구의 역사: FWER → FDR → FWER → 5×10⁻⁸. 13.2 13.3 13.5
14. **p-value는 귀무가설 하에서** — p-value를 구하는 분포 = 귀무가설 하의 통계량 분포. bootstrap 꼬리 확률은 “100% 틀린” 방법, 귀무분포가 필요하면 permutation. 13.1 13.6

#### 교수님 말투로 보는 우선순위

**🟢 “새로운 건 없다” — 이미 아는 것의 재포장**

기존 지식에 연결해 빠르게 정리

- MNIST 분류도 결국 loss function minimize — “새로운 건 없다” (녹음① 06:35~)
- 활성화 g가 선형이면 전부 선형회귀 — “새로운 게 아무것도 없는 거죠” (녹음① 05:38~)
- S(t) = 1 − CDF — “새로운 건 없습니다” (녹음② 04:14~)
- log-rank의 분모 = Bernoulli 분산 + finite-sample correction — “어려운 게 없습니다” (녹음② 19:28~)
- Cox lasso = PL 뒤에 λΣ|β| — “2010년대엔 제일 높은 논문, 지금 쓰면 안 봐줘요” (녹음② 47:24~)
- Bonferroni = p × m (⟺ p < α/m) (녹음③ 41:46~)

**🔴 “양보할 수 없다 · 치명적” — 반드시 설명할 수 있어야**

정의·해석을 말로 설명하는 연습

- survival을 모르면 “진짜 치명적인 약점” (녹음① 42:42~)
- hazard: “제가 양보할 수 없는 게 … 무조건 이해해야 돼요” (녹음② 24:00~)
- censoring 가정(non-informative)과 그 위배 사례 (녹음② 00:00~)
- log-rank = Cox score test, 교차하는 곡선의 함정 (녹음② 20:24~, 38:27~)
- partial likelihood의 아이디어와 “loss로서의 PL” (녹음② 41:36~, 녹음③ 03:10~)
- C-index의 정의와 censoring 쌍 처리 (녹음③ 22:17~)
- immortal time bias (녹음③ 29:58~)
- FWER vs FDR의 개념 차이 (녹음③ 41:18~)

#### 교수님이 수업 중 던진 질문 — 스스로 답해 보기

먼저 소리 내어 답해 본 뒤 ▸ 를 눌러 확인하세요. 시험에서 서술형으로 나오기 좋은 질문들입니다.

녹음① 37:48 · 19:11 **Early stopping은 왜 ridge regression의 효과를 가지게 되나? (교수님: GPT·Claude에 이렇게 물어보라)**

**▸ 답 보기**

선형회귀를 β = 0에서 시작해 경사하강법으로 t번 돌리면, $X$의 특잇값 방향 j마다 계수가 $1-(1-\rho d_j^2)^t$만큼만 반영된다. ridge의 축소 비율 $d_j^2/(d_j^2+\lambda)$와 같은 모양 — 작은 특잇값(잡음) 방향은 천천히 배우므로 일찍 멈추면 그 방향이 축소된다. 대략 $\lambda\approx1/(\rho t)$. 10.8

녹음① 48:08 · 19:21 **암 연구라고 하면 보통 time zero는 뭘까요?**

**▸ 답 보기**

진단 시점 또는 수술 시점 등 — **연구 목적에 따라** 정한다. 정의가 달라지면 결과가 달라지고, 이것이 실제 연구에서 가장 어려운 부분. 11.1

녹음① 52:35 · 19:26 **타이어 수명이 10년이라면 실험을 10년 동안 했다는 뜻인가요?**

**▸ 답 보기**

아니다. 소비자 보고 데이터는 selection bias가 있어, 회사는 **가속 수명 실험**을 한다 — 사포 위에서 타이어를 돌리고(1개월 → ×100 같은 환산 공식), 형광등은 강한 전압을 흘린다. 수명 데이터 분석도 survival analysis와 똑같다. 11.2

녹음② 20:54 · 20:03 **통계에서 테스트가 보통 세 종류가 있는데, 세 종류 다 알고 있나요?**

**▸ 답 보기**

Likelihood ratio test($-2\log$ 우도비 ~ χ²), Wald test($\hat\beta/\mathrm{SE}$), Score test(귀무가설 하의 기울기 이용). 표본이 크면 점근적으로 같고, Cox의 score test는 log-rank test와 **정확히** 같다. 11.6

녹음② 31:38 · 20:14 **non-parametric과 parametric이 섞여 있으면 뭐라 그러죠?**

**▸ 답 보기**

**semi-parametric**. Cox PH의 h_0(t)는 형태를 정하지 않고(비모수), $e^{x\beta}$는 모수적 → 분포 가정이 없어 robust. 11.7

녹음② 39:28 · 20:22 **두 생존곡선이 크게 다르지만 교차한다. 그럼 저렇게 생기면(log-rank는)?**

**▸ 답 보기**

기각하지 못할 수 있다 — 앞쪽에서는 (O − E)가 플러스, 뒤쪽에서는 마이너스라 합이 상쇄된다. 아이디어: 부호가 사라지게 제곱형 통계량을 쓴다. 교차 자체가 PH 위배의 대표 증상. 11.5

녹음② 46:49 · 20:29 **Cox 모형에서 lasso는 어떻게 쓰고, λ는 어떻게 정할까? LOOCV도 될까?**

**▸ 답 보기**

$-\log PL(\beta)+\lambda\sum_j|\beta_j|$를 최소화. λ는 교차검증으로 — 하지만 LOOCV는 안 된다: 한 명만 남기면 risk set이 성립하지 않아 partial likelihood가 정보를 갖지 못한다. fold마다 데이터와 사건이 충분해야 한다. 11.10

녹음② 48:57 · 20:31 **random survival forest나 boosting은 도대체 무엇을 maximize/minimize하면서 예측값을 구하지?**

**▸ 답 보기**

RSF는 노드를 나눌 때 두 자식 노드 사이의 **log-rank 통계량을 최대화**하는 분할을 고르고, 끝마디의 누적 hazard(Nelson–Aalen)로 예측한다. survival boosting(예: gbm의 coxph)과 DeepSurv는 **음의 log partial likelihood**를 loss로 쓴다. (교수님: 대부분 결국 partial likelihood를 최대화하는 형태) 11.12

녹음③ 04:07 · 20:43 **censoring된 test 데이터에서는 예측 성능을 어떻게 평가하나? 내가 예측한 것도 censoring 시키나요?**

**▸ 답 보기**

그건 “꿈같은 얘기”. 학습 데이터로 β를 구한 뒤 **test 데이터의 partial likelihood**를 계산해 큰 모델이 좋은 모델 — 다만 크기 해석이 어려워 **C-index**를 널리 쓴다. 11.8 11.11

녹음③ 08:30 · 20:48 **분포를 정하지 않는 Cox, 그럼 공짜일까요? 양수 분포의 대표는?**

**▸ 답 보기**

gamma, **Weibull** 등. $h_0(t)=\alpha t^{\gamma}$처럼 분포를 지정하면 맞을 때는 PL보다 훨씬 정확(효율적), 틀리면 β가 엉뚱한 곳으로 갈 수 있다 → trade-off. 11.8

녹음③ 14:31 · 20:54 **여러 명이 동시에 죽으면 그 시점의 likelihood는 어떻게 만들어야 될까요?**

**▸ 답 보기**

가능한 사망 순서(A → B, B → A …)의 확률을 모두 더한다(exact). 동시 사망이 10명이면 10!개의 항 → 그래서 Breslow(거친 근사)·Efron(기본값) 같은 근사가 필요. 11.9

녹음③ 18:33 · 20:58 **Publication 데이터에서 제일 중요한 변수는 뭘까요?**

**▸ 답 보기**

**posres**(결과가 유의했나). 유의하면 빨리 출간, 아니면 지연 — HR $e^{0.55}\approx1.74$. 사건이 ‘출간’이라 hazard가 큰 게 좋은 쪽. 11.9

녹음③ 25:01 · 21:04 **C-index를 계산할 때 어떤 문제가 생기죠? 둘 중 한 명이라도 censoring이면 다 버립니까?**

**▸ 답 보기**

아니다. 한 사람의 사건 시간이 다른 사람의 censoring 시간보다 앞서면 누가 먼저인지 확실하므로 쓴다. censoring이 먼저면 판단 불가 → 판단할 수 있는 모든 쌍으로 계산. 11.11

녹음③ 29:58 · 21:09 **간 이식을 받은 그룹과 안 받은 그룹을 비교해 누가 더 오래 사는지 보는 디자인은 뭐가 문제죠?**

**▸ 답 보기**

**immortal time bias** — 이식을 받으려면 그때까지 살아 있어야 하므로 이식군은 그 기간을 “먹고 들어가고”, 대기 중 사망자는 모두 비이식군으로 간다. 노출을 time-dependent covariate로 다루는 것이 한 방안. 11.12

녹음③ 35:33 · 21:15 **p-value를 구하는 분포의 이름이 뭐죠?**

**▸ 답 보기**

해당 통계량의 **귀무가설 하에서의 분포**(null distribution). 그래서 bootstrap 분포(데이터가 대립가설을 따르면 대립가설 하의 분포)의 꼬리 확률로 p-value를 구하면 틀린다 → permutation. 13.1 13.6

녹음③ 38:52 · 21:18 **결과표에서 V(잘못 기각한 수)와 S(옳게 기각한 수)는 볼 수 있다? 없다?**

**▸ 답 보기**

**없다**. 어느 가설이 진짜 귀무인지 모르므로 R(기각 수)과 m − R만 관측된다 → 그래서 FWER·FDR 같은 확률/기댓값으로 통제한다. 13.2

녹음③ 42:13 · 21:21 **Bonferroni: 0.05와 비교할 때 p-value에 뭘 곱해줘야 되죠?**

**▸ 답 보기**

가설 개수 **m**. $m\cdot p\lt0.05\iff p\lt0.05/m$ → FWER ≤ 0.05. 단 m이 크면 너무 보수적이라 “다 날아간다”. 13.3

녹음③ 46:41 · 21:26 **왜 FDR로 갔는지 알겠죠? 그런데 FDR로 갔더니 역사적으로 어떻죠?**

**▸ 답 보기**

FDR은 기각이 훨씬 많이 나온다. 그런데 재현이 안 되는 연구가 너무 많아져 다시 FWER로 → 너무 보수적 → 사회적 합의 p < 5×10⁻⁸(GWAS). 13.5

CHEAT SHEET · 시험 직전 10분 복습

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

### 계산 연습문제 (풀이 포함)

강의 예제와 같은 유형의 숫자를 바꾼 문제들입니다. 종이에 먼저 풀고 ▸ 풀이를 펼쳐 확인하세요. 계산기 위젯(KM, 다중검정)으로도 검산할 수 있습니다.

#### Ch10 Deep Learning

**문제 1. 파라미터 개수**

(a) MNIST 신경망 784 → 256 → 128 → 10 (모든 층에 bias 포함)의 파라미터 수는? (b) 입력 p = 10, 은닉 unit 5개, 출력 1개인 단일 은닉층 신경망의 파라미터 수는?

**▸ 풀이**

각 층마다 (입력 수 + 1) × (출력 unit 수). "+1"은 bias(절편).

(a) $(784+1)\times256+(256+1)\times128+(128+1)\times10=200{,}960+32{,}896+1{,}290=\mathbf{235{,}146}$

(b) $(10+1)\times5+(5+1)\times1=55+6=\mathbf{61}$

함정: bias를 빼면 (a)는 234,752 — 시험에서 "+1"을 잊지 마세요.

**문제 2. 활성화 함수가 선형이면? (교수님 질문, slide 3)**

$g(z)=z$일 때 단일 은닉층 신경망 $f(X)=\beta_0+\sum_k\beta_k g(w_{k0}+\sum_j w_{kj}X_j)$가 어떤 모형이 되는지 보이시오.

**▸ 풀이**

$$
f(X)=\beta_0+\sum_k\beta_k\Big(w_{k0}+\sum_j w_{kj}X_j\Big)=\underbrace{\Big(\beta_0+\sum_k\beta_k w_{k0}\Big)}_{\gamma_0}+\sum_j\underbrace{\Big(\sum_k\beta_k w_{kj}\Big)}_{\gamma_j}X_j
$$

→ $\gamma_0+\sum_j\gamma_jX_j$: **X의 선형회귀모형**. 은닉층을 여러 개 쌓아도 선형함수의 합성은 선형이므로 마찬가지. 비선형 g가 있어야 상호작용·비선형 효과를 표현할 수 있다.

**문제 3. Softmax**

출력층 값이 $Z=(Z_0,Z_1,Z_2)=(2,1,0)$일 때 각 클래스의 확률은?

**▸ 풀이**

$e^2=7.389,\ e^1=2.718,\ e^0=1$, 합 = 11.107.

$\Pr(Y=0)=7.389/11.107=\mathbf{0.665}$, $\Pr(Y=1)=2.718/11.107=\mathbf{0.245}$, $\Pr(Y=2)=1/11.107=\mathbf{0.090}$ (합 = 1)

Z에 같은 상수를 더해도 확률은 변하지 않는다(분자·분모에 같은 $e^c$가 곱해짐).

**문제 4. Convolution**

입력 $\begin{bmatrix}1&2&0\\3&1&1\\0&2&4\end{bmatrix}$에 필터 $\begin{bmatrix}1&0\\0&-1\end{bmatrix}$를 stride 1, 패딩 없이 적용한 결과는?

**▸ 풀이**

출력 크기 $(3-2)/1+1=2$ → 2×2. 각 위치에서 (왼쪽 위 × 1) + (오른쪽 아래 × (−1)):

- (1,1): $1\cdot1+2\cdot0+3\cdot0+1\cdot(-1)=0$
- (1,2): $2\cdot1+0\cdot0+1\cdot0+1\cdot(-1)=1$
- (2,1): $3\cdot1+1\cdot0+0\cdot0+2\cdot(-1)=1$
- (2,2): $1\cdot1+1\cdot0+2\cdot0+4\cdot(-1)=-3$

→ $\begin{bmatrix}0&1\\1&-3\end{bmatrix}$. 이 필터는 대각선 방향의 밝기 차이(변화)를 잡아낸다.

**문제 5. Max pooling**

$\begin{bmatrix}1&2&5&3\\3&0&1&2\\2&1&3&4\\1&1&2&0\end{bmatrix}$에 2×2 max pooling(겹치지 않게)을 적용하면?

**▸ 풀이**

왼쪽 위 {1,2,3,0} → 3, 오른쪽 위 {5,3,1,2} → 5, 왼쪽 아래 {2,1,1,1} → 2, 오른쪽 아래 {3,4,2,0} → 4.

→ $\begin{bmatrix}3&5\\2&4\end{bmatrix}$. 16개 → 4개(1/4). 블록 안에서 최댓값 위치가 바뀌어도 결과가 같다 = **locational invariance**. (위의 데모와 같은 행렬)

**문제 6. SGD와 dropout**

(a) n = 60,000, minibatch = 128일 때 1 epoch의 업데이트 횟수는? (b) dropout rate φ = 0.2이면 남은 unit의 가중치는 몇 배로 키우나?

**▸ 풀이**

(a) $60{,}000/128=468.75$ → 약 **469**번 (마지막 minibatch는 작음).

(b) $1/(1-\phi)=1/0.8=\mathbf{1.25}$배. (φ = 0.5면 2배)

#### Ch11 Survival Analysis

**문제 7. 데이터 표현 (Y, δ)**

진단 시점을 time zero로 하는 36개월 연구. 각 환자의 (Y, δ)는?
A: 14개월에 사망 · B: 연구 종료까지 생존 · C: 20개월에 이사하여 추적 소실 · D: 30개월에 사망

**▸ 풀이**

A = (14, 1), B = (36, 0) — administrative censoring, C = (20, 0) — loss to follow-up, D = (30, 1).

C는 "20+" (최소 20개월 생존)로 표기한다. C가 **건강이 나빠서** 이사를 갔다면 independent censoring 가정이 의심된다 — 교수님: "왜 도망갔을까를 아주 심각하게 고민해야 함".

**문제 8. Kaplan–Meier 손계산**

7명의 관측 시간(개월, +는 censored): `3, 4+, 6, 6, 8+, 10, 12+`. (a) KM 추정치 $\hat S(t)$를 구하라. (b) $\hat S(7)$과 "7개월 넘게 관측된 비율"을 비교하라. (c) 중앙 생존시간은?

**▸ 풀이**

| 사망 시점 $d_k$ | $r_k$ (직전 at risk) | $q_k$ | $(r_k-q_k)/r_k$ | $\hat S(d_k)$ |
| --- | --- | --- | --- | --- |
| 3 | 7 | 1 | 6/7 | 0.857 |
| 6 | 5 (4+ 제외) | 2 | 3/5 | 0.514 |
| 10 | 2 (8+ 제외) | 1 | 1/2 | 0.257 |

(a) $\hat S(t)=1\ (t\lt3),\ 0.857\ (3\le t\lt6),\ 0.514\ (6\le t\lt10),\ 0.257\ (t\ge10)$. 12+ 이후는 정의되지 않음(마지막이 censored라 0으로 떨어지지 않음).

(b) $\hat S(7)=0.514$. 단순 비율: Y > 7인 사람 = {8+, 10, 12+} = 3/7 = 0.429 → 4+를 사망처럼 취급해 **과소추정** (BrainCancer의 55% vs 71%와 같은 현상).

(c) $\hat S(t)\le0.5$가 처음 되는 시점 = **10개월**.

KM 계산기에서 "연습문제 8 (7명)" 버튼으로 확인할 수 있습니다.

**문제 9. Log-rank: 한 사망 시점의 기여**

어떤 사망 시점 $d_k$에서 그룹 1의 at risk $r_{1k}=10$, 그룹 2의 $r_{2k}=15$이고, 이 시점에 2명이 사망했는데 둘 다 그룹 1이었다. $E(q_{1k})$, $\mathrm{Var}(q_{1k})$, 관측 − 기대를 구하라.

**▸ 풀이**

$r_k=25,\ q_k=2$. $E(q_{1k})=\dfrac{q_k}{r_k}r_{1k}=\dfrac{2}{25}\times10=\mathbf{0.8}$

$\mathrm{Var}(q_{1k})=\dfrac{q_k(r_{1k}/r_k)(1-r_{1k}/r_k)(r_k-q_k)}{r_k-1}=\dfrac{2\times0.4\times0.6\times23}{24}=\mathbf{0.46}$

관측 − 기대 = 2 − 0.8 = **1.2**. 모든 사망 시점에서 이 값들을 더해 $W=\sum(O-E)/\sqrt{\sum\mathrm{Var}}$를 만든다. (이 시점 하나뿐이라면 $W=1.2/\sqrt{0.46}=1.77$, 양측 p ≈ 0.08)

**문제 10. h, S, Cox 생존곡선**

(a) hazard가 상수 $h(t)=0.1$/월이면 $S(12)$와 중앙 생존시간은? (b) Cox 모형에서 baseline 생존 $S_0(5)=0.8$, 어떤 환자의 HR = 2이면 이 환자의 $S(5\mid x)$는?

**▸ 풀이**

(a) $S(t)=\exp(-\int_0^t0.1\,du)=e^{-0.1t}$ → $S(12)=e^{-1.2}=\mathbf{0.301}$. 중앙값: $e^{-0.1t}=0.5\Rightarrow t=\ln2/0.1=\mathbf{6.93}$개월.

(b) $S(t\mid x)=S_0(t)^{\exp(x\beta)}=0.8^{2}=\mathbf{0.64}$. "HR = 2"는 생존확률이 반이 된다는 뜻이 아님에 주의 (0.8 → 0.4가 아니라 0.64).

**문제 11. Cox 계수 해석 (BrainCancer)**

ki의 계수 −0.05, HG glioma의 계수 2.15일 때 (a) ki가 1점, 10점 높을 때의 HR (b) HG glioma의 HR을 해석하라.

**▸ 풀이**

(a) 1점: $e^{-0.05}=\mathbf{0.951}$ → 매 시점의 사망 위험 약 5% 감소. 10점: $e^{-0.05\times10}=e^{-0.5}=\mathbf{0.607}$ → 약 39% 감소 (곱으로 누적: $0.951^{10}$).

(b) $e^{2.15}=\mathbf{8.58}$ → 다른 변수가 같을 때, 기준범주(meningioma) 대비 HG glioma 환자의 hazard가 약 8.6배.

**문제 12. R 출력 읽기 (slide 48)**

`coef = 0.4077, se(coef) = 0.3420` (sexMale). (a) HR (b) 95% 신뢰구간 (c) Wald 통계량 (d) `exp(-coef)`의 의미 (e) 결론은?

**▸ 풀이**

(a) $e^{0.4077}=\mathbf{1.503}$

(b) $e^{0.4077\pm1.96\times0.342}=(e^{-0.263},\,e^{1.078})=\mathbf{(0.769,\ 2.939)}$ — β의 CI를 먼저 만들고 지수를 취한다 (HR ± 1.96·SE가 아님!).

(c) $z=0.4077/0.342=1.192$, Wald $=z^2=\mathbf{1.42}$ (자유도 1인 χ²), p = 0.233.

(d) $e^{-0.4077}=0.665$ = 여성 대 남성의 HR (기준을 바꾼 것).

(e) CI가 1을 포함, p = 0.23 → 성별에 따른 생존 차이의 근거 없음. LRT 1.44, Score(=log-rank) 1.44도 모두 비슷 → 세 검정의 점근적 동치.

**문제 13. Partial likelihood 직접 최대화**

4명, $y_1\lt y_2\lt y_3\lt y_4$. A: $(y_1,\delta=1,x=0)$, B: $(y_2,\delta=1,x=1)$, C: $(y_3,\delta=0,x=1)$, D: $(y_4,\delta=1,x=0)$. 모형 $h(t\mid x)=h_0(t)e^{\beta x}$에서 (a) $PL(\beta)$를 쓰고 (b) $\hat\beta$를 구하라.

**▸ 풀이**

(a) 사건이 있는 시점마다 "risk set 중 바로 그 사람이 사건을 겪을 확률"($u=e^\beta$):

- $y_1$: risk set {A,B,C,D} → $\dfrac{1}{1+u+u+1}=\dfrac{1}{2+2u}$
- $y_2$: risk set {B,C,D} → $\dfrac{u}{u+u+1}=\dfrac{u}{1+2u}$
- $y_3$: C는 censored → 항 없음 (분모에만 기여)
- $y_4$: risk set {D} → $1/1=1$

$$
PL(\beta)=\frac{1}{2+2u}\cdot\frac{u}{1+2u},\qquad u=e^{\beta}
$$

(b) $\ell=\log u-\log(2+2u)-\log(1+2u)$. u로 미분 $=\dfrac1u-\dfrac{1}{1+u}-\dfrac{2}{1+2u}=0$ → 양변에 $u(1+u)(1+2u)$를 곱하면 $1-2u^2=0$ → $u=e^{\hat\beta}=1/\sqrt2=0.707$, $\hat\beta=-\tfrac12\ln2=\mathbf{-0.347}$.

해석: x = 1인 사람의 hazard가 0.71배 — x = 1인 B와 C가 상대적으로 오래 버텼다(C는 censored). $h_0$는 계산에 한 번도 등장하지 않았다!

**문제 14. C-index**

위험점수 $\hat\eta$가 다음과 같을 때 Harrell's C는? E: (y=1, δ=1, η̂=2.0), F: (3, 1, 0.5), G: (4, 0, 1.2), H: (6, 1, 1.0), I: (9, 0, 0.8)

**▸ 풀이**

비교 가능한 쌍 = **먼저 끝난 사람이 사건(δ=1)**인 쌍. G(4, censored)가 먼저인 (G,H), (G,I)는 제외.

- E가 먼저: (E,F), (E,G), (E,H), (E,I) → E의 2.0이 모두보다 큼 → 4개 일치
- F가 먼저: (F,G) 0.5 < 1.2 ✗, (F,H) 0.5 < 1.0 ✗, (F,I) 0.5 < 0.8 ✗ → 0개
- H가 먼저: (H,I) 1.0 > 0.8 ✓ → 1개

$C=5/8=\mathbf{0.625}$. (F처럼 일찍 사건이 난 사람의 위험점수를 낮게 예측하면 C가 떨어진다)

#### Ch13 Multiple Testing

**문제 15. FWER**

서로 독립인 귀무가설 10개가 모두 참이다. (a) 각각 α = 0.05로 검정할 때 FWER은? (b) Bonferroni(α = 0.05)를 쓰면 FWER은?

**▸ 풀이**

(a) $1-(1-0.05)^{10}=1-0.599=\mathbf{0.401}$ — 40% 확률로 적어도 하나를 잘못 기각!

(b) 각 검정 수준 0.005 → $1-(0.995)^{10}=\mathbf{0.0489}\le0.05$.

**문제 16. 동전 1,024개**

(a) 공정한 동전 하나를 10번 던져 모두 뒷면일 확률은? (b) 공정한 동전 1,024개를 각각 10번씩 던질 때, 적어도 하나가 10번 모두 뒷면일 확률은?

**▸ 풀이**

(a) $2^{-10}=1/1024\approx\mathbf{0.00098}$ — 이 동전 하나만 보면 "불공정"이라고 기각할 만큼 작다.

(b) $1-(1-1/1024)^{1024}\approx1-e^{-1}=\mathbf{0.632}$. 기대 개수는 $1024\times2^{-10}=1$개. 많이 검정하면 작은 p-value는 우연히도 거의 확실하게 나온다.

**문제 17. Bonferroni · Holm · BH 비교**

정렬된 p-value: `0.001, 0.009, 0.012, 0.020, 0.041, 0.300` (m = 6). α = q = 0.05일 때 각 방법은 몇 개를 기각하나?

**▸ 풀이**

| j | $p_{(j)}$ | Bonferroni α/m | Holm α/(m+1−j) | BH qj/m |
| --- | --- | --- | --- | --- |
| 1 | 0.001 | 0.0083 ✓ | 0.0083 ✓ | 0.0083 ✓ |
| 2 | 0.009 | 0.0083 ✗ | 0.0100 ✓ | 0.0167 ✓ |
| 3 | 0.012 | ✗ | 0.0125 ✓ | 0.0250 ✓ |
| 4 | 0.020 | ✗ | 0.0167 ✗ → L=4, 멈춤 | 0.0333 ✓ |
| 5 | 0.041 | ✗ | — | 0.0417 ✓ ← L=5 |
| 6 | 0.300 | ✗ | — | 0.0500 ✗ |

Bonferroni **1개**, Holm **3개**, BH **5개**. (FWER 통제 ⊂ 더 관대한 FDR 통제) — 다중검정 계산기의 "연습문제 17 (6개)" 버튼으로 확인.

**문제 18. Permutation p-value와 기대 false positive**

(a) B = 1,000번 라벨을 섞었더니 $|T^{*b}|\ge|T|$인 경우가 37번이었다. p-value는? (b) 모두 참인 귀무가설 10,000개를 각각 α = 0.01로 검정하면 기대되는 false positive 수는? (c) BH(q = 0.1)로 50개를 기각했다면 그중 거짓 발견은 대략 몇 개로 예상되나?

**▸ 풀이**

(a) $37/1000=\mathbf{0.037}$

(b) $0.01\times10{,}000=\mathbf{100}$개 (slide 13)

(c) FDR = E(V/R) ≤ 0.1 → 평균적으로 **5개 이하**가 거짓 발견. (어떤 것이 거짓인지는 모름)

SELF-TEST · 개념 퀴즈 49문항
