# 보건학을 위한 기계학습 — 학기 학습자료 (Markdown)

서울대 보건대학원 「보건학을 위한 기계학습」(2026-2학기) 수업에서 배운 내용을 **ChatGPT 웹사이트에서 URL로 바로 읽을 수 있는 Markdown**으로 정리한 저장소입니다. 주교재는 ISLR(*An Introduction to Statistical Learning*, 1판)입니다.

- **공개 범위는 각 차시 「시험대비 학습자료 요약본」과 학기 「모아보기」 문서만**입니다. 전체판·강의노트·슬라이드·녹음 받아쓰기·논문읽기과제·R 코드는 저작권과 개인정보 때문에 공개하지 않고 로컬 `private/` 폴더(git 제외)에만 둡니다. 원본(PDF·PPTX·녹음·사진)과 교재·논문 원문도 올리지 않습니다(아래 참고 링크).
- 모든 문서는 **파일당 12,000 tokens 이하**로 나뉘어 있어 ChatGPT가 한 번에 읽을 수 있습니다. 긴 문서는 `_part01.md`, `_part02.md` … 로 이어지고, 각 파트 머리에 이전/다음 링크가 있습니다.
- 학습자료·받아쓰기·OCR은 자동 생성물이므로 오류가 있을 수 있습니다. 문서 머리의 ⚠️ 주의 문구를 확인하세요.
- **ChatGPT에는 URL 하나만 주면 됩니다.** `llms.txt`가 질문 유형별 안내와 차시별 절 색인을 담은 허브라서, ChatGPT가 알맞은 문서를 스스로 찾아 읽습니다(아래 "ChatGPT에서 쓰는 법"). 13차시까지 늘어 한 파일에 다 들어가지 않으므로, 허브에는 9~13차시(기말 범위)의 파트별 절 제목을 두고 1~8차시의 자세한 절 색인과 중간고사 대비 문서 3종은 허브가 링크하는 [llms-midterm.txt](llms-midterm.txt)에 둡니다.

## 기말고사 — 2026-12-16(수)

- **일정**: 2026-12-09(수) 조별 프로젝트 발표, 2026-12-16(수) 기말고사 — 10차시 녹음("16일이 기말고사, 그 다음에 9일이 프로젝트 발표"), 11차시 녹음(남은 수업 2회 → 프로젝트 발표·기말고사), 13차시 마지막 공지("다음 주 조별 프로젝트 발표, 그다음 주 기말고사").
- **형식은 미정**: 9차시(11/04)에 교수님이 "기말고사는 면담으로 시험을 대신할까?", "면담이 가장 정확한 평가 방식이 아닐까?"라고 고심을 밝혔지만 확정하지 않았습니다. 중간고사 문제는 GPT·Claude·Gemini에 넣어 보고 AI가 쉽게 푸는 문제는 뺐다고 했습니다. **최종 형식·범위·AI 허용 여부는 ETL 공지를 확인하세요.** 원문은 [강조 포인트 모음의 9차시 절](docs/compiled/key_points.md)(평가·시험·AI 사용 관련 발언).
- **기말 범위로 보이는 자료(중간고사 이후)**: 9차시 차원축소(PCA·PCR·PLS)·Ch7 도입 → 10차시 Ch7 비선형 모형·BKMR·DLNM·GAM 실습·Ch8 트리 → 11차시 Ch8 앙상블·Ch9 SVM → 12차시 SVM 쌍대·커널·Ch10 딥러닝·dropout = ridge 증명 → 13차시 Ch10 정리·Ch11 생존분석·Ch13 다중검정. 각 차시 README의 '시험 포인트'에 한 줄 요약이 있습니다.
- **연습 문제**: [예상 시험 문제 모음](docs/compiled/exam_questions.md)의 9~13차시 절(9차시 면담형 대비 포함, 10~13차시 학습자료의 예상 문제·계산 문제·객관식 퀴즈는 정답·해설 포함), [강조 포인트 모음](docs/compiled/key_points.md)의 9·11·12·13차시 절, [용어집](docs/compiled/glossary.md)의 플래시카드 절.

기말 대비로 만든 문서 네 개가 `llms.txt` 맨 위 「★ 시험 모드」와 모아보기 맨 앞에 있습니다. 형식이 정해지지 않아 **필기·AI 허용 필기·면담(구술)을 모두 대비**하도록 만들었습니다(2026-12-12 작성, AI가 정리한 [추가] 자료). 시험 당일 시간 외의 **추가 제한 조건**(프롬프트 입력 횟수, 웹·업로드 금지, 문항별 AI 허용 표시, 로그 제출, 종이 한 장 등)이 있다고 해서 2026-12-13에 대비를 더했습니다: 프롬프트 북 7절 **묶음 모드**(여러 문항을 한 번에 보내고 요약표 → 문항별 답 → 남은 일로 정리해 받기), 8절 **제한 조건별 전환표**와 당일 판단 순서, 9절과 [offline/](offline/README.md) **업로드·오프라인 사본**, 예상 질문 13절 그림·출력 읽기와 14절 **A4 한 장 요약**. ChatGPT Edu에서 허브 URL이 열리는 것은 2026-12-13에 확인했습니다.

| 문서 | 내용 | 언제 |
|---|---|---|
| [기말 예상 질문 Top 45](docs/compiled/final_predictions.md) | 9~13차시 예상 질문 45개(A/B/C 등급) + 답안 핵심(채점 포인트)·흔한 실수·근거 차시 §·**면담 꼬리 질문**·프롬프트 번호, 형식별 전략, 유형별 답안 틀, 4일 공부 순서, 자주 여는 URL, 그림·출력 읽기 점검표, A4 한 장 요약 | 공부할 때, 시험 중 문제를 받았을 때 |
| [기말 면담(구술) 대비](docs/compiled/final_interview.md) | 주제별 2분 설명 스크립트(I1~I21)와 꼬리 질문·꼭 들어갈 말, 말하기 틀(정의 → 목적함수 → 왜 → 한계 → 예 → 연결), ChatGPT 면접관 프롬프트, 자기 평가표, 조별 프로젝트 질문 틀, 칠판·종이 유도 연습(PCA·SVM dual·KM) | 면담이면 핵심 문서, 필기여도 서술 답안 뼈대 |
| [기말 프롬프트 북](docs/compiled/final_prompt_book.md) | 세션 설정 P0, 유형별 템플릿 P1~P9(P8 면접관 모드), 질문별 한 줄 프롬프트 F1~F45, 스플라인·GAM·PCR/PLS·트리·SVM·생존분석·다중검정 코드 프롬프트(튜닝 격자 끝·표준화·seed 점검, R 결과를 지어내지 않게 하는 실행 규칙), AI 사용 리포트 템플릿, 묶음 모드 PB0~PB4와 횟수별 배분표, 제한 조건별 전환표, 업로드용 PB0 | AI 허용 시험이면 시작 직후 P0(횟수 제한이면 PB0), 이후 복붙 |
| [기말 채점표·모의고사](docs/compiled/final_rubric.md) | 서술 10점 기준·감점 항목, 면담 답변 평가 5항목, ChatGPT 답 신뢰도 점검, 모의고사 A(이론 100점)·B(AI 실습 50점)·모의 면담 C(5문항), 채점 프롬프트 | 연습 답안 채점, AI 답 검증, 면담 리허설 |

**형식별로 쓰는 순서** — 면담: 면담 대비 문서에서 「기말 예상 질문」 A급과 같은 주제를 소리 내어 2분씩 → 예상 질문의 '면담 꼬리 질문'에 바로 답해 보기 → 채점표 7절 모의 면담 C를 ChatGPT 면접관(프롬프트 북 P8)과. AI 허용 필기: 프롬프트 북 P0 → 문제에 맞는 F 번호 한 줄 프롬프트 → 답을 예상 질문의 답안 핵심과 대조 → AI 사용 리포트. 로그나 AI 사용 방식을 평가하면 내 답을 먼저 쓰고 AI는 검증(P5·PB2)에만. 프롬프트 입력 횟수가 제한되면 PB0 한 번에 모든 문항 → 남은 횟수로 PB3(보완)·PB4(제출용 정리). AI 없는 필기: 예상 질문의 유도·계산 문항(PCA 라그랑주, 3차 스플라인 모수 수, Gini, 배깅 분산, 커널 내적, KM, Bonferroni·Holm·BH)을 손으로 → 모의고사 A.

AI 허용 시험이면 시작 직후 ChatGPT에 한 번 보내는 기말 **세션 설정 프롬프트(P0)**:

```
너는 서울대 보건대학원 「보건학을 위한 기계학습」 기말고사(2026-12-16, 범위 9~13차시) 보조야. 먼저 아래 허브 문서를 끝까지 읽고, 질문마다 허브의 규칙대로 알맞은 문서(raw URL)를 열어 끝까지 읽은 뒤 답해.
허브: https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt
답변 규칙
1. 한국어. 순서는 결론 → 목적함수(무엇을 최소화·최대화하나, 조절모수)와 그 이유 → 근거(식·유도·숫자) → 수업에서 강조한 표현(교수님 말 인용) → 한계·가정 → 출처("N차시 §x.y", 10차시는 "10차시 「슬라이드 제목」").
2. 자료에 없는 내용은 "자료에 없음"이라고 말하고, 일반 지식으로 보충하면 문장 앞에 [일반]을 붙여(허브의 '추측하지 말 것'보다 이 규칙이 우선).
3. 유도 문제는 가정 → 식 → 단계별 전개 → 결과 → 극한·특수 경우 검산(λ = 0, λ → ∞ 등) 순서로, 계산 문제(KM, Bonferroni·Holm·BH, Gini, 커널)는 중간값 표까지 보여 줘.
4. 코드를 쓸 때는 (a) 방법과 손실·벌점 명시 (b) 조절모수마다 넓은 격자와 CV 곡선, 최적값이 격자 끝이면 범위를 넓혀 재실행 (c) 표준화 여부(SVM·신경망·PCR/PLS·라쏘) (d) seed·fold 고정 (e) 패키지 기본값과 모수 방향(e1071 cost는 ISLR의 C와 반대) (f) 생존분석은 δ(사건 = 1) 코딩과 PH 가정 점검을 넣고, 출력 끝에 이 항목들을 확인했다고 적어. (g) 실제로 실행하지 않은 코드의 결과 숫자는 지어내지 말고 "미실행"이라고 표시해(R 코드는 내가 내 컴퓨터에서 실행한다).
5. 내가 "채점:"으로 시작하면 채점표 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_rubric_part01.md (1~4절)의 기준으로 10점 만점 채점하고 빠진 포인트를 알려 줘.
6. 내가 "면접관:"으로 시작하면 면담 대비 문서 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_interview_part01.md · https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_interview_part02.md 처럼 교수님 입장에서 질문을 하나씩 하고, 내 답에 꼬리 질문을 이어 간 뒤 끝에 평가해 줘.
7. 내가 문항 여러 개를 번호를 붙여 한꺼번에 보내면 이 순서로 정리해: 맨 앞 "## [정리] 요약표"(| 문항 | F번호 | 결론 한 줄 | 키워드 | 출처 | 확신도 |) → 문항마다 "## 문항 n · F번호 — 제목" 아래 1번 순서의 답(문항이 많으면 짧게, 예상 질문에 없으면 F없음) → 맨 끝 "## [정리] 남은 일"(확신도 낮은 문항, 내가 검산할 숫자). 길어서 끊기면 마지막 줄에 "완료: …, 남은 문항: …"을 적어.
준비됐으면 허브의 「시험 모드」 절을 3줄로 요약해 줘.
```

기계 채점: `python3 tools/eval_grade.py --template answers.md`로 틀(`## F번호`)을 만들어 답을 붙여 넣고 `python3 tools/eval_grade.py answers.md` (기말 평가 세트 `tools/eval/eval_set_final.json`이 기본, 키워드 커버리지·출처 인용, 100점 환산). `--routing`은 허브와 보조 색인만으로 근거 파트를 찾을 수 있는지 기말·중간 두 세트를 모두 점검합니다. 묶음 모드 연습은 `python3 tools/eval_grade.py --batch F13,F27,F38`이 PB0에 예상 질문을 채워 출력하고, ChatGPT의 묶음 답을 그대로 붙여 넣어 채점하면 「## 문항 n · F번호」 블록을 문항별로 나눠 봅니다([정리] 절은 점수에서 제외).

## 지난 시험 — 2026-10-28(수) 중간고사

범위는 "라쏘까지, 라쏘하고 릿지까지"(1~8차시), AI 사용 허용(ChatGPT Edu 기본), 해답지에 **AI 사용 리포트** 제출 — 원문은 [8차시 요약본 §1·§5-0](docs/week08_20261022/study_guide_summary.md). 시험용으로 만든 문서 세 개는 지금은 보조 색인 [llms-midterm.txt](llms-midterm.txt) 맨 앞과 모아보기(기말 문서 다음)에 있고, 제목에 "(지난 시험)"을 붙였습니다. 1~8차시 문제를 연습하거나 기말이 누적 범위일 때 씁니다.

| 문서 | 내용 | 언제 |
|---|---|---|
| [예상 시험 질문 Top 42](docs/compiled/exam_predictions.md) | 등급(A/B/C)별 예상 질문 42개 + 답안 핵심(채점 포인트)·흔한 실수·근거 차시 §·프롬프트 번호, 유형별 답안 틀, 3일 공부 순서, 자주 여는 URL | 공부할 때, 시험 중 문제를 받았을 때 |
| [시험용 프롬프트 북](docs/compiled/prompt_book.md) | 세션 설정 P0, 유형별 템플릿 P1~P9, 질문별 한 줄 프롬프트 Q1~Q42, 능형·라쏘 CV 코드 프롬프트(교수님 점검 항목 내장), AI 사용 리포트 템플릿, 문제 상황 대처 | 시험 시작 직후 P0, 이후 복붙 |
| [채점표·모의고사](docs/compiled/rubric.md) | 10점 채점 기준·감점 항목, ChatGPT 답 신뢰도 점검, 모의고사 A(이론 100점)·B(AI 실습 50점), 채점 프롬프트 | 연습 답안 채점, AI 답 검증 |

시험 시작 직후 ChatGPT에 한 번 보내는 **세션 설정 프롬프트(P0)**:

```
너는 서울대 보건대학원 「보건학을 위한 기계학습」 중간고사(2026-10-28) 보조야. 먼저 아래 허브 문서를 끝까지 읽고, 질문마다 허브의 규칙대로 알맞은 문서(raw URL)를 열어 끝까지 읽은 뒤 답해.
허브: https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt
답변 규칙
1. 한국어. 순서는 결론 → 근거(식·유도·숫자) → 수업에서 강조한 표현(교수님 말 인용) → 출처("N차시 요약본 §x.y").
2. 자료에 없는 내용은 "자료에 없음"이라고 말하고, 일반 지식으로 보충하면 문장 앞에 [일반]을 붙여.
3. 유도 문제는 가정 → 식 → 단계별 전개 → 결과 → 극한·특수 경우 검산 순서로, 계산 문제는 중간값까지 보여 줘.
4. 능형·라쏘 코드를 쓸 때는 (a) 방법(라쏘/능형/α) 명시·고정 (b) 로그 간격의 넓은 λ 격자 (c) CV 곡선 출력, 최솟값이 격자 끝이면 범위를 넓혀 재실행 (d) 설명변수 표준화 (e) 고른 λ로 전체 자료 재적합 (f) seed 고정을 반드시 넣고, 출력 끝에 이 항목들을 확인했다고 적어.
5. 내가 "채점:"으로 시작하면 채점표 문서 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/rubric.md 의 기준으로 내 답을 10점 만점으로 채점하고 빠진 포인트를 알려 줘.
준비됐으면 허브의 「시험 모드」 절을 3줄로 요약해 줘.
```

기계 채점(중간고사 세트 `tools/eval/eval_set.json`, 30문항): `python3 tools/eval_grade.py --set midterm --template answers.md`로 틀(`## Q번호`)을 만들어 답을 붙여 넣고 `python3 tools/eval_grade.py answers.md`(Q 번호면 중간고사 세트를 자동 선택). 2026-12-12에 허브의 시험 모드를 기말용(`FINAL_EXAM_MODE`)으로 바꿨고, 중간고사 설정은 `MIDTERM_EXAM_MODE`로 보관합니다.

## 문서를 빨리 찾아가는 방법 (추천 순)

| # | 방법 | 이런 때 쓴다 | 어떻게 | 예 |
|---|---|---|---|---|
| 1 | **허브 URL 하나로 질문** [llms.txt](llms.txt) | ChatGPT에 물을 때 (기본) | 아래 템플릿처럼 `llms.txt` raw URL과 질문만 보낸다. ChatGPT가 허브의 색인을 읽고 알맞은 문서를 열어 답한다 | "…/llms.txt 를 읽고 안내에 따라 자료를 찾아 답해줘. 질문: LOOCV 지름길 공식이 왜 성립해?" |
| 2 | **모아보기** `docs/compiled/` | 시험 직전, 또는 개념 하나를 **학기 전체에서** 찾을 때 | [용어집](docs/compiled/glossary.md) · [예상문제](docs/compiled/exam_questions.md) · [교수님 강조 포인트](docs/compiled/key_points.md) · [체크리스트](docs/compiled/checklists.md) · [요약표](docs/compiled/summary_tables.md) · [강의 개요](docs/compiled/overviews.md) · [핵심 수식 정리(LaTeX)](docs/compiled/formulas.md) · 기말 [예상 질문](docs/compiled/final_predictions.md)·[면담 대비](docs/compiled/final_interview.md)·[프롬프트 북](docs/compiled/final_prompt_book.md)·[채점표](docs/compiled/final_rubric.md) · 지난 시험(중간) [예상 질문](docs/compiled/exam_predictions.md)·[프롬프트 북](docs/compiled/prompt_book.md)·[채점표](docs/compiled/rubric.md) 중 하나를 연다 | ChatGPT에 `glossary.md` raw URL을 주고 "lasso와 ridge의 차이를 이 용어집 기준으로 설명해줘" |
| 3 | **주제별 인덱스** [TOPICS.md](TOPICS.md) (AI용: [llms-topics.txt](llms-topics.txt) · [llms-topics-2.txt](llms-topics-2.txt)) | 키워드는 아는데 **몇 차시**인지 모를 때 | 키워드 행 → 차시·문서 링크. AI용 파일은 같은 표를 절(§)이 든 파트의 raw URL로 바꾼 것으로, 허브가 필요할 때 스스로 연다 | "ROC/AUC" → 4차시 요약본, `slides/binary_classifier_performance.md` |
| 4 | **주차 인덱스** [INDEX.md](INDEX.md) → `docs/weekNN_*/README.md` | 특정 차시의 요약본을 볼 때 | 주차별 요약본 표에서 클릭. 여러 부로 나뉜 요약본은 `study_guide_summary.md` 목차 파일에서 절 위치를 확인 | 6차시 → 요약본 3부 |
| 5 | **모아보기 문서 직접 지정** `docs/compiled/` | 허브를 거치지 않고 특정 모아보기 파트만 읽히고 싶을 때 | 해당 파트의 raw URL을 직접 준다 | 아래 템플릿 B |
| 6 | **GitHub 검색** | 정확한 문구·수식 이름·영문 용어로 찾을 때 | 저장소 페이지 위쪽 검색창에 `repo:dkdlqoddi/study-arrangement "LOOCV"` 또는 파일 목록에서 `t` 키 | `"double descent"` |
| 7 | **로컬 ripgrep/grep** | 터미널에서 즉시 찾을 때 | `rg -n "bootstrap" docs/` · `rg -l "교수님 말씀 · 녹음" docs/week05*` | |
| 8 | **받아쓰기 시각으로 녹음 위치 찾기** (로컬 전용) | 교수님이 **실제로 어떻게 말했는지** 확인할 때 | 요약본의 `[녹음2 31:40]` 표기 → `private/docs/weekNN_*/transcripts/rec2.md`의 `## 30:00 – 35:00` 절 → 원본 녹음 파일의 그 시각 | 비공개 자료라 GitHub에는 없음 |
| 9 | **전체판 박스 라벨로 출처별 읽기** (로컬 전용) | 교수님 말씀만/교재 보충만 골라 볼 때 | `private/docs/…/study_guide_full/`에서 `**교수님 말씀 · 강의노트`, `**교재 보충 · ISLR`, `**예상문제**` 라벨을 검색 | `rg -n "교수님 말씀 · 녹음" private/docs/week03*/study_guide_full/` |
| 10 | **ChatGPT Projects / Custom GPT에 업로드** (선택) | URL 없이 매 대화에서 자동 검색하고 싶을 때, 또는 비공개 자료(전체판·받아쓰기)까지 쓰고 싶을 때 | `docs/`(공개)나 `private/docs/`(로컬)를 zip으로 묶어 Project 파일로 추가 | 업로드한 파일은 공개되지 않음 |

## 주차별 바로가기

| 차시 | 날짜 | 주제 | 바로가기 |
|---|---|---|---|
| 1 | 2026-09-02 | 과목 소개 · Chap1 Introduction · Chap2 Part I (Statistical Learning) | [인덱스](docs/week01_20260902/README.md) · [요약본](docs/week01_20260902/study_guide_summary.md) |
| 2 | 2026-09-09 | Chap2 Part I 복습(f 추정, parametric/non-parametric, KNN·차원의 저주) · Chap2 Part II(MSE, Bias-Variance, Bayes classifier) · Efron 논문 발표 | [인덱스](docs/week02_20260909/README.md) · [요약본](docs/week02_20260909/study_guide_summary.md) (전체판에서 2026-10-25 작성) |
| 3 | 2026-09-16 | Chap2 Part II 마무리 · Double descent 발표 · Chap3 Linear Regression · 회귀→경사하강→신경망 · Chap4 분류 시작(로지스틱, MLE) | [인덱스](docs/week03_20260916/README.md) · [요약본](docs/week03_20260916/study_guide_summary.md) |
| 4 | 2026-09-23 | 로지스틱 회귀 심화(우도·Newton–Raphson·odds ratio·환자-대조군) · 다항 로지스틱 · 판별분석의 출발점 · TRIPOD/PROBAST 발표 | [인덱스](docs/week04_20260923/README.md) · [요약본](docs/week04_20260923/study_guide_summary.md) |
| 5 | 2026-09-30 | 판별분석(LDA) · 다변량 정규분포 · Naive Bayes · 이진 분류기 성능(임계값·민감도·특이도·ROC·AUC) | [인덱스](docs/week05_20260930/README.md) · [요약본](docs/week05_20260930/study_guide_summary.md) |
| 6 | 2026-10-07 | 분류기 성능 심화(c-통계량·calibration·PPV/NPV) · Bootstrap · Cross-Validation 시작 | [인덱스](docs/week06_20261007/README.md) · [요약본](docs/week06_20261007/study_guide_summary.md) |
| 7 | 2026-10-14 | Cross-Validation 완결(LOOCV·1-SE·올바른 CV) · Model Selection(subset·Cp/AIC/BIC) · 능형회귀·라쏘 시작 | [인덱스](docs/week07_20261014/README.md) · [요약본](docs/week07_20261014/study_guide_summary.md) |
| 8 | 2026-10-21 | AIC·BIC 유도 · 능형회귀·라쏘 심화 · elastic net·bridge·fused lasso · LLM 사용 시 시험 주의 (Ch7 자료 배포) | [인덱스](docs/week08_20261022/README.md) · [요약본](docs/week08_20261022/study_guide_summary.md) |
| 9 | 2026-11-04 | 6.3 차원축소(PCA·PCR·PLS) · 6장 정리 · Ch7 도입(다항회귀 → 스플라인) · 기말 형식(면담) 고심 | [인덱스](docs/week09_20261104/README.md) · [요약본](docs/week09_20261104/study_guide_summary.md) (전체판에서 2026-12-12 작성) |
| 10 | 2026-11-11 | Ch7 비선형 모형(스플라인·평활 스플라인·국소회귀·GAM) · BKMR · DLM/DLNM · GAM 실습(mgcv) · Ch8 트리 기반 방법 | [인덱스](docs/week10_20261111/README.md) · [학습자료](docs/week10_20261111/study_guide_summary.md) (HTML 학습자료 변환) |
| 11 | 2026-11-18 | Ch8 트리·가지치기·배깅·랜덤포레스트·부스팅·변수 중요도 · Ch9 SVM 1부(maximal margin, soft margin, feature expansion) | [인덱스](docs/week11_20261118/README.md) · [학습자료](docs/week11_20261118/study_guide_summary.md) (HTML 학습자료 변환) |
| 12 | 2026-11-25 | SVM 2부(쌍대·KKT·커널 트릭·hinge loss) · Ch10 딥러닝(신경망·CNN·RNN·double descent) · Dropout·입력 잡음 = ridge 증명 | [인덱스](docs/week12_20261125/README.md) · [학습자료](docs/week12_20261125/study_guide_summary.md) (HTML 학습자료 변환) |
| 13 | 2026-12-02 | Ch10 딥러닝 정리 · Ch11 생존분석(KM·log-rank·Cox·partial likelihood·C-index) · Ch13 다중검정(FWER·Bonferroni·Holm·FDR·BH) | [인덱스](docs/week13_20261202/README.md) · [학습자료](docs/week13_20261202/study_guide_summary.md) (HTML 학습자료 변환) |

전체 목록과 분량(tokens)은 [INDEX.md](INDEX.md)에 있습니다. 여러 부로 나뉜 요약본은 `study_guide_summary.md`가 목차(각 부에 든 절 제목과 raw URL) 역할을 합니다.

## ChatGPT에서 쓰는 법

**방법 1 (권장) — URL 하나와 질문만 보내기.** `llms.txt`는 AI용 허브입니다. 사용 규칙, 질문 유형별 안내, 모아보기 문서 목록, 차시별 요약본의 절(§) 색인과 raw URL이 들어 있어 ChatGPT가 스스로 알맞은 문서를 열어 읽습니다.

```
다음 URL의 안내 문서를 읽고, 그 안의 규칙대로 질문에 맞는 자료를 찾아 읽은 뒤 답해줘. 답 끝에 출처(차시·절)를 밝혀줘.
URL: https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt
질문: LOOCV의 지름길 공식이 왜 성립하는지, 교수님이 어떻게 설명했는지 알려줘.
```

질문 예: "lasso와 ridge의 차이를 수업 내용 기준으로 비교해줘", "6차시 예상문제 중 서술형만 골라 내게 출제하고 채점해줘", "AUC가 c-통계량과 같다는 증명을 단계별로 설명해줘", "교수님이 시험에 대해 언급한 내용을 모두 모아줘".

**방법 2 — 문서를 직접 지정하기.** raw URL 규칙은 `https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/` + 저장소 안 경로입니다.

```
https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/glossary_part01.md
https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/week05_20260930/study_guide_summary_part01.md
```

- 문서 하나: "다음 URL의 문서를 읽고 ○○에 대해 설명해줘. 근거가 된 절 제목을 함께 알려줘. URL: …"
- 여러 파트: "이 문서는 N부로 나뉘어 있어. 1부부터 차례로 모두 읽은 뒤 ○○ 관련 내용을 정리해줘. URL: …_part01.md, …_part02.md, …"
- 시험 대비: "exam_questions_part01.md를 읽고 서술형 문제만 골라 하나씩 출제해줘. 내가 답하면 모범 답안과 비교해 채점해줘."

주의: ChatGPT가 긴 페이지를 앞부분만 읽는 경우가 있어 파일 크기를 12,000 tokens 이하로, 허브(`llms.txt`)도 11,000 tokens 이하로 유지합니다(시험 모드 블록 포함). 13차시 분량이 한도를 넘어서 1~8차시의 파트별 절 색인은 보조 색인 `llms-midterm.txt`로 옮겼고, 10~13차시처럼 슬라이드 단위 제목이 많은 차시는 허브에서 제목을 짧게 줄여 씁니다. 그래도 잘리면 "문서의 뒷부분(○○ 절)을 다시 읽어줘"라고 요청하세요.

## 다시 생성하기

원본 폴더가 있는 PC에서:

```bash
python3 -m pip install --user -r tools/requirements.txt
python3 tools/convert_sources.py                # 전체 변환 + 인덱스
python3 tools/convert_sources.py --only week09  # 한 주차만
python3 tools/convert_sources.py --index-only   # 인덱스·모아보기만 다시 생성
python3 tools/check_links.py                    # 깨진 링크·토큰 한도 초과·비공개 누출 점검
tools/run_tests.sh                              # 단위 테스트 (pytest)
python3 tools/eval_grade.py --routing           # 허브 라우팅 점검(기말·중간 세트) · answers.md 를 주면 답안 기계 채점
python3 tools/make_offline.py                   # 오프라인 묶음 offline/*.md 다시 만들기(--index-only 다음에, --pdf 면 A4 한 장 PDF도)
python3 tools/photos.py                         # 칠판 사진 썸네일·설명 표 (비공개 private/)
```

주차를 쉼표로 여러 개 지정해(`--only week04,week05`) 터미널 여러 개에서 나눠 돌릴 수 있습니다. 주차별 결과는 `docs/weekNN_*/week_manifest.json`에 기록되고, 마지막에 `--index-only`로 합칩니다.

새 주차를 넣는 절차와 할 일 목록은 [PLAN.md](PLAN.md)를 보세요.

## 공개 범위와 출처

- **공개**: 각 차시 시험대비 학습자료 **요약본**(`docs/weekNN_*/study_guide_summary*.md`)과 **모아보기**(`docs/compiled/`, 핵심 수식 정리·기말 대비 문서 4종·중간고사 대비 문서 3종 포함). 사람 이름(발표 학생 등)은 `[발표자]`, `[발표 학생]`으로 치환했습니다. 10~13차시는 요약본 대신 받은 자습용 HTML 학습자료의 본문(슬라이드별 해설·시험 포인트·교수님 강조·퀴즈·플래시카드)을 요약본 자리에 공개하고, 본문에 실린 녹음 전사(부록·슬라이드별 녹음 클립)는 비공개로 분리했습니다. 9차시는 전체판만 받아서, 비공개 전체판을 바탕으로 요약본을 새로 써(2026-12-12) 공개합니다.
- **비공개(로컬 `private/`, git 제외)**: 전체판(9차시 포함), 강의노트, 교수님 슬라이드 텍스트, 녹음 받아쓰기·HTML 학습자료의 녹음 전사(10·12차시), 논문읽기과제(Efron 발표·요약), R 코드, 학습자료 생성 프롬프트, 칠판 사진 썸네일과 AI 판서 설명. 동료 학생의 발표자료도 여기에만 있습니다.
- 학습자료(요약본·전체판)는 수업 노트·녹음·슬라이드·교재를 바탕으로 AI 도구로 만든 2차 자료입니다. `추가 설명` 박스는 AI 보충(교수님 말씀 아님)입니다. 자동 생성물이므로 오류가 있을 수 있습니다.
- 교재와 논문 원문은 저작권 때문에 포함하지 않았습니다. 공식 링크: ISLR 1판 <https://www.statlearning.com/> · Efron (2020) <https://doi.org/10.1111/insr.12409> · Shmueli (2010) <https://doi.org/10.1214/10-STS330> · Belkin et al. (2019) <https://doi.org/10.1073/pnas.1903070116>
- 수업 자료의 저작권은 담당 교수님에게 있습니다. 개인 학습 목적으로만 사용하세요.
