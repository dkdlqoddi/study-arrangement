<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 13차시 학습자료 (HTML 학습자료 변환본) (2/6)

> 원본: `machine_learning_for_health_science/20261202/20261202_study_guide.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 522개 · 객관식 49문항 · 플래시카드 56장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님).
> [◀ 이전 부분](study_guide_summary_part01.md) · [다음 부분 ▶](study_guide_summary_part03.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
#### 11.3 생존함수 S(t)와 위험함수 h(t) (slides 8, 22)

📑 핸드아웃 slides 8, 22

$$
S(t)=\Pr(T\gt t)=1-F(t),\qquad F(t)=\Pr(T\le t)
$$

감소함수. t 시점을 넘어 생존할 확률. (고객 이탈 예: S(t)가 클수록 t 전에 해지할 가능성이 낮음)

**🧑🏫 칠판 (19:47)**

$1-S(t)=P(T\le t)$ — 누적분포함수에서 1을 빼 준 것이 생존곡선.

$$
h(t)=\lim_{\Delta t\to0}\frac{\Pr(t\lt T\le t+\Delta t\mid T\gt t)}{\Delta t}
$$

**hazard function / hazard rate / force of mortality**. t까지 살아 있었다는 조건에서 "바로 다음 순간"의 사망률. 확률이 아니라 **율(rate, intensity)** — 1보다 클 수도 있다. $h(t)\Delta t$ ≈ 짧은 구간 $\Delta t$ 동안 사건이 일어날 조건부 확률.

##### f, S, h는 서로 동치 — 하나를 알면 나머지가 결정된다

$$
h(t)=\frac{f(t)}{S(t)}=-\frac{d}{dt}\log S(t),\qquad S(t)=\exp\!\Big(-\int_0^t h(u)\,du\Big),\qquad f(t)=h(t)\,S(t)
$$

유도: $\Pr(t\lt T\le t+\Delta t\mid T\gt t)=\dfrac{F(t+\Delta t)-F(t)}{S(t)}$ → Δt로 나누고 극한 → $f(t)/S(t)$. 또 $f=-S'$이므로 $h=-S'/S$.

**📝 내 노트 (slides 22–24 뒤) — 교수님 강조**

hazard가 뭔지를 알아야 함 — 극한으로 정리되어 있기 때문에. **hazard와 risk는 영어로 구분**하는 게 좋음. Capital T가 사망. t가 주어지면 현재 살아 있다는 뜻. 누적확률을 Δt로 나눠서 극한을 취함 → 그 시점에 현재 살아 있는 사람이 바로 다음 시점에 죽을 확률, 옆에서 강력하게 밀어붙이는 세기 = **intensity** = hazard rate. 여기다 시간을 곱하면 그 시간 동안 사망이 벌어질 확률이 됨. **밀도함수(density function)와 동치 관계** — 밀도함수를 정해 주면 hazard를 정한 것과 같음.

**🧑🏫 칠판 (20:22)**

"밀도 ⟺ S(t)" — 밀도함수, 생존함수, hazard는 서로 하나로 다른 것을 표현할 수 있다.

**💡 예: 상수 hazard와 Weibull**

$h(t)=\lambda$(상수) → $S(t)=e^{-\lambda t}$ (지수분포, memoryless). 칠판의 $h_0(t)=\alpha t^{\gamma}$ 꼴은 Weibull형 hazard: γ>0이면 시간이 갈수록 위험 증가(노화), γ<0이면 감소, γ=0이면 상수(지수분포).

**🎓 교수님 강조 — 녹음② 04:14–05:42, 24:00–26:52, 30:34 (19:46~ / 20:06~)**

“1에서 survival curve를 빼면 누적분포함수 — **새로운 건 없습니다**. 분포를 잘 알아야 한다는 것과 같은 얘기.”

“이거는 제가 양보할 수 없는 게, 의료보건으로 공부하는 사람들은 (hazard를) 무조건 이해해야 돼요. 늘 옆에 두고 친숙하게 해석할 수 있도록 연습을 많이 해 둬야 됩니다.”

- hazard rate를 우리말로 **‘위험률’**이라 번역하는데 risk도 ‘위험’이라 가장 헷갈리는 부분 → 영어로 구분해 두고, 누가 “위험”이라고 하면 **“네가 말한 위험이 뭐야?”**라고 따져 물어야 한다. 값도 엄청나게 다르다.
- hazard의 단위는 **율(단위 시간당)** — 시간을 곱해야 그 시간 동안의 확률. “무조건 확률은 아니다. 그런데 확률이라고 말하는 사람들은 애교로 봐주자 (너무 많이 쓰니까).”
- hazard를 정하면 밀도함수를 정하는 것과 동치, 생존함수를 정하는 것과도 동치.

#### 11.4 Kaplan–Meier 생존곡선 (slides 9–13)

📑 핸드아웃 slides 9–13

##### 왜 단순 비율은 틀리나? (BrainCancer, slides 9–10)

- BrainCancer: 원발성 뇌종양 환자 88명(정위 방사선 치료). 예측변수: `gtv`(gross tumor volume, cm³), `sex`, `diagnosis`(meningioma, LG glioma, HG glioma, other), `loc`(infratentorial/supratentorial), `ki`(Karnofsky index), `stereo`(SRS/SRT). 연구 종료 시 88명 중 53명 생존.
- $S(20)=\Pr(T\gt20)$ 추정: 단순히 $Y\gt20$인 비율 = 48/88 ≈ **55%**. 그러나 20개월 전에 Y가 끝난 40명 중 17명은 사실 **censored** → 이들을 "죽은 사람"으로 취급한 셈 → **과소추정**.
- Kaplan–Meier 추정치는 **71%** (slide 13).

**📝 내 노트 (slides 9–10 뒤)**

브레인 튜머 환자가 사망할 때까지의 시간; tumor 볼륨, 성별, 진단. ki = 암 환자의 종합적 건강 상태를 보는 overall index (연구마다 좋아하는 것이 있고 여러 메소드 있음). 20개월까지 계속 연락이 가능한 사람이 48명 → 55%라 하면 문제가 있을 수밖에 없다.

##### KM 추정량

$d_1\lt d_2\lt\dots\lt d_K$: censored가 아닌 환자들의 서로 다른 사망 시점, $r_k$: $d_k$ 직전에 **위험에 놓인(at risk) 사람 수** (= **risk set**의 크기), $q_k$: $d_k$에 사망한 수.

$$
\hat S(d_k)=\prod_{j=1}^{k}\frac{r_j-q_j}{r_j},\qquad \hat S(t)=\hat S(d_k)\ \ \text{for}\ d_k\le t\lt d_{k+1}
$$

$S(d_k)=\Pr(T\gt d_k\mid T\gt d_{k-1})\,S(d_{k-1})$ 를 순차적으로 곱한 것 ("sequential in time" 논리). 계단 함수.

##### 강의 예제: 5명 (교수님 추가 슬라이드 "Explaining Kaplan–Meier curve", slides 11–12)

| 환자 | 관측 | 시점 | risk set 크기 r | 사망 q | 곱하는 값 | Ŝ(t) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | ● 사망 | y₁ | 5 | 1 | 4/5 | 0.800 |
| 2 | ○ censored | y₂ | — | — | (변화 없음) | 0.800 |
| 3 | ● 사망 | y₃ | 3 | 1 | 2/3 | 0.533 |
| 4 | ○ censored | y₄ | — | — | (변화 없음) | 0.533 |
| 5 | ● 사망 | y₅ | 1 | 1 | 0/1 | 0 |

교수님 질문 **"Q) How about the second and the third failures?"** → 두 번째 사망(y₃) 시점의 risk set은 {3, 4, 5} (환자 2는 y₂에 censored되어 빠짐) → $\frac45\times\frac23=0.533$. 세 번째 사망(y₅)은 risk set {5} → $\times\frac01=0$.

**📝 내 노트 (slides 11–13 뒤)**

시작할 때 probability는 1, 아무 이벤트가 없으면 1을 쭉 유지. 5명 중 1명 사망 → 4/5. 두 번째로 가는데 먼저 만나는 건 censoring된 사람 — 이 사람은 이 시간에 이벤트를 알 수가 없음 → **death point에서만 사망확률이 변하는 것으로 계산**. 살아 있는 사람 가운데 이벤트가 벌어진 사람이 몇 명인지 계산. 3분의 2를 곱해서 떨어뜨림. **센서링은 (분모인 risk set의) 폭에만 영향을 주고 그 시점에서는 사망확률이 변하지 않는다**고 본다. 함수 한 줄 짜리로 계단 모양 curve를 그려 줌 — 인류 역사상 가장 많이 인용된 것 중 하나. 뚝 떨어지면 그 시점에 사망자가 있었다는 뜻, dotted line은 신뢰구간. 20개월째 생존 비율 ≈ 70%.

**⚠️ 헷갈리는 점**

censored 관측은 **곡선을 떨어뜨리지 않는다**. 대신 그 이후 시점의 **risk set(분모)에서 빠진다**. 같은 시점에 사망과 censoring이 같이 있으면 관례상 censoring이 사망 직후에 일어난 것으로 보고 그 시점의 risk set에 포함한다.

🧮 Kaplan–Meier & log-rank 계산기

한 줄에 `시간 상태 [그룹]` (상태 1=사건, 0=censored). 그룹을 두 개 적으면 두 KM 곡선과 **log-rank 검정**까지 계산합니다.

결과 표 = 그래프의 표 보기(table view)

**🎓 교수님 강조 — 녹음② 05:42–12:14 (19:48~)**

- ki(Karnofsky index)는 암 환자의 종합 건강 상태 지표 — 연구마다 선호가 달라 Charlson comorbidity index를 쓰기도 한다.
- Kaplan과 Meier가 같은 방법으로 각자 논문을 냈는데 에디터가 “둘이 만나서 합쳐라”고 해서 나온 공동 논문(1958). 교수님: **보건의료 분야에서 가장 많이 인용된 논문 1등은 아마 Kaplan–Meier**.
- censoring 시점에서는 사건 여부를 “알 수가 없으니 그냥 지나간다”. 사망 시점에서만, 그 시점에 **살아 있다고 확정된 사람(risk set)**만으로 계산 → censoring은 **떨어지는 폭에만** 영향.
- R에서 (Y, δ)를 넣고 함수 한 줄(survfit)이면 계단 곡선. 뚝 떨어지는 곳 = 그 시점에 사망자, 위아래 점선 = **Greenwood 공식**으로 구한 신뢰구간 (컴퓨터가 자동 계산).

#### 11.5 Log-rank test (Mantel–Haenszel) (slides 14–20)

📑 핸드아웃 slides 14–20

두 그룹(예: 여성 vs 남성)의 생존곡선이 같은지 검정. 여성이 50개월까지 조금 나아 보이지만 이후 둘 다 50% 근처로 평평해짐 — censoring 때문에 단순한 two-sample t-test는 쓸 수 없다.

$$
H_0:\ S_1(t)=S_2(t)\quad\text{for all } t
$$

각 사망 시점 $d_k$마다 2×2 표를 만든다 ($r_{1k}+r_{2k}=r_k,\ q_{1k}+q_{2k}=q_k$):

|  | Group 1 | Group 2 | Total |
| --- | --- | --- | --- |
| Died | $q_{1k}$ | $q_{2k}$ | $q_k$ |
| Survived | $r_{1k}-q_{1k}$ | $r_{2k}-q_{2k}$ | $r_k-q_k$ |
| Total | $r_{1k}$ | $r_{2k}$ | $r_k$ |

아이디어(slide 18): $H_0:E(X)=0$ 검정에는 $W=\dfrac{X-E(X)}{\sqrt{\mathrm{Var}(X)}}$ 꼴의 통계량을 쓴다. 여기서 $X=\sum_{k=1}^K q_{1k}$ (그룹 1의 총 사망 수).

$$
W=\frac{\sum_{k=1}^{K}\big(q_{1k}-E(q_{1k})\big)}{\sqrt{\sum_{k=1}^{K}\mathrm{Var}(q_{1k})}}=\frac{\sum_{k=1}^{K}\Big(q_{1k}-\frac{q_k}{r_k}r_{1k}\Big)}{\sqrt{\sum_{k=1}^{K}\dfrac{q_k\,(r_{1k}/r_k)\,(1-r_{1k}/r_k)\,(r_k-q_k)}{r_k-1}}}
$$

$H_0$ 하에서(표의 주변합 고정) $q_{1k}$는 초기하분포: 기대값 = (합친 사망률 $q_k/r_k$) × (그룹 1의 at-risk 수 $r_{1k}$). 표본이 크면 $W\approx N(0,1)$ ($W^2\approx\chi^2_1$).

- BrainCancer 여성 vs 남성: $W=1.2$, 양측 p-value = **0.2** → 귀무가설 기각 못 함 (생존곡선 차이 없음).
- log-rank test는 Cox PH 모형과 밀접 → 다음 절.

**📝 내 노트 (slides 14–18 뒤)**

만약 센서링이 없다면 **t-test의 survival 버전** = log-rank test. 두 집단의 데이터를 합쳐 놓은 다음에 **사망하는 시점에 대해서만** 데이터를 보자. k번째 이벤트가 있었던 시점에서 table을 만드는데, 그 이벤트가 나오기 바로 직전까지 살아 있던 사람 = **risk set**. 귀무가설 H₀: S₁(t)=S₂(t). 첫 번째 그룹에서 사망이 발생했을 때마다의 total sum에서 그 기댓값을 빼 준다. 기댓값 = 두 데이터를 합쳤을 때의 사망률 × 사람 수. 커브가 다르면 큰 양(또는 음)의 값을 갖게 됨. 분모는 (초기하) 분산 — correction term 때문에 그렇게 생김, 마이너한 테크닉. N(0,1)을 따른다는 것은 이론적으로 증명 (평균 형태면 중심극한정리; 평균 형태가 아니면 특수하게 증명해야 함). 데이터를 표준화시켜서 굉장히 일반적인 통계량을 만드는 테크닉.

**🧑🏫 칠판 (20:05)**

$H_0: S_1(t)=S_2(t)\ \forall t$, "risk set". 회귀 관점 비교: 연속형 $Y\leftarrow E(Y|X)$ / 이진형 $Y\in\{0,1\}\leftarrow P(Y=1|X)=E(Y|X)$ / 생존 $Y=\min(T,C),\ \delta=1(T\le C)$ — 세 번째는 무엇을 모형화할 것인가? → hazard.

**🎓 교수님 강조 — 녹음② 12:14–20:24, 38:27–41:36 (19:54~ / 20:21~)**

“센서링이 없다면 두 집단 평균 비교의 대표는 t-test — 그 **survival 버전이 log-rank test**.” 통계량은 그룹 1의 사망 수 합에서 H₀(두 곡선이 같음) 하의 기댓값(합친 사망률 × 그룹 1의 at-risk 수)을 뺀 것: 그룹 1이 더 위험하면 큰 양수, 덜 위험하면 음수. 분모는 시간을 촘촘히 나누면 $q_k$가 보통 1이라 Bernoulli 분산이고, 지저분한 항은 finite-sample correction — “마이너한 테크닉, 핵심은 기댓값”.

**⚠️ 교차하는 생존곡선**: 두 곡선이 엄청 달라도 교차하면 log-rank로 “기각을 못 해요” — 앞쪽에서는 (O − E)가 플러스, 뒤쪽에서는 마이너스라 **상쇄(cancel out)**된다. 교수님 질문: “그럼 저렇게 생기면?” → 아이디어: **제곱하면 부호가 사라지니** 제곱형 통계량을 쓰면 된다.

덧붙인 말: 아이디어가 있으면 GPT·Claude가 통계량, 정규성 증명, 시뮬레이션을 잘 도와주는 세상 — 하지만 결과를 **빠르게 검토할 수 있는 경험**이 있어야 하고, 맞는지 모를 때 쓰면 “되게 위험”하다.

#### 11.6 가설검정 "3대장": LRT · Wald · Score (slides 33, 48)

📑 핸드아웃 slides 33, 48

**Likelihood ratio test (LRT)**

$$
-2\log\frac{L(\hat\theta_{H_0})}{L(\hat\theta)}\ \sim\ \chi^2_{df}
$$

두 모형(귀무/대립)의 최대 가능도를 비교. 둘 다 적합해야 함.

**Wald test**

$$
z=\frac{\hat\beta}{\widehat{\mathrm{SE}}(\hat\beta)}\ \sim\ N(0,1)
$$

"추정치 ÷ 표준오차". 소프트웨어 출력의 z, p-value가 이것.

**Score test**

$$
\frac{U(\beta_0)^2}{I(\beta_0)}\ \sim\ \chi^2_1
$$

귀무가설 값 $\beta_0$에서의 기울기(score) $U$를 **귀무가설 하의 표준오차**로 표준화. 대립모형을 적합할 필요 없음.

- 세 검정은 **표본이 커지면 점근적으로 같다**(asymptotically equivalent).
- **단일 이진 공변량(p=1, x∈{0,1})일 때 Cox 모형에서 $H_0:\beta=0$의 score test는 log-rank test와 정확히(exactly) 같다** (slide 33). R 출력에도 "Score (logrank) test"라고 나온다.

**📝 내 노트 (slides 19, 33 뒤) — 교수님 강조**

Cox 모델에 집단에 해당하는 것(만)을 넣고 돌리면 log-rank와 이론적으로 같음. 완벽히 똑같은 테스트가 있는데 그게 **score test**. 통계학에는 test가 3종류: 1) likelihood ratio test(LRT) 2) score test 3) Wald test. Wald는 β̂을 스탠다드 에러로 나눔. **Cox 모델을 적합시킨 다음에 score test를 하면 (log-rank와) exactly 똑같음.** (Wald·LRT는) 점근적으로 똑같다.

**🧑🏫 칠판 (20:05)**

Hypothesis testing: $-2\log\frac{L_{H_0}}{L_{H_1}}\sim\chi^2$ (LRT), $\hat\beta/se$ (Wald), $\cdot/se_{H_0}$ (score: 귀무가설 하의 se).

**🎓 교수님 강조 — 녹음② 20:24–22:26 (20:02~)**

“사실 저 같은 경우는 log-rank test를 따로 안 해요.”

그룹 변수 하나만 넣고 Cox를 돌리면 log-rank와 이론적으로 같고, 그중 **score test는 완벽히(exactly) 같다**(증명되어 있음). 교수님 질문 **“통계에서 테스트가 보통 세 종류가 있는데, 세 종류 다 알고 있나요?”** → likelihood ratio, score, Wald = 가설검정의 **“3대장”** (변형은 논문 100편에 한두 번 만날까 말까). 표본이 커지면 셋은 같은 값으로 수렴 → “굳이 log-rank 따로 할 필요 없이 Cox 한 번 적합해 보면 너무 많은 정보가 있다.”

#### 11.7 Cox 비례위험(Proportional Hazards) 모형 (slides 21–25)

📑 핸드아웃 slides 21–25

생존시간 T를 예측하는 회귀. $\log(Y)$를 X에 선형회귀하고 싶지만 **censoring 때문에 불가** → KM과 같은 "순차적" 아이디어를 쓰는 David Cox의 접근.

$$
h(t\mid x_i)=h_0(t)\exp\Big(\sum_{j=1}^{p}x_{ij}\beta_j\Big)
$$

$h_0(t)\ge0$: **baseline hazard** — 모든 $x_{i1}=\dots=x_{ip}=0$인 사람의 hazard, **형태를 지정하지 않음(unspecified)**. $\exp(\sum_j x_{ij}\beta_j)$ = feature 벡터 $x_i$의 (x=0 대비) **relative risk**.

**🧑🏫 칠판 (20:12) — Hazard ratio 유도**

x = 0(여성) / 1(남성) 이면 $h(t\mid x=0)=h_0(t)$, $h(t\mid x=1)=h_0(t)e^{\beta}$ 이므로

$$
\mathrm{HR}=\frac{h(t\mid x=1)}{h(t\mid x=0)}=\frac{h_0(t)e^{\beta}}{h_0(t)}=e^{\beta}\quad(\text{t에 의존하지 않음!})
$$

- 이름의 유래: 두 사람의 hazard 비가 시간과 무관한 상수 → hazard가 **비례(proportional)**.
- 유일한 가정: $x_{ij}$가 1 증가하면 $h(t|x_i)$가 $\exp(\beta_j)$배가 된다. $h_0(t)$는 어떤 형태든 허용 → 매우 유연.
- $h_0$는 비모수(nonparametric), $\exp(x\beta)$는 모수 → **semi-parametric** 모형.
- **절편(intercept)이 없다**: 절편은 $h_0(t)$에 흡수된다 (slide 34).
- 생존함수로 쓰면 $S(t\mid x)=S_0(t)^{\exp(x\beta)}$ — 그래서 PH가 성립하면 두 그룹의 생존곡선은 **교차하지 않는다**.

##### PH 가정이 성립/위배되는 모습 (slide 25)

p=1, 이진 공변량. **윗줄(PH 성립)**: log hazard가 상수만큼 차이(평행), 생존곡선이 교차하지 않음. **아랫줄(PH 위배)**: log hazard가 교차, 생존곡선도 교차.

**📝 내 노트 (slides 24–25 뒤) — 교수님 강조**

남녀 관계없이 모든 x가 0일 때 = reference 라인에서의 사망률(intensity). 설명변수가 있으면 hazard가 곱해진 형태. 두 개의 ratio를 보면 e^β, 시간에 의존하지 않는다 → 비례위험. 그래서 이렇게 모델을 쓰기만 하면 assumption을 만족. 회귀계수는 exponential을 취해서 e^β로 의미. h₀(t)가 정해져 있지 않음 → arbitrary, non-parametric; non-parametric과 parametric이 섞여 있으면 **semi-parametric**. 매우 robust함 — Cox가 세상에 기여한 중요한 것, 가장 많이 쓰이는 모델, 엄청난 숫자로 인용된 페이퍼. 여기 Cox 모델에 반기를 들었음:

**"Hazard는 인과성을 표현하는 게 아님. 그러면 뭘로 봐야 하나? 서바이벌 function(survival curve)으로 봐라."** 그 그룹이 수백 명의 박사를 배출시키고, 굉장히 많은 그룹들에 대해서 hazard 모델은 나쁜 거라는 인식이 현재는 많이 잡혀 있다. 암 종마다 다른 서바이벌 모델이 필요함.

(slide 25) 서바이벌 커브를 각각 그렸을 때 같은 데이터를 스케일만 바꿔서 그린 것. **교차가 일어나는 데이터는 (PH 가정이) 안 맞는 대표적인 증거**.

**⚠️ 헷갈리는 점**

HR = 2는 "사망 확률이 2배"가 아니라 **매 순간의 위험률(hazard)이 2배**. 또한 Cox의 β는 hazard 척도에서의 효과이므로 $e^{\beta}\gt1$이면 사건이 **더 빨리** 일어난다(생존 시간이 짧아지는 방향).

**🎓 교수님 강조 — 녹음② 22:26–39:28 (20:05~)**

- 연속형·이진·Poisson 회귀는 모두 **E(Y|X) 평균의 모델링**. censoring이 있으면 평균을 모델링하기 어렵다 → David Cox(1972): censored outcome에서는 **hazard에 회귀모형**을 거는 게 유리.
- $h_0(t)$는 reference(모든 x = 0)의 hazard — 여성 = 0으로 코딩하면 여성이 reference. 논문 표의 **HR 열 = $e^\beta$**. 20대든 40대든 HR이 일정하다는 것이 PH 가정.
- $h_0(t)$를 정하지 않음 = 사건 시간의 **분포를 가정하지 않음 → 매우 robust** → “Cox가 세상에 기여한 가장 중요한 공헌”, 70년대부터 가장 많이 쓰이는 생존분석 모델 (교수님 말씀: 인용이 10만 회를 훨씬 넘고, 통계 모델인데도 노벨 생리의학상 수상 논의가 있었을 정도).
- 2010년 무렵부터 반기를 든 세력: Harvard 보건대학원(Robins, Hernán 등), 논문 *The Hazards of Hazard Ratios*(Epidemiology, 2010) — **hazard는 인과 효과를 표현하는 측도가 아니다** → 무작위 배정 연구라도 hazard로 말고 **survival curve로 비교하라**. NEJM·Lancet·JAMA에서도 survival curve 비교가 빠르게 표준이 되는 중.
- **오해 금지**: Cox를 버리라는 뜻이 아니다 — Cox를 적합한 다음 survival curve를 유도해서 보고하자는 것.
- 대안으로 AFT(accelerated failure time) 모형 등이 들어오고, 종양학에서는 암종마다 additive·multiplicative hazard 등 다른 모형이 쓰인다 — “수업에서 Cox를 배웠다고 세상에 나가서 Cox만 쓰면 안 됩니다. 이건 원형이에요.”
- 두 집단의 log hazard가 평행하면 PH가 잘 맞고, **생존곡선이 교차**하면 PH가 맞지 않는 대표적인 증상.

#### 11.8 Partial likelihood (slides 26–32, 34)

📑 핸드아웃 slides 26–32, 34

$h_0$의 형태를 모르니 $h(t|x_i)$를 가능도에 그냥 대입해 최대가능도로 β를 추정할 수 없다. **Cox 모형의 마법**: $h_0(t)$를 지정하지 않고도 β를 추정할 수 있다 — KM, log-rank와 같은 "sequential in time" 논리.

1. 실패 시점 $y_i$에 위험에 놓인 관측들의 총 hazard: $\sum_{i':y_{i'}\ge y_i}h_0(y_i)\exp(\sum_j x_{i'j}\beta_j)$.
2. 그중 **i번째 관측이 실패한 바로 그 사람일 확률**:
   

$$
\frac{h_0(y_i)\exp\big(\sum_j x_{ij}\beta_j\big)}{\sum_{i':y_{i'}\ge y_i}h_0(y_i)\exp\big(\sum_j x_{i'j}\beta_j\big)}=\frac{\exp\big(\sum_j x_{ij}\beta_j\big)}{\sum_{i':y_{i'}\ge y_i}\exp\big(\sum_j x_{i'j}\beta_j\big)}
$$

   → **미지의 $h_0(y_i)$가 분자·분모에서 소거된다!**
3. censored 되지 않은 모든 관측에 대해 곱한다:

$$
PL(\beta)=\prod_{i:\delta_i=1}\frac{\exp\big(\sum_{j=1}^{p}x_{ij}\beta_j\big)}{\sum_{i':y_{i'}\ge y_i}\exp\big(\sum_{j=1}^{p}x_{i'j}\beta_j\big)}
$$

$h_0(t)$의 참값과 무관하게 유효 → 유연하고 robust. 분모의 합은 그 시점의 **risk set** $R(y_i)=\{i': y_{i'}\ge y_i\}$에 대한 합.

##### 5명 예제 (slides 29–31)

사망: 환자 1, 3, 5 / censored: 2, 4. $\eta_i=\sum_j x_{ij}\beta_j$라 하면

$$
RR_1(\beta)=\frac{e^{\eta_1}}{e^{\eta_1}+e^{\eta_2}+e^{\eta_3}+e^{\eta_4}+e^{\eta_5}},\quad RR_3(\beta)=\frac{e^{\eta_3}}{e^{\eta_3}+e^{\eta_4}+e^{\eta_5}},\quad RR_5(\beta)=\frac{e^{\eta_5}}{e^{\eta_5}}=1
$$

$$
PL(\beta)=RR_1(\beta)\cdot RR_3(\beta)\cdot RR_5(\beta)
$$

##### 계산과 추가 디테일

- PL을 β에 대해 최대화 — 로지스틱 회귀처럼 **닫힌 해가 없어 반복 알고리즘**(Newton–Raphson) 사용. 로그 PL을 두 번 미분(정보행렬)해서 **표준오차**, p-value($H_0:\beta_j=0$), 신뢰구간을 얻는다.
- "partial"인 이유: 정확한 가능도는 아니지만 매우 좋은 근사.
- **동점(tied failure times)**: 위 식은 동점이 없다고 가정. 동점이 있으면 근사가 필요 — **Breslow**(가장 거친 근사) / **Efron**(중간, R `coxph`의 기본값, 보통 충분) / **Exact**(가장 정확, 계산 오래 걸림).
- baseline hazard도 추정 가능(**Breslow estimator**) → 공변량 값별 생존곡선 $\hat S(t\mid x)$ (R `survival` 패키지). 실무에서 매우 중요.

**📝 내 노트 (slides 26–28, 34 뒤)**

분포를 가정하면 likelihood를 maximize하지만, data가 censoring되어 있기 때문에 partial likelihood (objective function). 분모는 t라는 시점에 누군가 죽었다 — 그 시점에 살아 있던 사람들 각각이 죽을 확률을 합해 준 것 (disjoint). **위아래 h₀(yᵢ)가 지워짐 → baseline hazard 없이 hazard ratio를 다이렉트로 구할 수 있는 요물**. Log 취해서 두 번 미분 → standard error, 그래서 현재 패키지화됨. 데이터를 입력하는 순간 매 이벤트 타임마다 살아 있는 사람과 죽은 사람을 싹 다 곱해서 계산해서 뱉어냄. tie가 없다고 가정 — 사망한 사람이 생겼을 때 그 사람만 죽었다고 가정하는 것. 그 달에 여러 명이 생길 수 있잖아요? → Breslow(제일 나쁜 근사) / Efron(중간 근사) / Exact(매우 잘 근사 - 시간 좀 걸림), Default로 Efron 많이 씀, 충분함. hazard 모델 없이 구했다고 해서 hazard가 안 나오는 게 아님 → 브레슬로우 에스티메이터, 추정치를 얻어 낸 다음에 서바이벌 function을 얻어낼 수 있음.

**🧑🏫 칠판 (20:48–20:49) — 모수적 대안**

$h_0(t)=\alpha t^{\gamma}$ 로 baseline을 **정해 주면** $h(t\mid x)=\alpha t^{\gamma}e^{x\beta}$ (Weibull 모형) → 일반 likelihood로 추정. 📝 노트: "weibull 모델 — h₀t를 정해줌. **trade off 있음**. 복잡해지면 이것(Cox)으로 해야 함." 맞는 분포를 가정하면 더 효율적이지만, 틀리면 편향 — Cox는 h₀를 비워 둬서 robust.

**📝 내 노트 (slide 28 뒤)**

Censoring되어 있는 데이터의 평가는 어려움 (실제값과의 차이? 예측한 값도 censoring하는가?) — continuous outcome에서 쌓아 온 building block을 흐뜨려 놓음. censored 데이터가 있는 상황에서 가장 대표적인 게 partial likelihood. 이벤트가 벌어질 때의 risk set — 그 사건(그 사람이 거기서 죽은 것)을 가장 잘 설명하는 β가 제일 좋은 모델. summation에 계속 데이터가 중복해서 들어 있음 → 이론적인 연구는 어려움 (이론적으로 고찰이 많이 됨). 이벤트 타임이 있을 때마다 maximize해 주는 베타 값; 현재 Cox PH는 다 여기에 근거하고 있다. 항상 올바른 값으로 수렴한다.

**🎓 교수님 강조 — 녹음② 41:36–46:18 (20:24~)**

지금까지는 squared loss, 0-1 loss, 또는 분포를 가정한 likelihood를 썼다. 그런데 Cox는 baseline(=분포)을 정하지 않았으니 loss를 만들기 갑갑하고, 예측 시간과 실제 시간의 제곱오차는 **censoring 때문에 쓸 수 없다** — “70년대에 전 세계 사람들이 고민했던 문제.”

Cox의 아이디어: hazard × Δt = 다음 순간 죽을 확률. “t에 누군가 한 명이 죽었다”고 알려 주면, 그 시점에 살아 있는 사람들의 확률을 합한 것(서로 배반)이 분모, 실제로 죽은 i번째 사람이 분자 → **“실제로 사건이 발생한 사람을 가장 잘 설명해 주는 β”**를 찾자. 이 조건부 확률을 계속 곱한 것이 partial likelihood. $h_0$와 Δt가 지워지는 “요상한 요물”. 약 10년 뒤 log PL을 두 번 미분하면 Fisher information처럼 행동한다는 이론이 증명되어 표준오차를 얻고, 지금은 coxph가 매 사건 시점의 risk set을 만들어 1·2차 미분을 다 계산해 준다.

**🎓 교수님 강조 — 녹음③ 03:10–10:26 (20:42~, 휴식 후 Ch11 마무리)**

“교재를 따라 Kaplan–Meier, log-rank를 쭉 왔지만, 결과적으로 저한테 제일 중요한 문제는 censoring된 데이터에서의 prediction 문제를 어떻게 풀 것인가.”

감춰 둔 test 데이터도 censoring되어 있으니 squared error로 평가할 수 없다 — “내가 예측한 것도 censoring 시키나요? 그런 건 꿈같은 얘기.” censoring은 연속형 outcome에서 쌓아 온 빌딩 블록들을 흐트러뜨린다 → 오랫동안 통계 쪽의 핵심 연구 주제였고, 이제 foundation model 등 CS 쪽도 빠르게 들어오는 중.

- survival에서 **loss function의 자리를 차지하는 가장 대표적인 것**(유일하진 않음) = **partial likelihood**. 평가도 같은 원리: 학습 데이터로 β를 구한 뒤 **감춰 둔 데이터의 partial likelihood**(사건마다 risk set 안에서의 비율을 곱한 값)가 가장 큰 모델이 좋은 모델 (→ 11.11).
- 보통의 likelihood는 관측치별로 독립인 항의 곱인데, PL은 **같은 사람이 여러 risk set(분모)에 반복 등장** → 이론 연구가 어렵다. 교수님 말씀: Cox는 처음 제안할 때 “직관”으로 제시했고 약 10년 뒤에 증명되었는데, 그때 등장한 도구가 **martingale** 이론 — “서바이벌 이론 공부랑 금융 공부가 다 똑같은 이론”.
- coxph가 주는 추정치·SE·신뢰구간·p-value는 모두 **maximum partial likelihood**(와 Fisher information 스타일의 2차 미분)에서 나온다.
- **baseline hazard가 무엇이든**(사건 시간의 분포가 무엇이든) PH 가정만 맞으면 β̂는 참값으로 수렴 → Cox 모형의 유연성·robustness.
- 교수님 질문 **“그럼 공짜일까요?”** → 양수 분포(gamma, **Weibull** 등)로 $h_0(t)=\alpha t^{\gamma}$처럼 지정하면, 분포가 맞을 때는 PL보다 **훨씬 정확(효율적)**하지만 틀리면 β가 엉뚱한 곳으로 갈 수 있다 = **trade-off**. left·right censoring과 truncation이 복잡하게 섞인 문제는 모수적 모형으로 풀어야 할 때도 있으니 “공부는 broad하게”.

#### 11.9 Cox 결과 해석: BrainCancer · Publication · R 출력 (slides 35–40, 48)

📑 핸드아웃 slides 35–40, 48

##### BrainCancer (slide 35)

|  | Coefficient | Std. error | z | p-value | e^β (HR) |
| --- | --- | --- | --- | --- | --- |
| `sex[Male]` | 0.18 | 0.36 | 0.51 | 0.61 | 1.20 |
| `diagnosis[LG Glioma]` | 0.92 | 0.64 | 1.43 | 0.15 | 2.51 |
| `diagnosis[HG Glioma]` | 2.15 | 0.45 | 4.78 | 0.00 | 8.58 |
| `diagnosis[Other]` | 0.89 | 0.66 | 1.35 | 0.18 | 2.44 |
| `loc[Supratentorial]` | 0.44 | 0.70 | 0.63 | 0.53 | 1.55 |
| `ki` | −0.05 | 0.02 | −3.00 | <0.01 | 0.95 |
| `gtv` | 0.03 | 0.02 | 1.54 | 0.12 | 1.03 |
| `stereo[SRT]` | 0.18 | 0.60 | 0.30 | 0.77 | 1.20 |

- **ki**: Karnofsky index 1 증가 → 순간 사망 위험이 $\exp(-0.05)=0.95$배 (약 5% 감소). 즉 ki가 높을수록 어느 시점에서든 사망 위험이 낮다. 매우 유의(p=0.0027).
- **HG glioma**: 기준범주(meningioma) 대비 hazard가 $e^{2.15}\approx8.6$배 (나머지 변수 고정).
- (마지막 열 HR은 학습용으로 계산해 넣은 값입니다.)

**📝 내 노트 (slide 35 뒤)**

Cox 모델 돌리면 나오는 형태. 실제 해석은 여기다 exponential을 취해서 나옴. index가 1 score 증가 → (위험 감소). 그 시점까지 살았을 때 다음 시점까지 살 확률, 그런 것들이.

##### Publication 데이터 (slides 36–40)

- NHLBI 지원 임상시험 244건의 **논문 출판까지 걸린 시간**(개월). 156건만 연구기간 중 출판, 나머지 censored. 공변량: `clinend`(임상 endpoint), `multi`(다기관), `mech`(NIH 내 funding 방식), `sampsize`, `budget`, `impact`(인용 수 관련), `posres`(positive/유의한 결과).
- 여기서 "사건" = 출판. **hazard가 크다 = 더 빨리 출판**된다.
- `posres`로 나눈 KM 곡선: 약간의 차이, **log-rank p = 0.36** (인상적이지 않음).
- 모든 변수를 넣은 Cox: `posres[Yes]` β=0.55 (SE 0.18, z=3.02, p≈0.00) → 다른 공변량을 고정했을 때 positive 결과 연구의 출판 "hazard"가 $e^{0.55}\approx$ **1.74배**. `impact` β=0.06 (z=8.23)도 매우 유의.
- 다른 변수를 보정한 **adjusted survival curves**(baseline hazard 추정 + 다른 변수는 평균값, `mech`는 최빈범주 R01)에서는 positive vs negative 차이가 뚜렷 — *"What has happened?"* → 단변량(log-rank)에서는 다른 변수들(특히 impact 등)의 영향에 효과가 가려져 있었고, **다변량 보정 후** 드러난 것.

**📝 내 노트 (slides 36–39 뒤)**

저널에 publication될 때까지의 시간 — 몇 년 만에 실리냐. 요새는 이런 주제가 중요하다, 주제만 잘 잡으면 서바이벌 모델. end point를 뭘로 잡았냐, 기관 간의 승인(행정적으로 버거운 일), 어디서 fund를 받았냐, 예산, 트라이얼의 결과가 유의했냐. Result가 positive하면 대략 1.74 — Hazard가 높으면 출간이 빠름, **출간 가능성이 당겨졌다**는 것. 함수 2~3개로 모든 분석 진행 가능.

##### R 출력 읽기 (교수님 추가 slide 48)

```
> fit.cox <- coxph(Surv(time, status) ~ sex)
> summary(fit.cox)
  n= 88, number of events= 35
          coef exp(coef) se(coef)     z Pr(>|z|)
sexMale 0.4077    1.5033   0.3420 1.192    0.233

        exp(coef) exp(-coef) lower .95 upper .95
sexMale     1.503     0.6652     0.769     2.939

Concordance= 0.565  (se = 0.045 )
Likelihood ratio test= 1.44  on 1 df,   p=0.23
Wald test            = 1.42  on 1 df,   p=0.233
Score (logrank) test = 1.44  on 1 df,   p=0.23
```

- `exp(coef)=1.503`: 남성의 hazard가 여성의 1.5배 — 그러나 95% CI(0.769, 2.939)가 **1을 포함** → 유의하지 않음(p=0.233).
- CI = $\exp(\hat\beta\pm1.96\,\mathrm{SE})=\exp(0.4077\pm1.96\times0.342)=(e^{-0.263},e^{1.078})=(0.769,\,2.939)$.
- Wald 통계량 1.42 = $z^2=1.192^2$. LRT 1.44 ≈ Wald 1.42 ≈ Score 1.44 → **세 검정이 거의 같은 값**(점근적 동치), 그리고 **Score = log-rank**.
- `Concordance=0.565` = 이 모형의 C-index (11.11 참고).

**💡 R 함수 정리**

`survfit(Surv(time,status) ~ sex)` → KM 곡선 · `survdiff(Surv(time,status) ~ sex)` → log-rank 검정 · `coxph(Surv(time,status) ~ ...)` → Cox PH · `glmnet(x, y, family="cox")` → 정규화 Cox. (Python: `scikit-survival`)

**🎓 교수님 강조 — 녹음③ 11:02–20:47 (20:50~)**

- Cox 모형에는 **intercept가 없다** — $h_0(t)$에 흡수되어 있다. “intercept 안 나왔다고 모니터 긁어 봤자 더 보이는 거 없습니다.”
- **동점(ties)**은 데이터 해상도의 문제(월·분기 단위 기록 → 한 시점에 여러 명 사망). coxph 옵션: Breslow(가장 거친 근사·가장 빠름) · **Efron(중간·기본값)** · exact(가장 정확·느림). “Efron이 디폴트인 거 충분하다. 논문에서도 무방합니다.” 교수님은 Efron과 exact를 항상 둘 다 돌려 보는데 크게 벌어진 적이 없었고, Breslow는 동시 사망이 많으면 근사가 나빠져 “추천하기 좀 어렵습니다.”
- 교수님 질문 **“여러 명이 동시에 죽으면 그 시점의 likelihood는 어떻게 만들까요?”** → A가 먼저·B가 다음, B가 먼저·A가 다음 — 가능한 순서의 확률을 모두 더한다(exact). 10명이 동시에 죽으면 10! 개의 항 → 그래서 근사가 필요하다.
- baseline hazard는 β와 함께 **Breslow estimator**로 이미 계산되어 있다 → $\hat S(t\mid x)$를 유도할 수 있고, survival curve로 보고하려는 (인과추론) 사람들에게 매우 중요한 루트.
- BrainCancer: ki의 $e^{-0.05}=0.95$ — Karnofsky 점수(0 = 사망 … 100 = 완전 정상)가 1점 오르면 hazard가 약 5% 줄어든다.
- Publication 데이터, 교수님 질문 **“여기서 제일 중요한 변수는 뭘까요?”** → **posres**(결과가 유의했나): 유의하면 확 당겨서 출간, 아니면 지연. $e^{0.55}\approx1.74$ — 여기서는 사건이 **출간**이라 hazard가 큰 게 좋은 것(더 빨리 출간). 사망이 아닌 사건에서는 HR의 방향 해석에 주의!
- R survival 패키지: `Surv` 객체 + `coxph` + `survfit` — “함수 2–3개로 이 모든 분석을 다 진행할 수 있습니다.”
