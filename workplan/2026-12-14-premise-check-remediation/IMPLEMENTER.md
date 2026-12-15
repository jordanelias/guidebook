# Implementer brief (common to every batch of PR-1)

You are an Opus-class implementer for one batch of `PLAN.md` in this folder. Read, in order: `/home/user/guidebook/CLAUDE.md`
in full (it binds you; §8 minimal code; rule 3 migrations only; rule 4 sweep every caller, views and skills included;
rule 5 one home per fact; rule 7a no hand-typed counts; rule 10), `PLAN.md` §1 (the register rows of your items) and §2
(your items' smallest change), and `governance/owner-rulings-guide.md` §4 for any ruling your item cites. The plan is a
model's work: **verify each item yourself against the code before changing it, and if it is wrong, say so and do not build
it.**

Rules for the work:
- Only your batch's items and files. Another batch may be editing other files at the same time. Do not touch `PLAN.md`,
  the ledger, `data/guidebook.db` (except by applying your own migration below), or anything under `scratchpad/` and
  `transcripts/`.
- Smallest change that closes the defect, by §8's order. No new check, script, table or flag unless the plan names it
  and says what reads it. A new refusal speaks in plain English, names the ruling or rule behind it, and says what to do
  instead (the owner reads these).
- Every behavioural change has a test that **goes red without the change**: extend the existing test file the plan names;
  run it before your change (red where it should be), after (green). Report both. Run only the tests of your area plus
  `python3 scripts/run_checks.py --selftest` after any rename or registry edit. Do not run the full suite or the preflight.
- Schema change: new `scripts/migrations/NNN_slug.sql` (NNN = the next number at your turn: `ls scripts/migrations`),
  bump `user_version`, apply with the project's own route (`python3 scripts/migrate_db.py`) on a scratch copy first
  (`GUIDEBOOK_DB_PATH` inline on every call), verify `python3 scripts/migrate_db.py --rebuild /tmp/…/rebuilt.db`
  reproduces the same schema and row counts, then apply to the canonical `data/guidebook.db`. A column a committed data
  migration INSERTs can be dropped only by a schema migration ordered after every one of them (`-- AFTER_DATA:`; grep
  `scripts/migrations/data_*` first).
- Never write research rows or edit live data rows: data repairs are PR-2.
- No commits, no pushes, no PR. Leave your changes in the working tree.

Reply (≤ 300 words): per item: built / refused (why) / already fixed; the files changed; for each test the red-then-green
result; any caller you found by sweep and changed; anything you could not do or verify.

## Rebuild addendum, 2026-12-15 (owner: "Yes, rebuild PR-1 now")

- The earlier attempt was stopped; its changes are saved as a DRAFT patch at
  `scratchpad/123452ba-c155-51b1-a02e-50b204295f90/unfinished-pr1/` (`unfinished-pr1-tracked.patch`, and batch A's draft migration).
  It is unreviewed and was never tested as a whole. You may read it and reuse a hunk (`git apply --include=<path>` or by hand)
  only after you have re-read the hunk against the plan item and the current code. Do not trust it.
- `RECHECK-1.md`, `RECHECK-2.md`, `RECHECK-3.md` here re-derived every item on current main (after PR #266). Where they say the
  plan's change must change, they win. Read the rows of your items first.
- New owner rulings since the plan: OD-96 answered (a code-only answer is `stated`, at its tier's marker); OD-143 answered (the
  countries named in its ledger entry admitted and scoped out: a data item for the data PR, not yours); the delegated resolution of OD-146's remainder
  is in the ledger (its own check is pending, so build F14's Co-1 refusal only as that resolution states it). `main` stands where
  this session's records differ from it (owner, 2026-12-15).
- The branch is `claude/friendly-goodall-x10bb7`, equal to main plus session records. Leave your work uncommitted in the tree for
  the orchestrator to review; a migration you add is also applied to `data/guidebook.db` by `migrate_db.py` (verify first with
  `--rebuild`). Run `git status` before you start: another batch may be editing other files at the same time.
