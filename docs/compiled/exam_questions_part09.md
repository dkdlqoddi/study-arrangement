<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 예상 시험 문제와 모범 답안 모음 (9/11)

> 원본: `docs/week*/study_guide_*.md` · 변환 방식: compiled · 생성일: 2026-12-14 · 13개 차시
> [◀ 이전 부분](exam_questions_part08.md) · [다음 부분 ▶](exam_questions_part10.md) · [주차 인덱스](../../INDEX.md) · [전체 인덱스](../../INDEX.md)
> AI용 전체 URL — 이전 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/exam_questions_part08.md · 다음 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/exam_questions_part10.md · 허브 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt

---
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


## 12차시 (2026-11-25) — SVM 2부(primal → dual, 내적만 필요한 이유, KKT, 커널 트릭, 다중클래스, hinge loss + ridge) · Ch10 딥러닝(신경망·CNN·RNN·SGD·double descent) · Dropout·입력 잡음 = ridge 증명

_출처: [study_guide_summary_part01.md](../week12_20261125/study_guide_summary_part01.md) · [주차 인덱스](../week12_20261125/README.md)_

### 4-3. 서술형 예상문제 (모범답안 포함)

**▸ 1. Maximal margin classifier의 해가 데이터의 내적에만 의존함을 primal → Lagrangian → dual 순서로 보이세요.**

Primal: $\min_{w,b}\frac12\|w\|^2$ s.t. $y_i(w^\top x_i+b)\ge1$. Lagrangian $L=\frac12\|w\|^2-\sum\alpha_i[y_i(w^\top x_i+b)-1]$, $\alpha_i\ge0$. Dual 함수는 $\min_{w,b}L$: $\partial L/\partial w=0\Rightarrow w=\sum\alpha_iy_ix_i$, $\partial L/\partial b=0\Rightarrow\sum\alpha_iy_i=0$. 대입하면

$$
g(\alpha)=\sum_i\alpha_i-\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\,x_i^\top x_j
$$

이므로 dual 문제 $\max_{\alpha\ge0,\ \sum\alpha_iy_i=0}g(\alpha)$는 데이터가 $x_i^\top x_j$(Gram 행렬)로만 들어간다. 강쌍대성으로 primal 해와 같고, 예측 $f(x)=w^\top x+b=\sum\alpha_iy_i\,x_i^\top x+b$, b도 support vector에서 $y_s(w^\top x_s+b)=1$로 구하므로 역시 내적만 필요하다.

**▸ 2. Support vector란 무엇이고, 왜 대부분의 $\alpha_i$ 가 0인가요?**

KKT 상보성 조건 $\alpha_i[y_i(w^\top x_i+b)-1]=0$ 때문에, 제약이 느슨한($y_i(w^\top x_i+b)>1$, 마진 밖) 관측은 $\alpha_i=0$이어야 한다. $\alpha_i>0$일 수 있는 것은 마진 경계 위(SVC에서는 마진 안쪽·오분류 포함)의 관측뿐이며 이들이 support vector다. $w=\sum\alpha_iy_ix_i$이므로 분류기는 support vector만으로 결정된다(멀리 있는 점을 움직여도 해가 변하지 않음).

**▸ 3. 커널 트릭을 설명하고, 다항 커널과 radial 커널의 특징공간을 비교하세요.**

해가 내적에만 의존하므로 $\langle x_i,x_j\rangle$를 $K(x_i,x_j)=\langle\phi(x_i),\phi(x_j)\rangle$로 바꾸면 φ를 계산하지 않고도 고차원 특징공간에서의 선형 분류기를 얻는다. 다항 커널 $(1+\langle x,x'\rangle)^d$의 φ는 d차 이하 단항식 $\binom{p+d}{d}$개(p = 2, d = 2면 6개: 1, √2x₁, √2x₂, x₁², x₂², √2x₁x₂)로 유한 차원. radial 커널 $\exp(-\gamma\|x-x'\|^2)$의 특징공간은 무한 차원이며 거리 기반이라 국소적; γ가 클수록 더 구불구불한 경계. 원래 공간에서는 비선형 경계가 된다.

**▸ 4. SVM을 “loss + penalty” 형태로 쓰고, 이것이 이번 학기 전체 관점에서 갖는 의미를 서술하세요.**

$\min_\beta\sum_i\max[0,1-y_if(x_i)]+\lambda\sum_j\beta_j^2$ — hinge loss + ridge penalty. 기하학적 아이디어(최대 마진 초평면)에서 출발했지만, 결국 다른 모형들처럼 “손실함수 + 규제”를 최소화하는 문제와 동치다. 따라서 hinge를 로지스틱의 음의 로그우도로 바꾸면 커널 로지스틱 회귀가 되고, 머신러닝 모형은 (1) 어떤 loss를 쓰는가, (2) 어떤 함수 클래스/penalty를 허용하는가로 이해·비교할 수 있다.

**▸ 5. 의료·보건 연구에서 커널 방법이 가지는 장점과 한계를 교수님 설명을 바탕으로 쓰세요.**

장점: 입력이 숫자 벡터일 필요 없이 이미지·텍스트·시계열·웨어러블 곡선 사이의 커널을 정의해 multimodal 회귀/분류를 할 수 있고, 딥러닝이 요구하는 큰 표본 없이도 작동 — 희귀질환 등 작은 표본에서 사실상 유일한 대안. 한계: n×n 커널 행렬과 그 역행렬 계산이 필요해 n이 크면 메모리·계산이 폭증하고 GPU로 가속되지 않는다. 또 커널 튜닝 모수 선택이 결과에 중요하지만 소홀히 다뤄진다.

**▸ 6. 신경망이 “설명변수를 만드는 과정”이라는 말의 의미와, 기존 통계모형 대비 장단점을 쓰세요.**

은닉 유닛 $A_k=g(w_{k0}+\sum_jw_{kj}X_j)$는 입력의 선형결합에 비선형 변환을 한 새 설명변수이고, 출력은 이들의 (로지스틱/선형) 회귀다. 기존에는 사람이 나이·성별, 신호의 최댓값 등 요약 변수를 curation했지만(원 정보 손실), 신경망은 예측을 최대화하는 특징을 데이터로부터 학습한다. 장점: 이미지·신호 등 복잡한 원자료에서 높은 예측력. 단점: 만든 특징의 의미 해석이 어렵고, 모수가 매우 많아 큰 표본과 규제가 필요하며, 최적화가 non-convex.

**▸ 7. CNN의 convolution과 pooling이 각각 하는 일을 설명하세요.**

Convolution: 작은 필터를 이미지 위로 밀며 국소 패치와 내적 → 필터가 표현하는 패턴(모서리, 줄무늬)이 있는 곳에서 큰 값을 갖는 새 feature map(채널). 필터 값은 학습되는 모수이고 모든 위치에서 공유된다. Pooling: 2×2 블록의 최댓값만 남겨 크기를 1/4로 줄이고 특징을 선명하게 하며 위치 변화에 둔감(위치 불변성)하게 한다. 이를 반복해 작은 크기에 핵심 특징만 남긴 뒤 flatten해 softmax 회귀.

**▸ 8. 딥러닝이 항상 좋은가? IMDB와 NYSE 예로 답하세요.**

아니다. 큰 성공은 signal-to-noise ratio가 높은 문제(이미지 인식, 번역)에서 나왔다. IMDB 감성분석에서 lasso 로지스틱(glmnet) 88%가 LSTM 87%, 단순 RNN 76%보다 같거나 좋았고, NYSE 거래량 예측에서 모수 16개의 AR(5)(R² 0.41)가 모수 205개의 RNN(R² 0.42)과 거의 같았다. 잡음이 많은 데이터에서는 단순 모형이 비슷한 성능에 해석까지 쉬우므로 선호된다(Occam's razor). 교수님: tabular 의료 데이터는 신호가 약해 딥러닝으로 크게 개선되지 않는 경우가 많다.

**▸ 9. 선형회귀에서 dropout의 기대 손실이 ridge가 됨을 보이세요.**

$\tilde x_{ij}=\frac{m_{ij}}{1-q}x_{ij}$, $m_{ij}\sim\text{Bernoulli}(1-q)$ 독립. $\delta_i=\tilde x_i-x_i$는 $\mathbb{E}[\delta_i]=0$, $\operatorname{Cov}(\delta_i)=\frac q{1-q}\operatorname{diag}(x_{i1}^2,\dots,x_{ip}^2)$. $r_i=y_i-x_i^\top\beta$로 두면

$$
\mathbb{E}(y_i-\tilde x_i^\top\beta)^2=r_i^2-2r_i\mathbb{E}[\delta_i]^\top\beta+\beta^\top\operatorname{Cov}(\delta_i)\beta=r_i^2+\frac q{1-q}\sum_jx_{ij}^2\beta_j^2
$$

i에 대해 더하면 $\|y-X\beta\|^2+\frac q{1-q}\beta^\top D\beta$, $D=\operatorname{diag}(\sum_ix_{ij}^2)$ — 열마다 가중치가 다른 ridge. 표준화하면 $\lambda=n\,q/(1-q)$.

**▸ 10. 입력에 가우시안 잡음을 더해 학습하는 것이 ridge와 같음을 보이고, λ를 σ로 나타내세요.**

$\tilde x_i=x_i+\varepsilon_i$, $\mathbb{E}\varepsilon_i=0$, $\operatorname{Cov}\varepsilon_i=\sigma^2I$, y는 그대로. $(y_i-\tilde x_i^\top\beta)^2=(r_i-\varepsilon_i^\top\beta)^2$의 기댓값 $=r_i^2-0+\beta^\top(\sigma^2I)\beta=r_i^2+\sigma^2\|\beta\|^2$. 합하면 $\|y-X\beta\|^2+n\sigma^2\|\beta\|^2$ → $\hat\beta=(X^\top X+n\sigma^2I)^{-1}X^\top y$, 즉 $\lambda=n\sigma^2$. 잡음이 클수록 강한 축소. 데이터 증강(슬라이드 40–41)의 이론적 근거.

**▸ 11. Double descent 현상을 설명하고 “최소 노름 해”의 역할을 쓰세요.**

모형 복잡도 d를 늘리면 d < n에서는 고전적 편향–분산 U자, d = n(보간 임계점)에서는 해가 유일해 잡음까지 맞추느라 계수가 폭발해 테스트 오차가 급증한다. d > n이면 0-잔차 해가 무수히 많고 그중 $\sum\hat\beta_j^2$가 최소인 해를 고르면, d가 커질수록 노름이 작아져 덜 구불구불한 해가 되고 테스트 오차가 다시 감소한다. 최소 노름 해는 λ → 0⁺ ridge 해와 같고, 0에서 시작한 작은 스텝 SGD가 자동으로 찾아가는 해(암묵적 규제)다.

**▸ 12. 기울기 소실 문제와 ReLU가 이를 완화하는 이유를 쓰세요.**

역전파에서 앞쪽 층 가중치의 기울기는 각 층의 $g'(z)$를 곱한 값이다. sigmoid는 $g'(z)=\sigma(1-\sigma)\le1/4$이므로 층이 깊으면 곱이 지수적으로 작아져($\le(1/4)^L$) 앞쪽 층이 학습되지 않는다. ReLU는 $z>0$에서 $g'=1$이라 곱해도 줄지 않아 기울기가 유지된다(계산도 간단).

### 4-4. 계산 문제

**🧮 C1. 거리와 마진**

초평면 $f(x)=-1+3x_1+4x_2$. 관측 A = (1, 1), y = +1과 B = (0, 0), y = −1의 초평면까지 (부호 있는) 거리와, 이 두 점만 있을 때의 마진은?

**▸ 풀이**

$\|\beta\|=\sqrt{3^2+4^2}=5$. A: $y f=1\cdot(-1+3+4)=6$ → 거리 6/5 = 1.2. B: $y f=(-1)(-1)=1$ → 거리 0.2. 둘 다 양수라 정분류, 마진 = 최소 거리 = 0.2. (MMC라면 이 최소 거리를 최대화하도록 초평면을 고른다)

**🧮 C2. 두 점짜리 SVM을 dual로 풀기**

$x_1=(1,1),\ y_1=+1$; $x_2=(-1,-1),\ y_2=-1$. (a) $\sum\alpha_iy_i=0$과 $w=\sum\alpha_iy_ix_i$로 w를 α로 나타내고, (b) dual 목적함수를 최대화해 α를 구한 뒤, (c) w, b, 마진을 구하고 (d) $p^*=d^*$를 확인하세요.

**▸ 풀이**

1. $\alpha_1-\alpha_2=0\Rightarrow\alpha_1=\alpha_2=\alpha$. $w=\alpha(1,1)-\alpha(-1,-1)=2\alpha(1,1)$.
2. Gram: $\langle x_1,x_1\rangle=\langle x_2,x_2\rangle=2$, $\langle x_1,x_2\rangle=-2$, $y_1y_2=-1$. $\sum_{i,j}\alpha_i\alpha_jy_iy_j\langle x_i,x_j\rangle=\alpha^2(2+2+2\cdot(-1)(-2))=8\alpha^2$. $g(\alpha)=2\alpha-4\alpha^2$ → $g'=2-8\alpha=0$ → $\alpha=1/4$.
3. $w=(0.5,0.5)$. SV 조건 $y_1(w^\top x_1+b)=1$: $1+b=1\Rightarrow b=0$. 마진 $=1/\|w\|=1/\sqrt{0.5}=\sqrt2$ (= 원점을 지나는 직선 $x_1+x_2=0$에서 (1,1)까지 거리 $2/\sqrt2$ ✔).
4. $p^*=\frac12\|w\|^2=\frac12(0.25+0.25)=0.25$, $d^*=g(1/4)=0.5-0.25=0.25$ ✔ 강쌍대성.

**🧮 C3. 다항 커널을 두 가지 방법으로**

$x=(1,2)$, $x'=(3,-1)$, $K(x,x')=(1+\langle x,x'\rangle)^2$을 (a) 공식으로, (b) $\phi(x)=(1,\sqrt2x_1,\sqrt2x_2,x_1^2,x_2^2,\sqrt2x_1x_2)$의 내적으로 계산하세요.

**▸ 풀이**

(a) $\langle x,x'\rangle=3-2=1$ → $K=(1+1)^2=4$. (b) $\phi(x)=(1,\sqrt2,2\sqrt2,1,4,2\sqrt2)$, $\phi(x')=(1,3\sqrt2,-\sqrt2,9,1,-3\sqrt2)$. 내적 $=1+6-4+9+4-12=4$ ✔. 커널은 6차원 계산을 2차원 내적 한 번으로 해 준다.

**🧮 C4. Radial 커널과 γ**

$x=(0,0)$, $x'=(1,1)$일 때 γ = 0.1, 1, 10에서 $K(x,x')$는?

**▸ 풀이**

$\|x-x'\|^2=2$. γ = 0.1: $e^{-0.2}=0.819$; γ = 1: $e^{-2}=0.135$; γ = 10: $e^{-20}\approx2\times10^{-9}$. γ가 클수록 조금만 떨어져도 “남남”이 되어 각 관측의 영향이 국소적 → 경계가 구불구불(분산↑, 과적합 위험; Heart 데이터에서 γ = 10⁻¹의 학습 ROC가 좋았던 이유).

**🧮 C5. 신경망 모수 세기**

(a) 784 → 128(ReLU) → 10(softmax), (b) 입력 32×32×3에 3×3 필터 6개(패딩 없음) convolution 후 2×2 max pooling: 출력 크기와 conv 층 모수 수, (c) 은닉 20, 입력 5인 RNN(출력 1).

**▸ 풀이**

(a) $(784+1)\cdot128+(128+1)\cdot10=100{,}480+1{,}290=101{,}770$. (b) conv: $30\times30\times6$ → pool: $15\times15\times6$; 모수 $6\times(3\cdot3\cdot3+1)=168$. (c) $W: 20\times6=120$, $U: 20\times20=400$, $B: 21$ → 541.

**🧮 C6. Softmax와 cross-entropy**

3-클래스 점수 $Z=(1,1,1)$과 $Z=(3,0,0)$의 softmax 확률, 정답이 1번 클래스일 때 각각의 손실은?

**▸ 풀이**

(1,1,1) → (1/3, 1/3, 1/3), 손실 $-\log(1/3)=\log3\approx1.099$. (3,0,0): $e^3=20.09$, 합 22.09 → (0.909, 0.045, 0.045), 손실 $-\log0.909\approx0.095$. 정답 클래스 점수를 올릴수록 손실↓.

**🧮 C7. Epoch과 업데이트 횟수**

n = 60,000, 미니배치 128로 30 epoch 학습하면 대략 몇 번 기울기 업데이트를 하나요?

**▸ 풀이**

1 epoch ≈ 60,000/128 ≈ 469회 → 30 epoch ≈ 14,070회 (마지막 미니배치를 포함하면 epoch당 469회).

**🧮 C8. Dropout과 입력 잡음의 λ**

(a) 표준화된 X($\sum_ix_{ij}^2=n=100$)에서 dropout q = 0.2와 q = 0.5에 대응하는 ridge λ는? (b) n = 50, 입력 잡음 σ = 0.2에 대응하는 λ는? (c) 설명변수 1개, $\sum x_i^2=14$, $\sum x_iy_i=28$일 때 OLS, dropout(q = 0.5), 입력잡음(n = 3, σ² = 1/3)의 추정치는?

**▸ 풀이**

(a) $\lambda=n\,q/(1-q)$: q = 0.2 → 100·0.25 = 25, q = 0.5 → 100·1 = 100. (b) $\lambda=n\sigma^2=50\cdot0.04=2$.

(c) OLS $=28/14=2$. dropout: $D=14$, $q/(1-q)=1$ → $28/(14+14)=1$. 입력잡음: $\lambda=3\cdot\frac13=1$ → $28/(14+1)\approx1.867$.

일반화: 변수 1개면 $\hat\beta_{\text{dropout}}=\dfrac{\sum xy}{\sum x^2\,(1+\frac q{1-q})}=(1-q)\,\hat\beta_{\text{OLS}}$ — dropout은 OLS를 정확히 (1−q)배로 줄인다.

### 4-5. 객관식 퀴즈

Q1. MMC의 dual 문제에서 데이터가 들어가는 형태는?

1. 각 관측의 노름 $\|x_i\|$만
2. 모든 쌍의 내적 $\langle x_i,x_j\rangle$만
3. 설계행렬의 역행렬 $(X^\top X)^{-1}$
4. 반응 $y_i$만

**정답: 2번 (모든 쌍의 내적 $\langle x_i,x_j\rangle$ 만)**

해설: dual 목적함수 $\sum\alpha_i-\frac12\sum\alpha_i\alpha_jy_iy_j\langle x_i,x_j\rangle$ — Gram 행렬만 필요. 그래서 커널로 치환 가능.

Q2. KKT 조건에 따라 $\alpha_i>0$일 수 있는 관측은?

1. 모든 관측
2. 마진 밖에서 정분류된 관측
3. 마진 경계 위(또는 안쪽)의 support vector
4. 이상치만

**정답: 3번 (마진 경계 위(또는 안쪽)의 support vector)**

해설: 상보성 $\alpha_i[y_i(w^\top x_i+b)-1]=0$ → 제약이 느슨하면 $\alpha_i=0$.

Q3. p = 2, d = 2 다항 커널 $(1+\langle x,x'\rangle)^2$에 대응하는 특징공간의 차원은?

1. 2
2. 3
3. 4
4. 6

**정답: 4번 (6)**

해설: $\binom{p+d}{d}=\binom42=6$: 1, √2x₁, √2x₂, x₁², x₂², √2x₁x₂.

Q4. Radial 커널에 대한 설명으로 옳은 것은?

1. 암묵적 특징공간이 무한 차원이며, γ가 클수록 경계가 더 국소적·유연해진다
2. 특징공간이 p차원으로 원래 공간과 같다
3. γ는 결과에 거의 영향이 없다
4. 두 점의 내적으로 정의된다

**정답: 1번 (암묵적 특징공간이 무한 차원이며, γ가 클수록 경계가 더 국소적·유연해진다)**

해설: $\exp(-\gamma\|x-x'\|^2)$ — 거리 기반, 무한 차원. γ는 중요한 튜닝 모수.

Q5. Hinge loss $\max(0,1-y_if(x_i))$가 0이 되는 조건은?

1. $y_if(x_i)=0$
2. $y_if(x_i)\ge1$
3. $y_if(x_i)<0$
4. 항상 양수

**정답: 2번 ($y_if(x_i)\ge1$)**

해설: 마진 밖에서 정분류 → 손실 0 → 해에 영향 없음(support vector 아님).

Q6. K = 4 클래스에 OVO를 쓰면 적합하는 2-클래스 SVM 수는?

1. 3
2. 4
3. 6
4. 12

**정답: 3번 (6)**

해설: $\binom42=6$. OVA라면 4개.

Q7. 은닉층 활성함수 g가 항등함수(선형)이면?

1. 신경망 전체가 선형회귀와 같아진다
2. 기울기 소실이 심해진다
3. 모수 수가 0이 된다
4. softmax를 쓸 수 없다

**정답: 1번 (신경망 전체가 선형회귀와 같아진다)**

해설: 선형의 합성은 선형 — 슬라이드 3의 “What if g( ) is linear?”

Q8. sigmoid 도함수의 최댓값은?

1. 1
2. 1/4
3. 1/2
4. e

**정답: 2번 (1/4)**

해설: $\sigma'=\sigma(1-\sigma)$, σ = 1/2에서 1/4 → 깊은 망에서 기울기 소실.

Q9. 2×2 max pooling의 효과가 아닌 것은?

1. 가로·세로를 각각 절반으로
2. 작은 위치 변화에 둔감
3. 특징을 선명하게
4. 학습할 모수를 크게 늘린다

**정답: 4번 (학습할 모수를 크게 늘린다)**

해설: pooling에는 학습 모수가 없다.

Q10. IMDB 감성분석 결과로 옳은 것은?

1. 단순 RNN이 가장 좋았다(95%)
2. LSTM이 lasso보다 10%p 높았다
3. lasso 로지스틱(glmnet) 88%가 LSTM 87%와 비슷하거나 나았다
4. 신경망은 50% 수준이었다

**정답: 3번 (lasso 로지스틱(glmnet) 88%가 LSTM 87%와 비슷하거나 나았다)**

해설: RNN 76%, LSTM 87%, glmnet 88% — 단순 모형이 충분히 강하다.

Q11. RNN의 “recurrent”가 뜻하는 것은?

1. 시점마다 다른 가중치를 쓴다
2. 모든 시점에서 같은 W, U, B를 쓰고 이전 은닉상태를 다시 입력한다
3. 출력을 다시 입력 이미지로 쓴다
4. 데이터를 여러 번 반복 학습한다

**정답: 2번 (모든 시점에서 같은 W, U, B를 쓰고 이전 은닉상태를 다시 입력한다)**

해설: 가중치 공유 → 모수 수가 순서열 길이와 무관.

Q12. 선형회귀에서 dropout(탈락 확률 q)의 기대 손실에 더해지는 penalty는?

1. $\frac q{1-q}\beta^\top D\beta$, $D=\operatorname{diag}(\sum_ix_{ij}^2)$
2. $q\sum|\beta_j|$
3. $\frac{1-q}{q}\|\beta\|^2$
4. penalty가 생기지 않는다

**정답: 1번 ($\frac q{1-q}\beta^\top D\beta$ , $D=\operatorname{diag}(\sum_ix_{ij}^2)$)**

해설: Part 3-1. 표준화하면 $\lambda=n\,q/(1-q)$.

Q13. 입력에 분산 σ²인 잡음을 더해 학습하는 것과 동치인 ridge의 λ는? (n개 관측, 합 손실)

1. σ
2. σ²
3. nσ²
4. n/σ²

**정답: 3번 (nσ²)**

해설: $\|y-X\beta\|^2+n\sigma^2\|\beta\|^2$.

Q14. Double descent에서 d > n일 때 선택하는 해는?

1. 잔차 제곱합이 가장 큰 해
2. 임의의 0-잔차 해
3. lasso 해
4. 0-잔차 해 중 $\sum\hat\beta_j^2$가 최소인 해

**정답: 4번 (0-잔차 해 중 $\sum\hat\beta_j^2$ 가 최소인 해)**

해설: 최소 노름 = λ → 0⁺ ridge. d가 커질수록 노름이 작아져 덜 구불구불.

Q15. 딥러닝이 단순 모형보다 크게 유리한 상황은?

1. 표본이 작고 잡음이 많은 tabular 데이터
2. signal-to-noise ratio가 높고 데이터가 큰 경우(이미지 인식, 번역)
3. 해석이 가장 중요한 경우
4. 변수가 2–3개뿐인 경우

**정답: 2번 (signal-to-noise ratio가 높고 데이터가 큰 경우(이미지 인식, 번역))**

해설: 슬라이드 33, 46. 아니면 Occam's razor.

Q16. 커널 방법이 아주 큰 n에서 불리한 이유(교수님 설명)는?

1. 커널은 이미지에 정의할 수 없어서
2. 항상 과소적합해서
3. n×n 커널 행렬의 역행렬 계산이 필요하고 GPU로 잘 가속되지 않아서
4. support vector가 없어서

**정답: 3번 (n×n 커널 행렬의 역행렬 계산이 필요하고 GPU로 잘 가속되지 않아서)**

해설: GPU는 단순한 곱셈·덧셈의 대규모 병렬에 강하지만 역행렬은 그렇게 풀리지 않는다.
