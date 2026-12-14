<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 교수님이 강조한 포인트 모음 (6/6)

> 원본: `docs/week*/study_guide_*.md` · 변환 방식: compiled · 생성일: 2026-12-14 · 12개 차시
> [◀ 이전 부분](key_points_part05.md) · [주차 인덱스](../../INDEX.md) · [전체 인덱스](../../INDEX.md)
> AI용 전체 URL — 이전 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/key_points_part05.md · 허브 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt

---
## 11차시 (2026-11-18) — Ch8 트리 기반 방법(회귀·분류 트리, 가지치기, 배깅·OOB, 랜덤포레스트, 부스팅, 변수 중요도·XAI) · Ch9 SVM 1부(초평면, maximal margin, support vector classifier, feature expansion)

_출처: [study_guide_summary_part01.md](../week11_20261118/study_guide_summary_part01.md) · [주차 인덱스](../week11_20261118/README.md)_

### 3.4 헷갈리기 쉬운 포인트 TOP 15

1. 트리 분할은 RSS를 **항상** 줄인다(작거나 같게). 기준은 "줄어드는가"가 아니라 "얼마나 줄어드는가".
2. Recursive binary splitting은 top-down·greedy라서 **전역 최적 트리를 보장하지 않는다**.
3. RSS 감소가 작으면 일찍 멈추는 전략은 **short-sighted** → 크게 키운 뒤 가지치기.
4. $α = 0$이면 가장 큰 트리 $T_0$, $α ↑$이면 작은 subtree. $α$는 CV로.
5. 분류 트리를 **키울 때**는 Gini·entropy(오류율은 둔감), 이진 Gini = $2p(1 − p)$는 $p = 0.5$에서 최대 0.5.
6. Bagging의 개별 트리는 **가지치기하지 않은 큰 트리**(low bias, high variance) — 평균으로 variance를 잡는다.
7. Random forest에서 $m = p$이면 bagging과 동일. 보통 $m ≈ \sqrt{p}$ (R 기본값: 분류 $\sqrt{p}$, 회귀 $p/3$).
8. Bagging·RF는 $B$를 키워도 과적합되지 않지만, **boosting은 $B$가 너무 크면 과적합**될 수 있다.
9. OOB 관측치는 트리마다 약 1/3. $B$가 크면 OOB error ≈ LOOCV error. 그래도 가장 정확한 것은 CV라고 보는 사람이 많다.
10. Boosting은 **작은 트리**를 쓴다. $d = 1$(stump)이면 additive model, $d$는 interaction depth.
11. $λ$가 작을수록 좋은 성능을 내기 위해 더 큰 $B$가 필요하다.
12. Variable importance(impurity·permutation)·SHAP은 **예측 기여도**이지 인과 효과가 아니다.
13. Maximal margin classifier는 **분리 가능할 때만** 해가 있다. noisy하면 지나치게 민감.
14. ISLR의 $C$(budget)는 클수록 margin이 넓다 ↔ 소프트웨어의 cost는 클수록 margin이 좁다.
15. Hinge loss는 $y_if(x_i) ≥ 1$이면 0 → support vector만 해에 영향. Kernel은 확장 공간의 내적을 **특징을 직접 만들지 않고** 계산한다.

**녹음에서 교수님이 반복·강조한 것 (시험 대비 우선순위)**

1. 새 방법은 **objective function(loss + penalty)**을 먼저 보고, **algorithm**과 구분하라. 녹음1 05:45
2. 트리 분할은 RSS를 **항상** 줄인다 → 감소폭 기준. greedy라서 최적이 아니고 결과는 **무조건 과적합**. 녹음1 11:12
3. 끝까지 키우고 가지치기(short-sighted 회피), $\text{RSS} + α∣T∣$는 AIC 스타일 penalty, $α$는 CV. 녹음1 20:00
4. Gini $= 2p(1 − p)$를 줄이는 것 = 한쪽 라벨만 있는 순수한 노드 만들기 → 기준이 **타당한지 따져 보는 습관**. 녹음1 34:09
5. 트리의 약점은 예측의 **분산** → bagging(평균) → 상관 $ρ$ 때문에 한계 → RF(분할마다 $m$개). 녹음1 45:15 · 녹음2 03:09
6. RF는 튜닝에 robust(`mtry`, `ntree`만), boosting은 depth·learning rate·트리 수 3차원 튜닝. 녹음2 10:00 · 32:06
7. 트리의 depth = interaction(지시함수의 곱). 녹음2 26:20
8. VIP·permutation·SHAP은 **인과가 아니다**; permutation은 불가능한 조합을 만든다. 녹음2 40:00
9. ML 결과(특히 AI가 해 준 분석)는 **튜닝과 CV 최적값의 위치(grid 경계?)**를 확인. 녹음2 47:06
10. SVM: margin = 최소 거리의 최대화, $∑ β_j^2 = 1$은 유일성을 위한 조건, $ϵ_i > 1$은 오분류, $C$는 trade-off(CV), 비선형은 feature expansion. 녹음3


## 12차시 (2026-11-25) — SVM 2부(primal → dual, 내적만 필요한 이유, KKT, 커널 트릭, 다중클래스, hinge loss + ridge) · Ch10 딥러닝(신경망·CNN·RNN·SGD·double descent) · Dropout·입력 잡음 = ridge 증명

_출처: [study_guide_summary_part01.md](../week12_20261125/study_guide_summary_part01.md) · [주차 인덱스](../week12_20261125/README.md)_

### 4-2. 교수님이 강조한 것 (녹음 근거)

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


## 13차시 (2026-12-02) — Ch10 딥러닝 정리(신경망·CNN·RNN·역전파·정규화 요령·double descent) · Ch11 생존분석(중도절단, S(t)·h(t), Kaplan–Meier, log-rank, Cox PH, partial likelihood, C-index) · Ch13 다중검정(FWER·Bonferroni·Holm·FDR·BH·permutation)

_출처: [study_guide_summary_part01.md](../week13_20261202/study_guide_summary_part01.md) · [주차 인덱스](../week13_20261202/README.md)_

### 교수님이 특히 강조한 것 Top 14

반복해서 말하거나 “양보할 수 없다 · 치명적 · 무조건”처럼 강하게 표현한 내용 순서입니다. 각 항목 끝 링크 = 본문 위치.

1. **생존분석은 의료보건의 핵심 모델** — “단일 모델 가운데 의료보건 영역에서 가장 중요한 게 survival”, 모르면 “진짜 치명적인 약점”. 실제 연구에서 가장 어려운 것은 time zero·outcome·노출의 정의. 11.1
2. **hazard는 “양보할 수 없는” 개념** — 순간 사망 **율**(intensity)이지 확률이 아니다. ‘위험률’ 번역 때문에 risk와 헷갈리지 말 것. HR = e^β는 시간과 무관한 비(PH 가정). 11.3 11.7
3. **censoring을 버리지 않는다 — (Y, δ)** — outcome이 2차원. KM·log-rank·Cox는 모두 non-informative censoring 가정 위에 있고, 부작용으로 잠적한 자발적 이탈은 이를 깬다. 11.2
4. **KM과 log-rank의 원리** — KM: 사건 시점마다 risk set 기준으로 곱한다, censoring은 떨어지는 폭에만 영향. log-rank: “t-test의 survival 버전”, 교차하는 곡선에서는 상쇄되어 약하다. 11.4 11.5
5. **log-rank = Cox의 score test** — 그래서 교수님은 log-rank를 따로 안 하고 Cox를 돌린다. LRT·Wald·Score “3대장”은 표본이 크면 같아진다. 11.6
6. **Cox PH = semi-parametric** — h_0(t)를 정하지 않아 분포 가정 없이 β를 구한다(PH만 맞으면 일치추정). Weibull 등 모수 모형은 맞으면 더 정확, 틀리면 편향 — trade-off. 11.7 11.8
7. **partial likelihood = survival의 loss function** — “누가 죽었는지”의 조건부 확률의 곱, h_0 소거. 학습·정규화(−log PL + λ)·평가(held-out PL) 모두 여기서 출발. 11.8 11.10
8. **survival ML의 큰 그림** — loss = PL + regularization, 평가 = C-index(→ Uno’s C). LOOCV 불가, fold마다 사건이 충분해야. “무엇을 maximize/minimize하는지가 제일 궁금해야 한다.” 11.10 11.11 11.12
9. **HR 논쟁과 immortal time bias** — HR은 인과 효과 측도가 아니다 → survival curve로 비교(Cox는 버리지 않음). 이식군 vs 비이식군 같은 단순 비교는 immortal time bias → time-dependent covariate. 11.7 11.12
10. **딥러닝 = 설명변수를 스스로 만드는 모형** — 비선형 g가 핵심(선형이면 “새로운 게 아무것도 없다”), 마지막 층은 선형회귀. 대가는 해석의 어려움(XAI). 10.1
11. **정규화는 하나의 원리** — early stopping·입력 noise·augmentation·slow learning·dropout — “결과적으로 loss function을 regularization하는 것” (ridge와 연결). 10.8
12. **딥러닝이 늘 이기지는 않는다** — tabular 데이터, 낮은 SNR, 작은 표본에서는 전통 모형과 접전 — Occam’s razor. 10.6
13. **FWER vs FDR — Ch13의 결론** — “필요한 얘기는 FDR과 FWER 정도의 개념.” FWER = 하나라도 잘못 기각할 확률(Bonferroni: p × m), FDR = 기각한 것 중 틀린 비율(BH). 유전체 연구의 역사: FWER → FDR → FWER → 5×10⁻⁸. 13.2 13.3 13.5
14. **p-value는 귀무가설 하에서** — p-value를 구하는 분포 = 귀무가설 하의 통계량 분포. bootstrap 꼬리 확률은 “100% 틀린” 방법, 귀무분포가 필요하면 permutation. 13.1 13.6

### 교수님 말투로 보는 우선순위

**🟢 “새로운 건 없다” — 이미 아는 것의 재포장**

기존 지식에 연결해 빠르게 정리

- MNIST 분류도 결국 loss function minimize — “새로운 건 없다” (녹음① 06:35~)
- 활성화 g가 선형이면 전부 선형회귀 — “새로운 게 아무것도 없는 거죠” (녹음① 05:38~)
- S(t) = 1 − CDF — “새로운 건 없습니다” (녹음② 04:14~)
- log-rank의 분모 = Bernoulli 분산 + finite-sample correction — “어려운 게 없습니다” (녹음② 19:28~)
- Cox lasso = PL 뒤에 λΣ|β| — “2010년대엔 제일 높은 논문, 지금 쓰면 안 봐줘요” (녹음② 47:24~)
- Bonferroni = p × m (⟺ p < α/m) (녹음③ 41:46~)

**🔴 “양보할 수 없다 · 치명적” — 반드시 설명할 수 있어야**

정의·해석을 말로 설명하는 연습

- survival을 모르면 “진짜 치명적인 약점” (녹음① 42:42~)
- hazard: “제가 양보할 수 없는 게 … 무조건 이해해야 돼요” (녹음② 24:00~)
- censoring 가정(non-informative)과 그 위배 사례 (녹음② 00:00~)
- log-rank = Cox score test, 교차하는 곡선의 함정 (녹음② 20:24~, 38:27~)
- partial likelihood의 아이디어와 “loss로서의 PL” (녹음② 41:36~, 녹음③ 03:10~)
- C-index의 정의와 censoring 쌍 처리 (녹음③ 22:17~)
- immortal time bias (녹음③ 29:58~)
- FWER vs FDR의 개념 차이 (녹음③ 41:18~)

### 교수님이 수업 중 던진 질문 — 스스로 답해 보기

먼저 소리 내어 답해 본 뒤 ▸ 를 눌러 확인하세요. 시험에서 서술형으로 나오기 좋은 질문들입니다.

녹음① 37:48 · 19:11 **Early stopping은 왜 ridge regression의 효과를 가지게 되나? (교수님: GPT·Claude에 이렇게 물어보라)**

**▸ 답 보기**

선형회귀를 β = 0에서 시작해 경사하강법으로 t번 돌리면, $X$의 특잇값 방향 j마다 계수가 $1-(1-\rho d_j^2)^t$만큼만 반영된다. ridge의 축소 비율 $d_j^2/(d_j^2+\lambda)$와 같은 모양 — 작은 특잇값(잡음) 방향은 천천히 배우므로 일찍 멈추면 그 방향이 축소된다. 대략 $\lambda\approx1/(\rho t)$. 10.8

녹음① 48:08 · 19:21 **암 연구라고 하면 보통 time zero는 뭘까요?**

**▸ 답 보기**

진단 시점 또는 수술 시점 등 — **연구 목적에 따라** 정한다. 정의가 달라지면 결과가 달라지고, 이것이 실제 연구에서 가장 어려운 부분. 11.1

녹음① 52:35 · 19:26 **타이어 수명이 10년이라면 실험을 10년 동안 했다는 뜻인가요?**

**▸ 답 보기**

아니다. 소비자 보고 데이터는 selection bias가 있어, 회사는 **가속 수명 실험**을 한다 — 사포 위에서 타이어를 돌리고(1개월 → ×100 같은 환산 공식), 형광등은 강한 전압을 흘린다. 수명 데이터 분석도 survival analysis와 똑같다. 11.2

녹음② 20:54 · 20:03 **통계에서 테스트가 보통 세 종류가 있는데, 세 종류 다 알고 있나요?**

**▸ 답 보기**

Likelihood ratio test($-2\log$ 우도비 ~ χ²), Wald test($\hat\beta/\mathrm{SE}$), Score test(귀무가설 하의 기울기 이용). 표본이 크면 점근적으로 같고, Cox의 score test는 log-rank test와 **정확히** 같다. 11.6

녹음② 31:38 · 20:14 **non-parametric과 parametric이 섞여 있으면 뭐라 그러죠?**

**▸ 답 보기**

**semi-parametric**. Cox PH의 h_0(t)는 형태를 정하지 않고(비모수), $e^{x\beta}$는 모수적 → 분포 가정이 없어 robust. 11.7

녹음② 39:28 · 20:22 **두 생존곡선이 크게 다르지만 교차한다. 그럼 저렇게 생기면(log-rank는)?**

**▸ 답 보기**

기각하지 못할 수 있다 — 앞쪽에서는 (O − E)가 플러스, 뒤쪽에서는 마이너스라 합이 상쇄된다. 아이디어: 부호가 사라지게 제곱형 통계량을 쓴다. 교차 자체가 PH 위배의 대표 증상. 11.5

녹음② 46:49 · 20:29 **Cox 모형에서 lasso는 어떻게 쓰고, λ는 어떻게 정할까? LOOCV도 될까?**

**▸ 답 보기**

$-\log PL(\beta)+\lambda\sum_j|\beta_j|$를 최소화. λ는 교차검증으로 — 하지만 LOOCV는 안 된다: 한 명만 남기면 risk set이 성립하지 않아 partial likelihood가 정보를 갖지 못한다. fold마다 데이터와 사건이 충분해야 한다. 11.10

녹음② 48:57 · 20:31 **random survival forest나 boosting은 도대체 무엇을 maximize/minimize하면서 예측값을 구하지?**

**▸ 답 보기**

RSF는 노드를 나눌 때 두 자식 노드 사이의 **log-rank 통계량을 최대화**하는 분할을 고르고, 끝마디의 누적 hazard(Nelson–Aalen)로 예측한다. survival boosting(예: gbm의 coxph)과 DeepSurv는 **음의 log partial likelihood**를 loss로 쓴다. (교수님: 대부분 결국 partial likelihood를 최대화하는 형태) 11.12

녹음③ 04:07 · 20:43 **censoring된 test 데이터에서는 예측 성능을 어떻게 평가하나? 내가 예측한 것도 censoring 시키나요?**

**▸ 답 보기**

그건 “꿈같은 얘기”. 학습 데이터로 β를 구한 뒤 **test 데이터의 partial likelihood**를 계산해 큰 모델이 좋은 모델 — 다만 크기 해석이 어려워 **C-index**를 널리 쓴다. 11.8 11.11

녹음③ 08:30 · 20:48 **분포를 정하지 않는 Cox, 그럼 공짜일까요? 양수 분포의 대표는?**

**▸ 답 보기**

gamma, **Weibull** 등. $h_0(t)=\alpha t^{\gamma}$처럼 분포를 지정하면 맞을 때는 PL보다 훨씬 정확(효율적), 틀리면 β가 엉뚱한 곳으로 갈 수 있다 → trade-off. 11.8

녹음③ 14:31 · 20:54 **여러 명이 동시에 죽으면 그 시점의 likelihood는 어떻게 만들어야 될까요?**

**▸ 답 보기**

가능한 사망 순서(A → B, B → A …)의 확률을 모두 더한다(exact). 동시 사망이 10명이면 10!개의 항 → 그래서 Breslow(거친 근사)·Efron(기본값) 같은 근사가 필요. 11.9

녹음③ 18:33 · 20:58 **Publication 데이터에서 제일 중요한 변수는 뭘까요?**

**▸ 답 보기**

**posres**(결과가 유의했나). 유의하면 빨리 출간, 아니면 지연 — HR $e^{0.55}\approx1.74$. 사건이 ‘출간’이라 hazard가 큰 게 좋은 쪽. 11.9

녹음③ 25:01 · 21:04 **C-index를 계산할 때 어떤 문제가 생기죠? 둘 중 한 명이라도 censoring이면 다 버립니까?**

**▸ 답 보기**

아니다. 한 사람의 사건 시간이 다른 사람의 censoring 시간보다 앞서면 누가 먼저인지 확실하므로 쓴다. censoring이 먼저면 판단 불가 → 판단할 수 있는 모든 쌍으로 계산. 11.11

녹음③ 29:58 · 21:09 **간 이식을 받은 그룹과 안 받은 그룹을 비교해 누가 더 오래 사는지 보는 디자인은 뭐가 문제죠?**

**▸ 답 보기**

**immortal time bias** — 이식을 받으려면 그때까지 살아 있어야 하므로 이식군은 그 기간을 “먹고 들어가고”, 대기 중 사망자는 모두 비이식군으로 간다. 노출을 time-dependent covariate로 다루는 것이 한 방안. 11.12

녹음③ 35:33 · 21:15 **p-value를 구하는 분포의 이름이 뭐죠?**

**▸ 답 보기**

해당 통계량의 **귀무가설 하에서의 분포**(null distribution). 그래서 bootstrap 분포(데이터가 대립가설을 따르면 대립가설 하의 분포)의 꼬리 확률로 p-value를 구하면 틀린다 → permutation. 13.1 13.6

녹음③ 38:52 · 21:18 **결과표에서 V(잘못 기각한 수)와 S(옳게 기각한 수)는 볼 수 있다? 없다?**

**▸ 답 보기**

**없다**. 어느 가설이 진짜 귀무인지 모르므로 R(기각 수)과 m − R만 관측된다 → 그래서 FWER·FDR 같은 확률/기댓값으로 통제한다. 13.2

녹음③ 42:13 · 21:21 **Bonferroni: 0.05와 비교할 때 p-value에 뭘 곱해줘야 되죠?**

**▸ 답 보기**

가설 개수 **m**. $m\cdot p\lt0.05\iff p\lt0.05/m$ → FWER ≤ 0.05. 단 m이 크면 너무 보수적이라 “다 날아간다”. 13.3

녹음③ 46:41 · 21:26 **왜 FDR로 갔는지 알겠죠? 그런데 FDR로 갔더니 역사적으로 어떻죠?**

**▸ 답 보기**

FDR은 기각이 훨씬 많이 나온다. 그런데 재현이 안 되는 연구가 너무 많아져 다시 FWER로 → 너무 보수적 → 사회적 합의 p < 5×10⁻⁸(GWAS). 13.5

CHEAT SHEET · 시험 직전 10분 복습
