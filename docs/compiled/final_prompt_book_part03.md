<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->
# 기말 프롬프트 북 (시험 프롬프트·명령어·템플릿·F1~F45·코드·AI 리포트) (3/3)

> 원본: `tools/content/final_prompt_book.md` · 변환 방식: manual · 생성일: 2026-12-14
> [◀ 이전 부분](final_prompt_book_part02.md) · [주차 인덱스](../../INDEX.md) · [전체 인덱스](../../INDEX.md)
> AI용 전체 URL — 이전 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/final_prompt_book_part02.md · 허브 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt

---
### 9. 맞춤 지침(Custom instructions) — 선택, 시험 규정이 허용할 때만

서울대 Edu 계정의 ChatGPT 설정에 있는 **맞춤형 지침**(Custom instructions — 메뉴 이름은 버전에 따라 "ChatGPT 맞춤 설정"·"개인 맞춤 설정"일 수 있다)에 아래를 넣어 두면 새 대화마다 기본으로 적용된다. 그래도 시험 중에는 0절 첫 줄을 그대로 친다 — 맞춤 지침이 꺼져 있거나 적용되지 않아도 같은 결과가 나오게 하기 위해서다. **시험 규정이 허용하는지 먼저 확인**하고, 시험이 끝나면 지운다(다른 대화에도 적용되므로).

```
「보건학을 위한 기계학습」 기말고사(2026-12-16) 문항을 받으면 먼저 https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/llms.txt 를 열고 그 안의 「★ 시험 모드」 규칙대로, 필요한 문서를 직접 열어 답해. 되묻지 말고 한 번에 끝까지.
```

- 넣은 뒤 새 대화에서 문항만 보내 허브를 여는지 리허설로 확인한다(6절).
- 맞춤 지침이 없어도 시험 프롬프트 첫 줄만으로 같은 동작이 되도록 만들었으므로, 규정이 애매하면 쓰지 않는다.
