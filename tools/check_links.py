#!/usr/bin/env python3
"""
저장소 안 Markdown 문서의 상대 링크가 실제 파일을 가리키는지, 파일이 토큰 한도를 넘지 않는지 점검.

    python3 tools/check_links.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {"machine_learning_for_health_science", ".git", "node_modules", ".venv"}
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
RAW_RE = re.compile(r"https://raw\.githubusercontent\.com/dkdlqoddi/study-arrangement/main/([^\s`)|>]+?)(?=[\s`)|>]|$)")


def md_files():
    for p in ROOT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
            continue
        yield p


def main() -> int:
    broken = []
    nlinks = 0
    for p in md_files():
        text = p.read_text(encoding="utf-8", errors="replace")
        for m in LINK_RE.finditer(text):
            target = m.group(1)
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#")[0]
            if not target:
                continue
            nlinks += 1
            dest = (p.parent / target).resolve()
            if not dest.exists():
                broken.append((str(p.relative_to(ROOT)), target))
    print(f"상대 링크 {nlinks}개 점검, 깨진 링크 {len(broken)}개")
    for src, t in broken:
        print(f"  {src} -> {t}")

    manifest = ROOT / "private" / "manifest.json"
    if not manifest.exists():
        manifest = ROOT / "docs" / "manifest.json"
    if manifest.exists():
        m = json.loads(manifest.read_text(encoding="utf-8"))
        limit = m.get("max_tokens", 12000)
        files = [f for w in m.get("weeks", []) for e in w["entries"] for f in e["files"]]
        files += [f for e in m.get("compiled", []) for f in e["files"]]
        files += [f for e in m.get("common", []) for f in e["files"]]
        # 공개 문서(docs/)가 비공개 경로(private/)를 가리키면 안 됨
        leaks = []
        for p in ROOT.joinpath("docs").rglob("*.md"):
            for mm in LINK_RE.finditer(p.read_text(encoding="utf-8", errors="replace")):
                dest = (p.parent / mm.group(1).split("#")[0]).resolve() if not mm.group(1).startswith(("http", "#", "mailto")) else None
                if dest is None:
                    continue
                try:
                    top = dest.relative_to(ROOT).parts[:1]
                except ValueError:  # 저장소 밖을 가리키는 링크도 공개하면 안 되는 경로로 본다
                    leaks.append((str(p.relative_to(ROOT)), mm.group(1)))
                    continue
                if "private" in top:
                    leaks.append((str(p.relative_to(ROOT)), mm.group(1)))
        dead_raw = []
        # 루트 안내 파일·허브·색인과 docs/ 본문(예상 질문·프롬프트 북의 raw URL 표 포함)
        for root_md in (["README.md", "INDEX.md", "TOPICS.md"] + sorted(q.name for q in ROOT.glob("llms*.txt"))
                        + sorted(str(q.relative_to(ROOT)) for q in ROOT.joinpath("docs").rglob("*.md"))):
            q = ROOT / root_md
            if q.exists():
                body = q.read_text(encoding="utf-8", errors="replace")
                for mm in LINK_RE.finditer(body):
                    t = mm.group(1)
                    if t.startswith("private/") or "/private/" in t:
                        leaks.append((root_md, t))
                # 허브·색인의 raw URL: 저장소 안 공개 파일을 가리켜야 한다(없는 파일·private/ 경로 금지)
                for path in RAW_RE.findall(body):
                    if path.startswith("private/"):
                        leaks.append((root_md, path))
                    elif not (ROOT / path).exists():
                        dead_raw.append((root_md, path))
        print(f"공개 문서에서 비공개 경로를 가리키는 링크 {len(leaks)}개")
        for src, t in leaks:
            print(f"  {src} -> {t}")
        print(f"허브·색인의 raw URL 중 없는 파일 {len(dead_raw)}개")
        for src, t in dead_raw:
            print(f"  {src} -> {t}")
        over = [f for f in files if f["tokens"] > limit]
        missing = [f["path"] for f in files if not (ROOT / f["path"]).exists()]
        print(f"manifest 문서 {len(files)}개, 한도({limit:,} tokens) 초과 {len(over)}개, 누락 {len(missing)}개")
        for f in over:
            print(f"  초과: {f['path']} {f['tokens']:,}")
        for f in missing:
            print(f"  누락: {f}")
        return 1 if (broken or over or missing or leaks or dead_raw) else 0
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
