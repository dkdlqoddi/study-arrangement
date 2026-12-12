<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 12차시 학습자료 (HTML 학습자료 변환본) (5/6)

> 원본: `machine_learning_for_health_science/20261125/20261125_학습자료.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 684개 · 객관식 16문항 · 플래시카드 40장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 녹음 전사 원문은 비공개로 분리했습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님).
> [◀ 이전 부분](study_guide_summary_part04.md) · [다음 부분 ▶](study_guide_summary_part06.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
#### 3-2. Input Noise as a Ridge Penalty

[그림: Input Noise as a Ridge Penalty (교수님 덱) · 1 / 5 결론 한 줄: 덧셈 잡음에 대한 기댓값 = ridge, λ = nσ²]

$$
\mathbb{E}_{\boldsymbol\varepsilon}\!\left[\sum_{i=1}^n \big(y_i-\tilde{\mathbf{x}}_i^\top\boldsymbol{\beta}\big)^2 \,\Big|\, \mathbf{X},\mathbf{y}\right] \;=\; \|\mathbf{y}-\mathbf{X}\boldsymbol{\beta}\|^2 + n\sigma^2\|\boldsymbol{\beta}\|^2
$$

##### Setup — 공변량에만 잡음을 더한다

[그림: Input Noise as a Ridge Penalty (교수님 덱) · 2 / 5 Setup: 교란 x̃ = x + ε, 잡음 적률, noisy loss, 목적함수]

- $\tilde{\mathbf{x}}_i=\mathbf{x}_i+\boldsymbol\varepsilon_i$,  $\mathbb{E}[\boldsymbol\varepsilon_i]=\mathbf 0$,  $\operatorname{Cov}(\boldsymbol\varepsilon_i)=\mathbb{E}[\boldsymbol\varepsilon_i\boldsymbol\varepsilon_i^\top]=\sigma^2\mathbf I_p$
- 잡음은 데이터와 독립, 행끼리 독립. $y$는 그대로. **잡음의 평균과 공분산만** 사용 (정규분포일 필요 없음).
- 목적함수 $L_\sigma(\boldsymbol{\beta})=\mathbb{E}_{\boldsymbol\varepsilon}[\widetilde{\operatorname{RSS}}(\boldsymbol{\beta})\mid\mathbf{X},\mathbf{y}]$.

##### Step 1 — 잡음이 섞인 잔차를 쪼갠다

[그림: Input Noise as a Ridge Penalty (교수님 덱) · 3 / 5 Step 1: 보통 잔차 r_i 와 잡음 항으로 분해]

$$
y_i-\tilde{\mathbf{x}}_i^\top\boldsymbol{\beta} = \underbrace{(y_i-\mathbf{x}_i^\top\boldsymbol{\beta})}_{r_i\ (\text{보통 잔차})} - \underbrace{\boldsymbol\varepsilon_i^\top\boldsymbol{\beta}}_{\text{잡음 항}},\qquad (r_i-\boldsymbol\varepsilon_i^\top\boldsymbol{\beta})^2 = r_i^2-2r_i\boldsymbol\varepsilon_i^\top\boldsymbol{\beta}+(\boldsymbol\varepsilon_i^\top\boldsymbol{\beta})^2
$$

Key observation: $r_i$는 데이터와 계수만의 함수 → 데이터에 조건부로 보면 **고정된 숫자**. 랜덤한 것은 잡음 항뿐.

##### Step 2 — 데이터에 조건부로, 잡음에 대해 평균

[그림: Input Noise as a Ridge Penalty (교수님 덱) · 4 / 5 Step 2: Term1 = r², Term2 = 0, Term3 = σ²‖β‖² (모든 행에 같은 벌점)]

- Term 1: $\mathbb{E}[r_i^2\mid\mathbf{x}_i,y_i]=r_i^2$
- Term 2: $-2r_i\mathbb{E}[\boldsymbol\varepsilon_i]^\top\boldsymbol{\beta}=0$ (잡음이 데이터와 독립이고 평균 0)
- Term 3: $\boldsymbol{\beta}^\top\mathbb{E}[\boldsymbol\varepsilon_i\boldsymbol\varepsilon_i^\top]\boldsymbol{\beta}=\boldsymbol{\beta}^\top(\sigma^2\mathbf I_p)\boldsymbol{\beta}=\sigma^2\|\boldsymbol{\beta}\|^2$
- **행 i**: $r_i^2+\sigma^2\|\boldsymbol{\beta}\|^2$ — dropout과 달리 **모든 행에 똑같은 벌점**.

**Caution (슬라이드 하단)**: Term 1이 등식인 것은 데이터에 조건부로 봤기 때문. 데이터까지 평균하면 “기대 잔차제곱”이 되고, 관측된 잔차제곱은 그것의 추정치일 뿐 같지 않다.

##### Step 3 — 합하고 최소화하면 ridge

[그림: Input Noise as a Ridge Penalty (교수님 덱) · 5 / 5 Step 3: L_σ = ‖y − Xβ‖² + nσ²‖β‖², 해는 ridge 추정량]

$$
L_\sigma(\boldsymbol{\beta})=\sum_{i=1}^n\big(r_i^2+\sigma^2\|\boldsymbol{\beta}\|^2\big)=\|\mathbf{y}-\mathbf{X}\boldsymbol{\beta}\|^2+n\sigma^2\|\boldsymbol{\beta}\|^2
$$

$$
\nabla_{\boldsymbol{\beta}}L_\sigma=-2\mathbf{X}^\top(\mathbf{y}-\mathbf{X}\boldsymbol{\beta})+2n\sigma^2\boldsymbol{\beta}=\mathbf 0 \;\Longrightarrow\; (\mathbf{X}^\top\mathbf{X}+n\sigma^2\mathbf I_p)\boldsymbol{\beta}=\mathbf{X}^\top\mathbf{y} \;\Longrightarrow\; \hat{\boldsymbol{\beta}}_{\text{ridge}}=(\mathbf{X}^\top\mathbf{X}+n\sigma^2\mathbf I_p)^{-1}\mathbf{X}^\top\mathbf{y}
$$

→ **λ = nσ²**인 ridge. 역시 “잡음 한 번 뽑아 푼 해 ≠ ridge 해”, 같아지는 건 평균 손실.

**🎙️ 교수님: input noise도 ridge — “딥러닝류는 거의 다 ridge 스타일” [녹음3 5:52] [녹음3 6:21] [녹음3 6:50] [녹음3 7:17]**

> 딥러닝 논문을 보면 중간에 dropout을 했다, ridge regularization을 줬다, **input noise**나 설명변수에 약간 **augmentation**을 했다 — 이런 말이 나오는데, **그것도 ridge**입니다. 원래 데이터에 약간의 에러를 더한 것을 $\tilde x$라 하고 $\tilde x$로 loss function을 minimize 하면, 제곱을 분해했을 때 앞은 원래 loss, **교차항은 ε가 랜덤 에러라 기댓값 0**, 남는 건 $\beta^2$과 $\varepsilon^2$의 기댓값 = 분산 $\sigma^2$ → 또 **ridge penalty**죠.

> 그러니까 누가 “신경망을 트레이닝하려고 설명변수에 노이즈를 약간 더해 줬다”고 하면, 그 얘기는 **ridge penalty로 regularization을 했다**는 뜻이에요. 기본적으로 **딥러닝류의 거의 모든 방식들은 ridge 스타일의 penalty를 쓰고 있습니다.**

**🎙️ 교수님: 단, 완전히 같지는 않다 — 그리고 이번 학기의 키워드 [녹음3 7:45] [녹음3 8:14] [녹음3 8:42]**

> 그러나 dropout이나 노이즈를 넣는 방식이 ridge regression과 **완벽히 똑같다는 뜻은 아니에요**. 계산량도 다르고, 무한한 샘플에서는 거의 똑같겠지만 **유한한 샘플에서는 조금 다를 수 있습니다**. 그러나 기본 spirit 자체는, 신경망을 학습시킬 때 나타나는 많은 weight vector에 ridge penalty처럼 regularization을 주는 것을 다양한 형태로 하고 있구나 — 그 정도를 이해하면 무슨 일이 벌어지는지 매우 잘 이해할 수 있어요.

> 저도 처음엔 잘 몰랐어요. 쟤네들이 설명은 안 해 주고 맨날 이상한 짓만 하니까 “이게 뭐야?” 했는데, 지금은 이렇게 이해하고 있습니다 — **그냥 다 regularization 하고 있구나**. 그래서 학기 처음에 “**regularization이 현 시점에서 가장 중요한 키워드 중 하나**”라고 말씀드렸던 거예요.

#### 3-3. 한눈에 비교 & 확인 문제

|  | Dropout (곱셈형 잡음) | Input noise (덧셈형 잡음) |
| --- | --- | --- |
| 교란 | $\tilde x_{ij}=\frac{m_{ij}}{1-q}x_{ij}$, $m_{ij}\sim\text{Bern}(1-q)$ | $\tilde{\mathbf{x}}_i=\mathbf{x}_i+\boldsymbol\varepsilon_i$, $\operatorname{Cov}=\sigma^2\mathbf I$ |
| 잡음 평균 | 0 (1/(1−q) 재척도화 덕분) | 0 (가정) |
| 잡음 분산 | $\frac{q}{1-q}x_{ij}^2$ — 값 크기에 비례 | $\sigma^2$ — 상수 |
| 행 i의 벌점 | $\frac{q}{1-q}\sum_j x_{ij}^2\beta_j^2$ (행마다 다름) | $\sigma^2\Vert \boldsymbol{\beta}\Vert ^2$ (모든 행 동일) |
| 기대 손실 | $\Vert \mathbf{y}-\mathbf{X}\boldsymbol{\beta}\Vert ^2+\frac{q}{1-q}\boldsymbol{\beta}^\top\mathbf D\boldsymbol{\beta}$ | $\Vert \mathbf{y}-\mathbf{X}\boldsymbol{\beta}\Vert ^2+n\sigma^2\Vert \boldsymbol{\beta}\Vert ^2$ |
| 해 | $(\mathbf{X}^\top\mathbf{X}+\frac{q}{1-q}\mathbf D)^{-1}\mathbf{X}^\top\mathbf{y}$ (가중 ridge) | $(\mathbf{X}^\top\mathbf{X}+n\sigma^2\mathbf I)^{-1}\mathbf{X}^\top\mathbf{y}$ (ridge) |
| 표준화 시 λ | $n\,q/(1-q)$ | $n\sigma^2$ |

**▸ Dropout에서 살아남은 값을 왜 $1/(1-q)$ 배 하나요? 안 하면 어떻게 되나요?**

$\mathbb{E}[m_{ij}]=1-q$이므로 $\mathbb{E}[\tilde x_{ij}]=\frac{1-q}{1-q}x_{ij}=x_{ij}$ — 평균을 보존해서 잡음 $\delta_{ij}$의 평균이 0이 됩니다. 재척도화를 안 하면 $\mathbb{E}[\tilde x_{ij}]=(1-q)x_{ij}$로 공변량이 체계적으로 줄어들어, 교차항이 0이 되지 않고 기대손실이 “잔차 + 벌점” 꼴로 깔끔하게 정리되지 않습니다(계수 추정에 편향이 생김).

**▸ 교차항 $-2r_i\boldsymbol\delta_i^\top\boldsymbol{\beta}$ 의 기댓값이 0이 되는 이유를 정확히 말해 보세요.**

데이터 $(\mathbf{x}_i,y_i)$에 조건부로 보면 $r_i$와 $\boldsymbol{\beta}$는 상수이고, 마스크가 데이터와 독립이며 $\mathbb{E}[\boldsymbol\delta_i\mid\mathbf{x}_i]=\mathbf 0$이기 때문입니다. 즉 $\mathbb{E}[-2r_i\boldsymbol\delta_i^\top\boldsymbol{\beta}\mid\mathbf{x}_i,y_i]=-2r_i\,\mathbb{E}[\boldsymbol\delta_i\mid\mathbf{x}_i]^\top\boldsymbol{\beta}=0$.

**▸ $\operatorname{Var}(\delta_{ij}\mid x_{ij})=\frac{q}{1-q}x_{ij}^2$ 을 유도해 보세요.**

$\delta_{ij}=\big(\frac{m_{ij}}{1-q}-1\big)x_{ij}$이고 상수 −1은 분산에 영향이 없으므로 $\operatorname{Var}(\delta_{ij}\mid x_{ij})=\frac{x_{ij}^2}{(1-q)^2}\operatorname{Var}(m_{ij})=\frac{x_{ij}^2}{(1-q)^2}q(1-q)=\frac{q}{1-q}x_{ij}^2$.

**▸ 표준화된 공변량(각 열의 제곱합 = n)에서 q = 0.2로 dropout하면 어떤 ridge와 같나요? 같은 효과를 내는 덧셈 잡음의 σ²는?**

$\lambda=n\cdot\frac{0.2}{0.8}=0.25n$인 ridge. 등가 잡음분산 $\sigma^2=q/(1-q)=0.25$.

**▸ “dropout을 한 번 적용해서 얻은 최소제곱 해 = ridge 해”라는 말은 맞나요?**

아니요. 한 번 뽑은 마스크(또는 잡음)로 얻은 해는 랜덤이고 ridge 해와 다릅니다. 같은 것은 **마스크/잡음에 대해 평균한 손실함수**이고, 그 평균 손실의 최소화 해가 (가중) ridge입니다. 실제 SGD 학습에서는 매 업데이트마다 새 마스크를 뽑아 평균 효과를 근사하는 셈입니다.

**▸ Input noise 증명에서 잡음이 정규분포일 필요가 있나요?**

없습니다. 사용한 것은 평균 $\mathbf 0$과 공분산 $\sigma^2\mathbf I$, 그리고 데이터·행 간 독립성뿐입니다(“Only the mean and covariance of the noise are used”).

**▸ Ridge에서 λ가 커지면 계수와 bias–variance는 어떻게 되나요? 이것을 dropout의 q와 연결해 보세요.**

λ가 커지면 계수가 0 쪽으로 더 수축 → 분산↓, 편향↑. dropout에서는 $\lambda\propto q/(1-q)$이므로 q를 키울수록(더 많이 drop할수록) 규제가 세집니다. q = 0이면 OLS.

### Part 4. 시험 대비

요약 노트 → 교수님 강조 포인트 → 서술형 → 계산 → 객관식 → 플래시카드 순서로 점검하세요. 답은 모두 접혀 있습니다.

**🗓️ 교수님이 말씀하신 남은 일정 [녹음3 39:10] [녹음3 40:18] [녹음3 40:48]**

> 남아 있는 챕터는 **survival(생존분석)**과 **multiple testing(다중검정)** — 비중은 조절하겠지만 건너뛰지는 않겠습니다. 다음 시간에는 **이해가 안 갔던 부분에 대한 질문**부터 받고, 뒤 챕터를 빠르게 해서 책 전체를 끝냅니다. **그다음 주가 프로젝트 발표**, **그다음 주가 기말고사**예요.

> 오늘 내용은 연구자들이 80년대부터 50년 가까이 해 온 거잖아요. 여러분은 아직 5시간도 안 했으니 이해가 안 되는 게 있는 게 당연합니다. 일단 읽어 보시고 다음 시간에 질문해 주세요.

#### 4-1. 한 장 요약 노트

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

#### 4-2. 교수님이 강조한 것 (녹음 근거)

**🎯 “이건 꼭” 리스트**

1. **Lagrange multiplier**는 “평생 써먹을 테크닉”. α가 제약조건을 목적함수 안으로 숨긴다. [녹음1 10:41] [녹음1 11:43]
2. $w=\sum\alpha_iy_ix_i$ — “중요한 결과”. 해가 데이터의 선형결합. [녹음1 17:39]
3. hyperplane(분류기)의 모든 계산이 **두 입력 벡터의 내적**으로만 표현된다 — SVM 이론을 이해하는 가장 중요한 결과. [녹음1 39:21]
4. “inner product로 되어 있으면 고차원으로 보내서 푸는 게 무조건 쉽다. 그걸 **커널 트릭**이라 한다. 어떻게 보내는지는 고민하지 않아도 된다. 커널만 선택하면 된다. **그렇게 외워주면 좋겠습니다.**” [녹음1 51:21]
5. p = 2, d = 2 다항 커널 = 6차원 φ의 내적 (칠판 유도). [녹음1 30:12]
6. Radial 커널 = 무한 차원 → 실무 기본값. 튜닝 모수(γ)는 중요하지만 소홀히 다뤄진다. [녹음1 37:52] [녹음1 52:23]
7. 의료·보건의 작은 표본 + multimodal 데이터 → 커널이 거의 유일한 대안. [녹음1 41:32] [녹음1 48:16]
8. SVM = **hinge loss + ridge penalty**. “머신러닝은 loss function을 정의하고 최소화하는 프레임워크로 전체가 이해된다 — 이번 학기 내내 강조.” [녹음1 59:32] [녹음1 1:01:00]
9. 커널의 한계: n×n 행렬의 역행렬은 GPU로 가속되지 않는다. [녹음1 1:03:08]
10. 딥러닝도 원리는 그대로: 좋은 설명변수를 스스로 만드는 회귀모형이고, 남은 일은 **loss 최소화**. sigmoid는 기울기 소실 → ReLU. [녹음2 23:38] [녹음2 26:20]
11. MNIST 모수 235,146개 ≫ 표본 6만 = “표본 100개에 변수 5000개”와 같은 상황 → **regularization(ridge)**이 당연히 필요. 약점은 만들어진 설명변수의 **의미 해석이 어렵다**는 것. [녹음2 33:04] [녹음2 34:34] [녹음2 37:36]
12. “새로운 규제의 본질을 이해하는 방법 = 그에 대응하는 **loss function**을 이해하는 것.” [녹음3 2:25]
13. Dropout·input noise(증강) → 교차항의 기댓값이 0 → **ridge penalty**가 남는다. “딥러닝류의 거의 모든 방식은 ridge 스타일 penalty.” 단, 계산량·유한 표본에서는 완전히 같지 않다. [녹음3 3:55] [녹음3 7:17] [녹음3 7:45]
14. “**Regularization**이 현 시점에서 가장 중요한 키워드 중 하나.” [녹음3 8:42]
15. CNN = convolution(특징을 하이라이트하는 필터, 필터 값도 학습되는 모수) + max pooling(크기 축소, 위치 변화에 둔감) → 마지막은 logistic/multinomial 회귀. CNN은 가까운 정보만, Transformer는 거리와 무관하게 모든 pair를 행렬곱으로(GPU). [녹음3 9:43] [녹음3 18:28] [녹음3 20:23]
16. Bag-of-words: unigram은 단어 순서를 잃는다 → 문맥에 따라 bigram 등 선택. 희소 벡터 + **lasso 로지스틱**이 신경망만큼 좋다 — “크고 헤비한 모델을 주의하라.” [녹음3 26:00] [녹음3 27:59] [녹음3 28:23]
17. 딥러닝은 **signal-to-noise ratio가 높을 때**(누가 봐도 같은 답) 빛난다. tabular 의료 데이터(“5년 내 암 발생”)에서는 개선이 생각보다 크지 않다. [녹음3 29:32] [녹음3 31:02]
18. RNN: 이전 state + 새 데이터 → 다음 state, 가중치 W·U는 시간에 불변, loss 최소화로 학습. 지금은 Transformer로 거의 대체(교육용으로 중요). [녹음3 32:03] [녹음3 37:36]

#### 4-3. 서술형 예상문제 (모범답안 포함)

**▸ 1. Maximal margin classifier의 해가 데이터의 내적에만 의존함을 primal → Lagrangian → dual 순서로 보이세요.**

Primal: $\min_{w,b}\frac12\|w\|^2$ s.t. $y_i(w^\top x_i+b)\ge1$. Lagrangian $L=\frac12\|w\|^2-\sum\alpha_i[y_i(w^\top x_i+b)-1]$, $\alpha_i\ge0$. Dual 함수는 $\min_{w,b}L$: $\partial L/\partial w=0\Rightarrow w=\sum\alpha_iy_ix_i$, $\partial L/\partial b=0\Rightarrow\sum\alpha_iy_i=0$. 대입하면

$$
g(\alpha)=\sum_i\alpha_i-\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\,x_i^\top x_j
$$

이므로 dual 문제 $\max_{\alpha\ge0,\ \sum\alpha_iy_i=0}g(\alpha)$는 데이터가 $x_i^\top x_j$(Gram 행렬)로만 들어간다. 강쌍대성으로 primal 해와 같고, 예측 $f(x)=w^\top x+b=\sum\alpha_iy_i\,x_i^\top x+b$, b도 support vector에서 $y_s(w^\top x_s+b)=1$로 구하므로 역시 내적만 필요하다.

**▸ 2. Support vector란 무엇이고, 왜 대부분의 $\alpha_i$ 가 0인가요?**

KKT 상보성 조건 $\alpha_i[y_i(w^\top x_i+b)-1]=0$ 때문에, 제약이 느슨한($y_i(w^\top x_i+b)>1$, 마진 밖) 관측은 $\alpha_i=0$이어야 한다. $\alpha_i>0$일 수 있는 것은 마진 경계 위(SVC에서는 마진 안쪽·오분류 포함)의 관측뿐이며 이들이 support vector다. $w=\sum\alpha_iy_ix_i$이므로 분류기는 support vector만으로 결정된다(멀리 있는 점을 움직여도 해가 변하지 않음).

**▸ 3. 커널 트릭을 설명하고, 다항 커널과 radial 커널의 특징공간을 비교하세요.**

해가 내적에만 의존하므로 $\langle x_i,x_j\rangle$를 $K(x_i,x_j)=\langle\phi(x_i),\phi(x_j)\rangle$로 바꾸면 φ를 계산하지 않고도 고차원 특징공간에서의 선형 분류기를 얻는다. 다항 커널 $(1+\langle x,x'\rangle)^d$의 φ는 d차 이하 단항식 $\binom{p+d}{d}$개(p = 2, d = 2면 6개: 1, √2x₁, √2x₂, x₁², x₂², √2x₁x₂)로 유한 차원. radial 커널 $\exp(-\gamma\|x-x'\|^2)$의 특징공간은 무한 차원이며 거리 기반이라 국소적; γ가 클수록 더 구불구불한 경계. 원래 공간에서는 비선형 경계가 된다.

**▸ 4. SVM을 “loss + penalty” 형태로 쓰고, 이것이 이번 학기 전체 관점에서 갖는 의미를 서술하세요.**

$\min_\beta\sum_i\max[0,1-y_if(x_i)]+\lambda\sum_j\beta_j^2$ — hinge loss + ridge penalty. 기하학적 아이디어(최대 마진 초평면)에서 출발했지만, 결국 다른 모형들처럼 “손실함수 + 규제”를 최소화하는 문제와 동치다. 따라서 hinge를 로지스틱의 음의 로그우도로 바꾸면 커널 로지스틱 회귀가 되고, 머신러닝 모형은 (1) 어떤 loss를 쓰는가, (2) 어떤 함수 클래스/penalty를 허용하는가로 이해·비교할 수 있다.

**▸ 5. 의료·보건 연구에서 커널 방법이 가지는 장점과 한계를 교수님 설명을 바탕으로 쓰세요.**

장점: 입력이 숫자 벡터일 필요 없이 이미지·텍스트·시계열·웨어러블 곡선 사이의 커널을 정의해 multimodal 회귀/분류를 할 수 있고, 딥러닝이 요구하는 큰 표본 없이도 작동 — 희귀질환 등 작은 표본에서 사실상 유일한 대안. 한계: n×n 커널 행렬과 그 역행렬 계산이 필요해 n이 크면 메모리·계산이 폭증하고 GPU로 가속되지 않는다. 또 커널 튜닝 모수 선택이 결과에 중요하지만 소홀히 다뤄진다.

**▸ 6. 신경망이 “설명변수를 만드는 과정”이라는 말의 의미와, 기존 통계모형 대비 장단점을 쓰세요.**

은닉 유닛 $A_k=g(w_{k0}+\sum_jw_{kj}X_j)$는 입력의 선형결합에 비선형 변환을 한 새 설명변수이고, 출력은 이들의 (로지스틱/선형) 회귀다. 기존에는 사람이 나이·성별, 신호의 최댓값 등 요약 변수를 curation했지만(원 정보 손실), 신경망은 예측을 최대화하는 특징을 데이터로부터 학습한다. 장점: 이미지·신호 등 복잡한 원자료에서 높은 예측력. 단점: 만든 특징의 의미 해석이 어렵고, 모수가 매우 많아 큰 표본과 규제가 필요하며, 최적화가 non-convex.

**▸ 7. CNN의 convolution과 pooling이 각각 하는 일을 설명하세요.**

Convolution: 작은 필터를 이미지 위로 밀며 국소 패치와 내적 → 필터가 표현하는 패턴(모서리, 줄무늬)이 있는 곳에서 큰 값을 갖는 새 feature map(채널). 필터 값은 학습되는 모수이고 모든 위치에서 공유된다. Pooling: 2×2 블록의 최댓값만 남겨 크기를 1/4로 줄이고 특징을 선명하게 하며 위치 변화에 둔감(위치 불변성)하게 한다. 이를 반복해 작은 크기에 핵심 특징만 남긴 뒤 flatten해 softmax 회귀.

**▸ 8. 딥러닝이 항상 좋은가? IMDB와 NYSE 예로 답하세요.**

아니다. 큰 성공은 signal-to-noise ratio가 높은 문제(이미지 인식, 번역)에서 나왔다. IMDB 감성분석에서 lasso 로지스틱(glmnet) 88%가 LSTM 87%, 단순 RNN 76%보다 같거나 좋았고, NYSE 거래량 예측에서 모수 16개의 AR(5)(R² 0.41)가 모수 205개의 RNN(R² 0.42)과 거의 같았다. 잡음이 많은 데이터에서는 단순 모형이 비슷한 성능에 해석까지 쉬우므로 선호된다(Occam's razor). 교수님: tabular 의료 데이터는 신호가 약해 딥러닝으로 크게 개선되지 않는 경우가 많다.

**▸ 9. 선형회귀에서 dropout의 기대 손실이 ridge가 됨을 보이세요.**

$\tilde x_{ij}=\frac{m_{ij}}{1-q}x_{ij}$, $m_{ij}\sim\text{Bernoulli}(1-q)$ 독립. $\delta_i=\tilde x_i-x_i$는 $\mathbb{E}[\delta_i]=0$, $\operatorname{Cov}(\delta_i)=\frac q{1-q}\operatorname{diag}(x_{i1}^2,\dots,x_{ip}^2)$. $r_i=y_i-x_i^\top\beta$로 두면

$$
\mathbb{E}(y_i-\tilde x_i^\top\beta)^2=r_i^2-2r_i\mathbb{E}[\delta_i]^\top\beta+\beta^\top\operatorname{Cov}(\delta_i)\beta=r_i^2+\frac q{1-q}\sum_jx_{ij}^2\beta_j^2
$$

i에 대해 더하면 $\|y-X\beta\|^2+\frac q{1-q}\beta^\top D\beta$, $D=\operatorname{diag}(\sum_ix_{ij}^2)$ — 열마다 가중치가 다른 ridge. 표준화하면 $\lambda=n\,q/(1-q)$.

**▸ 10. 입력에 가우시안 잡음을 더해 학습하는 것이 ridge와 같음을 보이고, λ를 σ로 나타내세요.**

$\tilde x_i=x_i+\varepsilon_i$, $\mathbb{E}\varepsilon_i=0$, $\operatorname{Cov}\varepsilon_i=\sigma^2I$, y는 그대로. $(y_i-\tilde x_i^\top\beta)^2=(r_i-\varepsilon_i^\top\beta)^2$의 기댓값 $=r_i^2-0+\beta^\top(\sigma^2I)\beta=r_i^2+\sigma^2\|\beta\|^2$. 합하면 $\|y-X\beta\|^2+n\sigma^2\|\beta\|^2$ → $\hat\beta=(X^\top X+n\sigma^2I)^{-1}X^\top y$, 즉 $\lambda=n\sigma^2$. 잡음이 클수록 강한 축소. 데이터 증강(슬라이드 40–41)의 이론적 근거.

**▸ 11. Double descent 현상을 설명하고 “최소 노름 해”의 역할을 쓰세요.**

모형 복잡도 d를 늘리면 d < n에서는 고전적 편향–분산 U자, d = n(보간 임계점)에서는 해가 유일해 잡음까지 맞추느라 계수가 폭발해 테스트 오차가 급증한다. d > n이면 0-잔차 해가 무수히 많고 그중 $\sum\hat\beta_j^2$가 최소인 해를 고르면, d가 커질수록 노름이 작아져 덜 구불구불한 해가 되고 테스트 오차가 다시 감소한다. 최소 노름 해는 λ → 0⁺ ridge 해와 같고, 0에서 시작한 작은 스텝 SGD가 자동으로 찾아가는 해(암묵적 규제)다.

**▸ 12. 기울기 소실 문제와 ReLU가 이를 완화하는 이유를 쓰세요.**

역전파에서 앞쪽 층 가중치의 기울기는 각 층의 $g'(z)$를 곱한 값이다. sigmoid는 $g'(z)=\sigma(1-\sigma)\le1/4$이므로 층이 깊으면 곱이 지수적으로 작아져($\le(1/4)^L$) 앞쪽 층이 학습되지 않는다. ReLU는 $z>0$에서 $g'=1$이라 곱해도 줄지 않아 기울기가 유지된다(계산도 간단).

#### 4-4. 계산 문제

**🧮 C1. 거리와 마진**

초평면 $f(x)=-1+3x_1+4x_2$. 관측 A = (1, 1), y = +1과 B = (0, 0), y = −1의 초평면까지 (부호 있는) 거리와, 이 두 점만 있을 때의 마진은?

**▸ 풀이**

$\|\beta\|=\sqrt{3^2+4^2}=5$. A: $y f=1\cdot(-1+3+4)=6$ → 거리 6/5 = 1.2. B: $y f=(-1)(-1)=1$ → 거리 0.2. 둘 다 양수라 정분류, 마진 = 최소 거리 = 0.2. (MMC라면 이 최소 거리를 최대화하도록 초평면을 고른다)

**🧮 C2. 두 점짜리 SVM을 dual로 풀기**

$x_1=(1,1),\ y_1=+1$; $x_2=(-1,-1),\ y_2=-1$. (a) $\sum\alpha_iy_i=0$과 $w=\sum\alpha_iy_ix_i$로 w를 α로 나타내고, (b) dual 목적함수를 최대화해 α를 구한 뒤, (c) w, b, 마진을 구하고 (d) $p^*=d^*$를 확인하세요.

**▸ 풀이**

1. $\alpha_1-\alpha_2=0\Rightarrow\alpha_1=\alpha_2=\alpha$. $w=\alpha(1,1)-\alpha(-1,-1)=2\alpha(1,1)$.
2. Gram: $\langle x_1,x_1\rangle=\langle x_2,x_2\rangle=2$, $\langle x_1,x_2\rangle=-2$, $y_1y_2=-1$. $\sum_{i,j}\alpha_i\alpha_jy_iy_j\langle x_i,x_j\rangle=\alpha^2(2+2+2\cdot(-1)(-2))=8\alpha^2$. $g(\alpha)=2\alpha-4\alpha^2$ → $g'=2-8\alpha=0$ → $\alpha=1/4$.
3. $w=(0.5,0.5)$. SV 조건 $y_1(w^\top x_1+b)=1$: $1+b=1\Rightarrow b=0$. 마진 $=1/\|w\|=1/\sqrt{0.5}=\sqrt2$ (= 원점을 지나는 직선 $x_1+x_2=0$에서 (1,1)까지 거리 $2/\sqrt2$ ✔).
4. $p^*=\frac12\|w\|^2=\frac12(0.25+0.25)=0.25$, $d^*=g(1/4)=0.5-0.25=0.25$ ✔ 강쌍대성.

**🧮 C3. 다항 커널을 두 가지 방법으로**

$x=(1,2)$, $x'=(3,-1)$, $K(x,x')=(1+\langle x,x'\rangle)^2$을 (a) 공식으로, (b) $\phi(x)=(1,\sqrt2x_1,\sqrt2x_2,x_1^2,x_2^2,\sqrt2x_1x_2)$의 내적으로 계산하세요.

**▸ 풀이**

(a) $\langle x,x'\rangle=3-2=1$ → $K=(1+1)^2=4$. (b) $\phi(x)=(1,\sqrt2,2\sqrt2,1,4,2\sqrt2)$, $\phi(x')=(1,3\sqrt2,-\sqrt2,9,1,-3\sqrt2)$. 내적 $=1+6-4+9+4-12=4$ ✔. 커널은 6차원 계산을 2차원 내적 한 번으로 해 준다.

**🧮 C4. Radial 커널과 γ**

$x=(0,0)$, $x'=(1,1)$일 때 γ = 0.1, 1, 10에서 $K(x,x')$는?

**▸ 풀이**

$\|x-x'\|^2=2$. γ = 0.1: $e^{-0.2}=0.819$; γ = 1: $e^{-2}=0.135$; γ = 10: $e^{-20}\approx2\times10^{-9}$. γ가 클수록 조금만 떨어져도 “남남”이 되어 각 관측의 영향이 국소적 → 경계가 구불구불(분산↑, 과적합 위험; Heart 데이터에서 γ = 10⁻¹의 학습 ROC가 좋았던 이유).

**🧮 C5. 신경망 모수 세기**

(a) 784 → 128(ReLU) → 10(softmax), (b) 입력 32×32×3에 3×3 필터 6개(패딩 없음) convolution 후 2×2 max pooling: 출력 크기와 conv 층 모수 수, (c) 은닉 20, 입력 5인 RNN(출력 1).

**▸ 풀이**

(a) $(784+1)\cdot128+(128+1)\cdot10=100{,}480+1{,}290=101{,}770$. (b) conv: $30\times30\times6$ → pool: $15\times15\times6$; 모수 $6\times(3\cdot3\cdot3+1)=168$. (c) $W: 20\times6=120$, $U: 20\times20=400$, $B: 21$ → 541.

**🧮 C6. Softmax와 cross-entropy**

3-클래스 점수 $Z=(1,1,1)$과 $Z=(3,0,0)$의 softmax 확률, 정답이 1번 클래스일 때 각각의 손실은?

**▸ 풀이**

(1,1,1) → (1/3, 1/3, 1/3), 손실 $-\log(1/3)=\log3\approx1.099$. (3,0,0): $e^3=20.09$, 합 22.09 → (0.909, 0.045, 0.045), 손실 $-\log0.909\approx0.095$. 정답 클래스 점수를 올릴수록 손실↓.

**🧮 C7. Epoch과 업데이트 횟수**

n = 60,000, 미니배치 128로 30 epoch 학습하면 대략 몇 번 기울기 업데이트를 하나요?

**▸ 풀이**

1 epoch ≈ 60,000/128 ≈ 469회 → 30 epoch ≈ 14,070회 (마지막 미니배치를 포함하면 epoch당 469회).

**🧮 C8. Dropout과 입력 잡음의 λ**

(a) 표준화된 X($\sum_ix_{ij}^2=n=100$)에서 dropout q = 0.2와 q = 0.5에 대응하는 ridge λ는? (b) n = 50, 입력 잡음 σ = 0.2에 대응하는 λ는? (c) 설명변수 1개, $\sum x_i^2=14$, $\sum x_iy_i=28$일 때 OLS, dropout(q = 0.5), 입력잡음(n = 3, σ² = 1/3)의 추정치는?

**▸ 풀이**

(a) $\lambda=n\,q/(1-q)$: q = 0.2 → 100·0.25 = 25, q = 0.5 → 100·1 = 100. (b) $\lambda=n\sigma^2=50\cdot0.04=2$.

(c) OLS $=28/14=2$. dropout: $D=14$, $q/(1-q)=1$ → $28/(14+14)=1$. 입력잡음: $\lambda=3\cdot\frac13=1$ → $28/(14+1)\approx1.867$.

일반화: 변수 1개면 $\hat\beta_{\text{dropout}}=\dfrac{\sum xy}{\sum x^2\,(1+\frac q{1-q})}=(1-q)\,\hat\beta_{\text{OLS}}$ — dropout은 OLS를 정확히 (1−q)배로 줄인다.
