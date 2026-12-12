<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 12차시 학습자료 (HTML 학습자료 변환본) (1/6)

> 원본: `machine_learning_for_health_science/20261125/20261125_학습자료.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 684개 · 객관식 16문항 · 플래시카드 40장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 녹음 전사 원문은 비공개로 분리했습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님).
> [다음 부분 ▶](study_guide_summary_part02.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
Machine Learning for Health Science · 2026년 11월 25일 수업

## SVM의 내적 구조 · 커널 트릭 · 딥러닝 · “규제는 결국 ridge”

교수님 강의 녹음(3개, 약 2시간 29분), 배포 슬라이드 5종, 수업 중 필기(122쪽)를 한 곳에 묶은 자습·시험대비 자료입니다. 슬라이드 캡처 옆에 해설·필기·교수님 말씀을 붙였고, 🎧 버튼을 누르면 그 설명이 나온 녹음 위치부터 재생됩니다.

녹음 1 · 18:34~ (66분) · 녹음 2 · 19:54~ (40분) · 녹음 3 · 20:42~ (42분)
· MMC 덱 11장 · ISLR Ch9 SVM 24장 · ISLR Ch10 Deep Learning 47장 · Dropout 덱 6장 · Input noise 덱 5장

🎙️ **교수님 말씀** — 녹음 자동 전사를 다듬은 인용. 🎧 누르면 그 위치 재생

📝 **내 필기** — 수업 중 노트(쪽수 표시) 정리

💡 **핵심 아이디어** / ✍️ 유도·칠판 예제

🎯 **시험 포인트** · 🧮 손계산 연습

Q **확인문제** — 클릭하면 답이 열림

🙈 **설명 가리기** — 슬라이드만 보고 스스로 설명해 보기

### 0. 사용법과 오늘 수업의 큰 그림

**📌 이렇게 공부하세요**

1. **1회독**: 슬라이드 + 해설을 읽고, 이해가 안 되는 곳은 🎧로 교수님 설명을 직접 들어보기. 각 절 끝의 ✅를 체크하면 상단 진도 막대가 올라갑니다(브라우저에 저장).
2. **2회독**: 상단 **🙈 설명 가리기 모드**를 켜고 슬라이드만 보며 소리 내어 설명 → 흐린 부분을 클릭해 확인.
3. **시험 직전**: Part 4의 요약 노트·서술형·계산 문제·객관식·플래시카드로 점검.

🎧 재생은 이 HTML 파일이 강의 폴더(“Quick Share” 폴더가 있는 곳)에 그대로 있을 때 작동합니다. 슬라이드 이미지는 클릭하면 크게 볼 수 있습니다.

**🧭 오늘 수업을 한 문장으로**

**“머신러닝 모형은 모양이 달라 보여도 결국 적절한 loss function + penalty를 최소화하는 문제이고, 그 penalty는 놀랍게도 자주 ridge로 돌아온다.”**

| 모형 / 기법 | Loss | Penalty (규제) | 위치 |
| --- | --- | --- | --- |
| Support vector classifier | hinge $\sum\max(0,1-y_if(x_i))$ | ridge $\lambda\sum\beta_j^2$ | 1-4 |
| 커널 SVM / 커널 로지스틱 | hinge / 음의 로그우도 | ridge (특징공간에서) | 1-3 |
| 신경망 (MNIST) | cross-entropy | ridge 또는 dropout | 2-3 |
| Dropout (선형회귀) | 제곱오차 | $\frac{q}{1-q}\beta^\top D\beta$ — 데이터 가중 ridge | 3-1 |
| 입력 잡음 / 증강 | 제곱오차 | $n\sigma^2\Vert \beta\Vert ^2$ — ridge | 3-2 |
| Early stopping · min-norm (double descent) | 제곱오차 | 암묵적 ridge | 2-9, 2-11 |

**🎙️ 수업 시작: 지난 시간 복습과 오늘의 출발점 [녹음1 0:00] [녹음1 4:11] [녹음1 4:40]**

> Vapnik은 **1과 −1로 코딩된 두 클래스**를 가장 잘 분리하는 hyperplane을 찾는 문제를 풀고자 했습니다. 보통 y는 0, 1로 코딩하지만 여기서는 ±1로 코딩하기 때문에 $y_if(x_i)$를 곱해서 0보다 크면 맞게 분류된 것으로 정의돼요.

> Support vector machine은 **최적화 관점에서 뷰티가 있는 방식**입니다 — 초기치에 의존하지 않는 안정적인 결과, 매우 빠른 해, 스케일러블한 알고리즘. 그리고 가장 중요한 특징 중 하나는 **커널과의 연결이 매우 자연스럽다**는 겁니다. 그걸 이해하기 위해 슬라이드가 좀 필요해요. (예전엔 칠판에 다 증명했는데, 이제는 제 노트를 사진 찍어 AI에 올리면 슬라이드가 나와서 서로 윈윈이죠.)

#### 0-1. 강의 흐름 (녹음 타임라인)

각 항목의 🎧 버튼을 누르면 그 시점부터 녹음이 재생됩니다. 오른쪽 링크는 해당 내용을 정리한 절입니다.

녹음 118:34 – 19:41

- [녹음1 0:00] 지난 시간 복습: ±1 코딩, maximal margin classifier, 비분리 데이터와 budget C → 1-1
- [녹음1 4:11] SVM의 “뷰티”, 커널과의 연결 — 교수님 덱 시작 → 1-2
- [녹음1 5:08] MMC 덱: primal → Lagrangian(“평생 써먹을 테크닉”) → min·max 순서 바꾸기 → dual, $p^*=d^*$ → 1-2
- [녹음1 17:39] $w=\sum\alpha_iy_ix_i$ “중요한 결과” → 해가 내적에만 의존 → 1-2
- [녹음1 20:44] 커널 등장: φ로 고차원 보내기, 커널 = 고차원에서의 내적 → 1-3
- [녹음1 29:03] radial 커널이 기본값 · [녹음1 30:12] 칠판: p = 2, d = 2 다항 커널 = 6차원 φ의 내적 → 1-3
- [녹음1 33:50] radial = 무한 차원 · [녹음1 37:23] 소프트웨어는 커널만 묻는다, 튜닝 모수의 중요성 → 1-3
- [녹음1 40:56] “커널 트릭, 대단하지 않나요?” · [녹음1 41:32] multimodality, 텐서, 의료 빅데이터 → 1-3
- [녹음1 51:21] “inner product면 커널 트릭 — 외워 주세요” · Ch9 슬라이드 15–19 → 1-3
- [녹음1 53:59] SVM이 뒷방으로 간 이유, 망치 비유 · [녹음1 55:52] 다중클래스 OVA/OVO → 1-4
- [녹음1 58:29] SVM = hinge loss + ridge, “머신러닝은 loss function 프레임워크” → 1-4
- [녹음1 1:02:07] 커널 로지스틱, n×n 역행렬과 GPU의 한계 · [녹음1 1:05:35] 휴식 → 1-4

녹음 219:54 – 20:35

- [녹음2 0:00] 딥러닝 = 머신러닝의 작은 부분집합, 80년대 신경망 붐, AI 학회 이야기 → 2-1
- [녹음2 4:00] 딥러닝의 겨울과 Hinton, boosting·random forest의 시대, local minimum 문제 → 2-1
- [녹음2 7:25] 2010년대 부활(컴퓨팅 + 데이터), 세 거장, Hinton vs LeCun → 2-1
- [녹음2 14:17] 단층 신경망 = 설명변수를 만드는 회귀모형, ECG 예 · [녹음2 19:32] “설명변수 잘 만드는 친구”, g가 선형이면 선형회귀 → 2-2
- [녹음2 23:38] 남은 일은 loss 최소화 — 원리는 그대로 · [녹음2 26:20] sigmoid의 기울기 소실 vs ReLU → 2-2
- [녹음2 27:51] MNIST: 28×28 그림, 긴 벡터로 펴는 옛 방식의 한계 → 2-3
- [녹음2 31:36] 깊게 쌓고 Adam으로 최적화, 모수 235,146개 vs 표본 6만 → ridge → 2-3
- [녹음2 35:36] softmax = multinomial regression, 2.3% vs 7%, 해석의 어려움 → 2-3
- [녹음2 38:29] dropout = 동전 던지기, ridge와 수학적으로 비슷(Part 3 예고) · [녹음2 39:56] 휴식 → 2-3, 3-1

녹음 320:42 – 21:24

- [녹음3 0:00] Dropout 덱: 랜덤 마스크 $M_{ij}$, $1/(1-q)$는 기댓값 맞추기 · [녹음3 2:25] “새 규제의 본질 = 대응하는 loss function” → 3-1
- [녹음3 3:23] 넣었다 빼기 → 교차항 기댓값 0 → ridge penalty, “동전 던지고 회귀 ≈ ridge 회귀” → 3-1
- [녹음3 5:52] Input noise·augmentation도 ridge · [녹음3 7:17] “딥러닝류는 거의 다 ridge 스타일” → 3-2
- [녹음3 7:45] 완전히 같지는 않다(유한 표본) · “regularization = 가장 중요한 키워드” → 3-3
- [녹음3 8:42] CNN과 경쟁자 ViT/Transformer, 행렬곱과 GPU → 2-4
- [녹음3 14:02] Convolution = 필터(“빨간 필터”) · [녹음3 17:31] max pooling과 위치 불변성 · [녹음3 19:57] 필터도 모수 → 2-4
- [녹음3 22:46] 문서 분류: 감성분석, bag-of-words, unigram vs bigram, lasso · [녹음3 28:23] “크고 헤비한 모델 주의” → 2-5
- [녹음3 29:32] 언제 딥러닝? signal-to-noise ratio, tabular 의료 데이터의 한계 → 2-8
- [녹음3 32:03] RNN(지금은 Transformer로 대체), Box–Jenkins vs state-space, W·U 학습 → 2-6
- [녹음3 38:40] 통합적 시각으로 마무리 · [녹음3 39:10] 남은 일정: 질문 → survival·multiple testing → 프로젝트 발표 → 기말고사 → Part 4

### Part 1. Support Vector Machine — “해(solution)가 내적에만 의존한다”

[그림: Ch9 SVM · 슬라이드 1 Ch9 표지: Support Vector Machines]

수업은 지난 시간 내용(초평면 → maximal margin classifier → support vector classifier)을 짧게 복습하고, 교수님 덱 **“Why the Maximum Margin Classifier Needs Only Inner Products”**로 쌍대(dual) 문제를 유도한 뒤, 그 결과를 이용해 **커널**로 넘어갔습니다.

Part 1의 흐름: 1-1 복습(Ch9 1–13) → 1-2 교수님 덱으로 dual 유도 → 1-3 커널(Ch9 14–19) → 1-4 실제 데이터·다중클래스·hinge loss(Ch9 20–24).

#### 1-1. 복습: 초평면 → Maximal Margin Classifier → Support Vector Classifier (Ch9 슬라이드 1–13)

**🎙️ 교수님 복습 요약 [녹음1 0:00] [녹음1 1:00] [녹음1 2:54]**

- Vapnik(SVM을 만든 사람)이 풀고자 한 문제: **+1 / −1로 코딩된 두 클래스를 가장 잘 분리하는 hyperplane** 찾기. $y$를 0/1이 아니라 ±1로 코딩하므로 “올바르게 분류됨” ⟺ $y_i f(x_i) > 0$.
- MMC: $\sum_j\beta_j^2=1$로 정규화하면 $y_i(\beta_0+\beta^\top x_i)$가 **점과 초평면 사이의 거리**가 되고, 그 최솟값 M(margin)을 최대화한다. 초평면은 양변에 10을 곱하든 100을 곱하든 같은 초평면이라 이런 정규화를 자유롭게 고를 수 있다.
- 제약이 1차·2차식으로 주어진 최적화 문제는 지금 컴퓨터로 아주 쉽게 푼다.
- 문제는 **완벽히 분리 불가능한 경우가 많고**, 분리 가능하더라도 점 하나 때문에 초평면이 크게 흔들릴 수 있다는 것 → 몇 개 틀리는 것을 허락하는 **예산(budget) C**를 두고 그 안에서 최선의 초평면을 찾는다(soft margin).

[그림: Ch9 SVM · 슬라이드 2 SVM의 출발점: 분리하는 평면을 직접 찾는다]

##### SVM의 기본 아이디어

두 클래스 분류를 “확률 모형” 없이 **직접** 다룬다: 특징 공간에서 두 클래스를 나누는 평면을 찾는다. 못 찾으면 두 가지로 창의적으로 우회:

1. “분리한다”의 의미를 **완화** (soft margin → SVC)
2. 특징 공간을 **확장**해서 분리가 가능하게 (feature expansion → kernel)

[그림: Ch9 SVM · 슬라이드 3 초평면의 정의와 법선벡터]

##### Hyperplane

- p차원에서 hyperplane = 차원이 **p−1**인 평평한 affine 부분공간. p = 2면 직선.
- 식: $\beta_0+\beta_1X_1+\cdots+\beta_pX_p=0$. $\beta_0=0$이면 원점을 지남.
- $\beta=(\beta_1,\dots,\beta_p)$는 **법선벡터(normal vector)** — 초평면에 수직인 방향.

[그림: Ch9 SVM · 슬라이드 4 2차원 예: f(X)의 값 = 부호 있는 거리(‖β‖=1일 때)]

##### 2차원에서 보기

$\beta=(0.8,0.6)$이면 $\|\beta\|=1$. 이때 $f(X)=\beta_1X_1+\beta_2X_2-6$의 값(예: 1.6, −4)은 점에서 초평면까지의 **부호 있는 거리**입니다. 그래서 $\sum\beta_j^2=1$로 정규화하면 $y_if(x_i)$가 곧 거리가 됩니다.

[그림: Ch9 SVM · 슬라이드 5 분리 초평면: Y·f(X) > 0]

##### Separating hyperplane

- $f(X)>0$인 쪽과 $f(X)<0$인 쪽으로 공간이 나뉜다.
- 파랑 $Y_i=+1$, 보라 $Y_i=-1$로 코딩하면 모든 i에 대해 $Y_i\cdot f(X_i)>0$일 때 $f(X)=0$이 **분리 초평면**.
- 분리 초평면은 보통 무수히 많다(왼쪽 그림) → 그중 “가장 좋은” 것을 고르는 기준이 필요.

[그림: Ch9 SVM · 슬라이드 6 Maximal Margin Classifier: 가장 넓은 여백]

##### Maximal Margin Classifier (MMC)

모든 분리 초평면 중 두 클래스 사이의 **gap(margin)이 가장 큰** 것.

$$
\begin{gathered}\max_{\beta_0,\dots,\beta_p} M\quad\text{s.t.}\quad \sum_{j=1}^p\beta_j^2=1,\\ y_i(\beta_0+\beta_1x_{i1}+\cdots+\beta_px_{ip})\ge M\ \ \forall i\end{gathered}
$$

교과서(ISLR)는 $\|\beta\|=1$로 놓고 margin을 M으로 최대화. 교수님 덱(1-2절)은 반대로 **margin을 1로 고정**하고 $\|\mathbf{w}\|$를 최소화 — 두 방식 모두 같은 문제. “책마다 저자마다 선호가 달라서 양쪽 다 보는 것이 좋다” [녹음1 7:09]

[그림: Ch9 SVM · 슬라이드 7 분리 불가능한 데이터]

##### Non-separable data

선형 경계로 분리할 수 없는 경우가 **보통**이다 (예외: $N<p$, 즉 변수가 관측치보다 많으면 거의 항상 분리 가능). → MMC는 해가 없음.

[그림: Ch9 SVM · 슬라이드 8 분리는 되지만 noisy → soft margin]

##### Noisy data

분리 가능해도 점 하나 때문에 MMC 초평면이 크게 기울 수 있다(오른쪽 그림) → 분산이 큰, 불안정한 해. 해결: **support vector classifier**는 **soft margin**을 최대화한다(몇 개의 위반을 허용).

[그림: Ch9 SVM · 슬라이드 9 Support Vector Classifier: slack ε와 예산 C]

##### Support Vector Classifier (SVC)

$$
\begin{gathered}\max_{\beta,\epsilon} M\ \ \text{s.t.}\ \ \sum_j\beta_j^2=1,\\ y_i(\beta_0+\beta^\top x_i)\ge M(1-\epsilon_i),\\ \epsilon_i\ge0,\ \ \sum_{i=1}^n\epsilon_i\le C\end{gathered}
$$

- $\epsilon_i$ (slack): $0$ = margin 바깥 올바른 쪽, $0<\epsilon_i\le1$ = margin 침범, $\epsilon_i>1$ = 초평면 반대편(오분류).
- $C$ = 위반의 **총 예산**. $C=0$이면 MMC.
- 그림의 번호 1–12 중 margin 위/안쪽에 있는 점들이 support vector.

[그림: Ch9 SVM · 슬라이드 10 C는 규제(regularization) 모수]

##### C = regularization parameter

- **C가 크면**: margin이 넓다 → 위반이 많고 support vector가 많다 → 편향↑ 분산↓.
- **C가 작으면**: margin이 좁다 → support vector가 적다 → 편향↓ 분산↑.
- C는 보통 cross-validation으로 고른다. (주의: R의 `svm()`의 `cost`는 반대 의미 — cost가 크면 margin이 좁음)

[그림: Ch9 SVM · 슬라이드 11 선형 경계가 실패하는 경우]

##### Linear boundary can fail

C를 어떻게 바꿔도 선형 경계로는 안 되는 데이터가 있다(가운데 보라, 양쪽 파랑). → 특징 공간을 **확장**해야 한다.

[그림: Ch9 SVM · 슬라이드 12 Feature expansion: 원래 공간에서 비선형 경계]

##### Feature expansion

$X_1^2, X_1^3, X_1X_2,\dots$ 같은 변환을 추가해 p차원 → M(>p)차원으로 보내고, **확장된 공간에서 선형** SVC를 적합하면 원래 공간에서는 **비선형** 경계가 된다.

$$
\begin{gathered}(X_1,X_2,X_1^2,X_2^2,X_1X_2)\ \Rightarrow\\ \beta_0+\beta_1X_1+\beta_2X_2+\beta_3X_1^2+\beta_4X_2^2+\beta_5X_1X_2=0\end{gathered}
$$

→ 원래 공간에서는 이차곡선(원뿔곡선) 경계.

[그림: Ch9 SVM · 슬라이드 13 3차 다항식 확장: 변수 2개 → 9개]

##### Cubic polynomials

2변수를 3차 다항식 기저로 확장하면 9개 변수. 확장 공간의 SVC는 그 공간에서는 초평면이지만, 원래 2차원에서는 그림 같은 곡선 경계가 된다. 문제: 차수와 변수가 늘수록 변수 수가 **폭발**한다 → 다음 절의 **커널**이 이 문제를 우아하게 해결.

#### 1-2. Maximal Margin Classifier는 왜 내적(inner product)만 필요한가 — Primal에서 Dual로

교수님이 “예전에는 칠판에 다 썼던 증명을 이제는 제 노트 사진을 올려서 슬라이드로 만들었다”고 하신 덱입니다. **이 절의 결론이 커널(1-3절)의 출발점**입니다. [녹음1 4:11]

**🎙️ 교수님: 왜 SVM이 “예쁜” 방법인가 [녹음1 4:11]**

> Support vector machine은 optimization 관점에서 되게 beauty가 있는 방식입니다. 초기치에 의존하지 않는 안정적인 결과를 얻을 수 있고, 매우 빠르게 해를 얻을 수 있고, 알고리즘 자체가 scalable하게 문제를 풀 수 있고… 그리고 가장 중요한 특징 중 하나는 **커널과의 연결이 매우 자연스럽게 가능하다**는 겁니다.

[그림: MMC는 왜 내적만 필요한가 (교수님 덱) · 1 / 11 표지: 결론 — f(x) = Σ_{i∈S} α_i y_i ⟨x_i, x⟩ + b]

##### ① Setup: 분리 초평면, 거리, margin

[그림: MMC는 왜 내적만 필요한가 (교수님 덱) · 2 / 11 선형 분류기, 점-초평면 거리, margin γ]

- 데이터 $\{(\mathbf{x}_i,y_i)\}_{i=1}^n$, $\mathbf{x}_i\in\mathbb{R}^d$, $y_i\in\{-1,+1\}$ (선형 분리 가능 가정). 분류기 $f(\mathbf{x})=\mathbf{w}^\top\mathbf{x}+b$, 예측 $\hat y=\operatorname{sign} f(\mathbf{x})$.
- 점 i의 초평면까지 거리 $d_i=\dfrac{y_i(\mathbf{w}^\top\mathbf{x}_i+b)}{\|\mathbf{w}\|}$ (점과 직선 사이 거리 공식), margin $\gamma=\min_i d_i$.
- $\hat y$와 실제 $y$를 비교하면 앞에서 배운 accuracy, sensitivity, specificity를 다 계산할 수 있다. [녹음1 5:37]

##### ② Primal 문제: margin 최대화 = $\frac12\|\mathbf{w}\|^2$ 최소화

[그림: MMC는 왜 내적만 필요한가 (교수님 덱) · 3 / 11 척도를 고정(가장 가까운 점 = 1)하면 볼록 이차계획(QP)]

1. **Margin 최대화**: $\displaystyle\max_{\mathbf{w},b}\min_i \frac{y_i(\mathbf{w}^\top\mathbf{x}_i+b)}{\|\mathbf{w}\|}$
2. **척도 고정**: $(\mathbf{w},b)$에 상수를 곱해도 같은 초평면 → 가장 가까운 점에서 $\min_i y_i(\mathbf{w}^\top\mathbf{x}_i+b)=1$로 맞추면 $\gamma=1/\|\mathbf{w}\|$.
3. **볼록 QP**: $1/\|\mathbf{w}\|$ 최대화 ⟺ $\frac12\|\mathbf{w}\|^2$ 최소화   $\displaystyle\min_{\mathbf{w},b}\frac12\|\mathbf{w}\|^2\ \ \text{s.t.}\ \ y_i(\mathbf{w}^\top\mathbf{x}_i+b)\ge1,\ i=1,\dots,n$

**🎙️ 교수님 코멘트 [녹음1 9:08]**

> 앞에 왜 2분의 1을 붙였냐? 그냥 기분이에요, 기분. 미분하면 2 내려와서 지워지니까. **이런 것 때문에 시간 쓰지 마세요.**

즉 ½은 계산 편의일 뿐 해에는 영향 없음. 그리고 “margin = 1이므로 모든 점에서 $y_i(\mathbf{w}^\top\mathbf{x}_i+b)\ge1$” 조건 아래 $\|\mathbf{w}\|^2$ 최소화 = 원래 MMC 문제와 **동치**. [녹음1 9:37]

##### ③ Lagrange multiplier: 제약 있는 문제 → 제약 없는 문제

[그림: MMC는 왜 내적만 필요한가 (교수님 덱) · 4 / 11 점마다(제약마다) 승수 α_i ≥ 0 하나씩; primal = min max, dual = max min]

$$
L(\mathbf{w},b,\boldsymbol\alpha)=\frac12\|\mathbf{w}\|^2-\sum_{i=1}^n\alpha_i\big[y_i(\mathbf{w}^\top\mathbf{x}_i+b)-1\big],\qquad \alpha_i\ge0
$$

$$
\text{Primal: } p^\star=\min_{\mathbf{w},b}\ \max_{\boldsymbol\alpha\ge0} L(\mathbf{w},b,\boldsymbol\alpha)\qquad\qquad \text{Dual: } d^\star=\max_{\boldsymbol\alpha\ge0}\ \min_{\mathbf{w},b} L(\mathbf{w},b,\boldsymbol\alpha)
$$

**🎙️ 교수님: Lagrange multiplier는 “밥 먹여 주는” 기술 [녹음1 10:41] [녹음1 11:43]**

> 제약 조건을 갖고 있는 최대·최소 문제를 제약 조건이 없는 최대·최소 문제로 바꿔주는 게 Lagrange multiplier라는 테크닉입니다. **이게 되게 중요해요.** 대학교 1학년 때 배우는 건데 평생 써먹을 수 있는 테크닉이고, 최적화 이론의 가장 뼈대를 이루고 있어요.

**왜 α가 제약을 대신하나?** 어떤 점에서 제약 $y_i(\mathbf{w}^\top\mathbf{x}_i+b)\ge1$을 **어기면** 괄호 $[\,\cdot\,]$가 음수 → 앞의 마이너스와 곱해져 양수 → α_i를 무한히 키우면 $\max_\alpha L=+\infty$로 발산. 그러니 min을 취하는 쪽에서는 그런 (w, b)를 절대 고르지 않는다. 제약을 지키면 최대화하는 α는 0 또는 괄호가 0인 경우뿐 → $\max_\alpha L=\frac12\|\mathbf{w}\|^2$. 즉 **제약은 사라진 게 아니라 “α 안으로 숨어 들어가서” 계산되는 것**.

**🎙️ 교수님: 순서를 바꾸면 쉬워진다 — 해석학은 결국 “극한의 순서” [녹음1 13:42] [녹음1 14:44] [녹음1 16:39]**

> 많은 문제가 이 순서를 바꿨을 때 쉽게 풀려요. … 대학 수학의 거의 대부분의 문제들은 limit하고 미분하고 integration의 **순서를 언제 바꿀 수 있냐**에 대한 문제예요. 고등학교 때 배우는 ‘연속’도 결국 $\lim_{x\to a}f(x)=f(\lim_{x\to a}x)$, 즉 limit을 f 안으로 넣을 수 있느냐의 문제일 뿐이에요.

> 순서를 바꿔서 구한 $d^\star$가 원래 $p^\star$와 같다는 보장은 일반적으로 없습니다. 그러나 우리가 다루는 SVM 문제는 **매우 아름답고 부드러운 함수**라서 바꾸는 데 아무 지장이 없습니다.

슬라이드 표현: 목적함수가 볼록이고 제약이 affine → **strong duality** 성립 → $p^\star=d^\star$이므로 **(w, b)에 대해 먼저 최소화**해도 된다.

##### ④ Stationarity: 최적의 w는 데이터의 가중합

[그림: MMC는 왜 내적만 필요한가 (교수님 덱) · 5 / 11 ∂L/∂w = 0 → w = Σ α_i y_i x_i, ∂L/∂b = 0 → Σ α_i y_i = 0]

$$
\frac{\partial L}{\partial\mathbf{w}}=\mathbf{w}-\sum_i\alpha_iy_i\mathbf{x}_i=\mathbf0\ \Rightarrow\ \boxed{\mathbf{w}=\sum_{i=1}^n\alpha_iy_i\mathbf{x}_i},\qquad \frac{\partial L}{\partial b}=-\sum_i\alpha_iy_i=0\ \Rightarrow\ \sum_{i=1}^n\alpha_iy_i=0
$$

**🎙️ 교수님 [녹음1 17:39] [녹음1 18:10]**

> W에 대해 2차 곡선이니까 미분해서 0으로 놓으면 되죠. **여기서 중요한 결과가 나타나기 시작합니다.** … 제가 강조하고 싶은 것은 W가 α·y·x 꼴의 요상한 꼴을 갖고 있는데, 이걸 원래 식에 집어넣으면 요상한 일이 일어나기 시작합니다.

##### ⑤ w를 L에 다시 대입 → 데이터는 내적으로만 등장

[그림: MMC는 왜 내적만 필요한가 (교수님 덱) · 6 / 11 세 항을 정리하면 W(α) = Σα_i − ½ ΣΣ α_i α_j y_i y_j ⟨x_i, x_j⟩]

$L=\frac12\|\mathbf{w}\|^2-\sum_i\alpha_iy_i\mathbf{w}^\top\mathbf{x}_i-b\sum_i\alpha_iy_i+\sum_i\alpha_i$ 에서

- (1) $\frac12\|\mathbf{w}\|^2=\frac12\big(\sum_i\alpha_iy_i\mathbf{x}_i\big)^\top\big(\sum_j\alpha_jy_j\mathbf{x}_j\big)=\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\langle\mathbf{x}_i,\mathbf{x}_j\rangle$
- (2) $\sum_i\alpha_iy_i\mathbf{w}^\top\mathbf{x}_i=\sum_{i,j}\alpha_i\alpha_jy_iy_j\langle\mathbf{x}_i,\mathbf{x}_j\rangle$
- (3) $b\sum_i\alpha_iy_i=0$ (stationarity in b)

$$
\min_{\mathbf{w},b}L=W(\boldsymbol\alpha)=\sum_i\alpha_i-\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\langle\mathbf{x}_i,\mathbf{x}_j\rangle
$$

##### ⑥ Dual 문제: n개의 미지수, Gram 행렬, 볼록 QP

[그림: MMC는 왜 내적만 필요한가 (교수님 덱) · 7 / 11 쌍대문제는 Gram 행렬 G_ij = ⟨x_i, x_j⟩만 본다]

$$
\max_{\boldsymbol\alpha}\ \sum_{i=1}^n\alpha_i-\frac12\sum_{i=1}^n\sum_{j=1}^n\alpha_i\alpha_jy_iy_j\langle\mathbf{x}_i,\mathbf{x}_j\rangle\quad\text{s.t.}\quad \alpha_i\ge0,\ \ \sum_{i=1}^n\alpha_iy_i=0
$$

- **n unknowns**: 미지수는 관측치마다 α_i 하나 → 특징 차원 d가 **더 이상 등장하지 않는다**.
- **Gram matrix** $G_{ij}=\langle\mathbf{x}_i,\mathbf{x}_j\rangle$ (n×n): 데이터는 쌍별 내적으로만 들어온다.
- **Convex QP**: 오목한 이차 목적함수 + 선형 제약 → **전역 최적해가 하나** (초기값에 의존하지 않는 안정적 해 — 교수님이 말한 “beauty”).

##### ⑦ KKT: support vector만 중요하다

[그림: MMC는 왜 내적만 필요한가 (교수님 덱) · 8 / 11 상보 여유성: α_i > 0 이면 margin 위의 점; 나머지는 α_i = 0]

$$
\begin{gathered}\alpha_i\big[y_i(\mathbf{w}^\top\mathbf{x}_i+b)-1\big]=0\quad\forall i\\ \Downarrow\\ \alpha_i>0\Rightarrow y_i(\mathbf{w}^\top\mathbf{x}_i+b)=1\ (\text{margin 위}),\qquad y_i(\mathbf{w}^\top\mathbf{x}_i+b)>1\Rightarrow\alpha_i=0\ (\text{영향 없음})\end{gathered}
$$

- $S=\{i:\alpha_i>0\}$ = **support vector** 집합 → 모든 합이 S 위의 합으로 줄어든다. 그림의 주황 동그라미 3개만 α > 0.
- bias: 아무 support vector s에서 $b=y_s-\sum_{i\in S}\alpha_iy_i\langle\mathbf{x}_i,\mathbf{x}_s\rangle$.
- 함의: margin 밖 멀리 있는 점은 움직이거나 지워도 해가 안 바뀐다(로지스틱 회귀와 다른 점).

##### ⑧ 예측에도 내적만 쓴다

[그림: MMC는 왜 내적만 필요한가 (교수님 덱) · 9 / 11 학습(⟨x_i,x_j⟩) · bias(⟨x_i,x_s⟩) · 예측(⟨x_i,x⟩) 모두 내적]

$$
f(\mathbf{x})=\mathbf{w}^\top\mathbf{x}+b=\sum_{i\in S}\alpha_iy_i\langle\mathbf{x}_i,\mathbf{x}\rangle+b
$$

**🎙️ 교수님 [녹음1 19:11] [녹음1 20:15]**

> Hyperplane의 실제 계산되는 솔루션의 형태가 매우 독특한 성질을 갖고 있는데, **어떤 두 x들의 내적**으로만 정의되어 있다. … 많은 통계 모형들이 계산 과정에서 적절히 문제를 풀면 내적으로 표현되는 솔루션을 갖게 되는 경우가 꽤 많이 있습니다. **이럴 때 커널이라는 게 등장해서 이 모형을 극단적으로 확장할 수 있게 됩니다.**

내적의 정의: $\langle\mathbf{x}_i,\mathbf{x}_j\rangle=\sum_k x_{ik}x_{jk}$ — 같은 위치끼리 곱해서 다 더한 것. 예: (1,2)·(3,4) = 3 + 8 = 11. 차원에 상관없이 항상 정의된다.

**📝 내 필기 (노트 p.11)**

실제로 일반적으로는 저 solution은 결국 (칠판) 노트 2 이미지와 같다. **커널만 지정해주면 됨.**

##### ⑨ 보충: w는 왜 데이터가 펼치는 공간(span) 안에 있어야 하나

[그림: MMC는 왜 내적만 필요한가 (교수님 덱) · 10 / 11 w = w∥ + w⊥ 로 쪼개면 제약은 w⊥를 무시하고 목적함수만 w⊥에 비용을 낸다]

1. $\mathbf{w}=\mathbf{w}_\parallel+\mathbf{w}_\perp$, $\mathbf{w}_\parallel\in\text{span}\{\mathbf{x}_i\}$, $\mathbf{w}_\perp^\top\mathbf{x}_i=0$.
2. 제약은 $\mathbf{w}_\perp$를 못 본다: $y_i(\mathbf{w}^\top\mathbf{x}_i+b)=y_i(\mathbf{w}_\parallel^\top\mathbf{x}_i+b)$.
3. 목적함수는 $\mathbf{w}_\perp$에 대가를 치른다: $\|\mathbf{w}\|^2=\|\mathbf{w}_\parallel\|^2+\|\mathbf{w}_\perp\|^2\ge\|\mathbf{w}_\parallel\|^2$.

⟹ 최적에서 $\mathbf{w}_\perp=\mathbf0$, 즉 $\mathbf{w}^\star\in\text{span}\{\mathbf{x}_1,\dots,\mathbf{x}_n\}$. **내적 형태는 “‖w‖를 최소화한다”는 사실 하나에서 나온다** — Lagrange 계산 없이도 얻는 직관적 증명. (같은 논리가 ridge 회귀 등 L2 벌점이 있는 많은 모형에 적용 → representer theorem)

##### ⑩ 결과: 커널 트릭

[그림: MMC는 왜 내적만 필요한가 (교수님 덱) · 11 / 11 ⟨x_i, x_j⟩ → k(x_i, x_j) = ⟨φ(x_i), φ(x_j)⟩ 로 바꿔 끼우기만 하면 된다]

$$
\langle\mathbf{x}_i,\mathbf{x}_j\rangle\ \longrightarrow\ k(\mathbf{x}_i,\mathbf{x}_j)=\langle\phi(\mathbf{x}_i),\phi(\mathbf{x}_j)\rangle,\qquad f(\mathbf{x})=\sum_{i\in S}\alpha_iy_i\,k(\mathbf{x}_i,\mathbf{x})+b
$$

알고리즘은 $\mathbf{x}$ 자체를 읽지 않으므로 내적 자리에 아무 커널 k나 바꿔 끼우면, **계산하지도 않는** 특징 공간 φ에서 분류기가 동작한다. 논증 3단계: (1) stationarity가 w를 학습점의 span에 놓는다 → (2) 대입하면 ‖w‖²과 wᵀx가 내적의 합이 된다 → (3) dual, bias, 예측 모두 Gram 행렬만 읽는다.

**▸ Dual 문제의 미지수는 몇 개이고, 특징 차원 d는 어디에 남아 있나요?**

미지수는 $\alpha_1,\dots,\alpha_n$ — n개(관측치 수). d는 Gram 행렬 $G_{ij}=\langle\mathbf{x}_i,\mathbf{x}_j\rangle$을 계산할 때만 쓰이고 최적화 문제의 크기에는 나타나지 않습니다. 그래서 d가 매우 크거나(심지어 무한대) 해도 내적만 계산할 수 있으면 풀 수 있습니다 → 커널.

**▸ KKT 상보 여유성 조건을 쓰고, support vector가 아닌 점의 α_i가 왜 0인지 설명하세요.**

$\alpha_i[y_i(\mathbf{w}^\top\mathbf{x}_i+b)-1]=0$. margin 밖(올바른 쪽)에 있는 점은 $y_i(\mathbf{w}^\top\mathbf{x}_i+b)>1$이므로 괄호가 양수 → 곱이 0이 되려면 $\alpha_i=0$. 따라서 해 $\mathbf{w}=\sum\alpha_iy_i\mathbf{x}_i$에 기여하지 않습니다. α_i > 0인 점은 margin 위에 정확히 놓인 점(support vector).

**▸ Primal과 dual의 순서를 바꿔도 되는 이유는? (교수님이 강조한 “순서 바꾸기”)**

일반적으로는 $d^\star\le p^\star$(weak duality)만 성립하고 같다는 보장이 없습니다. SVM은 목적함수가 볼록($\frac12\|\mathbf{w}\|^2$)이고 제약이 affine(1차식)이라 strong duality가 성립해 $p^\star=d^\star$. 그래서 먼저 (w, b)에 대해 최소화(미분 = 0)하는 dual 경로를 택할 수 있습니다.

**▸ 왜 maximize $1/\|\mathbf{w}\|$ 대신 minimize $\frac12\|\mathbf{w}\|^2$ 를 푸나요?**

$1/\|\mathbf{w}\|$를 최대화하는 것과 $\|\mathbf{w}\|$를 최소화하는 것은 같고, 제곱과 ½을 붙여도 최소점은 같습니다. 제곱은 미분 가능한 볼록 이차함수로 만들어 QP로 풀 수 있게 하고, ½은 미분할 때 2를 지우기 위한 편의일 뿐입니다.
