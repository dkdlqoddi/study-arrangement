#!/usr/bin/env python3
"""
(선택, 공부용) 공개 문서(기말 문서 4종 + 9~13차시 학습자료)를 Markdown 4개로 합친 로컬 사본을 private/offline/ 에 만든다.
private/ 는 git 에서 빠지므로 공개 저장소에는 올라가지 않는다. 기말은 ChatGPT 사이트에 프롬프트만 입력하는 시험이라
(다른 탭·파일 업로드 불가, 2026-12-14 확인) 시험 중에는 쓰지 않고, 공부할 때 ChatGPT Projects에 올리거나 한 파일에서 검색할 때 쓴다.
(2026-12-13에 만든 공개 offline/ 폴더는 2026-12-14 프롬프트만 입력하는 시험으로 바뀌면서 저장소에서 뺐다.)

    python3 tools/make_offline.py          # private/offline/*.md 다시 만들기 (문서를 고치고 convert_sources.py --index-only 를 돌린 뒤)
    python3 tools/make_offline.py --check  # 로컬 사본이 docs/ 와 같은지 확인(다르면 종료 코드 1)
    python3 tools/make_offline.py --pdf    # 「기말 예상 질문」 14절 한 장 요약을 private/offline/a4_summary.pdf 로

묶음은 docs/manifest.json 이 가리키는 공개 파트 파일만 쓴다(비공개 private/ 는 읽지 않는다). 파트 머리말(자동 생성 안내·이동 링크)은
떼고, 상대 링크는 글자만 남긴다(묶음 파일은 다른 폴더에 있어 링크가 깨지므로). 파트 경계에는 원본 경로를 HTML 주석으로 남긴다.
"""
from __future__ import annotations

import argparse
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "private" / "offline"   # 로컬 전용(git 제외)
MANIFEST = ROOT / "docs" / "manifest.json"
RAW_BASE = "https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/"
FINAL_DOCS = ["final_predictions.md", "final_interview.md", "final_prompt_book.md", "final_rubric.md"]
PREDICTIONS_SRC = ROOT / "tools" / "content" / "final_predictions.md"
A4_HEADING = "## 14."          # 「기말 예상 질문」의 한 장 요약 절(원본 기준 제목 단계)

# (파일 이름, 제목, 내용 설명, 문서 목록: "final" 또는 차시 번호들)
BUNDLES = [
    ("01_final_exam_docs.md", "기말 문서 4종", "예상 질문 Top 45 · 면담 대비 · 프롬프트 북 · 채점표와 모의고사", "final"),
    ("02_week09_10.md", "9·10차시 학습자료", "차원축소(PCA·PCR·PLS) · 다항회귀·스플라인·GAM · BKMR·DLNM · 트리 입문", [9, 10]),
    ("03_week11_12.md", "11·12차시 학습자료", "트리·배깅·랜덤포레스트·부스팅 · SVM·쌍대·커널 · 딥러닝", [11, 12]),
    ("04_week13.md", "13차시 학습자료", "딥러닝 정리 · 생존분석(KM·log-rank·Cox) · 다중검정(FWER·FDR)", [13]),
]
_REL_LINK = re.compile(r"(!?)\[([^\]]*)\]\((?!https?://|mailto:|#)[^)\s]+\)")


def _strip_part(text: str) -> str:
    """파트 파일의 머리말(자동 생성 안내·제목·출처·이동 링크 ~ 첫 '---')을 떼고, 상대 링크는 글자만 남긴다."""
    if text.startswith("<!--") and "\n---\n" in text:
        text = text.split("\n---\n", 1)[1]
    text = _REL_LINK.sub(lambda m: m.group(2), text)
    return text.strip() + "\n"


def _sources(manifest: dict, which) -> list[tuple[str, list[str]]]:
    """[(문서 제목, [파트 경로…])] — 기말 문서는 FINAL_DOCS 순서, 차시는 공개 요약본(학습자료)."""
    if which == "final":
        by_src = {Path(e["source"]).name: e for e in manifest["compiled"]}
        return [(by_src[n]["title"], [f["path"] for f in by_src[n]["files"]]) for n in FINAL_DOCS]
    out = []
    for w in manifest["weeks"]:
        if w.get("n") in which:
            for e in w["entries"]:
                if e.get("category") == "study_guide_summary" and e.get("public", True) and e["files"]:
                    out.append((e["title"], [f["path"] for f in e["files"]]))
    return out


def build() -> dict[str, str]:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    date = manifest.get("generated", "")
    files: dict[str, str] = {}
    for k, (name, title, desc, which) in enumerate(BUNDLES, 1):
        docs = _sources(manifest, which)
        if not docs:
            raise SystemExit(f"{name}: manifest 에 해당 문서가 없음 — convert_sources.py 먼저")
        lines = [f"# 오프라인 묶음 {k}/{len(BUNDLES)} — {title} ({desc})", "",
                 f"> 「보건학을 위한 기계학습」(서울대 보건대학원 2026-2) 공개 학습 문서를 웹 없이 쓰려고 합친 사본입니다. "
                 f"문서 생성 {date} · 원본은 저장소 docs/ (허브 {RAW_BASE}llms.txt) · 다시 만들기 `python3 tools/make_offline.py` · "
                 "공부용 로컬 사본(시험 중에는 쓰지 않음).",
                 "> 들어 있는 문서: " + " · ".join(f"({i}) {t} — {len(parts)}부" for i, (t, parts) in enumerate(docs, 1)), ""]
        for i, (doc_title, parts) in enumerate(docs, 1):
            lines += ["", f"# ({i}) {doc_title}", ""]
            for j, path in enumerate(parts, 1):
                lines += [f"<!-- 원본 {j}/{len(parts)}: {path} ({RAW_BASE}{path}) -->", ""]
                lines.append(_strip_part((ROOT / path).read_text(encoding="utf-8")))
        files[name] = "\n".join(lines).rstrip() + "\n"
    return files


def a4_markdown() -> str:
    """「기말 예상 질문」 14절(한 장 요약) 원문 — 다음 '## ' 절 앞까지."""
    text = PREDICTIONS_SRC.read_text(encoding="utf-8")
    i = text.find("\n" + A4_HEADING)
    if i < 0:
        raise SystemExit("「기말 예상 질문」에 14절(한 장 요약)이 없음")
    body = text[i + 1:]
    j = body.find("\n## ", 1)
    return body if j < 0 else body[:j + 1]


def make_pdf(path: Path) -> int:
    """한 장 요약을 A4 2단 PDF로. 한글 글꼴(맑은 고딕·나눔고딕)을 찾아 넣는다. 쪽 수를 돌려준다."""
    try:
        import pymupdf as fitz
    except ImportError:  # 옛 판(1.24 이전)
        import fitz
    import markdown

    fonts = [Path.home() / ".local/share/fonts/malgun.ttf", Path("/mnt/c/Windows/Fonts/malgun.ttf"),
             Path.home() / ".local/share/fonts/NanumGothic.ttf", Path("/usr/share/fonts/truetype/nanum/NanumGothic.ttf")]
    font = next((f for f in fonts if f.exists()), None)
    if font is None:
        raise SystemExit("한글 글꼴(malgun.ttf·NanumGothic.ttf)을 찾지 못함")
    md = a4_markdown()
    md = re.sub(r"^## 14\..*$", "## 보건학을 위한 기계학습 기말(2026-12-16, 9~13차시) — 한 장 요약", md, count=1, flags=re.M)
    html = markdown.markdown(md, extensions=["tables"])
    page = fitz.paper_rect("a4")
    m, gap = 22, 12
    colw = (page.width - 2 * m - gap) / 2
    cols = [fitz.Rect(m, m, m + colw, page.height - m), fitz.Rect(m + colw + gap, m, page.width - m, page.height - m)]

    def render(size: float, target) -> int:
        css = (f"@font-face {{font-family: kr; src: url({font.name});}} "
               f"* {{font-family: kr; font-size: {size:.2f}pt; line-height: 1.22;}} "
               f"h2 {{font-size: {size + 2.4:.2f}pt; margin: 0 0 2pt 0;}} h3 {{font-size: {size + 0.8:.2f}pt; margin: 3pt 0 1pt 0;}} "
               "p, li {margin: 0 0 1.2pt 0;} ul, ol {margin: 0 0 1.5pt 0; padding-left: 9pt;} "
               "table {border-collapse: collapse; margin: 1pt 0 2pt 0;} "
               "td, th {border: 0.4pt solid #888; padding: 0.6pt 1.6pt; vertical-align: top;} "
               "th {background-color: #eee;} code {font-family: kr;}")
        story = fitz.Story(html=html, user_css=css, archive=fitz.Archive(str(font.parent)))
        writer = fitz.DocumentWriter(target)
        pages, more = 0, 1
        while more:
            dev = writer.begin_page(page)
            pages += 1
            for rect in cols:
                more, _ = story.place(rect)
                story.draw(dev)
                if not more:
                    break
            writer.end_page()
        writer.close()
        return pages

    # 한 장(2단)에 들어가는 가장 큰 글자 크기를 찾는다(9pt부터 0.25pt씩 줄임, 6pt 아래로는 내리지 않음)
    size = 9.0
    while size > 6.0 and render(size, io.BytesIO()) > 1:
        size -= 0.25
    buf = io.BytesIO()
    pages = render(size, buf)
    doc = fitz.open("pdf", buf.getvalue())
    try:
        doc.subset_fonts()  # 쓴 글자만 남겨 글꼴 전체(수 MB)를 넣지 않는다(fontTools 필요)
    except Exception as e:  # noqa: BLE001 — 줄이지 못해도 PDF는 쓸 수 있다
        print("글꼴 줄이기 생략:", e)
    doc.save(str(path), garbage=4, deflate=True)
    return pages


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="private/offline/ 사본이 최신인지 확인만")
    ap.add_argument("--pdf", action="store_true", help="한 장 요약 PDF(private/offline/a4_summary.pdf)도 만든다")
    args = ap.parse_args()
    files = build()
    if args.check:
        stale = [n for n, t in files.items() if not (OUT / n).exists() or (OUT / n).read_text(encoding="utf-8") != t]
        print("오프라인 묶음: " + ("최신" if not stale else "다시 만들어야 함 — " + ", ".join(stale)))
        return 1 if stale else 0
    OUT.mkdir(parents=True, exist_ok=True)
    for name, text in files.items():
        (OUT / name).write_text(text, encoding="utf-8")
        print(f"{name}: {len(text):,}자")
    if args.pdf:
        pdf = OUT / "a4_summary.pdf"
        n = make_pdf(pdf)
        print(f"{pdf}: A4 {n}쪽" + ("" if n == 1 else " — 한 장을 넘음: 14절을 줄이세요"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
