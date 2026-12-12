<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 11차시 학습자료 (HTML 학습자료 변환본) (4/4)

> 원본: `machine_learning_for_health_science/20261118/ML4HS_20261118_study_guide.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 674개
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님). 수식은 HTML 렌더링에서 TeX로 복원한 근사입니다.
> [◀ 이전 부분](study_guide_summary_part03.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
### 3.5 셀프 테스트

문제를 먼저 풀어 보고 펼쳐서 확인하세요. (PDF에는 정답이 펼쳐진 상태로 들어 있습니다.)

#### A. O / X (개념 확인)

**▸ A1. 트리에서 한 노드를 둘로 나누면 RSS는 늘어날 수도 있다.**

**X.** 각 자식 노드가 자기 평균으로 예측하므로 두 자식 RSS의 합은 부모 RSS보다 작거나 같다. 그래서 "감소폭"으로 분할을 고른다.

**▸ A2. Recursive binary splitting은 RSS를 최소화하는 최적의 박스 분할을 찾아 준다.**

**X.** 모든 분할을 고려하는 것은 computationally infeasible해서, 각 단계의 최선만 고르는 greedy 근사(현실과의 타협)이다.

**▸ A3. Cost complexity pruning에서 $α$ 가 커질수록 선택되는 subtree의 terminal node 수는 줄어든다.**

**O.** $α∣T∣$가 leaf 수에 대한 벌점이기 때문.

**▸ A4. Bagging에서는 각 bootstrap 트리를 CV로 가지치기한 뒤 평균한다.**

**X.** 크게 키운 트리를 가지치기 없이 쓴다. 각 트리는 bias가 작고 variance가 큰데, 평균이 variance를 줄여 준다. (트리마다 best tree를 찾으려면 계산이 너무 복잡하기도 하다.)

**▸ A5. Random forest에서 $m = p$ 로 두면 bagging과 같다.**

**O.**

**▸ A6. Random forest는 트리 수 $B$ 를 너무 크게 하면 과적합된다.**

**X.** $B$를 늘리면 오차가 어느 수준에서 안정될 뿐 과적합되지 않는다. (boosting은 과적합 가능)

**▸ A7. Boosting에서 $d = 1$ 인 stump를 쓰면 변수 간 상호작용이 없는 additive model이 된다.**

**O.** 각 트리가 변수 하나만 쓰므로 $\hat{f}(x) = ∑_j f_j(x_j)$ 꼴이 된다.

**▸ A8. Variable importance가 큰 변수는 결과 $y$ 의 원인이다.**

**X.** 예측에 대한 기여도일 뿐 인과성을 담보하지 않는다. permutation은 물리적으로 불가능한 조합을 만들 수도 있다.

**▸ A9. Maximal margin classifier는 어떤 데이터에서도 해가 존재한다.**

**X.** 선형 분리가 가능할 때만 존재한다. (판서 ⑨ 아래 그림: hyperplane 미존재)

**▸ A10. ISLR의 support vector classifier에서 $C$ 를 키우면 support vector의 수가 늘어난다.**

**O.** 침범 허용 예산이 커져 margin이 넓어지고, margin 위·안의 점(=support vector)이 늘어난다. bias ↑, variance ↓.

**▸ A11. margin 바깥의 (support vector가 아닌) 점을 조금 움직여도 SVC의 hyperplane은 변하지 않는다.**

**O.** 해는 support vector에만 의존한다 (hinge loss = 0, KKT에서 $α_i = 0$).

**▸ A12. Radial kernel에서 $γ$ 를 크게 하면 training ROC는 좋아지지만 test 성능은 나빠질 수 있다.**

**O.** Heart 데이터 예제(슬라이드 20–21)의 $γ = 10^{−1}$.

**▸ A13. 클래스 확률을 추정하는 것이 목적이면 SVM이 로지스틱 회귀보다 낫다.**

**X.** 확률이 필요하면 로지스틱 회귀.

**▸ A14. $B$ 가 충분히 크면 bagging의 OOB error는 LOOCV error와 거의 같다.**

**O.** 각 관측치를 그 관측치를 쓰지 않은 트리들(약 $B/3$개)로만 예측하기 때문.

#### B. 계산 문제

**▸ B1. 한 노드에 클래스 A 60개, B 20개가 있다. 분류 오류율, Gini index, cross-entropy(자연로그)를 구하라.**

$\hat{p}_A = 0.75, \hat{p}_B = 0.25$

- 오류율 $E = 1 − 0.75 = 0.25$
- Gini $= 2(0.75)(0.25) = 0.375$
- Entropy $= −(0.75 \ln 0.75 + 0.25 \ln 0.25) = 0.216 + 0.347 ≈ 0.562$

**▸ B2. 부모 노드 (400, 400). 분할 A → (300,100) | (100,300), 분할 B → (200,400) | (200,0). 오류율과 Gini(노드 크기로 가중)로 각각 비교하라.**

- 오류율: A = $\frac{400}{800}(0.25) + \frac{400}{800}(0.25) = 0.25$, B = $\frac{600}{800} ⋅ \frac{1}{3} + \frac{200}{800} ⋅ 0 = 0.25$ → **똑같다**.
- Gini: A = $0.5(0.375) + 0.5(0.375) = 0.375$, B = $0.75 ⋅ 2 ⋅ \frac{1}{3} ⋅ \frac{2}{3} + 0.25 ⋅ 0 ≈ 0.333$ → **B가 더 좋다**(부모 0.5에서 더 많이 감소).

교훈: 오류율은 순수(pure) 노드를 만드는 분할을 구별하지 못한다. 그래서 트리를 키울 때는 Gini/entropy를 쓴다.

**▸ B3. 분산이 $σ^2 = 1$ 인 예측값 $B = 100$ 개를 평균낸다. 쌍별 상관이 $ρ = 0$ , $0.1$ , $0.5$ 일 때 평균의 분산은?**

$\operatorname{Var} (\bar{Z}) = ρσ^2 + \frac{1 − ρ}{B}σ^2$

- $ρ = 0$: $0.01$
- $ρ = 0.1$: $0.1 + 0.009 = 0.109$
- $ρ = 0.5$: $0.5 + 0.005 = 0.505$

$B$를 아무리 키워도 $ρσ^2$ 아래로는 못 내려간다 → bagging 트리들은 강한 변수(예: 늘 맨 위에 나오는 $X_1$) 때문에 상관이 높고, random forest는 분할 후보를 $m$개로 제한해 $ρ$를 낮춘다.

유도: $\operatorname{Var} (\frac{1}{B} ∑ Z_b) = \frac{1}{B^2}[Bσ^2 + B(B − 1)ρσ^2] = ρσ^2 + \frac{1−ρ}{B}σ^2$

**▸ B4. 크기 $n$ 인 데이터에서 bootstrap 표본(복원추출 $n$ 개)에 특정 관측치가 한 번도 뽑히지 않을 확률은? $n = 10$ 과 $n → ∞$ 일 때 값은?**

$(1 − 1/n)^n$. $n = 10$: $0.9^{10} ≈ 0.349$. $n → ∞$: $e^{−1} ≈ 0.368$. → 트리마다 약 1/3이 OOB, 약 2/3(63.2%)가 사용된다.

**▸ B5. Subtree 후보: $T_a$ ( $∣T∣ = 8$ , RSS=100), $T_b$ ( $∣T∣ = 5$ , RSS=120), $T_c$ ( $∣T∣ = 2$ , RSS=200). $α = 5, 10, 30$ 일 때 각각 어떤 트리가 선택되나?**

| $α$ | $T_a$ | $T_b$ | $T_c$ | 선택 |
| --- | --- | --- | --- | --- |
| 5 | 140 | 145 | 210 | $T_a$ |
| 10 | 180 | 170 | 220 | $T_b$ |
| 30 | 340 | 270 | 260 | $T_c$ |

$α$가 커질수록 작은 트리가 선택된다.

**▸ B6. Boosting ( $λ = 0.1$ ): 관측치 1의 $y_1 = 10$ , 첫 번째 트리의 예측 $\hat{f}^1(x_1) = 8$ 이다. 첫 단계 후 $\hat{f}(x_1)$ 과 잔차 $r_1$ 은?**

처음 $\hat{f} = 0, r_1 = y_1 = 10$. 업데이트: $\hat{f}(x_1) = 0 + 0.1 × 8 = 0.8$, $r_1 = 10 − 0.1 × 8 = 9.2$. 다음 트리는 $r$을 반응변수로 적합한다 → **조금씩(slowly)** 배운다.

**▸ B7. Hyperplane $2X_1 + X_2 − 4 = 0$ 과 점 $(3, 3)$ 사이의 거리는? 점은 어느 쪽에 있나?**

$f(3, 3) = 6 + 3 − 4 = 5 > 0$ → 양(+)의 쪽. 거리 $= \frac{∣5∣}{\sqrt{2^2 + 1^2}} = \frac{5}{\sqrt{5}} = \sqrt{5} ≈ 2.24$.

**▸ B8. $p = 2, d = 2$ 인 polynomial kernel $K(x, z) = (1 + x_1z_1 + x_2z_2)^2$ 이 어떤 특징 사상 $ϕ$ 의 내적 $⟨ϕ(x), ϕ(z)⟩$ 임을 보여라. 기저함수는 몇 개인가?**

$$
\begin{aligned} (1 + x_1z_1 + x_2z_2)^2 & = 1 + 2x_1z_1 + 2x_2z_2 \\ & \quad + x_1^2z_1^2 + x_2^2z_2^2 + 2x_1x_2z_1z_2 \end{aligned}
$$

$ϕ(x) = (1, \sqrt{2}x_1, \sqrt{2}x_2, x_1^2, x_2^2, \sqrt{2}x_1x_2)$로 두면 정확히 $⟨ϕ(x), ϕ(z)⟩$. 기저 6개 $= \binom{p+d}{d} = \binom{4}{2}$. Kernel은 6차원 특징을 만들지 않고도 그 공간의 내적을 계산한다.

**▸ B9. 클래스가 $K = 4$ 개일 때 OVA와 OVO는 각각 몇 개의 이진 SVM을 적합하나?**

OVA: 4개, OVO: $\binom{4}{2} = 6$개.

**▸ B10. Hinge loss $\max [0, 1 − y_if(x_i)]$ 를 $y_if(x_i) = 2, 1, 0.5, −1$ 일 때 계산하고, 어떤 점이 해에 영향을 주는지 말하라.**

각각 0, 0, 0.5, 2. $y_if(x_i) ≥ 1$인 점(앞의 둘)은 손실이 0이라 해에 영향이 없고, margin 위($= 1$, 경계)·안쪽·반대쪽 점이 support vector로서 해를 결정한다.

**▸ B11. SVC에서 $ϵ_i = 0, 0.4, 1.7$ 은 각각 어떤 상황인가? 예산 $C = 3$ 이면 오분류는 최대 몇 개인가?**

$ϵ_i = 0$: margin 바깥 올바른 쪽. $0.4$: margin 침범, hyperplane 기준으로는 올바른 쪽. $1.7$: hyperplane 반대쪽(오분류). 오분류 점은 각각 예산을 1보다 많이($ϵ_i > 1$) 쓰므로 오분류 개수는 $C$를 넘을 수 없다 — 교재 표현: "최대 $C$개". (엄밀히 따지면 $∑ ϵ_i ≤ 3$에서 $ϵ_i > 1$인 점은 최대 2개)

#### C. 서술형

**▸ C1. Decision tree에서 objective function과 computational algorithm을 구분해 설명하라.**

**목적함수:** 예측변수 공간을 박스 $R_1, … , R_J$로 나누어 $∑_j ∑_{i∈R_j}(y_i − \hat{y}_{R_j})^2$를 최소화(가지치기까지 포함하면 $+α∣T∣$ 벌점). **알고리즘:** 가능한 모든 분할을 보는 것은 계산 불가능하므로 top-down·greedy한 recursive binary splitting으로 근사 — 각 단계에서 한 변수·한 절단점씩 RSS 감소가 최대인 분할을 고른다. 즉 목적은 전역 최적이지만 알고리즘은 현실과 타협한 것이고, 그래서 결과 트리는 최적을 보장하지 않으며 과적합되기 쉽다. 새 방법을 볼 때는 "무엇을 최적화하는가"를 먼저 확인해야 한다.

**▸ C2. 트리를 일찍 멈추지 않고 크게 키운 다음 가지치기하는 이유는?**

"RSS 감소가 임계값 이상일 때만 분할"은 short-sighted하다. 지금은 쓸모없어 보이는 분할 뒤에 RSS를 크게 줄이는 좋은 분할이 올 수 있다. 그래서 $T_0$를 끝까지 키운 뒤 cost complexity pruning으로 $α$마다 최적 subtree를 얻고, CV로 $α$를 고른다.

**▸ C3. Bagging이 예측을 개선하는 원리와, random forest가 bagging을 개선하는 이유를 분산 식으로 설명하라.**

단일 트리는 작은 데이터 변화에도 분할 임계값이 바뀌어 예측이 크게 흔들린다(high variance). 독립인 예측 $B$개를 평균하면 분산이 $σ^2/B$로 줄지만, 여러 훈련 데이터가 없으므로 bootstrap으로 대신한다. 그러나 bootstrap 트리들은 같은 강한 변수로 비슷하게 분할해 상관 $ρ$가 높고, 평균의 분산은 $ρσ^2 + \frac{1−ρ}{B}σ^2$이라 $ρσ^2$ 밑으로 내려가지 않는다. RF는 분할마다 $m$개 변수만 후보로 허락해 트리 간 상관을 낮춘다(decorrelate) → 분산이 더 줄어든다.

**▸ C4. Boosting의 아이디어와 세 tuning parameter의 역할을 설명하고 random forest와 비교하라.**

큰 트리 하나로 데이터를 "세게(hard)" 맞추는 대신, 현재 모형의 잔차에 **작은 트리**를 적합하고 $λ$만큼만 더해 가며 **천천히(slowly)** 배운다. 잘 못 맞추는 영역을 다음 트리가 공략한다. $B$: 트리 수(너무 크면 과적합 → CV), $λ$: learning rate(작을수록 천천히, 큰 $B$ 필요), $d$: 트리당 분할 수 = 상호작용 깊이($d = 1$이면 additive). RF는 튜닝에 robust하지만 boosting보다 약간 성능이 낮다는 보고가 많고, boosting은 튜닝을 잘하면 더 좋지만 튜닝이 복잡하다.

**▸ C5. Maximal margin classifier → support vector classifier → support vector machine의 흐름을, 각 단계가 해결하는 문제 중심으로 설명하라.**

MMC: 분리 가능한 데이터에서 margin을 최대화하는 separating hyperplane. 한계: 분리 불가능하면 해가 없고, noisy하면 점 하나에 지나치게 민감. SVC: slack $ϵ_i$와 budget $C$로 일부 침범·오분류를 허락하는 soft margin → robust, $C$로 bias–variance 조절. 한계: 경계가 선형. SVM: feature를 확장하면 고차원의 hyperplane이 원래 공간의 비선형 경계가 되는데, SVC가 내적만으로 풀리므로 내적을 kernel로 바꿔 확장을 암묵적으로(무한 차원까지) 처리한다.

**▸ C6. Maximal margin classifier가 내적만 필요하다는 것을 primal → dual 유도로 보여라.**

Primal $\min \frac{1}{2}∥w∥^2 \text{s.t.} y_i(w^⊤x_i + b) ≥ 1$. Lagrangian $L = \frac{1}{2}∥w∥^2 − ∑ α_i[y_i(w^⊤x_i + b) − 1]$. 정상성: $w = ∑ α_iy_ix_i$, $∑ α_iy_i = 0$. 대입하면 dual $\max _α ∑ α_i − \frac{1}{2} ∑_{i,j} α_iα_jy_iy_j⟨x_i, x_j⟩$ ($α_i ≥ 0, ∑ α_iy_i = 0$) — 데이터는 Gram matrix로만 등장. KKT로 $α_i > 0$인 점은 margin 위(support vector)뿐이고, $b = y_s − ∑_{i∈S} α_iy_i⟨x_i, x_s⟩$, 예측 $f(x) = ∑_{i∈S} α_iy_i⟨x_i, x⟩ + b$. 모든 곳에서 내적만 쓰므로 $k(x_i, x_j) = ⟨ϕ(x_i), ϕ(x_j)⟩$로 바꾸는 kernel trick이 가능하다.

**▸ C7. Support vector classifier를 loss + penalty 형태로 쓰고, 로지스틱 회귀와 비교하라. 언제 무엇을 쓰나?**

$\min ∑_i \max [0, 1 − y_if(x_i)] + λ ∑_j β_j^2$ = hinge loss + ridge penalty. Hinge loss는 $y_if(x_i) ≥ 1$이면 0이라 support vector만 해에 영향을 주고, 로지스틱 손실(음의 로그우도)은 모양이 비슷하지만 0이 되지 않는다. 클래스가 (거의) 분리 가능하면 SVM이 유리, 아니면 ridge LR과 비슷, 확률이 필요하면 LR, 비선형 경계는 kernel SVM이 흔히 쓰인다.

**▸ C8. (보건의료 맥락) 랜덤 포레스트로 질병 위험을 예측한 결과를 임상 연구자에게 설명할 때 주의할 점은?**

예측 성능은 좋아도 개별 변수의 역할을 설명하기 어렵다. Variable importance(RSS/Gini 감소, permutation)나 SHAP은 **예측 기여도**이지 인과 효과가 아니며, 도메인 상식과 충돌할 수 있다. permutation은 비현실적인 변수 조합을 만들 수 있다. 결과를 "이 변수를 바꾸면 위험이 줄어든다"로 해석하면 안 되고, 튜닝(어떤 grid에서 CV를 했는지)과 검증 방법도 함께 보고해야 한다.

#### D. 교수님이 수업 중 던진 질문

수업에서 교수님이 학생들에게 직접 물어본 질문들입니다. 답을 소리 내어 설명해 보세요.

**▸ D1. 트리가 과적합되었다. 예측력이 좋도록 "중간에" 멈추려면 어떻게 해야 할까? 녹음1 21:02**

미리 분할 수를 정하거나 RSS 감소폭이 작으면 멈추는 방식은 short-sighted하다(뒤에 큰 감소가 올 수 있음). 그래서 **끝까지 키운 다음 불필요한 가지를 잘라내는** 방식(backward 선택과 비슷)을 쓴다.

**▸ D2. 그럼 불필요한 가지는 어떻게 없앨까? 저장된 RSS만 보면 안 되는 이유는? 녹음1 24:06**

RSS만 보면 무조건 쪼개는 쪽이 낫다. 합치는 것을 정당화하려면 새 데이터에서의 예측오차를 봐야 하는데(CV), 가지마다 CV를 하는 것은 너무 번거롭다 → AIC처럼 복잡도에 벌점을 주는 $\text{RSS} + α∣T∣$를 쓰고, $α$ 하나만 CV로 고른다.

**▸ D3. Gini index를 가장 많이 줄이는 분할을 고르는 것은 말이 되는 기준인가? 녹음1 34:09**

$2p(1 − p)$는 $p = \frac{1}{2}$에서 최대, $p = 0$이나 $1$에서 0. Gini를 빠르게 줄인다는 것은 자식 노드를 1이나 0 한쪽으로 가득 채운다는 뜻 → 그 노드의 클래스를 정확히 알 수 있으므로 타당하다(purity measure).

**▸ D4. 변수의 중요도를 어떻게 재면 좋을까? permutation 방식의 심각한 문제는? 녹음2 40:57**

예측력 기준 — 변수를 넣었을 때와 뺐을 때의 정확도 차이. permutation은 그 변수만 섞어서 재적합 없이 예측 저하를 본다. 문제: 변수들이 서로 연관되어 있으면(평수와 화장실 크기) 섞는 순간 "15평 집에 30평 화장실" 같은 **불가능한 조합**으로 평가하게 된다. 또 어떤 VIP도 인과성을 담보하지 않는다.

**▸ D5. 두 클래스를 가르는 직선이 수백 개 있다. 가장 좋은 것을 고르고 그 이유를 수학적으로 표현하라. 녹음3 07:35**

각 점과 직선 사이 거리의 **최솟값(margin)**을 **최대화**하는 직선 — 가장 가까운 점이 가장 멀리 떨어지게. 계수의 상수배는 같은 직선이므로 $∑ β_j^2 = 1$로 정규화해 유일하게 만들면 $\max M \text{s.t.} y_i(β_0 + β^⊤x_i) ≥ M$.

**▸ D6. 슬랙을 줘도 안 되는 경우(+가 가운데, −가 바깥)는 어떻게 풀까? 녹음3 14:05**

축을 $x_1^2, x_2^2$로 바꾸면(feature expansion) 직선으로 분리된다. 그 직선 $ax_1^2 + bx_2^2 + c = 0$은 원래 공간의 원·타원. 어떤 축이 필요한지 모를 때는 무한 차원으로 보내는 효과를 계산 없이 내 주는 kernel을 쓴다(다음 시간).

**▸ D7. $ϵ_i = 2$ 를 SVC 제약식에 넣으면 무슨 뜻이 되나? 녹음3 28:45**

$y_if(x_i) ≥ M(1 − 2) = −M$ → $y_if(x_i)$가 음수여도 허락 = hyperplane으로는 +로 예측했지만 실제는 −1인 **오분류**를 허락. 모든 $ϵ_i = 0$이면 maximal margin classifier와 같다.

APPENDIX

### 판서 모아보기 · 녹음 타임라인

### A. 판서(노트사진) ①–⑩ 모아보기

필기 노트의 "노트사진 N"이 아래 번호에 대응합니다. 원본 사진 2장에서 번호별로 잘라 명암을 보정했습니다.

| 번호 | 내용 | 본문 위치 |
| --- | --- | --- |
| ① | objective function = loss function $∑(y_i − \hat{μ}_i)^2$ (+ loss penalty $λ ∑ ∣β_j∣$) ↔ (computational) algorithm | 1.3, 1.4 |
| ② | 박스 분할, R₁\|R₂로 나눈 뒤 $∑(y_i − \bar{y})^2$ 비교, 한 변수씩($X_3 ≥ C_3$), 불가능한 분할, 격자 모양 | 1.3 |
| ③ | 이진 Gini $= 2p(1 − p)$, $p = \frac{1}{2}$에서 최대 | 1.5 |
| ④ | $\operatorname{Var} (\bar{Z}) = \operatorname{Var} (Z_1)/B$ (독립일 때) | 1.8 |
| ⑤ | bootstrap 표본마다 트리를 $B$개 만든다 | 1.8 |
| ⑥ | $\operatorname{cor} (Z_i, Z_j) = ρ$이면 분산이 덜 줄어든다 → 독립적 예측 필요 | 1.10 |
| ⑦ | $f = λf_1 + λf_2$, $λ$ = learning rate | 1.11 |
| ⑧ | depth 2 트리 = $I(X_1 ≥ c_1)I(X_2 ≥ c_2)$ → interaction | 1.11 |
| ⑨ | margin · 가운데 몰린 데이터는 separating hyperplane 미존재 | 2.2 |
| ⑩ | $(x_1^2, x_2^2)$로 보내면 hyperplane 가능, $ax_1^2 + bx_2^2 + c = 0$ | 2.5 |

[그림: ① objective function vs algorithm]

[그림: ③ Gini = 2p(1−p)]

[그림: ④ 평균의 분산]

[그림: ⑤ bootstrap 트리]

[그림: ⑥ 상관 ρ]

[그림: ⑦ learning rate]

[그림: ⑧ interaction]

[그림: ⑩ feature 확장]

[그림: ② 재귀적 이진 분할]

[그림: ⑨ margin / hyperplane 미존재]

### B. 강의 녹음 타임라인

각 시간은 녹음 파일 시작 기준입니다. 전체 받아쓰기는 비공개 자료로 분리했습니다(자동 인식이라 용어가 틀릴 수 있음).

#### 녹음1 · 18:36 시작 · 약 55분

| 시간 | 내용 | 본문 |
| --- | --- | --- |
| 00:00 | 트리의 예측 방식(영역 평균), 구분구적법 비유, 해석의 중요성과 XAI의 한계 | 1.1–1.2 |
| 04:21 | 트리 빌딩: objective function(loss, loss+penalty) vs algorithm | 1.3 |
| 10:00 | Recursive binary splitting — RSS는 항상 감소, 한 변수씩, 정지 규칙, 무조건 과적합 | 1.3 |
| 20:00 | Pruning — 수업 중 질문 2개, short-sighted, cost complexity, α는 CV | 1.4 |
| 30:57 | 분류 트리 — loss 교체, Gini = 2p(1−p), purity measure | 1.5 |
| 37:12 | 트리 vs 선형 모형 | 1.6 |
| 40:00 | 트리 정리, 0-1 loss와 최적 결정 트리 연구("함부로 무시하지 마라") | 1.7 |
| 45:15 | Bagging — 트리 예측의 분산, Breiman, bootstrap, 큰 트리·다수결 | 1.8 |
| 55:06 | 휴식 | — |

#### 녹음2 · 19:41 시작 · 약 52분

| 시간 | 내용 | 본문 |
| --- | --- | --- |
| 00:00 | OOB error — 훈련오차 보고의 문제, CV와 비교 | 1.9 |
| 03:09 | Random forest — 상관 ρ, 분할마다 변수 m개 랜덤 선택 | 1.10 |
| 10:00 | RF 튜닝 — mtry(√p, p/3), ntree 500, robust | 1.10 |
| 16:06 | 앙상블과 weak learner (황소 무게 맞히기) | 1.11 |
| 20:00 | Boosting — 틀린 문제 다시 공부, tree_depth, learn_rate | 1.11 |
| 26:20 | 학생 질문: interaction이란? 같은 변수 재사용 | 1.11 |
| 32:06 | Boosting 알고리즘, 역사, RF vs boosting | 1.11 |
| 39:11 | XAI, variable importance, permutation의 문제, SHAP | 1.12 |
| 47:06 | Ch8 요약 — 튜닝의 싸움, AI로 분석할 때 튜닝 확인 | 1.13 |
| 51:04 | 휴식 | — |

#### 녹음3 · 20:44 시작 · 약 37분

| 시간 | 내용 | 본문 |
| --- | --- | --- |
| 00:00 | 강의 안내(남은 수업 2회 → 프로젝트 발표·기말고사), FDR 언급 | 0.2 |
| 01:08 | SVM의 배경, 책 읽는 법(목차), Vapnik, ±1 코딩 | 2.0 |
| 07:35 | 어떤 직선이 가장 좋은가? → margin 아이디어 | 2.2 |
| 12:08 | MMC의 한계 → slack → feature expansion(판서 ⑩) → kernel의 동기 | 2.3–2.5 |
| 18:06 | Hyperplane과 normal vector | 2.1 |
| 21:09 | Separating hyperplane, MMC 식, Σβ²=1의 이유, support vector | 2.1–2.2 |
| 26:40 | Non-separable/noisy 데이터 → SVC, slack ε, budget C | 2.3–2.4 |
| 30:00 | C의 trade-off와 CV | 2.4 |
| 32:00 | Feature expansion, "hyperplane" 표현, 다음 시간 kernel 예고 | 2.5 |

이 학습자료는 2026-11-18 강의의 슬라이드(Ch8 Tree-based Methods, Ch9 Support Vector Machines, 보충 “Why the Maximum Margin Classifier Needs Only Inner Products”), 수업 필기, 판서 사진, 강의 녹음(자동 받아쓰기)을 바탕으로 개인 학습용으로 정리한 것입니다. 녹음 받아쓰기는 자동 인식이라 표현이 정확하지 않을 수 있으니, 중요한 부분은 표시된 녹음 시간대를 직접 다시 들어 보세요.
