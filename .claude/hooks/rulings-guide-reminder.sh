#!/usr/bin/env bash
# Prints, at session start, where the owner's rulings are and what to do before asking him a question.
# Derived from the guide's own headings; holds no copy of a ruling (CLAUDE.md rule 5).
G="${CLAUDE_PROJECT_DIR:-.}/governance/owner-rulings-guide.md"
[ -f "$G" ] || exit 0
echo "================ OWNER RULINGS GUIDE (harness-injected) ================"
echo "Before putting ANY question to the owner, look its type up in $G (section 2, worked cases in 4),"
echo "with governance/glossary.md. Apply what it settles and cite it; ask only what it leaves open, numbered OD-n."
grep -E '^### (2[a-f]\.|T[0-9]+\.)' "$G" | cut -c1-110
