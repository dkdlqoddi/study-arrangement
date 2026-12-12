<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 기말 예상 질문 Top 45 (9~13차시 · 답안 핵심·면담 꼬리 질문·근거·프롬프트) (7/7)

> 원본: `tools/content/final_predictions.md` · 변환 방식: manual · 생성일: 2026-12-12
> [◀ 이전 부분](final_predictions_part06.md) · [주차 인덱스](../../INDEX.md) · [전체 인덱스](../../INDEX.md)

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
- **D-1 (12/15 화)**: 8~9절(F36–F45) — KM 표, Bonferroni·Holm·BH를 손으로. 저녁에 채점표 7절 모의 면담 C를 ChatGPT 면접관(프롬프트 북 P8)으로 한 번, 모의고사 A 중 5문항 자기 채점.
- **당일 아침**: ETL 공지(형식·범위·장소·AI 허용 여부) 확인. AI 허용이면 프롬프트 북 P0·AI 사용 리포트 템플릿을 메모장에, 랩탑 충전. 면담이면 I1·I2(목적함수·정규화)를 한 번 더 말해 보기.
- **출제 확률이 낮다고 본 것(AI 판단)**: vbayesGP·mgcv 출력의 세부 숫자, BKMR·DLNM 논문의 세부 수식, CNN 필터 크기·층 구성 세부, 유전체 연구 역사의 연도. 단 IMDB(lasso 88% ≥ LSTM 87%)·NYSE(AR(5) 0.41 ≈ RNN 0.42)는 '딥러닝이 늘 이기지는 않는다'의 근거 수치로 외워 둔다(12차시 §2-8). "왜 쓰나·무엇을 최적화하나"는 어느 주제든 나올 수 있다.

### 12. 자주 여는 문서의 raw URL (ChatGPT에 바로 붙여 넣기)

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
| 기말 면담(구술) 대비 2부(I15–I21·연습 프롬프트·자기 평가표) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_interview_part02.md |
| 기말 프롬프트 북 1부(P0 세션 설정·P1~P9 템플릿·F1~F45 한 줄 프롬프트) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_prompt_book_part01.md |
| 기말 프롬프트 북 2부(실습 코드 P6·AI 사용 리포트 템플릿·상황별 대처·점검표) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_prompt_book_part02.md |
| 기말 채점표 1부(1~6절: 채점 기준·면담 평가 기준·모의고사 A·B) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_rubric_part01.md |
| 기말 채점표 2부(7~10절: 모의 면담 C·ChatGPT 채점 프롬프트·기계 채점 도구·기록표) | https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_rubric_part02.md |
