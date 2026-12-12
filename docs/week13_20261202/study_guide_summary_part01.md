<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 13차시 학습자료 (HTML 학습자료 변환본) (1/6)

> 원본: `machine_learning_for_health_science/20261202/20261202_study_guide.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 522개 · 객관식 49문항 · 플래시카드 56장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님).
> [다음 부분 ▶](study_guide_summary_part02.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
MACHINE LEARNING FOR HEALTH SCIENCE · 2026-12-02 강의

## 스스로 공부하는 시험 대비 학습자료

교수님 핸드아웃(Ch10·Ch11·Ch13), 내가 받아 적은 노트, 칠판 사진, 강의 녹음(약 2시간 35분)을 하나로 엮었습니다.

각 개념마다 **📝 내 노트**, **🎓 교수님 강조**, **💡 시험 포인트**, **⚠️ 헷갈리는 점**이 붙어 있고, 슬라이드 번호가 표시되어 있어 핸드아웃과 바로 대조할 수 있습니다.

Ch10 Deep Learning · 47 slides · Ch11 Survival Analysis · 52 slides · Ch13 Multiple Testing · 39 slides · 퀴즈 · 연습문제 · 플래시카드

#### 이 자료 사용법

1. **1회독 — 개념 이해:** 각 챕터 본문을 순서대로 읽고, 섹션 제목 옆 학습 완료 체크박스를 눌러 진도를 기록하세요. (진도는 이 브라우저에 자동 저장)
2. **2회독 — 손으로 계산:** 계산 연습문제를 직접 풀고 해설과 비교하세요. Kaplan–Meier, log-rank, partial likelihood, Holm/BH는 손계산이 핵심입니다.
3. **3회독 — 인출 연습:** 개념 퀴즈와 플래시카드로 기억을 꺼내 보는 연습을 하세요. 틀린 문제의 해설에는 관련 섹션 링크가 있습니다.
4. **시험 직전:** 공식 요약과 강의 흐름 & 교수님 강조 포인트만 빠르게 훑으세요.

인터랙티브 도구: Kaplan–Meier & log-rank 계산기 · 다중검정(Bonferroni/Holm/BH) 계산기 · FWER 곡선 · 경사하강법 데모 · Max pooling 데모. 각 절 제목 아래 **📑 핸드아웃 슬라이드** 썸네일을 누르면 크게 볼 수 있습니다(←/→ 이동, Esc 닫기). 상단 🌙 버튼으로 다크 모드, 인쇄(Ctrl+P)하면 정리본으로 출력됩니다.

#### 한눈에 보는 세 챕터

Ch10

##### Deep Learning

- 신경망 = **선형결합 → 비선형 활성화**의 반복 (g가 선형이면 그냥 선형모형)
- CNN: convolution(필터) + pooling → 이미지 feature
- RNN: 같은 가중치(W,U,B)를 시퀀스에 반복 적용
- 학습: 경사하강법 + backprop(chain rule), SGD·epoch
- 정규화: ridge, dropout, augmentation, early stopping
- **언제 쓰나?** SNR 높고 데이터 클 때. 아니면 단순 모형 (Occam's razor)

Ch11

##### Survival Analysis

- 데이터 = **(Y, δ)** : Y = min(T, C), δ = 1(T ≤ C) — n×2
- S(t)=P(T>t), hazard h(t) (순간 위험률)
- **Kaplan–Meier**: 사건 시점마다 (r−q)/r 를 곱함
- **Log-rank test**: Σ(관측−기대)/√분산 ~ N(0,1)
- **Cox PH**: h(t|x)=h₀(t)e^{xβ}, HR=e^β, partial likelihood
- 평가: C-index, risk group KM / 정규화 Cox (glmnet)

Ch13

##### Multiple Testing

- 검정을 많이 하면 우연히 작은 p-value가 반드시 나온다
- **FWER** = P(V ≥ 1) → Bonferroni (α/m), **Holm** (더 강력)
- **FDR** = E(V/R) → **Benjamini–Hochberg**
- Holm은 min(step-down), BH는 max(step-up)
- 귀무분포를 모를 때: permutation(re-sampling) p-value
- GWAS 관행: p < 5×10⁻⁸

**🎙️ 강의 녹음 반영**

세 개의 녹음(약 2시간 36분)을 자동 전사해 교수님이 강조한 내용을 각 절 끝의 **🎓 교수님 강조** 상자 28개로 넣었습니다. 전체 흐름·Top 강조점·수업 중 질문은 강의 흐름 & 교수님 강조 페이지에 모았습니다. (자동 전사라 표현이 조금 다를 수 있어요.)

📅 녹음 마지막 공지: **다음 주 조별 프로젝트 발표, 그다음 주 기말고사.**

CHAPTER 10 · HANDOUT Ch10_DeepL.pdf (47 slides)

### Deep Learning

신경망의 기본 구조 → MNIST → CNN → 문서분류·RNN → 시계열 → 언제 쓰나 → 학습(경사하강·역전파) → 정규화 요령 → Double descent

#### 10.1 단일 은닉층 신경망 (slides 2–4)

📑 핸드아웃 slides 2–4

입력 $X_1,\dots,X_p$의 **선형결합**을 만들고, 그것에 **비선형 함수 g**를 씌운 값(activation)을 새로운 설명변수처럼 쓰는 모형.

$$
f(X)=\beta_0+\sum_{k=1}^{K}\beta_k h_k(X)=\beta_0+\sum_{k=1}^{K}\beta_k\, g\!\Big(w_{k0}+\sum_{j=1}^{p}w_{kj}X_j\Big)
$$

Input layer(X) → Hidden layer($A_1,\dots,A_K$) → Output layer($f(X)\to Y$). $w_{kj}$: weights, $w_{k0}$: bias(intercept)

- $A_k=h_k(X)=g(w_{k0}+\sum_j w_{kj}X_j)$ 를 hidden layer의 **activation**이라 부른다 → 원래 feature의 선형결합을 비선형 변환한 **derived feature**.
- **Activation function** $g(z)$: **sigmoid** $g(z)=\dfrac{e^z}{1+e^z}=\dfrac{1}{1+e^{-z}}$, **ReLU**(rectified linear) $g(z)=(z)_+=\max(0,z)$. 요즘은 ReLU가 표준(계산이 싸고 기울기 소실이 덜함).
- 회귀라면 $\sum_{i=1}^n (y_i-f(x_i))^2$ 를 최소화해서 적합한다.
- 은닉층을 여러 개 쌓으면 **deep neural network** — 딥러닝의 전형적인 architecture.

**💡 시험 포인트 — 교수님 질문: "1) What if g( ) is linear?" (slide 3)**

$g(z)=z$이면 $f(X)=\beta_0+\sum_k\beta_k\big(w_{k0}+\sum_j w_{kj}X_j\big)=\underbrace{\Big(\beta_0+\sum_k\beta_k w_{k0}\Big)}_{\text{새 절편}}+\sum_j\underbrace{\Big(\sum_k\beta_k w_{kj}\Big)}_{\text{새 계수}}X_j$ — 결국 **X에 대한 선형모형으로 붕괴(collapse)**한다. 층을 아무리 쌓아도 마찬가지. 그래서 hidden layer의 활성화 함수는 반드시 **비선형**이어야 한다.

**📝 내 노트 (slide 3 뒤)**

보통은 사람이 나이·성별처럼 "좋은 설명변수"를 골라 넣지만 그건 *인간의 희망*이다. 측정된 걸 **원형 그대로** 넣어서 모델이 prediction하게 한다. 대신 추정해야 할 parameter(W라는 coefficient, weight vector)가 **굉장히 빠르게 증가**한다. 컴퓨팅이 좋아지고 샘플사이즈가 커져서 쓸 수 있는 모델이 되었다. g()는 non-linear이고 linear와 non-linear를 여러 번 반복하기 때문에, 그렇게 만들어진 설명변수를 **해석하기가 너무 어려워지는 게 문제**.

역사(slide 2): 1980년대 유행 → 1990년대 SVM·Random Forest·Boosting에 밀림 → 2010년경 Deep Learning으로 부활, 2020년대 지배적. 성공 요인: 컴퓨팅 파워, 대규모 학습데이터, TensorFlow·PyTorch. 2019 튜링상: LeCun, Hinton, Bengio.

**🎓 교수님 강조 — 녹음① 00:02–06:35 (18:33~)**

오늘 다루는 딥러닝은 **생성형 AI가 아니라 supervised learning의 딥러닝**. 교수님의 한 줄 정의: **"베스트 prediction을 하기 위해 제일 좋은 설명변수를 스스로 만드는 과정을 포함하는 모델"** — 맨 끝 단계는 결국 $A_1,\dots,A_K$를 설명변수로 쓰는 **선형(회귀)모형**이고, β는 회귀계수처럼 해석된다.

“특히 이 G라는 함수가 리니어가 아닌 게 매우 중요합니다. 리니어로 넣으면 모든 건 선형회귀 모양으로 다 써져요. 새로운 게 아무것도 없는 거죠.”

비선형 변환과 선형결합을 수십 번 반복해 만든 설명변수는 성능은 좋지만 **해석이 너무 어렵다** → XAI 분야가 등장했지만 아직 보건의료 영역에서 만족스러운 수준은 아니다.

#### 10.2 다층 신경망과 MNIST (slides 5–8)

📑 핸드아웃 slides 5–8

**MNIST 손글씨 숫자**

- 28×28 grayscale → **784** pixel feature (0–255)
- train 60K / test 10K, label 0–9 (10 class)
- 구조: 784 → **256**(L1) → **128**(L2) → **10**(output)

**파라미터 수 = 235,146**

- W₁: (784+1)×256 = 200,960
- W₂: (256+1)×128 = 32,896
- B: (128+1)×10 = 1,290
- 합계 = **235,146** (+1은 intercept = *bias*)

##### 출력층: softmax와 cross-entropy

$$
Z_m=\beta_{m0}+\sum_{\ell=1}^{K_2}\beta_{m\ell}A^{(2)}_\ell,\qquad f_m(X)=\Pr(Y=m\mid X)=\frac{e^{Z_m}}{\sum_{\ell=0}^{9}e^{Z_\ell}}
$$

$$
\text{minimize}\quad -\sum_{i=1}^{n}\sum_{m=0}^{9} y_{im}\log f_m(x_i)\qquad(\text{negative multinomial log-likelihood = cross-entropy})
$$

$y_{im}=1$ if 관측 i의 정답이 m (one-hot encoding), 아니면 0. 10개의 확률이 합 1이 되도록 하는 것이 softmax.

**📝 내 노트 (slide 7 뒤)**

결국 하는 일은 **loss function을 minimize**하는 것.

| Method (MNIST) | Test error |
| --- | --- |
| Neural Network + Ridge Regularization | 2.3% |
| Neural Network + Dropout Regularization | 1.8% |
| Multinomial Logistic Regression | 7.2% |
| Linear Discriminant Analysis | 12.7% |

- 파라미터가 너무 많아 **regularization이 필수**. 매우 overworked된 문제라 최고 기록은 <0.5%, 사람 에러율 ≈ 0.2% (10K 중 20개).

**📝 내 노트 (slide 8 뒤)**

파라미터 개수가 빠르게 증가하니까 계산상의 편의나 조건 때문에 ridge로만 풀기 어려울 때가 있음 → dropout이나 noise를 넣어 트레이닝. 결과적으로 이것 또한 ridge와 무관하지 않다. 모델을 더 deep하게 쌓아서 사람의 능력(에러율)보다 좋아지게 된다.

**🎓 교수님 강조 — 녹음① 07:06–09:16**

MNIST도 결국 출력 확률에 cross-entropy(또는 squared loss)를 걸고 **loss function을 minimize하는 W, β를 찾을 뿐** — “복잡해진 건 좀 복잡해졌지만 새로운 건 없다.” 파라미터가 빠르게 늘어나니 ridge·dropout 같은 정규화가 핵심 관심사이고, 그렇게 하면 1.8%로 사람의 에러에 근접한다. 분류 성능이 사람보다 좋아지는 순간 그 일을 하는 사람이 필요 없어진다 — 지금 우리가 목도하는 시점.

#### 10.3 CNN (Convolutional Neural Network) (slides 9–15)

📑 핸드아웃 slides 9–15

이미지 분류의 대표 architecture. CIFAR100 예: 32×32 컬러 이미지 → 각 이미지는 **32×32×3** 배열(*feature map*, 3 = R·G·B channel), 100 class, train 50K / test 10K.

- CNN은 이미지를 **계층적으로** 만든다: edge·shape → 더 복잡한 모양 → 목표 객체. 이를 **convolution layer**와 **pooling layer**로 구현.

##### Convolution filter (slide 11)

$$
\text{Input}=\begin{bmatrix}a&b&c\\ d&e&f\\ g&h&i\\ j&k&l\end{bmatrix},\quad \text{Filter}=\begin{bmatrix}\alpha&\beta\\ \gamma&\delta\end{bmatrix}\ \Rightarrow\ \text{Convolved}=\begin{bmatrix}a\alpha+b\beta+d\gamma+e\delta & b\alpha+c\beta+e\gamma+f\delta\\ d\alpha+e\beta+g\gamma+h\delta & e\alpha+f\beta+h\gamma+i\delta\\ g\alpha+h\beta+j\gamma+k\delta & h\alpha+i\beta+k\gamma+l\delta\end{bmatrix}
$$

필터를 이미지 위에서 미끄러뜨리며 **내적(dot product)**을 계산 → 부분 이미지가 필터와 비슷하면 점수가 높다. 4×3 입력 + 2×2 필터(stride 1) → 3×2 출력.

- 필터 자체가 작은 이미지(모양·edge)이며, **필터의 가중치는 학습된다** (slide 11–12).
- 예: 호랑이 사진에 세로줄/가로줄을 강조하는 두 필터 → 결과가 새로운 feature map. 컬러 이미지는 channel마다 필터가 있고 내적들을 합산.
- 출력 크기(stride s, 패딩 없음): $\frac{n-f}{s}+1$. 필터를 몇 칸씩 옮길지(stride)는 hyperparameter.

**📝 내 노트 (slide 11 뒤)**

그림 가운데 수평성분, 수직성분을 잘 잡거나 갑작스럽게(edge) 변하는 걸 잘 잡는 필터가 있음. 내적 형태를 쭉 움직이면서. Filter를 몇 칸씩 옮겨 나갈 것이냐 같은 hyperparameter tuning. 필터를 통과하면 원래 호랑이 사진이 호랑이 윤곽만 남는 식으로 특정 필터에 의해 highlight된다.

##### Max pooling (slide 13)
🧮 2×2 max pooling 데모

겹치지 않는 2×2 블록마다 **최댓값**만 남김 → 차원이 1/4(가로·세로 각 1/2)로 줄고, 위치가 조금 바뀌어도 결과가 같다(**locational invariance**).

**📝 내 노트 (slide 11, 14 뒤)**

2×2로 자르면 그 안의 값들 중 최댓값만 남겨라. max pooling을 하면 사진 중간에 몇 개 숫자를 바꾸더라도 max pooling 숫자는 안 바뀐다 → 이미지가 뭉그러져도 **invariance property**를 잡음. pooling은 사이즈를 작게 만들고, 작게 만든 걸 일렬로 쭉 놓고(flatten) 나중에 그걸 설명변수로 쓰는 게 CNN. convolution과 pooling은 **좋은 변수를 만드는 기전**이라고 생각하면 된다. 단, 사진을 볼 때 반드시 인접한 지역의 정보만 keep해야 좋은 변수가 나오는 건 아님 → **vision transformer** 같은 것.

##### CNN architecture (slide 14)

- convolve + pool 층을 여러 번 반복 → 마지막에 **flatten** → dense layer → softmax.
- 필터는 보통 작다(channel당 3×3). 각 필터가 convolution layer에서 **새로운 channel**을 만든다.
- pooling으로 크기가 줄어드는 만큼 필터/채널 수는 늘린다. 층 수는 매우 클 수 있다(`resnet50`: imagenet 1000-class, 50 layers).
- **Pretrained network**(slide 15): imagenet으로 학습된 resnet50으로 새로운 사진 분류 (flamingo 0.83 등) — 전이학습.

**🎓 교수님 강조 — 녹음① 11:30–20:35 (18:44~)**

“CNN은 기억해야 될 게 간단합니다. 컨볼루션하고 풀링, 그 두 가지를 조합해서…”

- convolution·pooling은 마지막 선형/로지스틱 모형에 넣을 **좋은 설명변수를 만드는 작업**. 필터 크기, 필터를 몇 칸씩 옮길지(stride)는 hyperparameter.
- 수평선·수직선 필터를 사람이 넣는 게 아니라, **필터 값 자체를 파라미터로 두고** 분류를 가장 잘하게 하는 필터를 추정한다.
- 교재의 max pooling 예제(3, 5, 2, 4)는 “좋은 예제는 아니다” — 핵심은 큰 사진에서 숫자 몇 개가 바뀌어도 결과가 안 바뀌는 **invariance** (찌그러져도 호랑이는 호랑이).
- Data augmentation: 뒤집고 회전하고 noise를 넣어도 호랑이 → 데이터가 늘어나는 효과. 하지만 **tabular(엑셀) 데이터에서 성별 코딩에 1을 더하는 식은 안 된다** — 이미지가 독특한 modality인 것.
- convolution·pooling은 **인접 지역 정보만** 결합한다는 한계 → **Vision Transformer**가 강력한 경쟁자. 이미지에서는 CNN과 ViT가 현재 양대 architecture.

#### 10.4 문서 분류와 RNN (slides 16–24)

📑 핸드아웃 slides 16–24

##### Bag-of-words (slides 16–18)

- IMDB 영화 리뷰 감성(positive/negative) 분류: train·test 각 25,000개, 균형.
- 사전에서 가장 빈번한 **10K 단어** → 각 문서를 길이 p=10K의 **binary vector**로 (등장하면 1) → n×p **sparse** 행렬 X. unigram 대신 bigram, m-gram도 가능.
- 결과: **lasso logistic regression(glmnet)**이 2-hidden-layer 신경망만큼 잘함(정확도 ≈ 0.88). glmnet은 X의 sparsity를 활용해 매우 효율적.

##### Recurrent Neural Network (slides 19–21)

데이터가 **순서(sequence)**를 가질 때: 문서(단어 순서), 시계열(날씨·금융), 음성·음악, 손글씨(의사 노트). 입력은 벡터의 시퀀스 $X=\{X_1,\dots,X_L\}$, 출력 Y는 하나(감성)일 수도, 시퀀스(번역)일 수도.

$$
A_{\ell k}=g\Big(w_{k0}+\sum_{j=1}^{p}w_{kj}X_{\ell j}+\sum_{s=1}^{K}u_{ks}A_{\ell-1,s}\Big),\qquad O_\ell=\beta_0+\sum_{k=1}^{K}\beta_kA_{\ell k}
$$

$$
\text{(마지막 출력만 쓸 때)}\quad \text{minimize}\ \sum_{i=1}^{n}(y_i-o_{iL})^2
$$

hidden $A_\ell$은 현재 입력 $X_\ell$과 직전 상태 $A_{\ell-1}$을 받는다. **같은 가중치 W, U, B를 모든 단계에서 공유** → "recurrent". $A_\ell$은 원소가 처리될수록 갱신되는 "과거의 기억".

**📝 내 노트 (slide 20 뒤)**

리뷰가 긍정평가냐 부정평가냐. 들어가는 X₁, X₂, X₃는 리뷰 문장을 적당한 size로 chopping한 것. 설명변수에 W를 곱해서 non-linear transformation한 게 A — **latent**, 단어 밑에 숨겨져 있는 감성 상태. 이전 A가 다음 node에 영향을 준다 → 인자분석에 시계열을 본 것과 비슷. 앞에 것 다 버리고 결국 좋은 설명변수를 뽑아내면 **Y와 A 사이에 linear regression을 fitting**하는 것. Layer를 많이 쌓으면 **기울기 소실**. (직전 효과만 강하게 남음) → Structure를 집어넣은 게 **transformer**. / RNN은 언어 모델.

##### 단어 임베딩과 결과 (slides 22–24)

- 문서를 L=500 단어로 자르거나 채움(truncate/pad). 각 단어를 one-hot(길이 10K) 벡터로 하면 극도로 sparse → **word embedding** 행렬 $\mathbf E$ (m×10K, m ≪ 10K, 보통 수백)로 저차원 실수 벡터로 변환. 대규모 말뭉치로 사전학습: `word2vec`, `GloVe` (주성분분석과 비슷한 방법).
- 결과: 단순 RNN **76%**(실망) → **LSTM**(long and short term memory) **87%** → 그래도 glmnet **88%**보다 약간 낮음. 2020년 최고 기록 ≈ 95%.

**🎓 교수님 강조 — 녹음① 20:35–27:13 (18:54~)**

RNN의 A는 단어 자체가 아니라 **단어 밑에 숨어 있는 감성 상태** 같은 것 — 인자분석에 시계열을 얹은 것과 비슷. 결국 앞단을 다 지우면 마지막에 O와 Y 사이의 선형회귀: “모델이 조금 더 복잡해졌지만 본질은 같다.”

“RNN은 현재 시점에서는 많이 죽어 있는 상태입니다.”

언어는 바로 직전 단어만이 아니라 **멀리 떨어진 단어**에도 의존 → 모든 쌍의 관계를 보는 **attention** → **transformer**. RNN은 병렬처리가 안 되어 느리고, 층이 쌓이면 기울기 소실로 업데이트가 잘 안 된다. 언어·음성 모델은 이제 transformer가 압도적.

#### 10.5 시계열 예측: RNN vs AR (slides 25–32)

📑 핸드아웃 slides 25–32

- NYSE 데이터(1962-12-03 ~ 1986-12-31, 6,051 거래일): `log trading volume`($v_t$), `Dow Jones return`($r_t$), `log volatility`($z_t$). 목표: 내일의 $v_t$ 예측.
- **Autocorrelation**: lag ℓ만큼 떨어진 쌍 $(v_t, v_{t-\ell})$의 상관 → 과거값이 미래 예측에 도움. 반응변수 $v_t$가 동시에 feature $v_{t-\ell}$이기도 한 특이한 문제.
- 시리즈가 하나뿐 → 길이 L(**lag**)의 짧은 mini-series를 많이 추출: $X_1=(v_{t-L},r_{t-L},z_{t-L})^\top,\dots,X_L=(v_{t-1},r_{t-1},z_{t-1})^\top,\ Y=v_t$. L=5 → 6,046 쌍 (train 4,281 / test 1,770), hidden 12 units.
- **AR(L)**: $\hat v_t=\hat\beta_0+\hat\beta_1v_{t-1}+\dots+\hat\beta_Lv_{t-L}$ (OLS). 세 시리즈 lag를 모두 넣으면 3L+1 열.

| Model (NYSE test) | R² | 비고 |
| --- | --- | --- |
| Straw man (어제 값을 그대로) | 0.18 |  |
| AR(5) | 0.41 | 16 parameters |
| RNN | 0.42 | 205 parameters |
| AR(5)를 신경망으로 적합 | 0.42 |  |
| 모든 모형 + `day_of_week` | 0.46 |  |

→ RNN은 AR과 구조적으로 비슷하고, 성능도 거의 같다. 시퀀스를 1차원 이미지로 보고 CNN을 쓰거나, 은닉층 추가, `seq2seq`(번역) 같은 변형도 있다 (slide 32).

**🗓️ 수업 메모**

교수님: “타임 시리즈는 특별히 더 얘기 안 하고 넘어가도록 하겠습니다.” (녹음① 27:13) — 10.5는 핸드아웃의 결과(AR(5) ≈ RNN)와 lag·autocorrelation 개념 정도만 확인해 두면 충분.

#### 10.6 언제 딥러닝을 써야 하나? (slide 33)

📑 핸드아웃 slide 33

- CNN: 이미지 분류·모델링에서 대성공, 의료 진단(디지털 mammography, 안과, MRI, X-ray)으로 확산. RNN: 음성, 번역, 예측.
- 큰 성공은 **signal-to-noise ratio(SNR)가 높을 때** (이미지 인식, 번역) — 데이터가 크고 overfitting이 큰 문제가 아님.
- 잡음이 많은 데이터는 **단순한 모형이 더 나은 경우가 많다**: NYSE의 AR(5), IMDB의 glmnet.
- **Occam's razor**: 비슷하게 잘 되면 단순한 모형을 선호 — **더 해석 가능**!

**📝 내 노트 (slide 33 뒤) — 교수님 이야기**

언제 작동을 더 잘하는지는 경험을 쌓아야 한다. 현재 랭귀지 모델은 트랜스포머가 압도적. signal-to-noise ratio가 클 때 들어간다. 이미지 같은 것들은 모델 복잡하게 하고 샘플 엄청 키우면 되지만, **tabular 데이터**는 아직까지도 연구할 게 많이 남아 있음 — 의료보건에서 일하는 사람들은 대체로 **엑셀 파일**(tabular)을 가지고 일한다. **"Tabular data에서 딥러닝은 왜 지는가?"** 2025년 초 독일 그룹에서 tabular foundation 모델(**TabPFN**)이 나왔지만, 이후 꽤 많은 그룹이 검토했는데 주장만큼 좋지는 않았다.

**🎓 교수님 강조 — 녹음① 29:00–32:54 (19:02~)**

이미지처럼 **누가 봐도 호랑이**인 문제(SNR 높음)는 모델을 키우고 샘플을 늘리면 끝 — “거기는 여러분도 할 게 별로 없습니다.” 반면 엑셀 데이터로 “여성이고 흡연자면 3년 내 사망 확률은?” 같은 문제는 불확실성이 커서 딥러닝에 여전히 한계가 있고, **불확실성 평가**가 많이 필요하다.

- 2022–2024년 NeurIPS·ICML에 “왜 딥러닝이 boosting, random forest, lasso 같은 전통적 모형에 패배하는가” 류의 논문이 많이 나왔다.
- 2025년 독일 그룹의 tabular foundation model(**TabPFN**) — “너희 다 죽었어” 수준으로 주장했지만, 여러 그룹이 검토해 보니 **주장만큼 좋지는 않다**. 교수님 연구실도 쓰고 있는데 “예전보다는 괜찮지만 압도적인지는 아직 모르겠다.”

“딥러닝이 무조건 들어온다고 해서 항상 이길 수 있는 상태는 아니다. 문맥에 맞게 지금까지 검토해 왔던 모델들을 잘 꺼내서 쓰는 게 좋겠다.”

#### 10.7 신경망 적합: 경사하강법과 역전파 (slides 34–37)

📑 핸드아웃 slides 34–37

$$
\underset{\{w_k\}_1^K,\ \beta}{\text{minimize}}\ \frac12\sum_{i=1}^{n}\big(y_i-f(x_i)\big)^2,\qquad f(x_i)=\beta_0+\sum_{k=1}^K\beta_k\, g\Big(w_{k0}+\sum_{j=1}^p w_{kj}x_{ij}\Big)
$$

목적함수가 **non-convex** → 어려운 문제지만 효과적인 알고리즘이 발전해 왔다.

##### 경사하강법 (Gradient descent)

1. 모든 파라미터에 대한 초기값 $\theta^0$에서 시작, $t=0$.
2. 목적함수 $R(\theta)$가 더 이상 줄지 않을 때까지 반복: $R(\theta^{t+1})\lt R(\theta^t)$가 되도록 작은 변화 $\delta$를 찾아 $\theta^{t+1}=\theta^t+\delta$.

$$
\nabla R(\theta^t)=\frac{\partial R(\theta)}{\partial\theta}\Big|_{\theta=\theta^t},\qquad \theta^{t+1}\leftarrow\theta^t-\rho\,\nabla R(\theta^t)
$$

gradient는 오르막 방향 → 반대로 이동. $\rho$ = **learning rate** (작게, 예: 0.001).

**📝 내 노트 (slides 35–36 뒤)**

**어느 초기치에서 시작하느냐에 따라 수렴하는 곳이 다름**(global vs local minimum) → 초기치가 중요. Gradient 방향 = 가장 빠르게 감소하는 방향. 방향은 아는데 얼마나 갈지 모름 → learning rate ρ로 놓는다. 계산하기 싫으면 매우 작은 값으로 넣고 돌리면 되고, 바꿔가면서 할 수도 있음. 어떤 optimizer를 쓰냐에 따라 달라짐.

🎛️ 경사하강법 데모 — 시작점과 learning rate를 바꿔 보세요

시작점 θ⁰ **0.30**
learning rate ρ **0.300**

시작점이 봉우리(θ ≈ 0.05)보다 왼쪽이면 **local minimum**(θ = −0.6)에 갇히고, 오른쪽이면 **global minimum**(θ = 1)에 도달합니다. ρ가 너무 작으면(0.05) 20걸음으로도 도착하지 못하고, 너무 크면(1.3 이상) 최솟값 양옆을 왔다 갔다 **진동**하거나 큰 걸음 때문에 **다른 골짜기로 튀어 넘어갑니다** (예: θ⁰ = 1.4, ρ = 1.3 → local minimum으로!). 그래서 적당히 작은 ρ로 천천히(slow learning).

##### Backpropagation (slide 37)

$R(\theta)=\sum_{i=1}^n R_i(\theta)$는 합 → gradient도 각 관측의 gradient의 합. $z_{ik}=w_{k0}+\sum_{j}w_{kj}x_{ij}$라 두고 **chain rule**을 적용:

$$
\frac{\partial R_i(\theta)}{\partial\beta_k}=\frac{\partial R_i}{\partial f_\theta(x_i)}\cdot\frac{\partial f_\theta(x_i)}{\partial\beta_k}=-\big(y_i-f_\theta(x_i)\big)\cdot g(z_{ik})
$$

$$
\frac{\partial R_i(\theta)}{\partial w_{kj}}=\frac{\partial R_i}{\partial f_\theta(x_i)}\cdot\frac{\partial f_\theta(x_i)}{\partial g(z_{ik})}\cdot\frac{\partial g(z_{ik})}{\partial z_{ik}}\cdot\frac{\partial z_{ik}}{\partial w_{kj}}=-\big(y_i-f_\theta(x_i)\big)\cdot\beta_k\cdot g'(z_{ik})\cdot x_{ij}
$$

잔차 $(y_i-f)$가 출력층에서 입력층 쪽으로 "역으로 전파"되며 각 가중치의 기울기를 만든다.

**📝 내 노트 (slide 37 뒤)**

Layer를 계속 누적하면서 쌓아올리는 형태라 chain rule을 써야 함. 층의 개수만큼 (미분값을) 곱하는데, 이 값들이 함수의 특성상 절대 클 수 없음 → **기울기 소실(vanishing gradient)** 문제 → **skip connection** 등 여러 기법이 들어감. 문헌 읽을 때 너무 기술적인 것에 치우칠 필요는 없다 — **큰 그림**을 그릴 줄 알면 전체 프로세스를 돌리는 데 문제 없다.

**🎓 교수님 강조 — 녹음① 32:54–37:15 (19:06~)**

- 목적함수가 non-convex → **초기치에 따라 수렴하는 곳이 달라진다**. 다만 초기치 연구가 많이 되어 있어 “옵티마이저가 제공하는 초기치를 쓰면 되니 큰 이슈는 없다.”
- gradient는 방향만 알려 준다 — 얼마나 갈지는 모르니 **learning rate를 tuning parameter**로 둔다. 계산하기 싫으면 작은 값, 위치에 따라 adaptive하게 바꾸는 방법(옵티마이저마다 다름)도 있다.
- 층이 수백 개면 chain rule로 미분값을 층 수만큼 곱한다. 예: 시그모이드의 미분은 1보다 작으므로 70번쯤 곱하면 거의 0 → **기울기 소실** → skip connection 등.

“너무 기술적인 거에 치우칠 필요는 없다. loss function, regularization, 그걸 minimize하는 optimization — 큰 그림을 그릴 줄만 알면 전체 프로세스를 이해하는 데 문제없습니다.”

#### 10.8 Tricks of the trade: 정규화 요령 (slides 38–41)

📑 핸드아웃 slides 38–41

**Slow learning + Early stopping**

경사하강은 느리고 작은 ρ는 더 느리게 만든다. 검증 오차가 나빠지기 전에 멈추면(**early stopping**) 그 자체가 regularization — **ridge와 비슷한 효과**.

**SGD (stochastic gradient descent)**

매 단계 전체 데이터 대신 무작위 **minibatch**로 gradient 계산. MNIST: n=60K, minibatch 128. **Epoch** = n개를 한 번 다 처리하는 minibatch 업데이트 수 = 60K/128 ≈ **469**.

**Dropout**

SGD 업데이트마다 unit을 확률 φ로 제거하고, 남은 unit의 가중치는 $1/(1-\phi)$배 키워 보정. 선형회귀에서는 **ridge와 동등**함을 보일 수 있음. 랜덤 포레스트에서 변수를 무작위로 빼는 것과 비슷.

**Data augmentation**

각 $(x_i,y_i)$를 여러 번 복사하고 $x_i$에만 작은 Gaussian noise 추가(**$y_i$는 그대로!**) → 작은 섭동에 robust, OLS에서는 **ridge와 동등**. 이미지는 회전·확대·이동 등을 SGD 중 즉석(on the fly)으로 — 라벨(tiger)은 불변.

**📝 내 노트 (slides 34, 38 뒤)**

beta 대신 weight vector를 하는 게 부가되었을 뿐, ridge penalty나 다른 형태의 drop out이 **계산의 특성에 맞춰** 들어오기 시작함. 몇 번 돌리다가 멈추는 경우가 많다 = early stopping → ridge regression과 같은 효과. 결과적으로는 slow learning. 데이터를 100등분한 다음 조각을 minibatch로 만들고 전체를 한 바퀴 돌리면 epoch. beta를 약간 왼쪽(0 쪽)으로 옮겨서, 약간 꾸겨서 주는 게 ridge regression과 같음.

**⚠️ 헷갈리는 점**

Augmentation에서 noise는 **입력 x에만** 넣는다 (y를 바꾸면 안 됨). Dropout에서 보정 계수는 $1/(1-\phi)$ (φ가 아니라 1−φ로 나눔).

**🎓 교수님 강조 — 녹음① 37:15–39:49 (19:10~)**

- **Early stopping**: 수렴 전에 몇 번 돌리다 멈추는 것 — “족보도 없는 방식처럼 보이지만 **ridge regression 효과랑 똑같습니다. 증명도 가능해요.**” (교수님 팁: GPT나 Claude에 “Early stopping이 왜 ridge regression의 효과를 가지게 되느냐”라고 물어보라고 하심)
- learning rate를 작게 해 조금씩 가는 **slow learning**도 regularization.
- 샘플이 10억 개면 매번 전체 gradient는 무리 → 100등분 한 조각 = **minibatch**, 전체를 한 바퀴 = **epoch**.
- 선형회귀에서 설명변수에 아주 작은 정규 noise를 더해 회귀하면 그 β는 **ridge의 β와 같다** → 이미지를 살짝 옮기거나 구기는 augmentation도 같은 원리.

“결과적으로 이 모든 것은, 계산 편의 때문에 선택되는 일부를 제외하면, loss function을 regularization하면서 문제를 풀고 있는 것에 불과합니다.”

#### 10.9 Double descent (slides 42–47)

📑 핸드아웃 slides 42–47

- 신경망은 hidden unit·layer가 **적은 것보다 많은 것이 나은** 경우가 많고, SGD로 **training error 0**까지 돌려도 test error가 좋은 경우가 많다 — 고전적 bias-variance trade-off는 어디로? (Belkin et al. 2018)
- 시뮬레이션: $y=\sin(x)+\varepsilon$, $x\sim U[-5,5]$, sd=0.3, **n=20**. 자유도 d의 natural spline 적합.
  - d ≤ 20: OLS → 평소의 bias-variance trade-off (d=20에서 정확히 보간, test error 폭증).
  - d > 20: 해가 유일하지 않음 → 잔차 0인 해 중 $\sum_j\hat\beta_j^2$가 최소인 **minimum-norm** 해 선택. d가 커질수록 $\sum\hat\beta_j^2$가 **감소** → 덜 구불구불한 해 → test error가 다시 감소 (**두 번째 하강**).
- 사실들: p ≫ n 선형모형을 작은 step의 SGD로 풀면 minimum-norm 해로 감; SGD의 경로(flow)는 ridge path와 비슷; SNR이 높으면(이미지 인식) zero-error 해도 대부분 signal이라 overfitting에 덜 취약.
- Software: TensorFlow(Google), PyTorch(Facebook) — 둘 다 Python. R에서는 `keras`, `torch` 패키지.

**📝 내 노트 (slide 47 뒤)**

R은 deep learning이 어려움. 사이즈 커지면 **파이썬**으로 가야 함. ISLR 파이썬 버전 보면 챕터(lab)들이 만들어져 있음.

**🎓 교수님 강조 — 녹음① 39:49–42:42 (19:13~)**

- Double descent는 학기 앞부분에서 다뤘던 내용 — U자가 한 번 나오고 뒤에서 한 번 더. 단순한 선형모형 시뮬레이션에서도 나타나고, 딥러닝·random forest·boosting에서도 나타난다.
- R은 small~moderate 크기용, 국가 데이터 같은 큰 데이터는 SAS, 머신러닝·딥러닝 규모면 **Python**. 교재의 Python판(**ISLP**) 해당 챕터 lab을 보며 연습하는 것을 “본인 공부를 위해 적극 추천”.
- 코드는 LLM에게 받아도 되는데, 최근 연구에 따르면 직접 고치는 것보다 **문제점을 정확히 지적하며 계속 프롬프팅**하는 쪽이 완성도가 높았다고.

CHAPTER 11 · HANDOUT Ch11_Survival.pdf (52 slides)

### Survival Analysis & Censored Data

생존 데이터와 censoring → S(t)와 hazard → Kaplan–Meier → log-rank test → 검정 3대장 → Cox PH 모형 → partial likelihood → 해석 → 정규화 Cox → C-index → 확장 주제

#### 11.1 생존분석이란? (slides 2–3)

📑 핸드아웃 slides 2–3

결과변수가 **"어떤 사건(event)이 일어날 때까지의 시간"**인 분석. 회귀처럼 보이지만, 연구 종료까지 사건이 안 일어난 사람(**censored**)이 있다는 결정적 차이가 있다.

- 예: 암 환자의 5년 연구에서 사망까지 시간, 재발까지 시간; 고객이 구독을 해지(*churn*)할 때까지 시간; 제품 수명.
- censored 환자를 버리면 안 된다 — "최소 5년은 살았다"는 사실 자체가 귀중한 정보.
- 통계학에서는 잘 연구된 주제지만, 머신러닝 커뮤니티에서는 상대적으로 덜 다뤄졌다.

**📝 내 노트 (slide 2–3 뒤) — 교수님 이야기**

**서바이벌은 의료보건에서 꼭 해야 함.** Outcome이 지금까지 본 것과 조금 다름 — 사망, 재발, 암 발생 뭐든 좋고, **그때까지의 시간**을 본다. **어디서부터 time zero인지 정하는 게 어려움**; 생각보다 분명해 보이는 outcome 정의, 사건 발생 시점 정의, 노출 정의 등 **정의 자체가 어려움** (이전보다 훨씬 더 중요). LLM이 검토해 주는 건 절반의 절반 정도밖에 안 됨.

주로 하려는 것은 **사망 시점이 어떤 factor 때문에 앞당겨지냐 늦춰지냐**. "5년 내 사망을 보겠다: 살아 있으면 0, 사망하면 1"로 코딩하면? 3년째에 연락이 끊기고 도망가면 문제. 중간에 도망가면 "이 사람이 살아 있던 표현은 **3+**" (3년은 살아 있었음) → **2차원 벡터로 표현**할 수밖에 없다.

이 모델은 기업 연구, 물건의 수명 연구에도 사용됨 — 예: 전구 수명 10만 시간을 어떻게 책정? 다 망가지는 데 1년 걸리면 곱하기 100을 하는 등 **가속화 수명 실험**(형광등에 강한 전압). 연구자가 관심 있는 것을 정하고 끝나는 시점을 보면 다 survival을 할 수 있다.

**🎓 교수님 강조 — 녹음① 42:42–48:39 (19:16~)**

“단일 모델 가운데 의료보건 영역에서 가장 중요한 게 뭐냐 — survival.” “의료보건 전공하는 사람이 서바이벌 모른다고 하면 진짜 치명적인 약점으로 작동해요. 큰일 납니다.”

- CS 쪽에서도 많이 들어와 DeepSurv 같은 모델, survival foundation model까지 나오지만 아직 자리를 잡지 못했고 성능이 왔다 갔다 한다 → **전통적인 내용을 탄탄히 공부**하고 새 도구를 이해하는 것이 어우러져야 하는 대표적 영역.
- 실제 연구에서 가장 어려운 것: **time zero를 어디로 잡을지**. 건강보험·심평원 데이터에서 “암이 발생했다/재발했다”를 어떻게 정의하나? outcome, time zero, 사건 시점, 노출 변수의 **정의 자체가 어렵다**. 정의만 되면 그다음 분석은 루틴.
- 나이를 연속형으로 볼지 5세·10세 단위로 끊을지, BMI를 연속으로 볼지 25·30 기준으로 코딩할지 — 이런 선택이 **연구자의 색깔**이고 이전보다 훨씬 중요. 가능한 조합이 1,000개라면 LLM이 검토해 주는 건 “절반의 절반도 안 되는” 수준.
- 결국 보려는 것: **어떤 factor 때문에 사건 시점이 앞당겨지느냐, 늦춰지느냐**.

#### 11.2 생존시간·중도절단 시간과 데이터 표현 (slides 4–7)

📑 핸드아웃 slides 4–7

T = 진짜 생존(사건) 시간 (failure/event time), C = 진짜 중도절단 시간 (censoring time: 환자가 연구에서 이탈하거나 연구가 끝나는 시점).

$$
Y=\min(T,C),\qquad \delta=\begin{cases}1 & \text{if } T\le C\ \ (\text{사건 관측})\\ 0 & \text{if } T\gt C\ \ (\text{censored})\end{cases}
$$

데이터는 n개의 쌍 $(y_1,\delta_1),\dots,(y_n,\delta_n)$ — 칠판: **(Y, δ)를 묶어서 n×2**. R에서는 `Surv(time, status)`, glmnet에서는 "time"과 "status"(1=failure, 0=censoring) 두 열의 행렬.

**🧑🏫 칠판 (19:44)**

$Y=\min(T,C)$, $\delta=1(T\le C)$ 를 동그라미로 묶고 아래에 "n × 2".

**Illustration (slide 6)**: 환자 1, 3은 사건 관측(●), 환자 2는 연구 종료 시점까지 생존(○, administrative censoring), 환자 4는 중도 이탈(○, loss to follow-up).

##### Censoring의 종류

- **Right censoring**: 사건이 "그 시점 이후"에 일어난다는 것만 앎 — 교재 대부분이 다루는 형태. 보통은 연구 종료에 의한 **administrative censoring**.
- **Left censoring**: 사건이 "그 시점 이전"에 이미 일어났다는 것만 앎.
- **Interval censoring**: 두 관찰 시점 사이 어딘가에서 일어났다는 것만 앎.

**📝 내 노트 (slide 3 뒤)**

예를 들면 담배(흡연 시작 시점 등): censoring이 왼쪽에 있을 수도, 오른쪽에 있을 수도, 양쪽에 있을 수도 있고 → interval censoring으로 바꿔야 함. 거의 모든 교재가 right censoring을 함. 보통 admin censoring.

##### 독립 중도절단 가정 (independent censoring) — slide 7

특징(feature)이 주어졌을 때 **사건 시간 T가 중도절단 시간 C와 독립**이어야 한다. 위반 예:

- 아주 아픈 환자들이 일찍 연구에서 빠지면 → 이유를 고려하지 않은 분석은 평균 생존시간을 **과대추정**.
- 아픈 남성이 아픈 여성보다 더 잘 빠지면 → 남성이 더 오래 사는 것처럼 **잘못** 보일 수 있다.

**📝 내 노트 (slide 6 뒤) — 교수님 강조**

몸이 안 좋은 사람들만 잠적했다면? 노란 점(사건) 부근이니까 censoring 처리하면 **다 틀리게 됨**. 많은 연구 문맥에 따라 **저 사람이 왜 도망갔을까를 아주 심각하게 고민**해야 함 — 왜냐하면 (그 사람의) 데이터가 없으니까. 가정: **센서링이 되는 순간 이후의 분포는, 그 시점에 센서링되지 않은 사람과 같은 분포를 따른다** — 현재 의료보건 쪽의 standard.

**🎓 교수님 강조 — 녹음① 48:39–56:01 (19:22~)**

- 회귀 문제이지만 outcome이 스칼라가 아니라 **벡터(2차원)**. 연구에는 항상 time horizon의 한계가 있다: 5년 추적 연구에서 3년째에 연락을 끊고 떠나면 “이 사람은 3년까지는 살았다”가 가장 정직한 표현 → **“3+”**. 관측된 시간 + 그게 사건인지 censoring인지 구별하는 지시변수.
- X와 Y를 동시에 조사하는 cross-sectional 연구에는 없는 문제 — 반복측정·종단연구의 drop-out, compliance 문제와 비슷.
- 이름은 원래 death analysis가 맞지만 부정적이라 survival. 제품 수명에도 쓴다: 수명 10년짜리 타이어를 10년 기다리지 않고 **가속 수명 실험**(사포 위에서 돌려 1개월에 망가지면 ×100), 형광등은 강한 전압으로(×20). 기업이 상장 후 망할 때까지의 시간도 — “관심 이벤트와 시작 시점을 정할 수 있으면 다 survival.”
- 현실은 censoring과 truncation의 조합이라 더 복잡. 청소년 흡연 시작 연구에서 찾아갔더니 이미 피우고 있다 → **left censoring**; 6개월 뒤 방문에서 발병 확인 → **interval censoring**(HIV 연구). 거의 모든 교재는 처음부터 끝까지 right censoring만 설명.

**🎓 교수님 강조 — 녹음② 00:00–04:14 (19:42~)**

연구 기간이 끝나서 더 쫓아가지 않는 **administrative(행정적) censoring**과 연락을 끊는 **자발적 censoring**은 다르다. 약이 몸에 안 받아 힘들어서 잠적한 사람들이라면 사실 곧 사건이 일어날 사람들이므로 “censoring 처리하고 분석하면 **다 틀립니다**.”

KM, log-rank, Cox는 모두 **non-informative censoring** 가정 위에 있다 — “censoring된 순간 이후의 분포는 그 시점에 censoring되지 않은 사람과 같다.” 교수님도 “너무 어색합니다. 싫습니다 — 그럴 수 있어요”라고 하셨지만, 도망간 사람은 데이터가 없어 확인이 어렵기 때문에 현재 의료보건의 **standard**는 이 가정이다 (대안 도구도 있음).
