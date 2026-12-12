#!/usr/bin/env python3
"""
예상 시험 질문 평가 세트로 답안을 기계 채점하고, 허브(llms.txt)와 허브가 링크한 보조 절 색인(llms-midterm.txt,
1~8차시)만으로 각 문항의 근거 파트를 찾아갈 수 있는지 점검한다. 평가 세트는 두 개:
  final   — tools/eval/eval_set_final.json (2026-12-16 기말, 9~13차시, 문항 번호 F1…) ← 기본값
  midterm — tools/eval/eval_set.json       (2026-10-28 중간고사, 1~8차시, 문항 번호 Q1…)

    python3 tools/eval_grade.py --template answers.md   # 답안 틀 생성(문항마다 '## F1' 절, --set midterm 이면 '## Q1')
    python3 tools/eval_grade.py answers.md              # 채점(답안의 문항 번호 F/Q로 세트를 고름): 키워드 커버리지·출처 인용·점수 표
    python3 tools/eval_grade.py --routing               # 두 세트 모두 허브 라우팅 점검(라우팅 용어·근거 URL이 허브·보조 절 색인에 있는가)
    python3 tools/eval_grade.py --judge F7              # ChatGPT에 보낼 채점 프롬프트 출력(Q7이면 중간고사 세트)
    python3 tools/eval_grade.py --list [--set midterm]  # 문항 목록

답안 파일 형식: '## F1', '## F2' … 제목 아래에 답을 붙여 넣는다(JSON {"F1": "..."} 도 가능).
키워드 채점은 핵심 용어의 포함 여부만 보는 거친 척도이므로, 사람이 채점표(docs/compiled/final_rubric.md,
중간고사는 rubric.md)의 10점 기준으로 다시 본다.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVAL_SET = ROOT / "tools" / "eval" / "eval_set.json"              # 중간고사(Q1…)
EVAL_SET_FINAL = ROOT / "tools" / "eval" / "eval_set_final.json"  # 기말(F1…)
SETS = {"midterm": EVAL_SET, "final": EVAL_SET_FINAL}
HUB = ROOT / "llms.txt"
RAW_BASE = "https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/"
# 허브에서 한 번 더 열어 파트를 고르는 보조 절 색인(convert_sources.SPLIT_INDEX). 키워드 색인 llms-topics.txt는 넣지 않는다.
SUB_INDEXES = ("llms-midterm.txt",)
RUBRIC_URL = "https://raw.githubusercontent.com/dkdlqoddi/study-arrangement/main/docs/compiled/rubric.md"  # 세트에 "rubric" 이 없을 때
JUDGE_AREAS = "정확성 4 · 근거/유도 3 · 수업 맥락 2 · 구조 1"  # 세트에 "judge_areas" 가 없을 때(중간고사 채점표 1절)

# 답안·키워드 양쪽에 같은 정규화를 적용해 기호 표기 차이(−/-, ∣/|, 전각 공백 등)를 흡수한다
# 중괄호·밑줄은 표기일 뿐이라 양쪽에서 지운다(max{0 = \max\{0, y_i = yᵢ = yi).
_NORMALIZE = str.maketrans({"−": "-", "–": "-", "—": "-", "∣": "|", "　": " ", "‖": "||", "ᵀ": "T", "ʼ": "'", "’": "'",
                            "{": None, "}": None, "_": None})
# 유니코드 위·아래첨자는 LaTeX 쪽 표기로 맞춘다: σ² = σ^2, 10⁻⁸ = 10^-8, r₁ₖ = r_{1k} = r1k
_SUP = str.maketrans(dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")))
_SUB = str.maketrans(dict(zip("₀₁₂₃₄₅₆₇₈₉ₐₑₒₓₕₖₗₘₙₚₛₜᵢⱼᵣᵤᵥ", "0123456789aeoxhklmnpstijruv")))
_SUP_RUN = re.compile("[⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+")
_SUB_RUN = re.compile("[₀-₉ₐₑₒₓₕ-ₜᵢⱼᵣᵤᵥ]+")


def load_eval_set(path: Path = EVAL_SET) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


# ChatGPT 답은 수식을 LaTeX로 쓰는 일이 많다(\sqrt{p}, n \times n, \alpha^\top\alpha = 1, p^* = d^*).
# 키워드는 유니코드 표기라서, 답과 키워드를 같은 규칙으로 유니코드 쪽으로 맞춘 뒤 비교한다.
_GREEK = {"alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε", "varepsilon": "ε", "zeta": "ζ",
          "eta": "η", "theta": "θ", "kappa": "κ", "lambda": "λ", "mu": "μ", "nu": "ν", "xi": "ξ", "pi": "π", "rho": "ρ",
          "sigma": "σ", "tau": "τ", "phi": "φ", "varphi": "φ", "chi": "χ", "psi": "ψ", "omega": "ω",
          "Gamma": "Γ", "Delta": "Δ", "Theta": "Θ", "Lambda": "Λ", "Sigma": "Σ", "Phi": "Φ", "Omega": "Ω"}
# \frac를 풀기 전에: 줄바꿈·간격 명령은 공백, 이스케이프 문자(\{ \% \_)는 문자 그대로, 크기 조절(\left)은 지움
_LATEX_PRE = [
    (re.compile(r"\\\\"), " "),
    (re.compile(r"\\[,;:! ]|\\q?quad(?![a-zA-Z])"), " "),
    (re.compile(r"\\([{}%&#_$])"), r"\1"),
    (re.compile(r"\\(?:left|right|[Bb]igg?[lr]?)(?![a-zA-Z])"), ""),
]
_FRAC = re.compile(r"\\[dtc]?frac(?![a-zA-Z])")


def _brace_arg(s: str, i: int) -> tuple[str | None, int]:
    """s[i:]의 인자 하나를 읽는다: {…}(중첩 허용)이면 안쪽, 아니면 명령 하나나 글자 하나. 짝이 안 맞으면 None."""
    while i < len(s) and s[i] == " ":
        i += 1
    if i >= len(s):
        return None, i
    if s[i] != "{":
        m = re.match(r"\\[a-zA-Z]+", s[i:])
        return (m.group(0), i + m.end()) if m else (s[i], i + 1)
    depth = 0
    for j in range(i, len(s)):
        depth += {"{": 1, "}": -1}.get(s[j], 0)
        if depth == 0:
            return s[i + 1:j], j + 1
    return None, i


def _frac_part(x: str) -> str:
    x = x.strip()
    if re.search(r"[+\-−]", x[1:]) and not (x.startswith("(") and x.endswith(")")):
        return f"({x})"
    return x


def _defrac(text: str) -> str:
    """\frac{a}{b} → a/b (분자·분모에 +, − 가 있으면 괄호: \frac{q}{1-q} → q/(1-q))."""
    out, i = [], 0
    while (m := _FRAC.search(text, i)):
        num, j = _brace_arg(text, m.end())
        den, k = _brace_arg(text, j) if num is not None else (None, j)
        if num is None or den is None:
            out.append(text[i:m.end()])
            i = m.end()
            continue
        out.append(text[i:m.start()] + f"{_frac_part(_defrac(num))}/{_frac_part(_defrac(den))}")
        i = k
    return "".join(out) + text[i:]


_LATEX_SUBS = [
    (re.compile(r"\\sqrt\s*\{([^{}]*)\}"), r"√\1"),
    (re.compile(r"\\sqrt\s*([A-Za-z0-9])"), r"√\1"),
    (re.compile(r"\^\s*\{\s*(?:\\top|T|\\intercal)\s*\}|\^\s*(?:\\top|\\intercal)(?![a-zA-Z])|\^T"), "ᵀ"),
    (re.compile(r"\^\s*\{\s*\*\s*\}|\^\s*\*"), "*"),
    (re.compile(r"\\times(?![a-zA-Z])"), "×"), (re.compile(r"\\cdot(?![a-zA-Z])"), "·"),
    (re.compile(r"\\(?:leq?|leqslant)(?![a-zA-Z])"), "≤"), (re.compile(r"\\(?:geq?|geqslant)(?![a-zA-Z])"), "≥"),
    (re.compile(r"\\neq?(?![a-zA-Z])|\\not\s*="), "≠"), (re.compile(r"\\(?:approx|simeq)(?![a-zA-Z])"), "≈"),
    (re.compile(r"\\(?:[lr]?Vert)(?![a-zA-Z])|\\\|"), "‖"), (re.compile(r"\\[lr]?vert(?![a-zA-Z])|\\mid(?![a-zA-Z])"), "|"),
    (re.compile(r"\\int(?![a-zA-Z])"), "∫"), (re.compile(r"\\[lc]?dots[cbo]?(?![a-zA-Z])"), "…"),
    (re.compile(r"\\sum(?![a-zA-Z])"), "Σ"), (re.compile(r"\\prod(?![a-zA-Z])"), "Π"), (re.compile(r"\\infty(?![a-zA-Z])"), "∞"),
    (re.compile(r"\\(?:to|rightarrow)(?![a-zA-Z])"), "→"), (re.compile(r"\\(?:partial)(?![a-zA-Z])"), "∂"),
    (re.compile(r"\\(" + "|".join(sorted(_GREEK, key=len, reverse=True)) + r")(?![a-zA-Z])"), lambda m: _GREEK[m.group(1)]),
    # 표기만 바꾸는 명령은 지우고(\hat{β} → β), 나머지 명령은 이름만 남긴다(\log → log, \max → max)
    (re.compile(r"\\(?:hat|bar|tilde|widehat|widetilde|vec|mathbf|mathrm|mathit|mathcal|boldsymbol|mathbb|mathsf|mathfrak|text|textbf|textrm|textit|mbox|operatorname|displaystyle)\*?(?![a-zA-Z])"), ""),
    (re.compile(r"\\([a-zA-Z]+)"), r"\1"),
    (re.compile(r"[{}$]"), ""),
]


def _delatex(text: str) -> str:
    if "\\" not in text and "^" not in text and "$" not in text:
        return text
    for pat, rep in _LATEX_PRE:
        text = pat.sub(rep, text)
    text = _defrac(text)
    for pat, rep in _LATEX_SUBS:
        text = pat.sub(rep, text)
    return text


def normalize(text: str) -> str:
    t = _delatex(text)
    t = _SUP_RUN.sub(lambda m: "^" + m.group().translate(_SUP), t)
    t = _SUB_RUN.sub(lambda m: m.group().translate(_SUB), t)
    t = t.translate(_NORMALIZE).lower()
    t = re.sub(r"\s+", " ", t)
    return t


def _contains(text_norm: str, text_nospace: str, term: str) -> bool:
    k = normalize(term)
    if not k:
        return False
    return k in text_norm or k.replace(" ", "") in text_nospace


def keyword_hit(answer: str, group: str) -> bool:
    """'a|b|c' 동의어 그룹 중 하나라도 답안에 있으면 충족."""
    text_norm = normalize(answer)
    text_nospace = text_norm.replace(" ", "")
    return any(_contains(text_norm, text_nospace, alt) for alt in group.split("|") if alt.strip())


def citation_hit(answer: str, item: dict) -> bool:
    """근거 차시('8차시')나 절 번호('§2.12', '2.12절')가 답안에 있으면 출처 인용으로 본다."""
    text = normalize(answer)
    for sec in item.get("source_sections", []):
        m = re.match(r"(\d{1,2})차시(?:\s*§\s*([\d.\-]+))?", sec)
        if not m:
            continue
        week, num = m.group(1), m.group(2)
        if re.search(rf"(?<!\d){week}\s*차시", text) or re.search(rf"week\s*0?{week}(?!\d)", text):
            return True
        if num and (re.search(rf"§\s*{re.escape(num)}(?!\d)", text) or re.search(rf"(?<![\d.]){re.escape(num)}\s*절", text)):
            return True
    return False


def grade_item(item: dict, answer: str) -> dict:
    groups = item["keywords"]
    hits = [g for g in groups if keyword_hit(answer, g)]
    misses = [g for g in groups if g not in hits]
    coverage = len(hits) / len(groups) if groups else 0.0
    cite = 1.0 if hits and citation_hit(answer, item) else 0.0  # 내용이 하나도 없으면 인용만으로는 점수를 주지 않는다
    score = item["points"] * (0.75 * coverage + 0.25 * cite)
    return dict(id=item["id"], coverage=coverage, hits=len(hits), total=len(groups), cite=bool(cite),
                score=round(score, 2), points=item["points"], misses=misses)


TEMPLATE_QUESTION, TEMPLATE_PLACEHOLDER = "문제: ", "(여기에 답안)"  # write_template 이 쓰는 줄


def parse_answers(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return {k.strip().upper(): str(v) for k, v in json.loads(text).items()}
    questions = {f"{TEMPLATE_QUESTION}{it['question']}" for p in (EVAL_SET, EVAL_SET_FINAL) if p.exists()
                 for it in load_eval_set(p)["items"]}
    answers: dict[str, str] = {}
    cur = None
    buf: list[str] = []
    for ln in text.splitlines():
        m = re.match(r"^##\s+([QF]\d+)\b", ln.strip(), re.I)
        if m:
            if cur:
                answers[cur] = "\n".join(buf).strip()
            cur, buf = m.group(1).upper(), []
        elif cur and not (ln.strip() in questions or ln.strip() == TEMPLATE_PLACEHOLDER):
            buf.append(ln)  # --template 이 넣은 문제 줄·자리표시는 답이 아니다(문제의 키워드로 점수가 부풀지 않게)
    if cur:
        answers[cur] = "\n".join(buf).strip()
    return answers


def write_template(path: Path, data: dict) -> None:
    lines = ["# 답안 (ChatGPT 답 또는 내 답을 각 문항 아래에 붙여 넣기)", "",
             "> 채점: `python3 tools/eval_grade.py " + path.name + "` · 기준: " + data.get("rubric", "docs/compiled/rubric.md"), ""]
    for it in data["items"]:
        lines += [f"## {it['id']} — {it['topic']} ({it['grade']}급 · {it['points']}점)", "",
                  f"{TEMPLATE_QUESTION}{it['question']}", "", TEMPLATE_PLACEHOLDER, ""]
    path.write_text("\n".join(lines), encoding="utf-8")


def hub_bundle_text() -> str:
    """허브 + 허브가 raw URL로 링크한 보조 절 색인. 링크되지 않은 보조 색인은 ChatGPT가 찾을 수 없으므로 넣지 않는다."""
    text = HUB.read_text(encoding="utf-8")
    for name in SUB_INDEXES:
        sub = ROOT / name
        if RAW_BASE + name in text and sub.exists():
            text += "\n\n" + sub.read_text(encoding="utf-8")
    return text


def routing_check(data: dict, hub_text: str) -> list[dict]:
    hub_norm = normalize(hub_text)
    hub_nospace = hub_norm.replace(" ", "")
    base = data["raw_base"]
    results = []
    for it in data["items"]:
        missing_terms = [t for t in it.get("route_terms", []) if not _contains(hub_norm, hub_nospace, t)]
        missing_urls = [s for s in it["sources"] if (base + s) not in hub_text]
        results.append(dict(id=it["id"], ok=not missing_terms and not missing_urls,
                            missing_terms=missing_terms, missing_urls=missing_urls))
    return results


def judge_prompt(item: dict, data: dict) -> str:
    points = "\n".join(f"- {g.split('|')[0]}" for g in item["keywords"])
    return (
        f"채점: 다음은 「보건학을 위한 기계학습」 시험 답안이다. 채점표({data.get('judge_areas', JUDGE_AREAS)} = 10점, 감점 항목 포함)로 채점해 줘. "
        f"반드시 허브 {data['hub']} 에서 근거 절({', '.join(item.get('source_sections', []))})을 열어 대조하고, "
        "(1) 항목별 점수와 근거 (2) 빠진 핵심 포인트 (3) 틀린 문장과 교정문 (4) 대조한 출처를 써 줘. 자료에 없는 보충은 [일반]으로 표시해. "
        f"채점표 원문: {data['raw_base'] + data['rubric'] if data.get('rubric') else RUBRIC_URL}\n"
        f"[문제] {item['question']}\n"
        f"[반드시 들어가야 할 포인트]\n{points}\n"
        "[내 답안]\n(여기에 붙여 넣기)\n"
    )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("answers", nargs="?", help="답안 파일(.md 또는 .json)")
    ap.add_argument("--template", metavar="PATH", help="답안 틀을 이 경로에 생성")
    ap.add_argument("--routing", action="store_true", help="허브 라우팅 점검")
    ap.add_argument("--judge", metavar="QID", help="해당 문항의 ChatGPT 채점 프롬프트 출력")
    ap.add_argument("--list", action="store_true", help="문항 목록 출력")
    ap.add_argument("--set", choices=sorted(SETS), help="평가 세트(기본: 답안·문항 번호로 자동, 없으면 final)")
    ap.add_argument("--eval-set", metavar="PATH", help="평가 세트 JSON 경로를 직접 지정")
    args = ap.parse_args()

    def pick(prefix: str | None = None) -> Path:
        if args.eval_set:
            return Path(args.eval_set)
        if args.set:
            return SETS[args.set]
        if prefix == "Q" or not EVAL_SET_FINAL.exists():
            return EVAL_SET
        return EVAL_SET_FINAL

    if args.routing:
        if not HUB.exists():
            print("llms.txt 가 없습니다. python3 tools/convert_sources.py --index-only 로 먼저 생성하세요.")
            return 1
        paths = [pick()] if (args.set or args.eval_set) else [p for p in (EVAL_SET_FINAL, EVAL_SET) if p.exists()]
        rc = 0
        for path in paths:
            res = routing_check(load_eval_set(path), hub_bundle_text())
            bad = [r for r in res if not r["ok"]]
            print(f"허브 라우팅 점검 [{path.name}] (허브 + 보조 절 색인 {', '.join(SUB_INDEXES)}): {len(res)}문항 중 통과 {len(res) - len(bad)}개, 실패 {len(bad)}개")
            for r in bad:
                print(f"  {r['id']}: 색인에 없는 라우팅 용어 {r['missing_terms']} · 없는 URL {r['missing_urls']}")
            rc |= bool(bad)
        return rc

    answers = parse_answers(Path(args.answers)) if args.answers and not (args.template or args.list or args.judge) else {}
    prefixes = {k[:1] for k in answers}
    if len(prefixes) > 1:
        print("답안 파일에 중간고사(Q)와 기말(F) 문항이 섞여 있습니다. 세트별로 파일을 나누세요.")
        return 1
    prefix = (args.judge or next(iter(answers), "F"))[:1].upper()
    data = load_eval_set(pick(prefix))
    items = {it["id"]: it for it in data["items"]}

    if args.list:
        for it in data["items"]:
            print(f"{it['id']:>4} {it['grade']} {it['points']}점  {it['topic']}  ← {', '.join(it['source_sections'])}")
        return 0

    if args.template:
        write_template(Path(args.template), data)
        print(f"답안 틀 생성: {args.template} ({len(data['items'])}문항)")
        return 0

    if args.judge:
        it = items.get(args.judge.upper())
        if not it:
            print("없는 문항:", args.judge, "— --list 로 확인")
            return 1
        print(judge_prompt(it, data))
        return 0

    if not args.answers:
        ap.print_help()
        return 1

    rows = []
    for it in data["items"]:
        ans = answers.get(it["id"], "")
        rows.append(grade_item(it, ans) if ans.strip() else dict(id=it["id"], coverage=0.0, hits=0, total=len(it["keywords"]),
                                                                  cite=False, score=0.0, points=it["points"], misses=["(답안 없음)"]))
    got = sum(r["score"] for r in rows)
    tot = sum(r["points"] for r in rows)
    print(f"{'문항':<5}{'키워드':>8}  {'출처':<4}{'점수':>9}  빠진 키워드(동의어 그룹의 첫 항목)")
    for r in rows:
        miss = ", ".join(m.split("|")[0] for m in r["misses"][:4])
        print(f"{r['id']:<5}{r['hits']:>3}/{r['total']:<4}  {'O' if r['cite'] else '-':<4}{r['score']:>5.2f}/{r['points']:<3}  {miss}")
    print(f"\n총점 {got:.2f}/{tot} = {100 * got / tot:.1f}점 (100점 환산) · 답안이 있는 문항 {sum(1 for r in rows if r['misses'] != ['(답안 없음)'])}/{len(rows)}")
    print(f"키워드 점수가 배점의 70% 이상인 문항도 {data.get('rubric', 'docs/compiled/rubric.md')} 1절 기준으로 사람이 다시 봅니다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
