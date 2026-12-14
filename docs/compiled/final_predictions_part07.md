<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 기말 예상 질문 Top 45 (9~13차시 · 답안 핵심·면담 꼬리 질문·근거·프롬프트) (7/7)

> 원본: `tools/content/final_predictions.md` · 변환 방식: manual · 생성일: 2026-12-14
> [◀ 이전 부분](final_predictions_part06.md) · [주차 인덱스](../../INDEX.md) · [전체 인덱스](../../INDEX.md)
> AI용 전체 URL — 이전 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_predictions_part06.md · 허브 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt

---
### 10. 유형별 답안 틀

- **유도형**(F5·F7·F8·F11·F13·F18·F21·F27·F33·F37·F40): 설정·가정과 기호 → 목적함수(제약 포함) → 라그랑주·미분·기댓값 전개 → 사라지는 항과 이유 → 결과 식 → 극한·특수 경우 검산 → 한 줄 해석(교수님 표현).
- **계산형**(F5·F6·F8·F11·F12·F17·F19·F21·F22·F25·F28·F30·F32·F37·F38·F39·F43·F44): 식 → 숫자 대입 → 중간값 표(risk set·순위별 기준 등) → 답 → 상식 점검(S(t) 단조 감소, BH 기각 수 ≥ Bonferroni 등).
- **서술형**(F1·F2·F4·F6·F7·F9·F10·F12·F15·F16·F17·F18·F23·F24·F25·F30·F31·F32·F34·F35·F36·F39·F41·F42·F45): 결론 한 문장 → 목적함수 → 이유 2~3개(번호) → 수업의 예 → 교수님 결론 문장 → 한계·가정.
- **비교형**(F1·F3·F8·F14·F16·F20·F23·F26·F29·F34·F35·F41·F42): 표(목적함수 / 가정 / 조절모수와 고르는 법 / 장단점 / 언제 쓰나) → 교수님 평가 한 줄.
- **실습해석형**(F3·F15·F24): 출력에서 ① 방법·손실 ② 조절모수 격자와 CV 곡선(격자 끝?) ③ 표준화 ④ seed·fold ⑤ 패키지 기본값·모수 방향 순으로 점검 → 의심되는 점 → 재실행 지시 → 재해석 → AI 사용 리포트 문장.
- **구술형**(모든 F의 '면담 꼬리 질문' · 면담 대비 문서 I1~I21): 2분: 정의 → 목적함수 → 왜(극한·그림) → 한계 → 보건 예 → 다른 방법과 연결. 꼬리 질문에는 극한·가정으로 답(면담 대비 문서 0절).

### 11. 4일 공부 순서(12/12~12/15)와 출제 확률이 낮은 것

- **D-4 (12/12 토)**: 1절(F1–F4)을 읽고 면담 대비 문서 I1–I3을 소리 내어 한 번씩. 9차시 요약본을 읽고 2절(F5–F9) — PCA 라그랑주 유도(F5)를 손으로.
- **D-3 (12/13 일)**: 3~4절(F10–F17) — 3차 스플라인 모수 세기·평활 스플라인 λ의 극한을 손으로. 5절(F18–F24) — Gini 계산, 배깅 분산 식 ρσ² + (1 − ρ)σ²/B 유도.
- **D-2 (12/14 월)**: 6절(F25–F30) — dual에서 w = Σαᵢyᵢxᵢ까지, p = 2·d = 2 다항 커널 = 6차원 φ의 내적을 손으로. 7절(F31–F35) — dropout·입력 잡음 = ridge 전개.
- **D-1 (12/15 화)**: 8~9절(F36–F45) — KM 표, Bonferroni·Holm·BH를 손으로. 저녁에 ChatGPT Edu에서 링크 따라가기 리허설(프롬프트 북 6절 — 시험 프롬프트 첫 줄을 외워서 쳐 본다), 채점표 7절 모의 면담 C를 `면접관:`으로 한 번, 모의고사 A 중 5문항 자기 채점.
- **당일 아침**: ETL 공지(범위·장소·프롬프트 횟수·로그·리포트) 확인. 시험 프롬프트 첫 줄을 보지 않고 한 번 쳐 본다(프롬프트 북 0절). 그 밖의 조건은 프롬프트 북 8절에서 해당 행을 찾는다. 면담이 병행되면 I1·I2(목적함수·정규화)를 한 번 더 말해 보기.
- **출제 확률이 낮다고 본 것(AI 판단)**: vbayesGP·mgcv 출력의 세부 숫자, BKMR·DLNM 논문의 세부 수식, CNN 필터 크기·층 구성 세부, 유전체 연구 역사의 연도. 단 IMDB(lasso 88% ≥ LSTM 87%)·NYSE(AR(5) 0.41 ≈ RNN 0.42)는 '딥러닝이 늘 이기지는 않는다'의 근거 수치로 외워 둔다(12차시 §2-8). "왜 쓰나·무엇을 최적화하나"는 어느 주제든 나올 수 있다.

### 12. 자주 여는 문서의 raw URL (ChatGPT가 다른 문서로 갈 때 쓰는 표)

| 내용 | URL |
|---|---|
| 허브(먼저) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt |
| 9차시 요약본 §1–2.8 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week09_20261104/study_guide_summary_part01.md |
| 9차시 요약본 §2.9–5.4 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week09_20261104/study_guide_summary_part02.md |
| 9차시 요약본 §6–7 예상 문제·모범 답안·셀프 체크리스트 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week09_20261104/study_guide_summary_part03.md |
| 10차시 Ch7 다항·계단·스플라인·평활 스플라인·국소회귀(슬라이드 1–15) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week10_20261111/study_guide_summary_part01.md |
| 10차시 GAM(Ch7 슬라이드 16–18)·BKMR(혼합 노출) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week10_20261111/study_guide_summary_part02.md |
| 10차시 DLM/DLNM·GAM 실습(mgcv) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week10_20261111/study_guide_summary_part03.md |
| 10차시 mgcv 실습 끝(슬라이드 25–31)·Ch8 트리 슬라이드 1–21(분할·가지치기·분류 트리·Gini) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week10_20261111/study_guide_summary_part04.md |
| 10차시 Ch8 배깅·OOB·RF·부스팅·변수 중요도(슬라이드 22–35)·시험 대비 종합·핵심 공식·종합 예상 문제·용어집 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week10_20261111/study_guide_summary_part05.md |
| 11차시 §0.2–1.10 트리·가지치기·Gini·배깅·OOB·RF | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week11_20261118/study_guide_summary_part01.md |
| 11차시 §1.11–2.7 부스팅·변수 중요도·튜닝·SVM 마진·soft margin·예제 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week11_20261118/study_guide_summary_part02.md |
| 11차시 §2.8–3.4 다중클래스·hinge loss·공식·튜닝 표·헷갈리는 포인트 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week11_20261118/study_guide_summary_part03.md |
| 11차시 §3.5 셀프 테스트·판서 모아보기·녹음 타임라인 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week11_20261118/study_guide_summary_part04.md |
| 12차시 §0-1–1-2 강의 흐름·SVM dual·내적·KKT | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week12_20261125/study_guide_summary_part01.md |
| 12차시 §1-3–2-2 커널 트릭·SVM = hinge + ridge·신경망 기초 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week12_20261125/study_guide_summary_part02.md |
| 12차시 §2-3–2-6 MNIST·CNN·IMDB·RNN | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week12_20261125/study_guide_summary_part03.md |
| 12차시 §2-7–3-1 SGD·dropout·double descent·dropout = ridge 증명 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week12_20261125/study_guide_summary_part04.md |
| 12차시 §3-2–4-4 입력 잡음 = ridge·한 장 요약·강조·서술형·계산 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week12_20261125/study_guide_summary_part05.md |
| 12차시 §4-5–4-6 객관식 퀴즈·플래시카드 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week12_20261125/study_guide_summary_part06.md |
| 13차시 §10.1–11.2 딥러닝 정리·생존분석 도입·중도절단 자료 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week13_20261202/study_guide_summary_part01.md |
| 13차시 §11.3–11.9 S(t)·h(t)·KM·log-rank·Cox·partial likelihood·Cox 해석 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week13_20261202/study_guide_summary_part02.md |
| 13차시 §11.10–13.7 축소·C-index·확장 주제·다중검정·BH·permutation | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week13_20261202/study_guide_summary_part03.md |
| 13차시 강조 Top 14·던진 질문·공식 요약·계산 연습 문제 1–18(딥러닝·생존분석·다중검정) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week13_20261202/study_guide_summary_part04.md |
| 13차시 개념 퀴즈 Q1–Q49 | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week13_20261202/study_guide_summary_part05.md |
| 예상문제 모음 8부(9·10차시·11차시 O/X) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/exam_questions_part08.md |
| 예상문제 모음 9부(11차시 계산·서술형·12차시) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/exam_questions_part09.md |
| 예상문제 모음 10부(13차시 계산 연습 문제 1–18) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/exam_questions_part10.md |
| 예상문제 모음 11부(13차시 개념 퀴즈) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/exam_questions_part11.md |
| 강조 포인트 모음 5부(8차시 이어서·9차시) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/key_points_part05.md |
| 강조 포인트 모음 6부(11·12·13차시) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/key_points_part06.md |
| 기말 면담(구술) 대비 1부(형식·답변 틀·I1–I14) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_interview_part01.md |
| 기말 면담(구술) 대비 2부(I15–I21·연습 프롬프트·자기 평가표·프로젝트 질문 틀·칠판 유도 연습) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_interview_part02.md |
| 기말 프롬프트 북 1부(시험 프롬프트 P0·짧은 명령어·P1~P9 템플릿·F1~F45 한 줄 프롬프트) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_prompt_book_part01.md |
| 기말 프롬프트 북 2부(실습 코드 P6·AI 사용 리포트 템플릿·상황별 대처·점검표·여러 문항과 횟수 제한·조건별 대처) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_prompt_book_part02.md |
| 기말 프롬프트 북 3부(맞춤 지침 — 시험 규정이 허용할 때만) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_prompt_book_part03.md |
| 기말 채점표 1부(1~6절: 채점 기준·면담 평가 기준·모의고사 A·B) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_rubric_part01.md |
| 기말 채점표 2부(7~10절: 모의 면담 C·ChatGPT 채점 프롬프트·기계 채점 도구·기록표) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_rubric_part02.md |

### 13. 그림·출력 읽기 점검표 (그림을 주고 해석하라는 문항 대비)

학습자료 변환본에는 그림이 빠지고 설명만 남아 있으므로, 시험에 그림·R 출력이 나오면 아래 순서로 읽는다. **시험 중에는 이미지를 붙일 수 없으므로 그림을 글로 옮겨 친다**: `그림: [종류 — 예: CV 오차 곡선] · x축 [이름·범위·로그 여부] · y축 [이름·범위] · 모양 [예: U자, 최솟값은 x = 0.01 근처이고 격자 끝] · 범례·색 [그룹] · 눈에 띄는 값 [교차점·꺾임·표의 숫자] · 질문 [원문]`. ChatGPT는 허브 시험 모드 규칙 6번에 따라 이 글을 아래 표의 순서로 읽는다. 공통 원칙: **축과 단위 → 최솟값·교차·꺾임 위치 → 그 위치가 격자·범위의 끝인지 → 학습 자료인지 검증 자료인지 → 한 줄 결론**.

| 그림·출력 | 먼저 볼 것 | 이렇게 읽는다 | 근거 |
|---|---|---|---|
| CV 오차 곡선(λ·df·M·cost·mtry 격자) | 최솟값 위치, 1-SE 범위 | 최솟값이 격자 끝이면 범위를 넓혀 다시 돌린다("너 튜닝 어떻게 했어?"). 바닥이 평평하면 1-SE로 단순한 모형 | 11차시 §1.13 |
| PCR·PLS validationplot, % variance explained | 성분 수 M별 MSEP, X 행과 Y 행 | 떨어지는 칸이 맨 앞쪽이면 차원축소가 잘 작동(변수 간 상관이 높을 때). CV가 전체에 가까운 M을 고르면 이득이 거의 없다(Credit M = 10). X 분산을 많이 설명해도 Y 설명은 작을 수 있다(PCR은 Y를 보지 않음) | 9차시 §2.5 |
| scree plot(PVE) | 꺾이는 곳 | 앞에서 뚝 떨어지면 소수 성분으로 충분. 누적 90%는 rule of thumb | 9차시 §2.4 · §4 |
| 다항회귀·스플라인 적합선과 ±2SE 신뢰대 | 양 끝의 신뢰대 폭 | 고차 다항식은 자료가 적은 끝에서 신뢰대가 넓어진다. 자연 스플라인은 경계 밖 선형이라 끝이 좁다 | 10차시 「다항회귀 (Polynomial Regression)」 · 「자연 3차 스플라인 (Natural Cubic Splines)」 |
| gam.check() 기저 차원 표 | k′, edf, k-index, p | edf ≈ k′이면 기저가 부족 → k를 늘린다. k를 늘려도 k-index < 1이고 p가 작으면 k가 아니라 모형 구조·이상값·분포(음이항) 문제 | 10차시 「Step 2: 기저 차원(k) 점검 읽는 법」 · 「Step 3: k를 늘린 뒤의 점검 결과」 |
| GAM summary·평활항 그림 | 항별 edf와 p, 곡선 모양 | edf ≈ 1이면 사실상 직선(선형항으로 바꿔도 됨) = 큰 λ. p-value는 슬라이드 문구가 아니라 표에서 직접 읽는다. 기온은 약 70°F 이상에서 사망이 급증 | 10차시 「Step 5: 선택된 모형 살펴보기 (summary)」 · 「Step 3: 평활항 그림 해석」 |
| DLM 지연–반응 곡선, DLNM 곡면 | 신뢰대가 RR = 1 위에 있는 lag, 누적 효과 | 신뢰대가 1 위인 lag까지 유의. Σβ_ℓ = 누적 효과. 곡면은 lag별·노출값별 단면으로 자른다 | 10차시 「지연-반응 함수 비교: 제약 없는 DLM vs 스플라인 DLM」 · 「곡면 자르기: lag별·기온별 단면」 |
| 트리 가지치기 CV(cv.tree, plotcp) | 크기(size·cp)별 CV 오차의 최소·1-SE | 큰 트리는 훈련 오차만 낮다. CV·검정 오차는 작은 트리 근처에서 최소 | 11차시 §1.4 · §1.5 |
| 배깅·RF 오차 vs 트리 수 B | 곡선이 평평해지는 B, OOB와 검정 오차 | 트리를 늘려도 과적합하지 않고 평평해진다(약 100개 이후, 500개면 충분). OOB ≈ 검정 오차. RF(m = √p)가 배깅보다 낮다 | 11차시 §1.8 · §1.10 |
| 부스팅 CV 오차 vs 트리 수 | 최적 B가 상한에 붙었는가 | 부스팅은 B가 크면 과적합할 수 있어 CV로 B를 고른다. 상한에 붙었으면 늘려 다시. λ를 줄였으면 B도 늘린다 | 11차시 §1.11 · 10차시 「부스팅의 튜닝 모수 세 가지」 |
| 변수 중요도 막대그림 | impurity(Gini·RSS 감소)인지 permutation인지 | 예측 기여도이지 인과 효과가 아니다. 두 척도의 순위는 다를 수 있고, permutation은 불가능한 변수 조합을 만들 수 있다 | 11차시 §1.12 |
| SVM 튜닝 히트맵(cost × gamma) | 최적 칸이 가장자리인가 | 가장자리면 그 방향으로 격자를 넓힌다. e1071 cost↑ = margin 좁음 = ISLR의 C↓ | 11차시 §2.4 · §3.3 |
| ROC 곡선(학습 vs 검정) | 왼쪽 위로 붙는 정도(AUC), 두 곡선의 차이 | γ가 크면 학습 ROC는 거의 완벽해도 검정은 나쁘다(과적합) → 학습 ROC로 γ를 고르지 않는다. AUC < 0.5면 점수 부호를 의심 | 11차시 §2.7 · 12차시 §1-4 |
| 신경망 학습·검증 손실(epoch) | 검증 손실이 다시 오르는 지점 | 그 전에 멈추면 early stopping = ridge와 비슷한 정규화 | 13차시 §10.8 · 12차시 §2-9 |
| double descent 곡선 | 보간 임계점(d = n) | d < n은 고전적 U자 → d = n에서 폭발 → d > n에서 최소 노름 해로 다시 하강. 훈련 오차 0이어도 검정 오차가 좋을 수 있다 | 13차시 §10.9 · 12차시 §2-11 |
| Kaplan–Meier 곡선 | 계단(사망 시점), censoring 표시, 점선 신뢰대 | censored는 곡선을 떨어뜨리지 않고 이후 risk set에서만 빠진다. 마지막 관측이 censored면 0까지 떨어지지 않는다. 점선 = Greenwood 신뢰구간 | 13차시 §11.4 |
| 두 KM 곡선의 교차 | 교차 여부 | 교차하면 PH 위배를 의심하고, log-rank는 O − E가 상쇄되어 곡선이 달라도 기각하지 못할 수 있다 | 13차시 §11.5 · §11.7 |
| cox.zph, log(−log Ŝ) 그림 | 평행성, p | 평행하면 PH가 맞다. 유의하면 위배 의심(층화·시간의존 계수는 [일반] 지식) | 13차시 §11.12 |
| 위험군별 KM(검정 자료의 삼분위) | 곡선의 분리 | 뚜렷이 분리되면 모형이 위험을 잘 구분한다. C-index 0.5 = 무작위 | 13차시 §11.11 |
| BH 그림(정렬된 p vs 직선 qj/m) | 직선 아래 점 중 가장 오른쪽 | 그 점까지 모두 기각(step-up) — 중간에 직선 위로 나온 점도 포함 | 13차시 §13.5 |

**말로 할 때** — "이 그림에서 ① 최솟값이 ○○에 있고 ② 그것이 격자 끝이 아니므로(끝이면 넓혀 다시) ③ ○○를 고른다. ④ 학습 자료가 아니라 CV·검정 자료로 본 것이다." 순서로 말하면 면담의 꼬리 질문("격자는 어떻게 정했나?", "학습 오차로 고르면?")에도 바로 이어진다.

### 14. 한 장 요약 (목적함수·공식·흔한 실수 — 시험 직전에 훑어보기)

시험 직전에 훑어보는 한 장 요약이다(ChatGPT도 이 절을 근거로 쓸 수 있다). 자세한 식과 유도는 각 F의 답안 핵심.

#### 목적함수와 조절모수

| 방법 | 무엇을 최소화·최대화 | 조절모수(커지면) | 고르는 법 |
|---|---|---|---|
| PCA | max Var(αᵀX) s.t. αᵀα = 1 → Σ의 고유벡터 | 성분 수 M | PVE·scree(Y 안 봄) |
| PCR · PLS | 성분 M개로 최소제곱 · PLS 방향은 max Cor²(Y, αᵀX)·Var(αᵀX) → α ∝ Cov(X, Y) | M(분산↑) | CV |
| 회귀·자연 스플라인 | RSS(기저 bs·ns) | 매듭 수·df | CV |
| 평활 스플라인 | RSS + λ∫g″² | λ(직선 쪽, df↓) | LOOCV·GCV |
| GAM | 항별 벌점 가능도 | k(상한), λⱼ(REML) | gam.check·AIC |
| 회귀 트리 | RSS + α∣T∣ | α(작은 트리) | CV(1-SE) |
| 분류 트리 | Gini·entropy로 키우고 오류율로 가지치기 | α | CV |
| 배깅·RF | 트리 평균 | mtry(m ≈ √p), ntree | OOB·CV(B↑ 과적합 없음) |
| 부스팅 | 잔차에 작은 트리 × λ를 순차로 | B(과적합 가능)·λ·d | CV |
| SVM | hinge Σmax(0, 1 − yᵢf(xᵢ)) + λ‖β‖² | ISLR C↑ = margin 넓음 = e1071 cost↓ | CV |
| 커널 SVM | 같은 식에 K(x, x′) | γ(국소·구불구불) | CV(학습 ROC 금지) |
| 신경망 | 제곱오차·cross-entropy + 정규화 | 층·유닛·ρ·epoch·dropout | 검증 오차(early stopping) |
| Cox | max partial likelihood(+ λ벌점) | λ | CV C-index(LOOCV 금지) |

#### 공식

- **PCA**: Σα = λα, Var(Z₁) = λ₁, PVE = λₖ/Σλ. Σ = ((2, 1), (1, 2)) → α₁ = (1, 1)/√2, λ₁ = 3, 75%.
- **스플라인 모수**: 3차 스플라인 K + 4(절편 포함), 자연 3차 K(교재 셈법). bs(df)의 내부 매듭 df − 3, ns(df)는 df − 1.
- **평활 스플라인**: β̂ = (XᵀX + λΩ)⁻¹XᵀY, df = tr(S_λ)(λ: 0 → ∞이면 n → 2), LOOCV = Σ[(yᵢ − ĝ(xᵢ))/(1 − Sᵢᵢ)]².
- **트리**: E = 1 − max p̂, G = Σp̂(1 − p̂) = 2p(1 − p)(이진, 최대 0.5), D = −Σp̂ log p̂(최대 ln 2).
- **배깅**: Var(Z̄) = ρσ² + (1 − ρ)σ²/B → B↑는 둘째 항만 줄임, 바닥 ρσ² → RF는 ρ를 낮춘다.
- **OOB**: (1 − 1/n)ⁿ → e⁻¹ ≈ 0.368(약 1/3), OOB 오차 ≈ LOOCV.
- **SVM**: 거리 ∣β₀ + βᵀx∣/‖β‖, margin 1/‖w‖. dual max Σαᵢ − ½ΣΣαᵢαⱼyᵢyⱼ⟨xᵢ, xⱼ⟩ s.t. αᵢ ≥ 0, Σαᵢyᵢ = 0. w = Σαᵢyᵢxᵢ, αᵢ > 0 ⇔ support vector.
- **커널**: (1 + ⟨x, z⟩)ᵈ의 특징 차원 C(p + d, d)(p = d = 2면 6), radial exp(−γ‖x − z‖²).
- **신경망**: θ ← θ − ρ∇R, 1 epoch = n/batch(60,000/128 ≈ 469). 입력 잡음·dropout의 기대 손실 = RSS + nσ²‖β‖² → ridge.
- **생존**: S(t) = P(T > t), h = f/S, S(t) = exp(−∫₀ᵗh). 상수 h → S = e^(−ht), 중앙값 ln2/h.
- **KM**: Ŝ(t) = Π(rⱼ − qⱼ)/rⱼ — censored는 이후 r에서만 빠짐, 중앙 생존시간 = Ŝ ≤ 0.5가 처음 되는 시점.
- **log-rank**: W = Σ(q₁ₖ − E₁ₖ)/√ΣVar, E₁ₖ = qₖr₁ₖ/rₖ. 그룹 하나만 넣은 Cox의 score test = log-rank.
- **Cox**: h(t∣x) = h₀(t)e^(xβ), HR = e^β(시간 무관), S(t∣x) = S₀(t)^exp(xβ), PL = Π(사건 i) e^(xᵢβ) / Σ(j ∈ R(tᵢ)) e^(xⱼβ). C-index 0.5 = 무작위.
- **다중검정**: FWER = P(V ≥ 1), FDR = E(V/R). 독립 m개 FWER = 1 − (1 − α)^m. Bonferroni p < α/m. Holm: p₍ⱼ₎ vs α/(m + 1 − j), 처음 실패에서 멈춤(step-down). BH: L = max{j: p₍ⱼ₎ ≤ qj/m}, p ≤ p₍L₎ 모두 기각(step-up). p 8개 예: 보정 없음 6 > BH 5 > Holm 3 > Bonferroni 2.

#### 흔한 실수

- 알고리즘만 쓰고 목적함수를 안 쓴다 · e1071 cost와 ISLR C의 방향을 혼동 · RF의 B를 늘리면 과적합한다고 씀(부스팅만 해당).
- 변수 중요도·SHAP·HR을 인과로 해석 · PCR이 Y를 본다고 씀 · hazard를 확률로 씀(율, 1보다 클 수 있음).
- KM에서 censored를 사망이나 제외로 처리 · BH를 처음 실패에서 멈춤(그건 Holm) · 학습 ROC·학습 C-index로 모형 선택 · CV 최솟값이 격자 끝인데 그대로 보고.

#### 그림 읽기(13절 축약)

- CV 곡선: 최솟값이 격자 끝이면 범위를 넓혀 재실행, 바닥이 평평하면 1-SE로 단순한 모형.
- PCR validationplot: 떨어지는 칸이 앞쪽이면 차원축소 효과(상관 높음), 전체 M 근처면 이득 없음.
- gam.check: edf ≈ k′ → k↑. k를 늘려도 k-index < 1·p 작음 → 구조·이상값·분포 문제. summary의 edf ≈ 1 → 선형.
- 배깅·RF 오차 vs B: 평평해지면 정상(과적합 아님). 부스팅은 최적 B가 상한이면 늘린다.
- SVM 히트맵: 최적 칸이 가장자리면 격자 확장. 학습 ROC 완벽·검정 나쁨 → γ 과적합.
- 신경망 손실: 검증 손실이 오르기 전에 멈춤 = early stopping ≈ ridge. double descent는 d = n에서 폭발 뒤 다시 하강.
- KM: censoring은 곡선을 떨어뜨리지 않음. 두 곡선 교차 → PH 위배 의심·log-rank 약함. cox.zph 유의 → PH 위배 의심.
- BH 그림: 직선 qj/m 아래 가장 오른쪽 점까지 모두 기각.

#### 답안 틀

결론 한 줄 → 목적함수(무엇을 최소화·최대화, 조절모수) → 이유(극한·그림) → 근거(식·계산 중간값) → 한계·가정 → 수업의 예·교수님 표현 → 출처.
