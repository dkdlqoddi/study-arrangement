<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 13차시 학습자료 (HTML 학습자료 변환본) (4/7)

> 원본: `machine_learning_for_health_science/20261202/20261202_study_guide.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 585개 · 객관식 49문항 · 플래시카드 56장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 녹음 전사 원문은 비공개로 분리했습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님).
> [◀ 이전 부분](study_guide_summary_part03.md) · [다음 부분 ▶](study_guide_summary_part05.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
#### 강의 타임라인

시각 = 녹음 시작 시각 + 녹음 안의 위치(분:초), 분 단위 반올림. 오른쪽 링크로 본문 해당 절로 이동합니다.

18:33 · 녹음① 00:02

**오늘 계획 · 딥러닝 복습** — 비지도 학습을 제외하고 책을 다 커버할 계획 — 오늘은 10·11·13장, “오늘 일단 달려야 될 것 같고”. 오늘의 딥러닝은 생성형 AI가 아닌 **supervised learning의 딥러닝**: 설명변수를 스스로 만들고 마지막은 선형모형, 비선형 g가 핵심. 10.1

18:40 · 녹음① 06:35

**MNIST** — 결국 loss function을 minimize — “새로운 건 없다”. 정규화로 test error 1.8%, 사람 수준과의 비교. 10.2

18:44 · 녹음① 11:30

**CNN** — convolution + pooling, 필터도 학습되는 파라미터, max pooling의 위치 불변성, data augmentation, Vision Transformer까지. 10.3

18:54 · 녹음① 20:35

**RNN · 문서 분류** — hidden state가 앞의 정보를 넘겨주는 구조. “RNN은 많이 죽어 있다” → attention·transformer. 시계열 예측(10.5)은 생략. 10.4 10.5

19:02 · 녹음① 29:00

**언제 딥러닝을 쓰나** — SNR이 높고 데이터가 클 때. 엑셀 같은 tabular 데이터에서는 아직 전통 모형과 접전. 10.6

19:06 · 녹음① 32:54

**신경망 적합** — 비볼록 → 시작점과 learning rate가 중요, chain rule(backprop), 기울기 소실 → skip connection. 10.7

19:10 · 녹음① 37:15

**정규화 요령** — early stopping = ridge 효과(증명 가능), slow learning, minibatch·epoch, 입력 noise = ridge, augmentation. 10.8

19:13 · 녹음① 39:49

**Double descent · 실습 환경** — 학기 초 내용과 연결, R vs Python, ISLP lab 추천, LLM에게 잘 묻는 법. 10.9

19:16 · 녹음① 42:42

**Ch11 시작** — “단일 모델 가운데 의료보건 영역에서 가장 중요한 게 뭐냐 — survival.” 실제 연구에서 가장 어려운 것은 time zero·outcome·노출의 정의. 11.1

19:22 · 녹음① 48:39

**(Y, δ) — outcome이 2차원** — 숫자 “3+”의 의미, 제품 수명과 가속 수명 실험(타이어·형광등), left·interval censoring. 11.2

19:29 – 19:42

☕ 휴식

19:42 · 녹음② 00:00

**censoring의 종류와 가정** — 행정적 vs 자발적 censoring. KM·log-rank·Cox 모두 non-informative censoring 가정 위에 있다. 11.2

19:46 · 녹음② 04:14

**S(t) = 1 − CDF** — “새로운 건 없습니다.” 11.3

19:48 · 녹음② 05:42

**Kaplan–Meier** — BrainCancer(ki = Karnofsky), 1958년 공동 논문 일화, 5명 예제 손계산, censoring은 떨어지는 폭에만 영향, Greenwood 신뢰구간. 11.4

19:54 · 녹음② 12:14

**Log-rank test** — “t-test의 survival 버전.” 사건 시점마다 2×2 표, 기댓값 = 합친 사망률 × 그룹 1의 at-risk 수, 표준화 → N(0, 1). 11.5

20:02 · 녹음② 20:24

**검정 3대장** — “저는 log-rank를 따로 안 해요” — Cox의 score test와 정확히 같다. 질문: 가설검정 세 종류를 다 아나요? 11.6

20:05 · 녹음② 22:26

**Cox PH 모형** — 평균 대신 hazard에 회귀(1972). hazard는 “양보할 수 없는” 개념, ‘위험률’ 번역 주의, HR = eβ, PH 가정, semi-parametric. 11.3 11.7

20:17 · 녹음② 35:03

**Hazard ratio 논쟁** — HR은 인과 효과의 측도가 아니다 → survival curve로 비교하자는 흐름. AFT·암종별 모형 — “Cox는 원형”. 11.7

20:21 · 녹음② 38:27

**교차하는 생존곡선** — PH 위배의 대표 증상. 질문: “그럼 저렇게 생기면?” → log-rank는 상쇄되어 기각하지 못한다. 11.5

20:24 · 녹음② 41:36

**Partial likelihood** — censoring 때문에 squared error를 쓸 수 없다 → “누가 죽었는지”의 조건부 확률을 곱한다, h0 소거. 11.8

20:28 · 녹음② 46:18

**휴식 전 숙제** — Cox lasso는 어떻게? LOOCV는? random survival forest·boosting은 무엇을 최적화하나? 11.10 11.12

20:32 – 20:42

☕ 휴식

20:42 · 녹음③ 03:10

**Ch11 마무리 ① — loss로서의 partial likelihood** — censored 데이터의 prediction·평가가 핵심 문제. PL = survival의 loss function, martingale 이론, “공짜일까요?” → Weibull과의 trade-off. 11.8

20:50 · 녹음③ 11:02

**Ch11 마무리 ② — R 출력 읽기** — intercept 없음, ties(Breslow·Efron·exact), Breslow estimator, ki의 HR 0.95, Publication의 posres(HR 1.74). 11.9

21:00 · 녹음③ 20:47

**Cox 정규화** — partial likelihood + penalty(부호 뒤집어 loss로), λ는 CV — 단 LOOCV 불가, fold마다 사건이 충분해야. 11.10

21:02 · 녹음③ 22:17

**C-index** — PL 크기는 해석이 어려워 별도 지표 → Harrell’s C-index(AUC의 survival 확장), censoring 쌍 처리, 최근 Uno’s C-index로의 이동. 큰 그림: loss = PL + regularization, 평가 = C-index. 11.11

21:07 · 녹음③ 28:04

**“맛보기” 너머** — time scale(나이), time-dependent covariate, 질문: 이식군 vs 비이식군 비교의 문제 → immortal time bias. RSF·boosting·DeepSurv. 11.12

21:14 · 녹음③ 35:06

**Ch13 시작 — p-value와 귀무분포** — “이질적인 챕터”. 질문: p-value를 구하는 분포의 이름은? bootstrap 꼬리 확률은 “100% 틀린” 방법 → permutation. 13.1 13.6

21:17 · 녹음③ 37:56

**다중검정의 문제 · FWER** — 결과표에서 V, S는 관측 불가. Type I = 무죄인 사람을 감옥에. 100개 검정이면 하나라도 틀릴 확률 ≈ 1 → 집단적 error control. 13.2

21:21 · 녹음③ 41:46

**Bonferroni** — p × m < 0.05 ⟺ p < 0.05/m. 너무 보수적 — 유전체 연구(수만~수억 개 검정)에서 “다 날아간다”. 13.3

21:23 · 녹음③ 44:09

**FDR · Benjamini–Hochberg** — 기각한 것 중 틀린 비율을 q 이하로. 역사: FWER → FDR → 재현성 문제로 다시 FWER → 합의 p < 5×10⁻⁸. 13.5

21:27 · 녹음③ 47:37

**마무리 · 공지** — “필요한 얘기는 FDR과 FWER 정도의 개념.” 재현성 측도(13.7). **다음 주 조별 프로젝트 발표, 그다음 주 기말고사.** 13.7

#### 교수님이 특히 강조한 것 Top 14

반복해서 말하거나 “양보할 수 없다 · 치명적 · 무조건”처럼 강하게 표현한 내용 순서입니다. 각 항목 끝 링크 = 본문 위치.

1. **생존분석은 의료보건의 핵심 모델** — “단일 모델 가운데 의료보건 영역에서 가장 중요한 게 survival”, 모르면 “진짜 치명적인 약점”. 실제 연구에서 가장 어려운 것은 time zero·outcome·노출의 정의. 11.1
2. **hazard는 “양보할 수 없는” 개념** — 순간 사망 **율**(intensity)이지 확률이 아니다. ‘위험률’ 번역 때문에 risk와 헷갈리지 말 것. HR = eβ는 시간과 무관한 비(PH 가정). 11.3 11.7
3. **censoring을 버리지 않는다 — (Y, δ)** — outcome이 2차원. KM·log-rank·Cox는 모두 non-informative censoring 가정 위에 있고, 부작용으로 잠적한 자발적 이탈은 이를 깬다. 11.2
4. **KM과 log-rank의 원리** — KM: 사건 시점마다 risk set 기준으로 곱한다, censoring은 떨어지는 폭에만 영향. log-rank: “t-test의 survival 버전”, 교차하는 곡선에서는 상쇄되어 약하다. 11.4 11.5
5. **log-rank = Cox의 score test** — 그래서 교수님은 log-rank를 따로 안 하고 Cox를 돌린다. LRT·Wald·Score “3대장”은 표본이 크면 같아진다. 11.6
6. **Cox PH = semi-parametric** — h0(t)를 정하지 않아 분포 가정 없이 β를 구한다(PH만 맞으면 일치추정). Weibull 등 모수 모형은 맞으면 더 정확, 틀리면 편향 — trade-off. 11.7 11.8
7. **partial likelihood = survival의 loss function** — “누가 죽었는지”의 조건부 확률의 곱, h0 소거. 학습·정규화(−log PL + λ)·평가(held-out PL) 모두 여기서 출발. 11.8 11.10
8. **survival ML의 큰 그림** — loss = PL + regularization, 평가 = C-index(→ Uno’s C). LOOCV 불가, fold마다 사건이 충분해야. “무엇을 maximize/minimize하는지가 제일 궁금해야 한다.” 11.10 11.11 11.12
9. **HR 논쟁과 immortal time bias** — HR은 인과 효과 측도가 아니다 → survival curve로 비교(Cox는 버리지 않음). 이식군 vs 비이식군 같은 단순 비교는 immortal time bias → time-dependent covariate. 11.7 11.12
10. **딥러닝 = 설명변수를 스스로 만드는 모형** — 비선형 g가 핵심(선형이면 “새로운 게 아무것도 없다”), 마지막 층은 선형회귀. 대가는 해석의 어려움(XAI). 10.1
11. **정규화는 하나의 원리** — early stopping·입력 noise·augmentation·slow learning·dropout — “결과적으로 loss function을 regularization하는 것” (ridge와 연결). 10.8
12. **딥러닝이 늘 이기지는 않는다** — tabular 데이터, 낮은 SNR, 작은 표본에서는 전통 모형과 접전 — Occam’s razor. 10.6
13. **FWER vs FDR — Ch13의 결론** — “필요한 얘기는 FDR과 FWER 정도의 개념.” FWER = 하나라도 잘못 기각할 확률(Bonferroni: p × m), FDR = 기각한 것 중 틀린 비율(BH). 유전체 연구의 역사: FWER → FDR → FWER → 5×10⁻⁸. 13.2 13.3 13.5
14. **p-value는 귀무가설 하에서** — p-value를 구하는 분포 = 귀무가설 하의 통계량 분포. bootstrap 꼬리 확률은 “100% 틀린” 방법, 귀무분포가 필요하면 permutation. 13.1 13.6

#### 교수님 말투로 보는 우선순위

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

#### 교수님이 수업 중 던진 질문 — 스스로 답해 보기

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

**semi-parametric**. Cox PH의 h0(t)는 형태를 정하지 않고(비모수), $e^{x\beta}$는 모수적 → 분포 가정이 없어 robust. 11.7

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

### 공식 요약 & 자주 틀리는 포인트

세 챕터의 핵심 식만 모았습니다. 각 카드의 의미를 말로 설명할 수 있으면 합격선입니다. (인쇄하면 이 부분이 한 장짜리 정리본이 됩니다)

#### Ch10 Deep Learning

###### 단일 은닉층 신경망

$$
f(X)=\beta_0+\sum_{k=1}^{K}\beta_k\,g\Big(w_{k0}+\sum_{j=1}^{p}w_{kj}X_j\Big)
$$

g 선형 → X의 선형모형으로 붕괴

###### 활성화 함수

$$
\text{sigmoid } g(z)=\frac{1}{1+e^{-z}},\qquad \text{ReLU } g(z)=\max(0,z)
$$

###### Softmax & cross-entropy

$$
f_m(X)=\frac{e^{Z_m}}{\sum_{\ell}e^{Z_\ell}},\qquad -\sum_i\sum_m y_{im}\log f_m(x_i)
$$

###### 파라미터 수 (완전연결)

$$
(p+1)K_1+(K_1+1)K_2+(K_2+1)M
$$

MNIST 784→256→128→10 = 235,146 (+1 = bias)

###### Convolution 출력 크기 · Pooling

$$
\text{output}=\frac{n-f}{s}+1
$$

2×2 max pool → 가로·세로 1/2 (원소 1/4), locational invariance

###### RNN (가중치 공유)

$$
A_{\ell k}=g\Big(w_{k0}+\sum_j w_{kj}X_{\ell j}+\sum_s u_{ks}A_{\ell-1,s}\Big),\quad O_\ell=\beta_0+\sum_k\beta_kA_{\ell k}
$$

###### 경사하강법

$$
\theta^{t+1}\leftarrow\theta^{t}-\rho\,\nabla R(\theta^{t})
$$

ρ = learning rate, 비볼록 → 초기값 따라 local min

###### Backpropagation (chain rule)

$$
\frac{\partial R_i}{\partial\beta_k}=-(y_i-f)\,g(z_{ik}),\qquad \frac{\partial R_i}{\partial w_{kj}}=-(y_i-f)\,\beta_k\,g'(z_{ik})\,x_{ij}
$$

###### SGD · Dropout

$$
\text{epoch}=\frac{n}{\text{minibatch}}\ \text{updates},\qquad \text{dropout 보정}=\frac{1}{1-\phi}
$$

60,000/128 ≈ 469. dropout·augmentation·early stopping ≈ ridge

#### Ch11 Survival Analysis

###### 관측 데이터 (n × 2)

$$
Y=\min(T,C),\qquad \delta=1(T\le C)
$$

δ=1 사건 관측, δ=0 censored (T > Y)

###### 생존함수 · 위험함수

$$
S(t)=\Pr(T\gt t),\qquad h(t)=\lim_{\Delta t\to0}\frac{\Pr(t\lt T\le t+\Delta t\mid T\gt t)}{\Delta t}
$$

###### f, S, h 관계

$$
h(t)=\frac{f(t)}{S(t)},\qquad S(t)=\exp\Big(-\int_0^t h(u)\,du\Big)
$$

상수 hazard λ → S(t)=e−λt, 중앙값 ln2/λ

###### Kaplan–Meier

$$
\hat S(d_k)=\prod_{j=1}^{k}\frac{r_j-q_j}{r_j}
$$

r = risk set 크기, q = 사망 수. censoring은 곡선을 떨어뜨리지 않음

###### Log-rank 통계량

$$
W=\frac{\sum_k\big(q_{1k}-\frac{q_k}{r_k}r_{1k}\big)}{\sqrt{\sum_k\frac{q_k(r_{1k}/r_k)(1-r_{1k}/r_k)(r_k-q_k)}{r_k-1}}}\ \approx N(0,1)
$$

###### Cox PH 모형

$$
h(t\mid x)=h_0(t)\exp\Big(\sum_j x_j\beta_j\Big),\qquad \mathrm{HR}=e^{\beta}
$$

절편 없음 (h₀에 흡수), semi-parametric, HR은 t와 무관

###### Cox의 생존곡선

$$
S(t\mid x)=S_0(t)^{\exp(x\beta)}
$$

PH 성립 → 생존곡선이 교차하지 않음

###### Partial likelihood

$$
PL(\beta)=\prod_{i:\delta_i=1}\frac{\exp(x_i\beta)}{\sum_{i':y_{i'}\ge y_i}\exp(x_{i'}\beta)}
$$

h₀(yᵢ)가 분자·분모에서 소거. 동점: Breslow / Efron(기본) / Exact

###### 검정·신뢰구간

$$
z=\frac{\hat\beta}{\mathrm{SE}},\quad \text{Wald}=z^2,\quad 95\%\ \text{CI for HR}=e^{\hat\beta\pm1.96\,\mathrm{SE}}
$$

LRT ≈ Wald ≈ Score (점근 동치), Score = log-rank (단일 이진 x)

###### 정규화 Cox

$$
-\log PL(\beta)+\lambda P(\beta)
$$

lasso Σ|β|, ridge Σβ². glmnet(family="cox"), CV는 fold 크게

###### Harrell's C-index

$$
C=\frac{\sum_{y_i\gt y_{i'}}I(\hat\eta_{i'}\gt\hat\eta_i)\,\delta_{i'}}{\sum_{y_i\gt y_{i'}}\delta_{i'}}
$$

먼저 사건(δ=1) 난 쪽의 위험점수가 더 높은 쌍의 비율. 0.5 = 무작위

###### Weibull형 (모수적 대안, 칠판)

$$
h_0(t)=\alpha t^{\gamma}\ \Rightarrow\ h(t\mid x)=\alpha t^{\gamma}e^{x\beta}
$$

h₀를 지정 → 맞으면 효율적, 틀리면 편향 (trade-off)

#### Ch13 Multiple Testing

###### Two-sample t

$$
T=\frac{\hat\mu_t-\hat\mu_c}{s\sqrt{\frac{1}{n_t}+\frac{1}{n_c}}}
$$

T=2.33 → 양측 p ≈ 0.02

###### FWER

$$
\mathrm{FWER}=\Pr(V\ge1)=1-(1-\alpha)^m\ \ (\text{독립, 모든 }H_0\text{ 참})
$$

α=0.05: m=10 → 0.40, m=20 → 0.64, m=100 → 0.99

###### Bonferroni

$$
\text{reject } H_{0j}\ \text{if}\ p_j\lt\frac{\alpha}{m}\ \Rightarrow\ \mathrm{FWER}\le\alpha
$$

###### Holm (step-down)

$$
L=\min\Big\{j:\ p_{(j)}\gt\frac{\alpha}{m+1-j}\Big\},\ \ \text{reject } p_j\lt p_{(L)}
$$

###### FDR

$$
\mathrm{FDR}=E\Big(\frac{V}{R}\Big)
$$

기각한 것 중 거짓의 (기대) 비율

###### Benjamini–Hochberg (step-up)

$$
L=\max\Big\{j:\ p_{(j)}\lt\frac{qj}{m}\Big\},\ \ \text{reject } p_j\le p_{(L)}
$$

###### Permutation p-value

$$
p=\frac{1}{B}\sum_{b=1}^{B}1\big(|T^{*b}|\ge|T|\big)
$$

###### GWAS genome-wide significance

$$
\frac{0.05}{10^{6}}=5\times10^{-8}
$$

≈ 100만 개 독립 검정에 대한 Bonferroni

#### ⚠️ 자주 틀리는 포인트

| 헷갈리는 것 | 정확히는 |
| --- | --- |
| hazard = 확률? | 아니다. **순간 위험률(rate)** — 1보다 클 수 있음. $h(t)\Delta t$ 가 근사 확률. |
| censored 관측은 KM 곡선을 떨어뜨린다? | 아니다. 사망 시점에서만 떨어짐. censoring은 **이후 risk set에서 빠질 뿐**. |
| S(20)를 "20개월 넘게 관측된 비율"로? | censored를 사망 취급 → **과소추정** (55% vs KM 71%). |
| Cox 모형의 절편 | 없다 — baseline hazard $h_0(t)$에 흡수. |
| HR = 2 이면 사망확률 2배? | 매 순간의 **hazard가 2배**. 생존확률은 $S_0(t)^2$. |
| log-rank와 Cox score test | 단일 이진 공변량이면 **정확히 같음**. LRT·Wald는 점근적으로 같음. |
| Cox에서 LOOCV | held-out에 risk set이 없어 partial likelihood 계산 불가 → **큰 fold**, C-index·deviance로 평가. |
| C-index에서 censored가 먼저인 쌍 | 비교 불가 → 제외 ($\delta_{i'}=1$인 쌍만). |
| p-value = H₀가 참일 확률? | 아니다. **H₀가 참이라는 가정 하에서** 이만큼 극단적인 결과가 나올 확률. |
| Holm과 BH의 L | Holm = **min**(처음 실패에서 멈춤, step-down), BH = **max**(기준선 아래 가장 큰 j, step-up). |
| Bonferroni vs Holm | 둘 다 FWER ≤ α, Holm이 항상 같거나 더 많이 기각 → Holm이 낫다. |
| FWER vs FDR | FWER = 하나라도 틀릴 확률(엄격), FDR = 기각 중 틀린 비율(관대, 탐색용). |
| Dropout 보정 | 남은 가중치 × $1/(1-\phi)$. |
| Data augmentation | noise는 **x에만**, y(라벨)는 그대로. |
| g가 선형인 신경망 | 층을 쌓아도 **선형모형**. |

PRACTICE · 손으로 풀어 보기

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
