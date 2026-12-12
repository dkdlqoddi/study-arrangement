<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 12차시 학습자료 (HTML 학습자료 변환본) (6/6)

> 원본: `machine_learning_for_health_science/20261125/20261125_학습자료.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 684개 · 객관식 16문항 · 플래시카드 40장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 녹음 전사 원문은 비공개로 분리했습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님).
> [◀ 이전 부분](study_guide_summary_part05.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
#### 4-5. 객관식 퀴즈

Q1. MMC의 dual 문제에서 데이터가 들어가는 형태는?

1. 각 관측의 노름 $\|x_i\|$만
2. 모든 쌍의 내적 $\langle x_i,x_j\rangle$만
3. 설계행렬의 역행렬 $(X^\top X)^{-1}$
4. 반응 $y_i$만

**정답: 2번 (모든 쌍의 내적 $\langle x_i,x_j\rangle$ 만)**

해설: dual 목적함수 $\sum\alpha_i-\frac12\sum\alpha_i\alpha_jy_iy_j\langle x_i,x_j\rangle$ — Gram 행렬만 필요. 그래서 커널로 치환 가능.

Q2. KKT 조건에 따라 $\alpha_i>0$일 수 있는 관측은?

1. 모든 관측
2. 마진 밖에서 정분류된 관측
3. 마진 경계 위(또는 안쪽)의 support vector
4. 이상치만

**정답: 3번 (마진 경계 위(또는 안쪽)의 support vector)**

해설: 상보성 $\alpha_i[y_i(w^\top x_i+b)-1]=0$ → 제약이 느슨하면 $\alpha_i=0$.

Q3. p = 2, d = 2 다항 커널 $(1+\langle x,x'\rangle)^2$에 대응하는 특징공간의 차원은?

1. 2
2. 3
3. 4
4. 6

**정답: 4번 (6)**

해설: $\binom{p+d}{d}=\binom42=6$: 1, √2x₁, √2x₂, x₁², x₂², √2x₁x₂.

Q4. Radial 커널에 대한 설명으로 옳은 것은?

1. 암묵적 특징공간이 무한 차원이며, γ가 클수록 경계가 더 국소적·유연해진다
2. 특징공간이 p차원으로 원래 공간과 같다
3. γ는 결과에 거의 영향이 없다
4. 두 점의 내적으로 정의된다

**정답: 1번 (암묵적 특징공간이 무한 차원이며, γ가 클수록 경계가 더 국소적·유연해진다)**

해설: $\exp(-\gamma\|x-x'\|^2)$ — 거리 기반, 무한 차원. γ는 중요한 튜닝 모수.

Q5. Hinge loss $\max(0,1-y_if(x_i))$가 0이 되는 조건은?

1. $y_if(x_i)=0$
2. $y_if(x_i)\ge1$
3. $y_if(x_i)<0$
4. 항상 양수

**정답: 2번 ($y_if(x_i)\ge1$)**

해설: 마진 밖에서 정분류 → 손실 0 → 해에 영향 없음(support vector 아님).

Q6. K = 4 클래스에 OVO를 쓰면 적합하는 2-클래스 SVM 수는?

1. 3
2. 4
3. 6
4. 12

**정답: 3번 (6)**

해설: $\binom42=6$. OVA라면 4개.

Q7. 은닉층 활성함수 g가 항등함수(선형)이면?

1. 신경망 전체가 선형회귀와 같아진다
2. 기울기 소실이 심해진다
3. 모수 수가 0이 된다
4. softmax를 쓸 수 없다

**정답: 1번 (신경망 전체가 선형회귀와 같아진다)**

해설: 선형의 합성은 선형 — 슬라이드 3의 “What if g( ) is linear?”

Q8. sigmoid 도함수의 최댓값은?

1. 1
2. 1/4
3. 1/2
4. e

**정답: 2번 (1/4)**

해설: $\sigma'=\sigma(1-\sigma)$, σ = 1/2에서 1/4 → 깊은 망에서 기울기 소실.

Q9. 2×2 max pooling의 효과가 아닌 것은?

1. 가로·세로를 각각 절반으로
2. 작은 위치 변화에 둔감
3. 특징을 선명하게
4. 학습할 모수를 크게 늘린다

**정답: 4번 (학습할 모수를 크게 늘린다)**

해설: pooling에는 학습 모수가 없다.

Q10. IMDB 감성분석 결과로 옳은 것은?

1. 단순 RNN이 가장 좋았다(95%)
2. LSTM이 lasso보다 10%p 높았다
3. lasso 로지스틱(glmnet) 88%가 LSTM 87%와 비슷하거나 나았다
4. 신경망은 50% 수준이었다

**정답: 3번 (lasso 로지스틱(glmnet) 88%가 LSTM 87%와 비슷하거나 나았다)**

해설: RNN 76%, LSTM 87%, glmnet 88% — 단순 모형이 충분히 강하다.

Q11. RNN의 “recurrent”가 뜻하는 것은?

1. 시점마다 다른 가중치를 쓴다
2. 모든 시점에서 같은 W, U, B를 쓰고 이전 은닉상태를 다시 입력한다
3. 출력을 다시 입력 이미지로 쓴다
4. 데이터를 여러 번 반복 학습한다

**정답: 2번 (모든 시점에서 같은 W, U, B를 쓰고 이전 은닉상태를 다시 입력한다)**

해설: 가중치 공유 → 모수 수가 순서열 길이와 무관.

Q12. 선형회귀에서 dropout(탈락 확률 q)의 기대 손실에 더해지는 penalty는?

1. $\frac q{1-q}\beta^\top D\beta$, $D=\operatorname{diag}(\sum_ix_{ij}^2)$
2. $q\sum|\beta_j|$
3. $\frac{1-q}{q}\|\beta\|^2$
4. penalty가 생기지 않는다

**정답: 1번 ($\frac q{1-q}\beta^\top D\beta$ , $D=\operatorname{diag}(\sum_ix_{ij}^2)$)**

해설: Part 3-1. 표준화하면 $\lambda=n\,q/(1-q)$.

Q13. 입력에 분산 σ²인 잡음을 더해 학습하는 것과 동치인 ridge의 λ는? (n개 관측, 합 손실)

1. σ
2. σ²
3. nσ²
4. n/σ²

**정답: 3번 (nσ²)**

해설: $\|y-X\beta\|^2+n\sigma^2\|\beta\|^2$.

Q14. Double descent에서 d > n일 때 선택하는 해는?

1. 잔차 제곱합이 가장 큰 해
2. 임의의 0-잔차 해
3. lasso 해
4. 0-잔차 해 중 $\sum\hat\beta_j^2$가 최소인 해

**정답: 4번 (0-잔차 해 중 $\sum\hat\beta_j^2$ 가 최소인 해)**

해설: 최소 노름 = λ → 0⁺ ridge. d가 커질수록 노름이 작아져 덜 구불구불.

Q15. 딥러닝이 단순 모형보다 크게 유리한 상황은?

1. 표본이 작고 잡음이 많은 tabular 데이터
2. signal-to-noise ratio가 높고 데이터가 큰 경우(이미지 인식, 번역)
3. 해석이 가장 중요한 경우
4. 변수가 2–3개뿐인 경우

**정답: 2번 (signal-to-noise ratio가 높고 데이터가 큰 경우(이미지 인식, 번역))**

해설: 슬라이드 33, 46. 아니면 Occam's razor.

Q16. 커널 방법이 아주 큰 n에서 불리한 이유(교수님 설명)는?

1. 커널은 이미지에 정의할 수 없어서
2. 항상 과소적합해서
3. n×n 커널 행렬의 역행렬 계산이 필요하고 GPU로 잘 가속되지 않아서
4. support vector가 없어서

**정답: 3번 (n×n 커널 행렬의 역행렬 계산이 필요하고 GPU로 잘 가속되지 않아서)**

해설: GPU는 단순한 곱셈·덧셈의 대규모 병렬에 강하지만 역행렬은 그렇게 풀리지 않는다.

#### 4-6. 플래시카드

**Maximal margin classifier** — 분리 가능한 데이터에서 가장 가까운 점까지의 거리(마진)를 최대화하는 초평면. $\min\frac12\|w\|^2$ s.t. $y_i(w^\top x_i+b)\ge1$.

**±1 코딩의 장점** — $y_if(x_i)>0$ 하나로 정분류를 표현, $y_if(x_i)/\|\beta\|$가 곧 부호 있는 거리.

**Lagrange multiplier의 역할** — 제약조건을 목적함수 안으로 “숨겨” 제약 없는 문제로 바꾼다 (α ≥ 0, 제약 위반 시 벌점).

**Stationarity 조건 (SVM)** — $w=\sum\alpha_iy_ix_i$, $\sum\alpha_iy_i=0$.

**SVM dual 목적함수** — $\sum\alpha_i-\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\langle x_i,x_j\rangle$, s.t. $\alpha_i\ge0,\ \sum\alpha_iy_i=0$.

**강쌍대성 (strong duality)** — primal 최적값 = dual 최적값 ($p^*=d^*$). 볼록 2차계획인 SVM에서 성립 → dual을 풀어도 된다.

**KKT 상보성** — $\alpha_i[y_i(w^\top x_i+b)-1]=0$ → support vector만 $\alpha_i>0$.

**Gram 행렬** — 모든 쌍의 내적 $\langle x_i,x_j\rangle$를 담은 n×n 행렬. dual은 이것만 있으면 풀린다.

**커널의 정의** — $K(x,x')=\langle\phi(x),\phi(x')\rangle$ — 고차원으로 보낸 뒤의 내적을 원래 공간에서 바로 계산하는 함수.

**커널 트릭** — 해가 내적에만 의존하므로 내적을 커널로 치환해 φ를 계산하지 않고 고차원(무한 차원 가능)에서 선형 분류. 사용자는 커널만 고른다.

**다항 커널** — $(1+\langle x,x'\rangle)^d$ — d차 이하 다항식 기저 $\binom{p+d}{d}$개의 내적.

**Radial(RBF, Gaussian) 커널** — $\exp(-\gamma\|x-x'\|^2)$ — 무한 차원, 국소적, 실무 기본값. γ = 튜닝 모수.

**Support vector classifier의 budget C** — 허용하는 slack 총량. C↑ → 마진 넓음, SV 많음, 분산↓ 편향↑.

**Hinge loss** — $\max(0,1-y_if(x_i))$. SVC = hinge loss + ridge penalty.

**OVA vs OVO** — OVA: K개(k vs 나머지), 최대 $\hat f_k$로 분류. OVO: $\binom K2$개 쌍별, 다수결. K가 크지 않으면 OVO.

**SVM vs 로지스틱 회귀** — 거의 분리 가능하면 SVM(·LDA)이 낫고, 아니면 ridge LR과 비슷. 확률이 필요하면 LR.

**Multimodality와 커널** — 이미지·텍스트·신호 사이의 커널을 정의하면 작은 표본에서도 여러 종류의 데이터를 한 모형에 넣을 수 있다.

**텐서** — 행렬이 여러 층 쌓인 배열(예: RGB 이미지 32×32×3). 스칼라 → 벡터 → 행렬 → 텐서.

**Activation (활성값)** — $A_k=g(w_{k0}+\sum_jw_{kj}X_j)$ — 신경망이 만든 파생 설명변수.

**ReLU** — $\max(0,z)$. 양수에서 기울기 1 → 기울기 소실 완화, 계산 간단.

**기울기 소실** — 역전파에서 $g'$가 층마다 곱해져 앞쪽 층 기울기가 0에 가까워지는 현상(sigmoid: $g'\le1/4$).

**Softmax** — $f_m(X)=e^{Z_m}/\sum_\ell e^{Z_\ell}$ — 점수를 합 1인 확률로.

**Cross-entropy** — $-\sum_i\sum_my_{im}\log f_m(x_i)$ = 다항 음의 로그우도. one-hot이면 정답 클래스의 −log 확률.

**MNIST 네트워크 모수 수** — 784–256–128–10 → 200,960 + 32,896 + 1,290 = 235,146.

**Convolution filter** — 작은 가중치 행렬을 이미지 위로 밀며 내적 → 패턴이 있는 곳에서 큰 값. 값은 학습되며 위치마다 공유.

**Max pooling** — 겹치지 않는 2×2 블록의 최댓값 → 크기 1/4, 위치 불변성.

**Bag-of-words** — 사전 10K 단어의 출현 여부 이진 벡터로 문서를 표현. 순서·문맥 손실. bigram/m-gram으로 보완.

**Word embedding** — one-hot(10K) 대신 m차원 실수 벡터(word2vec, GloVe). 비슷한 단어 → 가까운 벡터.

**RNN 은닉상태 갱신식** — $A_{\ell k}=g(w_{k0}+\sum_jw_{kj}X_{\ell j}+\sum_su_{ks}A_{\ell-1,s})$.

**LSTM** — 단기 기억($A_{\ell-1}$)에 더해 먼 과거에 닿는 장기 기억 경로를 둔 RNN. IMDB 87%.

**AR(L)** — $v_t$를 직전 L개 값에 OLS 회귀. NYSE에서 AR(5) R² 0.41 ≈ RNN 0.42.

**Occam's razor (Ch10)** — 비슷하게 잘 되면 단순한 모형을 — 해석 가능.

**경사하강 업데이트** — $\theta^{t+1}=\theta^t-\rho\nabla R(\theta^t)$, ρ = 학습률.

**Backpropagation** — 미분의 연쇄법칙으로 잔차를 출력 → 입력 방향으로 전달해 모든 가중치의 기울기를 효율적으로 계산.

**SGD와 epoch** — 무작위 미니배치로 기울기 계산. epoch = n개가 한 번씩 처리되는 업데이트 수(n/batch).

**Early stopping** — 작은 학습률로 검증오차가 오르기 전에 멈춤 → ridge와 비슷한 규제 효과.

**Dropout** — SGD마다 유닛을 확률 q(φ)로 끄고 남은 가중치를 1/(1−q)배. 선형회귀에서 $\frac q{1-q}\beta^\top D\beta$ ridge.

**Data augmentation** — 입력을 자연스럽게 변형한 복사본(라벨 그대로)으로 학습. OLS에서 입력 잡음 = ridge($\lambda=n\sigma^2$).

**Double descent** — 복잡도가 보간 임계점(d = n)을 넘으면 테스트 오차가 다시 감소 — 최소 노름 해 덕분.

**최소 노름 해** — 0-잔차 해 중 $\|\beta\|^2$ 최소 = λ → 0⁺ ridge 해 = 0에서 시작한 SGD가 찾는 해.

(녹음 전사 부록 「부록. 강의 녹음 전체 전사 (자동 음성인식)」은 비공개 자료로 분리했습니다.)
