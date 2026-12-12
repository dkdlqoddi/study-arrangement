<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 10차시 학습자료 (HTML 학습자료 변환본) (3/5)

> 원본: `machine_learning_for_health_science/20261111/index.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 619개 · 객관식 0문항 · 플래시카드 0장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 녹음 전사 원문은 비공개로 분리했습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님).
> [◀ 이전 부분](study_guide_summary_part02.md) · [다음 부분 ▶](study_guide_summary_part04.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
#### 36. vbayesGP R 코드

[그림: 슬라이드 BKMR.pdf · 36쪽]

**[Claude 해설]**

패키지: <https://github.com/statjs/vbayesGP>

**[Claude 정리]** 핵심 요약

- **문제의식**: 개별 물질은 기준치 이하여도 혼합 노출은 건강영향을 줄 수 있습니다. 혼합물 분석은 원인 불명, 다중공선성, 모형 구조 근거 부족 때문에 어렵고, **만능 방법은 없습니다**(NIEHS 2015).
- **모형**: $g(\mu_i)=h(z_{i1},\dots,z_{iM})+x_i^T\beta$. 노출은 유연한 함수 $h$로, 교란변수는 선형으로 넣습니다.
- **커널 표현**: $h(z)=\sum_i K(z_i,z)\alpha_i$ (표현자 정리). 가우시안 커널 $K(z,z')=\exp\{-\sum_m r_m(z_m-z'_m)^2\}$.
- **혼합모형 관점**: $\mathbf h\sim N(0,\tau\mathbf K)$ → 커널이 공분산인 랜덤효과.
- **변수선택**: $r_m$에 spike-and-slab → PIP. 계층적 선택은 그룹 PIP + 조건부 PIP(그룹당 하나 선택).
- **결과 해석**: 단변량 곡선, 이변량 곡면, 분위수별 곡선(평행하지 않으면 상호작용), 전체 혼합물 효과.
- **한계**: 큰 데이터에서 매우 느림(MCMC) → 변분 근사(vbayesGP)로 가속.

**[확인 문제]** Claude 출제 · 답은 눌러서 확인

1. BKMR에서 노출 $m$에 대한 $r_m=0$은 무엇을 의미하며, 변수선택과 어떻게 연결되는가?

   **▸ 정답·해설 보기**

   가우시안 커널 $\exp\{-\sum_m r_m(z_m-z'_m)^2\}$에서 $r_m=0$이면 $z_m$이 커널에서 사라져 $h$가 $z_m$에 의존하지 않습니다. 즉 노출 $m$이 효과가 없다는 뜻입니다.
   spike-and-slab 사전분포는 $\delta_m=0$일 때 $r_m$을 0(spike)에, $\delta_m=1$일 때 양수 분포(slab)에 둡니다. MCMC에서 $\delta_m=1$인 비율이 PIP입니다.
2. 커널 머신 회귀가 선형혼합모형으로 표현될 수 있는 이유를 식으로 설명하시오.

   **▸ 정답·해설 보기**

   $y_i=h(z_i)+x_i^T\beta+\epsilon_i$에서 $\mathbf h\sim N(\mathbf 0,\tau\mathbf K)$로 두면 $\mathbf h$는 공분산이 $\tau\mathbf K$인 랜덤효과입니다. 그래서 $\mathbf y\sim N(X\beta,\tau\mathbf K+\sigma^2I)$인 혼합모형이 되고, REML 등 혼합모형 추정법을 쓸 수 있습니다.
3. PredictorResponseBivarLevels 그림에서 곡선들이 평행하지 않다는 것은 무엇을 뜻하는가?

   **▸ 정답·해설 보기**

   한 노출의 노출-반응 곡선 모양이 다른 노출의 수준(분위수)에 따라 달라진다는 뜻이므로 두 노출 사이에 상호작용이 있습니다. 평행하면 상호작용이 없는 가법 관계입니다.
4. BKMR의 장점 3가지와 단점 2가지를 쓰시오.

   **▸ 정답·해설 보기**

   장점: 비선형 노출-반응 모델링, 노출 간 상호작용 모델링, 다중공선성에 강함, PIP로 중요 노출 식별, 혼합물 전체 효과 추정(이 중 3개).
   단점: 대규모 데이터에서 계산 불가 수준으로 느림, PIP 크기가 튜닝 모수에 민감, 겹치는 그룹 불가, 계층적 선택 시 그룹당 한 노출만 선택(이 중 2개).
5. GAM과 BKMR을 '다변량 비선형 함수를 어떻게 다루는가' 관점에서 비교하시오.

   **▸ 정답·해설 보기**

   GAM은 $f(X_1,\dots,X_p)$ 대신 $\sum_j f_j(X_j)$라는 가법 구조를 강제하고, 각 $f_j$를 벌점 스플라인으로 추정합니다. 빠르고 해석이 쉽지만 상호작용은 직접 항을 넣어야 합니다.
   BKMR은 가법을 강제하지 않고 $h(z_1,\dots,z_M)$ 전체를 가우시안 커널(가우시안 과정)로 표현하므로 상호작용과 비선형을 데이터가 정합니다. 대신 계산량이 크고 노출 수가 많으면 어렵습니다.

강의 2 (노트 기록 19:45~) · 녹음 없음

### Distributed Lag Linear and Non-linear Models (DLM/DLNM)

분포지연 (비)선형모형: 노출-지연-반응 · 슬라이드 15장

**[Claude 해설]** 이 파트의 큰 그림

기온이나 미세먼지 같은 노출은 (1) 반응과의 관계가 **비선형**이고(예: 기온-사망 U/J 곡선), (2) 효과가 당일에 끝나지 않고 **며칠에 걸쳐 지연(lag)되어** 나타납니다. DLNM은 이 두 차원, 즉 **노출-반응(exposure-response)**과 **지연-반응(lag-response)**을 하나의 2차원 함수로 동시에 모델링합니다.

핵심 도구는 **cross-basis**입니다. 노출 축의 기저(Ch7의 스플라인)와 지연 축의 기저를 텐서곱으로 결합해, 결국 선형(또는 GLM) 회귀의 설명변수로 넣습니다. Ch7에서 배운 "기저 확장 + 회귀"를 두 축으로 확장한 것입니다.

#### 1. 표지: Distributed Lag Linear and Non-linear Models

[그림: 슬라이드 DLNM_short_version.pdf · 1쪽]

**[Claude 해설]**

분포지연 선형모형(DLM)과 비선형모형(DLNM)을 다룹니다. 주로 기후·대기오염 시계열 연구에서 쓰입니다.

#### 2. 노출-반응 관계는 비선형이다

[그림: 슬라이드 DLNM_short_version.pdf · 2쪽]

**[Claude 해설]**

Curriero et al. (2002): 미국 11개 도시의 기온-사망 상대위험 곡선입니다. 대부분 **U자 또는 J자 모양**이어서, 어느 최적 기온(사망 최저점)보다 춥거나 더울수록 위험이 커집니다. 도시마다(북부 실선, 남부 점선) 최저점 위치가 다른데, 이는 지역 적응을 반영합니다.

직선 하나로는 이 관계를 표현할 수 없으므로 **비선형 모형이 필요**합니다(Ch7의 스플라인).

#### 3. 왜 지연효과(lag)를 보는가

[그림: 슬라이드 DLNM_short_version.pdf · 3쪽]

**[Claude 해설]**

PM10에 대해 지연일(lag 0~4)마다 **따로** 모형을 적합한 단일 지연(single-lag) 상대위험입니다. 효과가 당일(lag 0)만이 아니라 며칠에 걸쳐 나타나고, 어느 lag 하나만 보면 결론이 달라질 수 있습니다. lag 4처럼 RR이 1보다 작아지는 것은 **수확효과(harvesting, 사망 앞당김)**의 가능성으로 해석되기도 합니다(Claude 보충).

그래서 여러 lag을 **한 모형에서 함께** 다루고, 그 합인 **순효과(net/overall effect)**를 봐야 합니다.

**[내 노트]** 20261111_notes.pdf p.21 · 수업 중 타이핑한 원문 (줄바꿈만 이어 붙임)

lag effect에 대해서 말한다.

#### 4. 단일 노출 사건: 전향적 관점 (forward)

[그림: 슬라이드 DLNM_short_version.pdf · 4쪽]

**[Claude 해설]**

시점 $t$에 한 번 노출되면 그 효과가 $t, t+1, \dots, t+L$에 걸쳐 나타나다가 사라집니다(그림의 곡선 = **지연-반응 곡선**). "오늘의 노출이 앞으로 며칠 동안 얼마나 영향을 주나?"라는 관점입니다.

#### 5. 여러 노출 사건: 후향적 관점 (backward)

[그림: 슬라이드 DLNM_short_version.pdf · 5쪽]

**[Claude 해설]**

현실에서는 매일 노출이 있습니다. 시점 $t$의 결과(예: 오늘 사망자 수)는 $t-L,\dots,t-1,t$의 노출 각각이 남긴 효과(노란 점)의 **합**입니다. "오늘의 결과는 과거 며칠의 노출에서 얼마씩 왔나?"라는 관점입니다.

DLM은 이 후향적 관점으로 식을 세우고, 추정된 계수는 전향적 관점(한 번 노출의 지연효과)으로 해석합니다.

**[시험 포인트]** Claude 정리

forward(한 노출 → 미래 여러 시점) vs backward(한 시점 결과 ← 과거 여러 노출). 같은 지연 구조를 두 방향에서 본 것입니다.

#### 6. 분포지연모형(DLM)의 기원과 목적

[그림: 슬라이드 DLNM_short_version.pdf · 6쪽]

**[Claude 해설]**

위험요인과 건강결과의 연관은 지연효과로 특징지어지는 경우가 많습니다. DLM은 계량경제학에서 처음 제안되어 최근 환경역학에 도입되었습니다. 목표는 **최대 지연 $L$까지의 지연 노출들**과 건강결과의 연관을 모델링하는 것입니다.

$$
g(\mu_t)=\alpha+\sum_{\ell=0}^{L}\beta_\ell\,x_{t-\ell}+(\text{교란변수 항})
$$

$\beta_\ell$을 $\ell$의 함수로 보면 **지연-반응 곡선**이고, $\sum_\ell\beta_\ell$이 **누적(전체) 효과**입니다. lag끼리 노출이 강하게 상관되어 있어 $\beta_\ell$을 각각 자유롭게 추정하면 불안정하므로, $\beta_\ell$을 lag의 매끄러운 함수(기저)로 제약하는 **constrained DLM**을 씁니다(Claude 보충).

#### 7. 두 성분의 결합 = DLNM

[그림: 슬라이드 DLNM_short_version.pdf · 7쪽]

**[Claude 해설]**

**노출-반응**(비선형)과 **지연-반응**(지연 구조)을 하나의 틀, 즉 **노출-지연-반응(exposure-lag-response)**으로 결합한 것이 DLNM입니다. 노출-반응이 선형인 특수한 경우가 DLM입니다.

**[시험 포인트]** Claude 정리

DLNM ⊃ DLM. DLM = 노출-반응 선형 + 지연 구조, DLNM = 노출-반응 비선형 + 지연 구조.

#### 8. 섹션: DLNM in practice

[그림: 슬라이드 DLNM_short_version.pdf · 8쪽]

**[Claude 해설]**

R `dlnm` 패키지(Gasparrini)로 실제 적합하는 파트입니다.

#### 9. 노출-지연-반응 곡면과 세 가지 요약

[그림: 슬라이드 DLNM_short_version.pdf · 9쪽]

**[Claude 해설]**

런던 1996-2003 일별 기온-사망 자료의 2차원 곡면입니다(x축 기온, y축 lag, z축 RR). 교수님 설명(내 노트): 낮은 기온에서 사망이 높고, 매우 더울 때는 **짧은 lag에서 매우 빠르게** 증가합니다. 이 곡면은 "5일 전이 더웠다면 오늘 위험은?"과 같은 질문에 답합니다.

곡면을 세 방식으로 잘라서 해석합니다.

- **특정 lag에서의 노출-반응**: 예) lag 0에서 기온에 따른 RR
- **특정 노출값에서의 지연-반응**: 예) 29°C 노출의 lag별 RR
- **전체 누적 노출-반응**: 모든 lag에 걸쳐 합산한 순효과

이런 유연한 2차원 관계를 다루기 위해 **cross-basis 함수**를 씁니다.

**[시험 포인트]** Claude 정리

세 가지 해석 단면(lag별 노출-반응, 노출값별 지연-반응, 누적 노출-반응)을 구분할 수 있어야 합니다.

**[내 노트]** 20261111_notes.pdf p.23 · 수업 중 타이핑한 원문 (줄바꿈만 이어 붙임)

결과적으로 이런 모형을 볼텐데. 낮은 온도에서 사망률 높고 매우 높았을 때 매우 빠르게 증가한다.

5일 전이 더웠으면 어땠는지 보여주는 것이다.

다만, 독특한 것은 x라는 온도 exposure가 있고. 기본적으로 function이 2차라는게 문제이다. 그림같은 것을 유연하게 다루기 위해 cross-basis function이 있다.

#### 10. Cross-basis 함수

[그림: 슬라이드 DLNM_short_version.pdf · 10쪽]

**[Claude 해설]**

$$
s(x_t;\eta)=\sum_{j=1}^{v_x}\sum_{k=1}^{v_\ell}\mathbf r_{tj\cdot}^{T}\,\mathbf c_{\cdot k}\,\eta_{jk}=\mathbf w_{t\cdot}^{T}\eta
$$

- 노출 축: $x$에 $v_x$개의 기저(예: 스플라인)를 적용합니다. $\mathbf r_{tj\cdot}$는 lag $0..L$의 노출 $x_{t-\ell}$에 $j$번째 기저를 적용한 벡터입니다.
- 지연 축: lag $\ell=0..L$에 $v_\ell$개의 기저를 적용합니다. $\mathbf c_{\cdot k}$는 $k$번째 lag 기저 값입니다.
- 둘을 곱해 합친 **$v_x\times v_\ell$개의 새 변수** $\mathbf w_t$를 만들고, 이것을 회귀(보통 준포아송 시계열 GLM)에 넣어 계수 $\eta$를 추정합니다.

교수님 설명(내 노트): 한 축은 lag, 한 축은 기온입니다. 선형모형으로 표현한 뒤 $\eta$에 ridge(벌점)를 넣어 구현하기도 합니다(penalized DLNM). GAM의 벌점 스플라인과 같은 발상입니다.

**[시험 포인트]** Claude 정리

cross-basis 변수 수 = (노출 기저 수) × (lag 기저 수). 결국 **기저 확장 + GLM**입니다.

**[내 노트]** 20261111_notes.pdf p.23 · 수업 중 타이핑한 원문 (줄바꿈만 이어 붙임)

한쪽 축은 lag, 한쪽은 temperature 같은 것. Linear model을 표현한 다음에 wetta에 ridge 넣어서 구현하는 것이다.

#### 11. crosspred(): 예측과 해석

[그림: 슬라이드 DLNM_short_version.pdf · 11쪽]

**[Claude 해설]**

`crosspred()`는 적합된 모형으로 **노출값과 lag의 격자에서 예측(RR)**을 계산해 결과를 해석할 수 있게 합니다.

```
cpo3int <- crosspred(cbo3int, mod1a, at = 0:100, cen = 0)              # 제약 없는 DLM
cpo3spl <- crosspred(cbo3spl, mod1b, at = 0:100, cen = 0, bylag = 0.2) # 스플라인 DLM
plot(cpo3spl, ptype = "slices", var = 10, ...)    # 오존 10 단위 증가의 지연-반응
```

- `cen`: 기준(참조) 노출값. RR은 이 값 대비로 계산됩니다.
- `ptype = "slices", var = 10`: 노출이 10일 때의 **지연-반응 단면**을 그립니다.

#### 12. 지연-반응 함수 비교: 제약 없는 DLM vs 스플라인 DLM

[그림: 슬라이드 DLNM_short_version.pdf · 12쪽]

**[Claude 해설]**

빨간 점(제약 없는 DLM)은 lag마다 계수를 따로 추정해 신뢰구간이 넓고 들쭉날쭉합니다. 파란 곡선(스플라인 DLM)은 lag에 매끄러운 함수를 가정해 **더 정밀한(좁은) 추정**을 줍니다.

해석 예(슬라이드의 "Interpret this result", Claude 해석): 스플라인 DLM에서 오존 10 단위 증가의 RR은 lag 0에서 약 1.0045로 가장 크고, lag 1~4에서 약 1.003을 유지하다가 lag 6~7에 1 근처로 사라집니다. 스플라인 DLM의 회색 신뢰대는 lag 0~5 무렵까지 1 위에 있어 유의하지만, 제약 없는 DLM은 lag 0과 2만 신뢰구간이 1을 벗어납니다. 같은 데이터라도 **지연 구조를 매끄럽게 제약하면 추정이 정밀해진다**는 것이 이 그림의 메시지입니다. 효과가 여러 날에 퍼져 있으므로 lag별 값과 함께 **누적 효과**를 보고하는 것이 좋습니다.

#### 13. DLNM으로 확장: crossbasis() 정의

[그림: 슬라이드 DLNM_short_version.pdf · 13쪽]

**[Claude 해설]**

```
varknots <- equalknots(data$tmean, nk = 2)
lagknots <- logknots(30, nk = 3)
cbtmean <- crossbasis(data$tmean, lag = 30,
                      argvar = list(fun = "bs", degree = 2, knots = varknots),
                      arglag = list(knots = lagknots))
```

- 노출(기온): 2차 B-spline, 내부 knot 2개(범위를 균등 분할) → 기저 4개
- 지연(0~30일): 자연 스플라인(기본값 `ns()`), knot 3개를 **로그 간격**으로 → 절편 포함 기저 5개
- 그래서 출력의 **total df = 4 × 5 = 20**입니다.

로그 간격 knot을 쓰는 이유: 지연효과는 짧은 lag에서 빠르게 변하고 긴 lag에서는 완만하므로 앞쪽에 knot을 촘촘히 둡니다(Claude 보충).

**[시험 포인트]** Claude 정리

summary 출력에서 df 계산(4 × 5 = 20)을 해 볼 수 있어야 합니다.

#### 14. 모형 적합과 3차원 노출-지연-반응 그림

[그림: 슬라이드 DLNM_short_version.pdf · 14쪽]

**[Claude 해설]**

```
mod2 <- update(mod1b, . ~ . - spltmean + cbtmean)   # 기온 항을 cross-basis로 교체
cptmean <- crosspred(cbtmean, mod2, cen = 21, by = 1)
plot(cptmean, xlab = "Temperature (C)", zlab = "RR", phi = 35, theta = 205, ltheta = 170, shade = 0.4)
```

`cen = 21`이므로 **21°C 대비** 상대위험입니다. 고온 쪽은 짧은 lag에서 RR이 치솟고, 저온 쪽은 RR이 작지만 긴 lag까지 이어집니다(더위는 즉각적, 추위는 지연된 효과).

교수님 말씀(내 노트): DLNM은 **기후, 미세먼지 연구**에서 가장 많이 쓰입니다.

**[내 노트]** 20261111_notes.pdf p.25 · 수업 중 타이핑한 원문 (줄바꿈만 이어 붙임)

기후, 미세먼지 모델에 가장 많이 쓰인다.

#### 15. 곡면 자르기: lag별·기온별 단면

[그림: 슬라이드 DLNM_short_version.pdf · 15쪽]

**[Claude 해설]**

```
plot(cptmean, "slices", lag = c(0, 4, 10, 20), var = c(0, 10, 25, 29), col = 3, ylab = "RR")
```

왼쪽 열은 **lag 0, 4, 10, 20에서의 기온-반응 곡선**, 오른쪽 열은 **기온 0, 10, 25, 29°C에서의 지연-반응 곡선**입니다. 슬라이드 9의 세 가지 해석 단면을 실제로 그리는 코드입니다.

**[Claude 정리]** 핵심 요약

- 노출 효과는 **비선형**(노출-반응)이고 **지연**(지연-반응)됩니다. 이 둘을 결합한 2차원 함수가 **노출-지연-반응**입니다.
- **DLM**: $\sum_{\ell=0}^{L}\beta_\ell x_{t-\ell}$. $\beta_\ell$ = 지연-반응, $\sum\beta_\ell$ = 누적 효과. lag 간 상관 때문에 $\beta_\ell$을 매끄러운 함수로 제약합니다.
- **DLNM**: 노출 기저 $v_x$개 × lag 기저 $v_\ell$개의 **cross-basis**를 만들어 GLM에 넣습니다. 필요하면 $\eta$에 벌점을 줍니다.
- **해석**: 특정 lag의 노출-반응, 특정 노출값의 지연-반응, 전체 누적 노출-반응. `crosspred(..., cen=)`의 기준값 대비 RR.
- **R**: `crossbasis()` → `glm()`/`gam()` → `crosspred()` → `plot(..., "slices")`.

**[확인 문제]** Claude 출제 · 답은 눌러서 확인

1. 전향적(forward) 관점과 후향적(backward) 관점의 차이를 설명하시오.

   **▸ 정답·해설 보기**

   전향적 관점은 시점 $t$의 단일 노출이 $t,\dots,t+L$에 걸쳐 주는 효과(지연-반응)를 봅니다. 후향적 관점은 시점 $t$의 결과가 $t-L,\dots,t$의 여러 노출로부터 받은 효과의 합으로 구성된다고 봅니다. DLM은 후향적으로 모형을 세우고 결과를 전향적으로 해석합니다.
2. crossbasis에서 노출 축에 df 4인 스플라인, lag 축에 df 5인 스플라인을 쓰면 모형에 들어가는 cross-basis 변수(계수)는 몇 개인가?

   **▸ 정답·해설 보기**

   $4\times5=20$개입니다. 텐서곱 구조이므로 노출 기저와 lag 기저의 모든 쌍이 변수가 됩니다.
3. 제약 없는(unconstrained) DLM보다 스플라인으로 제약한 DLM이 더 정밀한 이유는?

   **▸ 정답·해설 보기**

   연속된 날의 노출은 서로 강하게 상관되어 lag별 계수를 따로 추정하면 다중공선성 때문에 분산이 큽니다. 지연-반응을 소수의 매끄러운 기저로 표현하면 추정할 모수가 줄고 인접 lag의 정보를 공유하므로 분산이 줄어듭니다.
4. DLNM 결과를 해석할 때 쓰는 세 가지 단면(요약)을 쓰시오.

   **▸ 정답·해설 보기**

   (1) 특정 lag에서의 노출-반응 곡선, (2) 특정 노출값에서의 지연-반응 곡선, (3) 모든 lag에 걸쳐 합산한 전체 누적 노출-반응 곡선입니다.

강의 2 (노트 기록 19:45~) · 녹음 없음

### GAM in practice: the mgcv package

mgcv로 GAM 적합하기: 시카고 대기오염-사망 예제 · 슬라이드 31장

**[Claude 해설]** 이 파트의 큰 그림

Ch7에서 배운 GAM을 R의 **`mgcv`** 패키지(Simon Wood)로 실제 적합하는 실습 자료입니다. 앞부분(1~11)은 `s()`, `te()`, 기저 종류, `k`, AIC 등 **도구 사용법**이고, 뒷부분(12~31)은 시카고 일별 사망 자료로 **모형을 진단하고 고쳐 나가는 과정**입니다.

분석 흐름(시험에 그대로 나오기 좋은 순서): ① $Y$ 분포 확인(포아송 vs 음이항) → ② 관계 탐색, 첫 모형 → ③ `gam.check()`로 진단하고 `k` 늘리기, 평활항 추가, 상호작용(`s(x1,x2)` / `te()`), 분포 변경 → ④ AIC로 모형 선택 → ⑤ `summary()` 해석 → ⑥ 계수·공분산·평활모수 $\lambda$ 확인.

#### 1. GAM: 선형회귀 적합 vs 가법모형 적합

[그림: 슬라이드 gam_ex1_only_en.pdf · 1쪽]

**[Claude 해설]**

$$
g(\mu_i)=A_i\theta+f_1(x_{1i})+f_2(x_{2i})+f_3(x_{3i},x_{4i})+\cdots
$$

- $g(\cdot)$: 연결함수(GLM과 동일), $A_i\theta$: 선형(모수적) 부분, $f_j$: 평활함수. $f_3(x_3,x_4)$처럼 **두 변수 함수(상호작용)**도 넣을 수 있습니다.
- 그림(연도별 총인 수송량): 왼쪽 직선 적합은 초기의 급격한 감소를 놓치지만, 오른쪽 가법모형은 비선형 추세를 따라갑니다. 선형관계가 아닌 예측변수에 $Y$를 더 유연하게 맞출 수 있다는 것이 요점입니다.

교수님 설명(내 노트): GAM 추론은 결국 "합(sum) 형태를 최소화하는" 문제이고 뒤쪽이 penalty인 **정규화 회귀(regularized regression)**입니다.

**[내 노트]** 20261111_notes.pdf p.25 · 수업 중 타이핑한 원문 (줄바꿈만 이어 붙임)

sum 형태. 최소화 시키는 것. Gam에서 추론문제. 뒤 쪽이 penalty. Regulized regression을 하는것이다.

#### 2. GAM의 기저 표현과 벌점 가능도

[그림: 슬라이드 gam_ex1_only_en.pdf · 2쪽]

**[Claude 해설]**

각 평활함수를 기저의 선형결합으로 씁니다: $f_j(x)=\sum_k b_{jk}(x)\alpha_k$ ($b_{jk}$는 $j$번째 함수의 $k$번째 기저). 그러면 **GAM은 GLM과 같은 형태**가 됩니다. 그림은 B-spline(3차) 기저들의 선형결합으로 검은 곡선을 만든 예입니다.

전체 회귀계수 벡터 $\beta$에 대해 **벌점 로그가능도**를 최대화합니다.

$$
l_p(\beta)=l(\beta)-\frac{1}{2\phi}\sum_j\lambda_j\beta^TS_j\beta
$$

$S_j$는 $j$번째 평활함수의 굴곡 벌점 행렬($\int f_j''^2=\beta^TS_j\beta$), $\lambda_j$는 평활모수입니다. Ch7 평활 스플라인의 $\lambda\beta^T\Omega\beta$를 함수마다 붙인 것입니다(칠판 20:00 사진의 $\lambda_1\beta^T\Omega_1\beta+\lambda_2\beta^T\Omega_2\beta$).

**[시험 포인트]** Claude 정리

최대화(로그가능도) 형태라서 벌점 앞이 $-$입니다. RSS 최소화 형태로 쓰면 $+$입니다.

#### 3. mgcv 기본: s()로 평활하기

[그림: 슬라이드 gam_ex1_only_en.pdf · 3쪽]

**[Claude 해설]**

```
x <- rnorm(1000, 0, 1)
y <- 2 * x^3 + rnorm(1000, 0, 1)
ex <- gam(y ~ s(x))
plot(y, ex$fitted.values)
```

$y=2x^3$인 비선형 관계를 `s(x)` 하나로 잡아냅니다. 오른쪽 그림은 추정된 평활함수 $s(x)$이고, 3차 곡선 모양이 그대로 나옵니다. 교수님 말씀(내 노트): 사용법은 "무지막지하게 간단"합니다. `s(x)`의 모양과 평활 정도는 **패키지가 정해서** 결과를 줍니다.

**[내 노트]** 20261111_notes.pdf p.27 · 수업 중 타이핑한 원문 (줄바꿈만 이어 붙임)

사용 법은 무지막지하게 간단하다. 앞에 s(x)는 다 패키지가 결정하고 결과를 준다. 연습만 하면사용은 무지 간단함.

#### 4. 결과변수 분포에 따른 GAM: poisson, nb, ziP

[그림: 슬라이드 gam_ex1_only_en.pdf · 4쪽]

**[Claude 해설]**

`gam`의 `s()`는 음이항(NB), 영과잉 포아송(ZIP) 분포와도 함께 쓸 수 있습니다.

```
gam(y ~ s(x1) + s(x2) + s(x3, x4) + ..., family = poisson, data = dat)  # 계수형
gam(y ~ s(x1) + s(x2) + s(x3, x4) + ..., family = nb,      data = dat)  # 과대산포
gam(y ~ s(x1) + s(x2) + s(x3, x4) + ..., family = ziP,     data = dat)  # 0이 매우 많음
```

교수님 말씀(내 노트): 결과가 count면 포아송이나 음이항, 의료비 지출처럼 **0에 질량이 폭발적으로 몰린** 자료는 영과잉 모형입니다. mgcv는 이런 경우를 "빈틈없이" 다 만들어 두었습니다. 평활 정도는 REML로 자동 선택하는데, 표본이 충분히 크면 $\lambda$를 CV로 고르는 것과 비슷하고, Simon Wood가 선호하는 방식입니다.

**[내 노트]** 20261111_notes.pdf p.27 · 수업 중 타이핑한 원문 (줄바꿈만 이어 붙임)

자동으로 다 됨.

Sample이 충분히 크면 lam과 cv 하는 것과 비슷함. 사이먼이 선호하는 방식임. Outcome 이 count면 포아송. 네거티브 바이노미알. 경제성 평가할 때 의료비 지출같은거 보면 많은 사람들이 지출하고 있고. 0이 폭발적으로 mass가 있고. 이런 걸 다 만들어 놨음. 빈틈이 없음.

수십만 번 인용되는 연구자들을 좋아하지만 사이먼 우드같은 연구자를 좋아함.

#### 5. s() 함수의 인자: x, bs, k

[그림: 슬라이드 gam_ex1_only_en.pdf · 5쪽]

**[Claude 해설]**

```
g1 <- gam(y ~ s(x1, bs = "cr", k = 10) + s(x2, bs = "ps", k = 10) + s(x3, bs = "tp", k = 10),
          family = "poisson", data = dat, method = "REML")
```

- `x`: 평활을 적용할 변수
- `bs`: 기저 종류(`"tp"` thin plate(기본값), `"cr"` cubic regression, `"ps"` P-spline, `"cc"` cyclic 등)
- `k`: 분석자가 허용하는 **최대 자유도(기저 차원)**. 실제 사용되는 유효자유도(edf)는 벌점 때문에 이보다 작습니다.
- `method = "REML"`: 평활모수 $\lambda$ 추정 방법

**[시험 포인트]** Claude 정리

`k`는 상한이고 실제 복잡도는 `edf`입니다. 이 구분이 뒤의 `gam.check()` 해석의 핵심입니다.

#### 6. k 지정의 효과

[그림: 슬라이드 gam_ex1_only_en.pdf · 6쪽]

**[Claude 해설]**

```
plot(gam(dat$y ~ s(dat$x2, k = 2)))
plot(gam(dat$y ~ s(dat$x2)))          # 기본 k = 10
plot(gam(dat$y ~ s(dat$x2, k = 500)))
```

`k = 2`는 너무 작아 거의 직선만 가능하고, 기본값(`k = 10`)과 `k = 500`은 비슷한 모양입니다. **k가 클수록 더 유연한 적합이 가능**하지만, 벌점이 과적합을 막아 주므로 충분히 크기만 하면 결과가 크게 변하지 않습니다(계산 시간은 늘어남). 직접 연습해 보라고 하셨습니다(내 노트).

**[내 노트]** 20261111_notes.pdf p.27 · 수업 중 타이핑한 원문 (줄바꿈만 이어 붙임)

연습해보세요.

#### 7. 평활함수(기저) 종류 비교

[그림: 슬라이드 gam_ex1_only_en.pdf · 7쪽]

**[Claude 해설]**

$y=\log(x)+\sin(x^2/10)+\epsilon$에 다섯 기저를 비교합니다: ① P-spline `ps` ② thin plate shrinkage `ts` ③ cyclic cubic `cc` ④ thin plate `tp` ⑤ cubic regression `cr`.

**순환(cyclic) 기저를 제외하면 단일 변수 적합에서 기저 선택의 영향은 작습니다.** cyclic 기저는 시작점과 끝점이 같아지도록 강제하므로(③의 화살표) 계절·요일·시각처럼 **주기적인 변수**에만 씁니다.

**[시험 포인트]** Claude 정리

Ch7의 교훈과 같습니다. 스플라인 "종류"보다 평활 정도(k/λ)가 더 중요합니다. 단, 주기 변수에는 `bs = "cc"`.

#### 8. 상호작용 평활: s(x1, x2) vs te(x1, x2)

[그림: 슬라이드 gam_ex1_only_en.pdf · 8쪽]

**[Claude 해설]**

```
s(x1, x2, bs = "tp", k = 10)                       # 등방성(isotropic) 2변수 평활
te(x1, x2, bs = c("tp", "cr"), k = c(5, 15))      # 텐서곱 평활
```

- `s(x1, x2)`: 하나의 2차원 thin plate 평활입니다. `k`는 전체 최대 자유도입니다.
- `te(x1, x2)`: 각 변수의 1차원 기저를 **텐서곱**으로 결합합니다. 변수마다 다른 `bs`와 `k`를 줄 수 있습니다.

교수님 강조(내 노트): 사람들이 둘을 아무렇게나 고를 수 있다고 생각하는데 그렇지 않습니다. 핵심은 **두 변수의 단위가 같은가**입니다. 표준화로 맞추면 상관없지만, 원칙적으로 둘을 구분해서 써야 합니다.

**[내 노트]** 20261111_notes.pdf p.29 · 수업 중 타이핑한 원문 (줄바꿈만 이어 붙임)

가끔 s 라고 하는 spline basis와 tensor. 사람들이 마음대로 고를 수 있다고 생각하는데 그렇지않음. S1, S2가 단위가 같냐임. 그렇기 때문에 normalization 해서 맞춰주면 상관이 없지만 반드시 두 함수를 구분해서 사용해야 한다.

#### 9. s() vs te() 비교표

[그림: 슬라이드 gam_ex1_only_en.pdf · 9쪽]

**[Claude 해설]**

| 특징 | `s()` | `te()` |
| --- | --- | --- |
| 상호작용 | O | O |
| 같은 knot 사용 | O | X |
| 두 변수의 척도 | 같아야 함 | 달라도 됨 |

`s()`로 상호작용을 적합하면 **등방성(isotropic)** 평활함수를 씁니다. 모든 방향으로 같은 정도로 매끄럽다고 가정하므로 두 변수가 **같은 단위**여야 합니다(예: 위도·경도 좌표). 단위가 다른 변수(예: 오존 농도와 기온)는 `te()`를 씁니다.

교수님 말씀(내 노트): LLM에게 코드를 시키면 이 구분을 무시한 이상한 결과를 줄 때가 있습니다.

**[시험 포인트]** Claude 정리

단위가 같으면 `s(x1, x2)`, 다르면 `te(x1, x2)`. 시험에 그대로 나오기 좋습니다.

**[내 노트]** 20261111_notes.pdf p.29 · 수업 중 타이핑한 원문 (줄바꿈만 이어 붙임)

LLM한테 시켰을 때 이상한 결과 줄 때 있음. 그래서 S를 쓸때는 나이가 똑같을 때. Te()는 unit이다를 수 있다.

#### 10. 상호작용 평활 결과 비교 (등고선)

[그림: 슬라이드 gam_ex1_only_en.pdf · 10쪽]

**[Claude 해설]**

```
plot(gam(y ~ s(x1, x2), data = dat, family = "poisson"))                 # ①
plot(gam(y ~ te(x1, x2, k = c(10, 10)), data = dat, family = "poisson")) # ②
plot(gam(y ~ te(x1, x2, k = c(5, 15)), data = dat, family = "poisson"))  # ③
```

같은 자료라도 `s()`와 `te()`, 그리고 `te()`의 변수별 `k`에 따라 추정 곡면(등고선)의 모양이 달라집니다. 변수별 `k`를 다르게 주면 한 방향으로 더 유연하게 만들 수 있습니다.

#### 11. AIC로 최종 모형 선택

[그림: 슬라이드 gam_ex1_only_en.pdf · 11쪽]

**[Claude 해설]**

$$
\text{AIC}=-2\,l(\hat\theta)+2p
$$

AIC가 가장 작은 모형을 예측 성능이 가장 좋은 모형으로 봅니다. GAM에서는 $p$ 대신 **유효자유도(edf)**가 들어갑니다.

3번 슬라이드 자료에서 `glm(y ~ x)`는 df 3, AIC 33676.07이고, `gam(y ~ s(x))`는 df 10.95, AIC 28586.06입니다. 모수는 더 쓰지만 적합이 훨씬 좋아 **GAM이 AIC로 우수**합니다.

#### 12. 예제 데이터: 시카고 (n = 5114, p = 7)

[그림: 슬라이드 gam_ex1_only_en.pdf · 12쪽]

**[Claude 해설]**

목표: **대기오염이 일별 사망자 수에 미치는 영향**을 봅니다.

| 변수 | 설명 |
| --- | --- |
| `death` | 일별 총 사망자 수 |
| `pm10median` | PM10 중앙값 |
| `pm25median` | PM2.5 중앙값(결측이 많아 제외) |
| `o3median` | 오존 중앙값 |
| `so2median` | 이산화황 중앙값 |
| `time` | 날짜(숫자형) |
| `tmpd` | 기온(°F) |

`pm25median`을 빼고 나머지 6개 변수의 결측을 제거해 **4,841개 관측치**를 씁니다. (Claude 참고: 이 자료는 Wood의 `gamair` 패키지에 있는 `chicago` 데이터와 같은 구성입니다.)

#### 13. Step 1: Y 분포 확인

[그림: 슬라이드 gam_ex1_only_en.pdf · 13쪽]

**[Claude 해설]**

```
hist(death); mean(death); var(death)
```

평균 115.42, 분산 234.05로 **분산이 평균의 약 2배**입니다. 포아송은 평균 = 분산을 가정하므로 **과대산포(overdispersion)**가 의심되어, 포아송과 음이항 두 분포를 먼저 고려합니다.

**[시험 포인트]** Claude 정리

평균 ≈ 분산이면 포아송, 분산 > 평균이면 음이항(또는 quasi-Poisson)을 고려합니다. 다만 이 비교는 공변량을 넣기 전의 주변분포 기준입니다.

#### 14. Step 2: 관계 탐색 (death vs time)

[그림: 슬라이드 gam_ex1_only_en.pdf · 14쪽]

**[Claude 해설]**

`plot(death ~ time)`: 사망자 수는 **뚜렷한 계절 주기**와 장기 추세를 보여 직선(glm)으로는 한계가 있으므로 GAM을 먼저 적합합니다. 동그라미 친 부분은 매우 큰 이상값입니다.

기저로 cyclic cubic spline과 기본 thin plate spline을 고려합니다(앞에서 보았듯 cyclic이 아니면 기저 종류는 결과에 큰 차이가 없음).

#### 15. Step 2: 포아송 모형 적합과 gam.check()

[그림: 슬라이드 gam_ex1_only_en.pdf · 15쪽]

**[Claude 해설]**

```
gam_pois0 <- gam(death ~ s(time, k = 50) + pm10median + o3median + so2median + tmpd,
                 data = chicago, family = "poisson", method = "REML")
gam.check(gam_pois0)
```

시간만 평활하고 오염물질·기온은 선형으로 넣은 첫 모형입니다(시간 평활은 계절·추세 같은 **시간에 따른 교란을 통제**하는 역할). `gam.check()`의 네 그림:

- 왼쪽 위 QQ plot: 분포 가정 확인
- 오른쪽 위 잔차 vs 선형예측자: 패턴이 있는가
- 왼쪽 아래 잔차 히스토그램: 잔차 분포
- 오른쪽 아래 반응 vs 적합값: 포아송 가정 확인

#### 16. Step 2: 기저 차원(k) 점검 읽는 법

[그림: 슬라이드 gam_ex1_only_en.pdf · 16쪽]

**[Claude 해설]**

`s(time)`: k′ = 49.0, edf = 47.5, k-index = 0.81, p < 2e-16.

- **k-index < 1이고 p-value가 작으면** 잔차에 패턴이 남아 있다는 신호입니다.
- **edf가 k′(최대 edf)에 가까우면** 기저가 부족한 것이므로 `s()`의 `k`를 늘립니다.

여기서는 둘 다 해당합니다. 적절한 edf를 얻을 때까지 **k를 늘리고 다시 점검**합니다.

**[시험 포인트]** Claude 정리

`gam.check()` 판독: (1) edf ≈ k′ → k 증가, (2) k-index < 1 & 작은 p → 잔차 패턴(기저 부족 또는 다른 원인).

#### 17. Step 3: k = 200으로 늘리기

[그림: 슬라이드 gam_ex1_only_en.pdf · 17쪽]

**[Claude 해설]**

```
gam_pois1 <- gam(death ~ s(time, k = 200) + pm10median + o3median + so2median + tmpd,
                 data = chicago, family = "poisson", method = "REML")
```

k = 200으로 늘려도 진단 그림은 거의 같고 **이상값이 여전**합니다. 다음 방향: 다른 변수에도 평활함수 적용, 상호작용, 또는 시간의 lag 고려.

#### 18. Step 3: k를 늘린 뒤의 점검 결과

[그림: 슬라이드 gam_ex1_only_en.pdf · 18쪽]

**[Claude 해설]**

`s(time)`: k′ = 199, edf = 133, k-index = 0.91, p < 2e-16. 이제 **edf가 k′와 충분히 떨어져** k는 더 이상 문제가 아닙니다. 그런데도 k-index가 1보다 작고 p가 작으므로, 잔차 패턴은 **k가 아닌 다른 이유**(모형 구조, 이상값, 분포)로 남아 있습니다.

#### 19. Step 3: 부분잔차 그림

[그림: 슬라이드 gam_ex1_only_en.pdf · 19쪽]

**[Claude 해설]**

```
plot.gam(gam_pois1)
plot.gam(gam_pois1, residuals = TRUE)
plot.gam(gam_pois1, residuals = TRUE, ylim = c(-1, 2))
```

$\hat s(\text{time})$의 계절 주기가 잘 보입니다. **부분잔차(partial residual)**를 겹쳐 그리면 추정 곡선이 데이터를 얼마나 따라가는지, 어디에 이상값이 있는지 확인할 수 있습니다(오른쪽은 확대).

#### 20. Step 3: 모든 변수에 평활항 적용

[그림: 슬라이드 gam_ex1_only_en.pdf · 20쪽]

**[Claude 해설]**

```
gam_pois2 <- gam(death ~ s(time, k = 200) + s(pm10median) + s(o3median) + s(so2median) + s(tmpd),
                 data = chicago, family = "poisson", method = "REML")
```

시간 외의 변수는 k가 적절해 보입니다. **pm10과 so2는 edf ≈ 1**이라 사실상 직선이므로 선형항이 더 적절해 보입니다.

**[시험 포인트]** Claude 정리

edf ≈ 1 = 벌점이 커서 직선으로 수축된 것. 이때는 선형항으로 바꿔도 됩니다.

#### 21. Step 3: 평활항 그림 해석

[그림: 슬라이드 gam_ex1_only_en.pdf · 21쪽]

**[Claude 해설]**

`plot.gam(gam_pois2, pages = 1)`

- `pm10median`은 선형 적합이 더 어울립니다.
- `so2median`은 효과가 거의 없어 분석에서 빼도 됩니다.
- `tmpd`(기온, edf 7.49)는 저온에서 약간 높고 중간 기온에서 낮다가 **약 70°F 이상 고온에서 급격히 증가**하는 비선형 모양입니다.
- `time`(edf 129.8)은 계절 주기를 따라 크게 진동합니다.

#### 22. 변수 간 관계 탐색: 이상값의 정체

[그림: 슬라이드 gam_ex1_only_en.pdf · 22쪽]

**[Claude 해설]**

```
quantile(chicago$death)
which(chicago$death > 200)   # 2856 2857 2858 2859
```

이상값은 **연속된 4일**에 몰려 있고, 그때 **평균기온이 매우 높고 오존도 비교적 높았습니다**. 그래서 기온과 오존의 상호작용을 넣어 봅니다. (Claude 참고: Wood의 GAM 교재에서도 이 자료의 극단값을 1995년 7월 시카고 폭염 시기로 설명합니다.)

#### 23. Step 3: s(o3median, tmpd) 상호작용 추가

[그림: 슬라이드 gam_ex1_only_en.pdf · 23쪽]

**[Claude 해설]**

```
gam_pois3 <- gam(death ~ s(time, k = 200) + s(pm10median) + s(o3median, tmpd),
                 data = chicago, family = "poisson", method = "REML")
```

k는 적절해 보이지만 time의 적합은 여전히 만족스럽지 않습니다. 오존(ppb)과 기온(°F)은 **단위가 다른데 `s()`로 상호작용**을 넣었다는 점에 주목하세요. 다음 모형에서 `te()`로 바꾸는 이유입니다.

#### 24. Step 3: 상호작용 후에도 남은 이상값

[그림: 슬라이드 gam_ex1_only_en.pdf · 24쪽]

**[Claude 해설]**

진단 그림 오른쪽(잔차 vs 선형예측자, 반응 vs 적합값)에 **상호작용을 넣어도 이상값이 여전히** 보입니다.
