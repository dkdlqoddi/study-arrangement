<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 13차시 학습자료 (HTML 학습자료 변환본) (6/7)

> 원본: `machine_learning_for_health_science/20261202/20261202_study_guide.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 585개 · 객관식 49문항 · 플래시카드 56장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 녹음 전사 원문은 비공개로 분리했습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님).
> [◀ 이전 부분](study_guide_summary_part05.md) · [다음 부분 ▶](study_guide_summary_part07.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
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

### 개념 퀴즈

선택지를 누르면 바로 채점되고 해설이 열립니다. 틀린 문제는 해설의 링크로 본문을 다시 보세요. "틀린 문제만"으로 오답 노트처럼 쓸 수 있습니다.

0 / 0
49문항 중 0문항 풀이

Q1 · Ch10

단일 은닉층 신경망에서 활성화 함수가 선형($g(z)=z$)이면 모형 $f(X)$는?

A. 여전히 X의 비선형 함수다

B. X에 대한 선형모형으로 붕괴한다

C. 항상 로지스틱 회귀가 된다

D. 은닉층을 2개 이상 쌓으면 비선형이 된다

**정답: B**

해설: $f(X)=(\beta_0+\sum_k\beta_kw_{k0})+\sum_j(\sum_k\beta_kw_{kj})X_j$ — 새 절편과 새 계수를 가진 선형모형. 층을 쌓아도 선형의 합성은 선형. → 10.1

Q2 · Ch10

MNIST 신경망 784 → 256 → 128 → 10 (bias 포함)의 파라미터 수는?

A. 200,960

B. 234,752

C. 1,290

D. 235,146

**정답: D**

해설: $(784+1)\cdot256+(256+1)\cdot128+(128+1)\cdot10=235{,}146$. B는 bias(+1)를 뺀 값, A는 첫 층만. → 10.2

Q3 · Ch10

MNIST 출력층의 softmax 함수가 하는 일은?

A. 10개의 출력값 $Z_m$을 합이 1인 확률 $\Pr(Y=m\mid X)$로 바꾼다

B. 은닉층의 기울기 소실을 막는다

C. 입력 픽셀 값을 0–1로 정규화한다

D. 파라미터 수를 줄이는 정규화 방법이다

**정답: A**

해설: $f_m(X)=e^{Z_m}/\sum_\ell e^{Z_\ell}$. 이 확률로 cross-entropy(음의 다항 로그가능도)를 최소화한다. → 10.2

Q4 · Ch10

2×2 max pooling에 대한 설명으로 옳은 것은?

A. 2×2 블록의 평균을 취해 원소 수를 1/2로 줄인다

B. 필터와의 내적으로 edge를 강조한다

C. 블록의 최댓값만 남겨 원소 수를 1/4로 줄이고, 작은 위치 변화에 둔감하게 만든다

D. 학습해야 할 가중치가 가장 많은 층이다

**정답: C**

해설: Pooling에는 학습할 가중치가 없다. 최댓값의 위치가 블록 안에서 바뀌어도 결과가 같다 = locational invariance. B는 convolution 설명. → 10.3

Q5 · Ch10

CNN의 convolution filter에 대한 설명으로 옳은 것은?

A. 사람이 미리 설계한 edge 검출 필터만 사용한다

B. 필터의 가중치는 학습 과정에서 추정되며, 각 필터가 새로운 channel(feature map)을 만든다

C. 필터 크기는 항상 입력 이미지와 같다

D. 필터를 적용하면 출력이 항상 입력보다 커진다

**정답: B**

해설: 필터는 보통 3×3처럼 작고, 이미지 위를 이동하며 내적을 계산한다. 출력 크기 $(n-f)/s+1$ → 보통 작아짐. → 10.3

Q6 · Ch10

RNN의 핵심 특징은?

A. 시퀀스의 각 단계마다 서로 다른 가중치를 쓴다

B. 시퀀스를 평균 내어 하나의 벡터로 만든다

C. 단어의 순서를 무시한다 (bag-of-words)

D. 같은 가중치 W, U, B를 모든 단계에서 공유하고, 직전 상태 $A_{\ell-1}$을 함께 입력받는다

**정답: D**

해설: $A_{\ell k}=g(w_{k0}+\sum_j w_{kj}X_{\ell j}+\sum_s u_{ks}A_{\ell-1,s})$. 가중치 공유 때문에 "recurrent". 노트: A는 단어 밑에 숨은 latent 감성 상태. → 10.4

Q7 · Ch10

IMDB 감성분류 결과에 대한 설명으로 옳은 것은?

A. bag-of-words + lasso 로지스틱(glmnet)이 88%로 LSTM(87%)과 비슷하거나 약간 높았다

B. 단순 RNN이 가장 좋았다

C. LSTM이 95%로 최고였다

D. 딥러닝은 항상 glmnet보다 10%p 이상 좋다

**정답: A**

해설: RNN 76% → LSTM 87% → glmnet 88%. 95%는 2020년 무렵 최고 기록(다른 모형). 잡음이 있는 문제에선 단순 모형도 강하다. → 10.4

Q8 · Ch10

교재(slide 33)가 말하는 "딥러닝이 특히 잘 되는 상황"은?

A. 데이터가 작고 잡음이 많을 때

B. 해석 가능성이 가장 중요할 때

C. signal-to-noise ratio가 높고 데이터가 클 때 (이미지 인식, 번역)

D. tabular(엑셀형) 데이터일 때

**정답: C**

해설: 잡음이 많으면 AR(5), glmnet 같은 단순 모형이 비슷하거나 낫다 → Occam's razor. 노트: tabular에서 딥러닝은 아직 잘 못 이긴다(TabPFN도 주장만큼은 아니었음). → 10.6

Q9 · Ch10

Dropout 정규화에 대한 설명으로 옳은 것은?

A. 입력 데이터 행의 일부를 영구적으로 삭제한다

B. SGD 업데이트마다 unit을 확률 φ로 제거하고 남은 가중치를 $1/(1-\phi)$배 한다 — ridge와 비슷한 효과

C. learning rate를 φ배로 줄인다

D. 남은 가중치를 φ배로 줄인다

**정답: B**

해설: 선형회귀에서는 dropout이 ridge와 동등함을 보일 수 있다. 랜덤 포레스트에서 변수를 무작위로 빼는 것과 비슷. → 10.8

Q10 · Ch10

n = 60,000, minibatch 크기 128로 SGD를 돌릴 때 1 epoch는 몇 번의 업데이트인가?

A. 128

B. 60,000

C. 7,680,000

D. 약 469

**정답: D**

해설: epoch = 전체 n개를 한 번 다 처리하는 minibatch 업데이트 수 = 60,000/128 ≈ 469. → 10.8

Q11 · Ch10

Double descent에 대한 설명으로 옳은 것은?

A. d > n 영역에서 잔차 0인 해 중 minimum-norm 해를 고르면, d가 커질수록 test error가 다시 줄 수 있다

B. 파라미터가 많을수록 test error는 항상 증가한다

C. training error가 0이면 반드시 심한 overfitting이다

D. d = n에서 test error가 최소가 된다

**정답: A**

해설: d = n(=20)에서 정확히 보간 → test error 폭증(최대). d가 더 커지면 $\sum\hat\beta_j^2$가 줄어 덜 구불구불한 해 → 두 번째 하강. → 10.9

Q12 · Ch10

기울기 소실(vanishing gradient)에 대한 설명으로 옳은 것은?

A. learning rate가 너무 커서 발산하는 현상

B. dropout으로 unit이 사라지는 현상

C. 층을 깊게 쌓으면 chain rule로 작은 미분값들이 곱해져 앞쪽 층의 기울기가 0에 가까워지는 현상

D. 데이터가 적을 때 생기는 편향

**정답: C**

해설: 노트: "층의 개수만큼 곱하는데 함수의 특성상 절대 클 수 없음 → 기울기 소실 → skip connection 등". RNN이 직전 효과만 강하게 남는 것도 같은 원인. → 10.7

Q13 · Ch10 · 🎙️ 강의

교수님이 강의 첫머리에 내린 (supervised) 딥러닝의 정의에 가장 가까운 것은?

A. 새로운 이미지·문장을 만들어 내는 생성형 모형

B. 가장 좋은 prediction을 위해 설명변수(feature)를 스스로 만들어 내는 과정까지 포함한 모형 — 마지막 단계는 그 설명변수들을 쓰는 선형(회귀)모형

C. 은닉층이 충분히 많으면 활성화 함수 없이도 비선형을 표현하는 모형

D. 손실함수 없이 데이터의 군집 구조를 찾는 비지도 학습 모형

**정답: B**

해설: 녹음① 00:02~: 마지막 층은 $A_1,\dots,A_K$를 설명변수로 쓰는 선형모형이고 β는 회귀계수처럼 해석된다. 핵심은 비선형 활성화 g — 선형이면 “새로운 게 아무것도 없다”. 대가는 해석이 너무 어렵다는 것(→ XAI). → 10.1

Q14 · Ch10 · 🎙️ 강의

교수님이 “결과적으로 모두 loss function을 regularization하는 것”이라며 ridge regression과 같은 (또는 근사적으로 같은) 효과라고 짚은 두 가지는?

A. Early stopping, 그리고 선형회귀에서 입력 X에 작은 정규 noise를 더해 적합하기

B. Max pooling, 그리고 flatten

C. Softmax 출력층, 그리고 cross-entropy 손실

D. 은닉 unit 수 늘리기, 그리고 learning rate 키우기

**정답: A**

해설: 녹음① 37:15~: early stopping은 “족보도 없는 방식처럼 보이지만 ridge 효과랑 똑같다(증명 가능)”. 입력 noise: $\mathbb E_\varepsilon\sum_i\big(y_i-(x_i+\varepsilon_i)^\top\beta\big)^2=\sum_i(y_i-x_i^\top\beta)^2+n\sigma^2\lVert\beta\rVert^2$ → λ = nσ²인 ridge. 이미지 augmentation도 같은 원리. → 10.8

Q15 · Ch11

관측값이 $(Y=24,\ \delta=0)$인 환자에 대한 설명으로 옳은 것은?

A. 24개월에 사망했다

B. 최소 24개월은 생존했고, 실제 사건 시간 T는 24보다 크다 ("24+")

C. 24개월 이전 어느 시점에 사망했다 (left censoring)

D. 정보가 없으므로 분석에서 제외해야 한다

**정답: B**

해설: δ = 1(T ≤ C) = 0 → T > C = 24 (right censoring). censored 관측도 "24개월까지는 살아 있었다"는 귀중한 정보 — 버리면 안 된다. → 11.2

Q16 · Ch11

BrainCancer에서 $S(20)$을 "Y > 20인 비율 = 48/88 ≈ 55%"로 추정하면 안 되는 이유는?

A. 사망자가 과대 보고되어서

B. KM 추정치는 항상 단순 비율보다 낮기 때문에

C. 20개월 이후의 사망자를 세지 않아서

D. 20개월 전에 censored된 17명을 사망한 것처럼 취급해 과소추정되기 때문에

**정답: D**

해설: Y < 20인 40명 중 17명은 censored → 이들이 20개월을 넘겨 살았을 수도 있다. KM 추정치는 71%. → 11.4

Q17 · Ch11

강의 예제(5명: 1 사망, 2 censored, 3 사망, 4 censored, 5 사망)에서 두 번째 사망 직후의 $\hat S(t)$는?

A. 0.533

B. 0.600

C. 0.640

D. 0.400

**정답: A**

해설: 첫 사망: 4/5 = 0.8. 두 번째 사망 시점의 risk set = {3, 4, 5} (2는 censored로 빠짐) → $0.8\times2/3=0.533$. → 11.4

Q18 · Ch11

hazard function $h(t)$에 대한 설명으로 옳은 것은?

A. t 시점까지 사망할 누적 확률이다

B. 항상 0과 1 사이의 확률이다

C. t까지 생존했다는 조건에서 바로 다음 순간의 사망 '율'(rate)로, 1보다 클 수 있다

D. 생존함수의 역수이다

**정답: C**

해설: 조건부 확률을 Δt로 나눈 극한 = intensity(force of mortality). $h(t)\Delta t$가 근사 확률. 노트: "hazard와 risk는 구분". → 11.3

Q19 · Ch11

밀도함수 f, 생존함수 S, 위험함수 h의 관계로 옳은 것은?

A. $h(t)=S(t)/f(t)$

B. $h(t)=f(t)/S(t)$

C. $S(t)=1+F(t)$

D. $f(t)=h(t)/S(t)$

**정답: B**

해설: $h=f/S=-\frac{d}{dt}\log S$, $S(t)=\exp(-\int_0^t h)$. 하나를 알면 나머지가 결정된다 (칠판: "밀도 ⟺ S(t)"). → 11.3

Q20 · Ch11

Cox 모형 $h(t\mid x)=h_0(t)e^{\beta x}$에서 x가 0/1 이진 변수일 때 옳은 것은?

A. hazard ratio는 β이다

B. hazard ratio는 시간에 따라 변한다

C. 절편 $\beta_0$를 따로 추정한다

D. hazard ratio는 $e^\beta$이고 시간 t와 무관하다

**정답: D**

해설: $\frac{h_0(t)e^\beta}{h_0(t)}=e^\beta$ — $h_0(t)$가 약분되어 t가 사라짐 → proportional hazards. 절편은 $h_0$에 흡수. → 11.7

Q21 · Ch11

Partial likelihood에 대한 설명으로 옳은 것은?

A. 각 사건 시점의 risk set에서 "바로 그 사람이 사건을 겪을 조건부 확률"을 곱한 것으로, $h_0(t)$가 소거된다

B. censored 관측을 포함한 모든 관측의 밀도함수를 곱한 것이다

C. $h_0(t)$를 Weibull로 가정해야만 계산할 수 있다

D. censored 관측은 분모의 risk set에도 들어가지 않는다

**정답: A**

해설: 곱은 δ = 1인 관측에 대해서만, 하지만 censored 관측도 censoring 전까지는 분모(risk set)에 들어간다. 노트: "baseline hazard 없이 HR을 다이렉트로 구할 수 있는 요물". → 11.8

Q22 · Ch11

단일 이진 공변량만 넣은 Cox 모형에서 $H_0:\beta=0$에 대한 어떤 검정이 log-rank test와 정확히 같은가?

A. Wald test

B. Likelihood ratio test

C. Score test

D. Two-sample t-test

**정답: C**

해설: R 출력에도 "Score (logrank) test"라고 표시. LRT·Wald는 점근적으로만 같다 (예: 1.44 / 1.42 / 1.44). 교수님이 강의에서 "세 종류 다 알고 있나요?"라고 물어본 부분. → 11.6

Q23 · Ch11

동점(tied failure times) 처리 방법 중 R `coxph`의 기본값이며, 노트에서 "default로 많이 씀, 충분함"이라고 한 것은?

A. Breslow

B. Efron

C. Exact

D. Kaplan

**정답: B**

해설: Breslow = 가장 거친 근사, Efron = 중간(기본값), Exact = 가장 정확하지만 느림. → 11.8

Q24 · Ch11

Cox lasso의 λ를 교차검증으로 정할 때 노트에서 강조한 점은?

A. LOOCV가 가장 정확하므로 LOOCV를 쓴다

B. 예측 생존시간과 실제 생존시간의 MSE를 기준으로 쓴다

C. censored 관측은 CV에서 제외한다

D. held-out 데이터가 작으면 risk set을 만들 수 없어 partial likelihood를 계산할 수 없으므로 fold를 크게 잡는다

**정답: D**

해설: "LOOCV같이 데이터를 적게 남기면 이걸 계산할 수가 없다 → fold를 크게". 기준은 partial likelihood deviance 또는 C-index (cv.glmnet type.measure="C"). → 11.10

Q25 · Ch11

Harrell's C-index의 의미는?

A. 순서를 판단할 수 있는 쌍 중, 먼저 사건이 일어난 사람의 예측 위험점수가 더 높은 쌍의 비율

B. 예측 생존시간과 실제 생존시간의 상관계수

C. 0이면 무작위 예측이다

D. censored 관측끼리의 쌍도 모두 포함한다

**정답: A**

해설: 0.5 = 무작위, 1 = 완벽. 먼저 끝난 사람이 censored인 쌍은 누가 먼저 사건을 겪었는지 모르므로 제외. Publication test set C = 0.733. → 11.11

Q26 · Ch11

상태가 아주 나쁜 환자들이 일찍 연구에서 이탈(censored)했는데 이를 무시하고 분석하면?

A. 생존을 과소추정한다

B. 생존을 과대추정한다

C. KM이 자동으로 보정하므로 영향이 없다

D. hazard ratio가 정확히 1이 된다

**정답: B**

해설: independent censoring 위반: 곧 사망했을 사람들이 risk set에서 빠지고, 남은 사람들은 상대적으로 건강 → 생존 과대추정. 교수님: "왜 도망갔을까를 아주 심각하게 고민". → 11.2

Q27 · Ch11

Publication 데이터에서 `posres`의 log-rank p = 0.36이었지만, 모든 공변량을 넣은 Cox 모형에서는 매우 유의했다(β = 0.55). 가장 적절한 해석은?

A. Cox 모형이 틀렸다

B. log-rank 검정은 censoring을 무시하기 때문이다

C. 다른 공변량(impact 등)을 보정하자 가려져 있던 posres의 효과가 드러났다

D. 두 분석의 표본 수가 달랐기 때문이다

**정답: C**

해설: 다변량 보정 후 positive 결과 연구의 출판 "hazard"가 $e^{0.55}\approx1.7$배 → 더 빨리 출판. adjusted survival curve에서 차이가 뚜렷. → 11.9

Q28 · Ch11

R 출력 `sexMale: exp(coef) = 1.503, lower .95 = 0.769, upper .95 = 2.939`에 대해 옳은 것은?

A. 남성의 사망 위험이 유의하게 1.5배 높다

B. 신뢰구간은 1.503 ± 1.96 × SE로 계산했다

C. 여성의 HR이 1.503이다

D. 신뢰구간이 1을 포함하므로 5% 수준에서 유의하지 않다

**정답: D**

해설: CI = $\exp(0.4077\pm1.96\times0.342)$ — 계수 척도에서 만들고 지수. 여성 대 남성 HR은 exp(−coef) = 0.665. p = 0.233. → 11.9

Q29 · Ch11

비례위험(PH) 가정이 위배되었을 가능성을 가장 강하게 시사하는 것은?

A. 두 그룹의 KM 생존곡선이 교차한다

B. 두 그룹의 생존곡선이 서로 교차하지 않고 벌어진다

C. 두 그룹의 log hazard 차이가 시간에 따라 일정하다

D. HR의 신뢰구간이 넓다

**정답: A**

해설: PH가 성립하면 $S(t\mid x)=S_0(t)^{e^{x\beta}}$ → 곡선이 교차할 수 없다. 노트: "교차가 일어나는 데이터는 안 맞는 대표적인 증거". → 11.7

Q30 · Ch11 · 🎙️ 강의

두 집단의 생존곡선이 크게 다르지만 중간에 **교차**한다. 교수님이 “질문 하나 할까요?”라며 짚은 log-rank test의 문제는?

A. 교차 여부와 관계없이 log-rank의 검정력은 항상 높다

B. 교차하면 log-rank 통계량의 분모(분산)가 0이 된다

C. 앞쪽의 (O − E) 플러스와 뒤쪽의 마이너스가 상쇄되어, 곡선이 엄청 달라도 기각하지 못할 수 있다

D. 교차하면 censoring이 자동으로 informative가 된다

**정답: C**

해설: $W=\sum_k\big(q_{1k}-\mathbb E[q_{1k}]\big)/\sqrt{\sum_k\mathrm{Var}(q_{1k})}$는 부호 있는 합이라 cancel out된다. 교수님의 아이디어: 부호가 사라지도록 제곱형 통계량을 쓰면 된다. 교차는 PH 가정 위배의 대표 증상이기도 하다. → 11.5

Q31 · Ch11 · 🎙️ 강의

“The Hazards of Hazard Ratios”로 대표되는 인과추론 쪽 주장과 교수님의 정리로 옳은 것은?

A. Cox 모형은 틀렸으므로 생존분석에서 완전히 버려야 한다

B. HR은 인과 효과의 측도로 부적절하니 survival curve로 비교하자는 것이며, 그 곡선은 Cox를 적합한 뒤 유도해 보고할 수 있다

C. survival curve는 보고하지 말고 log-rank p-value만 보고해야 한다

D. hazard는 확률이므로 HR은 risk ratio와 항상 같다

**정답: B**

해설: 녹음② 35:03~: 시점 t의 hazard는 “t까지 살아남은 사람”끼리의 비교라, 무작위 배정이라도 시간이 지나면 두 군의 구성이 달라진다 → 인과 효과 측도로 부적절. NEJM·Lancet·JAMA에서도 survival curve 비교가 빠르게 표준이 되는 중. 단 “Cox PH 모델을 아예 버리라는 뜻은 아니니 오해하지 마세요.” → 11.7

Q32 · Ch11 · 🎙️ 강의

교수님이 “non-parametric, parametric이 섞여 있으면 뭐라 그러죠?”라고 물으며 설명한 Cox PH 모형의 성격으로 옳은 것은?

A. 데이터의 절반만 쓰므로 semi-parametric이다

B. 사건 시간이 정규분포를 따른다고 가정하는 완전 모수적 모형이다

C. 중도절단된 관측치를 버리고 적합하는 비모수 모형이다

D. $h_0(t)$는 형태를 정하지 않고(비모수) $e^{x\beta}$ 부분만 모수적이라 semi-parametric이며, 분포 가정이 없어 robust하다

**정답: D**

해설: 녹음② 31:38~: $h_0(t)$를 지정하지 않음 = 사건 시간의 분포를 가정하지 않음 → “매우 robust”, “Cox가 세상에 기여한 가장 중요한 공헌”. Weibull처럼 $h_0$를 지정하면 완전 모수적 모형. → 11.7

Q33 · Ch11 · 🎙️ 강의

교수님이 실제 생존분석 연구에서 “가장 어렵다”고 강조한 부분은?

A. time zero(언제부터 시간을 잴지 — 진단일? 수술일?)와 사건·노출을 연구 목적에 맞게 정의하는 것

B. Kaplan–Meier 곱셈 계산

C. log-rank 분산 공식의 finite-sample correction

D. R에서 survfit 함수를 호출하는 것

**정답: A**

해설: 녹음① 42:42~: “정의만 되면 그다음 분석은 루틴.” 나이·BMI를 어떻게 코딩할지 같은 선택이 “연구자의 색깔”이고, 조합이 1,000개라면 LLM이 검토해 주는 건 “절반의 절반도 안 되는” 수준. → 11.1

Q34 · Ch11 · 🎙️ 강의

간 이식을 받은 환자군과 받지 않은 환자군의 생존을 단순 비교했더니 이식군이 3년 더 오래 살았다. 교수님이 지적한 문제는?

A. censoring 비율이 너무 높아서 KM을 쓸 수 없다

B. 이식군은 이식받을 때까지 살아 있어야 했으므로 그 기간만큼 생존을 “먹고 들어간” immortal time bias — 노출을 time-dependent covariate로 다뤄야 한다

C. 이식 여부는 이진 변수라 Cox 모형에 넣을 수 없다

D. log-rank test 대신 t-test를 써야 한다

**정답: B**

해설: 녹음③ 29:58~: 대기 중 사망한 사람은 모두 비이식군으로 몰린다. “6개월 이상 약을 먹은 군 vs 안 먹은 군”도 같은 문제. 극복 방안 중 하나가 time-dependent Cox. → 11.12

Q35 · Ch11 · 🎙️ 강의

C-index를 계산하려고 두 사람을 비교한다. A는 t = 5에 사망, B는 t = 8에 censoring되었다. 이 쌍은 어떻게 처리하나?

A. censoring이 있으므로 무조건 버린다

B. 판단할 수 없으므로 0.5점을 준다

C. A의 사건(5)이 B의 censoring(8)보다 앞서므로 A가 먼저 사건을 겪은 것이 확실 → 비교에 사용한다

D. B도 t = 8에 사건이 일어난 것으로 간주한다

**정답: C**

해설: 녹음③ 25:01~: “한 명이 censoring이라고 무조건 버리는 건 아니다.” 반대로 B가 t = 3에 censoring되었다면 B가 5 이전에 사건을 겪었는지 모르므로 비교 불가. → 11.11

Q36 · Ch13

p-value의 정의로 옳은 것은?

A. 귀무가설이 참일 확률

B. 대립가설이 참일 확률

C. 귀무가설이 참이라는 가정 하에서, 관측된 것만큼 또는 더 극단적인 검정통계량이 나올 확률

D. Type II error를 범할 확률

**정답: C**

해설: "$H_0$ 하에서"가 핵심. T = 2.33 (N(0,1)) → 양측 p ≈ 0.02. → 13.1

Q37 · Ch13

교수님 비유로 Type I error는?

A. 죄 있는 사람을 풀어주는 것

B. 무죄인 사람을 감옥에 넣는 것

C. 죄 있는 사람을 감옥에 넣는 것

D. 재판을 하지 않는 것

**정답: B**

해설: Type I = $H_0$(무죄)가 참인데 기각(유죄 판결) = false positive. Type II = 거짓인 $H_0$를 기각 못 함(죄인 석방). → 13.1

Q38 · Ch13

모두 참인 독립 귀무가설 20개를 각각 α = 0.05로 검정할 때 FWER은?

A. 0.05

B. 0.25

C. 1.00

D. 약 0.64

**정답: D**

해설: $1-(1-0.05)^{20}=1-0.358=0.642$. 아래 FWER 곡선에서 m을 바꿔 보세요. → 13.2

Q39 · Ch13

m = 5, α = 0.05일 때 Bonferroni 기준(이보다 작으면 기각)은?

A. 0.01

B. 0.25

C. 0.05

D. 0.0125

**정답: A**

해설: α/m = 0.05/5 = 0.01. 동치 표현: p-value × m < α (노트: "곱하기 가설 개수"). D는 Holm의 두 번째 기준 α/4. → 13.3

Q40 · Ch13

Fund 예제 p-value (One 0.006, Two 0.918, Three 0.012, Four 0.601, Five 0.756), α = 0.05에서 Holm이 기각하는 매니저는?

A. One만

B. 없음

C. One과 Three

D. One, Three, Four

**정답: C**

해설: 0.006 < 0.05/5 = 0.01 ✓, 0.012 < 0.05/4 = 0.0125 ✓, 0.601 > 0.05/3 ✗ → L = 3. Bonferroni는 One만. → 13.4

Q41 · Ch13

Holm과 Bonferroni의 비교로 옳은 것은?

A. Holm은 FDR을 통제하는 방법이다

B. Holm도 FWER을 α로 통제하며, Bonferroni가 기각하는 가설은 Holm도 항상 기각한다

C. Bonferroni가 항상 더 많이 기각한다

D. Holm은 검정 간 독립 가정이 반드시 필요하다

**정답: B**

해설: Holm의 첫 기준이 α/m(=Bonferroni)이고 이후 기준은 더 관대. 독립 가정 불필요 → "Holm is a better choice!" (slide 22). → 13.4

Q42 · Ch13

False discovery rate(FDR)의 정의는?

A. $\Pr(V\ge1)$

B. $E(V)$

C. $V/m$

D. $E(V/R)$

**정답: D**

해설: 기각한 것(R) 중 거짓 기각(V)의 기대 비율. A는 FWER. 20,000개 약물 후보에서 유망한 것을 추리는 과학자에게 필요한 것은 FDR. → 13.5

Q43 · Ch13

Benjamini–Hochberg 절차에서 L은?

A. $p_{(j)}\lt qj/m$를 만족하는 가장 큰 j

B. 처음으로 $p_{(j)}\gt qj/m$가 되는 j

C. $p_{(j)}\lt q/m$인 j의 개수

D. $p_{(j)}\lt q$인 j의 개수

**정답: A**

해설: BH = max(step-up). 중간에 기준을 넘는 p가 있어도 더 큰 j에서 기준 아래면 그 아래를 모두 기각. B처럼 "처음 실패에서 멈춤"은 Holm(min)의 방식. → 13.5

Q44 · Ch13

p = 0.001, 0.009, 0.012, 0.020, 0.041, 0.300, α = q = 0.05일 때 (Bonferroni, Holm, BH)의 기각 개수는?

A. (1, 1, 1)

B. (1, 2, 4)

C. (1, 3, 5)

D. (2, 3, 6)

**정답: C**

해설: Bonferroni 0.0083 → 1개. Holm: 0.0083, 0.010, 0.0125 통과, 0.020 > 0.0167에서 멈춤 → 3개. BH: 0.041 < 0.0417 → L = 5 → 5개. → 연습문제 17

Q45 · Ch13

Re-sampling(permutation) p-value가 특히 유용한 경우는?

A. 표본이 매우 클 때만

B. 이론적 귀무분포를 모르거나 그 가정이 의심스러울 때 (예: 작은 표본)

C. FWER을 자동으로 통제하고 싶을 때

D. 항상 이론적 p-value와 같은 값을 주므로 의미 없다

**정답: B**

해설: 라벨을 B번 섞어 $T^{*b}$의 분포로 귀무분포를 근사. 877번째 유전자: 이론 0.571 vs 재표집 0.673 (귀무분포가 정규가 아님). → 13.6

Q46 · Ch13

노트에서 교수님이 언급한, 요즘 GWAS 분석에서 쓰는 p-value 기준은?

A. 0.05

B. 0.01

C. 5 × 10⁻⁴

D. 5 × 10⁻⁸

**정답: D**

해설: "FDR로 갔더니 재현성이 잘 안 됨 → FWER로 → 너무 harsh → 5×10⁻⁸". ≈ 0.05 / 10⁶ (약 100만 개 독립 검정의 Bonferroni). → 13.5

Q47 · Ch13

m개 가설검정의 결과표(V, S, U, W, R)에서 실제로 관측할 수 있는 양은?

A. R (총 기각 수)

B. V (거짓 기각 수)

C. S (올바른 기각 수)

D. $m_0$ (참인 귀무가설 수)

**정답: A**

해설: 어떤 가설이 실제로 참인지 모르므로 V, S, $m_0$는 관측 불가. 그래서 FWER·FDR 같은 "기대값/확률"로 통제한다. → 13.2

Q48 · Ch13 · 🎙️ 강의

교수님이 “100% 틀린 거예요”라고 한 p-value 계산 방법은?

A. permutation으로 귀무분포를 만들어 꼬리 확률을 구한다

B. 관측 데이터를 bootstrap해 통계량 분포를 만들고 그 꼬리 확률을 p-value로 쓴다

C. 대표본에서 정규근사로 귀무분포를 구한다

D. 귀무가설 하의 이론 분포(t, χ²)로 계산한다

**정답: B**

해설: 녹음③ 36:06~: 데이터가 대립가설을 따르면 bootstrap 분포는 대립가설 하의 분포. 모든 p-value는 귀무가설 하에서 계산해야 한다 → 귀무분포가 필요하면 permutation. → 13.1, 13.6

Q49 · Ch13 · 🎙️ 강의

유전체 연구에서 다중검정 기준이 바뀌어 온 흐름으로 교수님이 설명한 것은?

A. 처음부터 FDR만 썼고 지금도 q = 0.05가 표준이다

B. 다중검정 보정 없이 p < 0.05를 쓰기로 합의했다

C. Holm 방법이 표준이 되어 5×10⁻⁸ 기준은 더 이상 쓰지 않는다

D. Bonferroni(FWER)는 너무 보수적 → FDR로 → 재현되지 않는 결과가 많아 다시 FWER로 → 너무 엄격해 사회적 합의 $p\lt5\times10^{-8}$

**정답: D**

해설: 녹음③ 46:41~: “FDR로 갔더니 재현성이 안 되는 연구가 너무 많이 나오기 시작했죠 … 그래서 사람들이 약속했어요, 5×10⁻⁸승으로 그냥 하자.” “이게 살아 움직이는 거예요.” → 13.5

RECALL · 플래시카드 56장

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
