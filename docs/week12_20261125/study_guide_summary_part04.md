<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 12차시 학습자료 (HTML 학습자료 변환본) (4/6)

> 원본: `machine_learning_for_health_science/20261125/20261125_학습자료.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 684개 · 객관식 16문항 · 플래시카드 40장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 녹음 전사 원문은 비공개로 분리했습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님).
> [◀ 이전 부분](study_guide_summary_part03.md) · [다음 부분 ▶](study_guide_summary_part05.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
#### 2-7. 시계열 예측: NYSE 데이터, RNN vs Autoregression (슬라이드 25–31)

**📚 수업 범위 안내**

슬라이드 22–31(임베딩, LSTM, NYSE 시계열·AR 비교)은 **수업 시간에 직접 다루지 않았습니다**. 교수님은 RNN을 state-space 관점으로 설명하고 넘어가셨어요(위 2-6절). 아래 내용은 교재 기반 자습용 정리입니다 — 결론(“단순한 AR(5)가 RNN과 비슷하다”)은 2-8절의 signal-to-noise 메시지와 연결되니 함께 기억하세요.

[그림: Ch10 Deep Learning · 슬라이드 25 NYSE 세 시계열(1962–1986); 빨간 선 이후가 테스트 기간]

[그림: Ch10 Deep Learning · 슬라이드 26 log trading volume, DJ return, log volatility — 내일의 거래량 예측]

- 1962-12-03 ~ 1986-12-31 일별 세 시계열 (6,051 거래일): **log trading volume**(유통 주식 대비 거래 비율, 100일 이동평균 대비, 로그), **Dow Jones return**(연속 거래일 DJIA 로그 차이), **log volatility**(일별 가격 변동 절댓값 기반).
- 목표: 오늘까지의 값(세 시계열)을 보고 **내일의 log trading volume** 예측.

[그림: Ch10 Deep Learning · 슬라이드 27 자기상관(ACF): 시차 ℓ의 상관이 상당 → 과거 값이 예측에 유용]

- 시차 ℓ의 **자기상관** = ℓ일 떨어진 모든 쌍 $(v_t,v_{t-\ell})$의 상관.
- 상당한 크기 → 과거 값이 미래 예측에 도움.
- 특이한 점: 반응 $v_t$가 다른 시점에서는 **특징** $v_{t-\ell}$이 된다!

[그림: Ch10 Deep Learning · 슬라이드 28 시계열 하나로 RNN 학습셋 만들기: 길이 L(lag)의 미니 시계열]

$$
\begin{gathered}X_1=\begin{pmatrix}v_{t-L}\\r_{t-L}\\z_{t-L}\end{pmatrix},\ X_2=\begin{pmatrix}v_{t-L+1}\\r_{t-L+1}\\z_{t-L+1}\end{pmatrix},\ \dots,\ X_L=\begin{pmatrix}v_{t-1}\\r_{t-1}\\z_{t-1}\end{pmatrix}\\ Y=v_t\end{gathered}
$$

- 시계열은 하나뿐 → 길이 L(= **lag**)의 짧은 입력 순서열을 많이 뽑는다.
- T = 6,051, L = 5 → (X, Y) 쌍 **6,046**개. 처음 4,281개 학습, 다음 1,770개 테스트.
- lag step마다 은닉 유닛 12개인 RNN.

[그림: Ch10 Deep Learning · 슬라이드 29 RNN R² = 0.42 vs 어제 값 그대로(straw man) R² = 0.18]

- 테스트 기간 예측(주황) vs 실제(검정): **RNN R² = 0.42**.
- “straw man”(어제의 거래량으로 오늘 예측): R² = 0.18.

[그림: Ch10 Deep Learning · 슬라이드 30 AR(L): y를 M(시차 행렬)에 OLS 회귀 → 3L+1 열]

$$
\hat v_t=\hat\beta_0+\hat\beta_1v_{t-1}+\hat\beta_2v_{t-2}+\cdots+\hat\beta_Lv_{t-L}
$$

- RNN forecaster는 구조적으로 전통적 **자기회귀(autoregression)**와 비슷.
- 반응 $\mathbf{y}=(v_{L+1},\dots,v_T)$, 설계행렬 $\mathbf M$의 각 행 = (1, 직전 L개 값) → OLS = **AR(L)**.
- DJ_return, log_volatility의 시차도 넣으면 열 수 = **3L+1**.

[그림: Ch10 Deep Learning · 슬라이드 31 AR(5) R² 0.41 (16개 모수) ≈ RNN 0.42 (205개 모수); day_of_week 넣으면 모두 0.46]

| 모형 | R² | 모수 |
| --- | --- | --- |
| AR(5) | 0.41 | 16 = 3·5+1 |
| RNN | 0.42 | 205 |
| AR(5)를 신경망으로 적합 | 0.42 |  |
| + day_of_week (모든 모형) | 0.46 |  |

RNN 모수 205 = W: 12×(3+1) = 48, U: 12×12 = 144, B: 12+1 = 13. → **16개 모수의 AR(5)가 205개 모수의 RNN과 거의 같다**. 좋은 변수(요일) 하나 추가가 모형 복잡도보다 효과가 크다.

#### 2-8. RNN 요약과 “언제 딥러닝을 쓰나” (슬라이드 32–33)

[그림: Ch10 Deep Learning · 슬라이드 32 RNN 변형: 1D CNN, 다층 RNN, seq2seq(번역)]

- 가장 단순한 RNN만 다뤘고 복잡한 변형이 많다.
- 순서열을 **1차원 이미지**로 보고 CNN 적용(단어 임베딩 순서열 위로 필터를 미끄러뜨림).
- 은닉층을 여러 개 쌓을 수 있다(각 은닉층이 순서열, 이전 은닉층을 입력 순서열로).
- 출력도 순서열 가능 — 입력·출력이 은닉 유닛 공유 = **seq2seq**(언어 번역).

[그림: Ch10 Deep Learning · 슬라이드 33 딥러닝이 빛나는 곳: 높은 신호 대 잡음비. 아니면 Occam's razor — 단순한 모형 선호]

- CNN: 이미지 분류 대성공, **의료 진단**(디지털 유방촬영, 안과, MRI, X-ray)으로 확장 중. RNN: 음성, 번역, 예측.
- **항상 딥러닝?** 큰 성공은 대개 **signal-to-noise ratio가 높을 때**(이미지 인식, 번역): 데이터가 크고 과적합이 큰 문제가 아님.
- 잡음이 많은 데이터는 **단순한 모형이 더 나을 때가 많다**: NYSE에서 AR(5) ≈ RNN, IMDB에서 glmnet 선형모형 ≥ NN·RNN.
- **Occam's razor**: 똑같이 잘 되면 단순한 모형을 선호 — **더 해석 가능!**

**🎙️ 교수님: signal-to-noise ratio — “누가 봐도 같은 답이 나오는가” [녹음3 29:32] [녹음3 29:59] [녹음3 30:30] [녹음3 31:02] [녹음3 31:31] [녹음3 32:03]**

> 딥러닝을 언제 써야 하나: **signal-to-noise ratio가 높을 때** CNN, RNN, Transformer 계열이 굉장히 큰 성공을 거두고, 데이터셋이 충분히 크고 overfitting이 큰 이슈가 아닌 상황이면 딥러닝을 매우 추천합니다.

> S/N이 높다는 게 직관적으로 무슨 뜻일까요? 노이즈의 세기보다 신호의 세기가 훨씬 크다는 것 — **누가 봐도 똑같은 답을 할 수 있는 상황**이에요. 0이라고 쓴 이미지를 누가 봐도 5라고 하진 않잖아요. 그런 상황이라면 데이터만 충분히 많으면 딥러닝으로 풀 수 있어요. 그런데 의료·보건 문제는 이미지는 여기 속하지만, 보통 **tabular 데이터로 정리된 “5년 내 암에 걸릴 사람 맞혀 봐라”** 같은 건 잘 안 맞춰지죠 — 신호의 세기가 별로 높지 않아서요. 그런 데이터에서는 경험적으로 딥러닝을 쓰더라도 성능이 대폭 개선되는 경우가 생각보다 많지 않습니다.

> 이 척도를 잘 만드는 게 되게 중요한데 아직 잘 안 만들어져 있어요. S/N 인덱스가 얼마 이상이면 딥러닝, 얼마 이하면 옛날 방식이나 자료를 더 모으라는 식으로 연구자들이 파이프라인을 따라갈 수 있게 해 주는 지표가 있으면 좋겠습니다.

**🎯 시험 포인트: 딥러닝을 언제 쓰나**

- 판단 기준 = **signal-to-noise ratio** + 데이터 크기. S/N 높고 표본 큼 → 딥러닝. S/N 낮은 tabular(의료 EHR 등) → 단순 모형(lasso, AR, 로지스틱)이 비슷하거나 더 좋음.
- 근거 사례 2개를 수치로 기억: IMDB (lasso 88% vs NN ≈ 88%, RNN 76%, LSTM 87%), NYSE (AR(5) R² 0.41, 16 모수 vs RNN 0.42, 205 모수).
- Occam's razor — 해석 가능성.

**▸ Bag-of-words의 한계는 무엇이고, RNN은 이를 어떻게 다루나요?**

단어의 출현 여부만 보고 **순서·문맥**을 버린다(예: “not good”). RNN은 단어를 순서대로 처리하며 은닉상태 $A_\ell$에 과거 정보를 누적(기억)해 순서를 반영한다. (bigram/m-gram은 bag-of-words 안에서 국소 순서를 조금 반영하는 절충)

**▸ RNN에서 “recurrent”의 의미와 그 장점은?**

같은 가중치 W, U, B를 모든 시점 ℓ에서 재사용(가중치 공유)하며 이전 은닉상태를 다시 입력으로 쓰는 것. 모수 수가 순서열 길이와 무관해지고, 시점에 불변(time-invariant)인 규칙을 학습한다.

**▸ 은닉 유닛 K = 12, 시점당 입력 p = 3인 RNN(출력 1개)의 모수 수는?**

W: 12×(3+1) = 48, U: 12×12 = 144, B: 12+1 = 13 → 총 205 (NYSE 슬라이드의 205와 일치).

**▸ AR(5)에 세 시계열의 시차를 모두 넣으면 설계행렬의 열은 몇 개?**

3L + 1 = 3·5 + 1 = 16 (절편 포함) → 모수 16개.

#### 2-9. 신경망 적합하기: 경사하강법, 역전파, SGD (슬라이드 34–38)

**📚 수업 범위 안내**

슬라이드 34–47(경사하강법, 역전파, SGD, double descent)은 이번 수업에서 **슬라이드로 다루지 않았습니다**(기울기 소실·Adam은 녹음 2에서 짧게 언급 → 2-2, 2-3). 교수님은 다음 시간에 질문부터 받겠다고 하셨으니 [녹음3 40:48] 이 부분이 궁금하면 그때 물어보세요. dropout과 입력 잡음(augmentation)은 Part 3의 교수님 덱으로 자세히 다뤘습니다. 아래는 교재 기반 자습 정리이며, 교수님이 강조한 “통합적 시각”으로 읽으면 쉽습니다.

**🎙️ 교수님: 수업 마무리 — 통합적 시각 [녹음3 38:40] [녹음3 39:10]**

> 중요한 것은, 이것 역시 아키텍처에 대응되는 복잡한 함수로 예측값이 나오고, 거기 자리를 집어넣어서 **모델 파라미터 estimation은 loss function을 minimize 하는 형태**로 되어 있구나, 그리고 중간에 dropout이 있거나 파라미터가 너무 많으면 **ridge 형태의 penalty나 적당한 regularization**을 주겠구나 — 그 정도의 **통합적인 시각**만 갖고 문제를 볼 수 있다면 생각보다 어렵지 않게 돌아가는 과정을 이해할 수 있을 거라고 생각합니다.

**💡 큰 그림**

모형이 무엇이든(회귀, SVM, CNN, RNN) 할 일은 같다: **loss(+ penalty)를 최소화하는 모수 찾기**. 신경망은 목적함수가 **non-convex**라 닫힌 해가 없고 local minimum이 여럿 있을 수 있지만, “기울기 반대 방향으로 조금씩” 가는 경사하강법 + 연쇄법칙으로 기울기를 효율적으로 계산하는 역전파 + 미니배치 SGD로 실제로 잘 풀린다.

[그림: Ch10 Deep Learning · 슬라이드 34 적합 문제: ½Σ(y_i − f(x_i))² 최소화 — 목적함수가 non-convex라 어렵다]

$$
\begin{gathered}\underset{\{w_k\}_1^K,\ \beta}{\text{minimize}}\ \frac12\sum_{i=1}^n\big(y_i-f(x_i)\big)^2,\\ f(x_i)=\beta_0+\sum_{k=1}^K\beta_k\,g\Big(w_{k0}+\sum_{j=1}^pw_{kj}x_{ij}\Big)\end{gathered}
$$

- 목적함수가 **non-convex** → 어렵다 (선형회귀·ridge는 convex라 해가 하나).
- 그럼에도 복잡한 신경망 문제를 효율적으로 최적화하는 알고리즘들이 발전해 왔다.
- ½은 미분했을 때 2를 없애기 위한 편의상의 상수 (교수님이 MMC에서 말한 ½과 같은 “기분”).

[그림: Ch10 Deep Learning · 슬라이드 35 경사하강법: θ⁰에서 시작해 R(θ)가 줄어드는 방향으로 조금씩 이동]

$R(\theta)=\frac12\sum_{i=1}^n(y_i-f_\theta(x_i))^2$, $\theta=(\{w_k\}_1^K,\beta)$.

1. 모든 모수에 대한 초기값 $\theta^0$, $t=0$.
2. $R(\theta)$가 더 이상 줄지 않을 때까지 반복:
   1. $\theta^{t+1}=\theta^t+\delta$가 목적함수를 줄이도록(즉 $R(\theta^{t+1})<R(\theta^t)$) 작은 변화 δ를 찾는다.
   2. $t\leftarrow t+1$.

그림: $\theta^0\to\theta^1\to\theta^2\to\cdots\to\theta^7$로 내려가 **global minimum**(θ ≈ 1)에 도착.

[그림: Ch10 Deep Learning · 슬라이드 36 δ = −ρ∇R(θᵗ): 기울기의 반대 방향, ρ = 학습률(learning rate)]

- 이 예에선 global minimum에 도달했지만, $\theta^0$보다 조금 **왼쪽**에서 시작했다면 반대 방향으로 가서 **local minimum**(θ ≈ −0.4)에 빠졌을 것.
- θ는 실제로 다차원 — 고차원에서는 local minimum인지 판단하기가 훨씬 어렵다.
- 내려가는 방향 = **gradient**(편미분 벡터)의 반대:
  

$$
\nabla R(\theta^t)=\frac{\partial R(\theta)}{\partial\theta}\Big|_{\theta=\theta^t},\qquad \theta^{t+1}\leftarrow\theta^t-\rho\,\nabla R(\theta^t)
$$

- ρ = **learning rate**, 보통 작게(예: 0.001).

**🧮 손으로 경사하강 2스텝**

$R(\theta)=(\theta-3)^2$, $\rho=0.1$, $\theta^0=0$ 일 때 $\theta^1,\theta^2$는?

**▸ 풀이 보기**

$R'(\theta)=2(\theta-3)$. $\theta^1=0-0.1\cdot2(0-3)=0.6$, $\theta^2=0.6-0.1\cdot2(0.6-3)=0.6+0.48=1.08$. 매 스텝 최소점 3과의 거리가 $(1-2\rho)=0.8$배로 줄어든다 → 기하급수적으로 수렴. ρ가 너무 크면(예: ρ > 1) 진동·발산, 너무 작으면 느림.

[그림: Ch10 Deep Learning · 슬라이드 37 역전파 = 미분의 연쇄법칙: ∂R/∂β_k와 ∂R/∂w_kj]

$R(\theta)=\sum_iR_i(\theta)$는 합이므로 gradient도 관측별 gradient의 합. $z_{ik}=w_{k0}+\sum_jw_{kj}x_{ij}$라 두면

$$
\begin{aligned}\frac{\partial R_i}{\partial\beta_k}&=\frac{\partial R_i}{\partial f_\theta(x_i)}\cdot\frac{\partial f_\theta(x_i)}{\partial\beta_k}\\&=-\big(y_i-f_\theta(x_i)\big)\cdot g(z_{ik})\\[4pt] \frac{\partial R_i}{\partial w_{kj}}&=\frac{\partial R_i}{\partial f_\theta(x_i)}\cdot\frac{\partial f_\theta(x_i)}{\partial g(z_{ik})}\cdot\frac{\partial g(z_{ik})}{\partial z_{ik}}\cdot\frac{\partial z_{ik}}{\partial w_{kj}}\\&=-\big(y_i-f_\theta(x_i)\big)\cdot\beta_k\cdot g'(z_{ik})\cdot x_{ij}\end{aligned}
$$

- 잔차 $(y_i-f_\theta(x_i))$의 일부가 연쇄법칙을 따라 **뒤쪽(출력 → 입력) 방향으로 전달**되어 각 모수에 배분된다 → backpropagation.
- $g'(z_{ik})$가 곱해진다는 점에 주목 → 층이 깊어지면 이 곱이 누적 → sigmoid의 기울기 소실(2-2절).

**🧮 손으로 역전파 한 스텝 (은닉 유닛 1개, ReLU)**

$x=2$, $y=3$, $w_{10}=0$, $w_{11}=0.5$, $\beta_0=0$, $\beta_1=2$, $g=\text{ReLU}$, $\rho=0.05$. 한 번 업데이트하면?

**▸ 풀이 보기**

1. 순전파: $z=0+0.5\cdot2=1$, $g(z)=1$, $f=0+2\cdot1=2$, $R=\frac12(3-2)^2=0.5$.
2. 역전파: $\dfrac{\partial R}{\partial\beta_1}=-(3-2)\cdot g(z)=-1$, $\dfrac{\partial R}{\partial w_{11}}=-(3-2)\cdot\beta_1\cdot g'(z)\cdot x=-1\cdot2\cdot1\cdot2=-4$ (ReLU: $z>0$이면 $g'=1$).
3. 업데이트: $\beta_1\leftarrow2-0.05(-1)=2.05$, $w_{11}\leftarrow0.5-0.05(-4)=0.7$.
4. 확인: $z=1.4$, $f=2.05\cdot1.4=2.87$, $R=\frac12(0.13)^2\approx0.0085$ — 손실이 0.5 → 0.0085로 감소 ✔.

[그림: Ch10 Deep Learning · 슬라이드 38 요령: 느린 학습 + early stopping, SGD(미니배치), epoch, 규제(ridge·lasso·dropout·augmentation)]

- **Slow learning**: 경사하강은 느리고, 작은 ρ는 더 느리게 한다. **early stopping**과 함께 쓰면 이것 자체가 일종의 **규제**.
- **Stochastic gradient descent**: 매 스텝 전체 데이터 대신 무작위 **minibatch**로 기울기 계산. MNIST(n = 60K)에서 미니배치 128.
- **Epoch**: 총 n개 표본이 한 번씩 처리될 만큼의 미니배치 업데이트 횟수 → MNIST: $60K/128\approx469$.
- **Regularization**: ridge, lasso로 각 층의 가중치를 축소. 그 밖에 인기 있는 두 가지 = **dropout**, **augmentation** (다음 절, Part 3에서 ridge와 동치임을 증명).

**▸ Early stopping이 규제(regularization)처럼 작동하는 이유는?**

작은 학습률로 0 근처에서 출발하면 가중치가 조금씩만 커진다. 검증오차가 오르기 전에 멈추면 가중치가 충분히 커지지 못한 상태 — 큰 가중치를 벌점 주는 ridge와 비슷한 축소 효과. (슬라이드 46: SGD의 경로 “stochastic gradient flow”가 ridge 경로와 비슷)

**▸ n = 50,000, 미니배치 크기 100일 때 1 epoch의 업데이트 횟수와 20 epoch의 총 업데이트 횟수는?**

1 epoch = 50,000/100 = 500회, 20 epoch = 10,000회.

**▸ 왜 전체 데이터 대신 미니배치로 기울기를 계산하나요?**

$R(\theta)=\sum_iR_i(\theta)$이므로 미니배치 기울기는 전체 기울기의 (스케일된) 불편 추정치. 한 스텝 계산이 훨씬 싸서 같은 시간에 훨씬 많이 업데이트할 수 있고, 무작위성이 나쁜 local minimum을 빠져나오는 데 도움이 되며 규제 효과도 있다.

#### 2-10. Dropout과 데이터 증강 = ridge의 친척 (슬라이드 39–41)

[그림: Ch10 Deep Learning · 슬라이드 39 Dropout: SGD 업데이트마다 유닛을 확률 φ로 제거, 남은 가중치는 1/(1−φ)배]

- 각 SGD 업데이트에서 유닛을 확률 **φ**로 무작위 제거하고, 남은 유닛의 가중치를 **1/(1−φ)**배로 키워 보정.
- 선형회귀 같은 단순한 경우, 이 과정의 한 버전이 **ridge 규제와 동치**임을 보일 수 있다 → Part 3-1에서 교수님 덱으로 증명 (거기서는 탈락 확률을 q로 표기).
- ridge처럼, 남은 유닛들이 일시적으로 빠진 유닛을 **대신(stand in)**하게 되고 가중치들이 서로 **가까워진다**.
- Random forest(8장)에서 나무를 키울 때 변수를 무작위로 빼는 것과 비슷.

**📝 내 필기 (p.59)**

트레이닝할 때 동전을 256개 던져서 앞면 나온 노드만 계산하고 뒷면은 turn off. 말만 들으면 노드를 꺼버리는 것 같지만 사실 **regularization의 한 형태** — dropout과 ridge는 수학적으로 거의 비슷.

[그림: Ch10 Deep Learning · 슬라이드 40 Ridge와 데이터 증강: x_i에만 작은 가우시안 잡음을 더한 복사본을 많이 — y_i는 그대로!]

- 각 $(x_i,y_i)$의 복사본을 많이 만들고 $x_i$에만 작은 **가우시안 잡음** → 각 관측 주변에 작은 구름. 단 **$y_i$의 복사본은 그대로 둔다!**
- 적합이 $x_i$의 작은 섭동에 **강건(robust)**해지고, OLS에서는 **ridge 규제와 동치** → Part 3-2에서 증명: $\lambda=n\sigma^2$.

[그림: Ch10 Deep Learning · 슬라이드 41 즉석 데이터 증강(on the fly): SGD가 이미지를 뽑을 때마다 자연스러운 변환, 라벨은 그대로 “tiger”]

- 데이터 증강은 **SGD와 함께** 특히 효과적 — CNN 이미지 분류 예.
- 학습 이미지가 SGD에 뽑힐 때마다 **자연스러운 변환**(회전, 확대, 이동, 좌우 반전, 밝기 등) → 결국 원래 이미지 주변에 이미지의 “구름”이 생긴다.
- 라벨은 바뀌지 않는다 — 모두 여전히 **tiger**.
- CNN 성능을 높이며 ridge와 비슷하다. (2-4절 pooling의 위치 불변성과 같은 목표: 약간 변해도 같은 대상으로)

#### 2-11. Double Descent: 과적합의 상식이 깨지는 곳 (슬라이드 42–47)

[그림: Ch10 Deep Learning · 슬라이드 42 신경망은 은닉 유닛·층이 너무 많은 편이 낫고, training error 0까지 돌려도 일반화가 잘 된다?]

- 신경망은 은닉 유닛이 **너무 적은 것보다 너무 많은 편**이 나은 듯하다. 층도 마찬가지.
- SGD를 **training error 0**까지 돌려도 표본 외(out-of-sample) 오차가 좋은 경우가 많다.
- 유닛·층을 더 늘려 다시 0까지 학습하면 **더 좋은** 표본 외 오차가 나오기도.
- 과적합과 편향–분산 trade-off는 어떻게 된 걸까? (Belkin, Hsu, Ma, Mandal 2018)

[그림: Ch10 Deep Learning · 슬라이드 43 시뮬레이션: y = sin(x) + ε, n = 20, 자유도 d인 natural spline; d > 20이면 최소 노름 해]

- $y=\sin(x)+\varepsilon$, $x\sim U[-5,5]$, ε ~ 가우시안(SD 0.3). 학습 **n = 20**, 테스트 10K.
- 자유도 d인 natural spline = d개 기저함수에 대한 선형회귀: $\hat y_i=\hat\beta_1N_1(x_i)+\cdots+\hat\beta_dN_d(x_i)$.
- **d = 20**: 학습 데이터를 정확히 적합(잔차 모두 0).
- **d > 20**: 여전히 정확히 적합하지만 해가 유일하지 않다 → 잔차 0인 해들 중 **최소 노름**($\sum_j\hat\beta_j^2$ 최소)인 해를 고른다.

[그림: Ch10 Deep Learning · 슬라이드 44 이중 하강 곡선: d ≤ 20 고전적 U자, d = 20에서 폭발, d > 20에서 다시 하강]

- **d ≤ 20**: OLS — 익숙한 편향–분산 trade-off (U자).
- **d = 20** (보간 임계점, interpolation threshold): 테스트 오차 폭발.
- **d > 20**: 최소 노름 해. d가 커질수록 0 오차를 달성하기 쉬워 $\sum_{j=1}^d\hat\beta_j^2$가 **감소** → 덜 구불구불한 해 → 테스트 오차 다시 감소 (**두 번째 하강**).

[그림: Ch10 Deep Learning · 슬라이드 45 덜 구불구불한 해: d = 8, 20, 42, 80 — d = 20에서 0 잔차 해는 무리!]

- d = 8: 부드럽고 sin과 비슷. d = 20: 데이터를 다 지나가려고 **미친 듯이 진동**. d = 42, 80: 데이터를 다 지나가면서도 대체로 부드럽고 데이터 근처에서만 작은 요동.
- d = 20에서 잔차 0을 만드는 건 “real stretch” — 더 큰 d에서는 쉽다.
- 핵심: **최소 노름 = 암묵적 ridge**. 모수 수가 많아도 노름이 작은 해를 고르면 분산이 통제된다.

[그림: Ch10 Deep Learning · 슬라이드 46 사실들: 넓은 선형모형에서 SGD → 최소 노름 해, SGD 경로 ≈ ridge 경로, 높은 S/N이면 과적합 덜함]

- $p\gg n$인 넓은 선형모형을 최소제곱으로 적합할 때, 작은 스텝의 SGD는 **최소 노름** 0-잔차 해로 간다 (0에서 출발하면 해가 데이터의 span 안에 머문다 — 1-2절 “w는 데이터의 span 안”과 같은 구조).
- **Stochastic gradient flow**(SGD 해의 전체 경로)는 **ridge 경로**와 꽤 비슷.
- 유추: 깊고 넓은 신경망을 SGD로 training error 0까지 적합해도 일반화가 잘 되는 경우가 많다.
- 특히 **signal-to-noise ratio가 높은** 경우(이미지 인식)는 과적합에 덜 취약 — 0 오차 해가 대부분 **신호**!

[그림: Ch10 Deep Learning · 슬라이드 47 소프트웨어: TensorFlow(Google), PyTorch(Facebook); R의 keras, torch]

- TensorFlow(Google), PyTorch(Facebook) — 둘 다 Python 패키지.
- ISLR 10장 랩: R의 tensorflow, keras(Python 인터페이스), R `torch` 패키지(PyTorch 방언).
- 교수님 강조점과 연결: 코드는 기본적으로 **벡터·행렬·텐서 연산**으로 짜여 있으니 그 표기($x_i^\top x_j$ 등)에 익숙해질 것. [녹음1 45:45]

**🎯 시험 포인트: 규제 기법은 전부 “ridge의 변형”**

| 기법 | 무엇을 하나 | ridge와의 연결 |
| --- | --- | --- |
| Ridge(weight decay) | $\lambda\sum w^2$ 벌점 | 그 자체 |
| Early stopping / slow learning | 작은 ρ로 일찍 멈춤 | SGD 경로 ≈ ridge 경로 |
| Dropout | 유닛을 확률 φ(q)로 끄고 1/(1−φ)배 보정 | 선형회귀에서 기대 손실 = 데이터 의존 ridge ($q/(1-q)\,\beta^\top D\beta$) |
| 입력 잡음 / 증강 | $x$에 잡음, $y$는 그대로 | OLS에서 $\lambda=n\sigma^2$인 ridge |
| Min-norm 보간 (double descent) | 0-잔차 해 중 $\Vert \beta\Vert ^2$ 최소 | λ → 0⁺ 극한의 ridge 해 |

**▸ Double descent 곡선에서 d = n 근처에서 테스트 오차가 폭발하는 이유는?**

d = n이면 0-잔차 해가 딱 하나뿐이라, 잡음까지 모두 지나가도록 계수를 매우 크게(구불구불하게) 만들어야 한다 → 분산 폭발. d > n이면 0-잔차 해가 무수히 많고 그중 노름이 가장 작은(가장 덜 구불구불한) 해를 고를 수 있어 d가 커질수록 노름과 테스트 오차가 다시 줄어든다.

**▸ “최소 노름 해”는 ridge와 어떤 관계인가요?**

ridge 해 $(X^\top X+\lambda I)^{-1}X^\top y$에서 λ → 0⁺로 보낸 극한이 최소 노름 최소제곱 해(의사역행렬 해 $X^+y$)이다. 즉 최소 노름 보간은 “아주 약한 ridge”이며, 작은 스텝 SGD가 0에서 출발하면 자동으로 이 해로 간다(암묵적 규제).

**▸ Double descent가 “항상 큰 모형이 낫다”는 뜻인가요?**

아니다. 이 현상이 유리하게 나타나는 것은 주로 signal-to-noise ratio가 높은 문제(이미지 인식 등)이며, 0-오차 해가 대부분 신호일 때다. 잡음이 많은 tabular 의료 데이터에서는 단순한 모형이 비슷하거나 더 낫고 해석도 쉽다(2-8절, Occam's razor).

### Part 3. 증명 — Dropout과 Input noise는 (평균적으로) Ridge다

교수님이 직접 만들어 나눠주신 두 덱(`dropout_as_ridge.pdf`, `input_noise_is_ridge.pdf`)의 내용입니다. Ch10 슬라이드 39–41(“Dropout Learning”, “Ridge and Data Augmentation”)에서 **“이런 과정은 ridge regularization과 동등하다고 보일 수 있다”**라고만 적혀 있던 주장을 선형회귀에서 실제로 증명합니다.

**🧭 두 증명의 공통 뼈대 (이것만 기억하면 둘 다 재현 가능)**

1. **잡음 표현**: 교란된 공변량을 $\tilde{\mathbf{x}}_i = \mathbf{x}_i + (\text{평균 0인 잡음})$ 꼴로 쓴다.
2. **잔차 분해**: $y_i-\tilde{\mathbf{x}}_i^\top\boldsymbol{\beta} = r_i - (\text{잡음})^\top\boldsymbol{\beta}$, 여기서 $r_i = y_i-\mathbf{x}_i^\top\boldsymbol{\beta}$ (보통 잔차). 제곱을 전개하면 세 항.
3. **데이터를 고정(조건부)하고 잡음에 대해서만 기댓값**: 1항 $= r_i^2$, 교차항 $=0$ (잡음 평균 0), 3항 $= \boldsymbol{\beta}^\top \operatorname{Cov}(\text{잡음})\boldsymbol{\beta}$ → **벌점(penalty)**.
4. **행(i)에 대해 합하고 미분 = 0** → $(\mathbf{X}^\top\mathbf{X} + \text{벌점 행렬})^{-1}\mathbf{X}^\top\mathbf{y}$ = ridge 꼴의 해.

즉 “랜덤하게 망가뜨린 데이터로 최소제곱을 하는 것” = “원래 데이터로 최소제곱 + L2 벌점”. 잡음의 **분산**이 곧 **벌점의 크기 λ**가 됩니다.

#### 3-1. Dropout as a Ridge Penalty

[그림: Dropout as a Ridge Penalty (교수님 덱) · 1 / 6 결론 한 줄: 마스크에 대한 기댓값을 취하면 가중 ridge]

$$
\mathbb{E}_m\!\left[\sum_{i=1}^n \big(y_i-\tilde{\mathbf{x}}_i^\top\boldsymbol{\beta}\big)^2 \,\Big|\, \mathbf{X},\mathbf{y}\right] \;=\; \|\mathbf{y}-\mathbf{X}\boldsymbol{\beta}\|^2 \;+\; \frac{q}{1-q}\,\boldsymbol{\beta}^\top \mathbf{D}\,\boldsymbol{\beta},\qquad \mathbf{D}=\operatorname{diag}\!\Big(\textstyle\sum_i x_{i1}^2,\dots,\sum_i x_{ip}^2\Big)
$$

##### Setup — 공변량을 무작위로 떨어뜨리기

[그림: Dropout as a Ridge Penalty (교수님 덱) · 2 / 6 Setup: 데이터, 마스크, 교란, dropout loss, 목적함수와 가정]

- **마스크** $m_{ij}\overset{iid}{\sim}\text{Bernoulli}(1-q)$: 각 원소 $x_{ij}$를 확률 $1-q$로 **살리고**, 확률 $q$로 **0으로 만든다**(drop). $q$ = drop 확률.
- **재척도화** $\tilde{x}_{ij} = \dfrac{m_{ij}}{1-q}x_{ij}$: 살아남은 값을 $1/(1-q)$배 키워서 **평균이 변하지 않게** 한다. (Ch10 슬라이드 39의 “scale up the weights of those retained by $1/(1-\phi)$”와 같은 것. 거기서 $\phi$ = 여기의 $q$)
- **Dropout loss** $\widetilde{\operatorname{RSS}}(\boldsymbol{\beta})=\sum_i (y_i-\tilde{\mathbf{x}}_i^\top\boldsymbol{\beta})^2$ 는 마스크를 뽑을 때마다 바뀌는 **확률변수**.
- **목적함수** $L_q(\boldsymbol{\beta})=\mathbb{E}_m[\widetilde{\operatorname{RSS}}(\boldsymbol{\beta})\mid \mathbf{X},\mathbf{y}]$: 데이터는 고정, **마스크에 대해서만** 평균.
- 가정: 마스크는 데이터와 독립, 행·열 간에도 독립 / $y$는 건드리지 않음 / $q=0$이면 보통 최소제곱(OLS).

##### Step 1 — Dropout은 평균 0인 잡음이다

[그림: Dropout as a Ridge Penalty (교수님 덱) · 3 / 6 Step 1: 잡음 형태, 마스크 적률, 평균, 분산, 공분산]

$$
\delta_{ij} = \tilde{x}_{ij}-x_{ij} = \Big(\frac{m_{ij}}{1-q}-1\Big)x_{ij},\qquad \mathbb{E}[m_{ij}]=1-q,\quad \operatorname{Var}(m_{ij})=q(1-q)
$$

$$
\mathbb{E}[\delta_{ij}\mid x_{ij}] = \Big(\frac{1-q}{1-q}-1\Big)x_{ij} = 0,\qquad \operatorname{Var}(\delta_{ij}\mid x_{ij}) = \frac{\operatorname{Var}(m_{ij})}{(1-q)^2}x_{ij}^2 = \frac{q}{1-q}\,x_{ij}^2
$$

$$
\operatorname{Cov}(\boldsymbol{\delta}_i\mid \mathbf{x}_i) = \frac{q}{1-q}\operatorname{diag}\big(x_{i1}^2,\dots,x_{ip}^2\big)\quad(\text{열끼리 독립 → 비대각 0})
$$

핵심 포인트: dropout 잡음의 분산은 $x_{ij}^2$에 비례 — **값이 큰 공변량일수록 잡음도 크다**(곱셈형 잡음). 상수 분산 $\sigma^2$를 갖는 덧셈형 잡음(3-2절)과 다른 점이고, 이것 때문에 결과가 “**가중**” ridge가 됩니다.

##### Step 2 — 데이터에 조건부로, 마스크에 대해 평균

[그림: Dropout as a Ridge Penalty (교수님 덱) · 4 / 6 Step 2: 세 항의 조건부 기댓값 → 행마다 잔차제곱 + 벌점]

$$
\big(y_i-\tilde{\mathbf{x}}_i^\top\boldsymbol{\beta}\big)^2 = \big(r_i-\boldsymbol{\delta}_i^\top\boldsymbol{\beta}\big)^2 = r_i^2 - 2r_i\,\boldsymbol{\delta}_i^\top\boldsymbol{\beta} + \big(\boldsymbol{\delta}_i^\top\boldsymbol{\beta}\big)^2,\qquad r_i = y_i-\mathbf{x}_i^\top\boldsymbol{\beta}
$$

| 항 | 조건부 기댓값 | 이유 |
| --- | --- | --- |
| Term 1 | $\mathbb{E}[r_i^2\mid \mathbf{x}_i,y_i]=r_i^2$ | 데이터가 주어지면 잔차는 고정된 숫자 |
| Term 2 | $-2r_i\,\mathbb{E}[\boldsymbol{\delta}_i\mid\mathbf{x}_i]^\top\boldsymbol{\beta} = 0$ | dropout 잡음의 조건부 평균이 0 (Step 1) |
| Term 3 | $\boldsymbol{\beta}^\top\operatorname{Cov}(\boldsymbol{\delta}_i\mid\mathbf{x}_i)\boldsymbol{\beta} = \dfrac{q}{1-q}\sum_{j} x_{ij}^2\beta_j^2$ | 평균 0이므로 $\mathbb{E}[(\boldsymbol\delta^\top\boldsymbol{\beta})^2]=\operatorname{Var}(\boldsymbol\delta^\top\boldsymbol{\beta})$, 대각 공분산의 이차형식 |
| **행 i** | $\mathbb{E}[(y_i-\tilde{\mathbf{x}}_i^\top\boldsymbol{\beta})^2\mid\mathbf{x}_i,y_i] = r_i^2 + \dfrac{q}{1-q}\sum_{j=1}^p x_{ij}^2\beta_j^2$  → 잔차제곱 + (그 행의 공변량에 의존하는) 벌점 | |

##### Step 3 — 행에 대해 합하고 최소화

[그림: Dropout as a Ridge Penalty (교수님 덱) · 5 / 6 Step 3: 가중 ridge 목적함수와 닫힌 해]

$$
L_q(\boldsymbol{\beta})=\sum_{i=1}^n r_i^2 + \frac{q}{1-q}\sum_{j=1}^p\Big(\sum_{i=1}^n x_{ij}^2\Big)\beta_j^2 = \|\mathbf{y}-\mathbf{X}\boldsymbol{\beta}\|^2 + \frac{q}{1-q}\,\boldsymbol{\beta}^\top\mathbf{D}\boldsymbol{\beta}
$$

$$
\nabla_{\boldsymbol{\beta}}L_q = -2\mathbf{X}^\top(\mathbf{y}-\mathbf{X}\boldsymbol{\beta}) + 2\frac{q}{1-q}\mathbf{D}\boldsymbol{\beta} = \mathbf{0}\;\;\Longrightarrow\;\; \hat{\boldsymbol{\beta}}_{\text{dropout}} = \Big(\mathbf{X}^\top\mathbf{X} + \frac{q}{1-q}\mathbf{D}\Big)^{-1}\mathbf{X}^\top\mathbf{y}
$$

- **가중 ridge**: 계수 $\beta_j^2$마다 **그 열의 제곱합** $d_j=\sum_i x_{ij}^2$에 비례하는 벌점.
- **주의 (Not one dropout fit)**: 마스크 한 번 뽑아서 푼 dropout 최소제곱 해는 랜덤이고 이 해와 **같지 않다**. 같아지는 것은 **두 손실함수의 평균(기댓값)**이다.

##### 언제 정확히 보통의 ridge가 되나?

[그림: Dropout as a Ridge Penalty (교수님 덱) · 6 / 6 표준화된 열이면 보통 ridge, λ = n·q/(1−q); 덧셈 잡음과의 대응 σ² ↔ q/(1−q)]

- **열을 표준화**해서 $d_j=\sum_i x_{ij}^2=n$ (모든 j)이면: $L_q(\boldsymbol{\beta})=\|\mathbf{y}-\mathbf{X}\boldsymbol{\beta}\|^2 + n\frac{q}{1-q}\|\boldsymbol{\beta}\|^2$ → **보통 ridge, $\lambda = n\,q/(1-q)$**.
- **임의의 열**: $\gamma_j=\sqrt{d_j}\,\beta_j$, $\mathbf{Z}=\mathbf{X}\mathbf{D}^{-1/2}$로 바꾸면 $L_q = \|\mathbf{y}-\mathbf{Z}\boldsymbol\gamma\|^2+\frac{q}{1-q}\|\boldsymbol\gamma\|^2$ → 열을 정규화한 설계행렬에서의 ridge.
- **덧셈 잡음과 비교**: $\lambda_{\text{additive}}=n\sigma^2$, $\lambda_{\text{dropout}}=n\frac{q}{1-q}$ ⟹ $\sigma^2 \leftrightarrow \frac{q}{1-q}$. 표준화된 공변량에서 **절반을 drop(q = 0.5)하는 것 = 분산 1인 덧셈 잡음**.

|  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| q (drop 확률) | 0.1 | 0.2 | 0.3 | 0.4 | **0.5** | 0.6 | 0.7 | 0.8 |
| q/(1−q) (등가 잡음분산) | 0.11 | 0.25 | 0.43 | 0.67 | **1.00** | 1.50 | 2.33 | 4.00 |

q → 0 이면 벌점 → 0 (OLS), q → 1 이면 벌점 → ∞ (계수가 0으로 수축). drop을 많이 할수록 규제가 세진다.

**🎙️ 교수님: dropout 덱 설명 (녹음 3 시작) [녹음3 0:00] [녹음3 0:27] [녹음3 1:27] [녹음3 1:55] [녹음3 2:25]**

> 설명변수를 일부러 랜덤하게 계산하지 않도록 하는 것 — 그게 **ridge**다. 어떻게 연결되냐, 생각보다 되게 간단합니다. $M_{ij}$가 해당 노드를 끄냐 마냐를 결정하는 **랜덤 마스크 변수**(dropout 변수)예요. $1-q$ 확률로 1이 나오면 그 노드를 사용하고, 0이 나오면 죽여 버리는 거죠. 앞에 곱해진 상수 $1/(1-q)$는 **기댓값을 맞춰 주려고 나눈 것일 뿐** 중요한 게 아닙니다.

> 그러면 내가 푸는 문제는 $\sum_i(y_i-\tilde x_i^\top\beta)^2$를 minimize 하는 것. 원래 주어진 X, Y가 고정됐을 때 **loss function의 기댓값**이 뭐가 되는지를 보는 거예요. 이 문제를 **loss function 관점에서 이해하는 게 제일 중요**합니다. 학기 내내 loss function을 강조하는 이유 — **어떤 새로운 형태의 제한(규제)이 있을 때 그 본질을 이해하는 방식은 그에 해당하는 loss function을 이해하는 것**이라는 전형적인 예시예요.

**🎙️ 교수님: 증명의 핵심 — 넣었다 빼기, 교차항 소멸 [녹음3 2:55] [녹음3 3:23] [녹음3 3:55] [녹음3 4:22] [녹음3 4:50] [녹음3 5:22]**

> $M_{ij}$는 Bernoulli라서 평균 $1-q$, 분산 $q(1-q)$. $\delta_{ij}$의 기댓값은 0. 그다음은 $x_i^\top\beta$를 **한 번 넣었다 빼 주는 것에 불과**합니다. 제곱하면 $a^2+b^2+2ab$인데, **교차항은 기댓값이 0이라 날아가요**. 앞부분은 X와 Y로만 이루어져 있으니 그대로 나오고, 남는 건 $\beta^2$ 곱하기 $\delta^2$의 기댓값 — **ridge penalty와 똑같은 꼴**이죠.

> 결국 **설명변수를 쓸까 말까를 동전을 던져 결정한 다음 회귀를 하는 것**은, ridge penalty를 걸고 회귀분석하는 것과 **사실상 동치**라는 얘기예요. loss function 관점에서 그렇게 이해할 수 있다는 거죠.
