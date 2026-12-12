# 10차시 (2026-11-11) — Ch7 Moving Beyond Linearity(다항·계단·스플라인·평활 스플라인·국소회귀·GAM) · BKMR · DLM/DLNM · GAM 실습(mgcv) · Ch8 트리 기반 방법(트리·가지치기·배깅·RF·부스팅)

> 변환 생성일 2026-12-12 · [전체 인덱스](../../INDEX.md) · [주제별 찾기](../../TOPICS.md) · [모아보기](../compiled/)

## 이번 차시 키워드

`기저함수 확장: 다항회귀(전역)·계단함수` · `구간 다항식·3차 스플라인(K+4)·절단 거듭제곱 기저·자연 스플라인` · `R bs()·ns(), knot 배치와 자유도` · `평활 스플라인: 벌점 λ∫g''², 유효자유도 tr(S_λ), LOOCV 지름길` · `국소회귀(loess)` · `GAM: 가법 구조·backfitting·로지스틱 GAM` · `BKMR: 혼합 노출, 가우시안 커널, KMR = 혼합모형, spike-and-slab·계층적 변수선택(PIP)` · `DLM/DLNM: 지연효과, cross-basis, 노출-지연-반응 곡면` · `mgcv: s()·te(), k 점검(gam.check), 포아송·음이항, AIC 선택` · `트리: 재귀적 이진 분할, 비용-복잡도 가지치기, Gini·교차엔트로피` · `배깅·OOB·랜덤포레스트·부스팅·변수 중요도` · `정형(tabular) 데이터에서 트리 앙상블 vs 딥러닝(TabPFN)`

## 시험 포인트 (2026-12-16 기말고사 대비 — 형식은 ETL 공지 확인)

다섯 비선형 도구의 공통점(기저함수 확장 + 최소제곱/GLM)과 전역 vs 국소 · 3차 스플라인 모수 K+4, 자연 스플라인은 경계 선형 제약 · 평활 스플라인 λ = 0 보간 / λ → ∞ 직선, 유효자유도 = tr(S_λ) · GAM의 가법 구조와 해석 · BKMR·DLNM은 환경보건 응용(혼합 노출·지연효과) · 트리: RSS 최소 박스·탐욕적 분할·α|T| 가지치기 → 배깅·RF·부스팅 (Claude 정리 '시험 포인트' 기준) — 문항별 답안 핵심은 [기말 예상 질문](../compiled/final_predictions.md), 말로 설명하는 연습은 [면담 대비](../compiled/final_interview.md), 연습 문제는 [예상 시험 문제 모음](../compiled/exam_questions.md)과 [강조 포인트 모음](../compiled/key_points.md)의 `10차시` 절.

## 공개 문서 (시험대비 학습자료 요약본 — HTML 학습자료 본문, 녹음 전사 제외)

| 유형 | 문서 | 파트 | 분량(tokens) | 원본 | 비고 |
|---|---|---|---|---|---|
| 시험대비 학습자료(요약본) | 10차시 학습자료 (HTML 학습자료 변환본) | [목차](study_guide_summary.md) · [1부](study_guide_summary_part01.md) · [2부](study_guide_summary_part02.md) · [3부](study_guide_summary_part03.md) · [4부](study_guide_summary_part04.md) · [5부](study_guide_summary_part05.md) | 56,035 | `index.html` |  |

## 비공개 자료

전체판·강의노트·슬라이드·녹음 받아쓰기·논문과제·코드는 저작권과 개인정보 때문에 공개하지 않습니다 (로컬 `private/` 폴더에 녹음 받아쓰기 1건).

