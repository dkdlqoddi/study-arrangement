# 12차시 (2026-11-25) — SVM 2부(primal → dual, 내적만 필요한 이유, KKT, 커널 트릭, 다중클래스, hinge loss + ridge) · Ch10 딥러닝(신경망·CNN·RNN·SGD·double descent) · Dropout·입력 잡음 = ridge 증명

> 변환 생성일 2026-12-13 · [전체 인덱스](../../INDEX.md) · [주제별 찾기](../../TOPICS.md) · [모아보기](../compiled/)

## 이번 차시 키워드

`MMC의 primal → Lagrangian → dual, 강쌍대성` · `w = Σαᵢyᵢxᵢ, 해가 내적(Gram 행렬)에만 의존` · `KKT 상보성: support vector만 αᵢ > 0` · `커널 트릭: 다항 커널(p=2, d=2 → 6차원), radial 커널(무한 차원, γ)` · `ROC·다중클래스(OVA vs OVO)` · `SVC = hinge loss + ridge penalty, 로지스틱과 비교` · `단층·다층 신경망, 활성함수(sigmoid → ReLU), MNIST 모수 수` · `CNN(합성곱·풀링), 문서 분류(bag-of-words), RNN, 시계열(NYSE)` · `경사하강·역전파·SGD, early stopping` · `Dropout = 데이터 가중 ridge, 입력 잡음 = ridge (증명)` · `Double descent, 최소 노름 해`

## 시험 포인트 (2026-12-16 기말고사 대비 — 형식은 ETL 공지 확인)

Lagrange multiplier("평생 써먹을 테크닉") → w = Σαᵢyᵢxᵢ, 해가 내적에만 의존 → 커널 트릭 · KKT: support vector만 αᵢ > 0 · p = 2, d = 2 다항 커널 = 6차원 φ의 내적 · SVM = hinge loss + ridge penalty · 딥러닝 = 설명변수를 스스로 만드는 회귀, 모수 ≫ 표본 → regularization · dropout·입력 잡음의 기댓값 = ridge penalty(증명) · "Regularization이 현 시점에서 가장 중요한 키워드" — 문항별 답안 핵심은 [기말 예상 질문](../compiled/final_predictions.md), 말로 설명하는 연습은 [면담 대비](../compiled/final_interview.md), 연습 문제는 [예상 시험 문제 모음](../compiled/exam_questions.md)과 [강조 포인트 모음](../compiled/key_points.md)의 `12차시` 절.

## 공개 문서 (시험대비 학습자료 요약본 — HTML 학습자료 본문, 녹음 전사 제외)

| 유형 | 문서 | 파트 | 분량(tokens) | 원본 | 비고 |
|---|---|---|---|---|---|
| 시험대비 학습자료(요약본) | 12차시 학습자료 (HTML 학습자료 변환본) | [목차](study_guide_summary.md) · [1부](study_guide_summary_part01.md) · [2부](study_guide_summary_part02.md) · [3부](study_guide_summary_part03.md) · [4부](study_guide_summary_part04.md) · [5부](study_guide_summary_part05.md) · [6부](study_guide_summary_part06.md) | 59,520 | `20261125_학습자료.html` |  |

## 비공개 자료

전체판·강의노트·슬라이드·녹음 받아쓰기·논문과제·코드는 저작권과 개인정보 때문에 공개하지 않습니다 (로컬 `private/` 폴더에 녹음 받아쓰기 1건).

