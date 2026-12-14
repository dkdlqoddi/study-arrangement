<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 예상 시험 문제와 모범 답안 모음 (10/11)

> 원본: `docs/week*/study_guide_*.md` · 변환 방식: compiled · 생성일: 2026-12-14 · 13개 차시
> [◀ 이전 부분](exam_questions_part09.md) · [다음 부분 ▶](exam_questions_part11.md) · [주차 인덱스](../../INDEX.md) · [전체 인덱스](../../INDEX.md)
> AI용 전체 URL — 이전 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/exam_questions_part09.md · 다음 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/exam_questions_part11.md · 허브 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt

---
## 13차시 (2026-12-02) — Ch10 딥러닝 정리(신경망·CNN·RNN·역전파·정규화 요령·double descent) · Ch11 생존분석(중도절단, S(t)·h(t), Kaplan–Meier, log-rank, Cox PH, partial likelihood, C-index) · Ch13 다중검정(FWER·Bonferroni·Holm·FDR·BH·permutation)

_출처: [study_guide_summary_part01.md](../week13_20261202/study_guide_summary_part01.md) · [주차 인덱스](../week13_20261202/README.md)_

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
