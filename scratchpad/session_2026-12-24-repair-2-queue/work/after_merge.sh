#!/bin/bash
# The register rows of repair 2, to run after its pull request is merged (tooling and rows ship apart, CLAUDE.md rule 10).
# usage: after_merge.sh <scratch copy of the database> <commit on main that carries the repair>
set -e
cd "$(git rev-parse --show-toplevel)"; export GUIDEBOOK_DB_PATH="$1"; S=session_2026-12-24-repair-2-queue
python3 scripts/db.py load-issues --folder scratchpad/$S --session $S
for g in GAP-729 GAP-703 GAP-738 GAP-739; do
  python3 scripts/db.py close-gap --gap-id $g --status CLOSED-FIXED --resolution-kind commit --resolution-ref "$2" --session $S; done
g=$(python3 -c "import sqlite3,os; print(sqlite3.connect(os.environ['GUIDEBOOK_DB_PATH']).execute(\"select gap_id from gap_occurrences where issue_key='rehearsal-skim-relabelled'\").fetchone()[0])")
python3 scripts/db.py close-gap --gap-id "$g" --status CLOSED-FIXED --resolution-kind commit --resolution-ref "$2" --session $S
