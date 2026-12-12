<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 13차시 학습자료 (HTML 학습자료 변환본) (3/7)

> 원본: `machine_learning_for_health_science/20261202/20261202_study_guide.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 585개 · 객관식 49문항 · 플래시카드 56장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 녹음 전사 원문은 비공개로 분리했습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님).
> [◀ 이전 부분](study_guide_summary_part02.md) · [다음 부분 ▶](study_guide_summary_part04.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
#### 11.9 Cox 결과 해석: BrainCancer · Publication · R 출력 (slides 35–40, 48)

📑 핸드아웃 slides 35–40, 48 · 7장 · 클릭하면 크게 보기

##### BrainCancer (slide 35)

|  | Coefficient | Std. error | z | p-value | eβ (HR) |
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

#### 11.10 Cox 모형의 축소추정(shrinkage) (slides 41–42, 49–50)

📑 핸드아웃 slides 41–42, 49–50 · 4장 · 클릭하면 크게 보기

$$
\underset{\beta}{\text{minimize}}\quad -\log\left(\prod_{i:\delta_i=1}\frac{\exp\big(\sum_{j=1}^{p}x_{ij}\beta_j\big)}{\sum_{i':y_{i'}\ge y_i}\exp\big(\sum_{j=1}^{p}x_{i'j}\beta_j\big)}\right)+\lambda P(\beta)
$$

"loss + penalty" 형태. lasso: $P(\beta)=\sum_j|\beta_j|$, ridge: $P(\beta)=\sum_j\beta_j^2$. λ = tuning parameter (클수록 강하게 축소) → cross-validation으로 선택.

- **교차검증의 어려움**: test set에서 예측 생존시간과 실제 생존시간을 비교하는 간단한 방법이 없다(censoring!). → held-out **partial likelihood deviance**(Fig 11.7) 또는 **C-index**를 CV 기준으로 사용.
- Fig 11.7 (Publication): x축 $\|\hat\beta^L_\lambda\|_1/\|\hat\beta\|_1$ (lasso 계수 L1 norm ÷ 비정규화 Cox의 L1 norm), y축 CV partial likelihood deviance, 점선 = 최소 CV 오차.

```
# Y : n×2 행렬 "time"과 "status" (1=failure time, 0=censoring time)
fit   <- glmnet(x, y, family = "cox")                     # 해 경로(solution path)
set.seed(1)
cvfit <- cv.glmnet(x, y, family = "cox", type.measure = "C")   # "C" = Harrell C-index
plot(cvfit)   # C-index vs -log(lambda): 높을수록 좋은 예측
```

**📝 내 노트 (slides 27, 41 뒤) — 교수님 강조**

regression, random forest, lasso 등이 여기서도 들어온다 — hazard model, 설명변수가 되게 클 때 lasso를 어떻게 쓸 거냐? → **Cox lasso**. 서바이벌이 오면 바이너리하고 컨티뉴어스 아웃컴 했던 게 쉽게쉽게 가기가 어려움 (뭘 maximize하거나 minimize하냐?). Lasso와 ridge: loss function으로 바꾸려고, 튜닝 파라미터 있으니까. 다만 **LOOCV같이 데이터를 적게 남기면 이걸 계산할 수가 없다** — 그 시점에 살아 있는 사람 가운데 사망한 사람(risk set)이 필요하니까. 이 Cox에서는 반드시 cross validation을 할 때 **데이터가 충분히 있게끔** 진행해야 함 → **fold를 크게** 가져간다. Partial likelihood의 특성. Prediction model이 위상을 가지고 있으니까 좋은 prediction을 하는 모델을 구분 — partial likelihood 모델 자체와 별개의 prediction measure를 만들고 있음 → **c index**를 사용.

**🎓 교수님 강조 — 녹음② 46:18–49:27 (20:28~, 휴식 전 “생각해 보라”던 문제)**

- 설명변수가 많으면 hazard 모형에서도 변수 선택이 필요 → lasso는 어떻게? partial likelihood 뒤에 $\lambda\sum|\beta_j|$를 붙이면 **Cox lasso**. “2010년대엔 제일 높은 논문들이었는데, 지금 여러분이 쓰면 안 봐줘요.”
- λ는 교차검증으로 — 그런데 **LOOCV**는? 하나만 남기면 risk set이 성립하지 않아 다 지워진다 → **할 수 없다**. survival에 오면 연속형·이진 outcome에서 하던 작업이 그대로는 안 되는 부분이 조금씩 생긴다.
- random survival forest, boosting for survival도 있다 — “도대체 **뭘 maximize하거나 minimize하면서** 예측값이나 β를 구하지? 이게 제일 궁금해야 한다.”

**🎓 교수님 강조 — 녹음③ 20:47–22:17 (21:00~)**

Cox lasso·ridge = partial likelihood 뒤에 penalty를 붙인 것 (loss로 쓰려고 부호를 뒤집은 $-\log PL$). λ는 교차검증으로. 다만 **LOOCV처럼 남기는 데이터가 적으면 계산할 수 없다** — 그 사건 시점의 risk set에 한 명뿐이면 비율이 1이라 정보가 없다. 그래서 Cox에서는 한 fold 안에 데이터와 **사건(event)이 충분히** 있도록 해야 하고, 문헌에서도 10-fold보다 fold를 크게 가져가는 경우가 많다.

#### 11.11 모형 평가: 위험군 분류와 C-index (slides 43–45, 50)

📑 핸드아웃 slides 43–45, 50 · 4장 · 클릭하면 크게 보기

##### 방법 1 — 위험군(risk group)으로 나눠 KM 비교 (Fig 11.8)

training set으로 추정한 계수로 test set의 위험점수를 계산하고, 그 **삼분위(tertile)**로 High / Medium / Low risk 그룹을 만들어 KM 곡선을 그린다 → 곡선이 뚜렷이 분리되면 모형이 위험을 잘 구분한다는 뜻.

##### 방법 2 — C-index (생존분석의 AUC)

$$
\hat\eta_i=\hat\beta_1x_{i1}+\dots+\hat\beta_px_{ip},\qquad C=\frac{\sum_{i,i':\,y_i\gt y_{i'}}I(\hat\eta_{i'}\gt\hat\eta_i)\,\delta_{i'}}{\sum_{i,i':\,y_i\gt y_{i'}}\delta_{i'}}
$$

Harrell's concordance index: **먼저 사건이 일어난 사람($y_{i'}\lt y_i$, 그리고 $\delta_{i'}=1$)이 더 높은 위험점수를 가진 쌍의 비율**. 순서를 판단할 수 있는 쌍만 센다. 0.5 = 무작위, 1 = 완벽.

- Publication test set: **C = 0.733** → 임의의 두 논문 중 어느 것이 먼저 출판될지를 73.3% 정확도로 맞힌다.
- 왜 $\delta_{i'}$를 곱하나? 먼저 끝난 사람이 **censored**라면 그 사람이 실제로 먼저 사건을 겪었는지 알 수 없으므로 비교 불가.

**📝 내 노트 (slide 44 뒤)**

random하게 두 데이터를 가져왔을 때 x₁β, x₂β 비교. 다시 말해서 일단 두 사람을 가져옴, xβ 구함, 틀리면 0점 → 몇 점인가의 비율이 c index. 어떤 문제 상황이 생기나? 센서링 타임은 (그때까지) 살아 있다는 걸 보장함. 결국 **누가 먼저 event가 벌어졌는지 판단할 수 있는 모든 pair**. c-index를 사용해서 비교. 그 정도의 큰 그림에서 작업을 할 수 있음.

**▸ 🧩 미니 예제: C-index 손으로 계산하기**

| 사람 | y | δ | η̂ |
| --- | --- | --- | --- |
| A | 2 | 1 | 1.5 |
| B | 4 | 0 | 0.8 |
| C | 5 | 1 | 0.6 |
| D | 8 | 1 | 0.9 |

비교 가능한 쌍 = 먼저 끝난 사람이 사건(δ=1)인 쌍: (A,B), (A,C), (A,D), (C,D). B는 censored이므로 B가 먼저인 (B,C), (B,D)는 제외.

일치(먼저 사건 난 쪽의 η̂가 더 큼): A(1.5)>B(0.8) ✓, A>C(0.6) ✓, A>D(0.9) ✓, C(0.6)>D(0.9)? ✗ → $C=3/4=0.75$.

**🎓 교수님 강조 — 녹음③ 22:17–27:33 (21:02~)**

partial likelihood 값으로도 좋은/나쁜 모델을 가를 수는 있지만 “얼마나 크다고 해서 예측 능력이 얼마나 되는지 해석하기 너무 어렵다” → 별도의 prediction measure: logistic의 AUC를 censored 데이터로 확장한 **Harrell's C-index** = “survival 모델에서 prediction performance를 보는 가장 대표적인 measure”.

- 정의: 두 사람의 $x\beta$를 비교해 **더 위험하다고 예측한 사람에게 사건이 더 먼저** 일어났으면 1점(concordant), 아니면 0점 → 비교한 쌍 중 비율.
- 교수님 질문 **“어떤 문제 상황이 생기죠? 둘 중 한 명이라도 censoring이 되면 다 버립니까?”** → 아니다. 한 사람의 사건 시간이 다른 사람의 censoring 시간보다 **앞서면** 누가 먼저인지 확실하므로 쓴다. censoring이 사건보다 앞서면 판단 불가 → “누가 먼저 이벤트가 벌어졌는지 판단할 수 있는 모든 페어”로 계산.
- 최근(교수님 말씀: 2023년 이후) Harrell's C가 많이 공격받고 있고, censoring 가중을 쓴 **Uno의 C-index**가 JAMA 같은 임상 저널에도 쓰이는 중 → Uno의 C-index도 공부해야 하지만, 출발점은 C-index의 정의.
- **큰 그림**: survival에서 머신러닝 = loss 자리에 **partial likelihood** + 뒤에 **regularization term**, 평가는 **C-index**로 모델 간 prediction performance 비교.

#### 11.12 추가 주제와 머신러닝 확장 (slides 46–47, 51–52)

📑 핸드아웃 slides 46–47, 51–52 · 4장 · 클릭하면 크게 보기

- 다른 censoring: left, interval censoring.
- **시간 척도(time scale)** 선택: 달력 시간? 진단 후 시간? 나이?
- **시간의존 공변량(time-dependent covariates)**: 혈압처럼 여러 시점에서 측정되는 feature.
- PH 가정 점검 방법들 (참고: 흔히 $\log(-\log\hat S(t))$ 곡선의 평행성, Schoenfeld residual 검정 — R `cox.zph()`).
- 다른 ML 방법: **random survival forests**(Ishwaran & Kogalur 2007, R), boosting, 신경망(**DeepSurv**, Katzman et al. 2018 — Cox PH의 선형예측자 $x\beta$를 심층신경망 출력 $\hat h_\theta(x)$(예측 log-risk)로 바꾸고 partial likelihood로 학습). 일부는 PH 가정을 피한다.
- Software: R `survival`, `glmnet` (시간의존 공변량·일반적 censoring 처리 가능), Python `scikit-survival`.

**📝 내 노트 (slide 46 뒤)**

Time scale 문제 — 어떤 분은 진단을 0, 어떤 때는 나이로 그걸 판정하고 싶어하기도 함. time scale을 다르게 하면 모델이 달라지게 됨; time zero를 진단 시점으로 바꿀 수 있음. 그 사람을 쫓아다닌다(예: 일년마다) → 1~2년 지났을 때 반영해야 함(시간의존 공변량). 조금만 공부하면 금방 사용할 수 있음. 이런 것들을 극복하기 위한 방법으로, model이 cox와 유사한데 **partial likelihood에서 어떻게 반영되는가가 중요**. Survival data에는 머신러닝이 굉장히 빠르게 들어오고 있다 (random survival forest 등) — 대부분 다 결국 **partial likelihood를 maximize**하는 것, cox 모델 적합.

**🎓 교수님 강조 — 녹음③ 27:33–34:32 (21:07~)**

“사실 이거는 굉장히 맛보기고, 실제 survival 모델에서는 굉장히 다양한 이슈들이 이후에 많이 등장합니다.”

- **time scale**: 진단 시점부터 잴지, **나이(attained age)**로 잴지 — 생애 역학에서 “25세 때의 위험, 48세 때의 위험”을 말하려면 나이 척도가 필요하고, 그러면 모델이 달라진다. 지금까지는 right censoring만 있고 time zero를 진단 시점처럼 잡을 수 있을 때의 모델.
- **time-dependent covariate**: 취업 상태처럼 추적 중 바뀌는 변수 → **time-dependent Cox**. “이런 것 되게 중요합니다.”
- 교수님 질문 **“간 이식을 받은 그룹과 안 받은 그룹을 그냥 비교해서 누가 더 오래 사는지 보는 디자인은 뭐가 문제죠?”** → 이식을 받으려면 그때까지 살아 있어야 하므로 이식군은 그 기간을 “먹고 들어간다”; 대기 중 사망한 사람은 모두 비이식군으로 몰린다 → **immortal time bias**. “약을 6개월 이상 먹은 군 vs 안 먹은 군”도 같은 문제. 극복 방안 중 하나가 노출을 **time-dependent covariate**로 넣는 것 (partial likelihood에 어떻게 반영되는지가 핵심).
- survival ML(random survival forest, boosting, DeepSurv 등) — 교수님 말씀으로는 대부분 결국 partial likelihood를 최대화하는 형태: 비선형 변환으로 설명변수를 만들고 마지막에 Cox 모형을 적합. R에서는 `coxph(Surv(time, status) ~ x)` 한 줄, `glmnet(x, y, family = "cox")` + `cv.glmnet(..., type.measure = "C")`로 cross-validated C-index 비교.

CHAPTER 13 · HANDOUT Ch13_MultipleTesting.pdf (39 slides)

### Multiple Testing

가설검정 복습 → 다중검정의 문제 → FWER(Bonferroni, Holm) → FDR(Benjamini–Hochberg) → re-sampling p-value → 유전체 연구 사례

#### 13.1 가설검정 빠른 복습 (slides 2–9)

📑 핸드아웃 slides 2–9 · 8장 · 클릭하면 크게 보기

가설검정은 "예/아니오" 질문에 답한다: 회귀계수 $\beta_j=0$인가? 처치군과 대조군 쥐의 기대 혈압이 같은가?

1. **귀무가설 $H_0$와 대립가설 $H_a$ 정의** — $H_0$는 기본 믿음(β=0, 차이 없음), $H_a$는 다르고 예상 밖의 것.
2. **검정통계량**: 데이터가 $H_0$와 얼마나 부합하는지 요약. 예) two-sample t: $T=\dfrac{\hat\mu_t-\hat\mu_c}{s\sqrt{\frac{1}{n_t}+\frac{1}{n_c}}}$
3. **p-value**: $H_0$가 참이라는 가정 하에서 관측된 통계량만큼 또는 그보다 극단적인 값이 나올 확률. 예) $T=2.33$, $H_0$에서 $T\sim N(0,1)$ → p = 0.02 (|T|가 이만큼 클 확률 2%).
4. **결정**: p-value가 충분히 작으면 $H_0$ 기각(잠재적 "발견"). 얼마나 작아야? → Type I error.

| Decision \ Truth | $H_0$ 참 | $H_a$ 참 |
| --- | --- | --- |
| Reject $H_0$ | **Type I error** (false positive) | Correct |
| Do not reject $H_0$ | Correct | **Type II error** (false negative) |

- **Type I error rate** = Type I error를 범할 확률. p-value < α일 때만 기각하면 Type I error rate ≤ α. 보통 α = 0.05, 0.01, 0.001.

**📝 내 노트 (slide 13 뒤) — 교수님 비유**

**Type I: 무죄인 사람을 감빵에 넣는 것.** **Type II: 그 반대 — 죄 있는데 풀어 주는 것.**

**🎓 교수님 강조 — 녹음③ 35:06–37:56 (21:14~)**

“이 책에 이런 챕터가 왜 있을까 싶을 정도로 이질적인 챕터” — 지도학습이 아니라 가설검정 이슈. 강의 시간은 약 13분으로 짧았고, 마무리 말은 **“필요한 얘기는 FDR과 FWER 정도의 개념”**.

- 교수님 질문 **“p-value를 구하는 분포의 이름이 뭐죠?”** → 해당 통계량의 **귀무가설 하에서의 분포**(null distribution). p-value = 귀무가설 하에서 내가 관찰한 통계량보다 더 극단적인 값이 나올 확률.
- **⚠️ bootstrap으로 통계량 분포를 만들어 그 꼬리 확률을 p-value로 쓰면 “100% 틀린 거예요”** — 데이터가 대립가설을 따른다면 bootstrap 분포는 **대립가설 하의 분포**인데, 모든 p-value는 귀무가설 하에서 계산되어야 한다. (“아직도 이렇게 논문 쓰는 사람들이 꽤 있어요.”)
- 귀무분포가 필요하면 **permutation** 같은 방법을 쓴다 (→ 13.6). bootstrap 통계량을 특수하게 변환해 귀무분포를 만드는 방법도 있지만 일상적으로 적용할 기법은 아니다 — 교수님이 “어떤 조건 하에서는”이라고 조심스럽게 말하는 이유는 헷갈리게 하려는 게 아니라 늘 예외적인 상황이 존재하기 때문.

#### 13.2 다중검정의 문제와 FWER (slides 10–14)

📑 핸드아웃 slides 10–14 · 5장 · 클릭하면 크게 보기

- **동전 사고실험**: 공정한 동전을 10번 던지면 p-value는 작지 않다. 그런데 공정한 동전 **1,024개**를 각각 10번씩 던지면 평균적으로 1개는 10번 모두 뒷면($1024\times2^{-10}=1$) → 그 동전의 p-value는 0.002 미만 → 공정한데도 $H_0$ 기각! **가설을 많이 검정하면 우연히 아주 작은 p-value가 거의 확실히 나온다.**
- m개의 귀무가설이 모두 참이고 p < 0.01이면 기각하면 → 약 $0.01\times m$개를 잘못 기각. m = 10,000이면 **100개의 false positive**!

|  | $H_0$ 참 | $H_0$ 거짓 | Total |
| --- | --- | --- | --- |
| Reject $H_0$ | **V** | S | R |
| Do not reject $H_0$ | U | W | m − R |
| Total | $m_0$ | $m-m_0$ | m |

V = 잘못 기각한 수(false positives), S = 올바로 기각한 수, R = 총 기각 수. **관측할 수 있는 건 R뿐**이고 V, S는 모른다.

$$
\mathrm{FWER}=\Pr(V\ge1)=1-\Pr\Big(\bigcap_{j=1}^{m}\{\text{do not falsely reject }H_{0j}\}\Big)
$$

$$
\text{(검정이 독립이고 모든 }H_{0j}\text{가 참이면)}\qquad \mathrm{FWER}=1-\prod_{j=1}^{m}(1-\alpha)=1-(1-\alpha)^m
$$

**Family-wise error rate**: m개의 검정에서 **적어도 하나의** Type I error를 범할 확률.

📈 FWER = 1 − (1 − α)m 곡선

m 직접 입력

**▸ 표로 보기**

**📝 내 노트 (slide 13 뒤)**

p<0.05로 이런 가설 검정을 동시에 1000개를 한다 — 그러면 각각 5프로로 틀릴 수 있는데, 어디선가 하나라도 틀릴 수 있는 게(type I 에러가) 너무 많이 커진다, 1에 가까워짐 → 다른 에러를 컨트롤해야 한다고 주장함. 하나하나를 컨트롤하면 안 되니 가설 1000개에서 **집단적 가정**(집단적 error control)을 해야 함 → **FWER과 FDR**.

**🎓 교수님 강조 — 녹음③ 37:56–41:46 (21:17~)**

- 가설 하나를 볼 때는 문제가 없지만, 여러 가설을 동시에 p < 0.05로 이진 판정하면 문제가 된다.
- 결과표(m, R, V, S, U, W, m0) — 교수님 질문 **“V하고 S는 볼 수 있다? 없다?”** → **없다**. 어느 가설이 진짜 귀무인지 모르니 우리가 아는 건 R과 m − R뿐.
- Type I error = “무죄인 사람에게 감옥 보내는 거”, Type II = 유죄인데 석방. α = 0.05는 “귀무가설이 맞을 때 100번 중에 5번 틀리는 거 봐줄게”.
- 100개를 각각 0.05로 검정하면 하나라도 틀릴 확률이 거의 1 — “무조건 하나는 뭔가 틀렸을 거예요” → 개별이 아니라 **집단적인 error control**: 역사적으로 먼저 나온 **FWER** = P(V ≥ 1) (하나라도 잘못 기각할 확률), 그리고 FDR.

#### 13.3 Bonferroni 보정 (slides 15–17)

📑 핸드아웃 slides 15–17 · 3장 · 클릭하면 크게 보기

$$
\mathrm{FWER}=\Pr\Big(\bigcup_{j=1}^{m}A_j\Big)\le\sum_{j=1}^{m}\Pr(A_j)\le\sum_{j=1}^{m}\frac{\alpha}{m}=m\times\frac{\alpha}{m}=\alpha
$$

$A_j$ = j번째 귀무가설을 잘못 기각하는 사건. **p-value가 α/m보다 작을 때만 기각**하면 $\Pr(A_j)\le\alpha/m$ → FWER ≤ α. (합집합 부등식 — 검정 간 독립 가정 불필요)

##### Fund manager 예제 (slides 16–17)

| Manager | Mean x̄ | s | t-statistic | p-value |
| --- | --- | --- | --- | --- |
| One | 3.0 | 7.4 | 2.86 | 0.006 |
| Two | −0.1 | 6.9 | −0.10 | 0.918 |
| Three | 2.8 | 7.5 | 2.62 | 0.012 |
| Four | 0.5 | 6.7 | 0.53 | 0.601 |
| Five | 0.3 | 6.8 | 0.31 | 0.756 |

- $H_{0j}$: j번째 매니저의 기대 초과수익 = 0.
- 보정 없이 α = 0.05 → One, Three 기각. 그러나 여러 가설을 검정했으므로 FWER > 0.05.
- Bonferroni: α/m = 0.05/5 = **0.01** → **One만 기각**. 이제 FWER ≤ 0.05.

**📝 내 노트 (slides 13–15 뒤)**

테스트한 모든 것 중 하나라도 기각할 것(family)이라고 놓고 → 이게 FWER, **본페로니 방식**. p value가 나왔으면 여기다가 **곱하기 가설 개수**만큼, 그 값이 0.05보다 작은 것만 → FWER이 유지됨 (0.01, 0.005 이런 거). 이렇게 하면 문제는 **너무 보수적이어서 다 날아간다** — 유전체 연구는 보통 4만 개 ~ 7백만 개, 많게는 10억 개를 한다. 저거에 대안적으로 error control.

**🎓 교수님 강조 — 녹음③ 41:46–44:09 (21:21~)**

교수님 질문 **“0.05와 비교할 때 p-value에 뭘 곱해줘야 되죠?”** → 가설 개수 m. $m\cdot p\lt0.05 \iff p\lt0.05/m$ → FWER가 0.05로 통제된다.

문제: 1,000개를 검정하면 p = 0.01, 0.005도 ×1,000 → “다 날아갔죠? 남아나는 게 없어요.” 2000년대 유전체 연구(보통 4만 개, 많게는 700만 개, 실제로는 10억 개까지 검정)에서 연구비를 들여도 유의한 게 하나도 안 나오는 문제가 생겼다 → “의미 있게 error control하면서 유의한 게 조금 나오는” 대안을 찾게 됨.

#### 13.4 Holm의 방법 (slides 18–23)

📑 핸드아웃 slides 18–23 · 6장 · 클릭하면 크게 보기

1. m개 귀무가설의 p-value $p_1,\dots,p_m$ 계산.
2. 오름차순 정렬: $p_{(1)}\le p_{(2)}\le\dots\le p_{(m)}$.
3. $L=\min\Big\{\,j:\ p_{(j)}\gt\dfrac{\alpha}{m+1-j}\Big\}$  (처음으로 기준을 **넘는** 위치)
4. $p_j\lt p_{(L)}$인 모든 $H_{0j}$를 기각.

즉 가장 작은 p부터 $\alpha/m,\ \alpha/(m-1),\ \alpha/(m-2),\dots$와 차례로 비교하다가 **처음 실패하는 순간 멈추는** step-down 절차. FWER을 α로 통제한다.

| j | 매니저 | $p_{(j)}$ | Holm 기준 $\alpha/(m+1-j)$ | 판정 | Bonferroni 기준 α/m |
| --- | --- | --- | --- | --- | --- |
| 1 | One | 0.006 | 0.05/5 = 0.0100 | 통과 → 기각 | 0.01 (기각) |
| 2 | Three | 0.012 | 0.05/4 = 0.0125 | 통과 → 기각 | 0.01 (기각 못 함) |
| 3 | Four | 0.601 | 0.05/3 = 0.0167 | 실패 → L=3, 멈춤 | — |
| 4 | Five | 0.756 | 0.05/2 = 0.025 | — | — |
| 5 | Two | 0.918 | 0.05/1 = 0.05 | — | — |

→ **Holm은 One과 Three를 기각**, Bonferroni는 One만 기각. m=10 예제(slide 20)에서도 Holm만 기각하는 점이 있고, 더 극단적인 예(slide 21)에서는 Holm이 5개를 더 기각 — 둘 다 FWER 0.05를 통제하는데도.

**💡 결론 (slide 22): Holm or Bonferroni?**

Bonferroni는 단순(α/m 하나), Holm은 약간 복잡하지만 **FWER을 통제하면서 더 많이 기각**(Bonferroni가 기각하는 것은 Holm도 항상 기각) → **Holm is a better choice!**

**Other methods (slide 23)**: **Tukey's method**(여러 그룹의 기대평균 쌍별 차이 비교), **Scheffé's method**(기대평균들의 임의 선형결합, 예: $H_0:\frac12(\mu_1+\mu_3)=\frac13(\mu_2+\mu_4+\mu_5)$). Bonferroni·Holm은 거의 모든 상황에 쓰는 일반 절차이고, 특수한 경우엔 이런 방법이 FWER을 유지하며 더 많이 기각한다.

#### 13.5 FDR과 Benjamini–Hochberg 절차 (slides 24–28)

📑 핸드아웃 slides 24–28 · 5장 · 클릭하면 크게 보기

$$
\mathrm{FDR}=E\Big(\frac{V}{R}\Big)=E\Big(\frac{\text{number of false rejections}}{\text{total number of rejections}}\Big)\qquad(R=0\text{이면 }V/R=0)
$$

**False discovery rate**. FWER은 $\Pr(V\ge1)$ — m이 크면 너무 가혹해서 거의 기각을 못 함(super conservative). FDR은 **기각한 것들 중 거짓의 비율**을 통제.

**직관 (slide 25)**: 과학자가 m = 20,000개 약물 후보를 검정해 유망한 소수를 추려 후속 연구를 하려 한다. 필요한 건 "추린 집합에 거짓 기각이 너무 많지 않다"는 보장 → FWER(하나라도 틀릴 확률)이 아니라 **FDR(추린 집합 중 거짓의 비율)**이 그녀가 원하는 것!

##### Benjamini–Hochberg (BH) 절차

1. FDR을 통제할 수준 q를 정한다.
2. p-value $p_1,\dots,p_m$ 계산, 오름차순 정렬 $p_{(1)}\le\dots\le p_{(m)}$.
3. $L=\max\Big\{\,j:\ p_{(j)}\lt\dfrac{qj}{m}\Big\}$  (기준선 아래에 있는 **가장 큰** 위치)
4. $p_j\le p_{(L)}$인 모든 $H_{0j}$를 기각 → **FDR ≤ q** (p-value들이 독립 또는 약한 양의 의존일 때).

| j | 매니저 | $p_{(j)}$ | BH 기준 $qj/m$ (q=0.05) | 비교 |
| --- | --- | --- | --- | --- |
| 1 | One | 0.006 | 0.01 | 아래 |
| 2 | Three | 0.012 | 0.02 | 아래 ← L = 2 |
| 3 | Four | 0.601 | 0.03 | 위 |
| 4 | Five | 0.756 | 0.04 | 위 |
| 5 | Two | 0.918 | 0.05 | 위 |

→ BH(q=0.05)는 $H_{01}$, $H_{03}$ 기각. Bonferroni(α=0.05)는 $H_{01}$만. m = 2,000 예(slide 27): α=0.1 Bonferroni는 **하나도 기각 못 함**, q=0.1 BH는 여러 개 기각.

**⚠️ 시험에 잘 나오는 함정: Holm(min) vs BH(max)**

**Holm**: 작은 p부터 올라가며 기준 $\alpha/(m+1-j)$을 **처음 넘는 곳에서 멈춤** (step-down, $L=\min$). 그 위는 기준 아래여도 기각 안 함.

**BH**: 기준 $qj/m$ 아래에 있는 **가장 큰 j**를 찾음 (step-up, $L=\max$). 중간에 기준을 넘는 p가 있어도, 더 큰 j에서 기준 아래면 그 아래 전부 기각.

또한 Holm은 "$p_j\lt p_{(L)}$" (L번째는 기각 안 함), BH는 "$p_j\le p_{(L)}$" (L번째 포함 기각).

**📝 내 노트 (slides 26–27 뒤) — 교수님 이야기**

p₁부터 pₙ 순서대로 나열 (작은 것부터). m = 가설의 전체 개수. 이 조건을 만족하는 maximum 값 L, 그 L보다 작은 것 컨트롤(기각). 분율이 q 분율만큼은 허락할 수 있다. **FDR로 갔더니 재현성이 잘 안 됨 → 그래서 FWER로 갔음 → 그런데 FWER은 너무 harsh함.** 요즘엔 **5×10⁻⁸ 정도로 GWAS 분석에서 p-value** 사용.

**💡 5×10⁻⁸은 어디서 왔나?**

유전체 전체에서 독립적인 검정이 대략 100만 개(10⁶)라고 보고 Bonferroni를 적용: $0.05/10^6=5\times10^{-8}$. 즉 GWAS의 genome-wide significance는 사실상 **FWER 통제**.

🧮 다중검정 계산기 — Bonferroni · Holm · Benjamini–Hochberg

p-value들 (쉼표/공백 구분)
α / q

**🎓 교수님 강조 — 녹음③ 44:09–47:37 (21:23~)**

- FDR = **기각한 것 중 잘못 기각한 것의 비율**을 q 이하로. q = 0.05 → “내가 기각한 것 중에 5%는 틀리는 걸 봐주겠다.” (FWER는 단 하나라도 틀리지 않게.)
- BH 절차: p를 작은 순으로 정렬 → $p_{(j)}\le qj/m$을 만족하는 최대 j = L → $p\le p_{(L)}$인 것을 모두 기각. 그림에서는 직선 qj/m 아래의 점들을 기각.
- “왜 FDR로 갔는지 알겠죠?” — 기각되는 게 엄청나게 많아진다.
- 교수님 질문 **“FDR로 갔더니 역사적으로 어떻죠?”** → 재현이 안 되는 연구가 너무 많이 나와 다시 FWER로 → 너무 보수적이라 또 안 나와 → 사회적 합의 **p < 5×10⁻⁸** (현재 GWAS 기준). “이게 살아 움직이는 거예요.”

#### 13.6 Re-sampling (permutation) p-value (slides 29–34)

📑 핸드아웃 slides 29–34 · 6장 · 클릭하면 크게 보기

지금까지는 $H_0$ 하에서 검정통계량 T의 분포(예: N(0,1))를 안다고 가정했다. **이론적 귀무분포를 모르면?** (예: $n_X, n_Y$가 작아 t-통계량의 분포를 모름) → **permutation / re-sampling**.

1. 원래 데이터 $x_1,\dots,x_{n_X}$, $y_1,\dots,y_{n_Y}$로 two-sample t-통계량 T 계산.
2. b = 1, …, B (B는 1,000처럼 큰 수)에 대해:
   1. $n_X+n_Y$개 관측을 무작위로 섞는다.
   2. 앞의 $n_X$개를 $x^*$, 나머지를 $y^*$라 부른다.
   3. 섞은 데이터로 t-통계량 $T^{*b}$ 계산.
3. p-value $=\dfrac{\sum_{b=1}^{B}1\big(|T^{*b}|\ge|T|\big)}{B}$.

- 유전자 발현 11번째 유전자: T = −2.0936, 이론 p = 0.041, re-sampling p = 0.042 (귀무분포가 거의 정규 → 비슷).
- 877번째 유전자: T = −0.5696, 이론 p = 0.571, re-sampling p = **0.673** (재표집 귀무분포가 정규가 아님(쌍봉) → 차이).
- 이론적 귀무분포가 없거나 엄격한 가정이 필요할 때 유용 — "그러니 항상 유용!" 확장하면 FDR 통제에도 쓸 수 있고, t-test 외 다른 통계량에도 적용 가능.

#### 13.7 연구 사례: 고차원 데이터의 발견과 재현성 (slides 35–39)

📑 핸드아웃 slides 35–39 · 5장 · 클릭하면 크게 보기

- **Estimating the number of true discoveries in genome-wide association studies** (Statistics in Medicine, 2011): 상위 SNP들 중 진짜 연관된 것의 수(TDN, true discovery number)를 신뢰하한과 함께 추정하는 모형-무관(model-free) 절차. 귀무 상황(연관 SNP 없음)과 비귀무 상황(10개 연관) 시뮬레이션, AMD 데이터 적용.
- **Nonparametric estimation of the rediscovery rate** (Statistics in Medicine, 2016): **RDR**(rediscovery rate) = 한 연구에서 유의한 발견 중 검증(validation) 연구에서 재현될 것으로 기대되는 비율, 검증연구의 FDR(vFDR). RDR과 FDR의 연결이 **"FDR이 낮아도 유의한 결과의 재현이 어려울 수 있는 이유"**를 설명.
- **Overall assessment for selected markers from high-throughput data** (Statistics in Medicine): training에서 선택된 마커를 validation에서 재검정할 때, 선택 편향을 무시한 단순 통합 P-value(메타분석)는 과도하게 낙관적 → **selection-adjusted FDR (sFDR)** 제안.

**🎓 연결고리**

교수님 노트 코멘트("FDR로 갔더니 재현성이 잘 안 됨 → FWER로 → 너무 harsh → GWAS 5×10⁻⁸")가 바로 이 논문들의 문제의식(재현성, rediscovery)과 이어집니다.

**🎓 교수님 강조 — 녹음③ 47:37–48:38 (21:27~)**

유의하게 찾아진 결과가 **다시 재현될 가능성**을 따지려면 그에 맞는 측도(재발견율·재현율, 위의 RDR 등)가 필요하다 — FDR·FWER 논쟁의 연장선. 강의는 여기서 마무리.

LECTURE · 2026-12-02 녹음 3개 + 칠판 + 노트

### 강의 흐름 & 교수님 강조 포인트

녹음을 자동 전사한 내용에서 교수님이 반복하거나 강조한 부분, 학생에게 던진 질문을 뽑았습니다. 시험 직전에는 이 페이지와 공식 요약만 봐도 핵심을 다시 떠올릴 수 있습니다.

**🎙️ 녹음 3개 · 2시간 36분**

① 18:33 – 19:30 · ② 19:42 – 20:32 · ③ 20:39 – 21:28

**📚 다룬 범위**

Ch10 딥러닝 → Ch11 생존분석 → Ch13 다중검정 (비지도 학습 Ch12는 제외)

**📅 공지 (녹음③ 48:38)**

다음 주 = **조별 프로젝트 발표**, 그다음 주 = **기말고사** (같은 요일이면 12/9, 12/16).

각 절 끝의 **🎓 교수님 강조** 상자에 녹음 위치(예: 녹음① 37:15)를 달아 두었습니다. Ch13은 강의 시간이 약 13분으로 짧았고 교수님이 “FDR과 FWER 정도의 개념”을 핵심으로 정리했으니, Holm·permutation·연구 사례는 핸드아웃으로 보충하세요.
