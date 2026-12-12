# 11차시 (2026-11-18) — Ch8 트리 기반 방법(회귀·분류 트리, 가지치기, 배깅·OOB, 랜덤포레스트, 부스팅, 변수 중요도·XAI) · Ch9 SVM 1부(초평면, maximal margin, support vector classifier, feature expansion)

> 변환 생성일 2026-12-12 · [전체 인덱스](../../INDEX.md) · [주제별 찾기](../../TOPICS.md) · [모아보기](../compiled/)

## 이번 차시 키워드

`목적함수(loss + penalty) vs 알고리즘 구분` · `회귀 트리: RSS 최소화 박스, recursive binary splitting(top-down·greedy)` · `cost complexity pruning RSS + α|T|, α는 CV` · `분류 트리: 오류율·Gini·cross-entropy` · `트리 vs 선형 모형, 장단점` · `배깅: 평균은 분산을 줄인다, OOB 오차` · `랜덤포레스트: m ≈ √p로 트리 간 상관↓, Var = ρσ² + (1−ρ)σ²/B` · `부스팅: 작은 트리·shrinkage λ·B·d` · `변수 중요도·SHAP(예측 기여 ≠ 인과)` · `hyperplane, maximal margin classifier` · `support vector classifier: slack·budget C` · `feature expansion → kernel(예습), primal → dual 보충`

## 시험 포인트 (2026-12-16 기말고사 대비 — 형식은 ETL 공지 확인)

새 방법은 objective function(loss + penalty)과 algorithm을 구분 · 분할은 RSS를 항상 줄인다 → 감소폭 기준, greedy라 결과는 무조건 과적합 → 가지치기(α는 CV) · 이진 Gini 2p(1−p) · 배깅 평균의 분산 ρσ² + (1−ρ)σ²/B → RF의 탈상관 · 부스팅은 B가 크면 과적합 · 변수 중요도는 인과가 아님 · ISLR의 C(budget)와 소프트웨어 cost는 반대 방향 — 문항별 답안 핵심은 [기말 예상 질문](../compiled/final_predictions.md), 말로 설명하는 연습은 [면담 대비](../compiled/final_interview.md), 연습 문제는 [예상 시험 문제 모음](../compiled/exam_questions.md)과 [강조 포인트 모음](../compiled/key_points.md)의 `11차시` 절.

## 공개 문서 (시험대비 학습자료 요약본 — HTML 학습자료 본문, 녹음 전사 제외)

| 유형 | 문서 | 파트 | 분량(tokens) | 원본 | 비고 |
|---|---|---|---|---|---|
| 시험대비 학습자료(요약본) | 11차시 학습자료 (HTML 학습자료 변환본) | [목차](study_guide_summary.md) · [1부](study_guide_summary_part01.md) · [2부](study_guide_summary_part02.md) · [3부](study_guide_summary_part03.md) · [4부](study_guide_summary_part04.md) | 37,223 | `ML4HS_20261118_study_guide.html` |  |

## 비공개 자료

전체판·강의노트·슬라이드·녹음 받아쓰기·논문과제·코드는 저작권과 개인정보 때문에 공개하지 않습니다.

