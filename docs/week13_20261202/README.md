# 13차시 (2026-12-02) — Ch10 딥러닝 정리(신경망·CNN·RNN·역전파·정규화 요령·double descent) · Ch11 생존분석(중도절단, S(t)·h(t), Kaplan–Meier, log-rank, Cox PH, partial likelihood, C-index) · Ch13 다중검정(FWER·Bonferroni·Holm·FDR·BH·permutation)

> 변환 생성일 2026-12-12 · [전체 인덱스](../../INDEX.md) · [주제별 찾기](../../TOPICS.md) · [모아보기](../compiled/)

## 이번 차시 키워드

`신경망 = 선형결합 → 비선형 활성화, softmax·cross-entropy` · `CNN·RNN·단어 임베딩, RNN vs AR` · `경사하강·역전파, 정규화 요령(dropout·증강·early stopping)` · `언제 딥러닝을 쓰나(tabular·낮은 SNR), double descent` · `중도절단(censoring) 종류, (Y, δ), 독립 중도절단 가정` · `생존함수 S(t)·위험함수 h(t)` · `Kaplan–Meier 추정량(risk set), log-rank 검정(Mantel–Haenszel)` · `LRT·Wald·Score 검정(log-rank = Cox의 score test)` · `Cox 비례위험 모형(semi-parametric), HR = e^β, partial likelihood` · `Cox 정규화(축소), C-index, immortal time bias` · `다중검정: FWER, Bonferroni, Holm` · `FDR, Benjamini–Hochberg, permutation p-value, 재현성(RDR)`

## 시험 포인트 (2026-12-16 기말고사 대비 — 형식은 ETL 공지 확인)

hazard는 확률이 아니라 순간 사망률, HR = e^β(PH 가정) · censoring은 버리지 않는다 (Y, δ) · KM(risk set의 곱)·log-rank(= Cox의 score test) 손계산 · Cox = semi-parametric, partial likelihood = 생존분석의 loss → 정규화·C-index · HR은 인과 측도가 아님, immortal time bias · 딥러닝 = 비선형 g로 설명변수를 만드는 모형, 정규화는 하나의 원리(ridge) · FWER(Bonferroni·Holm) vs FDR(BH) · p-value는 귀무분포에서(부트스트랩 꼬리 ✗ → permutation) — 문항별 답안 핵심은 [기말 예상 질문](../compiled/final_predictions.md), 말로 설명하는 연습은 [면담 대비](../compiled/final_interview.md), 연습 문제는 [예상 시험 문제 모음](../compiled/exam_questions.md)과 [강조 포인트 모음](../compiled/key_points.md)의 `13차시` 절.

## 공개 문서 (시험대비 학습자료 요약본 — HTML 학습자료 본문, 녹음 전사 제외)

| 유형 | 문서 | 파트 | 분량(tokens) | 원본 | 비고 |
|---|---|---|---|---|---|
| 시험대비 학습자료(요약본) | 13차시 학습자료 (HTML 학습자료 변환본) | [목차](study_guide_summary.md) · [1부](study_guide_summary_part01.md) · [2부](study_guide_summary_part02.md) · [3부](study_guide_summary_part03.md) · [4부](study_guide_summary_part04.md) · [5부](study_guide_summary_part05.md) · [6부](study_guide_summary_part06.md) · [7부](study_guide_summary_part07.md) | 58,513 | `20261202_study_guide.html` |  |

## 비공개 자료

전체판·강의노트·슬라이드·녹음 받아쓰기·논문과제·코드는 저작권과 개인정보 때문에 공개하지 않습니다.

