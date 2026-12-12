<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 13차시 학습자료 (HTML 학습자료 변환본) (7/7)

> 원본: `machine_learning_for_health_science/20261202/20261202_study_guide.html` · 변환 방식: html-guide · 생성일: 2026-12-12 · 수식 585개 · 객관식 49문항 · 플래시카드 56장
> ⚠️ HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. 녹음 전사 원문은 비공개로 분리했습니다. 'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님).
> [◀ 이전 부분](study_guide_summary_part06.md) · [주차 인덱스](README.md) · [전체 인덱스](../../INDEX.md)

---
**Weibull model (칠판)** — $h_0(t)=\alpha t^{\gamma}$로 baseline을 지정한 모수적 모형 $h(t\mid x)=\alpha t^\gamma e^{x\beta}$. 맞으면 효율적, 틀리면 편향 — Cox와의 trade-off.

**Time-dependent covariate** — 혈압처럼 추적 중 여러 번 측정되는 공변량. partial likelihood에서 각 사건 시점의 값을 사용. (cf. time scale 선택: 진단 후 시간 vs 나이)

**Time zero** — 생존시간을 재기 시작하는 시점(진단일·수술일·등록일 …). 연구 목적에 따라 정한다. 교수님: 실제 연구에서 **가장 어려운 부분** — 정의가 바뀌면 결과가 바뀐다.

**Administrative vs voluntary censoring** — 연구 종료로 더 못 본 것 = 행정적 censoring(보통 non-informative). 부작용으로 잠적한 자발적 이탈 = 곧 사건이 날 사람일 수 있음 → informative → 그냥 censoring 처리하면 “다 틀립니다”.

**Greenwood 공식** — KM 추정량의 분산 $\widehat{\mathrm{Var}}[\hat S(t)]=\hat S(t)^2\sum_{d_k\le t}\dfrac{q_k}{r_k(r_k-q_k)}$ → KM 그림의 점선(신뢰구간). survfit이 자동 계산.

**Log-rank의 약점: 교차하는 곡선** — $\sum_k(q_{1k}-\mathbb E[q_{1k}])$가 앞뒤로 부호가 바뀌어 **상쇄** → 곡선이 크게 달라도 기각 못 할 수 있음. 교차 = PH 위배 신호. 아이디어: 제곱형 통계량.

**The Hazards of Hazard Ratios** — HR은 “t까지 생존한 사람”끼리의 비교라 인과 효과 측도로 부적절(built-in selection bias) → survival curve로 비교하자는 흐름(NEJM·Lancet·JAMA). Cox를 버리는 게 아니라 Cox 적합 후 곡선을 유도해 보고.

**Immortal time bias** — 노출군에 들어가려면 일정 기간 살아 있어야 하는 설계(이식 받은 군, 6개월 이상 복용군) → 그 기간만큼 생존을 “먹고 들어가” 효과 과대평가. 대기 중 사망은 비노출군으로 몰림. 해결: 노출을 **time-dependent covariate**로.

**Uno's C-index** — Harrell's C는 censoring 분포에 따라 값이 달라질 수 있음 → censoring 확률의 역수로 가중(IPCW)한 C-index. 교수님: 최근 임상 저널에서 확산 중, 단 출발점은 C-index의 정의.

**Type I / Type II error** — Type I = 참인 $H_0$ 기각(false positive, "무죄인 사람을 감옥에"). Type II = 거짓인 $H_0$를 기각 못 함("죄인을 풀어줌").

**p-value** — $H_0$가 참이라는 가정 하에서 관측된 만큼 또는 더 극단적인 통계량이 나올 확률. $H_0$가 참일 확률이 아님!

**FWER** — $\Pr(V\ge1)$ — m개 중 하나라도 잘못 기각할 확률. 독립·모두 참이면 $1-(1-\alpha)^m$ (m = 20 → 0.64).

**Bonferroni** — $p_j\lt\alpha/m$이면 기각 → FWER ≤ α (합집합 부등식, 독립 불필요). 단순하지만 매우 보수적.

**Holm's method** — 정렬 후 $L=\min\{j:p_{(j)}\gt\alpha/(m+1-j)\}$, $p_j\lt p_{(L)}$ 기각. step-down. FWER ≤ α이고 Bonferroni보다 항상 같거나 많이 기각.

**FDR** — $E(V/R)$ — 기각한 것 중 거짓의 기대 비율. 탐색적 연구(20,000개 후보 중 추리기)에 적합.

**Benjamini–Hochberg** — $L=\max\{j:p_{(j)}\lt qj/m\}$, $p_j\le p_{(L)}$ 기각 → FDR ≤ q. step-up (max!).

**Permutation p-value** — 라벨을 B번 섞어 $T^{*b}$ 계산, $p=\frac1B\sum1(|T^{*b}|\ge|T|)$. 이론적 귀무분포를 모를 때. 예: 37/1000 = 0.037.

**5 × 10⁻⁸** — GWAS의 genome-wide significance 기준 ≈ 0.05/10⁶ (약 100만 독립 검정 Bonferroni). 노트: FDR → 재현성 문제 → FWER → 너무 harsh → 5×10⁻⁸.

**Rediscovery rate (RDR)** — 한 연구의 유의한 발견 중 독립 검증연구에서 재현될 것으로 기대되는 비율. FDR이 낮아도 재현이 어려울 수 있는 이유를 설명 (Stat Med 2016).

**Null distribution vs bootstrap** — p-value는 **귀무가설 하에서** 통계량의 분포로 계산. bootstrap 분포의 꼬리 확률을 p-value로 쓰면 ✗ (대립가설 하의 분포일 수 있음, “100% 틀린 거예요”). 귀무분포가 필요하면 permutation.

자료 출처: 강의 핸드아웃 (Ch10_DeepL · Ch11_Survival · Ch13_MultipleTesting — ISLR2 기반 + 교수님 추가 슬라이드), 내 필기 노트(20261202_notes.pdf), 칠판 사진, 강의 녹음 3개.
녹음 내용은 음성 인식으로 자동 전사한 것이라 단어 오류가 있을 수 있습니다 — 중요한 내용은 핸드아웃·노트와 대조해 정리했습니다.
진도·퀴즈·★ 표시는 이 브라우저에만 저장됩니다. 2026-12-03 생성.
