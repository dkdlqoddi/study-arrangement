"""
시험 대비 문서(예상 질문·프롬프트 북·채점표)와 평가 세트·채점 도구의 일관성 테스트.
실행: tools/run_tests.sh  (또는 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest tools/tests -q)

빌드 산출물(docs/compiled/*, llms.txt, docs/manifest.json)이 있어야 하는 테스트는 산출물이 없으면 건너뛴다.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))

import convert_sources as cs  # noqa: E402
import eval_grade as eg  # noqa: E402

ROOT = cs.ROOT
CONTENT = ROOT / "tools" / "content"
HUB = ROOT / "llms.txt"
MANIFEST = ROOT / "docs" / "manifest.json"
INTERVIEW = CONTENT / "final_interview.md"

# 시험별 문서 세트: 중간고사(2026-10-28, Q1…)와 기말(2026-12-16, F1…). 같은 틀을 같은 테스트로 검사한다.
EXAMS = {
    "midterm": dict(pred=CONTENT / "exam_predictions.md", prompts=CONTENT / "prompt_book.md", rubric=CONTENT / "rubric.md",
                    prefix="Q", n=42, eval=eg.EVAL_SET, p0_terms=("표준화", "재적합", "격자"), extra_lines=()),
    "final": dict(pred=CONTENT / "final_predictions.md", prompts=CONTENT / "final_prompt_book.md", rubric=CONTENT / "final_rubric.md",
                  prefix="F", n=45, eval=eg.EVAL_SET_FINAL, p0_terms=("목적함수", "격자", "표준화", "면접관"),
                  extra_lines=("- 면담 꼬리 질문:",)),
}
FINAL_DOCS = ["final_predictions.md", "final_interview.md", "final_prompt_book.md", "final_rubric.md"]
MIDTERM_DOCS = ["exam_predictions.md", "prompt_book.md", "rubric.md"]
# 하위 호환(다른 테스트·도구가 쓰던 이름)
PRED, PROMPTS, RUBRIC = (EXAMS["midterm"][k] for k in ("pred", "prompts", "rubric"))

Q_RE = re.compile(r"^\*\*([QF])(\d+) \[([ABC])·([^\]]+)\] (.+)\*\*$")
REF_RE = re.compile(r"(\d{1,2})차시|§\s*(\d+(?:[.\-]\d+)*)|「([^」]+)」")


def _read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def _questions(text: str) -> list[dict]:
    """예상 질문 문서를 Q/F 블록 단위로 나눈다: {prefix, n, grade, type, stem, body}."""
    out, cur = [], None
    for ln in text.splitlines():
        m = Q_RE.match(ln.strip())
        if m:
            cur = dict(prefix=m.group(1), n=int(m.group(2)), grade=m.group(3), type=m.group(4), stem=m.group(5), body=[])
            out.append(cur)
        elif cur is not None:
            if ln.startswith("## "):
                cur = None
            else:
                cur["body"].append(ln)
    return out


def _section_refs(line: str) -> list[tuple[int, str, str]]:
    """'8차시 §2.12(…), 7차시 §2.11–2.13, §2.5, 10차시 「평활 스플라인」' →
    [(8,'§','2.12'), (7,'§','2.11'), (7,'§','2.5'), (10,'「','평활 스플라인')] — 차시가 생략되면 직전 차시를 따른다."""
    refs, week = [], None
    for tok in REF_RE.finditer(line):
        if tok.group(1):
            week = int(tok.group(1))
        elif week is not None:
            refs.append((week, "§", tok.group(2)) if tok.group(2) else (week, "「", tok.group(3)))
    return refs


def _summary_headings(week: int) -> list[str]:
    wdir = next(iter(sorted((ROOT / "docs").glob(f"week{week:02d}_*"))), None)
    if wdir is None:
        return []
    return [ln for part in sorted(wdir.glob("study_guide_summary*.md")) for ln in _read(part).splitlines() if re.match(r"^#{2,6}\s", ln)]


def _heading_exists(week: int, section: str, kind: str = "§") -> bool:
    heads = _summary_headings(week)
    if kind == "「":
        return any(section in h for h in heads)
    if "." in section or "-" in section:
        pat = re.compile(r"^#{2,6}\s+" + re.escape(section) + r"(?!\d)(?![.\-]\d)")  # §2.1 ≠ 2.12
    else:
        pat = re.compile(r"^#{2,6}\s+" + re.escape(section) + r"\.(?!\d)")
    return any(pat.match(h) for h in heads)


def _ids(prefix: str, text: str) -> set[int]:
    return {int(m) for m in re.findall(r"^- \*\*%s(\d+)\*\* →" % prefix, text, flags=re.M)}


exam_names = pytest.mark.parametrize("exam", sorted(EXAMS))


# ------------------------------------------------------------------ 내용 파일 구조
@exam_names
def test_prediction_questions_are_numbered_and_complete(exam):
    cfg = EXAMS[exam]
    qs = _questions(_read(cfg["pred"]))
    assert [q["n"] for q in qs] == list(range(1, cfg["n"] + 1))
    assert {q["prefix"] for q in qs} == {cfg["prefix"]}
    for q in qs:
        body = "\n".join(q["body"])
        for need in ("- 답안 핵심:", "- 근거:") + cfg["extra_lines"]:
            assert need in body, (q["n"], need)
        assert re.search(r"- 프롬프트: %s%d\b" % (cfg["prefix"], q["n"]), body), q["n"]
    assert sum(q["grade"] == "A" for q in qs) >= 15  # A급이 충분히 있어야 '집중' 문서로서 의미가 있다


@exam_names
def test_prediction_sources_resolve_to_real_sections(exam):
    missing = []
    for q in _questions(_read(EXAMS[exam]["pred"])):
        for ln in q["body"]:
            if ln.startswith("- 근거:"):
                for week, kind, sec in _section_refs(ln):
                    if not _heading_exists(week, sec, kind):
                        missing.append((q["n"], week, kind, sec))
    assert not missing, f"요약본에 없는 절 참조: {missing}"


def test_final_predictions_cover_every_final_week():
    text = _read(EXAMS["final"]["pred"])
    cited = [w for ln in text.splitlines() if ln.startswith("- 근거:") for w, _, _ in _section_refs(ln)]
    for week in range(9, 14):
        assert cited.count(week) >= 3, (week, cited.count(week))


@exam_names
def test_every_question_has_matching_prompt_and_vice_versa(exam):
    cfg = EXAMS[exam]
    pred_ids = {q["n"] for q in _questions(_read(cfg["pred"]))}
    text = _read(cfg["prompts"])
    assert _ids(cfg["prefix"], text) == pred_ids
    for pid in range(1, 10):
        assert f"**P{pid} " in text, pid


@exam_names
def test_prompts_point_to_hub_and_rubric(exam):
    cfg = EXAMS[exam]
    text = _read(cfg["prompts"])
    blocks = re.findall(r"```\n(.*?)```", text, flags=re.S)
    assert blocks, "P0 코드 블록이 없다"
    p0 = blocks[0]
    assert cs.RAW_BASE + "llms.txt" in p0
    _assert_body_urls(p0)
    if exam == "midterm":
        assert cfg["rubric"].stem in p0  # 채점표(여러 부면 그 본문 파트)
        for term in cfg["p0_terms"]:  # 교수님 점검 항목
            assert term in p0, term
        assert cs.RAW_BASE + "docs/compiled/formulas.md" in text
        return
    # 기말: 시험 중에는 프롬프트만 칠 수 있어 P0는 외워서 치는 짧은 줄이고, 답변 규칙·채점표·면담 문서는 허브 시험 모드 블록이 든다
    assert "시험 모드 규칙" in p0 and len(p0.splitlines()[0]) <= 160, p0.splitlines()[0]
    if not HUB.exists():
        pytest.skip("llms.txt 없음")
    block = _exam_block(_read(HUB))
    for term in cfg["p0_terms"]:  # 교수님 점검 항목·기말 답변 원칙
        assert term in block, term
    assert cs.RAW_BASE + "docs/compiled/final_rubric_part01.md" in block
    assert cs.RAW_BASE + "docs/compiled/final_interview_part01.md" in block


def _exam_block(hub: str) -> str:
    """허브의 「★ 시험 모드」 절(다음 '## ' 절 앞까지)."""
    assert "## ★ 시험 모드" in hub
    return hub.split("## ★ 시험 모드", 1)[1].split("\n## ", 1)[0]


TOC_MARK = "<!-- 자동 생성 목차 파일"


def _assert_body_urls(text: str) -> None:
    """ChatGPT에 그대로 보내는 글(P0·채점 프롬프트)의 raw URL은 실제 파일이고, 목차 파일이 아니라 본문이어야 한다.
    목차 파일은 파트 링크만 있어서 ChatGPT가 한 번 더 열지 않으면 기준·스크립트 없이 답하게 된다."""
    urls = re.findall(re.escape(cs.RAW_BASE) + r"[^\s)」'\"]+", text)
    assert urls
    for u in urls:
        path = ROOT / u[len(cs.RAW_BASE):].rstrip(".,")
        if not path.exists():
            pytest.skip("빌드 산출물 없음")
        assert not _read(path).startswith(TOC_MARK), f"목차 파일을 가리킴: {u}"


@exam_names
def test_judge_prompt_links_rubric_body(exam):
    data = _eval(exam)
    out = eg.judge_prompt(data["items"][0], data)
    _assert_body_urls(out)
    rubric_head = _read(EXAMS[exam]["rubric"])
    # 채점 프롬프트의 영역 이름은 그 시험 채점표의 영역 이름과 같아야 한다(기말: '목적함수·근거 3')
    areas = data.get("judge_areas", eg.JUDGE_AREAS)
    for part in areas.split(" · "):
        assert part.rsplit(" ", 1)[0] in rubric_head, part


@exam_names
def test_rubric_mock_exam_points_add_up(exam):
    text = _read(EXAMS[exam]["rubric"])
    a = [int(x) for x in re.findall(r"^\*\*A\d+\. \((\d+)점", text, flags=re.M)]
    b = [int(x) for x in re.findall(r"^\*\*B\d+\. \((\d+)점", text, flags=re.M)]
    assert len(a) == 10 and sum(a) == 100, a
    assert len(b) == 4 and sum(b) == 50, b
    if exam == "final":  # 모의 면담 C: 질문 5개, 각각 꼬리 질문
        c = re.findall(r"^\*\*C\d+\. ", text, flags=re.M)
        assert len(c) == 5, c


@exam_names
def test_readme_contains_identical_master_prompt(exam):
    p0 = re.findall(r"```\n(.*?)```", _read(EXAMS[exam]["prompts"]), flags=re.S)[0]
    assert p0 in _read(ROOT / "README.md"), f"README의 {exam} P0 프롬프트가 프롬프트 북과 다르다"


def test_new_docs_have_no_private_links_or_pii():
    paths = [cfg[k] for cfg in EXAMS.values() for k in ("pred", "prompts", "rubric")] + [INTERVIEW]
    for p in paths:
        text = _read(p)
        assert "private/" not in text, p.name
        assert cs.scrub_pii(text) == text, f"{p.name}: 이메일·전화번호·실명이 들어 있다"
        for url in re.findall(r"https://raw\.githubusercontent\.com/\S+", text):
            url = url.rstrip(").,·`")
            assert url.startswith(cs.RAW_BASE), url


def test_manual_compiled_order_final_first_midterm_kept():
    names = [t[0] for t in cs.MANUAL_COMPILED]
    places = {t[0]: t[4] for t in cs.MANUAL_COMPILED}
    assert names[:4] == FINAL_DOCS and all(places[n] == "front" for n in FINAL_DOCS)
    assert all(places[n] == "midterm" for n in MIDTERM_DOCS)  # 지난 시험 문서: 허브 대신 보조 색인에
    assert places["formulas.md"] == ""
    for mode in (cs.EXAM_MODE, cs.MIDTERM_EXAM_MODE, cs.FINAL_EXAM_MODE):  # 모든 시험 모드 설정은 등록된 문서만 가리킨다
        assert not mode or set(mode["docs"]) <= set(names)
    # 허브 시험 문서 목록은 시험 중 여는 순서(예상 질문 먼저), 모아보기 순서와 같은 네 문서
    assert set(cs.FINAL_EXAM_MODE["docs"]) == set(FINAL_DOCS) and cs.FINAL_EXAM_MODE["docs"][0] == "final_predictions.md"
    assert set(cs.FINAL_EXAM_MODE.get("doc_notes", {})) <= set(FINAL_DOCS)


def test_interview_scripts_complete():
    text = _read(INTERVIEW)
    blocks = re.split(r"^### (I\d+)\. ", text, flags=re.M)[1:]
    ids = [int(b[1:]) for b in blocks[0::2]]
    assert ids == list(range(1, len(ids) + 1)) and len(ids) >= 18, ids
    bad_refs = []
    for iid, body in zip(blocks[0::2], blocks[1::2]):
        body = body.split("\n## ")[0]
        for need in ("- 질문:", "- 2분 답변:", "- 꼬리 질문:", "- 근거:"):
            assert need in body, (iid, need)
        ans = re.search(r"- 2분 답변: (.+)", body).group(1)
        assert 300 <= len(ans) <= 1300, (iid, len(ans))  # 말로 2~3분 분량
        for ln in body.splitlines():
            if ln.startswith("- 근거:"):
                bad_refs += [(iid, w, s) for w, k, s in _section_refs(ln) if not _heading_exists(w, s, k)]
    assert not bad_refs, bad_refs


# ------------------------------------------------------------------ 빌드 산출물
@pytest.fixture(scope="module")
def manifest():
    if not MANIFEST.exists():
        pytest.skip("docs/manifest.json 없음 — --index-only 먼저")
    return json.loads(_read(MANIFEST))


@pytest.fixture(scope="module")
def hub():
    if not HUB.exists():
        pytest.skip("llms.txt 없음")
    return _read(HUB)


def test_compiled_exam_docs_built_within_limits(manifest):
    by_src = {Path(e["source"]).name: e for e in manifest["compiled"]}
    for name in FINAL_DOCS + MIDTERM_DOCS:
        e = by_src[name]
        assert e["files"], name
        for f in e["files"]:
            assert (ROOT / f["path"]).exists()
            assert f["tokens"] <= manifest["max_tokens"], f
    assert [Path(e["source"]).name for e in manifest["compiled"][:4]] == FINAL_DOCS


@exam_names
def test_prediction_url_table_points_to_existing_files(exam):
    for url in re.findall(r"https://raw\.githubusercontent\.com/\S+?\.(?:md|txt)", _read(EXAMS[exam]["pred"])):
        rel = url[len(cs.RAW_BASE):]
        assert (ROOT / rel).exists(), rel


def test_hub_exam_mode_block_matches_setting(manifest, hub):
    """EXAM_MODE 가 켜져 있으면 허브 맨 위에 시험 블록과 문서·파트 링크가, 꺼져 있으면(시험 뒤) 블록이 없어야 한다."""
    assert cs.tokens(hub) <= cs.HUB_BUDGET_TOKENS
    if not cs.EXAM_MODE:
        assert "## ★ 시험 모드" not in hub
        return
    assert "## ★ 시험 모드" in hub
    by_src = {Path(e["source"]).name: e for e in manifest["compiled"]}
    for name in cs.EXAM_MODE["docs"]:
        for f in by_src[name]["files"]:
            assert cs.RAW_BASE + f["path"] in hub, f["path"]
    for path, label in cs.EXAM_MODE["links"]:
        assert cs.RAW_BASE + path in hub and (ROOT / path).exists(), path
        # 파트 번호를 손으로 적었으므로, 재분할로 절이 옮겨 가면 라벨의 §가 그 파트에 없게 된다
        for num in re.findall(r"§\s*(\d+(?:[.-]\d+)*)", label):
            assert _section_in(ROOT / path, num, None), (label, path)


def test_exam_mode_configs_kept_for_reuse():
    # 중간고사 설정은 다음 시험 모드의 틀로 남겨 두고, 기말 설정은 지금 켜져 있다(문서·링크가 존재해야 함)
    for m in (cs.MIDTERM_EXAM_MODE, cs.FINAL_EXAM_MODE):
        assert {"title", "facts", "docs", "links"} <= set(m) and ("rule" in m or "rules" in m)
        for path, _ in m["links"]:
            assert (ROOT / path).exists(), path
    facts = cs.FINAL_EXAM_MODE["facts"]
    assert "면담" in facts and "미정" in facts and "프롬프트만" in facts
    assert len(cs.FINAL_EXAM_MODE["rules"]) >= 8


def test_split_index_linked_and_keeps_full_headings(manifest, hub):
    """1~8차시의 자세한 절 색인과 중간고사 문서는 보조 색인 파일로 옮겼다: 허브가 그 파일을 링크하고, 파일은 문서 한도 안이며
    절 제목이 잘리지 않아야(70자) 라우팅이 유지된다."""
    sub = ROOT / cs.SPLIT_INDEX["file"]
    assert cs.RAW_BASE + cs.SPLIT_INDEX["file"] in hub
    assert sub.exists()
    text = _read(sub)
    assert cs.tokens(text) <= cs.MAX_TOKENS
    assert "2.12 1차원 라쏘의 해 — soft thresholding" in text
    for n in cs.SPLIT_INDEX["weeks"]:
        assert re.search(rf"^### {n}차시 ", text, flags=re.M), n
        assert re.search(rf"^### {n}차시 ", hub, flags=re.M), n  # 허브에도 제목은 남는다
    by_src = {Path(e["source"]).name: e for e in manifest["compiled"]}
    for name in MIDTERM_DOCS:  # 지난 시험 문서: 보조 색인에는 있고 허브 2절에는 없다
        for f in by_src[name]["files"]:
            assert cs.RAW_BASE + f["path"] in text and cs.RAW_BASE + f["path"] not in hub, f["path"]


def test_hub_lists_parts_of_weeks_after_split(manifest, hub):
    # 허브에서 떼어 내지 않은 차시(9차시~)는 공개 요약본의 모든 파트 URL이 허브에 바로 있어야 한다
    for w in manifest["weeks"]:
        if w["n"] in cs.SPLIT_INDEX["weeks"]:
            continue
        for e in w["entries"]:
            if e["category"] == "study_guide_summary":
                for f in e["files"]:
                    assert cs.RAW_BASE + f["path"] in hub, f["path"]


def test_week_readmes_show_exam_focus():
    for w in cs.WEEKS:
        readme = ROOT / "docs" / w["slug"] / "README.md"
        if not readme.exists():
            pytest.skip("주차 README 없음")
        text = _read(readme)
        assert "## 시험 포인트" in text and w["exam_focus"][:20] in text, w["slug"]
        if w.get("exam_label"):  # 중간고사 이후 차시: 기말 대비 라벨과 기말 문서·모아보기 링크
            assert w["exam_label"] in text and "../compiled/final_predictions.md" in text and "../compiled/exam_questions.md" in text, w["slug"]
        else:
            assert "../compiled/exam_predictions.md" in text


# ------------------------------------------------------------------ 평가 세트·채점 도구
@pytest.fixture(scope="module")
def eval_set():
    return eg.load_eval_set()


def _eval(exam: str) -> dict:
    return eg.load_eval_set(EXAMS[exam]["eval"])


@exam_names
def test_eval_set_is_consistent(exam):
    data = _eval(exam)
    ids = [it["id"] for it in data["items"]]
    assert len(ids) == len(set(ids)) >= 25
    pred_ids = {f"{q['prefix']}{q['n']}" for q in _questions(_read(EXAMS[exam]["pred"]))}
    for it in data["items"]:
        assert it["id"] in pred_ids, it["id"]
        assert len(it["keywords"]) >= 4 and all(it["keywords"])
        assert it["points"] > 0 and it["grade"] in "ABC"
        assert it["sources"], it["id"]
        for src in it["sources"]:
            assert (ROOT / src).exists(), src
        for sec in it["source_sections"]:
            for week, kind, val in _section_refs(sec):
                assert _heading_exists(week, val, kind), sec
    assert sum(it["points"] for it in data["items"]) >= 100


def test_eval_grade_scores_monotone(eval_set):
    item = next(it for it in eval_set["items"] if it["id"] == "Q1")
    full = ("8차시 §2.12: β>0이면 β̂ = y − λ/2, β<0이면 y + λ/2, |y| ≤ λ/2이면 정확히 0 → sgn(y)(|y| − λ/2)₊, "
            "soft thresholding. λ=4: y=−1.5 → 0, y=5 → 3. 능형 해 y/(1+λ)와 비교.")
    partial = "라쏘 해는 soft thresholding이고 작은 값은 정확히 0이 된다."
    empty = "모르겠다."
    s_full, s_part, s_empty = (eg.grade_item(item, a)["score"] for a in (full, partial, empty))
    assert s_full == item["points"] and s_full > s_part > s_empty == 0
    assert eg.grade_item(item, full)["cite"] and not eg.grade_item(item, partial)["cite"]


@exam_names
def test_eval_grade_every_item_reachable(exam):
    """각 문항: 동의어 그룹마다 첫 표기 + 근거 절을 쓴 답은 만점, 첫 그룹만 쓴 답은 부분 점수, 빈 답은 0점."""
    for item in _eval(exam)["items"]:
        full = " / ".join(g.split("|")[0] for g in item["keywords"]) + " — 근거 " + ", ".join(item["source_sections"])
        part = item["keywords"][0].split("|")[0]
        s_full, s_part, s_empty = (eg.grade_item(item, a)["score"] for a in (full, part, "모르겠다."))
        assert s_full == item["points"], (item["id"], eg.grade_item(item, full)["misses"])
        assert s_full > s_part > s_empty == 0, item["id"]


def test_eval_grade_cites_two_digit_weeks():
    item = dict(id="F0", keywords=["a"], points=4, source_sections=["13차시 §11.4"])
    assert eg.citation_hit("근거: 13차시 §11.4 Kaplan–Meier", item)
    assert not eg.citation_hit("근거: 3차시 §11.4 아님", dict(item, source_sections=["13차시"]))
    assert not eg.citation_hit("근거: 13차시", dict(item, source_sections=["3차시 §2.1"]))
    # 절 번호 경계: §2.1 은 §2.12·12.1절에 맞지 않고, §2.1.3(하위 절)·"week 13"에는 맞는다
    sec21 = dict(item, source_sections=["30차시 §2.1"])
    assert not eg.citation_hit("§2.12 참고", sec21) and not eg.citation_hit("12.1절 참고", sec21)
    assert eg.citation_hit("§2.1.3 참고", sec21) and eg.citation_hit("2.1절 참고", sec21)
    assert eg.citation_hit("see week 13", item)


def test_citation_needs_content():
    """근거만 적고 내용이 없는 답은 인용 점수도 받지 않는다."""
    it = _eval("final")["items"][0]
    assert eg.grade_item(it, "근거: " + it["source_sections"][0])["score"] == 0


def test_eval_grade_normalizes_symbols(eval_set):
    item = next(it for it in eval_set["items"] if it["id"] == "Q24")
    ans = "(1-1/n)^n -> 1/e ≈ 0.368, 즉 63%만 포함되고 나머지는 out-of-bag. 예측오차는 cross validation."
    r = eg.grade_item(item, ans)
    assert r["hits"] == r["total"], r["misses"]


def test_normalize_latex_matches_unicode_keywords():
    """ChatGPT 답의 LaTeX 표기도 유니코드 키워드와 맞아야 한다(맞는 답이 표기 때문에 감점되지 않게)."""
    assert eg.keyword_hit(r"후보 변수는 $\sqrt{p}$개", "√p")
    assert eg.keyword_hit(r"$n \times n$ 커널 행렬", "n×n")
    assert eg.keyword_hit(r"제약 $\alpha^\top\alpha = 1$", "αᵀα = 1")
    assert eg.keyword_hit(r"$p^* = d^*$ (strong duality)", "p* = d*")
    assert eg.keyword_hit(r"$\beta_j = \sum_m \theta_m \phi_{mj}$", "θ_mφ_mj")
    assert eg.keyword_hit(r"$\hat\beta = (X^TX)^{-1}X^Ty$", "xᵀy")
    assert eg.keyword_hit(r"$\log(x)$", "log")
    assert not eg.keyword_hit("SVM의 cost", "성분 수|ncomp")
    # 분수·이스케이프된 중괄호·적분·퍼센트
    assert eg.keyword_hit(r"$\frac{q}{1-q}$", "q/(1 − q)|q/(1-q)")
    assert eg.keyword_hit(r"$h(t) = \frac{f(t)}{S(t)}$", "f(t)/S(t)|f/S")
    assert eg.keyword_hit(r"$\frac{\text{RSS}}{n-d-1}$", "RSS/(n − d − 1)")
    assert eg.keyword_hit(r"$\mathbb{E}\left[\frac{V}{R}\right]$", "E(V/R)|E[V/R]")
    assert eg.keyword_hit(r"$\max\{0,\, 1 - y_i f(x_i)\}$", "max(0|max[0|max{0")
    assert eg.keyword_hit(r"$S(t) = \exp\left(-\int_0^t h(u)\,du\right)$", "exp(−∫")
    assert eg.keyword_hit(r"약 $63\%$", "63%")
    # 유니코드 위·아래첨자 키워드와 LaTeX 첨자
    assert eg.keyword_hit(r"$\sum_i \alpha_i y_i x_i$", "αᵢyᵢxᵢ")
    assert eg.keyword_hit(r"$\frac{q_k}{r_k}$", "qₖ/rₖ")
    assert eg.keyword_hit(r"$r_{1k}$", "r₁ₖ")
    assert eg.keyword_hit(r"$n\sigma^2$", "nσ²")
    assert eg.keyword_hit(r"$5 \times 10^{-8}$", "5×10⁻⁸")
    assert eg.keyword_hit(r"$\mathrm{tr}(J^{-1}I)$", "tr(J⁻¹I)")
    assert "≠" not in eg.normalize(r"$\neg A$")


def _trivial_alt(alt: str) -> bool:
    """부분 문자열 비교라서 빈 문자열·영문/숫자/한글 한 글자·두 자리 이하 숫자는 거의 모든 답에 맞는다.
    그리스 문자(α, γ, ε, Σ)나 ½ 같은 기호 한 글자는 수식 표기로 의미가 있어 허용한다."""
    n = eg.normalize(alt).replace(" ", "")
    if not n or (n.isdigit() and len(n) <= 2):
        return True
    return len(n) == 1 and (n.isascii() or "가" <= n <= "힣")


@exam_names
def test_keyword_alternatives_not_trivial(exam):
    """'α|T|'처럼 절댓값 기호가 구분자로 쪼개지면 't' 한 글자가 생겨 거의 모든 답에 맞는다(→ ∣ U+2223 을 쓴다)."""
    bad = [(it["id"], g, alt) for it in _eval(exam)["items"] for g in it["keywords"]
           for alt in g.split("|") if _trivial_alt(alt)]
    assert not bad, bad


def _answer_key(exam: str, qid: str) -> str:
    """예상 질문 문서에서 같은 번호의 질문 줄 + '답안 핵심' 줄(모범 답이 주제를 다시 말한다고 보고 질문 줄도 넣는다)."""
    for q in _questions(_read(EXAMS[exam]["pred"])):
        if f"{q['prefix']}{q['n']}" == qid:
            return "\n".join([q["stem"]] + [ln for ln in q["body"] if ln.startswith("- 답안 핵심:")])
    return ""


def test_answer_key_hits_all_keywords():
    """기말 평가 세트의 키워드는 같은 번호의 질문 + '답안 핵심'만으로 모두 맞아야 한다 — 맞는 답을 놓치는 키워드 그룹 방지."""
    data = _eval("final")
    bad = {}
    for it in data["items"]:
        key = _answer_key("final", it["id"])
        assert key, it["id"]
        miss = [g for g in it["keywords"] if not eg.keyword_hit(key, g)]
        if miss:
            bad[it["id"]] = miss
    assert not bad, bad


def test_parse_answers_markdown(tmp_path):
    f = tmp_path / "answers.md"
    q1 = eg.TEMPLATE_QUESTION + eg.load_eval_set(eg.EVAL_SET)["items"][0]["question"]
    f4 = eg.TEMPLATE_QUESTION + eg.load_eval_set(eg.EVAL_SET_FINAL)["items"][3]["question"]
    f.write_text(f"# 답안\n\n## Q1 — 제목\n\n{q1}\n\n첫 답\n둘째 줄\n\n## q2\n둘째 답\n\n## F3 — 기말\n문제: 답 속의 문장\n셋째 답\n\n"
                 f"## F4 — 빈칸\n\n{f4}\n\n(여기에 답안)\n", encoding="utf-8")
    ans = eg.parse_answers(f)
    # --template 이 넣은 문제 줄(평가 세트의 질문과 똑같은 줄)과 '(여기에 답안)'만 빠진다 — 답 속의 '문제:' 문장과 소문자 번호는 살린다
    assert ans["Q1"] == "첫 답\n둘째 줄" and ans["Q2"] == "둘째 답" and ans["F3"] == "문제: 답 속의 문장\n셋째 답" and ans["F4"] == ""


@exam_names
def test_untouched_template_scores_zero(exam, tmp_path):
    data = _eval(exam)
    f = tmp_path / "answers.md"
    eg.write_template(f, data)
    ans = eg.parse_answers(f)
    assert set(ans) == {it["id"] for it in data["items"]}
    assert all(eg.grade_item(it, ans[it["id"]])["score"] == 0 for it in data["items"])


# ------------------------------------------------------------------ 당일 제한 조건 대비: 그림 읽기·한 장 요약·로컬 사본
def test_figure_reading_refs_resolve():
    """「기말 예상 질문」 13절 그림·출력 읽기 표의 근거 칸(N차시 §x.y · 10차시 「슬라이드 제목」)이 학습자료의 실제 제목을 가리킨다."""
    sec = _read(EXAMS["final"]["pred"]).split("\n## 13.")[1].split("\n## 14.")[0]
    rows = [ln for ln in sec.splitlines() if ln.startswith("| ") and not ln.startswith(("| 그림", "|---"))]
    assert len(rows) >= 15
    bad = []
    for ln in rows:
        refs = _section_refs(ln.rstrip(" |").rsplit("|", 1)[-1])
        assert refs, ln
        bad += [(w, s) for w, k, s in refs if not _heading_exists(w, s, k)]
    assert not bad, bad


def test_one_page_summary_and_local_bundles():
    """한 장 요약(예상 질문 14절)은 짧게 유지하고, 합본 사본은 공부용 로컬 사본이라 private/offline/ 에만 쓴다
    (시험은 프롬프트만 입력 — 업로드할 수 없어 2026-12-14에 공개 offline/ 폴더를 뺐다)."""
    import subprocess
    import make_offline as mo
    a4 = mo.a4_markdown()
    assert a4.startswith("## 14.") and "### 공식" in a4 and cs.tokens(a4) <= 4000
    assert mo.OUT.relative_to(ROOT).parts[0] == "private"
    tracked = subprocess.run(["git", "ls-files", "offline"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    assert not tracked, f"공개 저장소에 offline/ 파일이 남아 있다: {tracked}"
    if not MANIFEST.exists():
        pytest.skip("docs/manifest.json 없음")
    files = mo.build()
    assert list(files) == [b[0] for b in mo.BUNDLES]
    for name, text in files.items():
        assert "private/" not in text and cs.scrub_pii(text) == text, name
        assert not re.search(r"\]\((?!https?://|mailto:|#)[^)\s]+\)", text), f"{name}: 상대 링크가 남아 있다"
    assert "**F45 [" in files["01_final_exam_docs.md"] and "### 13.1" in files["04_week13.md"]


# ------------------------------------------------------------------ 프롬프트만 입력하는 시험: 시험 프롬프트·허브 규칙·실행 규칙
def test_prompt_book_exam_prompt_and_run_guard():
    text = _read(EXAMS["final"]["prompts"])
    p0 = re.findall(r"```\n(.*?)```", text, flags=re.S)[0]
    first = p0.splitlines()[0]
    # 외워서 치는 첫 줄: 허브 URL + 「그 안의 시험 모드 규칙대로」(웹 문서 속 규칙은 사용자 지시보다 약하므로 사용자가 맡긴다)
    assert first.startswith(cs.RAW_BASE + "llms.txt ") and "시험 모드 규칙대로" in first and len(first) <= 160, first
    assert len(eg.BATCH_PLACEHOLDER.findall(p0)) >= 2 and eg.batch_template() == p0
    for old in ("**PB0 ", "**PB1 ", "**PB4 ", "PB0-업로드"):  # 긴 묶음 프롬프트는 칠 수 없어 짧은 명령어로 바꿨다
        assert old not in text, old
    for cmd in ("`이어서`", "`보완 2`", "`검증:`", "`정리`", "`채점:`", "`면접관:`"):
        assert cmd in text, cmd
    # 3절 R 코드 프롬프트(P6-1~P6-7)마다 첫 줄에 실행 규칙: 시험 중에는 R을 돌릴 곳이 없으니 결과 숫자를 지어내지 말 것
    sec3 = text.split("\n## 3.")[1].split("\n## 4.")[0]
    blocks = re.findall(r"^#### (P6-\d).*?\n```\n(.*?)```", sec3, flags=re.S | re.M)
    assert len(blocks) == 7 and all(b.startswith("[실행 규칙]") for _, b in blocks), [n for n, _ in blocks]
    assert all("미실행" in b and "Python 검산" in b and "내 컴퓨터" not in b for _, b in blocks)


def test_hub_exam_rules_complete(hub):
    """프롬프트만 입력하는 시험: 답변 규칙·여러 문항 형식·명령어를 허브 시험 모드 블록이 모두 갖고 있어야 한다.
    한 줄에 raw URL은 하나만(긴 줄 속 URL을 ChatGPT가 놓치지 않게)."""
    if not (cs.EXAM_MODE and cs.EXAM_MODE.get("rules")):
        pytest.skip("규칙 목록이 있는 시험 모드가 꺼져 있음")
    block = _exam_block(hub)
    assert "시험 모드 규칙" in block and "0절보다 이 규칙이 우선" in block
    for need in ("프롬프트만", "되묻", "이미지", "자료에 없음", "[일반]", "미실행", "Python 검산", "`## [정리] 요약표`",
                 "`## 문항 n · F번호 — 제목`", "`## [정리] 남은 일`", "완료: 문항", "`연 문서:`", "`이어서`", "`보완 n`",
                 "`검증:`", "`정리`", "`채점:`", "`면접관:`", "13절"):
        assert need in block, need
    for ln in block.splitlines():
        assert len(re.findall(re.escape(cs.RAW_BASE), ln)) <= 1, ln[:120]


def test_final_docs_are_prompt_only():
    """기말 문서·허브·README 기말 절에 시험 중에는 쓸 수 없는 방법(업로드용 프롬프트·오프라인 사본·랩탑의 R·인쇄)이 남지 않는다."""
    texts = {p.name: _read(p) for p in (CONTENT / n for n in FINAL_DOCS)}
    readme = _read(ROOT / "README.md")
    texts["README 기말 절"] = readme.split("## 기말고사", 1)[1].split("\n## ", 1)[0]
    if HUB.exists():
        texts["llms.txt"] = _read(HUB)
    banned = ("offline/", "offline 폴더", "PB0", "PB4", "업로드용", "내 컴퓨터에서 실행", "랩탑", "RStudio", "install.packages",
              "메모장", "인쇄", "A4 한 장")
    bad = [(name, w) for name, text in texts.items() for w in banned if w in text]
    assert not bad, bad


def test_batch_prompt_fills_prediction_questions():
    stems = eg.prediction_stems()
    assert len(stems) == EXAMS["final"]["n"]
    out = eg.batch_prompt(["F13", "F38"])
    assert f"1. (F13) {stems['F13']}" in out and f"2. (F38) {stems['F38']}" in out
    assert not eg.BATCH_PLACEHOLDER.search(out) and out.startswith(cs.RAW_BASE + "llms.txt ") and "시험 모드 규칙대로" in out
    assert "(F13)" not in eg.batch_prompt(["F13"], hint=False)
    with pytest.raises(KeyError):
        eg.batch_prompt(["F99"])


def test_parse_answers_batch_output(tmp_path):
    """여러 문항 답: '## 문항 n · F번호 — 제목' 블록만 그 문항의 답이고, [정리] 절·F 번호 없는 문항·'연 문서:' 줄은 어느 답에도 들어가지 않는다."""
    key38 = _answer_key("final", "F38")
    f = tmp_path / "batch.md"
    f.write_text("## [정리] 요약표\n| 문항 | F번호 | 결론 한 줄 |\n|---|---|---|\n| 1 | F38 | risk set 곱 |\n\n"
                 f"### 문항 1 · F38 — Kaplan–Meier\n{key38}\n\n## 문항 2 · F없음 — 처음 보는 문제\nGini 엔트로피\n\n"
                 "## **문항 3 · F13 — 평활 스플라인**\n벌점\n\n**연 문서:** 예상 질문 2/7, 10차시 1/5\n\n## [정리] 남은 일\nGreenwood 확인\n"
                 "연 문서: 예상 질문 6/7, 13차시 2/6\n", encoding="utf-8")
    ans = eg.parse_answers(f)
    assert set(ans) == {"F38", "F13"} and ans["F38"] == key38 and ans["F13"] == "벌점"
    item = next(it for it in _eval("final")["items"] if it["id"] == "F38")
    assert eg.grade_item(item, ans["F38"])["coverage"] == 1.0


@exam_names
def test_hub_routing_terms_present(exam, hub):
    res = eg.routing_check(_eval(exam), eg.hub_bundle_text())
    bad = [r for r in res if not r["ok"]]
    assert not bad, bad


def _section_in(path: Path, num: str | None, head: str | None) -> bool:
    """파일에 「head」가 든 제목이나 num(§2.7 · §5-0 · §3) 절 제목이 있는가 — convert_sources._resolve_section 과 같은 규칙."""
    lines = _read(path).splitlines()
    if head:
        return any(re.match(r"^#{2,5}\s", ln) and head in ln for ln in lines)
    if re.fullmatch(r"\d+(?:-\d+)+", num):
        pat = re.compile(r"^#{2,5}\s+" + re.escape(num) + r"\.?(?![\d-])")
    else:
        n = num.split("-")[0]
        pat = re.compile(r"^#{2,4}\s+" + re.escape(n) + (r"(?!\d)" if "." in n else r"\.(?!\d)"))
    return any(pat.match(ln) for ln in lines)


def test_topics_heading_and_section_refs_resolve():
    """TOPICS.md 의 「슬라이드 제목」·§N-M 참조가 대상 문서(여러 부면 해당 부)의 실제 제목을 가리켜야 한다
    (llms-topics.txt 가 이 참조로 파트 URL을 고르므로, 틀리면 AI가 엉뚱한 파트를 연다)."""
    text = _read(ROOT / "TOPICS.md")
    checked = 0
    for label, target in re.findall(r"\[([^\]]+)\]\(([^)\s]+\.md)\)", text):
        if not (ROOT / target).exists():
            continue
        secs = [x.split("–")[0] for x in re.findall(r"§\s*([\d.]+(?:[–-][\d.]+)*)", label)]
        heads_needed = [(None, x) for x in secs] or [(h, None) for h in re.findall(r"「([^」]+)」", label)]
        for h, num in heads_needed:
            part = cs._resolve_section(target, num, h)
            assert part and "_part" in part or len(list((ROOT / target).parent.glob(Path(target).stem + "_part*.md"))) == 0, (label, target, part)
            assert _section_in(ROOT / part, num, h), (label, target, part)
            checked += 1
    assert checked >= 100
