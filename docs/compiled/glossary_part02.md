<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 용어 정리 모음 (학기 용어집) (2/3)

> 원본: `docs/week*/study_guide_*.md` · 변환 방식: compiled · 생성일: 2026-12-14 · 12개 차시
> [◀ 이전 부분](glossary_part01.md) · [다음 부분 ▶](glossary_part03.md) · [주차 인덱스](../../INDEX.md) · [전체 인덱스](../../INDEX.md)
> AI용 전체 URL — 이전 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/glossary_part01.md · 다음 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/glossary_part03.md · 허브 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt

---
## 7차시 (2026-10-14) — Cross-Validation 완결(k-fold·LOOCV 지름길·1-SE 규칙·올바른 CV) · Model Selection(subset selection·Cp/AIC/BIC/adjR²·AIC vs BIC 철학) · 축소법 시작(능형회귀·라쏘)

_출처: [study_guide_summary_part01.md](../week07_20261014/study_guide_summary_part01.md) · [주차 인덱스](../week07_20261014/README.md)_

### 4. 용어 정리

| 용어 | 뜻 | 관련 슬라이드 |
| --- | --- | --- |
| training error / test error(훈련오차 /검정오차) | 학습에 쓴 자료로 잰 오차(과소추정) / 학습에 쓰지 않은 새 관측의 평균 오차 | V03 |
| model assessment / model selection(모형 평가 / 모형 선택) | 고른 모형의 성능(값) 추정 / 후보 중 고르기(최솟값의 위치) — CV의 두 용도 | V01, V07, V17 |
| validation(hold-out) set approach(검증셋 접근) | 무작위로 한 번 나눠 검증셋 오차로 검정오차를 추정 | V04–V08 |
| k-fold cross-validation, fold | K조각으로 나눠 하나씩 떼어 평가를 K번; fold = 한 조각 | V09–V11 |
| CV (K), C k, n k, MSE k _ _ _ _ | Σ(n k/n)·MSE k; C k = k번째 조각의 관측 번호, n k = 그 크기, _ _ _ _ MSE k = 그 조각의 평균제곱오차 _ | V10, 판서 18:49 |
| LOOCV(leave-one-out CV) | K = n — 한 점씩 빼고 n번 적합; 분할의 무작위성이 없음 | V12–V13 |
| leverage hᵢ / hat matrix H | H = X(XᵀX)⁻¹Xᵀ의 대각원소(1/n ~ 1); LOOCV 지름길의 분모 1 − hᵢ | V14 |
| randomness / seed | 분할(fold 배정)의 무작위성 / 난수의 시작값 — 같은 seed라도 섞는 대상이 다르면 분할이 달라짐 | V08, V12, 3 장 발표 |
| bias–variance trade-off of K | (교재) K↑ 편향↓·분산↑·계산↑, K = 5·10이 절충 | V14 |


| 용어 | 뜻 | 관련 슬라이드 |
| --- | --- | --- |
| Err k(오분류율) _ | Σ I(yᵢ ≠ ŷᵢ)/n k i∈C _k _ | V18 |
| ŜE(CV K) _ | fold 오차의 표준편차 — fold 간 상관 때문에 엄밀히 타당하지 않음 | V18 |
| one-standard-error rule(1-SE 규칙) | 최솟값 + 1 SE 이내에서 가장 단순한 모형을 고름 | V18, M23 |
| Bayes decision boundary / Bayes error rate | 참 분포를 알 때의 최적 경계 / 그때의 오류율(예: 0.133) — 어떤 분류기도 못 내려가는 하한 | V19 |
| high-dimensional data(고차원 자료) | p ≫ n(자료 행렬이 옆으로 긺); 아래로 길면 표본이 많은 자료, 둘 다 크면 빅데이터 | V23, 노트 p.12 |
| information leakage / selection bias | 평가 자료의 정보가 학습(변수 선별 포함)에 새어 들어감 / 그 결과 오류 추정이 낙관적으로 치우침 | V23 |
| nested CV | 바깥 CV는 평가, 안쪽 CV는 선별·튜닝 — 계산량이 K배로 늘어남 | V23 |
| feature selection = variable selection ⊂ model selection | 변수 고르기; model selection은 함수 형태(X vs X²)까지 포함 | M04 |
| null model M₀ / full model M p _ | 예측변수 없음(ŷ = ȳ) / 모든 변수 포함 | M07, M13 |
| best subset selection | 2ᵖ개 모형을 모두 적합; 제약형으로는 Σ I(βⱼ ≠ 0) ≤ s(ℓ0) | M07, M34 |
| forward / backward stepwise selection | 영모형에서 하나씩 추가 / 완전모형에서 하나씩 제거 — 모형 수 1 + p(p+1)/2 | M10–M13 |
| RSS / TSS / R² | Σ(yᵢ − ŷᵢ)² / Σ(yᵢ − ȳ)² / 1 − RSS/TSS — 크기가 다른 모형의 비교에 쓰면 안 됨 | M08, M14, 판서 20:25 |
| predictive R² | 검정 자료에서 계산한 R² — 교수님 비추천("그냥 AIC랑 BIC") | M14 |
| Mallows' Cp | (1/n)(RSS + 2dσ̂²); 가우시안 오차 전용 — "쓰지 말아주세요" | M18 |
| AIC(Akaike information criterion) | −2logL + 2d; KL 발산에 근거한 예측 기준 | M18, 판서 20:25 |
| BIC(Bayesian IC) = SIC(Schwarz IC) | −2logL + (log n)·d; 참 모형 식별(일치성) 기준 | M16, M19, 판서 20:25 |
| goodness of fit / penalty term | −2logL(적합도 항) / 2d 또는 (log n)d(복잡도 벌점 항) | M18 |
| d(모수의 개수) | 추정한 모수의 수(절편 포함, 정규모형이면 σ²도) — 같은 비교 안에서는 일관되게 셈 | M18, 판서 20:25 |
| Kullback–Leibler divergence | 참 분포 f와 모형 g의 차이 E f[log f − log g]; 최소화 ⇔ 새 자료의 기 _ 대 로그가능도 최대화 → AIC | M05, 노트 p.15 |
| consistency(일치성) / efficiency(효율성) | n → ∞에서 참 모형을 고를 확률 → 1(BIC) / 참 모형이 없을 때 예측 손실 최소(AIC) | M05 |
| adjusted R² | 1 − [RSS/(n−d−1)]/[TSS/(n−1)] — 클수록 좋음, 벌점이 가장 약함 | M20 |
| Jacobian | 변수변환 때 밀도에 곱해지는 ∣dz/dy∣(z = log y면 1/y) — AIC 비교 시 2Σlog yᵢ 보정 | M21 |
| lognormal / gamma distribution | 양수·오른쪽 꼬리 분포 — log y가 정규 / 감마 GLM; 모양이 비슷해 같은 척도의 AIC도 비슷해야 정상 | M21 |
| shrinkage / regularization(축소 / 정칙화·규제) | 계수를 0 쪽으로 당겨 분산을 줄이는 기법; '정규화' 번역은 "단어가 올바르진 않습니다"(교수님) | M24–M25 |
| constrained optimization /Lagrangian | 영역 안에서의 최소화 / 제약식에 λ를 곱해 목적함수에 붙여 제약 없는 문제로 바꾸는 방법 | M25–M26, 판서 21:11 |
| ridge regression(능형회귀) | RSS + λΣβⱼ²(ℓ2 벌점) ⇔ Σβⱼ² ≤ C(원·구) | M26–M28 |


| 용어 | 뜻 | 관련 슬라이드 |
| --- | --- | --- |
| lasso | RSS + λΣ∣βⱼ∣(ℓ1 벌점) ⇔ Σ∣βⱼ∣ ≤ s(마름모); Least Absolute Shrinkage and Selection Operator, 카우보이의 올가미 | M31–M35 |
| ℓ1 norm / ℓ2 norm | ‖β‖₁ = Σ∣βⱼ∣ / ‖β‖₂ = √(Σβⱼ²) | M28, M31 |
| tuning parameter λ(hyper-parameter) / budget s(C) | 적합도와 벌점의 균형을 정하는 값 — CV로 고름 / 제약의 크기(클수록 λ가 작음) | M26–M27, M37 |
| penalized likelihood / penalized regression | 로그가능도(또는 RSS)에 벌점을 더한 목적함수 — regularized regression과 같은 말 | M26 |
| solution path(해 경로) | λ에 따른 계수 곡선 — ridge는 0에 점근, lasso는 0에 닿아 머묾 | M28, M33 |
| standardization / scale equivariance | 변수를 표준편차 1로 맞춤 / 최소제곱은 단위를 바꿔도 Xⱼβ̂ⱼ가 불변 — ridge·lasso는 아님 | M29 |
| sparse model / soft-thresholding | 계수 대부분이 0인 모형 / sign(y)·max(∣y∣ − λ/2, 0) — X = I일 때의 lasso 해 | M32, M34 |
| elastic net / bridge | ℓ1·ℓ2 혼합 벌점(꼭짓점은 뾰족, 변은 볼록) / (AI 보충) Σ∣βⱼ∣^q 꼴로 일반화한 벌점 | M25, M53 |
| dimension reduction / PCR / PLS | M < p개 선형결합으로 회귀 / 주성분을 비지도로 / 반응을 반영한 방향을 지도로 | M40–M52 |


## 8차시 (2026-10-21) — AIC·BIC 유도(KL 발산·Laplace 근사) · 능형회귀·라쏘 심화(해 경로·표준화·sparse·oracle·soft thresholding) · elastic net·bridge·fused lasso · LLM으로 능형·라쏘 돌릴 때 시험 주의 (Ch7 자료 배포)

_출처: [study_guide_summary_part01.md](../week08_20261022/study_guide_summary_part01.md) · [주차 인덱스](../week08_20261022/README.md)_

### 4. 용어 정리

| 용어 | 뜻 | 관련 슬라이드 |
| --- | --- | --- |
| best subset / forward·backward stepwise selection | 2ᵖ개 모형을 모두 적합 / 영모형에서 하나씩 추가·완전모형에서 하나씩 제거(모형 수 1 + p(p+1)/2, backward는 n > p 필요) | M07–M13 |
| 훈련오차 / 검정오차 | 적합에 쓴 자료의 오차(과소추정) / 새 자료에서의 오차 — RSS·R²는 훈련오차라 크기가 다른 모형 비교에 부적합 | M14 |
| 간접 추정 / 직접 추정 | 훈련오차에 벌점을 더해 보정(Cp·AIC·BIC·adjusted R²) / 검증셋·교차검증으로 직접 | M15 |
| RSS · TSS · R² | Σ(yᵢ − ŷᵢ)² · Σ(yᵢ − ȳ)² · 1 − RSS/TSS | M08, M14, M20 |
| Mallows' Cp | (1/n)(RSS + 2dσ̂²) — 가우시안 선형모형에서 AIC와 비례 | M18 |
| AIC(Akaike information criterion) | −2ℓ(θ̂) + 2p(= −2log L + 2d); 새 자료의 기대 로그가능도(기대 KL)의 추정(Akaike, 1973) | M18, AB04–AB11 |
| BIC(= SIC, Schwarz) | −2ℓ(θ̂) + p·log n; −2 × log 주변가능도의 O(1) 근사(Schwarz, 1978) | M19, AB12–AB16 |
| TIC(Takeuchi IC) | −2ℓ(θ̂) + 2tr(Ĵ⁻¹Î) — 오지정을 허용한 일반 편향을 그대로 쓴 기준 | AB10 |
| AICc | AIC + 2p(p + 1)/(n − p − 1) — 소표본(n/p < 40) 보정 | AB10 |
| adjusted R² | 1 − [RSS/(n − d − 1)]/[TSS/(n − 1)], 클수록 좋음; ≈ (RSS/n)(1 + d/n) 이라 모수당 벌점 ≈ 1 | M20, 판서 18:44 |


| 용어 | 뜻 | 관련 슬라이드 |
| --- | --- | --- |
| d · p(모수의 개수) | 추정한 모수 수 — 슬라이드 M18–M19는 d, AB 덱은 p | M18, AB10 |
| σ̂²(오차분산 추정치) | Cp·BIC 식에 들어가고 AIC의 가능도 안에 숨어 있음; p ≫ n이면 Σ(yᵢ − ŷᵢ)²/n ≃ 0 | M21, 판서 18:44 |
| CV error · ŷ₋ᵢ | (1/n)ΣLoss(yᵢ, ŷ₋ᵢ) — ŷ₋ᵢ는 i(또는 그 fold)를 빼고 적합한 모형의 예측; σ²·d가 필요 없음 | M21, 판서 18:44 |
| one-standard-error rule | CV 최솟값 + 1 SE 이내의 모형 중 가장 단순한 모형을 고름 | M23 |
| 참 밀도 g / 후보 모형 f(·∣θ) /오지정 | 자료를 낳은 미지의 분포 / 모수족 / g가 모수족 안에 없는 경우(AIC 유도는 허용) | AB03 |
| KL 발산(Kullback–Leibler divergence) | KL(g‖f θ) = E g[log g] − E g[log f θ] ≥ 0, g = f일 때만 0; 비대칭이 _ _ _ _ 라 거리가 아닌 '발산' | AB03, 판서 18:59 |
| 의사 참값 θ₀(pseudo-true parameter) | arg min KL(g‖f θ) = arg max E g[log f(Z ∣ θ)] — 모형 안에서 g에 _ _ 가장 가까운 점, 오지정이어도 MLE가 수렴하는 곳 | AB03 |
| 목표량 η | E Y E Z[log f(Z ∣ θ̂(Y))] — MLE로 적합한 모형이 평균적으로 새 자료 _ _ 를 얼마나 잘 예측하나 | AB05 |
| 낙관 편향 b | E Y[ℓ(θ̂)] − nη > 0 ≈ tr(J⁻¹I) — "y를 두 번 쓴다"_ | AB05, AB09 |
| 정보행렬 J · I | J = −E[∂²log f/∂θ∂θᵀ] = 곡률(기대 헤시안), I = E[s sᵀ] = 점수의 분산 — 둘 다 θ₀에서 평가 | AB06 |
| 정보 항등식 | 모형이 맞으면 I = J → tr(J⁻¹I) = p — "이 하나의 항등식이 '2p'가 나오는 곳" | AB06 |
| 샌드위치 분산 | √n(θ̂ − θ₀) → N(0, J⁻¹IJ⁻¹)(White, 1982) — 모형이 맞으면 J⁻¹ | AB06 |
| 2차 테일러 전개 | 1차 항은 최대점에서 0, 2차 항 O(1)이 편향을 만들고 3차 이상은 n → ∞에서 사라짐 | AB07–AB09 |
| 사후 모형확률 / 주변가능도 | P(M k ∣ y) ∝ p(y ∣ M k)π(M k) / p(y ∣ M) = ∫f(y ∣ θ)π(θ)dθ — _ _ _ 사전 모형확률을 같게 주면 주변가능도만 비교 | AB13 |
| Laplace 근사 | h(θ) = ℓ(θ) + log π(θ)를 최빈값 주위에서 2차 전개 → ∫ ≈ exp{h(θ̃)} (2π)^(p/2)∣A∣^(−1/2), A ≈ nĴ, ∣nĴ∣ = nᵖ∣Ĵ∣ | AB14–AB15 |
| 베이즈 인자(Bayes factor) | BF₁₂ = p(y ∣ M₁)/p(y ∣ M₂), log BF₁₂ ≈ −½(BIC₁ − BIC₂) | AB16 |
| 일치성 / 효율성 | 참 모형이 후보에 있을 때 그것을 확률 → 1로 고름(BIC) / 참 모형이 없을 때 예측 손실을 점근적으로 최소화(AIC) | M05, AB16–AB17 |
| 상대적 기준(relative criterion) | AIC 값 자체는 의미가 없고 같은 자료의 모형 간 차이만 의미 — 후보가 garbage면 결과도 garbage | AB10 |
| 축소(shrinkage) / 정칙화 (regularization) | 계수를 0 쪽으로 당겨 분산을 크게 줄이는 기법(대가는 편향) | M24–M25 |
| 조절모수 λ(tuning parameter = hyperparameter) | RSS와 벌점의 상대적 영향을 정하는 값 — 모형을 기술하는 모수가 아니라 "연구자의 마음"; CV(또는 AIC·BIC)로 고름 | M26–M27, M37, 판서 19:24 |
| 예산 S(s) | 제약의 크기 — S가 클수록 대응하는 λ가 작음 | M34, 판서 19:24 |
| 라그랑지안(Lagrangian) | L(β, λ) = Loss + λ(P(β) − S); λ를 고정하면 −λS는 상수 → 제약 문제를 벌점 문제로 바꿈 | M26, 판서 19:24 |
| 벌점항(shrinkage penalty) /penalized = regularized regression | 손실 뒤에 더하는 λΣβⱼ² 등 / 그런 회귀의 두 이름 | M27, 판서 19:54 |
| 등고선(contour) | RSS 값이 같은 β들의 모임 — β̂ 중심의 타원; 처음 제약 영역에 닿는 점이 해 | M26, M35 |


| 용어 | 뜻 | 관련 슬라이드 |
| --- | --- | --- |
| 능형회귀(ridge) / 능형 추정량 | RSS + λΣβⱼ² ⟺ Σβⱼ² ≤ s(원); β̂ᴿ = (XᵀX + λI)⁻¹XᵀY | M26–M29, 판서 19:54 |
| 라쏘(lasso) | RSS + λΣ∣βⱼ∣ ⟺ Σ∣βⱼ∣ ≤ s(마름모); Least Absolute Shrinkage and Selection Operator — 일부 계수가 정확히 0 | M31–M35 |
| ℓ1 노름 / ℓ2 노름 | ‖β‖₁ = Σ∣βⱼ∣ / ‖β‖₂ = √(Σβⱼ²) | M28, M31 |
| 해 경로(solution path) | λ에 따른 β̂ⱼ(λ) 곡선 — 능형은 0에 점근, 라쏘는 0에 닿아 머묾 | M28, M33 |
| 척도 동변성(scale equivariance) | Xⱼ를 c배 하면 β̂ⱼ는 1/c배, Xⱼβ̂ⱼ 불변 — OLS는 성립, 능형·라쏘는 깨짐 | M29, 노트 p.12 |
| 표준화 / 표준화 계수 | x̃ᵢⱼ = xᵢⱼ / √((1/n)Σᵢ(xᵢⱼ − x̄ⱼ)²) / 표준편차 1만큼 변할 때의 효과 | M28–M29 |
| 가변수(dummy variable) | 범주형 변수를 0/1 열로 바꿔 넣음 — "Fair하게 넣도록" | M29 |
| soft thresholding | sgn(y)(∣y∣ − λ/2)₊ — λ/2만큼 0 쪽으로 옮기고 [−λ/2, λ/2]는 0으로 자름 | M34, 판서 20:47 |
| sparse / dense | 소수의 계수만 0이 아님 / 거의 모든 계수가 작게 0이 아님 | M31, 판서 20:20 |
| oracle property | 참으로 0이 아닌 변수를 미리 안 것처럼(선택 일치성 + 점근 효율) 행동하는 성질 | M31 |
| adaptive lasso | 변수마다 벌점 가중치 1/∣β̂ⱼ(초기)∣^γ를 주어 oracle property를 갖게 한 라쏘(AI 보충) | M31 |
| elastic net | 칠판 RSS + λ(αΣ∣βⱼ∣ + (1 − α)Σβⱼ²) / 슬라이드 ‖y − Xβ‖² + λ₂‖β‖² + λ₁‖β‖₁ | M31, OP04–OP05, 판서 20:25 |
| grouping effect | 상관이 큰 변수들이 비슷한 계수를 나눠 가짐: ∣β̂ᵢ − β̂ⱼ∣/∣y∣ ≤ (√2/λ₂)√(1 − ρᵢⱼ) | OP06 |
| group lasso | 변수 묶음을 미리 알 때 묶음째 0으로 만들거나 함께 선택 | OP03 |
| bridge 벌점 | λΣ∣βⱼ∣^q(0 < q < 1) — 오목한 별 모양 영역, 선택은 더 강하지만 비볼록 | M39, 판서 20:34·20:37 |
| 볼록집합 / 볼록성(convexity) | 안의 두 점을 이은 선분이 집합 안에 있음 / 볼록 목적함수는 국소 최솟값 = 전역 최솟값 | M39 |
| generalized lasso | ½‖y − Xβ‖²₂ + λ‖Dβ‖₁(Tibshirani & Taylor, 2011) | OP08 |
| 벌점 행렬 D | 연구자가 정하는 행렬 — I면 표준 라쏘, 1차 차분이면 1-d fused, 간선 행렬이면 2-d fused | OP08–OP11, 판서 20:54 |
| fused lasso(1-d / 2-d) | 이웃 차이 ∣βᵢ₊₁ − βᵢ∣ 또는 간선 차이 ∣βᵢ − βⱼ∣에 ℓ1 벌점 → 계단 (점프)·덩어리(군집)로 융합 | OP09–OP12, 판서 20:56–21:01 |
| trend filtering | 차분 차수로 일반화한 방법 — 1차 차분(0차 trend filtering) = 1-d fused lasso, 2차 차분 = 구간별 직선 | OP10 |
| 부호 제약 회귀(sign-constrained) / 가능 집합 C | C = {β : cₖβₖ ≥ 0 for some k} 위에서 OLS·능형·라쏘를 푸는 것(C-Ridge, C-Lasso, C-EN) | OP18–OP20 |
| LUR(land-use regression, 토지 이용회귀) | 땅의 쓰임새(녹지·공장·도로 등) 변수로 대기오염 농도를 예측하는 환경역학 모형 | OP17 |
| λ min / λ 1se _ _ | CV 오차가 최소인 λ / 그 1 SE 안에서 가장 큰 λ(더 단순한 모형) — glmnet의 coef·predict 기본은 lambda.1se | M23, M37 |
| R glmnet · cv.glmnet 인자 | alpha(1 = 라쏘, 0 = 능형, 사이 = elastic net), lambda(λ 격자), standardize = TRUE(기본), nfolds(기본 10), foldid, family = "binomial" | M29, M37, 6장 6-7 |


| 용어 | 뜻 | 관련 슬라이드 |
| --- | --- | --- |
| scikit-learn 인자 | alpha = λ(벌점 크기), l1 ratio = 섞는 비율, RidgeCV 기본 alphas (0.1, _ 1, 10), LassoCV 기본 cv = 5, LogisticRegression 기본 C = 1(= 1/λ, ℓ2 벌점), 표준화는 StandardScaler | 6장 6-7 |


## 9차시 (2026-11-04) — 6.3 차원축소(PCA·PCR·PLS)와 6장 정리 · Ch7 Moving Beyond Linearity 도입(다항회귀 → 구간 다항식 → 스플라인 → 평활 스플라인) · 기말 형식(면담) 고심 발언

_출처: [study_guide_summary_part01.md](../week09_20261104/study_guide_summary_part01.md) · [주차 인덱스](../week09_20261104/README.md)_

### 4. 용어 정리

| 용어 | 뜻 | 출처 |
|---|---|---|
| 차원축소 (dimension reduction) | 예측변수를 M < p개의 선형결합으로 바꾼 뒤 그 위에서 회귀 | M40–M43 |
| 종합점수·지수 (composite score, index) Z_m | Σⱼ φ_mj X_j — 노트의 "종합점수", 녹음의 IQ 예 | M42, 노트 p.40 |
| 적재값 (loadings) φ_mj, α | 선형결합의 가중치. PCA에서는 Σⱼ φ_mj² = 1 | M42, M44 |
| 주성분 점수 (PC scores) z_im | 각 관측의 성분 값 = 적재값과 (중심화된) 변수의 내적 | M45–M47 |
| 정사영 (orthogonal projection) | 점에서 직선(α 축)으로 수직으로 내린 위치. ‖α‖ = 1이면 좌표 = αᵀx | 판서 18:50 |
| 공분산행렬 Σ | Var(X) — 대각선은 분산, 나머지는 공분산. Var(αᵀX) = αᵀΣα | M44, 판서 18:53 |
| 라그랑주 승수법 | 제약 최적화를 L = 목적함수 − λ × (제약식)의 미분 = 0으로 푸는 방법. PCA에서 Σα = λα | 판서 18:59, [추가] |
| 고유값·고유벡터 (eigenvalue·eigenvector) | Σα = λα를 만족하는 λ와 α. PCA = 공분산행렬의 고유분해 | 녹음 20:25·23:53 |
| 설명 비율 (PVE) | λ_k / (λ₁ + ⋯ + λ_p). 누적 90%는 rule of thumb | 녹음 26:20 |
| scree plot | 고유값(또는 PVE)을 성분 순서대로 그린 그림 — 앞에서 뚝 떨어지면 차원축소가 잘 됨 | [추가] |
| 표준화 (normalize, standardize) | 평균 0·표준편차 1로 변환 — 단위 영향 제거, 상관행렬의 PCA와 같음 | 녹음 27:10–29:43, 교재 p.236 |
| 잠재변수 (latent variable) | 관측되지 않지만 여러 변수를 함께 만들어 내는 요인 — 있으면 변수 간 상관이 높다 | 녹음 30:40 |
| 주성분회귀 (PCR) | 처음 M개 주성분으로 OLS. 비지도 방향, 변수 선택 아님, 릿지와 가까움 | M44, M49 |
| 부분최소제곱 (PLS) | Y와의 공분산을 반영한 지도 방식 방향으로 OLS. 다음 방향은 잔차로 반복 | M50–M52 |
| 지도 / 비지도 (supervised / unsupervised) | 방향을 정할 때 Y를 쓰느냐 — PCA는 비지도, PLS는 지도 | M50–M51 |
| 목적함수 / 손실함수 (objective / loss function) | 방법이 최소화·최대화하는 함수. 알고리즘은 그것을 계산하는 절차일 뿐 | 녹음 40:50–43:14 |
| 화학계량학 (chemometrics) | 분광 신호처럼 변수가 매우 많은 화학 자료의 분석 분야 — PLS가 많이 쓰임 | 녹음 38:18, 교재 p.238 |
| 희소 (sparse) / 조밀 (dense) | 소수 변수만 효과 / 많은 변수가 작은 효과 — 각각 라쏘 / 릿지가 유리 | M53, 녹음 43:53–44:21 |
| 오라클 모형 (oracle) | 참 변수를 미리 알고 그것만 넣은 모형 — 라쏘 성능의 비교 기준 | 녹음 44:46, [추가] |
| 다항회귀 (polynomial regression) | yᵢ = β₀ + β₁xᵢ + ⋯ + β_d xᵢᵈ + εᵢ — 전역 함수지만 여전히 선형모형 | B703 |
| 계단함수 (step function) | X를 구간으로 잘라 구간마다 상수(가변수) — `cut()` | B705–B706 |
| 매듭 (knot) ξ_k | 구간별 다항식이 바뀌는 점 | B707–B711, 녹음 53:18 |
| 절단 거듭제곱 기저 (truncated power basis) | (x − ξ)₊³ = max(0, x − ξ)³ — 매듭에서 2계 도함수까지 연속인 3차 스플라인을 만든다 | B708 |
| 자연 스플라인 (natural spline) | 경계 매듭 바깥에서 선형인 3차 스플라인 — 꼬리가 안정, 자유도 K | B709–B711 |
| 평활 스플라인 (smoothing spline) | RSS + λ∫g″(t)²dt 최소화 — 모든 xᵢ에 매듭, 매끄러움은 λ로 조절 | B712–B714, 녹음 55:05 |
| 유효 자유도 df_λ | tr(S_λ) = Σᵢ{S_λ}ᵢᵢ — λ가 커질수록 n에서 2로 | B713, 교재 p.278 |
| 국소회귀 (local regression, loess)와 span | 목표점 근처만 가중해 선형 적합을 반복 — span s = k/n이 조절모수 | B715 |
| 일반화 가법 모형 (GAM)과 역적합 (backfitting) | 변수별 비선형 함수의 합. `s()`·`lo()` 항은 하나씩 번갈아 다시 맞추는 역적합으로 적합, 로지스틱 GAM도 가능 | B716–B718 |


## 10차시 (2026-11-11) — Ch7 Moving Beyond Linearity(다항·계단·스플라인·평활 스플라인·국소회귀·GAM) · BKMR · DLM/DLNM · GAM 실습(mgcv) · Ch8 트리 기반 방법(트리·가지치기·배깅·RF·부스팅)

_출처: [study_guide_summary_part01.md](../week10_20261111/study_guide_summary_part01.md) · [주차 인덱스](../week10_20261111/README.md)_

### [Claude 정리] 용어집

| 용어 | 뜻 |
| --- | --- |
| 기저함수 (basis function) | $x$를 변환한 새 변수들. 이들의 선형결합으로 비선형 함수를 표현 |
| knot / cut point | 구간을 나누는 점 |
| 절단 거듭제곱 기저 | $(x-\xi)^3_+$: $\xi$ 오른쪽에서만 살아 있는 3차 함수 |
| 자연 스플라인 | 경계 knot 밖에서 선형인 3차 스플라인 |
| 평활 스플라인 | 모든 $x_i$를 knot으로 두고 굴곡 벌점 $\lambda\int g''^2$로 수축한 스플라인 |
| 유효자유도 (edf) | 평활행렬의 대각합 $\operatorname{tr}(S_\lambda)$. 벌점 모형의 복잡도 |
| span | 국소회귀에서 이웃으로 쓰는 데이터 비율 |
| GAM | $g(\mu)=\beta_0+\sum f_j(x_j)$ 형태의 가법 비선형 모형 |
| REML | mgcv가 평활모수 $\lambda$를 자동 추정하는 기본 방법 중 하나 |
| 등방성 평활 `s(x1,x2)` | 모든 방향으로 같은 매끄러움을 가정. 같은 단위 변수용 |
| 텐서곱 평활 `te(x1,x2)` | 변수별 기저를 곱해 만듦. 단위가 다른 변수용 |
| k-index | `gam.check()` 지표. 1보다 작고 p가 작으면 잔차 패턴 존재 |
| 과대산포 | 분산 > 평균. 포아송 대신 음이항 고려 |
| 혼합물 노출 | 여러 물질에 동시에 노출되는 상황 |
| 커널 | 두 관측치의 유사도 함수. 예: 가우시안 커널 |
| 가우시안 과정 | 함수에 대한 정규분포 사전분포. $\mathbf h\sim N(0,\tau K)$ |
| spike-and-slab | 0의 점질량(spike)과 퍼진 분포(slab)를 섞은 변수선택용 사전분포 |
| PIP | 사후포함확률. 노출(그룹)이 모형에 포함된 사후 비율 |
| 계층적 변수선택 | 그룹 PIP + 그룹 내 조건부 PIP |
| 지연효과 (lag) | 노출 효과가 이후 여러 날에 걸쳐 나타남 |
| cross-basis | 노출 기저와 lag 기저의 텐서곱으로 만든 설명변수 |
| 재귀적 이진 분할 | 하향식·탐욕적으로 공간을 둘씩 나누는 트리 성장 방법 |
| 잎 노드 (terminal node) | 더 나뉘지 않는 마지막 영역. 예측값 = 영역 평균(다수 클래스) |
| 비용-복잡도 가지치기 | RSS $+\alpha\vert T\vert $ 기준으로 큰 트리를 잘라 부분 트리를 고름 |
| 지니 지수 / 교차엔트로피 | 노드 순도 측정. 작을수록 한 클래스에 몰림 |
| 배깅 | 부트스트랩 표본마다 트리를 만들어 평균(다수결) |
| OOB | 부트스트랩에 뽑히지 않은 약 1/3 관측치. 검증용 오차 추정 |
| 랜덤포레스트 | 분할마다 무작위 $m$개 변수만 후보로 하여 트리를 탈상관 |
| 부스팅 | 잔차에 작은 트리를 순차적으로 맞추고 수축해 더함 |
| 변수 중요도 | 해당 변수 분할로 줄어든 RSS(지니)의 트리 평균 |
| 정형(tabular) 데이터 | 행 = 관측치, 열 = 변수인 엑셀형 데이터 |


## 12차시 (2026-11-25) — SVM 2부(primal → dual, 내적만 필요한 이유, KKT, 커널 트릭, 다중클래스, hinge loss + ridge) · Ch10 딥러닝(신경망·CNN·RNN·SGD·double descent) · Dropout·입력 잡음 = ridge 증명

_출처: [study_guide_summary_part01.md](../week12_20261125/study_guide_summary_part01.md) · [주차 인덱스](../week12_20261125/README.md)_

### 4-6. 플래시카드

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
