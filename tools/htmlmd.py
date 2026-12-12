#!/usr/bin/env python3
"""
HTML 학습자료(자습용 인터랙티브 HTML, 10차시~) → Markdown.

    from htmlmd import html_guide_to_md
    body_md, transcript_md, stats = html_guide_to_md(Path("…/20261125_학습자료.html"))

변환 규칙
  * 수식: KaTeX(annotation 있음) → $TeX$ / $$TeX$$ 그대로.
          annotation 없는 KaTeX HTML → 분수·첨자·극한·악센트·제곱근·행렬 구조를 읽어 TeX 로 근사 복원.
          MathJax 원문 \\( \\) · \\[ \\] → $ $ · $$ $$.
  * 문제·카드: 객관식(data-answer), 플래시카드, 접힌 정답(details)을 정답이 보이는 Markdown 으로 펼침.
  * 제거: 목차(nav)·도구막대·버튼·체크박스·검색창·오디오·이미지(그림 설명 figcaption·alt 는 남김)·스크립트.
  * 링크: 문서 안 앵커·로컬 파일 링크는 글자만 남김(외부 http 링크만 유지).
  * 제목 단계: h1 → ##, h2 → ###, h3 → ####, h4 → ##### (다른 차시 요약본과 같은 구조).
  * 녹음 전사(부록·'전사 펼치기'·슬라이드별 녹음 클립)는 본문에서 떼어 transcript_md 로 따로 돌려준다
    — 공개 범위 규칙상 받아쓰기는 비공개(private/)로 보낸다.
"""
from __future__ import annotations

import re
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag

B64_RE = re.compile(r"data:[a-zA-Z]+/[a-zA-Z0-9.+-]+;base64,[A-Za-z0-9+/=\s]+")
ZW_RE = re.compile(r"[\u200b\u200c\u200d\ufeff]")
PH_RE = re.compile(r"MATHXPH(\d+)X")
# 제목에 붙은 화면 조작 안내: "(보기를 클릭하면 채점)", "(클릭/Space로 뒤집기, ←/→ 이동)"
UI_HINT_RE = re.compile(r"\s*\((?=[^()]*(?:클릭|Space|스페이스|←|→|탭하|눌러|스와이프))[^()]*\)")

# 통째로 지울 UI 요소(목차·도구막대·진도·검색·필터·플래시카드 무대 등)
UI_SELECTORS = [
    "script", "style", "noscript", "svg", "audio", "video", "iframe", "canvas", "nav", "template",
    "input", "select", "textarea", "label.sec-check", ".done-toggle", ".toolbar", ".progress", ".progress-wrap",
    ".t-search", ".filters", ".fc-meta", ".fc-stage", ".lb", "#lb", "#lightbox", ".lightbox", "#player", ".kbd-help",
    ".skip-link", "header.topbar", ".tooltip", "a.jump", ".done-mark", ".chk", ".quiz-bar", ".ss-head .muted",
]
TRANSCRIPT_HEAD_RE = re.compile(r"전사")
# Markdown으로 옮긴 뒤 지울 HTML 전용 문구: 제목 끝 화면 조작 안내, 브라우저 저장 안내, 저장소에 없는 로컬 전사 경로
UI_TEXT_SUBS = [
    (re.compile(r"^(#{1,6} .*?)\s*[—–-]\s*(?:마우스를 올려|클릭해|눌러|탭해) 보세요\s*$", re.M), r"\1"),
    (re.compile(r"[^\n.]*이 브라우저에만 저장됩니다\.[ \t]*"), ""),
    (re.compile(r"`[^`\n]*transcripts/`\s*폴더에 있습니다"), "비공개 자료로 분리했습니다"),
    (re.compile(r"[ \t]*·[ \t]*`[^`\n]*transcripts/[^`\n]+`"), ""),
]
KATEX_MACROS = {"x": r"\mathbf{x}", "X": r"\mathbf{X}", "y": r"\mathbf{y}", "w": r"\mathbf{w}", "z": r"\mathbf{z}",
                "bb": r"\boldsymbol{\beta}", "E": r"\mathbb{E}", "R": r"\mathbb{R}", "Var": r"\operatorname{Var}",
                "Cov": r"\operatorname{Cov}", "diag": r"\operatorname{diag}", "RSS": r"\operatorname{RSS}", "sign": r"\operatorname{sign}"}
MACRO_RE = re.compile(r"(?<!\\)\\(bb|Var|Cov|diag|RSS|sign|x|X|y|w|z|E|R)(?![A-Za-z])")


# ---------------------------------------------------------------------------
# KaTeX HTML(annotation 없음) → TeX 근사 복원
# ---------------------------------------------------------------------------
def _cls(node) -> list[str]:
    return node.get("class", []) if isinstance(node, Tag) else []


def _em(style: str, key: str) -> float | None:
    m = re.search(key + r"\s*:\s*(-?[\d.]+)em", style or "")
    return float(m.group(1)) if m else None


def _vlist_items(node: Tag) -> list[tuple[float, list]]:
    """node 바로 아래 구조(vlist-t > vlist-r > vlist)의 항목들: (기준선 대비 이동량, 내용 노드 목록).
    이동량 = top + pstrut 높이. 음수면 위로(윗첨자·분자·위 극한), 양수면 아래로."""
    vl = node.select_one(".vlist")
    if vl is None:
        return []
    items = []
    for ch in vl.find_all(recursive=False):
        top = _em(ch.get("style", ""), "top")
        if top is None:
            continue
        ps = ch.find(class_="pstrut", recursive=False)
        h = _em(ps.get("style", ""), "height") if ps is not None else None
        content = [c for c in ch.children if not (isinstance(c, Tag) and "pstrut" in _cls(c))]
        items.append((top + (h if h is not None else 3.0), content))
    return items


def _has(nodes: list, cls_sel: str) -> bool:
    """nodes 중 하나가 그 클래스이거나 그 클래스를 가진 하위 요소를 품고 있는가(cls_sel 예: '.frac-line')."""
    name = cls_sel.lstrip(".")
    return any(isinstance(n, Tag) and (name in _cls(n) or n.select_one(cls_sel) is not None) for n in nodes)


def _txt(nodes: list) -> str:
    return "".join(n.get_text() if isinstance(n, Tag) else str(n) for n in nodes)


def _tex(nodes: list) -> str:
    return "".join(katex_html_to_tex(n) for n in nodes).strip()


ACCENTS = {"^": r"\hat", "ˆ": r"\hat", "ˉ": r"\bar", "¯": r"\bar", "~": r"\tilde", "˜": r"\tilde",
           "˙": r"\dot", "¨": r"\ddot", "→": r"\vec", "⃗": r"\vec", "ˇ": r"\check"}
BIG_DELIMS = {"⎧": r"\{", "⎨": r"\{", "⎩": r"\{", "⎫": r"\}", "⎬": r"\}", "⎭": r"\}", "⎛": "(", "⎝": "(", "⎜": "(",
              "⎞": ")", "⎠": ")", "⎟": ")", "⎡": "[", "⎣": "[", "⎢": "[", "⎤": "]", "⎦": "]", "⎥": "]", "∣": "|", "∥": r"\|"}


def _grp(s: str) -> str:
    s = s.strip()
    return s if len(s) == 1 else "{" + s + "}"


def katex_html_to_tex(node) -> str:
    if isinstance(node, NavigableString):
        t = ZW_RE.sub("", str(node))
        t = t.replace("{", r"\{").replace("}", r"\}")
        for ch in "%#&$_":
            t = t.replace(ch, "\\" + ch)
        return t.replace("\ue020", r"\not ")
    if not isinstance(node, Tag):
        return ""
    c = _cls(node)
    if any(k in c for k in ("strut", "pstrut", "vlist-s", "frac-line", "nulldelimiter", "hide-tail", "katex-mathml")):
        return ""
    if "mspace" in c:
        w = _em(node.get("style", ""), "margin-right") or 0
        return r" \qquad " if w >= 2 else (r" \quad " if w >= 1 else " ")
    if "mfrac" in c:
        items = [(sh, w) for sh, w in _vlist_items(node) if not _has(w, ".frac-line") and _txt(w).strip()]
        has_line = node.select_one(".frac-line") is not None
        if len(items) >= 2:
            items.sort(key=lambda x: x[0])
            num, den = _tex(items[0][1]), _tex(items[-1][1])
            return (r"\frac{%s}{%s}" if has_line else r"\binom{%s}{%s}") % (num, den)
    if "msupsub" in c:
        sup = sub = ""
        for sh, w in _vlist_items(node):
            if sh < 0:
                sup = _tex(w)
            else:
                sub = _tex(w)
        return (("_" + _grp(sub)) if sub else "") + (("^" + _grp(sup)) if sup else "")
    if "op-limits" in c:
        items = _vlist_items(node)
        # 연산자 본체: ∑·∏ 같은 기호(op-symbol)나 min·max·argmin 같은 글자 연산자 — 기준선에 가장 가까운 항목
        op_item = next(((sh, w) for sh, w in items if _has(w, ".op-symbol")), None) or \
            min(items, key=lambda x: abs(x[0]), default=None)
        op = op_item[1] if op_item else None
        base = op_item[0] if op_item else 0.0
        upper = [_tex(w) for sh, w in items if w is not op and sh < base]
        lower = [_tex(w) for sh, w in items if w is not op and sh > base]
        out = _tex(op) if op is not None else ""
        if out and re.fullmatch(r"[a-zA-Z]+", out):
            out = (r"\%s" % out) if out in ("min", "max", "sup", "inf", "lim", "arg") else r"\operatorname*{%s}" % out
        if lower:
            out += "_" + _grp(lower[0])
        if upper:
            out += "^" + _grp(upper[0])
        return out + " "
    if "accent" in c:
        items = _vlist_items(node)
        body = next((w for sh, w in items if _has(w, ".accent-body")), None)
        base = [x for sh, w in items if w is not body for x in w]
        mark = _txt(body).strip() if body is not None else ""
        cmd = ACCENTS.get(mark, r"\hat")
        return cmd + "{" + _tex(base) + "}"
    if "vbox" in c and node.select_one(".rlap, .llap") is not None and node.get_text().strip() in ("\ue020", "/"):
        return r"\not "
    if "munder" in c or "mover" in c:
        items = sorted(_vlist_items(node), key=lambda x: x[0])
        is_brace = lambda w: any(isinstance(x, Tag) and ("stretchy" in _cls(x) or x.find(class_="stretchy", recursive=False) is not None) for x in w)
        if any(is_brace(w) for _, w in items):
            body = [w for _, w in items if not is_brace(w)]
            return (r"\underbrace{" if is_brace(items[-1][1]) else r"\overbrace{") + (_tex(body[0]) if body else "") + "}"
        if len(items) == 2:
            (_, top), (_, bot) = items
            return (_tex(top) + "_{" + _tex(bot) + "}") if "munder" in c else (_tex(bot) + "^{" + _tex(top) + "}")
    if "mop" in c and "op-limits" not in c and re.fullmatch(r"[A-Za-z]+", node.get_text().strip()):
        t = node.get_text().strip()
        return (r"\%s " % t) if t in ("min", "max", "log", "ln", "exp", "sup", "inf", "lim", "arg", "det") else r"\operatorname{%s} " % t
    if "sqrt" in c:
        items = _vlist_items(node)
        inner = next((w for sh, w in items if not _has(w, ".hide-tail") and _txt(w).strip()), None)
        root = node.select_one(".root")
        idx = "[" + katex_html_to_tex(root).strip() + "]" if root is not None else ""
        return r"\sqrt" + idx + "{" + (_tex(inner) if inner is not None else "") + "}"
    if "root" in c:
        return node.get_text(strip=True)
    if "mtable" in c:
        cols = []
        for col in node.find_all(class_=re.compile(r"^col-align-"), recursive=False):
            cells = sorted(_vlist_items(col), key=lambda x: x[0])
            cols.append([_tex(w) for _, w in cells])
        if cols:
            nrow = max(len(x) for x in cols)
            rows = [" & ".join(col[i] if i < len(col) else "" for col in cols) for i in range(nrow)]
            env = "aligned" if any("col-align-r" in _cls(x) for x in node.find_all(recursive=False)) else "matrix"
            return r"\begin{%s} " % env + r" \\ ".join(rows) + r" \end{%s}" % env
    if "delimsizing" in c and "mult" in c:
        chars = [ch for ch in node.get_text() if ch.strip()]
        return BIG_DELIMS.get(chars[0], chars[0]) if chars else ""
    if "stretchy" in c:
        return ""

    inner = "".join(katex_html_to_tex(ch) for ch in node.children)
    if "text" in c and node.parent is not None and "text" not in _cls(node.parent):
        t = inner.strip()
        return r"\text{" + t + "}" if t else inner
    if "mathbf" in c and inner.strip():
        return r"\mathbf{" + inner.strip() + "}"
    if "boldsymbol" in c and inner.strip():
        return r"\boldsymbol{" + inner.strip() + "}"
    if "mathbb" in c or "amsrm" in c:
        return r"\mathbb{" + inner.strip() + "}" if inner.strip() else inner
    if "mathcal" in c and inner.strip():
        return r"\mathcal{" + inner.strip() + "}"
    return inner


def _clean_tex(t: str) -> str:
    t = ZW_RE.sub("", t).replace("\u00a0", " ")
    t = re.sub(r"\(\s*\\binom\{([^{}]*)\}\{([^{}]*)\}\s*\)", r"\\binom{\1}{\2}", t)
    t = t.replace(r"∈\not ", r"\notin ")
    t = re.sub(r"[ \t]{2,}", " ", t)
    return t.strip()


# ---------------------------------------------------------------------------
# 본 변환
# ---------------------------------------------------------------------------
def _replace_math(soup: BeautifulSoup) -> tuple[list[tuple[str, bool]], dict]:
    """수식을 자리표시자(MATHXPH{n}X)로 바꾸고 (TeX, display) 목록을 돌려준다(markdownify 의 _·* 이스케이프 방지)."""
    store: list[tuple[str, bool]] = []
    st = {"katex_annot": 0, "katex_rebuilt": 0, "mathjax": 0}

    def put(tex: str, display: bool) -> str:
        store.append((_clean_tex(tex), display))
        return f"MATHXPH{len(store) - 1}X"

    for k in soup.select("span.katex-display, span.katex"):
        if k.parent is None or k.find_parent(class_=["katex", "katex-display"]) is not None:
            continue  # katex-display 안의 katex 는 바깥에서 처리
        display = "katex-display" in _cls(k)
        ann = k.find("annotation", attrs={"encoding": "application/x-tex"})
        if ann is not None:
            tex = MACRO_RE.sub(lambda m: KATEX_MACROS[m.group(1)], ann.get_text())
            st["katex_annot"] += 1
        else:
            h = k.select_one(".katex-html")
            tex = katex_html_to_tex(h if h is not None else k)
            st["katex_rebuilt"] += 1
        k.replace_with(NavigableString(put(tex, display)))

    pat = re.compile(r"\\\((.+?)\\\)|\\\[(.+?)\\\]", re.S)
    for s in list(soup.find_all(string=pat)):
        if s.find_parent(["pre", "code", "script", "style", "textarea"]) is not None:
            continue

        def rep(m):
            st["mathjax"] += 1
            return put(m.group(1) if m.group(1) is not None else m.group(2), m.group(2) is not None)

        s.replace_with(NavigableString(pat.sub(rep, str(s))))
    return store, st


def _restore_math(md: str, store: list[tuple[str, bool]]) -> str:
    out = []
    for line in md.split("\n"):
        in_table = line.lstrip().startswith("|")

        def rep(m):
            tex, display = store[int(m.group(1))]
            if in_table:  # 표 칸 구분자와 겹치지 않게
                tex = tex.replace(r"\|", r"\Vert ").replace("|", r"\vert ")
                return f"${tex}$"
            return f"\n\n$$\n{tex}\n$$\n\n" if display else f"${tex}$"

        out.append(PH_RE.sub(rep, line))
    return "\n".join(out)


def _new(soup: BeautifulSoup, name: str, text: str | None = None, bold: bool = False) -> Tag:
    t = soup.new_tag(name)
    if text is not None:
        if bold:
            b = soup.new_tag("strong")
            b.string = text
            t.append(b)
        else:
            t.string = text
    return t


def _text(el) -> str:
    return re.sub(r"\s+", " ", el.get_text(" ", strip=True)).strip() if el is not None else ""


def _expand_widgets(soup: BeautifulSoup) -> dict:
    st = {"mcq": 0, "flashcards": 0, "details": 0}
    # 객관식: <div class="mcq" data-answer="2"> (1부터) · <div class="q" data-answer="1"> + .opts .opt (0부터, A~D)
    for q in soup.select("[data-answer]"):
        ans = (q.get("data-answer") or "").strip()
        if not ans.isdigit():
            continue
        opts = q.select(".opts .opt")
        expl = q.select_one(".explain, .exp")
        if opts:
            idx = int(ans)
            letters = []
            for i, o in enumerate(opts):
                lt = o.select_one(".letter")
                letter = _text(lt) or chr(65 + i)
                if lt is not None:
                    lt.decompose()
                letters.append(letter)
                p = _new(soup, "p", f"{letter}. ")
                for ch in list(o.children):
                    p.append(ch.extract())
                o.replace_with(p)
            label = letters[idx] if idx < len(letters) else ans
        else:
            lis = q.select("ol > li")
            idx = int(ans) - 1
            label = f"{ans}번" + (f" ({_text(lis[idx])})" if 0 <= idx < len(lis) else "")
            stem = q.select_one(".stem")
            first = stem.find(string=True) if stem is not None else None
            if first is not None and re.match(r"\s*\d+\.", first):
                first.replace_with(NavigableString(re.sub(r"^(\s*)(\d+)\.", r"\1Q\2.", str(first), count=1)))
        mark = _new(soup, "p", f"정답: {label}", bold=True)
        if expl is not None:
            expl.insert(0, NavigableString("해설: "))
            expl.insert_before(mark)
        else:
            q.append(mark)
        st["mcq"] += 1
    # 플래시카드: .fc > .q + .a (앞·뒤) · #fc-deck > div > .f + .b
    for card in soup.select(".fc"):
        front, back = card.select_one(":scope > .q"), card.select_one(":scope > .a")
        if front is None or back is None:
            continue
        p = _new(soup, "p")
        b = soup.new_tag("strong")
        for ch in list(front.children):
            b.append(ch.extract())
        p.append(b)
        p.append(NavigableString(" — "))
        for ch in list(back.children):
            p.append(ch.extract())
        card.replace_with(p)
        st["flashcards"] += 1
    for card in soup.select("#fc-deck > div"):
        front, back = card.select_one(".f"), card.select_one(".b")
        if front is None or back is None:
            continue
        p = _new(soup, "p")
        b = soup.new_tag("strong")
        for ch in list(front.children):
            b.append(ch.extract())
        p.append(b)
        p.append(NavigableString(" — "))
        for ch in list(back.children):
            p.append(ch.extract())
        card.replace_with(p)
        st["flashcards"] += 1
    if soup.select_one("#fc-deck") is not None:
        soup.select_one("#fc-deck").attrs.pop("hidden", None)
    # 접힌 정답·해설: <details><summary>…</summary>…</details> → 굵은 제목 + 펼친 본문
    for d in soup.find_all("details"):
        sm = d.find("summary")
        label = _text(sm)
        if sm is not None:
            sm.replace_with(_new(soup, "p", "▸ " + label if label else "▸", bold=True))
        d.name = "div"
        st["details"] += 1
    return st


def _strip_ui(soup: BeautifulSoup):
    for el in soup.find_all(["sup", "sub"]):
        t = _text(el)
        el.replace_with(NavigableString(("^" if el.name == "sup" else "_") + (t if len(t) == 1 else "{" + t + "}")))
    for cell in soup.find_all(["td", "th"]):
        for s in list(cell.find_all(string=re.compile(r"\|"))):
            if not PH_RE.search(str(s)):
                s.replace_with(NavigableString(str(s).replace("|", "\\|")))
    for sel in UI_SELECTORS:
        for el in soup.select(sel):
            el.decompose()
    # 녹음 시각 버튼(🎧 녹음1 0:00 / 0:30)은 [녹음1 0:00] 글자로, 나머지 버튼은 제거
    for b in soup.find_all("button"):
        t = _text(b).replace("🎧", "").strip()
        if ("ts" in _cls(b) or b.has_attr("data-t")) and re.search(r"\d+:\d{2}", t) and "play" not in _cls(b):
            b.replace_with(NavigableString(f"[{t}]"))
        else:
            b.decompose()
    # 제목 옆 배지: 슬라이드 범위·예습 표시는 괄호로
    for h in soup.find_all(re.compile(r"^h[1-6]$")):
        for sp in h.select(".slide-ref, .chip"):
            t = _text(sp)
            sp.replace_with(NavigableString(f" ({t})" if t else ""))
    # 슬라이드 묶음(article)에서 그림이 제목보다 앞에 있으면 제목 뒤로 옮긴다(그림 설명이 다음 절에 붙지 않게)
    for art in soup.find_all("article"):
        h = art.find(re.compile(r"^h[1-4]$"))
        if h is None:
            continue
        for media in art.find_all(["figure", "div"], class_=re.compile(r"^(media|slideimg)$"), recursive=True):
            if media.find_parent("article") is art and h in media.find_all_next():
                h.insert_after(media.extract())
    # 그림: figcaption 이 있으면 그것만, 없으면 alt 를 짧은 표시로
    for fig in soup.find_all("figure"):
        cap = fig.find("figcaption")
        for img in fig.find_all("img"):
            img.decompose()
        if cap is not None:
            t = _text(cap)
            cap.replace_with(_new(soup, "p", f"[그림: {t}]") if t else "")
        fig.name = "div"
    for img in soup.find_all("img"):
        alt = (img.get("alt") or "").strip()
        img.replace_with(NavigableString(f" [그림: {alt}] " if alt else ""))
    # 링크: 외부 http(s)만 남기고 글자만
    for a in soup.find_all("a"):
        href = a.get("href", "")
        if href.startswith(("http://", "https://")) and a.get_text(strip=True):
            continue
        a.unwrap()
    # 상자 제목·출처 표시는 굵게(출처 구분: Claude 해설 / 내 노트 / 교수님 말씀 …)
    for el in soup.select(".box-title, .ttl, .co > .tag, .callout > .tag"):
        el.name = "p"
        t = _text(el)
        el.clear()
        el.append(_new(soup, "strong", t))
    for el in soup.select("span.src"):
        t = _text(el)
        if not t:
            el.decompose()
        elif el.find_parent(re.compile(r"^h[1-6]$")) is not None:
            el.replace_with(NavigableString(f"[{t}] "))
        else:
            el.insert_after(NavigableString(" "))
            el.replace_with(_new(soup, "strong", f"[{t}]"))
    # 슬라이드 번호(11/11: <span class="snum">8</span><span>제목</span>) → "8. 제목"
    for el in soup.select(".snum"):
        el.replace_with(NavigableString(f"{_text(el)}. "))
    # 나란히 붙은 배지(span)들은 ' · '로 구분
    for box in soup.select(".qhead, div.meta, .chips, .hero .meta"):
        kids = [k for k in box.find_all(recursive=False) if isinstance(k, Tag)]
        for k in kids[1:]:
            k.insert_before(NavigableString(" · "))
    # markdownify 가 인라인으로 다루는 구획 태그를 블록(div)으로
    for el in soup.find_all(["header", "footer", "main", "aside", "summary", "hgroup", "figcaption"]):
        el.name = "div"


def _detach_transcripts(soup: BeautifulSoup) -> list[tuple[str, Tag]]:
    """녹음 전사 블록을 문서에서 떼어 (맥락 제목, 노드) 목록으로 돌려준다."""
    out: list[tuple[str, Tag]] = []

    def context(el) -> str:
        h = el.find_previous(re.compile(r"^h[1-4]$"))
        return _text(h) if h is not None else ""

    # ① 슬라이드별 녹음 클립(11/11: section.blk-rec)
    for el in soup.select("section.blk-rec, div.blk-rec"):
        out.append((context(el), el.extract()))
    # ④ 평평한 문서(11/25)의 '…전사' 부록 제목부터 같은/상위 단계 제목 전까지
    for h in soup.find_all(re.compile(r"^h[1-3]$")):
        if h.parent is None or not re.search(r"녹음.*전사|전사.*부록|부록.*전사", _text(h)):
            continue
        level = int(h.name[1])
        run = [h]
        sib = h.next_sibling
        while sib is not None:
            if isinstance(sib, Tag) and re.match(r"^h[1-6]$", sib.name or "") and int(sib.name[1]) <= level:
                break
            run.append(sib)
            sib = sib.next_sibling
        if len(" ".join(x.get_text() if isinstance(x, Tag) else str(x) for x in run)) < 1500:
            continue
        wrap = soup.new_tag("div")
        title = _text(h)
        h.insert_before(_new(soup, "p", f"(녹음 전사 부록 「{title}」은 비공개 자료로 분리했습니다.)"))
        for x in run:
            wrap.append(x.extract())
        out.append((title, wrap))
    # ③ 전사 부록 구획: 제목에 '전사'가 든 section/article 컨테이너(11/11 #transcript)
    for sec in soup.find_all(["section", "article"]):
        if sec.parent is None:
            continue
        h = sec.find(re.compile(r"^h[1-3]$"))
        if h is not None and TRANSCRIPT_HEAD_RE.search(_text(h)) and len(sec.get_text()) > 1500:
            out.append((_text(h), sec.extract()))
    # ② '전사 펼치기' 접힘 상자(11/25)
    for d in soup.find_all("details"):
        sm = d.find("summary")
        if sm is not None and TRANSCRIPT_HEAD_RE.search(_text(sm)):
            out.append((context(d), d.extract()))
    return out


def _to_md(node) -> str:
    from markdownify import markdownify

    md = markdownify(str(node), heading_style="ATX", bullets="-", escape_underscores=False)
    md = ZW_RE.sub("", md).replace("\u00a0", " ")
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


def _shift_headings(md: str) -> str:
    """h1 → ##, h2 → ###, h3 → ####, h4 → ##### (코드 블록 안은 그대로)."""
    out, in_code = [], False
    for ln in md.splitlines():
        if ln.lstrip().startswith("```"):
            in_code = not in_code
        elif not in_code:
            m = re.match(r"^(#{1,6})\s+(.*)$", ln)
            if m:
                t = UI_HINT_RE.sub("", m.group(2)).strip()
                ln = "#" * min(len(m.group(1)) + 1, 6) + " " + t
        out.append(ln)
    return "\n".join(out)


def html_guide_to_md(path: Path) -> tuple[str, str, dict]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    raw = B64_RE.sub("", raw)
    soup = BeautifulSoup(raw, "html.parser")
    title = _text(soup.title) if soup.title else path.stem
    store, mst = _replace_math(soup)
    wst = _expand_widgets_transcript_safe(soup)
    tr_nodes = _detach_transcripts(soup)
    _strip_ui(soup)
    body = soup.body or soup
    md = _shift_headings(_restore_math(_to_md(body), store))
    for pat, rep in UI_TEXT_SUBS:
        md = pat.sub(rep, md)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"

    tr_md = ""
    if tr_nodes:
        chunks = []
        for ctx, node in tr_nodes:
            tmp = BeautifulSoup("<div></div>", "html.parser")
            tmp.div.append(node)
            _strip_ui(tmp)
            text = _shift_headings(_restore_math(_to_md(tmp.div), store))
            chunks.append((f"## {ctx}\n\n" if ctx else "") + text)
        tr_md = "\n\n".join(chunks)
        tr_md = re.sub(r"\n{3,}", "\n\n", tr_md).strip() + "\n"
    stats = dict(method="html-guide", title=title, transcript_blocks=len(tr_nodes),
                 body_chars=len(md), transcript_chars=len(tr_md), **mst, **wst)
    return md, tr_md, stats


def _expand_widgets_transcript_safe(soup: BeautifulSoup) -> dict:
    """전사 접힘 상자(details)는 전사 분리 단계가 알아보도록 그대로 두고 나머지 위젯만 펼친다."""
    for d in soup.find_all("details"):
        sm = d.find("summary")
        if sm is not None and _text(sm) in ("목차", "차례", "Contents", "TOC"):
            d.decompose()
    keep = []
    for d in soup.find_all("details"):
        sm = d.find("summary")
        if sm is not None and TRANSCRIPT_HEAD_RE.search(_text(sm)):
            d.name = "x-transcript-details"
            keep.append(d)
    st = _expand_widgets(soup)
    for d in keep:
        d.name = "details"
    return st


if __name__ == "__main__":
    import sys

    for p in sys.argv[1:]:
        b, t, s = html_guide_to_md(Path(p))
        print(p, s)
