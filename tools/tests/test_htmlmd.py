"""
HTML 학습자료 → Markdown 변환기(tools/htmlmd.py) 단위 테스트. 원본 HTML 없이 합성 입력만 쓴다.
실행: tools/run_tests.sh
"""
from __future__ import annotations

import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))

import htmlmd  # noqa: E402

LONG_TRANSCRIPT = "교수님: 오늘은 커널 트릭을 봅니다. " * 120  # 1,500자를 넘는 전사


def _convert(tmp_path, body: str):
    f = tmp_path / "guide.html"
    f.write_text(f"<!DOCTYPE html><html><head><title>테스트 자료</title></head><body>{body}</body></html>", encoding="utf-8")
    return htmlmd.html_guide_to_md(f)


def test_katex_annotation_and_mathjax_become_dollar_math(tmp_path):
    body = (
        '<h2>2.1 커널</h2><p>내적 <span class="katex"><span class="katex-mathml"><math><semantics><mrow></mrow>'
        '<annotation encoding="application/x-tex">K(x_i, x_j)</annotation></semantics></math></span>'
        '<span class="katex-html">K(xi,xj)</span></span> 와 \\(\\lambda \\sum \\beta_j^2\\) 를 쓴다.</p>'
    )
    md, tr, st = _convert(tmp_path, body)
    assert "$K(x_i, x_j)$" in md
    assert "$\\lambda \\sum \\beta_j^2$" in md
    assert st["katex_annot"] == 1 and st["mathjax"] == 1 and tr == ""


def test_quiz_answer_and_flashcard_are_written_out(tmp_path):
    body = (
        '<div class="q" data-answer="1"><p>커널 트릭의 핵심은?</p><div class="opts">'
        '<div class="opt">특징을 직접 만든다</div><div class="opt">내적만 계산한다</div></div>'
        '<div class="explain">확장 공간의 내적을 바로 계산한다.</div></div>'
        '<div class="fc"><div class="q">hinge loss</div><div class="a">max(0, 1 − y f(x))</div></div>'
    )
    md, _, st = _convert(tmp_path, body)
    assert "**정답: B**" in md and "해설: 확장 공간의 내적" in md
    assert md.index("**정답: B**") < md.index("해설:")
    assert "**hinge loss** — max(0, 1 − y f(x))" in md
    assert st["mcq"] == 1 and st["flashcards"] == 1


def test_transcript_appendix_is_split_out_with_stub(tmp_path):
    body = (
        "<h2>4-1. 한 장 요약</h2><p>SVM = hinge loss + ridge.</p>"
        f"<h2>부록. 강의 녹음 전체 전사 (자동 음성인식)</h2><p>{LONG_TRANSCRIPT}</p>"
    )
    md, tr, st = _convert(tmp_path, body)
    assert "SVM = hinge loss + ridge" in md
    assert "커널 트릭을 봅니다" not in md          # 전사 본문은 공개 본문에 남지 않는다
    assert "비공개 자료로 분리했습니다" in md       # 대신 안내 문구가 남는다
    assert "커널 트릭을 봅니다" in tr and st["transcript_blocks"] >= 1


def test_headings_shift_and_drop_ui_hints(tmp_path):
    body = "<h1>제목</h1><h2>4-6. 플래시카드 (클릭/Space로 뒤집기, ←/→ 이동)</h2><p>카드</p><h3>10.1 단일 은닉층 (slides 2–4)</h3><p>본문</p>"
    md, _, _ = _convert(tmp_path, body)
    assert "## 제목" in md
    assert "### 4-6. 플래시카드\n" in md
    assert "#### 10.1 단일 은닉층 (slides 2–4)" in md   # 화면 조작 안내만 빼고 슬라이드 참조는 둔다


def test_ui_elements_and_base64_images_removed(tmp_path):
    body = (
        '<div class="toolbar"><button>인쇄</button><input type="search"></div>'
        '<p>본문 <img src="data:image/png;base64,iVBORw0KGgo=" alt="칠판 사진"></p>'
        "<script>var x = 1;</script>"
    )
    md, _, _ = _convert(tmp_path, body)
    assert "base64" not in md and "var x" not in md and "인쇄" not in md
    assert "[그림: 칠판 사진]" in md
