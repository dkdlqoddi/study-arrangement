# 오프라인 묶음 — 웹(URL)이 막힌 시험에 대비한 사본

> 「보건학을 위한 기계학습」 기말(2026-12-16, 9~13차시) 대비 공개 문서를 파일 4개로 합친 사본입니다. 내용은 허브(`llms.txt`)가 가리키는 `docs/` 문서와 같습니다. 시험 전에 시험용 랩탑에 받아 두세요(GitHub 저장소 첫 화면의 Code → Download ZIP, 또는 파일을 열고 Download raw file). 다시 만들기: `python3 tools/make_offline.py` (문서를 고치고 `python3 tools/convert_sources.py --index-only`를 돌린 다음).

| 파일 | 내용 |
|---|---|
| [01_final_exam_docs.md](01_final_exam_docs.md) | 기말 문서 4종 — 예상 질문 Top 45, 면담(구술) 대비, 프롬프트 북(P0·PB0 묶음 모드·코드·제한 조건별 전환표), 채점표·모의고사 |
| [02_week09_10.md](02_week09_10.md) | 9·10차시 학습자료 — 차원축소(PCA·PCR·PLS), 다항회귀·스플라인·평활 스플라인·GAM과 mgcv 실습, BKMR·DLNM, 트리 입문·배깅·RF·부스팅 |
| [03_week11_12.md](03_week11_12.md) | 11·12차시 학습자료 — 트리·가지치기·Gini·OOB·변수 중요도, SVM 마진·soft margin·dual·커널·hinge loss, 딥러닝(MNIST·CNN·RNN·dropout = ridge) |
| [04_week13.md](04_week13.md) | 13차시 학습자료 — 딥러닝 정리(정규화 요령·double descent), 생존분석(KM·log-rank·Cox·C-index), 다중검정(Bonferroni·Holm·BH·permutation) |

## 언제 어떻게 쓰나

1. **URL 열기는 막혔지만 파일 업로드는 될 때** — ChatGPT 새 대화에 01을 먼저, 문항에 맞는 차시 파일을 함께 올리고 [기말 프롬프트 북](../docs/compiled/final_prompt_book.md) 9절의 **PB0-업로드** 프롬프트를 보낸다. ChatGPT는 올린 파일을 검색해서 읽으므로 "01 파일에서 'F43'을 찾아 답안 핵심을 그대로 인용해"처럼 찾을 말을 주면 정확해진다.
2. **업로드도 안 되고 랩탑의 파일만 볼 수 있을 때** — 메모장이나 VS Code로 열고 Ctrl+F. 예상 질문은 `**F43 [`처럼 번호로, 개념은 키워드로 찾는다(어느 차시에 있는지는 [TOPICS.md](../TOPICS.md)).
3. **종이 한 장만 허용될 때** — 01에 들어 있는 「기말 예상 질문」 14절(A4 한 장 요약)을 인쇄한다. 인쇄용 PDF는 `python3 tools/make_offline.py --pdf`가 `offline/a4_summary.pdf`로 만든다(PDF는 저장소에 올리지 않는 로컬 파일).

어떤 자료를 쓸 수 있는지는 시험에서 공지된 조건을 따른다. 묶음에는 AI가 정리한 2차 자료가 들어 있다(「기말 예상 질문」 등 기말 문서 전체, 학습자료의 [추가]·'Claude 해설' 표시 부분은 교수님 말씀이 아님).

파트 경계마다 `<!-- 원본 k/n: docs/… -->` 주석으로 원본 파일을 적어 두었다. 원본과 다르면 `python3 tools/make_offline.py --check`가 알려 준다(테스트도 같은 점검을 한다).
