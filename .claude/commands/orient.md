---
description: Orient in the repository from live state before starting work — derived, never quoted
---

Orient yourself here to start (CLAUDE.md §1). If this session opens a research batch, run
`/session-open` before the first Bash call below. **Derive every figure below; do
not quote one from a document, this file included** (CLAUDE.md rule 7a).

Run these, and read what they say rather than what you expect:

```
bash .claude/hooks/ensure-deps.sh          # a fresh container has no pydantic
cat scratchpad/CURRENT                     # the session running NOW
python3 scripts/run_checks.py --list       # registry + quarantine
```

Then establish live state with `db-census` (Haiku — do not spend Opus on counts):

- row counts per table, and which tables are EMPTY
- which tables are UNWRITABLE through a NOT NULL FK into an emptied table
- `PRAGMA user_version`

Read, in this order, and only these:

1. what to do now: the rules in `decisions/DR-2026-08-19-research-restart-operative-instrument.md`, and the
   order of work in `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-PLAN.md`
   (regenerate: `python3 -I scripts/generate/build_batches.py`; owner, 2026-12-05)
2. the tail of `references/project-standards.md` — the latest owner rulings, which
   supersede every ratified record they touch on contact (rule 0)

**Two traps that make a confident answer wrong.** `.ignore` hides frozen records from ripgrep and the
Grep tool (read `.ignore` itself for the list; `sessions/` is among them), and owner rulings live overwhelmingly in `sessions/` — use `grep -r` or
`git grep`, and never report a ruling absent from a search that could not have
seen it. There are no `sessions/LATEST` or `LATEST-RESEARCH` pointers (deleted 2026-12-05); the research session a gate
examines is derived from the newest `evidence_sources` row.

Report: what state the pipeline is in, what the live blockers are, and the single
next action. State assumptions inline. Do not produce a plan document unless I
ask for one.
