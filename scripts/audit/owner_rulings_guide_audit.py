#!/usr/bin/env python3
"""scripts/audit/owner_rulings_guide_audit.py: the owner-rulings guide stays the owner's words, and stays wired in.

WHY (CLAUDE.md §5(c) and rule 0). The guide, governance/owner-rulings-guide.md, is read in place of asking the owner. A
quotation in it that is not his words, or that has drifted from them, is a ruling that was never made, which is the
failure this project exists to stop for citations. So: every quoted string of 25 or more characters in the guide must
occur, under whitespace/quote-mark normalisation and with blockquote markers removed, in a source the guide cites its
quotations from. And the places that make sessions use it (CLAUDE.md, the glossary, /orient, the premise-check skill)
must still point at it, or the guide is a file nobody reads.

FAILS when a quotation occurs in no source, or a pointer is gone. WARNS (does not fail) when the ledger holds an owner
entry dated after the day the guide says it was built: the guide may then lack a newer ruling.
EXAMINED counts quotations plus pointers.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GUIDE = ROOT / "governance" / "owner-rulings-guide.md"
CORPUS = ROOT / "scratchpad" / "123452ba-c155-51b1-a02e-50b204295f90" / "rulings-guide"
POINTERS = ["CLAUDE.md", "governance/glossary.md", ".claude/commands/orient.md", ".claude/skills/premise-check/SKILL.md"]
SOURCES = ["CLAUDE.md", "references/project-standards.md"]
SOURCE_GLOBS = ["governance/*.md", "decisions/*.md", "sessions/*.md", "references/*.md", "skills/*.md"]
OPEN, CLOSE = r'(?:^|(?<=[\s(\[;:,\u2014-]))', r'(?=[\s).,;:\]\[\u2014-]|$)'
WS = re.compile(r"\s+")


def norm(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"(?m)^[ \t]*[>+][ \t]?", "", s)
    return WS.sub(" ", s).strip().lower()


def corpus() -> str:
    parts = []
    files = [ROOT / p for p in SOURCES] + [f for g in SOURCE_GLOBS for f in sorted(ROOT.glob(g))]
    files += sorted(CORPUS.glob("*.txt")) if CORPUS.is_dir() else []
    for f in files:
        if f.is_file() and f != GUIDE:
            parts.append(norm(f.read_text(encoding="utf-8", errors="replace")))
    if CORPUS.is_dir():
        for f in sorted(CORPUS.glob("collect-*.jsonl")):
            for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
                try:
                    parts.append(norm(json.loads(line).get("quote", "")))
                except ValueError:
                    pass
    return " ".join(parts)


def main() -> int:
    if not GUIDE.is_file():
        print("FAIL: governance/owner-rulings-guide.md is missing")
        print("EXAMINED: 0")
        return 1
    text = GUIDE.read_text(encoding="utf-8")
    quotes = {m.strip() for m in re.findall(OPEN + r'"([^"\n]{25,}?)"' + CLOSE, text, re.M) + re.findall("“([^”\n]{25,}?)”", text)}
    src = corpus()
    bad = []
    for q in sorted(quotes):
        pieces = [p for p in re.split(r"\s*(?:…|\.\.\.|\[…\])\s*", norm(q)) if len(p) >= 20]
        if not all(p in src for p in pieces or [norm(q)]):
            bad.append(q)
    lost = [p for p in POINTERS if "owner-rulings-guide" not in (ROOT / p).read_text(encoding="utf-8")]
    built = re.search(r"built (\d{4}-\d{2}-\d{2})", text)
    ledger = (ROOT / "references/project-standards.md").read_text(encoding="utf-8")
    newer = sorted({d for d in re.findall(r"(?m)^## Owner[^\n]*?(\d{4}-\d{2}-\d{2})", ledger) if built and d > built.group(1)})
    for q in bad:
        print(f"FAIL: quotation not found in any source: {q[:120]!r}")
    for p in lost:
        print(f"FAIL: {p} no longer points at governance/owner-rulings-guide.md")
    if newer:
        print(f"WARN: the ledger holds owner entries dated after the guide was built ({built.group(1)}): {', '.join(newer)}")
    print(f"EXAMINED: {len(quotes) + len(POINTERS)}")
    print("PASS" if not bad and not lost else "FAIL")
    return 1 if bad or lost else 0


if __name__ == "__main__":
    sys.exit(main())
