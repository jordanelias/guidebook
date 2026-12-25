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

Then list work that is stranded: commits on a branch that its merged pull request did not include.
A pull request never shows them, and owner answers were lost that way. Report every line it prints; do
not merge one without reading it against the later entries of the ledger, which may overrule it.

```
python3 scripts/stranded_branches.py
```

Then establish live state with `db-census` (Haiku — do not spend Opus on counts):

- row counts per table, and which tables are EMPTY
- which tables are UNWRITABLE through a NOT NULL FK into an emptied table
- `PRAGMA user_version`

Read, in this order, and only these:

1. `decisions/DR-2026-08-19-research-restart-operative-instrument.md` — what to do now
2. the tail of `references/project-standards.md` — the latest owner rulings, which
   supersede every ratified record they touch on contact (rule 0)
3. `governance/owner-rulings-guide.md` §0 and §3 — what he has ruled by question type and what keeps going wrong;
   read it with `governance/glossary.md`, and look a question up in it before putting it to him

**Two traps that make a confident answer wrong.** `.ignore` hides `sessions/`,
`_archived/`, `audits/` and `versions/` from ripgrep and the Grep
tool, and owner rulings live overwhelmingly in `sessions/` — use `grep -r` or
`git grep`, and never report a ruling absent from a search that could not have
seen it. `sessions/LATEST` and `LATEST-RESEARCH` move at CLOSE, so both name the
PREVIOUS session all session long.

Report: what state the pipeline is in, what the live blockers are, and the single
next action. State assumptions inline. Do not produce a plan document unless I
ask for one.
