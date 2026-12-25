# Audit: recurring defects and escapes, PRs #246 to #324 (2026-11-25 to 2026-12-25)

Read-only audit. Sources: `/tmp/claude-0/s/499577264313/scratchpad/data/prs.json` and `runs.json`, `git` on `origin/main` (bb01f792),
the database at `origin/main:data/guidebook.db` opened read-only, and CI job logs fetched with `gh api` GET.
"Verified" means I ran the command beside the claim. "Inferred" is marked. Every count is followed by the command that
produces it; re-run rather than trust. `DB` below means
`git show origin/main:data/guidebook.db > /tmp/m.db; python3 -c "import sqlite3; c=sqlite3.connect('file:/tmp/m.db?mode=ro',uri=True); print(c.execute('''<SQL>''').fetchall())"`.

The register is `gaps` (category SW) with `gap_occurrences` and `gap_handfixes` and the view `v_issue_register` (migration 180, PR #284);
the plan is `workplan/2026-12-23-research-routine/PLAN.md`. For each finding I say whether it is registered or since repaired.

## Findings, worst first

### F1. Work done on a branch after its pull request merged never reaches main, and nothing notices

**Evidence (verified).** Three branches of this window carry commits made after their PR merged, none of them on main:

| Branch | PR merged | Stranded | What is in it |
|---|---|---|---|
| `claude/awesome-carson-357pna` | #258, 2026-12-05 23:00 UTC | 28 commits (25 not log-only) | Two sets of owner answers (2026-12-05, 2026-12-06) and the work they authorised: retiring two research skills, deleting `references/fdr/`, `sessions/LATEST`, `scripts/bootstrap.sh`, the context map, 19 scoped-out `lang_jur_map` pairs, a new verb `remove-lang-jur-pair` |
| `claude/awesome-maxwell-5fgbe2` | #263, 2026-12-14 03:47 UTC | 15 patch-distinct commits (14 not log-only) | An owner statement of 2026-12-14 ("Scratchpad is exempt. …", "Adjudicate whether these have been superseded …"), delegated resolutions numbered OD-136 to OD-139, deletion or rewrite of six skills |
| `ccr-ca753641-j4c63c` | #257, 2026-12-04 17:53 UTC | 1 commit, 8f725a45 | A data migration (`data_20261204175642_…sql`) recording follow-up gaps, and the database that holds them |

Commands: `for b in $(git branch -r | grep -v HEAD); do echo "$(git log -1 --format=%cs $b) $b $(git rev-list --count origin/main..$b) $(git cherry origin/main $b | grep -c '^+')"; done | sort`;
`git log --format='%h %cs %s' origin/main..origin/claude/awesome-carson-357pna`;
`git cat-file -e origin/main:scripts/migrations/data_20261204175642_2026-12-02-ccr-ca753641-j4c63c.sql` (fails);
`git grep -n 'Scratchpad is exempt' origin/main -- references governance` (no hit).

Consequences on main, each verified:
- `skills/multilingual-research_SKILL.md`, `functional-deficit-researcher`, `citation-verifier`, `gap-driven-mining`, `session-consolidator`, `references/fdr`, `sessions/LATEST` and `scripts/bootstrap.sh` are all still present (`git cat-file -e origin/main:<path>`), against owner answers of 2026-12-06 and 2026-12-14. Those skills are offered to every session.
- `skill_vocabulary_audit` has been red on main for the whole month, and on 2026-12-25 its 42 failing tokens are in exactly those six skills plus one token in `run-pipeline` (CI run 51713429358, Governance job log). The month-long advisory red is the visible symptom of the stranded work.
- OD numbers collided: the stranded branch's OD-136 is "the verification gate of the project instructions"; main's OD-136 is "how a determination is made", which CLAUDE.md section 6 cites (`git grep -n 'OD-136' origin/main -- references/project-standards.md | head -3`; `git diff origin/main...origin/claude/awesome-maxwell-5fgbe2 -- references/project-standards.md`).
- The context map was deleted on the stranded branch on 2026-12-06 (6725fcf6) and then regenerated on main until it was deleted again by #310 on 2026-12-24: `git log origin/main --since=2026-12-06 --no-merges --format=%h -- governance/context-map.yaml | wc -l` prints 46.

**Why no PR addressed it.** #323 restored the text of the 2026-12-05/06 answers only and says "No action they list is carried out here". The 2026-12-14 statement, the stranded migration and the other two branches are untouched. CLAUDE.md section 7 names the trap ("goes stale when your PR merges mid-session") in prose only.
**Registered?** No (`DB`: `select gap_id from gaps where description like '%never reached main%' or description like '%stranded%' or description like '%after the pull request%merged%'` returns nothing).
**Consequence for the guidebook.** Rule 0 fails silently: an owner ruling that exists only on a dead branch binds nobody, and sessions keep loading skills the owner retired.

### F2. CI does not run the checks that pull-request texts report as passing, and "advisory, red on main too" hides it

All verified in CI logs unless marked.

1. **The two session-scoped research checks skip on every research pull request.** `adversarial_pass_recorded` and `search_log_completeness` print `no sessions/CURRENT pointer — session-scoped check skipped`. Their pointer is `scratchpad/CURRENT` (`governance/check-registry.yaml`, `session_pointer: CURRENT`), which commit 7bcec752 (PR #258, 2026-12-05) made untracked (`.gitignore:62`). Sampled runs: research-run PRs of 2026-12-23 06:40, 12-24 08:21, 15:27, 22:59 and 12-25 03:35 (run 51718096349) all show both as `[SKIP]`. Command: `gh api repos/jordanelias/guidebook/actions/jobs/<id>/logs | grep '\[SKIP\]'`. The registry note says the first "promotes to blocking once the first research batch closes a recorded pass"; it cannot, since it never runs.
2. **Two test files cannot execute in CI at all.** `scripts/tests/test_assess_cell_pilot.py:1854` is a `SyntaxError` under the Tests job's Python 3.11 (`f-string expression part cannot include a backslash`); the line arrived in 263baa55 on 2026-11-25, and the test is in the advisory failures of main on 2026-11-26, 12-24 and 12-25 (cause read on 12-25; inferred for the earlier dates). `scripts/tests/test_issue_register.py:305` imports `pymupdf`, which CI never installs (`ModuleNotFoundError`), so it has not run in CI since it was added in #284. PR #310 reports "Engine tests 306 cases … all pass": true locally on Python 3.13, never in CI.
   Cause: `.github/workflows/ci.yml` hand-types `python-version` (3.11 in seven jobs, 3.12 in three) and a `pip install` line per job, some from `requirements.txt` (pydantic, PyYAML only). The registry's `batteries: deps:` is declared "the one home of the dependency list" and `.claude/hooks/ensure-deps.sh` already derives from it. CLAUDE.md section 1 tells sessions never to install `requirements.txt`. A second home drifted.
3. **Advisory failures are normalised.** 56 of 89 registered checks are advisory, and 18 of 19 tests (`git show origin/main:governance/check-registry.yaml | python3 -c "import sys,yaml,collections; print(collections.Counter(c['level'] for c in yaml.safe_load(sys.stdin)['checks']))"`). 54 of 79 PR bodies report advisory failures left red; 31 excuse them as red on main or corpus-wide (regex over `prs.json` bodies). `skill_vocabulary_audit`, `retired_vocabulary`, `verified_scan_integrity` and `scan_debt` were red on main on 2026-11-26 and still red on 12-25 (runs 45729150515, 51713429358, 51718096349). `author_fidelity`, the check for the project's named worst failure (CLAUDE.md 5c), has reported "7 with a name or title absent" since at least 2026-12-23 (PLAN.md section 1; #284 "not in this session's scope"; run 51718096349).
4. **Blocking failures do not block.** Six merges landed with a failed blocking job (#257, #259, #260, #261, #262, #265: `test_db_integrity` or `research_dod_session`), and main was red from 2026-12-07 to 12-14. Nine PRs merged before their head's CI had finished (#247, #249, #254, #256, #257, #265, #270, #273, #275; compare `merged` with the latest `head_checks[].completed` in `prs.json`). The active ruleset has no required status checks (`gh api repos/jordanelias/guidebook/branches/main --jq .protection`). #269's final push was `[skip ci]`, so its head has no result (rule 9 forbids this).

**Why no PR addressed it.** Each PR compares its advisory reds with main and stops there. GAP-095 (open since 2026-11-06, P2) registers "advisory failures no session has diagnosed … teaches the reader to ignore all of them"; its remedy was never carried out. The CI-environment causes and the CURRENT skip are **not registered** (`DB`: `select count(*) from gaps where description like '%f-string%' or description like '%session_pointer%'` is 0).
**Consequence.** Since 2026-12-05 no CI run has checked that a research batch had an adversarial pass or that its searches were witnessed; the engine's tests have not run in CI for a month. The owner "reads CI on GitHub" (rule 9) and sees green.

### F3. Verification is a fixed-size sample over a volume that grew twentyfold, and repairs are certified by their author

**Evidence (verified).**
- 4,599 of 5,044 figure rows were written between 2026-12-23 and 12-25 (`DB`: `select sum(created_at>='2026-12-23'), count(*) from source_value_extractions`). Rows per run rose from 225 (run 1) to 616 (run 12) (`select created_by_session,count(*) from source_value_extractions where created_at>='2026-12-23' group by 1`).
- Sustained critic findings per run stayed flat: 17, 20, 18, 18, 16, 16, 16, 16, 13, 18, 15, 13, 14, 9, 10 for runs 1 to 15 (`select pass_id,sum(verdict='SUSTAINED') from adversarial_findings group by 1`, passes 22 to 40 less the repair passes). The same subjects are sustained run after run: figures a source only repeats counted as its own (findings 604, 605, 650, 652, 676, 723, 843), figures filed under the wrong parameter (537, 610, 728, 768, 849), figures of a payload with no row (549, 612, 654, 770, 850), harm marks missed (543, 623, 656, 721, 783, 790), population grades and their notes, tier.
- When a repair session read every figure of a set instead of a sample, #321 reports that of 318 figures marked verified "about a third had a fault, nearly always a condition or exception left out of the setting" (PR text; not re-derived by me).
- "Verified" was stamped by loading scripts copied from run to run (findings 697, 716, 788) until #320. Of 2,373 live figures marked verified and written since 2026-12-23, 1,716 name no reader's report on the row; in runs 14 and 15, after #320, all 380 do (`select created_by_session, sum(notes glob '*scratchpad/*.json*'), count(*) from source_value_extractions where retired_at is null and extraction_status='verified' and created_at>='2026-12-23' group by 1`). Whether a report exists elsewhere for the 1,716 cannot be read from the database (inference: some do, since #321 treated only 318 as unread).
- Repairs are self-certified: 282 of 285 REPAIRED findings in the window were disposed by the session they were raised against, each pass pointing all of them at one migration file. #299 found "fourteen repairs had left some rows behind" among 99 findings. 17 PR bodies state that the repairs were read by no second critic (#281, #283, #284, #287 to #289, #295, #309, #313 to #315, #317, #318, #320 to #322, #324).
- The same holds for repair code: #284 and #289 each passed their checks and one critic; the later review (#298) found eight faults in them, among them a queue that marked a country searched when nobody had looked.

**Why no PR addressed it.** Each run repairs its own sustained findings; each repair session fixes the classes with the highest counts (#310 the repeated figures, #320 the verified stamp). No PR compares the critic's reach with the volume written.
**Registered?** Partly: GAP-771 (open) records that REPAIRED can name any older migration; the verified stamp is repaired going forward (#320); the 1,716 earlier rows and the falling sample fraction are not registered.
**Consequence.** Most figures in the book's evidence base carry a status that, for runs 1 to 13, did not mean a second reader. A setting that omits an exception makes a figure look to hold more widely than it does, which is exactly what a reader of the rendered page would be misled by.

### F4. Tests use the live database as their fixture, so research rows keep breaking them

**Evidence (verified from PR texts and code).** `scripts/tests/test_run_pipeline_refusals.py:80` copies `data/guidebook.db` and picks live rows (`_live_full`, `SKIPPED-NO-FIXTURE`); 9 test files do the same (`git grep -c '_live_\|live row\|live data' origin/main -- scripts/tests`). Episodes repaired one at a time: 00884b8a, 67ab5c9a, 18267acf (#263); #269 (two tests "read retired rows as live", fixed inside a data PR); #280 T7; #283 to #284 (`test_assess_cell_pilot` crashes on provision rows); 48e70c8a (#286, again inside a data PR); #289 ("tests broken by run 3's rows. There were three, not two"); #320 (GAP-896, a fixture counted withdrawn figures). At the head of #320, `test_db_amend_writers` was red in CI again.
**Why no PR addressed it.** Each fix corrects the assumption that just broke. #280 moved one fixture off live data; the others still read it.
**Registered?** Instances only (GAP-661, GAP-738, GAP-896, all closed fixed). The class is not.
**Consequence.** Indirect: red tests that are "the data's fault" train sessions to discount red tests on the writers, which are the only thing between a wrong call and a wrong row.

### F5. The register counts recurrences of "right refusals" and then hides them

**Evidence (verified).** 51 closed register rows have occurrences after closure, 514 in total; 8 rows closed as "not a fault" account for 279 of them (`DB`: `select count(*),sum(since_closed) from v_issue_register where status='CLOSED-INVALID' and since_closed>=5`). GAP-581 (a naming flag misused) recurred 79 times in 9 later sessions; GAP-645 (one dead address) was fetched 41 more times in 9 later sessions. `db.py issues --open` lists open rows and fixed rows that came back, not these (`scripts/db.py`, `print_issues`: `OR (status = 'CLOSED-FIXED' AND since_closed > 0)`). Refusals per run did not fall: 128, 192, 52, 233, 52, 49, 24, 63, 215, 107, 78, 68, 65, 111, 39 (`select occurred_in_session,count(*) from gap_occurrences where occurred_in_session like '%research-run%' group by 1`). Status is also used loosely: GAP-867 is CLOSED-FIXED with the resolution "A right refusal" and 134 later occurrences.
**Why no PR addressed it.** PLAN.md section 3 says "If it keeps recurring, the count shows a tool or instruction that invites the mistake", but repair sessions read open rows only.
**Registered?** By construction it is in the register; nothing surfaces it.
**Consequence.** Cost and noise rather than a wrong figure: a third of a run's calls can be refusals it has met before.

### F6. Pointers held as text are checked when written, not when shipped

**Evidence (verified).** 24 findings disposed REPAIRED name migration files that are not on main and never were (`data_20261206233548…`, `data_20261207004155…`, `data_20261207013257…`): `dispose-adversarial-finding` checks the path exists in the working tree, and the three parallel batches #259 to #261 were renumbered and their migrations regenerated on merge (660327fc, 7c1bdeea). The same renumbering left 40 translations pointing at the wrong rows, repaired by hand in #266. Command: list `disposition_ref` for REPAIRED findings and test each with `git cat-file -e origin/main:<ref>`.
**Since repaired?** The cause of renumbering is closed by rule (one research PR at a time, `.claude/commands/research-run.md`), and `translation_pointer_audit` now passes (0 of 3,396 live translations point at no row). The 24 dangling references remain and are **not registered**.
**Consequence.** Small: the record of what repaired a finding is unreadable for three passes.

### F7. Hand fixes: the loop works, with two residues

847 cells were changed by hand between 2026-12-23 and 12-25 (`select count(*) from gap_handfixes`); per run 108, 91, 33, 7, 77, 75, 52, 64, 30, 8, 40, 40, 33, 5, 0. The verbs trailed the fixes by one repair cycle each (#284, #310, #320; a figure's setting was set by hand 155 times before `correct-cell` reached it). **Since repaired, as designed**: runs 14 and 15 made 5 and 0. Residues: logging is voluntary (findings 665 and 774: 22 hand-set settings not in the log, a miscount of 52 against 49), and a hand-set worded value that was not the source's words reached main and was corrected by the next run's critic (extraction 33, changed by hand on 12-25 and again in run 14, finding 840).

## Proposed automatable changes

Ordered by value. Each names what it reads, what goes wrong without it, what it deletes, and a replay.

**P1 (for F1). Refuse to leave commits behind on a merged branch.** Mechanism: one job in `ci.yml` with `on: push: branches-ignore: [main]` that runs `gh pr list --head "$GITHUB_REF_NAME" --state all --json state` and fails when a merged PR exists and none is open; and the same three-line loop in `.claude/commands/orient.md` so the next session is told. About 15 lines of YAML, 3 of markdown; no script, no check-registry entry. Read by: the owner on GitHub (a red mark on the branch) and `/orient`. Without it: owner rulings and authorised deletions never reach main. Replay: the loop above, run today, names exactly the three stranded branches of this window (and older stacks). It would have gone red on 8f725a45, on each of the 28 carson commits and on the maxwell pushes. Failure modes: a session that keeps working on a merged branch on purpose (rare; open a new PR); a run pushing before `gh` sees the merge. One-off clean-up, not automatable without the owner: decide for each of the three branches whether to land it; the six skill deletions would also clear `skill_vocabulary_audit` (inferred from its failing-token list).

**P2 (for F2.2). One home for CI's environment; delete `requirements.txt`.** Replace every `pip install …` line in `ci.yml` with `bash .claude/hooks/ensure-deps.sh` and set one `python-version` equal to the container's. Deletes `requirements.txt` (CLAUDE.md already forbids using it) and ten hand-typed lines. Replay: Python 3.12 or later parses line 1854 (the 3.11 limitation was lifted in 3.12); `ensure-deps.sh` installs `pymupdf` from the registry. Both dead tests would run. Failure mode: `ensure-deps.sh` exits 0 on failure by design, so add `python3 -c "import pymupdf, pydantic, jsonschema"` after it in CI.

**P3 (for F2.1). Derive the session a CI run examines from the diff, not from an untracked file.** `run_checks.py read_pointer("CURRENT")`: when `scratchpad/CURRENT` is absent, take the session stem from the data migration the diff adds (`scripts/migrations/data_<ts>_<stem>.sql`; `research_dod_session` already derives one from the database). About 10 lines in an existing function; no new check. Without it: no CI run confirms a research batch had a recorded critic's pass or witnessed searches. Replay: every research-run PR adds such a file (`prs.json` file lists), so both checks would have had a subject in all 15 runs. Gaming: a PR with two data migrations of different stems; take all of them.

**P4 (for F2.3). Make "advisory red" mean something new.** Three edits to `governance/check-registry.yaml` and no code: (a) move the backlog counters that are "red by design" (`scan_debt`, `citation_mining_backlog_t2`, `verified_scan_integrity`; GAP-095's own words) to `level: informational`; (b) after P1 and P2 land, `skill_vocabulary_audit`, `test_assess_cell_pilot` and `test_issue_register` are green, so promote the writer tests to blocking; (c) fix or delete `retired_vocabulary` under section 8. Then `preflight.sh` can state one fact, "advisory failures: 0 on main", and PR texts lose a paragraph each. Closes GAP-095. Failure mode: a real regression hidden in an informational counter; mitigated because those three never gated anything.

**P5 (for F2.4). Require the CI jobs in the existing ruleset** ("main protection", id 20266370: add required status checks, require branches up to date off). Configuration only, the owner's to click. Replay: the six red merges and nine early merges would have been refused. Now that an orchestrating session merges (owner, 2026-12-24), this is the only gate that does not depend on that session's judgment.

**P6 (for F3). Let the row say who read it, and demote what nobody did.** (a) One column on `source_value_extractions` for the reader's report path, written by the existing verify path, replacing the sentence parsed out of `notes` (the 2026-11-06 ruling: each fact in the cell that names it); (b) one data migration, through `amend-extraction`, that returns to `preliminary` every verified figure of runs 1 to 13 for which no report file names its id. The engine and `next-run` already read `extraction_status`. Without it: about 1,700 figures show as checked on a basis nobody can inspect. Replay: the query in F3 separates runs 14 and 15 (all named) from the rest. Risk: demoting figures that were in fact read; search each session's `work/*.json` for the id first. Size: a schema migration, about 10 lines in `db.py`, one loop. This is the one proposal that adds a column; it deletes a prose convention.
I tested and **reject** one tempting check: refusing a figure whose quote names a norm unless `echo_of` is set. Of the 56 rows whose `echo_of` had to be set by hand, 0 name a norm by designator in the quote. That class is judgment and stays with the reader.

**P7 (for F4). A fixture that research cannot move.** Give `migrate_db.py --rebuild` a stop point (`--until <migration id>`) and have the nine test files copy a database rebuilt to a pinned migration instead of `data/guidebook.db`. Deletes the `_live_*` pickers and the `SKIPPED-NO-FIXTURE` branches. Not replayed (it needs code); feasibility rests on the rebuild being fast enough for CI, which I did not measure. Cheaper first step with no code: stop fixing such tests inside data PRs (#269, #286), which is how they pass rule 10 unseen.

**P8 (for F5). Show recurring right refusals.** One clause in `print_issues` (`scripts/db.py`): also list `CLOSED-INVALID` rows with `since_closed >= 5`. Replay: lists 8 rows covering 279 occurrences, GAP-581 and GAP-645 first. The repair that follows is usually a clearer refusal message or an instruction line, not code.

**P9 (for F6). Hold the repair pointer as a key.** `dispose-adversarial-finding` stores the migration id and `test_db_integrity` (existing, blocking) asserts every REPAIRED reference is a row of `data_migrations`. About 6 lines in an existing test. Replay: fails on the 24 rows today. Lower priority.

## What I did not examine

- The content of the figures themselves: no source was re-read, so F3's fault rate is the repair session's, not mine.
- Whether the stranded commits still apply cleanly to main, or whether later owner statements supersede any of them.
- CI logs beyond six runs (three on main, three pull requests) and four sampled research-run jobs; the cause of each advisory failure on dates other than 2026-12-25.
- The advisory checks themselves were not run locally, and `run_checks.py --all` was not run.
- Rule 7 and 7a (hand-typed counts in documents and PR texts), rule 6 (transcript preservation), token and time cost per run, and the growth of `scripts/db.py` (16,387 lines; +2,181 and -317 in the window) were noted, not audited.
- Transcripts and `scratchpad/` session folders, including whether reader reports exist for the 1,716 figures.
- PRs #246 to #252 in detail, and the two closed unmerged PRs (#253, #255) beyond confirming their branches.
- Commit format (rule 1) was checked and is clean: 483 of 483 non-merge commits on main in the window match (`git log origin/main --since=2026-11-25 --no-merges --format=%s`). Rule 10 held except for test edits inside data PRs (#269, #286) and the stacked #321.
