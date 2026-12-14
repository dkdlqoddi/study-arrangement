<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 용어 정리 모음 (학기 용어집) (3/3)

> 원본: `docs/week*/study_guide_*.md` · 변환 방식: compiled · 생성일: 2026-12-14 · 12개 차시
> [◀ 이전 부분](glossary_part02.md) · [주차 인덱스](../../INDEX.md) · [전체 인덱스](../../INDEX.md)
> AI용 전체 URL — 이전 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/glossary_part02.md · 허브 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt

---
## 13차시 (2026-12-02) — Ch10 딥러닝 정리(신경망·CNN·RNN·역전파·정규화 요령·double descent) · Ch11 생존분석(중도절단, S(t)·h(t), Kaplan–Meier, log-rank, Cox PH, partial likelihood, C-index) · Ch13 다중검정(FWER·Bonferroni·Holm·FDR·BH·permutation)

_출처: [study_guide_summary_part01.md](../week13_20261202/study_guide_summary_part01.md) · [주차 인덱스](../week13_20261202/README.md)_

### 플래시카드

앞면의 용어를 보고 정의·공식을 먼저 말해 본 뒤 카드를 뒤집으세요. 헷갈리는 카드는 ★로 표시해 두면 "★만" 모드로 다시 볼 수 있습니다 (브라우저에 저장).

**Activation function** — 은닉 unit에서 선형결합 $z$에 씌우는 **비선형** 함수 $g(z)$. sigmoid $1/(1+e^{-z})$, ReLU $\max(0,z)$(요즘 표준). g가 선형이면 신경망 전체가 선형모형으로 붕괴.

**Bias (in a neural net)** — 각 unit의 절편 $w_{k0}$. 파라미터 수 계산의 "+1": $(p+1)\times K$.

**Softmax** — $f_m(X)=\dfrac{e^{Z_m}}{\sum_\ell e^{Z_\ell}}$ — 출력 M개를 합이 1인 클래스 확률로 변환. 예: Z=(2,1,0) → (0.665, 0.245, 0.090).

**Cross-entropy** — $-\sum_i\sum_m y_{im}\log f_m(x_i)$ = 음의 다항 로그가능도. $y_{im}$은 one-hot. 다중분류 신경망의 손실함수.

**Convolution filter** — 작은 이미지(예: 3×3)를 입력 위로 이동시키며 내적 → 필터와 닮은 부분에서 큰 값. **가중치는 학습됨**. 필터 하나가 새 channel 하나. 출력 크기 $(n-f)/s+1$.

**Max pooling** — 겹치지 않는 2×2 블록의 최댓값만 남김 → 원소 1/4, **locational invariance**. 학습할 가중치 없음.

**Flatten (CNN 마지막 단계)** — convolve + pool을 반복한 뒤 feature map을 일렬로 펴서 dense layer → softmax에 입력. 노트: "convolution과 pooling은 좋은 변수를 만드는 기전".

**Word embedding** — one-hot(길이 10K) 단어를 m차원(수백) 실수 벡터로: 임베딩 행렬 $\mathbf E$ (m × 10K). 사전학습: word2vec, GloVe.

**RNN** — $A_\ell=g(W X_\ell+U A_{\ell-1})$, $O_\ell=\beta_0+\beta^\top A_\ell$. **W, U, B를 모든 단계에서 공유**. IMDB: RNN 76% → LSTM 87% (glmnet 88%).

**Autocorrelation · AR(L)** — lag ℓ 떨어진 $(v_t,v_{t-\ell})$의 상관. AR(L): $\hat v_t=\hat\beta_0+\sum_{\ell=1}^L\hat\beta_\ell v_{t-\ell}$. NYSE: AR(5) R² 0.41 ≈ RNN 0.42.

**Gradient descent · learning rate** — $\theta^{t+1}\leftarrow\theta^t-\rho\nabla R(\theta^t)$. ρ = learning rate(작게). 목적함수가 non-convex → **시작값에 따라** local minimum에 빠질 수 있음.

**Backpropagation** — chain rule로 잔차 $(y_i-f)$를 출력층→입력층으로 전파해 각 가중치의 기울기 계산. 깊으면 작은 미분값이 곱해져 **기울기 소실** → skip connection.

**SGD · minibatch · epoch** — 매 단계 무작위 minibatch로 gradient 계산. epoch = n개를 한 바퀴 = n/batch 업데이트 (60,000/128 ≈ 469).

**Dropout** — 업데이트마다 unit을 확률 φ로 제거, 남은 가중치 × $1/(1-\phi)$. 선형회귀에서 ridge와 동등. MNIST: dropout 1.8% vs ridge 2.3% 오차.

**Data augmentation** — 관측을 여러 번 복사하고 **x에만** 작은 noise(이미지는 회전·확대·이동), y는 그대로 → robust, OLS에선 ridge와 동등.

**Early stopping** — validation error가 나빠지기 전에 학습을 멈춤 = slow learning을 이용한 정규화 → ridge와 비슷한 효과.

**Double descent** — d = n(보간 임계점)에서 test error 최대 → d > n에서 **minimum-norm** 해를 고르면 다시 감소. SGD는 min-norm 해로 가는 경향.

**Occam's razor (slide 33)** — 성능이 비슷하면 단순한 모형을 선호 — **더 해석 가능**. 잡음 많은 데이터(NYSE, IMDB)에선 단순 모형이 강함. 딥러닝은 SNR이 높을 때 강함.

**🎙️ 교수님의 딥러닝 정의** — best prediction을 위해 **설명변수를 스스로 만드는 과정**까지 포함한 모형. 마지막 층 = $A_1,\dots,A_K$를 설명변수로 쓰는 선형(회귀)모형. 비선형 g가 핵심(선형이면 선형회귀로 붕괴). 대가: 해석이 어려움 → XAI.

**Noise injection = ridge** — 선형회귀에서 X에 $N(0,\sigma^2)$ noise를 더해 적합 → 기대 손실 = SSE $+\,n\sigma^2\lVert\beta\rVert^2$ → ridge(λ = nσ²). 이미지 data augmentation도 같은 원리.

**Right censoring** — 사건이 관측 시점 **이후**에 일어난다는 것만 앎. 연구 종료(administrative) 또는 추적 소실. 표기 "3+". (left / interval censoring도 있음)

**(Y, δ)** — $Y=\min(T,C)$, $\delta=1(T\le C)$. 데이터는 n × 2 행렬. R: `Surv(time, status)`.

**Independent censoring** — 특징이 주어졌을 때 T와 C가 독립. 아픈 환자가 먼저 이탈하면 위반 → 생존 과대추정. "센서링 이후의 분포는 그 시점에 남아 있는 사람과 같다"가 표준 가정.

**Survival function** — $S(t)=\Pr(T\gt t)=1-F(t)$. 감소하는 함수.

**Hazard function** — $h(t)=\lim_{\Delta t\to0}\Pr(t\lt T\le t+\Delta t\mid T\gt t)/\Delta t=f(t)/S(t)$. 순간 위험**률**(intensity) — 1을 넘을 수 있음. $S(t)=\exp(-\int_0^th)$.

**Risk set** — 시점 t 직전까지 사건도 censoring도 없었던(=at risk) 사람들의 집합 $\{i:y_i\ge t\}$. KM·log-rank·partial likelihood의 분모.

**Kaplan–Meier estimator** — $\hat S(d_k)=\prod_{j\le k}(r_j-q_j)/r_j$. 사망 시점에서만 떨어지는 계단함수. censoring은 이후 risk set에서 빠질 뿐.

**Log-rank test** — $H_0:S_1(t)=S_2(t)$. 사망 시점마다 2×2 표 → $W=\sum(q_{1k}-E q_{1k})/\sqrt{\sum\mathrm{Var}}\approx N(0,1)$. "survival 버전 t-test". BrainCancer 성별 p = 0.2.

**Cox proportional hazards model** — $h(t\mid x)=h_0(t)\exp(\sum_jx_j\beta_j)$. $h_0$ 비모수 + $e^{x\beta}$ 모수 = **semi-parametric**. 절편 없음.

**Hazard ratio** — $e^{\beta}$ — x가 1 증가할 때 hazard가 곱해지는 배수, 시간과 무관. ki: $e^{-0.05}=0.95$, HG glioma: $e^{2.15}\approx8.6$.

**Partial likelihood** — $\prod_{i:\delta_i=1}\dfrac{e^{x_i\beta}}{\sum_{i':y_{i'}\ge y_i}e^{x_{i'}\beta}}$. $h_0(y_i)$가 소거 → baseline 없이 β 추정. Newton–Raphson, 2차 미분 → SE.

**Tied failure times** — Breslow(가장 거친 근사) / **Efron**(중간, R 기본값, 보통 충분) / Exact(가장 정확, 느림).

**LRT · Wald · Score** — LRT $-2\log(L_0/L_1)\sim\chi^2$, Wald $\hat\beta/\mathrm{SE}$, Score = 귀무가설 하의 기울기/SE. 점근적 동치. **Cox score test = log-rank** (단일 이진 x).

**Breslow estimator** — Cox 적합 후 baseline hazard $h_0(t)$의 추정량 → 공변량별 생존곡선 $\hat S(t\mid x)$, adjusted survival curve.

**Harrell's C-index** — 비교 가능한 쌍(먼저 끝난 쪽이 δ = 1) 중 먼저 사건 난 사람의 위험점수 $\hat\eta$가 더 큰 비율. 0.5 무작위, 1 완벽. Publication C = 0.733.

**Cox lasso (glmnet)** — $-\log PL(\beta)+\lambda\sum|\beta_j|$. `glmnet(x, y, family="cox")`, `cv.glmnet(..., type.measure="C")`. LOOCV 불가 → fold 크게.

**Weibull model (칠판)** — $h_0(t)=\alpha t^{\gamma}$로 baseline을 지정한 모수적 모형 $h(t\mid x)=\alpha t^\gamma e^{x\beta}$. 맞으면 효율적, 틀리면 편향 — Cox와의 trade-off.

**Time-dependent covariate** — 혈압처럼 추적 중 여러 번 측정되는 공변량. partial likelihood에서 각 사건 시점의 값을 사용. (cf. time scale 선택: 진단 후 시간 vs 나이)

**Time zero** — 생존시간을 재기 시작하는 시점(진단일·수술일·등록일 …). 연구 목적에 따라 정한다. 교수님: 실제 연구에서 **가장 어려운 부분** — 정의가 바뀌면 결과가 바뀐다.

**Administrative vs voluntary censoring** — 연구 종료로 더 못 본 것 = 행정적 censoring(보통 non-informative). 부작용으로 잠적한 자발적 이탈 = 곧 사건이 날 사람일 수 있음 → informative → 그냥 censoring 처리하면 “다 틀립니다”.

**Greenwood 공식** — KM 추정량의 분산 $\widehat{\mathrm{Var}}[\hat S(t)]=\hat S(t)^2\sum_{d_k\le t}\dfrac{q_k}{r_k(r_k-q_k)}$ → KM 그림의 점선(신뢰구간). survfit이 자동 계산.

**Log-rank의 약점: 교차하는 곡선** — $\sum_k(q_{1k}-\mathbb E[q_{1k}])$가 앞뒤로 부호가 바뀌어 **상쇄** → 곡선이 크게 달라도 기각 못 할 수 있음. 교차 = PH 위배 신호. 아이디어: 제곱형 통계량.

**The Hazards of Hazard Ratios** — HR은 “t까지 생존한 사람”끼리의 비교라 인과 효과 측도로 부적절(built-in selection bias) → survival curve로 비교하자는 흐름(NEJM·Lancet·JAMA). Cox를 버리는 게 아니라 Cox 적합 후 곡선을 유도해 보고.

**Immortal time bias** — 노출군에 들어가려면 일정 기간 살아 있어야 하는 설계(이식 받은 군, 6개월 이상 복용군) → 그 기간만큼 생존을 “먹고 들어가” 효과 과대평가. 대기 중 사망은 비노출군으로 몰림. 해결: 노출을 **time-dependent covariate**로.

**Uno's C-index** — Harrell's C는 censoring 분포에 따라 값이 달라질 수 있음 → censoring 확률의 역수로 가중(IPCW)한 C-index. 교수님: 최근 임상 저널에서 확산 중, 단 출발점은 C-index의 정의.

**Type I / Type II error** — Type I = 참인 $H_0$ 기각(false positive, "무죄인 사람을 감옥에"). Type II = 거짓인 $H_0$를 기각 못 함("죄인을 풀어줌").

**p-value** — $H_0$가 참이라는 가정 하에서 관측된 만큼 또는 더 극단적인 통계량이 나올 확률. $H_0$가 참일 확률이 아님!

**FWER** — $\Pr(V\ge1)$ — m개 중 하나라도 잘못 기각할 확률. 독립·모두 참이면 $1-(1-\alpha)^m$ (m = 20 → 0.64).

**Bonferroni** — $p_j\lt\alpha/m$이면 기각 → FWER ≤ α (합집합 부등식, 독립 불필요). 단순하지만 매우 보수적.

**Holm's method** — 정렬 후 $L=\min\{j:p_{(j)}\gt\alpha/(m+1-j)\}$, $p_j\lt p_{(L)}$ 기각. step-down. FWER ≤ α이고 Bonferroni보다 항상 같거나 많이 기각.

**FDR** — $E(V/R)$ — 기각한 것 중 거짓의 기대 비율. 탐색적 연구(20,000개 후보 중 추리기)에 적합.

**Benjamini–Hochberg** — $L=\max\{j:p_{(j)}\lt qj/m\}$, $p_j\le p_{(L)}$ 기각 → FDR ≤ q. step-up (max!).

**Permutation p-value** — 라벨을 B번 섞어 $T^{*b}$ 계산, $p=\frac1B\sum1(|T^{*b}|\ge|T|)$. 이론적 귀무분포를 모를 때. 예: 37/1000 = 0.037.

**5 × 10⁻⁸** — GWAS의 genome-wide significance 기준 ≈ 0.05/10⁶ (약 100만 독립 검정 Bonferroni). 노트: FDR → 재현성 문제 → FWER → 너무 harsh → 5×10⁻⁸.

**Rediscovery rate (RDR)** — 한 연구의 유의한 발견 중 독립 검증연구에서 재현될 것으로 기대되는 비율. FDR이 낮아도 재현이 어려울 수 있는 이유를 설명 (Stat Med 2016).

**Null distribution vs bootstrap** — p-value는 **귀무가설 하에서** 통계량의 분포로 계산. bootstrap 분포의 꼬리 확률을 p-value로 쓰면 ✗ (대립가설 하의 분포일 수 있음, “100% 틀린 거예요”). 귀무분포가 필요하면 permutation.

자료 출처: 강의 핸드아웃 (Ch10_DeepL · Ch11_Survival · Ch13_MultipleTesting — ISLR2 기반 + 교수님 추가 슬라이드), 내 필기 노트(20261202_notes.pdf), 칠판 사진, 강의 녹음 3개.
녹음 내용은 음성 인식으로 자동 전사한 것이라 단어 오류가 있을 수 있습니다 — 중요한 내용은 핸드아웃·노트와 대조해 정리했습니다.
2026-12-03 생성.
