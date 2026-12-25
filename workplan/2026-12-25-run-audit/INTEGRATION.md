# Integration of the pull-request audit and the coordination session

The owner, 2026-12-25: "pull in from meta-audit and coordination session. you are now responsible for integrating
those with the work being performed in this session".

Sessions: meta-audit `session_01Ub36iLYNWt5iQi8vJrZ6TY` (branch `claude/zealous-knuth-ejvw7k`, not yet pushed
when this was written); coordination `session_01Ub36iPZwcXHwLF5MxvSCQS` (starts research runs, does all merging).
Both were asked on 2026-12-25 for their pending work; no reply when this was written.

## The owner's instruction that now governs (2026-12-25)

"you supersedes the coordination session now. research runs are now completed and no more scheduled to run. these
open sessions will all complete their assigned tasks to utmost degree and then you will collate orchestrate unify
using fable all work then complete all to merge"

Read as: this session takes over orchestration and merging; run 16, already under way, is the last run; the other
open sessions finish and leave their pull requests unmerged; a Fable pass unifies; then everything is merged.
`[ASSUMPTION: "these open sessions" are the three on this repository (run 16, the former coordination session, the
meta-audit); the other open sessions are on another repository]`. No scheduled task was enabled (checked).
To do: enter the instruction in `references/project-standards.md` after #325 merges. It supersedes the answer of
2026-12-24 giving merging to the coordination session.

| Session | Asked for | Returns |
|---|---|---|
| Run 16 `session_01Ub36iP8rjcV2Qb31LPcshU` | finish, one pull request, unmerged | done (04:41 UTC): #326, tests queued; no file in common with this work. Its adjudicator's repairs (`data_20261225043219`, `...043221`, two hand-changed cells of lead REF-01217) have had no critic, and no later run will read them: give them to the Fable pass |
| Coordination `session_01Ub36iPZwcXHwLF5MxvSCQS` | no new runs, no merging, finish its own tasks, handover | holding (04:32 UTC): #325 open and unmerged, mine to merge; preparing the owner-address check as a pull request, then the handover |
| Meta-audit `session_01Ub36iLYNWt5iQi8vJrZ6TY` | finish corrections, own pull request, unmerged, reports committed | pending |

## Coordination session's handover (2026-12-25 04:45 UTC)

- #325: the two ledger entries, and a new **blocking** check `scripts/audit/personal_address_audit.py` (fails when a
  diff adds a committer's personal address, read from git and never printed; `--redact` cleans session logs),
  registered in `governance/check-registry.yaml`. Run it on every branch merged after it.
- Its merge procedure, which this session takes over: compare the pull request's database with `main`'s (no row
  deleted, no source retyped or regraded, foreign keys and integrity), trial merge and `scripts/preflight.sh`, all CI
  green, merge commit. Then rename the finished session "(CLOSED) ..." and archive it (the owner's instruction,
  entered by #325). Its own child sessions are done; run 16's is mine to close after #326 merges.
- Cancelled: the repair session planned after run 18. GAP-990 is carried by `PLAN.md` P-5.
- Advisory failures on untouched `main`, for the Fable pass: `test_db_amend_writers` (two cases); `test_saturation`
  raises inside `insert_term` in `db.py`.
- Stale: the rulings guide still shows OD-92 as open, though the answers restored by #323 settle it.
- Still the owner's: OD-177 to OD-182, and whether to remove the address already on `main`.

## Lessons the coordination session sent (2026-12-25 04:50 UTC), for the Fable pass to check

Its logs are on `claude/sweet-pasteur-hcwmnz` at `0e25e80b` (part of #325):
`transcripts/harness_e6189494/` and `scratchpad/session_2026-12-23-research-routine-plan/commands.jsonl`.

1. Restoring a ruling, search every branch for later statements (#323 did not).
2. A claim carried across a context compaction was false; re-check such claims.
3. Standing items were hand-copied into each run's brief; they belong in `research-run.md`.
4. The before-merge database comparison has no home in the repository.
5. A mechanical check works for the owner's address where an instruction did not (#325).
6. Waste: the stop hook asking for log commits; automatic pull-request subscription; session calls returning whole
   records.
7. After a merge GitHub removes the branch and the next force-with-lease push is refused as stale.
8. Before archiving a session that reports unpushed work, check its last commit is on `main`.

## From the meta-audit's critic (read from its event history)

| Point | Effect on this work |
|---|---|
| Three unmerged branches hold work, one with an owner statement of 2026-12-14 that is not on `main` (checked) | `PLAN.md` list (c) marked not to be applied; the coordination session asked to hold its branch work |
| Translations marked reviewed in bulk, with one reason repeated over hundreds of rows | Checked: runs 1 to 13 each committed their reviewers' reports; a script copied the verdicts in. The run instruction now forbids the script writing its own reason (`PLAN.md` P-1). Not closed: a translation a report does not mention counts as accepted, and the mark does not name the report |
| No required status checks on `main`; six pull requests merged with failing checks | A repository setting, the owner's to change |
| CI: tests job cannot run one file under Python 3.11; `pymupdf` missing; three push runs cancelled | With the meta-audit (it reports the fixes made, not yet seen) |
| Repository grows about 160 MB a day, mostly transcripts, and is public | The owner's to decide |
| 1,716 figures marked verified name no reader's report | `PLAN.md` P-5 stops new ones; re-reading the old ones is data work for later |

## From the coordination session (its history and its reply of 2026-12-25 04:28 UTC)

- It goes on starting research runs and doing all merging. It will merge this work's pull request after research
  run 16 is merged and before run 17 starts.
- It is adding the 2026-12-14 statement to the ledger itself (#325, open when this was written), with the owner's
  instruction on closing finished sessions. Nothing from the old branches is being landed.
- Planned by it: a repair session after run 18. GAP-990 drops out of it if `PLAN.md` P-5 ships here. A check that
  reads the owner's address from git, so that no session types it, stays with it.
- Unanswered by the owner: OD-177 to OD-182, and whether to remove the owner's e-mail address from current files
  on `main`. Highest number registered: OD-182.
- Faults it noted that are not in the register (check before filing): run 15's adjudicator ran two web searches with
  no written plan; one adjudicated row of run 15 was corrected and not read again, and stands preliminary; several
  sessions typed part of the owner's address while checking for it; the stop hook asks every turn for a commit the
  project rules refuse.

## Where things stand after the merges (2026-12-25, about 07:00 UTC)

**Done.** #325, #326, #327 and #328 are merged into `main` (head `a04d5038`). Research run 16, the pull-request audit
and the former coordinating session are renamed "(CLOSED) ..." and archived. No research run is scheduled.
`scripts/fix_stop_hook_loop.sh` is removed (owner's delegation; ledger).

**Not merged.** #329 (coverage dashboard), opened by a session the owner started after the merge instruction. It
conflicts with `main`. Merging it waits for the owner or that session.

**Next, not started.** `UNIFIED.md` section 6 lists every outstanding item. The larger ones: owner answers of
5, 6 and 14 December that were never carried out (section 5, with the files they would delete), the answers to
OD-92, 99 and 100 not built into the engine, and the data repairs in `PLAN.md` list (a).

**Open for the owner.** OD-177 to OD-182 (grading); OD-183 (does `multilingual-research` stay); whether to remove the
owner's e-mail address from files and history already on `main`; required status checks on `main` (a repository
setting); the five proposals in `PLAN.md` (b), not yet registered.
