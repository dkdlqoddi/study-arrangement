<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 11차시 학습자료 (HTML 학습자료 변환본) (2/4)

> 원본: `machine_learning_for_health_science/20261118/ML4HS_20261118_study_guide.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 698개 · 객관식 0문항 · 플래시카드 0장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 녹음 전사 원문은 비공개로 분리했습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님). 수식은 HTML 렌더링에서 TeX로 복원한 근사입니다.
> [◀ 이전 부분](study_guide_summary_part01.md) · [다음 부분 ▶](study_guide_summary_part03.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
### 1.11 Boosting — 작은 트리로 천천히 배우기

[그림: Ch8 · 29 Boosting]

[그림: Ch8 · 30 Boosting algorithm for regression trees]

- Bagging·RF: bootstrap 표본마다 **서로 독립적으로** 트리를 만들어 합친다.
- Boosting: 트리를 **순차적으로(sequentially)** 만든다. 각 트리는 이전 트리들이 남긴 정보(잔차)를 이용한다. bootstrap 표본을 쓰지 않고, 원래 데이터의 수정된 버전(잔차)에 적합한다.

**회귀 트리 boosting 알고리즘**

1. $\hat{f}(x) = 0$, 모든 $i$에 대해 $r_i = y_i$로 시작.
2. $b = 1, 2, … , B$에 대해 반복:
   1. (2.1) 훈련 데이터 $(X, r)$에 분할이 $d$개(terminal node $d + 1$개)인 트리 $\hat{f}^b$를 적합.
   2. (2.2) 줄인(shrunken) 새 트리를 더한다: $\hat{f}(x) ← \hat{f}(x) + λ\hat{f}^b(x)$
   3. (2.3) 잔차를 갱신한다: $r_i ← r_i − λ\hat{f}^b(x_i)$
3. 최종 모형: $\hat{f}(x) = ∑_{b=1}^B λ\hat{f}^b(x)$

[그림: Ch8 · 31 What is the idea behind this procedure?]

- 큰 트리 하나로 데이터를 **"세게(fitting the data hard)"** 맞추면 과적합 위험. boosting은 **천천히 배운다(learns slowly)**.
- 현재 모형의 **잔차**에 작은 트리를 적합하고, 그 트리를 모형에 더해 잔차를 갱신 → 지금 모형이 잘 못하는 영역을 조금씩 개선.
- shrinkage $λ$가 과정을 더 늦춰서, 더 많고 다양한 모양의 트리가 잔차를 공략할 수 있게 한다.

[그림: 판서 ⑦ $f = λf_1 + λf_2 + ⋯$ — 각 트리에 곱하는 $λ$ 가 learning rate]

[그림: Ch8 · 32 Gene expression data continued — boosting(depth 1, 2; λ=0.01) vs RF]

[그림: Ch8 · 33 Tuning parameters for boosting]

| Tuning parameter | 역할 | 주의 |
| --- | --- | --- |
| **$B$** (트리 수) | 몇 개를 순차적으로 더할지 | bagging·RF와 달리 **너무 크면 과적합**(천천히 일어남) → CV로 선택 |
| **$λ$** (shrinkage, learning rate) | 학습 속도 | 보통 0.01 또는 0.001. 매우 작은 $λ$는 매우 큰 $B$가 필요 |
| **$d$** (트리당 분할 수) | 앙상블의 복잡도 = **interaction depth** | $d = 1$(stump)이 잘 작동하는 경우가 많고 이때 additive model. $d$개 분할은 최대 $d$개 변수를 포함하므로 상호작용 차수를 조절 |

Gene expression 예제(슬라이드 32): $λ = 0.01$인 boosting(depth 1, 2)이 RF($m = \sqrt{p}$)보다 test 오차가 낮고, **depth 1(stump)이 가장 좋았다**. Boosting은 RF보다 트리가 훨씬 많이 필요하다(수천 개).

[그림: 판서 ⑧ depth 2 트리 = $I(X_1 ≥ c_1) ⋅ I(X_2 ≥ c_2)$ → $X_1$ 과 $X_2$ 의 상호작용(interaction) . 메모: 앞에서 나온 $X_1$ 을 다시 써도 상관없음 ( $I(X_1 ≥ c_1) I(X_1 ≥ c_8)$ )]

**내 필기**

- Boosting은 random forest와 쌍두마차. 단일 트리가 싱글 트리로 best model을 찾는 것이라면, 앙상블은 **엉성한(weak) 트리 여러 개**를 만들어 합친다 — 황소 무게 맞히기처럼, 적당히 독립인 개별 학습자들의 평균 예측이 훨씬 좋다.
- Boosting: 앞 트리가 잘못 맞춘 것을 다음 트리가 잘 맞추게 — **틀린 문제에 가중치를 더 준다**(분류). 트리는 작게(1~2 split), 원래 weight 1 → 틀린 것은 weight 5처럼.
- tidymodels `boost_tree()`: `tree_depth` = 트리 하나를 얼마나 깊게(보통 1이나 2), `learn_rate` = 최종 $f$를 $f_1 + f_2$로 할지 $λf_1 + λf_2$로 할지 (노트사진 ⑦). learning rate가 너무 높으면 구석구석 찾아보지 못한다. 수천 개를 끝까지 진행.
- **learning rate, tree depth, number of trees**가 부스팅의 가장 중요한 파라미터.
- Interaction 질문(노트사진 ⑧): 일부러 interaction을 보기 위해 random forest를 쓰는 연구자도 있다 — 어떤 서브그룹에서 특별한 interaction이 두드러지는지.
- 알고리즘: 초기 예측값 0, $r_i = y_i$. 몇 개를 sequential하게 할지($B$) 정해 줘야 함. $d$개 split의 small-depth 트리를 만들고 learning rate를 곱해 **일부분만** 더한다. 설명이 안 된 부분이 $r$로 저장되어 다시 반응변수가 된다. 왜 이게 잘 작동하는지 연구가 많았고 *additive tree model*이라는 두꺼운 논문으로 정리되었다.
- 요약: random forest는 튜닝에 **robust**하지만 boosting보다 약간 예측 성능이 떨어진다는 보고가 많다. boosting은 튜닝만 잘하면 성능이 오르지만 **튜닝이 복잡**하다(depth, learning rate, number of trees).

**교수님 강조 — 앙상블과 weak learner (황소 무게 맞히기)**

녹음2 16:06–19:09

- Boosting은 한동안 Kaggle 대회에서 RF와 **쌍두마차**. 단일 decision tree가 "best model 하나"를 찾는 것이라면, bagging·RF·boosting 같은 **앙상블**은 어정쩡한 트리를 대충 여러 개 만들어 합친다("wisdom of the crowd").
- 황소 무게 맞히기: 30년 경력 수의사의 예측(best model)보다, 수의대 1학년 100명의 예측 평균이 더 정확할 수 있다. 조건은 ① 각자 **조금은 알아야** 한다(원숭이 100마리는 안 됨 → random guess보다는 나은 **weak learner**) ② 서로 **독립적**이어야 한다(같은 학원에서 똑같이 배우면 안 됨).

**교수님 강조 — boosting은 "틀린 문제를 다시 공부하기"**

녹음2 20:00–26:20

- RF는 트리를 만들어 놓고 평균내는 방식이라면, boosting은 **앞의 트리가 못 맞춘 것을 다음 트리가 더 잘 맞추게** 만든다 — 공부할 때 틀린 문제를 다시 보는 것처럼. (분류: 틀린 관측치의 가중치를 크게, 예: 맞힌 것은 원래 가중치 1, 틀린 것은 5)
- 이때 무식하게 만든 큰 트리를 계속 더하는 것은 좋지 않다. 매일 조금씩 공부하듯 **아주 작은 트리(보통 분할 1~2개)**로 틀린 문제를 조금씩 맞춰 간다. **Boosting은 bootstrap을 쓰지 않는다.**
- 그래서 tuning parameter가 RF와 완전히 달라진다. tidymodels `boost_tree()`(엔진: xgboost, gbm 등; 초창기는 AdaBoost)에서 핵심은 `tree_depth`와 `learn_rate`(+ `trees`).
  - **tree_depth**: depth 1 = 변수 하나로 한 번 분할, depth 2 = 한 번 더 내려감 → $X_1$과 $X_2$의 **interaction**이 들어가기 시작. 보통 1 또는 2만 쓴다. 많은 연구자는 depth 1이면 충분하다고 하지만, **교수님은 interaction 연구를 많이 해서 depth 2를 선호**.
  - **learn_rate** $λ$ (예: 0.001): 최종 $f$를 $f_1 + f_2$가 아니라 $λf_1 + λf_2 + ⋯$로 — 트리가 학습한 값을 그대로 더하지 않고 **아주 일부분만** 더해 **일부러 느리게(slow learning)** 학습시킨다. learning rate가 너무 높으면 처음 몇 개 트리가 다 해 버려서, 뒤에서 못 푸는 문제를 **구석구석 찾아다니며** 맞추는 트리를 만들지 못한다. 수천 개까지 진행.

**학생 질문 — "interaction이 정확히 뭔가요?"**

녹음2 26:20–29:20

- "$X_1 ≥ c_1$이고 $X_2 ≥ c_2$"인 박스를 만드는 것은 회귀에 $X_1$, $X_2$ 주효과와 **$X_1 × X_2$**를 넣는 것과 거의 같다. 첫 분할은 더미 $I(X_1 ≥ c_1)$, 다음 분할은 $I(X_2 ≥ c_2)$를 만드는 것이고, 둘 다 YES인 사람 = **두 더미의 곱이 1**인 사람 → interaction (판서 ⑧).
- 트리는 **한 단계 내려갈 때마다 interaction 항을 하나씩 추가**하는 것과 같다. 그래서 트리·RF를 **고차 interaction을 자동으로 찾아 주는 알고리즘**으로 보는 사람도 많다. 일부러 interaction(어떤 subgroup에서 효과가 두드러지는지)을 보려고 RF를 쓰는 연구자도 있다.
- 회귀에서는 $β_0 + β_1X_1 + β_2X_2 + β_3X_1X_2$처럼 쓰고 제곱항·고차항도 넣을 수 있지만 **어디까지 넣어야 할지 모른다**(예: $X_1^{18}$, $X_2^2$, $X_3^3$이 필요할 수도). heterogeneity·effect modification 연구 목적이면 이런 항을 보지만, 습관적인 모형이 예측을 잘한다는 보장은 없다. 트리는 leaf까지의 경로가 곧 지시함수들의 **곱으로 된 interaction 항**이다.
- 추가 질문 — "$X_1$로 나눈 뒤 다시 $X_1$로 나눠도 되나요?" → **된다.** 노드 안의 표본이 달라졌으니 절단점도 $c_1$과 다를 수 있다. 같은 변수가 다시 나오지 않게 하는 옵션도 있지만 기본값은 허용. 녹음2 30:00

**교수님 강조 — 알고리즘 읽기 & RF vs boosting**

녹음2 32:06–39:11

- 슬라이드 30은 (AdaBoost의) **연속형 outcome 버전**. 처음엔 못 맞춘 게 없으니 예측값 0, $r_i = y_i$에서 시작. 반복 횟수 $B$도 tuning parameter이며 **수천 개**까지 쓴다. 깊이 $d$(보통 1~2)의 작은 트리를 만들고, 그 예측을 그대로 쓰지 않고 **learning rate를 곱한 일부분만** 더한다. $y_i$에서 그만큼 빼고 남은 "**설명 안 된 부분**"이 $r$로 저장되어 다음 트리의 반응변수가 된다 → 3,000–4,000번 반복한 최종 $\hat{f}$가 boosting 결과.
- 분류(binary)에서는 잔차를 이렇게 정의할 수 없으므로, 트리가 **틀린 관측치의 가중치를 $α$만큼 올리고** 맞힌 것은 낮추거나 그대로 두는 방식으로 반복한다(AdaBoost).
- RF는 통계학자 **Leo Breiman**, boosting(AdaBoost)은 컴퓨터 과학자들(Freund & Schapire)이 만든 방법. 처음엔 이론도 없다고 욕을 많이 먹었지만 성능이 너무 좋아 빠져들었고, "왜 잘 되나"를 연구한 Stanford 그룹이 **additive model** 관점의 아주 두꺼운(약 70쪽) 논문을 쓴다 — 결론은 boosting이 **어떤 loss에 어떤 penalty를 단 것을 최소화하는 문제**를 풀고 있었다는 것. (→ 1.3의 "objective function을 밝히는 것도 연구"와 연결) [참고: Friedman, Hastie & Tibshirani (2000) “Additive logistic regression: a statistical view of boosting” — 정리자 주]
- Boosting은 보통 RF보다 트리가 훨씬 많이 필요하다(최소 1,000개 이상).
- **RF vs boosting 요약:** RF는 튜닝에 robust하고 결과가 안정적이며 쓰기 쉽다. 반면 최적으로 튜닝된 boosting보다 예측 성능이 약간 떨어진다는 의견이 많다 — 예전 Kaggle에서는 10번 대회 중 boosting이 8번, RF가 2번 정도 우승. Boosting은 튜닝만 잘하면 성능이 많이 오르지만 **depth × learning rate × number of trees** 3차원 grid(각 10개면 1,000개 조합)라 시간과 경험이 필요하다. 그래서 일단 아무렇게나 해 볼 때는 **RF부터 돌려 보는 것**이 머신러닝의 습관 같은 의식이었다.

### 1.12 변수 중요도와 설명가능성(XAI)

[그림: Ch8 · 34 Variable importance measure — Heart 데이터]

- 앙상블은 회귀계수 같은 요약이 없어 **"코드로만 존재"**한다 — 데이터를 넣으면 $\hat{y}$는 나오지만 어떤 변수가 어떤 역할을 했는지 모른다. 이를 돕기 위한 것이 explainable AI(**XAI**).
- **Impurity 기반 variable importance**: 회귀 트리(bagging/RF)는 어떤 변수로 분할할 때마다 줄어든 **RSS의 총량**을, 분류 트리는 줄어든 **Gini index의 총량**을 기록해 $B$개 트리에 대해 평균. 클수록 중요한 변수. (Heart: `Thal`, `Ca`, `ChestPain`, `Oldpeak`, `MaxHR` 순)
- **Permutation 기반 importance**: 변수를 넣었다 뺐다 하며 다시 적합하는 대신, 한 변수의 값을 카드 섞듯 **무작위로 섞은(permute) 뒤 예측 성능이 얼마나 떨어지는지** 본다. 재적합이 필요 없어 계산이 효율적. 단점: 섞는 과정에서 **물리적으로 불가능한 변수 조합**이 생길 수 있다.
- **SHAP (Shapley value)**: 각 변수가 개별 예측값을 변동시키는 데 얼마나 기여했는지.

**주의**

예측에 대한 기여도가 높다고 해서 그 변수를 바꾸면 $y$가 바뀐다고(=원인이라고) 이해하면 안 된다. VIP·SHAP은 **인과성을 담보하지 않는다.**

**교수님 강조 — 앙상블이 낳은 새 분야, XAI**

녹음2 39:11

Boosting·RF 같은 앙상블은 $Xβ$처럼 회귀계수가 없고 **컴퓨터 코드(함수)로만 존재**한다. 데이터를 넣으면 $\hat{y} = 1.8$ 같은 예측값은 나오지만 "이게 뭐야?"라고 물으면 할 말이 없다 → 자연스럽게 **explainable AI(XAI)**라는 연구 분야가 생겼다. SHAP 같은 도구는 bagging·RF·boosting 모두에 쓸 수 있다.

**교수님 질문 — "permutation importance의 심각한 문제는?"**

녹음2 40:00–47:06

- 대출 거절의 이유, 의료·보건에서 "왜 이 사람에게 이 질병이 나타났나"처럼 **이유**를 알고 싶은 문제가 많다. RF·boosting은 예측은 뛰어나지만 변수의 역할 이해가 어려워 XAI가 등장했고, 그 초창기 방법이 **variable importance measure**.
- 변수의 중요도를 어떻게 잴까? (학생 답) **예측력 기준** — 넣었을 때와 뺐을 때 예측 정확도 차이. 넣고 빼며 모델을 매번 다시 만드는 대신, 그 변수 열만 카드 섞듯 **permutation**하고 이미 만든 모델에 넣어 예측이 얼마나 나빠지는지 본다 → 재적합이 없어 계산이 효율적.
- **문제:** 아파트 가격 예측에서 *평수*와 *화장실 크기*는 함께 움직인다. 한 변수만 섞으면 "15평 집에 30평 화장실" 같은 **물리적으로 불가능한 조합**으로 예측하게 된다 — 이런 조합으로 중요도를 평가하는 게 옳은가? 그래서 permutation 기반 방법을 싫어하는 사람도 많지만, 편리해서 여전히 많이 쓴다. **각 measure의 장단점을 이해하고 쓸 것.**
- RF·boosting이 기본 제공하는 measure: 분할에 그 변수가 쓰일 때마다 RSS(또는 Gini)가 얼마나 줄었는지 기록해 모든 트리에 대해 평균. 이것은 예측에 얼마나 영향을 줬는지일 뿐, **그 변수가 $y$를 바꿀 수 있다(인과)는 뜻이 아니다** — 지금까지 나온 **모든** variable importance measure에 해당.
- 보건학·역학에서 ML 후 변수 중요도를 설명하는 가장 인기 있는 방법은 **SHAP(Shapley value)**. R 패키지로 쉽게 예쁜 그래프까지 나오지만, 이것도 "이 변수가 $y$의 원인"처럼 해석하면 욕을 많이 먹는다 — **예측값을 변동시키는 데 얼마나 기여했는가** 정도로만 해석.

### 1.13 Ch8 요약 — 결국 "튜닝의 싸움"

[그림: Ch8 · 35 Summary]

- Decision tree는 단순하고 해석 가능하지만 예측 성능이 떨어진다 → 그래서 나온 앙상블이 random forest와 boosting.
- Random forest와 boosting은 지도학습의 state-of-the-art급 방법이지만 결과 해석이 어렵다.

**내 필기 — 튜닝을 확인하는 습관**

- 앙상블은 **튜닝의 싸움**. 어떤 tuning parameter가 있는지, 튜닝을 제대로 했는지를 보는 것이 중요하다.
- ML 결과를 볼 때(AI에게 프롬프팅해서 분석을 시킬 때도) **"튜닝을 어떻게 했어?"**를 꼭 물어볼 것.
- 제대로 된 결과인지 확인하려면 tuning parameter($λ$ 등)에 대해 **CV error의 최솟값이 어디서 나타나는지** 봐야 한다. 최솟값이 grid의 **경계(끝)**에서 나왔으면 더 내려갈 수 있는 상황인지 알 수 없다. 아무 말 없으면 자기가 정한 grid 위에서 답을 내리므로, "끝에서 발생하지 않게 해 줘"라고 미리 프롬프트에 넣어 두면 수정할 일이 없다.

**교수님 강조 — AI에게 분석을 맡길 때 꼭 물어볼 것**

녹음2 47:06–50:00

- LLM·생성형 AI로 분석했을 때 결과에서 **가장 조심할 것은 튜닝을 제대로 했는가**. 프롬프트로 "너 튜닝 어떻게 했어?"를 반드시 묻고, 튜닝 범위와 CV 결과가 어떻게 나왔는지 확인한다.
- 예: $λ$를 0~1 사이에서 찾아 CV를 했다면, **CV error 최솟값이 어디서 나타났는지** 본다. 경계(0이나 1)에서 나왔다면 CV error가 아직 내려가는 중에 grid가 끊긴 것일 수 있다 → grid를 넓혀 다시. 아무 말 안 하면 AI는 자기가 정한 grid 위에서 답을 낸다 — **"최적값이 grid 경계에서 나오지 않게 해 줘"**를 미리 넣어 두면 수정할 일이 없다.

PART 2 · Chapter 9

### 서포트 벡터 머신 Support Vector Machines

### 2.0 SVM 들어가며 — 큰 흐름

[그림: Ch9 · 2 Support Vector Machines — 두 클래스를 가르는 평면을 직접 찾는다]

- 두 클래스 분류 문제를 **"특징 공간(feature space)에서 두 클래스를 가르는 평면을 찾는다"**는 직접적인 방식으로 접근합니다.
- 그런 평면이 없으면 두 가지로 창의력을 발휘합니다.
  1. **"가른다(separates)"의 의미를 완화**한다 → soft margin (support vector classifier)
  2. **특징 공간을 넓혀서(enlarge)** 가를 수 있게 만든다 → feature expansion, kernel (support vector machine)

| 단계 | 해결하는 문제 | 핵심 장치 |
| --- | --- | --- |
| Maximal margin classifier | 완벽히 분리 가능한 데이터 | margin 최대화 |
| Support vector classifier | 분리 불가능하거나 noisy한 데이터 | slack $ϵ_i$, budget $C$ (soft margin) |
| Support vector machine | 선형 경계로는 안 되는 데이터 | feature expansion → kernel |

**내 필기**

- 신경망(neural network) 학습이 어렵던 시절, **더 간단하면서도 유연한 모델**로 각광받은 것이 SVM. 소·중규모 데이터에서 큰 모델들보다 성능이 좋았고, **이론이 예쁘다**.
- 책을 읽을 때 구조를 알고 읽을 것: 아주 단순한 제안(maximal margin) → 그것이 풀지 못하는 문제 → 해결(soft margin) → 또 안 되는 문제 → 끝장판이 SVM.
- **모든 SVM은 loss function + penalty**로 쓸 수 있다: **hinge loss + ridge penalty** (→ 2.9).
- 반응변수 코딩: 통계의 0/1 대신 컴퓨터 과학 전통인 **$y_i ∈ \{−1, +1\}$**을 쓴다. 0/1이면 식($y_if(x_i)$ 꼴)이 맞지 않는다.

**교수님 강조 — SVM의 배경과 책 읽는 법**

녹음3 01:08–08:42

- 80년대에 neural network 연구가 많았지만(미국 정부 지원도 많았음) 학습시키는 것이 너무 괴팍하고 어려워 실패가 많았다 → 더 간단하면서도 유연한 모델로 **kernel method**가 자리 잡기 시작했고, kernel을 가장 유연하게 활용한 핵심 기법이 SVM(80년대 후반~). 지금도 kernel은 많이 쓰이고, 표본이 크지 않은 **소·중규모** 데이터에서는 큰 모델보다 성능이 좋은 경우가 많다.
- 이론이 예쁘다 — reproducing kernel Hilbert space 위의 *representer theorem*: 무한 차원의 문제가 왜 현실의 유한 차원 문제로 떨어지는가(→ 2.10의 "$w$는 데이터의 span 안에" 와 같은 이야기). 수업에서는 실용적인 내용 위주.
- **책은 목차(제목)부터 보라:** maximal margin classifier → support vector classifier → support vector machine. 단순한 제안 → 풀지 못하는 문제 → 극복 → 또 생긴 문제 → 최종판, 이 구조로 읽으면 쉽다. 저자들은 책의 정수를 목차에 녹여 둔다.
- SVM을 만든 **Vapnik**은 완전히 다른 결로 출발했지만, 수십 년 뒤 돌아보니 결국 **loss + penalty**(hinge loss + ridge penalty) 꼴로 정리된다는 것이 현재의 이해. (Vapnik이 처음부터 그렇게 푼 것은 아님)
- $±1$ 코딩: 통계 쪽 패키지는 0/1, CS 쪽은 −1/+1이 많다(일부 함수는 자동 변환).
- + 와 − 를 가르는 직선은 수백 가지 — "그중 가장 좋은 것을 고르고 이유를 설명하라." 가운데를 지나는 선이 "왠지" 좋아 보이는 것은 한쪽 점들이 선에 너무 가까우면 "기분이 나쁘기" 때문. Vapnik은 이 직관을 진지하게 받아들였고, 답을 유일하게 만들어야 계산(최적화)이 가능하므로 **"기분 나쁨"을 어떤 최적화 문제로 표현할지**가 출발점이었다.

### 2.1 Hyperplane과 separating hyperplane

[그림: Ch9 · 3 What is a Hyperplane?]

[그림: Ch9 · 4 Hyperplane in 2 Dimensions]

- $p$차원 공간의 **hyperplane** = 차원이 $p − 1$인 평평한 affine 부분공간. 식은
  

$$
β_0 + β_1X_1 + β_2X_2 + ⋯ + β_pX_p = 0
$$

  $p = 2$이면 직선, $β_0 = 0$이면 원점을 지난다.
- $β = (β_1, … , β_p)$는 **normal vector(법선 벡터)** — hyperplane 표면에 **수직(orthogonal)**인 방향을 가리킨다.
- 점 $x$와 hyperplane 사이의 거리: $\frac{∣β_0 + β_1x_1 + ⋯ + β_px_p∣}{\sqrt{β_1^2 + ⋯ + β_p^2}}$. 그래서 $∑_j β_j^2 = 1$로 정규화하면 $β_0 + β^⊤x$ 값 자체가 **부호 있는 거리**가 된다.
- 슬라이드 4: $β_1 = 0.8, β_2 = 0.6$ ($∥β∥ = 1$). 직선 $0.8X_1 + 0.6X_2 − 6 = 0$ 위의 점은 값 0, 초록 점들은 값 1.6과 −4 → 각각 직선에서 거리 1.6(한쪽), 4(반대쪽).

[그림: Ch9 · 5 Separating Hyperplanes]

- $f(X) = β_0 + β_1X_1 + ⋯ + β_pX_p$라 하면 hyperplane 한쪽은 $f(X) > 0$, 반대쪽은 $f(X) < 0$. 분류 규칙: $f(x)$의 부호($f < 0$이면 −1).
- 파랑을 $Y_i = +1$, 보라를 $Y_i = −1$로 코딩하면, **모든 $i$에 대해 $Y_i ⋅ f(X_i) > 0$**일 때 $f(X) = 0$을 **separating hyperplane**이라 한다.
- 분리 가능한 데이터라면 separating hyperplane은 **무수히 많다**(왼쪽 그림) → 그중 "가장 좋은" 것을 정의해야 한다.

### 2.2 Maximal margin classifier

[그림: Ch9 · 6 Maximal Margin Classifier]

모든 separating hyperplane 중에서 **두 클래스 사이의 간격(margin)을 가장 크게** 만드는 것을 고릅니다.

$$
\begin{aligned} & \text{maximize}_{β_0,β_1,…,β_p} M \\ & \text{subject to} ∑_{j=1}^p β_j^2 = 1, \\ & y_i(β_0 + β_1x_{i1} + ⋯ + β_px_{ip}) ≥ M ∀ i = 1, … , N \end{aligned}
$$

- 제약 $∑ β_j^2 = 1$ 덕분에 $y_i(β_0 + β^⊤x_i)$는 점 $i$와 hyperplane 사이의 (부호 있는) 거리. 두 번째 제약은 **모든 점이 올바른 쪽에, 거리 $M$ 이상 떨어져 있도록** 보장한다. 그 $M$을 최대화.
- **Support vector:** margin 경계 위에 놓여 hyperplane과 정확히 같은 거리 $M$에 있는 점들. **hyperplane은 오직 이 점들에 의해서만 결정**된다 — 나머지 점은 margin 밖에서 조금 움직여도 해가 변하지 않는다.

[그림: 판서 ⑨ 위: + / − 를 가르는 hyperplane과 margin · 아래: +가 가운데 몰려 있고 −가 둘러싼 경우 → separating hyperplane 미존재]

**내 필기**

점과 직선 사이의 거리가 SVM의 기본 거리. 각 점에서 hyperplane까지 그은 거리의 최솟값이 margin이고, 이 margin이 커야 좋다. 거리가 똑같이 $M$인 (그림의) 3개 점이 나중에 **support vector**라 불리며, 저 점들에 의해서만 hyperplane이 결정된다.

**교수님 강조 — Vapnik의 첫 아이디어**

녹음3 10:00–12:08

- "가장 좋은 선"을 정의하는 아이디어는 많을 수 있다(양쪽 거리의 차이 등). 그중 **계산이 잘 되고 이론이 아름다운 것**이 살아남는다.
- Vapnik의 아이디어: 중학교 때 배운 점–직선 거리 $\frac{∣ax + by + c∣}{\sqrt{a^2 + b^2}}$가 **SVM의 기본 공식**. 선을 그었을 때 모든 점의 거리 중 **최솟값(가장 가까운 점까지의 거리) = margin**을 보고, 이것을 **최대화**하는 선을 찾는다 — "가장 가까운 점이 가장 멀리 떨어지도록". 앞에서 "기분 나쁘다"던 선은 가장 가까운 점(빨강)까지의 margin이 더 작으니 나쁜 선이다.
- 한계: 현실에서는 두 클래스가 깔끔히 분리되지 않는다 → separating hyperplane이 **존재하지 않을 수 있다** (판서 ⑨ 아래 그림).

**교수님 강조 — 슬라이드 6의 식 읽기: 왜 $∑ β_j^2 = 1$ 인가**

녹음3 21:09–25:29

- 점 $x_i$와 hyperplane의 거리는 $\frac{∣β_0 + β_1x_{i1} + ⋯ + β_px_{ip}∣}{\sqrt{β_1^2 + ⋯ + β_p^2}}$. $y_i$를 $f$의 부호로 정의했으므로(올바르게 분류되면) 절댓값 대신 **$y_i × f(x_i)$**로 써도 같다.
- 직선의 방정식은 모든 계수에 상수 $c$를 곱해도 **같은 직선**이고 거리도 변하지 않는다(분자·분모에 $c$가 나와 약분). 즉 같은 hyperplane을 나타내는 계수가 무한히 많으니 **조건을 하나 줘서 유일하게** 만들어도 된다 → 계산이 편하도록 분모를 1로: $∑_j β_j^2 = 1$. 그러면 $y_i(β_0 + ⋯ + β_px_{ip})$가 **정확히 점–직선 거리**.
- "모든 점의 거리가 $M$ 이상이 되도록 보장하면서 $M$을 최대화" = 최소 거리를 최대화 = margin $M$. 선에서 먼 점은 최솟값이 될 수 없으니 볼 필요도 없다. 그림에서는 정확히 같은 거리의 점 3개 = **support vector**, 이 점들에 의해서만 hyperplane이 결정되고, 나머지 바깥 점들은 위치를 바꿔 봐도 결과가 같다.
- 이 최적화 문제를 푸는 solver는 이미 잘 알려져 있으니 직접 풀 걱정은 할 필요 없다.

### 2.3 분리 불가능하거나 noisy한 데이터

[그림: Ch9 · 7 Non-separable Data]

[그림: Ch9 · 8 Noisy Data]

- **분리 불가능:** 선형 경계로 완벽히 가를 수 없으면 maximal margin classifier는 **해가 없다**. 현실 데이터는 대부분 이렇다($N < p$가 아닌 한).
- **분리 가능하지만 noisy:** 점 하나만 추가돼도(오른쪽) hyperplane이 크게 바뀌고 margin이 아주 좁아진다 → 개별 관측치에 **극도로 민감(high variance)**하고 과적합 위험.
- 해결: 몇 개는 틀리는 것을 허락하는 대신 margin을 넓게 → **support vector classifier가 "soft margin"을 최대화**.

**내 필기**

데이터 하나가 안쪽으로 들어간 상황 — 원래 hyperplane(점선)이 더 좋아 보인다. 그 점은 noise처럼 보고, **틀린 것을 허락하되 margin이 더 큰 separating hyperplane이 낫다**는 생각이 support vector classifier.

### 2.4 Support vector classifier (soft margin)

[그림: Ch9 · 9 Support Vector Classifier]

$$
\begin{aligned} & \text{maximize}_{β_0,…,β_p, ϵ_1,…,ϵ_n} M \\ & \text{subject to} ∑_{j=1}^p β_j^2 = 1, \\ & y_i(β_0 + β_1x_{i1} + ⋯ + β_px_{ip}) ≥ M(1 − ϵ_i), \\ & ϵ_i ≥ 0, ∑_{i=1}^n ϵ_i ≤ C \end{aligned}
$$

- $ϵ_i$ = **slack variable**: 관측치 $i$가 margin을 얼마나 침범했는지.
  - $ϵ_i = 0$: margin 바깥 올바른 쪽 (문제 없음)
  - $0 < ϵ_i ≤ 1$: margin은 침범했지만 hyperplane 기준으로는 올바른 쪽
  - $ϵ_i > 1$: hyperplane의 **반대쪽 → 오분류**
- $C$ = 침범의 총량에 대한 **budget(예산)**. $ϵ_i > 1$인 점은 예산을 1 이상 쓰므로 **오분류 개수는 최대 $C$개**. $C = 0$이면 maximal margin classifier.
- **Support vector** = margin 위에 있거나 margin을 침범한 점. 이 점들만 hyperplane을 결정한다 → margin 밖에 멀리 있는 점에 둔감(robust).

**교수님 강조 — $ϵ_i$ 에 숫자를 넣어 보라**

녹음3 26:40–29:53

- 점 하나가 상대 진영 깊숙이 들어온 경우, 그 점까지 맞추려고 hyperplane을 옮기는 것보다 **일부러라도 한두 개 틀리는 것을 허락**하고 margin이 더 큰 hyperplane을 찾는 게 낫다 — 그 근처에서는 어차피 두 라벨이 모두 나올 수 있고, 그 점은 noise일 가능성이 높으니까. **soft margin** = 몇 개 틀리는 것을 허락했을 때의 margin.
- 모든 $ϵ_i = 0$이면 maximal margin classifier와 **정확히 같은 문제**.
- $ϵ_i = 2$를 넣어 보면 우변 $M(1 − ϵ_i) = −M$ → $y_if(x_i)$가 **음수여도 허락** = hyperplane 상으로는 +로 예측했지만 실제는 −1인, 즉 **오분류**를 허락. $ϵ_i > 1$이면 오분류.
- 하지만 무한정 허락할 수는 없으니 $ϵ_i$의 총합을 **budget $C$**로 제한("한 3개 정도 틀리는 건 허용해 줄게"). 이 budget constraint 하에서 허용한 것들을 제외한 나머지에 대해 margin을 최대화한다.

[그림: Ch9 · 10 C is a regularization parameter — 왼쪽 위(큰 C, 넓은 margin)에서 오른쪽 아래(작은 C, 좁은 margin)로]

| $C$ (ISLR의 budget) | margin | support vector | bias / variance |
| --- | --- | --- | --- |
| **크다** | 넓다 (침범 많이 허용) | 많다 | bias ↑, variance ↓ |
| **작다** | 좁다 (침범 거의 불허) | 적다 | bias ↓, variance ↑ |

$C$는 bias–variance trade-off를 조절하는 tuning parameter이며, 보통 **cross-validation**으로 정합니다.

**교수님 강조 — C는 "싸움"의 조절 장치**

녹음3 30:00–32:00

- 이 문제도 생각보다 쉽게 풀린다 — 선형 등식·부등식 제약이 있는 최적화는 R이나 Python의 최적화 루틴으로 다 풀린다. $ϵ_i$의 이름은 **slack variable**("나 좀 봐줘"의 slack).
- $C$를 크게 잡으면 **많이 틀리는 것을 허락**하는 대신 margin이 큰 hyperplane을 찾는다. 많이 틀리면서 margin을 크게 갈 것인가, 덜 틀리면서 margin을 조금 작게 갈 것인가의 **싸움** → 모를 때는 늘 그렇듯 **cross-validation**.

**헷갈리기 쉬운 점 — C의 방향**

교재(ISLR)의 $C$는 **"허용 예산"**이라 클수록 margin이 넓어집니다. 그런데 R `e1071::svm(cost=)`, Python `sklearn.svm.SVC(C=)`의 cost/C는 **"침범에 대한 벌점"**이라 **클수록 margin이 좁아집니다**(정반대). 시험에서는 교재 정의를 따르되, 어떤 정의인지 먼저 확인하세요.

**내 필기**

$ϵ_i$가 들어오면 우변이 $M(1 − ϵ_i)$로 작아지며 음수까지 허락 — hyperplane 상으로는 +로 예상했지만 실제로는 반대쪽일 수 있음(오분류 허용). 허락하는 정도의 총합이 budget, 그 안에서 margin을 최대화. **C가 크면 틀리는 걸 많이 허락하므로 margin이 커진다.** 틀리지 않게 좁은 margin으로 갈지, 넓은 margin으로 갈지 모르겠으면 CV.

### 2.5 선형 경계의 한계 → feature expansion

[그림: Ch9 · 11 Linear boundary can fail]

[그림: Ch9 · 12 Feature Expansion]

- 가운데 띠에 한 클래스가 몰려 있으면 $C$를 어떻게 정해도 선형 경계는 실패한다.
- **Feature expansion:** $X_1^2, X_1^3, X_1X_2, X_1X_2^2, …$ 같은 변환을 특징으로 추가해 $p$차원 → $M > p$차원으로 확장하고, 확장된 공간에서 support vector classifier를 적합한다.
- 확장 공간의 **선형(hyperplane)** 경계는 원래 공간에서 **비선형** 경계가 된다. 예: $(X_1, X_2, X_1^2, X_2^2, X_1X_2)$를 쓰면
  

$$
β_0 + β_1X_1 + β_2X_2 + β_3X_1^2 + β_4X_2^2 + β_5X_1X_2 = 0
$$

  → 원래 공간에서는 2차 곡선(원뿔곡선, conic section).

[그림: Ch9 · 13 Cubic Polynomials — 변수 2개 → 9개로 확장, 확장 공간에서 푼 SVC가 원래 공간의 비선형 경계를 만든다]

[그림: 판서 ⑩ $(x_1, x_2)$ 평면에서는 + 가 가운데, − 가 바깥 → 직선으로 분리 불가. $(x_1^2, x_2^2)$ 공간으로 보내면 hyperplane(직선)으로 분리 가능 → 원래 공간에서는 $ax_1^2 + bx_2^2 + c = 0$ (타원)]

**내 필기**

평면으로 쪼개는 게 아니라 온갖 기묘한 곡선을 찾는 것처럼 보이지만, **고차원에서는 평면(hyperplane)으로 기술되는 형태**. 제곱 변수·곱 변수로 feature를 확장하면(예: 5차원) 거기서는 평면으로 갈라진다 → 원래 공간에서 non-linear decision boundary. 정리: **slack을 주고, feature extension으로 해결**한다.

**교수님 강조 — 판서 ⑩ 풀이: 제곱 축으로 보내면 직선이 된다**

녹음3 13:07–18:06

- 흐름 정리: ① 완벽히 분리되면 margin 최대 hyperplane → ② 섞이면 몇 개 틀리는 것을 허락하되 **총합에 제약**(slack) → support vector classifier → ③ 그래도 안 되는 경우: +가 가운데 몰려 있고 −가 둘러싸면 **몇 개를 봐줘도 늘 다 틀린다**.
- (학생 아이디어) 원 모양으로 자르면 되는데, 그건 평면이 아니다. 그래도 평면처럼 다룰 수 있다: 축을 $x_1^2, x_2^2$로 바꾸면 안쪽 점(예: $(0.1, 0.1)$)은 제곱해도 아주 작고, 바깥 점(예: $(1, 0), (−1, 0), (0, 1)$)은 1 근처 → **제곱 공간에서는 직선으로 분리**. 그 hyperplane $ax_1^2 + bx_2^2 + c = 0$은 원래 공간의 **원·타원**.
- 그런데 $x_1^2, x_2^2$면 충분할까? 어떤 문제는 $x_1^4$이나 훨씬 고차원 축이 필요할 수 있고, 우리는 **어떤 축(좌표)을 잡아야 hyperplane으로 갈리는지 모른다**. 이걸 컴퓨터가 자동으로 해 주면 좋겠다 → 미리 **무한 개의 축**으로 만들어 둔 "마법 같은" 함수 = **kernel**. 무한 차원으로 보내는 계산을 전혀 하지 않고 그 효과를 내 주는 도구라서 무한 차원을 쉽게 다룰 수 있고, 수학적으로도 아름답다.

**교수님 강조 — "hyperplane"이라는 표현의 마법**

녹음3 32:00–36:17

- 설명변수를 충분히 많이(고차원으로) 보내면 **무조건 선형 평면으로 가를 수 있다**는 수학적 증명도 있다. 어떤 의미에서는 "거짓말" — 실제로는 온갖 기묘한 곡선을 찾는 것인데, **고차원에서는 평면으로 기술**되니 여전히 hyperplane이라 부를 수 있다는 표현이 좋은 인상을 준 것.
- $x_1, x_2$ 두 변수 문제도 제곱·곱 변수를 만들어 5차원 공간 $(x_1, x_2, x_1^2, x_2^2, x_1x_2)$에 놓으면, 2차원에서 원처럼 보이던 경계가 5차원에서는 평면으로 갈라진다. 그 hyperplane은 원래 공간에서 원·타원·쌍곡선 등 온갖 non-linear decision boundary.
- **Vapnik의 기본 아이디어 요약:** 분리가 안 되면 **slack**을 주고, 비선형 경계가 필요하면 **feature extension으로 고차원의 선형 경계**를 찾는다.

**수업 진도 메모**

녹음3 35:13

11/18 강의는 여기(feature expansion)까지 진행됐습니다. 교수님: "어떤 feature를 쓸지 모르니 무한대까지 확장할 텐데, 그러면 계산이 복잡하다. 아무 계산 없이 **kernel**만 들고 오면 알아서 해 준다는 것이 다음 내용." → 아래 **2.6 이후(kernel, 예제, OVA/OVO, hinge loss)와 2.10 보충 자료는 다음 시간 예습용**으로 슬라이드 기반으로 정리했습니다.

### 2.6 Inner product와 kernel (다음 시간 예습)

[그림: Ch9 · 14 Nonlinearities and Kernels]

[그림: Ch9 · 15 Inner products and support vectors]

- 다항식 확장은 차원이 높아지면 금방 "wild"해진다(특징 수 폭증). 더 우아하고 통제된 방법이 **kernel**이고, 이를 이해하려면 SVC에서 **inner product(내적)**의 역할을 알아야 한다.
- 내적: $⟨x_i, x_{i^′}⟩ = ∑_{j=1}^p x_{ij}x_{i^′j}$
- 선형 SVC는 다음처럼 쓸 수 있다 ($n$개 파라미터 $α_i$):
  

$$
f(x) = β_0 + ∑_{i=1}^n α_i⟨x, x_i⟩
$$

  $α_1, … , α_n, β_0$를 추정하는 데 필요한 것은 훈련 관측치 모든 쌍의 내적 $\binom{n}{2}$개뿐이다.
- 대부분의 $\hat{α}_i$는 0이고, **support vector에서만 0이 아니다**:
  

$$
f(x) = β_0 + ∑_{i∈\mathcal{S}} \hat{α}_i⟨x, x_i⟩, \mathcal{S} = \{i : \hat{α}_i > 0\} (\text{support set})
$$

[그림: Ch9 · 16 Kernels and Support Vector Machines]

[그림: Ch9 · 17 Radial Kernel]

- 관측치 사이의 내적만 계산할 수 있으면 SV classifier를 적합할 수 있다. 내적을 **kernel function** $K(x_i, x_{i^′})$으로 바꾸면 → **support vector machine**:
  

$$
f(x) = β_0 + ∑_{i∈\mathcal{S}} \hat{α}_iK(x, x_i)
$$

- **Polynomial kernel** (차수 $d$): $K(x_i, x_{i^′}) = (1 + ∑_{j=1}^p x_{ij}x_{i^′j})^d$ — $\binom{p+d}{d}$개 기저함수로 이루어진 $d$차 다항식 확장 공간의 내적을, 확장 없이 계산해 준다. (셀프 테스트에서 $p = 2, d = 2$를 직접 확인)
- **Radial kernel**: $K(x_i, x_{i^′}) = exp ( − γ ∑_{j=1}^p(x_{ij} − x_{i^′j})^2)$ — 암묵적인(implicit) 특징 공간이 **매우 고차원(무한 차원)**. 멀리 떨어진 훈련점은 $K ≈ 0$이라 예측에 거의 기여하지 않는 **국소적(local)** 성질. 대부분의 차원을 강하게 눌러(squash) variance를 통제한다. $γ$가 크면 더 국소적·유연 → 과적합 위험.

**내 필기**

Kernel은 원래 축을 평면으로 분리시키기 위해 **어떤 축으로 보내야 할지 모를 때, 무한대의 축으로 보내 주는 장치** 같은 것 — 그래서 무한 차원을 쉽게 다룰 수 있는 도구.

왜 내적만으로 충분한지(=왜 kernel trick이 가능한지)는 2.10 보충 자료에서 primal → dual 유도로 한 단계씩 확인합니다.

### 2.7 예제 — 시뮬레이션 데이터와 Heart 데이터 (다음 시간 예습)

[그림: Ch9 · 18 Polynomial Kernel On Sim Data (degree 4)]

[그림: Ch9 · 19 Radial Basis Kernel]

| 시뮬레이션 데이터 | Training error | Test error | Bayes error |
| --- | --- | --- | --- |
| SVM, polynomial kernel (degree 4) | 0.180 | 0.245 | 0.210 |
| SVM, radial kernel | 0.160 | **0.218** |

비선형 경계를 허용하자 test error가 크게 낮아졌고, radial kernel은 Bayes error(0.210, 이론적 최소)에 더 가깝다.

[그림: Ch9 · 20 Heart Data — training ROC]

[그림: Ch9 · 21 Heart Test Data — test ROC]

- **ROC curve:** 분류 임계값을 0 대신 $t$로 두고($\hat{f}(X) > t$이면 양성) $t$를 움직이며 false positive rate와 true positive rate를 기록한 곡선. 왼쪽 위로 붙을수록 좋다.
- Training ROC에서는 radial kernel $γ = 10^{−1}$이 거의 완벽 → 하지만 test ROC에서는 오히려 나쁨 = **과적합**($γ$가 크면 너무 유연). Test에서는 SVC와 LDA가 비슷하게 좋다.

### 2.8 클래스가 3개 이상일 때 — OVA vs OVO (다음 시간 예습)

[그림: Ch9 · 22 SVMs: more than 2 classes?]

|  | OVA (One versus All) | OVO (One versus One) |
| --- | --- | --- |
| 적합하는 분류기 수 | $K$개: 클래스 $k$ vs 나머지 | $\binom{K}{2}$개: 모든 쌍 |
| 새 관측치 $x^∗$ 분류 | $\hat{f}_k(x^∗)$가 가장 큰 클래스 | 쌍별 대결에서 가장 많이 이긴 클래스 |

어느 쪽? $K$가 너무 크지 않으면 **OVO**.
