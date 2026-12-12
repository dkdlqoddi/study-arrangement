<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 기말 프롬프트 북 (P0 세션 설정·템플릿·F1~F45·코드·면접관 모드·AI 사용 리포트) (2/2)

> 원본: `tools/content/final_prompt_book.md` · 변환 방식: manual · 생성일: 2026-12-12
> [◀ 이전 부분](final_prompt_book_part01.md) · [주차 인덱스](../../INDEX.md) · [전체 인덱스](../../INDEX.md)

---
### 3. 실습형(코드) 프롬프트 세트 — P6

AI에게 분석을 맡길 때 교수님이 강조한 것: **"너 튜닝 어떻게 했어?"를 꼭 묻고, CV 오차 최솟값이 격자 경계에서 나왔는지 본다**(11차시 §1.13, 녹음2 47:06). 아래 프롬프트에는 그 점검 항목이 들어 있다. 출력 끝의 확인 목록을 보고, 빠진 것이 있으면 P7로 다시 감사시킨다.

##### P6-1 자연 스플라인·평활 스플라인과 CV — R 코드 프롬프트
```
R로 ISLR2 패키지의 Wage 자료(wage ~ age)에 비선형 회귀를 적합하는 코드를 짜 줘.
1) library(splines). lm(wage ~ ns(age, df = d))를 d = 1~10에 대해 10-fold CV로 비교해 줘(set.seed(1)로 fold 고정). CV 오차 곡선과 최적 d를 보여 주고, 최적 d가 격자 끝(1 또는 10)이면 격자를 넓혀 다시 해 줘.
2) 최적 d의 with(Wage, ns(age, df = d))에 대해 attr(…, "knots")로 내부 매듭 위치(분위수)를, attr(…, "Boundary.knots")로 경계 매듭을 출력해 줘. bs(age, df = 6)도 같은 방식으로 매듭을 출력하고, bs()는 내부 매듭 df − 3개, ns()는 df − 1개인지 확인해 줘.
3) poly(age, 14)와 ns(age, df = 14)를 같은 복잡도로 맞춰 적합하고, 양 끝(18세·80세 근처)의 적합값과 95% 신뢰대를 한 그림에 비교해 줘.
4) smooth.spline(age, wage, df = 16)과 smooth.spline(age, wage, cv = TRUE)를 적합해 각각의 df와 lambda를 출력하고 두 곡선을 겹쳐 그려 줘. cv = TRUE가 LOOCV이고 기본값(cv = FALSE)은 GCV라는 점을 주석으로 밝혀 줘. 같은 나이 값이 여러 번 나와서 경고가 뜨면 그 의미도 설명해 줘.
5) 결과 해석: 어떤 df를 고를지, 두 곡선이 비슷할 때 단순한 모형을 고르는 이유를 3줄로.
```
- 점검 항목: ★ CV 최적값이 격자 끝인지(끝이면 격자 확장) ★ set.seed로 fold 고정(재현성) ★ ns()·bs()의 df는 절편 제외 — 내부 매듭 수가 df − 1, df − 3인지 ★ smooth.spline 기본은 GCV, 교재의 df 6.8은 cv = TRUE(LOOCV) ★ 매듭이 분위수(33.8, 42, 51세)에 놓였는지 attr로 확인 ★ poly()는 기본이 직교다항식(raw = FALSE)이라 계수는 달라도 적합값은 같음

##### P6-2 mgcv로 계수형 결과 GAM — R 코드 프롬프트
```
R의 mgcv로 gamair 패키지의 chicago 자료(일별 사망자 수 death)를 분석하는 코드를 짜 줘.
목적: 대기오염(pm10median, o3median, so2median)과 기온(tmpd)이 일별 사망에 주는 영향을, 시간에 따른 계절·추세(time)를 통제하고 추정.
1) pm25median은 빼고 나머지 변수의 결측 행을 제거(행 수 출력). mean(death)와 var(death)를 비교해 과대산포 여부를 판단.
2) gam(death ~ s(time, k = 50) + pm10median + o3median + so2median + tmpd, family = poisson, method = "REML")을 적합하고 gam.check() 결과의 k′, edf, k-index, p-value를 표로 정리. edf가 k′에 가까우면 k를 늘려(예: 200) 다시 점검.
3) 오염물질·기온을 모두 s()로 바꾼 모형, 오존×기온 상호작용 모형을 적합. 두 변수는 단위가 다르므로 s(o3median, tmpd)가 아니라 te(o3median, tmpd, k = c(15, 8))를 쓰고 그 이유를 주석으로.
4) family = nb로 음이항 GAM을 적합하고, 지금까지의 모든 모형을 AIC(df 포함)로 한 표에 비교. 모든 모형이 같은 행(같은 자료)으로 적합됐는지 확인.
5) 최종 모형의 summary에서 평활항별 edf·p-value와 평활모수 λ(sp)를 표로 정리하고, edf ≈ 1인 항은 선형항으로 바꿀지 판단. plot(…, pages = 1)로 평활항 그림.
6) 해석: 기온–사망 곡선의 모양, 유의한 항과 유의하지 않은 항(p-value를 표에서 직접 읽어서), 남은 이상값(사망 > 200인 날)의 특징.
```
- 점검 항목: ★ k는 상한, 실제 복잡도는 edf — edf ≈ k′면 k가 너무 작음 ★ 단위가 다른 두 변수에 s(x1, x2)를 쓰지 않았는지(te()) ★ family 인자(poisson/nb)와 method = "REML" 명시 ★ AIC 비교는 같은 자료·같은 Y에서만 ★ summary 문구가 아니라 표의 p-value로 판단(o3·so2는 p ≈ 0.21·0.22) ★ 결측 처리 후 n = 4841인지 확인 ★ 난수를 쓰는 단계(자료 분할·시뮬레이션)가 있으면 set.seed

##### P6-3 pls 패키지로 PCR·PLS — R 코드 프롬프트
```
R의 pls 패키지로 ISLR2의 Hitters 자료(Salary 예측, 결측 제거)에 PCR과 PLS를 적합하는 코드를 짜 줘.
1) set.seed(1). 자료를 훈련/시험으로 반씩 나눠 줘.
2) pcr(Salary ~ ., data = 훈련, scale = TRUE, validation = "CV")와 plsr(같은 인자)를 적합하고 validationplot(fit, val.type = "MSEP")로 성분 수 M별 CV 오차를 그려 줘. summary()의 "% variance explained"(X 행과 Salary 행)를 표로.
3) CV 오차가 최소인 M을 각각 고르고(최솟값이 격자 끝, 곧 전체 성분 수면 표시), 그 M으로 시험 MSE를 계산. 같은 분할로 최소제곱·릿지·라쏘(glmnet, CV로 λ)의 시험 MSE와 한 표로 비교.
4) scale = FALSE로 다시 적합해 첫 주성분 가중치(loadings)가 어떻게 바뀌는지 보여 주고, 왜 그런지(단위가 큰 변수가 분산을 독점) 설명.
5) PCR 첫 성분이 X 분산은 많이 설명해도 Salary 분산은 적게 설명할 수 있는 이유와, PLS 첫 방향이 Cov(X, Y)에 비례한다는 점을 2~3줄로 설명.
```
- 점검 항목: ★ scale = TRUE 명시(pls::pcr·plsr 기본값은 FALSE) ★ validation = "CV"는 무작위 분할이라 seed 고정 ★ CV 최적 M이 전체 성분 수(19)면 차원축소 이득이 없다는 뜻(Credit 자료처럼) ★ 시험 MSE는 M을 고른 뒤 한 번만 계산 ★ % variance explained의 X 행과 Y 행을 구분 ★ glmnet은 기본으로 내부 표준화(standardize = TRUE) — 비교 조건 확인

##### P6-4 트리·랜덤포레스트·부스팅 — R 코드 프롬프트
```
너는 R로 분석하는 통계 조교다. 아래 순서대로 실행 가능한 R 코드 한 덩어리와 결과 해석을 줘.
- 패키지: MASS, tree, rpart, randomForest, gbm, pROC. 난수를 쓰는 단계마다 set.seed(2026).
- 자료: MASS::Pima.tr(학습 200명), MASS::Pima.te(검정 332명), 반응 type(No/Yes, factor), 설명변수 7개.
- 검정 자료는 튜닝에 절대 쓰지 말고 마지막 비교에만 써.

1) 단일 분류 트리
 - tree::tree(type ~ ., data = Pima.tr)로 키운 뒤 cv.tree(fit, FUN = prune.misclass, K = 10)의 size별 CV 오분류 수를 표와 그림으로.
 - CV 최소 size(동률이면 작은 쪽)로 prune.misclass(fit, best = size) → 트리 그림, 검정 오류율.
 - 같은 일을 rpart로: rpart(type ~ ., data = Pima.tr, method = "class", cp = 0, xval = 10) → printcp(), plotcp() → xerror 최소 cp와 1-SE cp로 각각 prune(). rpart의 기본 cp = 0.01이 이미 성장을 멈춘다는 점과 cp와 교재 α의 관계를 한 줄씩 설명해.
2) 랜덤포레스트(randomForest)
 - mtry = 1:7 각각 ntree = 1000, importance = TRUE로 적합. 마지막 OOB 오류 err.rate[ntree, "OOB"]와, 미리 고정한 10개 fold로 계산한 10-fold CV 오류를 한 표로. mtry = 7은 배깅이라고 표시해.
 - 최적 mtry가 격자 끝(1 또는 7)이면 그렇다고 명시해.
 - plot(fit)로 트리 수에 따른 OOB 오류가 평평해지는지 보여 줘.
 - importance(fit, type = 1)(순열, MeanDecreaseAccuracy)와 type = 2(MeanDecreaseGini)를 나란히 보여 주고 순위 차이를 설명해.
3) 부스팅(gbm)
 - 반응을 0/1 숫자 y01 = as.numeric(type == "Yes")로 바꾸고 distribution = "bernoulli". 원래 type 열은 설명변수에서 반드시 빼.
 - interaction.depth ∈ {1, 2, 3} × shrinkage ∈ {0.1, 0.01, 0.001}, n.trees = 5000, cv.folds = 10, n.minobsinnode = 10. bag.fraction 값을 명시해(기본 0.5면 그렇다고 쓰기).
 - 조합마다 gbm.perf(fit, method = "cv")의 최적 트리 수와 그때의 CV deviance를 표로. 최적 트리 수가 n.trees 상한(5000)에 붙으면 n.trees를 늘려 다시 돌려.
 - 최적 조합의 summary(fit, n.trees = best)(상대 영향력).
4) 비교: 로지스틱 회귀(glm), 가지치기 트리, 랜덤포레스트, 부스팅의 검정 오류율과 AUC(pROC)를 한 표로.
5) 'AI 사용 리포트'용 5줄 요약: 모형별 튜닝 범위, CV 최적값, 격자 경계 여부, 검정 성능. "변수 중요도는 예측 기여도이지 인과 효과가 아니다"라는 문장을 꼭 넣어.
```
- 점검 항목: ★ 검정 자료(Pima.te)는 마지막 한 번만 — 가지치기·mtry·부스팅 튜닝은 CV·OOB로 ★ 가지치기: 분류면 cv.tree(FUN = prune.misclass)(기본 prune.tree는 deviance 기준), size별 CV 곡선에서 최소 또는 1-SE; rpart는 cp = 0으로 크게 키운 뒤 xerror로 prune — 기본 cp = 0.01은 이미 덜 자란 트리(cp는 α를 뿌리 노드 오차로 나눈 척도화 값) ★ RF: mtry 격자가 1~p 전체를 덮는가, 최적이 끝이면 보고; ntree는 OOB 곡선이 평평해질 만큼(≥ 500) — "트리를 늘려서 과적합"이라는 해석은 틀림; OOB와 CV가 다르면 CV를 더 신뢰 ★ 부스팅: 최적 트리 수가 n.trees 상한에 붙었나(= 격자 경계) → 늘려 재실행; shrinkage를 줄였으면 트리 수도 늘렸나; gbm.perf는 method = "cv"("OOB"는 최적 트리 수를 과소추정하는 경향); 기본 bag.fraction = 0.5는 무작위 하위표본이라 seed에 따라 결과가 조금씩 다름(교재 알고리즘과 같게 하려면 1) ★ 누수: y01을 만든 뒤 원래 type 열을 설명변수에 남기면 오류율 ≈ 0 — 반드시 제거 ★ 중요도: importance = TRUE를 줘야 순열 중요도가 계산됨, 순열·Gini 순위가 다를 수 있음, 인과 해석 금지 ★ 리포트에 튜닝 범위·CV 표(곡선)를 남겨 "튜닝을 어떻게 했어?"에 답할 수 있게

##### P6-5 SVM(e1071) — R 코드 프롬프트
```
너는 R로 분석하는 통계 조교다. e1071 패키지로 서포트 벡터 분류를 하고 해석해 줘. 난수를 쓰는 단계마다 set.seed(2026).
자료: MASS::Pima.tr(학습), MASS::Pima.te(검정), 반응 type(factor). 검정 자료는 튜닝에 쓰지 마.
0) 코드 전에 한 줄씩 답해 줘: (a) svm()의 cost는 ISLR 교재의 budget C와 같은 방향인가 반대인가, (b) svm()의 scale 기본값과 그것이 하는 일, (c) kernel·cost·gamma·degree·coef0의 기본값, (d) e1071의 polynomial·radial 커널 식.
1) 선형 SVC: tune(svm, type ~ ., data = Pima.tr, kernel = "linear", ranges = list(cost = 10^seq(-3, 2, by = 0.5))) → cost별 CV 오류 곡선(로그 x축)과, cost별로 다시 적합한 모형의 support vector 수(tot.nSV) 표. cost가 커질 때 margin과 SV 수가 어떻게 변하는지 교재의 C와 비교해 설명해.
2) radial SVM: tune(svm, type ~ ., data = Pima.tr, kernel = "radial", ranges = list(cost = 2^(-3:9), gamma = 2^(-12:1)), tunecontrol = tune.control(cross = 10)). CV 오류를 cost × gamma 히트맵으로 보여 주고, 최적 (cost, gamma)가 격자 가장자리 행·열에 있으면 그 방향으로 격자를 넓혀 다시 튜닝해. 최종 격자와 최적값을 표로.
3) polynomial 커널: 교재식 (1 + <x, x'>)^d와 같게 gamma = 1, coef0 = 1로 두고 degree ∈ {2, 3} × cost 격자를 튜닝.
4) 검정 자료에서 세 SVM과 로지스틱 회귀(glm)의 오류율을 비교하고, predict(..., decision.values = TRUE)의 점수로 ROC·AUC(pROC)를 그려 줘. 점수 열 이름(예: "No/Yes")으로 부호 방향을 확인해. radial의 학습 ROC와 검정 ROC를 함께 그려 gamma가 큰 모형의 과적합을 보여 줘.
5) 'AI 사용 리포트'용 요약: 격자 범위, 최적값, 경계 여부, cost 방향 주의 한 줄.
```
- 점검 항목: ★ cost 방향: e1071 cost·scikit-learn C = 침범 한 단위의 벌점(min ½‖w‖² + cost·∑ξᵢ) → 클수록 margin 좁고 SV 적고 과적합 쪽; ISLR의 budget C는 반대(클수록 넓다) — 답안에 어느 C인지 먼저 밝히기 ★ 표준화: svm()은 기본 scale = TRUE로 x(회귀면 y도)를 평균 0·분산 1로 내부 표준화하고 그 값을 예측에도 적용 — 거리 기반 radial에 필수, scale = FALSE면 단위가 큰 변수가 거리를 지배; scikit-learn SVC는 표준화하지 않으므로 make_pipeline(StandardScaler(), SVC()) 안에서 GridSearchCV ★ 격자 경계: 최적 cost·gamma가 가장자리면 범위 확장 후 재튜닝, 히트맵·최종 격자를 리포트에 ★ 반응은 factor(숫자면 회귀 eps-regression으로 돌아감); tune()은 기본 10-fold CV — seed 고정 ★ 커널 식 확인: e1071 polynomial = (γ⟨u, v⟩ + coef0)^degree(기본 degree = 3, coef0 = 0, γ = 1/변수 수) → 교재식과 다름; radial = exp(−γ‖u − v‖²)는 교재와 같음 ★ 학습 ROC로 γ를 고르지 말 것(Heart γ = 10⁻¹ 과적합); AUC가 0.5보다 작으면 점수 부호(열 이름)를 의심; 확률이 필요하면 probability = TRUE(내부 보정) 또는 로지스틱 ★ 다중클래스면 e1071은 OVO(쌍별 투표)

##### P6-6 생존분석 — R 코드 프롬프트 (KM·log-rank·Cox·PH 점검·정규화 Cox·C-index)
```
너는 생존분석 실습 조교다. R(survival, glmnet, ISLR2 패키지)로 아래를 순서대로 해 줘. 단계마다 ① 코드 ② 출력에서 읽어야 할 숫자 ③ 해석 한 줄을 써 줘. 모르는 옵션은 추측하지 말고 함수 도움말을 근거로 밝혀 줘.
0) 검산용 장난감 자료:
   time <- c(2, 3, 5, 5, 7, 7, 10, 12); status <- c(1, 0, 1, 1, 1, 0, 1, 0)
   group <- factor(c("B", "B", "A", "B", "B", "A", "A", "A"))
   - survfit(Surv(time, status) ~ 1)의 summary로 KM 표(시점, n.risk, n.event, survival)와 중앙 생존시간
   - survdiff(Surv(time, status) ~ group)로 log-rank의 O, E, 카이제곱
   - coxph(Surv(time, status) ~ group)를 ties = "efron"과 ties = "exact"로 각각 적합해 Score (logrank) test를 survdiff의 카이제곱과 비교
1) ISLR2::BrainCancer: status 코딩(1 = 사망)과 변수별 결측 수를 먼저 보고해 줘.
2) 성별 KM 곡선(신뢰구간 포함)과 전체 KM의 S(20).
3) survdiff로 성별 log-rank 검정.
4) coxph(Surv(time, status) ~ sex + diagnosis + loc + ki + gtv + stereo): 계수, exp(coef) = HR, 95% CI를 표로. 분석에 쓰인 n과 사건 수, ki와 diagnosis HG glioma의 HR 해석.
5) cox.zph(fit)로 PH 가정 점검(전체·변수별 p와 그림)과 해석.
6) survfit(fit, newdata = ...)로 ki 60과 90인 환자(나머지 변수는 같게)의 예측 생존곡선을 비교해 그려 줘.
7) 정규화 Cox: 결측을 뺀 같은 행으로 x <- model.matrix(~ sex + diagnosis + loc + ki + gtv + stereo, data)[, -1], y <- Surv(time, status). set.seed(1); cv.glmnet(x, y, family = "cox", type.measure = "C", nfolds = 5). foldid를 직접 만들어 fold별 사건 수를 출력하고, lambda.min·lambda.1se와 선택된 계수, CV C-index를 보고해 줘. λ가 격자 끝이면 알려 줘.
8) summary(fit)의 Concordance와 concordance(fit)를 보고하고, 학습 자료로 잰 C-index가 왜 낙관적인지 한 줄로 설명해 줘.
```
- 점검 항목: ★status 코딩 — Surv(time, status)는 1 = 사건, 0 = censored. 자료가 1 = 생존(censored)으로 되어 있으면 결과가 통째로 뒤집힌다 ★장난감 자료 검산: KM 0.875 → 0.583 → 0.4375 → 0.219, 중앙값 7, t = 7의 n.risk = 4(7+ 포함); survdiff A군 O = 2, E ≈ 3.58, B군 O = 3, E ≈ 1.42, 카이제곱 ≈ 3.16(p ≈ 0.075) — 다르면 AI 코드의 time·status·group 입력을 의심 ★동점 함정: t = 5에 사망이 2건이라 coxph 기본(Efron)의 Score test는 약 3.0으로 survdiff 3.16과 조금 다르고, ties = "exact"면 3.16으로 같아진다(동점이 없으면 원래 같다 — 파이썬으로 계산해 확인한 값이니 R 출력으로 재확인) ★Cox 출력에는 절편이 없다(h₀에 흡수). exp(coef) = HR, CI는 exp(β̂ ± 1.96SE), 결측 때문에 n이 88보다 작아졌는지 확인 ★cox.zph가 유의하면 PH 위배 의심 — 생존곡선 교차와 함께 보고, 층화·시간의존 계수 같은 대안은 [일반] 지식이므로 AI에게 근거를 요구 ★glmnet: x는 수치 행렬(가변수화), y는 Surv, set.seed, fold마다 사건이 충분해야 하므로 LOOCV(nfolds = n) 금지·fold 수를 줄여 fold를 크게, 선택 λ가 격자 끝이면 범위 확대(중간고사 때와 같은 함정) ★C-index는 0.5 = 무작위, 학습 자료 C는 낙관적이라 CV·검증 자료 C로 비교, 먼저 끝난 쪽이 censored인 쌍은 제외된다는 정의 확인 ★HR을 인과 효과로 쓰지 말고 예측 생존곡선으로 보고. Uno's C 등 새 지표를 쓰면 어떤 함수·가중을 썼는지 AI에게 문서 근거를 묻는다 ★리포트에 프롬프트 2~3개, 장난감 자료 검산 결과, 자료와 대조한 숫자(Ŝ(20) ≈ 0.71, 성별 log-rank p ≈ 0.2, ki HR 0.95, HG glioma HR ≈ 8.6)를 적는다

##### P6-7 다중검정 — R 코드 프롬프트 (Bonferroni·Holm·BH·permutation p-value)
```
너는 통계 실습 조교다. R로 아래를 해 줘. 단계마다 코드, 결과, 해석 한 줄.
1) p <- c(0.027, 0.001, 0.62, 0.030, 0.008, 0.20, 0.004, 0.041); alpha = q = 0.05, m = 8.
   p.adjust(p, "bonferroni"), p.adjust(p, "holm"), p.adjust(p, "BH")를 구하고 각각 0.05 미만 개수, 그리고 보정 없이 p < 0.05인 개수를 세 줘.
2) 정렬된 표를 만들어 줘: j, p(j), alpha/m, alpha/(m + 1 − j), q*j/m, 각 방법의 판정. Holm의 L(처음 실패한 j)과 BH의 L(기준 아래인 가장 큰 j)을 직접 구하는 함수를 짜서 p.adjust 결과와 같은지 확인해 줘.
3) permutation p-value: set.seed(1); x <- rnorm(8, mean = 0.8); y <- rnorm(8). 두 표본 t 통계량 T를 구하고, 라벨을 B = 10000번 비복원으로 섞어 |T*| >= |T|의 비율로 양측 p를 계산해 t.test의 이론 p와 비교해 줘.
4) 같은 자료로 부트스트랩 분포의 꼬리 확률을 p-value처럼 쓰면 왜 틀리는지 설명만 해 줘(그 계산은 하지 마).
5) (Python이면) statsmodels.stats.multitest.multipletests의 method = "bonferroni", "holm", "fdr_bh"로 1)을 재현해 줘.
```
- 점검 항목: ★기각 수가 보정 없음 6, Bonferroni 2, Holm 3, BH 5인지(F43·F44 손계산과 일치) — 다르면 정렬·부등호(< vs ≤)·m을 잘못 쓴 것 ★p.adjust는 보정된 p를 원래 순서로 돌려준다 — 정렬된 표와 섞지 말 것, 판정은 보정 p < 0.05 ★BH는 step-up: 4번째 0.027이 자기 기준 0.025를 넘어도 L = 5라서 기각되는지, BH 보정 p가 0.054 → 0.048로 내려오는지 확인 ★Holm은 step-down: 처음 실패(0.027 > 0.01)에서 멈추는지 ★permutation은 sample()로 라벨을 비복원 재배치 — 복원추출이면 부트스트랩이다. 양측이면 |T|, set.seed, B는 충분히 크게, p = 0이 나오면 [일반] (1 + 개수)/(B + 1)로 보고 ★AI가 부트스트랩 꼬리로 p-value를 만들면 거부 — p-value는 귀무분포에서("100% 틀린" 방법) ★리포트에 FWER와 FDR 중 무엇을 통제했는지, BH의 가정(독립·약한 양의 의존)을 적는다

### 4. AI 사용 리포트 템플릿 (AI 허용 시험이면 해답지와 함께)

중간고사 공지의 요구는 "주로 쓴 프롬프트 2~3개 + AI 사용 방식 + 결과"였다(8차시 요약본 §5-0). 기말에도 AI를 허용한다면 같은 형식일 가능성이 높다(ETL 확인). 아래는 교수님 점검 항목이 드러나도록 만든 한 가지 형식이다.

```
AI 사용 리포트 — 문항 [n]
1. 도구: ChatGPT Edu([모델/모드], 코드 실행 기능 [사용/미사용])
2. 주로 쓴 프롬프트 (원문 핵심)
   P-1: "[예: 랜덤포레스트를 mtry = 1~p 전체, ntree 500으로 적합하고 OOB 오차와 5-fold CV 오차를 mtry별로 그려 줘. seed 1.]"
   P-2: "[예: 부스팅 최적 학습률이 격자 끝(0.1)이야. 0.001~0.3으로 넓히고 n.trees 5000까지 CV 곡선을 다시 보여 줘.]"
   P-3: "[예: 이 해석을 수업 자료(11차시 §1.12)와 대조해, 변수 중요도를 인과로 쓴 문장이 있는지 확인해 줘.]"
3. AI 출력에서 확인한 것: 목적함수([손실 + 벌점]) · 조절모수 격자 [범위]와 CV 곡선([안쪽 최소 / 격자 끝]) · 선택값 = [값] · 표준화 [예/아니오] · seed [값]
4. 고친 것: [예: e1071 cost를 ISLR의 C로 착각한 해석을 바로잡음 / 기본 격자가 좁아 넓힘 / δ 코딩(사건 = 1) 오류 수정]
5. 내가 직접 판단한 것: [예: 변수 중요도 1위 변수를 원인이라 쓰지 않고 '예측 기여'로 서술 / PH 가정 위반 변수를 층화]
6. 참고한 수업 자료: [N차시 §x.y] (허브 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt)
```

### 5. 문제 상황별 대처

| 상황 | 대처 |
|---|---|
| ChatGPT가 URL을 열지 않거나 "접근할 수 없다"고 함 | 웹 검색/브라우징을 켠 새 대화에서 P0 재전송. 그래도 안 되면 「기말 예상 질문」 12절의 raw URL을 직접 주거나, GitHub에서 해당 절을 복사해 붙여 넣고 "이 자료만 근거로 답해" |
| 긴 문서의 앞부분만 읽고 답함 | "그 문서의 §11.4 절부터 끝까지 다시 읽고 답해" — 파트가 나뉜 문서는 허브에 (k/n)으로 적힌 다른 파트 URL을 지정 |
| "자료에 없음"이 잦음 | 키워드 색인 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms-topics.txt (1~11절: 기초~생존분석)과 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms-topics-2.txt (12절~: 다중검정 등)를 주고 "키워드 행의 URL을 열어"라고 지시, 또는 차시를 직접 지정 |
| 10차시 내용을 못 찾음 | 10차시 학습자료는 절 번호가 없다 → 허브 3절의 10차시 파트 목록에서 슬라이드 제목(예: "평활 스플라인")이 있는 파트 URL을 직접 준다 |
| 수식이 깨져 나옴 | "수식을 유니코드(β̂, λ, ∑)로 다시 써 줘" 또는 LaTeX로 다시 쓰게 함 |
| 목적함수 없이 알고리즘만 설명함 | "그 방법이 무엇을 최소화·최대화하는지 식으로 먼저 써 줘(교수님: 목적함수가 100배 중요)" |
| 시간 부족 | 「기말 예상 질문」의 답안 핵심을 그대로 답안 뼈대로 쓰고, P5로 문장만 다듬기 |
| 답이 수업 내용과 달라 보임 | P5로 재검증 + "그 문장의 출처 절을 그대로 인용해" — 인용 못 하면 [일반] 지식이므로 수업 자료 쪽을 따른다 |

### 6. 전날·당일 점검표

- [ ] ETL 공지 확인: 형식(면담/필기), 범위(9~13차시만인지 누적인지 — 누적이면 P0 첫 줄의 "범위 9~13차시"를 "범위 1~13차시(누적)"로 바꿔 보낸다), 장소·시간, AI 사용 허용 여부와 리포트 항목.
- [ ] **면담이면**: 면담 대비 문서 I1~I21 중 「기말 예상 질문」 A급과 같은 주제를 소리 내어 2분씩, P8 면접관 모드로 한 번 실전 연습. 프로젝트에서 쓴 방법의 목적함수·조절모수도 한 문장으로.
- [ ] **AI 허용 필기면**: 랩탑 완충 + 충전기, ChatGPT Edu 로그인·브라우징 확인(P0 한 번 보내 보기), 허브 URL 북마크, 이 문서 P0·3절·4절 템플릿을 메모장에 복사.
- [ ] **AI 없는 필기면**: 「기말 예상 질문」의 유도·계산 문항(PCA 라그랑주, 커널 6차원, 배깅 분산, KM, BH)을 손으로 한 번씩.
- [ ] 채점표 문서로 모의고사 A의 10문항 중 5개 이상 자기 채점, 모의 면담 C 한 번.
