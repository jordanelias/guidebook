# Shared brief for every agent on this audit

## What the project is
`/home/user/guidebook`: a research database (`data/guidebook.db`, SQLite) on accessible built environments and the
scripts that fill it. Spine: base -> research -> evidence -> judgment -> synthesis -> specification -> render.
Writes go: scratch DB copy -> `scripts/db.py` verbs -> `scripts/research/emit_batch_sql.py` ->
`scripts/emit_data_migration.py` -> `scripts/migrate_db.py`. A routine (`.claude/commands/research-run.md`,
`workplan/2026-12-23-research-routine/PLAN.md`) has model sessions do research about once an hour, unattended.
`CLAUDE.md` holds the rules; `governance/glossary.md` fixes the words.

## What the owner asked (2026-12-25)
Collate every register, log, error, issue, solution and hand edit of the research sessions of the past days; audit
all of it top-down and bottom-up with the two reconciled; plan all required code changes; have the plan checked
adversarially against the code; then fix.

## Rulings that bind the plan
- "This is a simple project where we build as little machinery as possible to enact our goal." Goal: research,
  record, verify it was recorded accurately, evaluate in context, synthesize, show.
- CLAUDE.md section 8 ladder, in order: do nothing and say why; change a rule or instruction; reuse what exists;
  delete the cause; only then add the smallest code. Nothing is added without naming what reads it. Adding a check
  or table carries the burden of proof; removing does not. Git history is the archive for code.
- Point, do not copy (rule 5). Derive, do not curate (rule 8). One value per cell.
- A writer refusing what it should is not waste. A refusal that is right but hit over and over is still friction:
  the cause may be a missing instruction, a missing help text, or a loader that cannot check before writing.
- Research and tooling ship in separate pull requests (rule 10). This work is tooling only: no research rows,
  no data repair, no hand SQL, no direct write to `data/guidebook.db`. Research runs are live while we work,
  so a change that rewrites the database file or renumbers migrations needs a stated reason and a plan for that.
- Never skip, disable or weaken a test or gate to get green.
- Change existing behaviour only where needed; say where a change alters results already seen.

## Inputs
- `workplan/2026-12-25-run-audit/derived/register.md` (organized overview of all 913 items)
- `workplan/2026-12-25-run-audit/derived/items.jsonl` (full text of every item, by id)
- reading parts (trimmed copies) in `/tmp/claude-0/s/312787703196/scratchpad/part_{open,closed,findings,unreg}.jsonl`
- `scratchpad/session_2026-12-2*/` (`issues.jsonl`, `spot-repairs.jsonl`, `refusals.jsonl`, `critic-report.md`,
  `qc-report.md`, `work/` = the loading scripts each run wrote), `sessions/session_2026-12-2*.md`
- the code: `scripts/`, `.claude/`, `skills/`, `governance/*.yaml`, `schemas/`

## How to work
- Read the code before asserting anything about it. Many problems in the register are already fixed by the repair
  sessions: check the current code, do not infer from the register's status.
- Running code: copy the database to your own file under `/tmp/claude-0/s/312787703196/scratchpad/` and set
  `GUIDEBOOK_DB_PATH` inline on every call. Do not run anything that writes to the repository other than your own
  output file(s). No commits, no pushes, no network research, no subagents.
- Cite code as `path:line` and items by id. Say what you did not read or could not verify.
