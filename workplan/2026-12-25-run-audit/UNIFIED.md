# The four open pull requests, read together, and the plan to merge them

Written 2026-12-25 by a Fable instance for the orchestrating session, on the owner's instruction of that day ("you
supersedes the coordination session now ... collate orchestrate unify using fable all work then complete all to
merge"). Read against `origin/main` at `bb01f792`, #325 at `0e25e80b`, #326 at `22e62a60`, #327 at `246ea200`,
#328 at `bdb20d0b`. If any of these has moved, re-check before acting. Counts are given as the command that
computes them; where a number is printed beside one, re-run rather than trust it.

## 1. Verdict

**All four can be merged. Nothing in any of them is wrong enough to hold it back.** One conflict must be resolved
by hand (one file, between #325 and #327), and five small corrections go into #328 before it merges. No research
row is deleted, retyped or regraded by anything here.

What was checked, and what it showed:

- **All four merged together in a scratch copy pass the project's gate** (`scripts/run_checks.py --changed-from
  origin/main`: no blocking failure). The three tooling pull requests merged without run 16 also pass. The two tests
  that were failing on `main` (`test_db_amend_writers`, `test_saturation`) pass once #327 is in.
- **Run 16's database (#326)** against `main`'s: same schema, no row deleted in any table, no source's tier or type
  changed (the one changed source row, REF-01070, changed only its mining status), integrity and foreign keys
  clean, and a rebuild from the migrations reproduces it row for row (`migration_reproducibility_deep`: pass).
- **Run 16's repairs that no critic had read** (the last two migrations and the two cells of REF-01217 changed by
  hand): read here against the saved sources. **No wrong figure, quote or attribution found.** Three notes for a
  later reader are in section 3.
- **The new check on personal addresses (#325)** works: it reads one personal address from git, does not mistake
  the GitHub user name or a file path for it, and passes over everything the four pull requests add.

The gravest things found are not in the pull requests but beside them:

1. **The owner statement of 2026-12-14 is restored twice, with two different readings** (#325 says it settles the
   question of the six skills; #327 says ask the owner, as OD-183). One copy must go. Kept: #327's.
2. **OD-183 is used twice.** #327 registers it (does `multilingual-research` stay?). #328's plan proposes OD-183 to
   OD-187 for five other questions. #328's become OD-184 to OD-188.
3. **Owner answers of 5, 6 and 14 December are recorded but mostly not carried out**, and the work that carried
   them out sits on three branches that can no longer be merged (section 5). This needs the owner's go-ahead on a
   list of deletions; it does not block the four merges.
4. **The owner's address is already in tracked files on `main`**, and in commit history. The new check stops new
   copies only. It sits in session logs and in three retrieval manifests; no command is given here that would
   need the address typed. Whether to remove what is there is the owner's (section 6).

## 2. Merge order

Merge commits, not squash. After each merge, read `main`'s CI once (`gh api
repos/jordanelias/guidebook/commits/<sha>/check-runs`); do not subscribe to any pull request (CLAUDE.md rule 9).
Do every branch edit in a git worktree, never in the main working tree while another branch is checked out.

**Order: #327, then #325, then #326, then #328.** Why this order:

- #327 first, because until it is in, two merges to `main` close together cancel each other's CI run (the fault it
  fixes), and CI runs on a Python that cannot parse one test file.
- #325 second, so that its blocking address check is on `main` before the remaining two.
- #326 (the research rows) third. It depends on none of the tooling, it is the only one that carries the database
  file, and merging it before #328 means #328's last CI run tests against the final rows (the tests copy the live
  database).
- #328 last, because it must take a commit in any case (this file, and the corrections below).

Tooling and research rows stay in separate pull requests (rule 10): #326 holds rows only, the other three hold none.

### Step 1. Merge #327 as it stands

No fix first. CI is green and it merges cleanly onto `main`.

### Step 2. #325: resolve one conflict, then merge

After step 1, #325 conflicts with `main` in `references/project-standards.md` and nowhere else. Both pull requests
appended the same owner statement at the end of the file.

Resolution: keep `main`'s text whole (that is #327's restoration, its OD-183 registration and its status lines),
drop #325's own copy of the statement and its introduction headed "Restored 2026-12-25 (second)", and keep #325's
one other entry (the instruction to rename finished sessions "(CLOSED)") at the very end, copied by command from
#325's own file, not retyped (it quotes the owner).

```
git worktree add <scratch>/w325 origin/claude/sweet-pasteur-hcwmnz
cd <scratch>/w325 && git checkout -b claude/sweet-pasteur-hcwmnz --track origin/claude/sweet-pasteur-hcwmnz
git merge origin/main            # stops: conflict in references/project-standards.md only
git show origin/main:references/project-standards.md > references/project-standards.md
{ echo; git show origin/claude/sweet-pasteur-hcwmnz:references/project-standards.md \
    | awk '/^## Owner instruction 2026-12-25 — finished sessions/{p=1} p'; } >> references/project-standards.md
```

Then confirm, each must print the number shown:

```
grep -c '^## Owner statement 2026-12-14 — the scratchpad is exempt' references/project-standards.md   # 1
grep -c 'Restored 2026-12-25 (second)' references/project-standards.md                               # 0
grep -c '^<<<<<<<\|^=======$\|^>>>>>>>' references/project-standards.md                              # 0
grep -c '^## Owner instruction 2026-12-25 — finished sessions' references/project-standards.md        # 1
git diff --stat origin/main -- governance/check-registry.yaml scripts/audit/personal_address_audit.py   # both listed
```

`git add references/project-standards.md`, commit as
`governance: merge main, one copy of the 2026-12-14 owner statement kept [<date -u '+%Y-%m-%d %H:%M'>]`, run
`python3 scripts/run_checks.py --selftest` (must say PASS), push, wait for CI, merge.

Why #327's copy is the one kept: it says where the text was checked (the owner's own turn in that branch's
transcript), and it does not decide the open point between the answers of the 6th and the 14th but puts it to the
owner as OD-183. If the push to that branch is refused, open a new pull request from a new branch holding exactly
this result and close #325 unmerged, saying so in its place.

### Step 3. Merge #326 as it stands

No fix first. Before merging, in a throwaway worktree: `git merge origin/main` into its branch (clean) and run
`python3 scripts/audit/personal_address_audit.py --base origin/main` (passed here on the four together). Do not
push that merge; it is only the check the former coordinating session asked for on every branch merged after #325.

### Step 4. #328: merge `main` in, one commit of corrections, then merge

In the main working tree, on `claude/bold-gauss-fyrcfp`, after steps 1 to 3: `git fetch origin && git merge
origin/main` (clean in the trial). Then make these edits, all in one commit with this file.

**4a. Renumber #328's five proposed owner questions, OD-183 to OD-187, as OD-184 to OD-188.** OD-183 belongs to
#327's question. In these four files only, replace in this order so that no number is changed twice: `OD-187` by
`OD-188`, `OD-186` by `OD-187`, `OD-185` by `OD-186`, `OD-184` by `OD-185`, `OD-183` by `OD-184`:
`workplan/2026-12-25-run-audit/PLAN.md`, `AUDIT.md`, `CRITIC.md`, `handshake.json` (in the trial: 13, 5, 1 and 5
replacements). Then in `PLAN.md`, section "(b) Questions only the owner can answer", replace the two sentences
from "Highest number in use: OD-182" to "renumber these before they are put." by: "Highest number registered:
OD-183 (the pull-request audit, #327: does `multilingual-research` stay). The five below take OD-184 to OD-188 and
are not registered until they are put to the owner." Do not touch `references/project-standards.md` for this.

**4b. `governance/owner-rulings-guide.md`, the rows for questions 99 and 100.** #327 marked OD-92, OD-99 and
OD-100 as answered in the ledger and corrected the guide's row 92, but left rows 99 and 100 saying "Delegated".
Replace the second and third cells of each row (the first cell, with the bold number, stays):

- Row `**99** retrieved but identity unconfirmed`: second cell becomes `"⚠ for UNVERIFIED, and yes" (2026-12-06)`;
  third cell becomes `ANSWERED: the value of a source that was retrieved but is UNVERIFIED carries ⚠; "could not be
  retrieved" means no logged retrieval or the method `corroborated-not-retrieved`. Not yet built; until it is, the
  engine refuses the cell and names OD-99.`
- Row `**100** unretrievable, no route`: second cell becomes `"No: shown and listed, does not govern" (2026-12-06)`;
  third cell becomes `ANSWERED: a source that could not be retrieved and has no route is shown and listed and does
  not govern a value. Not yet built; until it is, the engine refuses the cell and names OD-100.`

Both quotations are the owner's words in the ledger entry "Owner answers 2026-12-06 (second set)", items 2 and 3.

**4c. `governance/glossary.md`, one line.** Replace
`a retrieved source stored UNVERIFIED for identity or edition — OD-99, REFERRED BACK TO THE OWNER.` by
`a retrieved source stored UNVERIFIED for identity or edition — OD-99, answered 2026-12-06 (it takes ⚠; not yet built).`

**4d. Record the owner's instruction of 2026-12-25 in the ledger** (`INTEGRATION.md` lists this as owed). Append
at the very end of `references/project-standards.md`:

```

## Owner instruction 2026-12-25 (second) — the run-audit session takes over orchestration and merging; no more research runs are scheduled

Said to the session that audited the research runs (<this session's own claude.ai link>), recorded on contact per `CLAUDE.md` rule 0. Quoted verbatim:

> "you supersedes the coordination session now. research runs are now completed and no more scheduled to run. these open sessions will all complete their assigned tasks to utmost degree and then you will collate orchestrate unify using fable all work then complete all to merge"

Readings, each the recorder's and unratified:
- [ASSUMPTION: "these open sessions" are the three then open on this repository: research run 16, the former coordinating session, and the pull-request audit.]
- [ASSUMPTION: run 16, under way when this was said, is the last run; `.claude/commands/research-run.md` stays as the instruction for a run if the owner orders one.]

SUPERSEDES: "Owner statement 2026-12-24 (third)" as to which session orchestrates and merges (the words "this session" there named the former coordinating session); "Owner answers 2026-12-24" as to research runs once an hour.
CONDITION: any session asked to start a research run or to merge.
ACTION: No research run is started unless the owner orders it. The session named above merges the open pull requests, in the order of `workplan/2026-12-25-run-audit/UNIFIED.md`.
DATE: 2026-12-25 — owner instruction, in session.
```

**4e. Checks for this commit** (each passed in the trial with exactly these edits):

```
python3 scripts/audit/owner_rulings_guide_audit.py      # PASS (it warns that the guide is older than the ledger: expected)
python3 scripts/audit/supersession_backpointer_audit.py # VERDICT: PASS
python3 scripts/run_checks.py --selftest                # SELFTEST: PASS
python3 scripts/audit/personal_address_audit.py --base origin/main   # exit 0; if it names a session log, run it again with --redact
scripts/preflight.sh
```

Expected advisory failures, all on `main` before any of this: `skill_vocabulary_audit`, `retired_vocabulary`. A
blocking failure, or any other advisory one on a tooling-only diff, means stop and report. Commit as
`governance: unified plan, owner questions renumbered, two answered questions marked in the guide, the 2026-12-25 instruction recorded [<timestamp>]`,
push (not `[skip ci]`), wait for CI, merge.

### Step 5. After the last merge

- `git fetch origin && git log -1 origin/main`, and read `main`'s CI once.
- Close the finished sessions as the owner instructed (rename "(CLOSED) <name>", archive): run 16
  (`session_01Ub36iP8rjcV2Qb31LPcshU`), the former coordinating session (`session_01Ub36iPZwcXHwLF5MxvSCQS`), the
  pull-request audit (`session_01Ub36iLYNWt5iQi8vJrZ6TY`). **Before archiving each, check that its branch's last
  commit is on `main`**: `git merge-base --is-ancestor origin/<branch> origin/main && echo on-main`. If GitHub has
  already removed the branch, use the head commit named at the top of this file.
- Delete no branch. Branch deletion is on the owner's list (section 5).

## 3. Each pull request, attacked

**#325 (ledger entries, address check).** Does what it says. The check takes the addresses from
`git log --format=%ae%n%ce`, drops machine addresses, and fails on any added line holding the part before the "@".
Tried here: it finds one personal address in the history at hand; it does not fire on the repository's GitHub
name, on `/home/user`, or on the owner's name written in words; it fails outright, saying so, when history holds no
personal address. Weak points, none blocking: it looks only at lines a change adds, so it says nothing about what
is already on `main`; a change that puts the address in a file through a rename with no added line is not seen. Its
copy of the 2026-12-14 statement is dropped in step 2.

**#326 (research run 16).** Rows only. Compared table by table with `main`: rows added in 30 tables, none deleted;
rows changed in six tables, each read: one source's mining status, one link's note, one candidate's note, two
gaps' and one conflict's wording, and six figures (two of run 15's rows corrected, four of this run's own). The
unread repairs, read here:

- The year of the lead REF-01217 emptied by hand: right. The British guidance names "Inclusive Mobility" on PDF
  pages 9 and 82 and gives no year either time (`retrieval-log/session_2026-12-06-visual-aids-wayfinding/a4994db43e55fd3b-full-text.txt`).
- The seven rows written in the repair (5329 to 5335): every quote stands in the saved text of its source; the
  participant numbers are there; the 2400 mm of row 5333 is in section 5.5.4, PDF page 62.
- The 50 dB rows (5278, 5282) marked as advice at second hand: right, the paper's words are "has suggested
  maintaining", and its references 26, 33 and 34 are the three works the rows now name.
- The French order taken out of run 15's row 5053: consistent with the row's own setting. The order itself is not
  in the repository and was not read here.
- The thirteen withdrawn links to the need for touch: all thirteen are rows about things seen (light alarms,
  screens, text messages); each keeps its links to deaf and deafblind people.
- The last migration only closes the critic's pass and records what was done with its findings; the nine findings
  left without a disposition are the ones the critic itself marked as having survived or not attacked.

Three notes, none a reason to hold the merge: (1) row 5279 (69 dB) is still typed as a measurement at first hand,
though it comes from the same sentence and the same three works as row 5278, now typed "untraced"; the adjudicator
chose this on purpose; both rows are preliminary. (2) Five other rows of the same report (5171, 5172, 5173, 5178,
5185) still carry the need for touch; they describe barriers, not remedies, so the adjudicator's reason does not
plainly reach them, but they deserve the same look. (3) GAP-1006 gives a stud's width of "about 25 mm at the foot";
the critic read the same drawing (figure 2, PDF page 19) as the top. The drawing does not settle it at the saved
resolution. It is wording in a gap, not a recorded value; read the drawing again when a parameter is made for it.

**#327 (pull-request audit).** Does what it says. Seen here: the three red tests pass; the registry self-test
passes; CI on its head is green. Left undone inside its own scope: the guide's rows 99 and 100 and one glossary
line (step 4b, 4c). To know: the session a check examines when `scratchpad/CURRENT` is absent is now the session of
the newest data migration in the database, so every later tooling pull request re-examines run 16; the owner's
answer of 2026-12-05 said "the changeset's" migrations; the function says this itself. It deletes
`requirements.txt`; the only mentions left are in dated workplans. Not seen here: how GitHub behaves with the new
concurrency setting.

**#328 (run audit).** Does what it says. Its tests pass on `main`'s database and on run 16's. The change that a
figure may be recorded with no group rests on the owner's answer of 2026-12-06 (item 4) and on the guide's "Refuse
evidence lacking a classification? No"; nothing later contradicts it. Points: the OD numbers (step 4a); it edits one
sentence of `governance/owner-browser.yaml`, a file the owner ordered deleted on 2026-12-06 (harmless, listed in
section 5); most of its changes to the run instruction serve research runs, which are no longer scheduled
(harmless; they stand for any run the owner orders); `workplan/pipeline-state-graph/machines.yaml` still describes
the two refusals it removes, but that instrument is in no check and already reports failures on `main`
(`python3 workplan/pipeline-state-graph/build_graph.py --check | tail -1`), so nothing is done about it here.

## 4. Collisions between the pull requests

| What | Between | Kind | Settled by |
|---|---|---|---|
| End of `references/project-standards.md` | #325, #327 | text conflict, the only one in any order tried | step 2 |
| The 2026-12-14 statement restored twice, read two ways | #325, #327 | same fact in two homes; two rules that disagree | step 2: #327's kept |
| OD-183 | #327 registers it; #328 proposes it for another question | number used twice | step 4a |
| `governance/check-registry.yaml` | #325 and #327 each add a check | merges cleanly; self-test passes on the result | nothing |
| `scripts/tests/test_db_amend_writers.py`, `test_db_integrity.py` | #327, #328 | merge cleanly; the file passes whole on the result | nothing |
| Tests T126-29 and T126-34 | #328's plan says they are red and not to be touched; #327 mends them | prose overtaken | nothing: both pass once merged; the plan's sentence is history |
| Guide rows 99 and 100, glossary line on OD-99 | #327's ledger entry makes them false | prose made false | step 4b, 4c |
| `INTEGRATION.md` says the coordinating session goes on starting runs and merging | the owner's instruction of 2026-12-25 | overtaken | step 4d records the instruction; the dated note is left as written |
| A test one adds that another's code fails | any pair | looked for | none found: both merged trees pass |

Trial merges were made in both orders for every pair, and for the four together.

## 5. The stranded branches

None of the three can be merged: each is hundreds of commits behind `main`, and two carry an old copy of the
database file. Nothing is taken from them by this plan. What they hold, read against what is on `main` after #325
and #327 and against later owner statements:

**`ccr-ca753641-j4c63c`** (one commit, 2026-12-04): adds one note to GAP-393 about tests failing after a merge that
day. The tests it names have since changed and pass; the note is out of date. Nothing to carry.

**`claude/awesome-carson-357pna`** (28 commits, 5 and 6 December): carried out the owner's answers of those two
days. The answers themselves are on `main` (restored by #323); the work is not. Read against later statements:

- Overruled since, do not redo: deleting the 17 country rows (answer of the 5th, item 5; the owner's answer of
  2026-12-14, OD-143, admits those countries and scopes them out). Deriving the examined session from the newest
  source row (#327 now derives it from the newest data migration). Stripping stale steps from `session-consolidator`
  (the second set of the 6th, item 6, retires the skill).
- Waits on OD-183: retiring `multilingual-research` (the 6th, item 1; the statement of the 14th says adjudicate).
- Still stands, not done on `main`, to be done afresh from `main` in tooling pull requests: the scratchpad naming
  text; CODEOWNERS for `.claude/` and `skills/`; research contract R2 "depth 1 per pass"; the three `description:`
  lines for `adversarial-research`, `integrity-protocol`, `voice-style`; demoting `doctrine_recheck`; and the
  deletions listed below.
- The order of work the owner adopted on the 6th, `workplan/2026-12-06-fable-plan.md`, and the audit behind it
  exist only on this branch. `main`'s ledger names a file `main` does not have. Restore both word for word in the
  next governance change (an addition, not a deletion), with a line saying they are of 6 December.

**`claude/awesome-maxwell-5fgbe2`** (20 commits, 14 December): carried out the owner's five answers of that day.

- Item 1 (scratchpad exempt from the retired-vocabulary check): already on `main`.
- Item 3 (a corrected project-instructions file, v10_15) and item 4 (the retired status `VERIFIED-WITH-CORRECTION`
  in `references/*-verified-sources.json`; count: `grep -c VERIFIED-WITH-CORRECTION references/*-verified-sources.json`):
  ordered, not on `main`; to be done afresh.
- Item 5 (distil the glossary): the branch's short glossary was cut from the glossary of 14 December; `main`'s has
  taken eleven days of rulings since. Redo from `main`'s, do not take the branch's.
- Item 2 (six skills adjudicated): that session judged `citation-verifier` and `session-consolidator` superseded
  (delete), rewrote `integrity-protocol` and `multilingual-research`, and folded `functional-deficit-researcher`
  and `gap-driven-mining` into the latter. These are that session's judgments, unratified; the one that differs
  from the owner's answer of the 6th is OD-183.
- Four decisions made by an Opus instance under delegation and numbered OD-136 to OD-139 on that branch: not on
  `main`, where those numbers mean other questions. Their substance (which test of eligibility is authoritative;
  leave the other old status words in the catalogues; keep a translation of a retired figure; two sources given a
  recorded "no DOI found") should be read once and either recorded under new numbers or dropped.

`scripts/stranded_branches.py` (from #327) also lists two older branches with commits past their merged pull
requests: `claude/accessible-circulation-research-b0flk1` (#128) and `claude/research-capability-status-fxoybg`
(#136). Not read here.

**For the owner's approval before anything is deleted** (nothing in this plan deletes any of it):

| What | On whose word | Note |
|---|---|---|
| `references/toc.md`, `references/connections/`, other prior-version reference files with no caller | owner, 2026-12-05, item 4 | list them first: `git ls-files references/connections references/toc.md` |
| `references/fdr/` | owner, 2026-12-06, item 2 | |
| `references/standards-supersession-tracker.md`; blocks of `references/standards-registry.md` for scoped-out countries | owner, 2026-12-06, items 3 and 4 | |
| `scripts/bootstrap.sh` and the paragraph that fetches it | owner, 2026-12-05, item 7 | CLAUDE.md section 7 names it |
| Old workplans and architecture files with no caller | owner, 2026-12-05, item 9 | list first |
| `skills/session-consolidator_SKILL.md` | owner, 2026-12-06 second set, item 6 | |
| `doctrine_recheck` check, its skill, `governance/doctrine-recheck.md` | owner, 2026-12-06 second set, item 7 (OD-107) | demote first, then delete |
| The owner browser: `scripts/generate/owner_browser_build.py`, `owner_browser.html`, `governance/owner-browser.yaml` | owner, 2026-12-06 second set, item 9 | #328 edits one sentence of the yaml |
| `skills/functional-deficit-researcher_SKILL.md` | owner, 2026-12-06, item 1; the 14th does not keep it either | whether its method is first folded elsewhere waits on OD-183 |
| `skills/citation-verifier_SKILL.md`, `skills/gap-driven-mining_SKILL.md` | a session's unratified judgment of 2026-12-14 | the owner said "adjudicate"; he has not seen the result |
| `skills/multilingual-research_SKILL.md` | OD-183 | open |
| The three stranded branches, the two older ones, and the merged branches | nobody yet | delete only after the two plan files are restored |
| Already inside the four pull requests, for his knowledge: `requirements.txt` (#327); two test cases, T018-05 and T078-22, that held the rule his answer of 2026-12-06 removed (#328) | | code, which the project's rules let a session delete |

## 6. Every outstanding item

Status: **done** (by a pull request or this pass); **now** (in the steps above); **later, data** (a research-side
change through the tools); **later, tooling** (a tooling-only change); **owner** (looked up in
`governance/owner-rulings-guide.md` and the ledger first; listed only where they leave it open).

| Item | Reported by | Status |
|---|---|---|
| Record the owner's instruction of 2026-12-25 in the ledger | `INTEGRATION.md` | now: step 4d |
| Run 16's last two migrations and two hand-changed cells unread by any critic | `INTEGRATION.md`, #326 | done: section 3; three notes carried to later, data |
| Run the address check on every branch merged after #325 | coordinating session | done for the four together; step 3 repeats it for #326; CI does it for #328 |
| Compare a pull request's database with `main`'s before merging; no home in the repository | coordinating session, lesson 4 | done for #326 here. No tool is built for it: no further research pull request is expected |
| Rename finished sessions "(CLOSED)" and archive; check the last commit is on `main` first | owner 2026-12-25; lessons 7 and 8 | now: step 5 |
| Repair session planned after run 18 | coordinating session | cancelled by it; GAP-990's cause is fixed by #328 |
| Two tests red on untouched `main` | coordinating session, #328 | done: #327 |
| Guide shows OD-92 as open | coordinating session | done: #327. Rows 99, 100 and one glossary line: now, step 4b, 4c |
| OD-92, OD-99, OD-100 answered on 2026-12-06, not built into the engine | #327 | later, tooling. Until then the engine refuses such a cell, which is safe |
| OD-107 answered (demote, then delete the doctrine recheck) | #327 | later, tooling; on the approval list |
| OD-177 to OD-182 (six grading questions from runs 12 to 15) | coordinating session, #326 | owner: registered, unanswered; the grades were left untouched |
| OD-183: does `multilingual-research` stay | #327 | owner. By rule 0 the later statement (the 14th) already points to keeping the rewritten skill, which is also the recorder's recommendation; he was not shown both answers together, so it is put to him once |
| #328's five proposed questions | #328 `PLAN.md` (b) | renumbered now (step 4a); not yet registered. Two concern how runs are sized and when a topic leaves the queue: hold them while no run is scheduled. Three still matter: units the vocabulary lacks (OD-186), whether a statement about a provision can be marked verified (OD-187), two sentences of `CLAUDE.md` section 7 and the list of agents (OD-188): owner |
| Remove the owner's address from files already on `main`, and from history | coordinating session, meta-audit | owner. It is in session logs and three retrieval manifests; history would have to be rewritten to remove it truly |
| No required status checks on `main`; six merges went in with failing checks | meta-audit | owner: a repository setting |
| The repository's growth, mostly transcripts, public | meta-audit | owner answered 2026-12-05, item 11: "Nothing now". With runs stopped the growth stops. Not asked again |
| CI could not run two test files; runs on `main` cancelled | meta-audit | done: #327 |
| Stranded commits listed at the start of a session | meta-audit; lesson 1 | done: #327 (`/orient`) |
| Stranded branches' content | meta-audit, #327 | section 5: nothing merged; restoration of two plan files later, tooling; deletions: owner |
| `skill_vocabulary_audit` failing | #327 | waits on OD-183 and the approval list (five of its seven files are skills listed there) |
| `retired_vocabulary`, `author_fidelity`, `scan_debt`, `verified_scan_integrity`, `code_value_identity_audit`, `citation_mining_backlog_t2` failing | #326, #327 | all fail on `main` too (the three run here on both databases do; run 16 lowers one count and, by adding two parameters, raises another). later, data, except `retired_vocabulary`: later, tooling |
| Translations marked reviewed in bulk; one a report does not mention counts as accepted; the mark names no report | meta-audit, #328 | the instruction now forbids a script writing its own reason (#328). The rest: later, tooling, not designed |
| Figures marked verified that name no reader's report (count: see `INTEGRATION.md`) | meta-audit | #328 stops new ones. Re-reading the old: later, data |
| A second writer on a stale scratch copy can write an old value back (GAP-065, GAP-359) | #328 | later, tooling; needs its own design. With no runs in parallel the risk is low |
| A place (`source_section`) changed after a reading does not unmark the figure | #328 | accepted limit, stated in `PLAN.md` P-5; nothing |
| #328's last corrections and rewritten tests not re-read by its critics | #328 | done in part: diff read here, tests pass on both databases; no fault found |
| `PLAN.md` list (a), items 1 to 11 (close register rows, group links added only to pass a refusal, two titles, short quotes, ungraded pairs, one candidate's slug, mislogged files, figures waiting on units, adjudicators' unread rows, unread repairs of earlier runs, three old locator rows) | #328 | later, data. Item 8 waits on OD-186 |
| `PLAN.md` list (c), owner answers not applied; "not to be applied until read against the 2026-12-14 statement" | #328 | read: section 5. Item 4 of the second set is done by #328 |
| Standing items copied by hand into each run's brief | coordinating session, lesson 3 | done in part by #328's run instruction; the rest is moot while no run is scheduled |
| A claim carried across a context compaction was false | coordinating session, lesson 2 | practice, no change |
| Waste: the stop hook asking for log commits; automatic pull-request subscription; session calls returning whole records | coordinating session, lesson 6 | the hook's sentence in `CLAUDE.md` is OD-188; the other two are outside the repository |
| Run 15's adjudicator ran two searches with no written plan | coordinating session | nothing: the instruction already forbids it |
| One adjudicated row of run 15 corrected and not read again | coordinating session | later, data: it stands preliminary |
| Sessions typed part of the owner's address while checking for it | coordinating session | done: #325's check reads it from git |
| National standard CSA/ASC B651:23 and the 2025 code not read (GAP-1009); occupational therapy thin (GAP-1010); deafblind people thin (GAP-1011) | #326 | later, data: recorded as gaps |
| The 50 dB of REF-01215 should decide nothing until its source is read | #326 | later, data: the lead is REF-01221; both rows are preliminary |
| `next-run` names two topics and REF-01083 to clear first | #326 | no run is scheduled: owner's to order |
| The state-graph instrument describes two refusals #328 removes, and fails on `main` already | this pass | nothing now; a candidate for the approval list if nobody reads it |
| `second-reader` agent not in `CLAUDE.md` section 1's list | #328 | part of OD-188 |

## 7. What was not checked

- Transcripts and command logs of the four pull requests, except run 16's own work files used in section 3.
- Run 16's first migration beyond this: every live quote of its two text sources was looked for in the saved text
  (eight are not found as typed, four at line-end hyphens, four taken from drawings). It had its own critic.
- The French order behind run 15's rows 4978, 4986, 5050 and 5053: not in the repository.
- The 25 mm of figure 2 (section 3, note 3).
- The stranded branches beyond their commit lists, their file lists, the ledger entries quoted and the one data
  migration. The two older stranded branches not at all.
- The meta-audit's three reports beyond their headings and the passages bearing on this plan.
- GitHub's settings, and how its CI behaves after #327; #328's CI was still running its tests job when this was
  written.
- `scripts/preflight.sh` itself and `run_checks.py --all`: the diff-scoped gate was run instead, twice. The clone
  was shallow and had no `scratchpad/CURRENT`.
- Whether pushing to another session's branch (step 2) is allowed from the orchestrating session.
