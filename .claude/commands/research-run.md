---
description: One research run, start to finish — what each research session runs. Takes its work from the queue, judges what it admits, opens one pull request
---

Run this whole, without asking whether to continue. It says what a run does and in what order; how each step is done is in
the skill or command it names, read there. Use an Opus-class model throughout. The contract the harness prints at the start holds on every row.

**0. May this run start?** Two research runs at once would give two sources one number. The owner wants a run
about once an hour (2026-12-24) and a run can take longer than that, so look for both an unmerged run and one still working:

```
git fetch -q origin main && for n in $(gh api 'repos/jordanelias/guidebook/pulls?state=open&per_page=100' -q '.[].number'); do
  git fetch -q origin "pull/$n/head" && git diff --name-only origin/main...FETCH_HEAD -- 'scripts/migrations/data_*' | sed "s/^/PR $n: /"; done
git fetch -q --prune origin && for b in $(git for-each-ref --format='%(refname:short)' 'refs/remotes/origin/claude/research-run-*'); do
  git merge-base --is-ancestor "$b" origin/main || [ $(( $(date +%s) - $(git log -1 --format=%ct "$b") )) -gt 10800 ] || echo "RUNNING: $b"; done
```

If either prints any line, or cannot be read, stop: say which pull request waits to be merged or which branch is at work,
and write nothing. One exception: a pull request or branch that your brief names as a finished session's, waiting on its
tests, is not a run at work; take your own branch from that branch, not from `origin/main`. Otherwise take your own branch, whatever branch the session was given (this file is the permission):
`git switch -c claude/research-run-$(date -u +%Y%m%d-%H%M) origin/main`, and run `bash .claude/hooks/ensure-deps.sh`.

**1. Open.** `python3 scripts/db.py next-run` only reads: run it to learn what the run takes, then
`/session-open research-run-<number from your brief>-<what it takes>`. Copy the database to a scratch file and give `GUIDEBOOK_DB_PATH` on every
call (`CLAUDE.md` section 4). **Claim the run before anything else:** commit the new session folder and `git push -u origin HEAD`;
this is what step 0 of the next run sees. Push each later checkpoint too, so the claim stays fresh: one untouched for three
hours is taken for abandoned. Read `db.py issues --open --match <verb>` for the verbs the run will use (`add-extraction`, `add-lens-link`,
`add-alias`, `add-candidate`, `log-search`, `relate-extraction`, `record-translation`), not the whole list. Look a table's columns up before
the first SELECT on it:
`python3 -c "import sqlite3,sys;print([r[1] for r in sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True).execute('select * from pragma_table_info(?)',(sys.argv[1],))])" <table>`.

Runs 19, 22, 25 and so on (every third; owner, 2026-12-26, OD-188) are reading runs: they read what was found and not yet
read, national codes and disabled people's own work first, and search only what the queue still owes, once each.

**2. Take the work.** `python3 scripts/db.py next-run`. It is derived from the search log; nobody keeps a list. In this order:

- clear_first: phrases never adjudicated are adjudicated (`db.py adjudicate-term`). Then the one source named is retrieved whole and
  read against every parameter (`/run-pipeline from-evidence <ref_id>`): figures `only skimmed` are checked against the full text and their method amended,
  an open follow-up is resolved. A text that cannot be had takes `amend-source --field processing_blocked_reason --replacement no-full-text` (`paywalled` where payment bars it), and leaves the list.
- `items`: the run's own work. unread_leads are candidates already found for a topic; settle those before searching for more.
  A kind of search that no engine will serve is logged as deferred with the reason, and work from if_blocked is taken in its place; the
  queue then puts the item behind the others and tries it again later. Name anything under given_up in the record.

**3. Search** (`run-pipeline` section 2; `multilingual-research`), in the item's language, disabled people's own work first.

- **A jurisdiction:** its disabled people's organisations (`co1`) and occupational therapy bodies (`co2`), each search under the topic it
  serves; then its standards and codes (`code`, `national_fw`) **under the slug `jurisdiction-matrix-accessibility-standards`**. All name the
  jurisdiction. Log the search for standards even if the run must stop early: from that session on, the queue counts what was searched for the
  jurisdiction, and a later run does only what strata_owed still names, logging each of those searches (`co1`, `co2` too) under that same slug.
- **A topic:** one search at least of each kind in strata_owed, under the topic's slug.
- **A parameter unit:** offered only when everything has been covered once; `db.py worklist` gives its next search.
- A search that finds nothing counts here only as a true absence, which needs an attested word (R14). Otherwise put it again in other words; if it
  still finds nothing, log it with its class and go on, and the queue will try the item again later.
- **Use the WebSearch tool for the web.** The harness saves its result list, and the search's line in `scratchpad/<session>/commands.jsonl` names the file
  (result_artefact): pass that to `log-search --result-artefact`, with the query exactly as fired and `--results-found` the number of results in the file. Web engines fetched from the command line
  refuse or answer with unrelated pages.
- Plan (`log-search --dry-run`), search, and log in separate commands, one search at a time, before anything is admitted from it.
- A note on a search, a candidate or a gap says only what the saved result list or a fetched page shows. What the search tool's written
  answer adds (a figure, a date, a description) is saved nowhere and is not written down until the page is fetched.
- A source reached without a keyword search is admitted through the record of how it was reached: a list, an index or a source the owner
  supplied is logged as one (`log-search --origin lead-index` or `owner-supplied`, R17); a reference list is citation mining; an older
  candidate keeps its own search. Never through a keyword search fired after the source was found. Fetch it with `retrieval_log.py` first
  and read the logged file only.
- A search made to close a gap is logged with `log-search --gap-id`.
- A lead found on a page saved in an earlier session is logged as a reconstruction (`log-search --backfill 1`).
- Never type the owner's e-mail address into a command, a query or a file, nor give one to a service that asks for contact details.
  Unpaywall and Crossref's polite pool ask for one: use them without it or not at all.

**4. Size.** The limits are run_size in what `next-run` prints: items of one kind, searches, and
**sources read whole, the one from clear_first included**. The three runs by hand (2026-12-23 and 24) each admitted three sources with 20 to 25 searches
and took 55 to 70 minutes, most of it judging: three sources gave between 81 and 225 recorded statements, each needing a translation and a second
reader. At that size every run finished; none had room for more. Stop searching at either limit. Leads beyond it are staged as candidates with their
topic, not read. An English lead already fetched when the limit is reached stays unjudged, with a note that it was
retrieved; it is first in line the next time the topic is taken.

**5. Finish what is admitted** (`run-pipeline` sections 3 and 4, and 5 for links and conflicts between figures). Nothing admitted is left for the next run. In this routine:

- No determination, no rendered page, no economics.
- A parameter's direction is set from a source that states it (`set-parameter-direction --ref-id`). Before the critic, go
  through the sentences this run recorded for each parameter that has none: one saying that wider, lower, gentler or lighter
  is better for disabled people states it. A rule that only sets a least or a most value does not state one. Where no source
  states it, the project may say it (`--our-judgment`; owner 2026-12-26, OD-187), only where every figure held sets the
  limit on the same side and no recorded conflict names the parameter (the verb checks both) and no source says the opposite: read the parameter's recorded sentences for
  one, write the reason in `--rationale`, and have the second reader confirm it first. Where a group may plausibly be served
  by the other side and no search was made for it, file the gap and leave the direction empty. If a source says the
  opposite for some group, record `contested` with `--ref-id`, with both groups and both sources in the reason, and file the
  pair with `add-conflict`. A direction a source states cannot be changed once set: use `--dry-run`, and have the second
  reader confirm the sentence first. One that is the project's judgment gives way to a source's statement. A stored reason
  that begins "No direction is set" was true on its date only.
- A commissioned report that no one outside its authors reviewed is `grey` unless a disability institute published it
  (`governance/glossary.md`, **grey**). A disability institute's report is tier 2, filed as other
  disability organisations' guidance is (`standard_eb`), with a note that it is a research report (OD-175). A disability organisation's letter, policy
  statement or method is tier 2 the same way, with a note saying what it is (OD-176).
- **Judged cells are written per row, by whoever read the passage, in the rows file**; never by a constant, a table of defaults or a
  pattern in a loading script. They are: whose figure it is (`--figure-role`, `--root-type`, `--root-ref-id`, `--echo-of`), how it was
  measured (`--measurement-paradigm`, `--device-class`), each group with its basis, its words and its reason, `--stated` of a relation,
  an alias's type, and the harm mark. The owner's worked default for mounting heights and clearances (`run-pipeline` section 4) is written
  on a row because its reader judged the row to be such a value.
- **A figure whose passage and context settle no group is written with no lens flag** (owner, 2026-12-06: 'Yes, accept a figure with no
  lens'); a group is never added to get a row past a tool. Judgment adds the groups: before the second reading, list the figures and
  statements that have none
  (`python3 -c "import sqlite3;print([r[0] for r in sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True).execute('select extraction_id from source_value_extractions x where retired_at is null and not exists (select 1 from v_live_lens_links k where k.extraction_id=x.extraction_id) order by 1')])"`,
  with `GUIDEBOOK_DB_PATH`'s file in place of `data/guidebook.db` while on the scratch copy) and add each group the passage or its context
  warrants (`add-lens-link`). The pull request text gives that list's length as left at the end, by the same command, not by hand.
- A loading script passes cells through and calls the verbs unchanged. It never replaces, wraps or imports around a function under
  `scripts/`. Where a verb refuses, the script stops; the call is corrected or the problem filed (step 6).
- Write the first row of each source, and the first call of each kind, with `--dry-run`; stop a loading script at the first refusal of a
  kind not yet met.
- Refusals met most often, and what is right: a tier 4 to 6 source takes `--locator-scheme` and at least one `--loc-*` (a sheet that
  numbers no clauses: its heading in `--loc-section`, its page in `--loc-paragraph`); a row that finds something inadequate is
  `--figure-role finding`, not claim; `--stated named` only when the label stands letter for letter in the quote, otherwise `unnamed` or
  `inferred`; a `study_participants` warrant is copied from the `study_population` recorded with `add-population-match`, a `heading`
  warrant from the row's own `--source-section`; a term's English name is a phrase of the observed words; a condition row is related
  (`relate-extraction --relation condition_on`) in the same step; a form the term holds as a legacy `TRANSLATION` is typed first with the
  `correct-cell` call the refusal prints, then `add-alias`; a wrong group link is retired (`retire-lens-link`) and the right one added; a
  length written `1m30` is rendered `1 m 30` in English, as the reviewed translations 1633 to 1644 do (`1.30 m` is refused by the number
  check).
- Mint the terms and parameters a reading found (`add-term`, `add-parameter`) before `record-scan --mode catalogue`: a catalogue reading
  covers the parameters that existed when it was recorded.
- A figure's wrong quote, or a qualitative value that should be other words of the quote, is not corrected in place and not by hand:
  `retire-extraction`, then write the row again. The copied words of a clause, an observed phrase or a relation are corrected from
  the saved file with `correct-cell`.
- Where `full_text.py` says a page's text is likely incomplete, read that page's image (`page_image.py`) before recording what the
  source says there or that it says nothing.
- Each identity group that figures of a tier 1 to 3 source are linked to has a grade for that source (`add-population-match`, which takes
  identity codes); the grade says who was studied, whatever the link's basis.
- A source whose grade waits on an open OD question is not regraded by a later run. OD-177 to OD-182 are answered (ledger,
  2026-12-26): a figure a source takes from a rule or standard is recorded with the rule named in the row (`echo_of`, the
  root cells), because it carries the rule's grade unless a study confirms it; a professional body's statement is tier 2
  where it names its studies or gives its results and tier 5 where it does not; an unreviewed conference paper is grey.
- Translations are reviewed by a second instance. An English text the reviewer changed is recorded as a new translation in the reviewer's
  name and reviewed by another instance; the script that applies a review copies verdicts and writes no wording or reason of its own.
  Figures and statements about provisions are written preliminary and every one is read against the source by the `second-reader` agent
  (`.claude/agents/second-reader.md`), whose brief is passed unchanged with the packet's path and the list of files to read. Its packet and
  its answer have the shape that file gives, both saved under `scratchpad/<session>/` and named by repository-relative path. Every entry
  under `missing` becomes a row or a line of a named gap, and every fault is applied, or answered in
  `scratchpad/<session>/reader-faults.md` (one line per fault not applied, with the reason), which the critic's brief names, before the
  critic. Mark verified the figures and statements found right, giving the answer's path in `--reason` (`amend-extraction` compares the
  packet with the row as it stands, the origin cells `echo_of`, `root_type` and `root_ref_id` among them, and refuses where any report
  named faults the row; name the report of the reading of the row as it stands). For a statement the packet row also holds `quote` (the row's `claim_text`) and `subject` (the
  provision's name), and the verb compares both. A corrected figure is read again as it stands, by someone who did not write the correction's words, before it is
  marked. A row still faulted at its third reading stays preliminary, with the fault in `reader-faults.md`; there is no
  fourth round.
- The `stated` cell of a "falls short" relation is judged for that sentence: `named` when the label of what it falls short of
  stands in the quote, `inferred` when the passage or source shows which rule or figure is meant, `unnamed` when neither does.
- A setting names every condition that decides when the figure holds: the scope of the article, the exceptions of the clause, the level (minimum or
  recommended), and whether the figure is an example. Read the clause's opening and its exceptions before writing it; this was by far the commonest fault of the readings of 2026-12-25.
- "Absent" with no tested value takes `raise-follow-up`; what is thin or missing takes `add-gap`; a lead takes `add-candidate`.
- A question only the owner can answer: take the more cautious choice that can be undone, tag it, and number it with the next OD-n: the
  highest in `git grep -ohE 'OD-[0-9]+' origin/main -- ':!transcripts' | sort -t- -k2 -n | tail -1`, plus one (fetch first).

**6. When a tool fails.** This step is the one home of the hand-fix rule for a research run. Write the problem to `scratchpad/<session>/issues.jsonl` at once (`db.py load-issues --help` gives the shape). No code is changed
in a research run. A fix by hand is made only within `workplan/2026-12-23-research-routine/PLAN.md` section 4: the content is right and no verb can write it; on the
scratch copy; one line per cell in `spot-repairs.jsonl`. Never by hand: a way past a rule correctly enforced, a source's tier, a new
code or number, a critic's finding, any author, title or figure not in something fetched, a committed migration.
When the stop hook fires only for transcripts or command logs, do not commit for it.

**7. One independent critic.** Emit and commit the first migration, then `/adversarial` (the `antagonist` agent, a different model from the author's where one is available). Its brief names this run's rows and
hand fixes, **and everything written to main since the last research run's first migration, which no critic has read**: the migrations this
names (leave out this run's own), with the `spot-repairs.jsonl` of each session named in them:

```
python3 -c "import sqlite3; c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True); print(c.execute('''SELECT migration_id FROM data_migrations WHERE applied_at > (SELECT min(applied_at) FROM data_migrations WHERE migration_id LIKE '%' || replace((SELECT subject_session FROM adversarial_passes WHERE subject_session LIKE '%-research-run-%' ORDER BY pass_id DESC LIMIT 1), 'session_', '')) ORDER BY applied_at''').fetchall())"
```

Run it before this run's own pass is recorded. The critic's brief also hands over this run's `spot-repairs.jsonl` and names the cells no
second reader was asked about (an alias's type, a relation's `--stated`), so that its sample starts there.

**7b. Opus adjudication and quality control, before anything is merged** (owner, 2026-12-24). A further Opus instance
(a subagent, `model: opus`) that wrote none of the rows decides each of the critic's findings, sustained or disputed with its
reason, and checks the run's rows itself: figures against the source text, the translations it has reason to doubt, the
grades, and every hand fix. It corrects what it finds wrong, through a verb where one exists and otherwise by hand within
section 4 of the plan. Repairs go in a second migration. **Every correction is tied to the register:** the problem is a line
in `issues.jsonl`, each cell changed by hand a line in `spot-repairs.jsonl` with the same `issue_key`, its `reason` saying
what the solution is, and `load-issues` files both, so that `db.py issues` shows the fix under its row. Rows and English texts the
adjudicator itself writes or changes are read by a `second-reader` before they are marked; those not read stay preliminary and are named
in the pull request text.

**8. Close.** `/batch-done`, with `load-issues` for this session's folder. Write `sessions/<session>.md` and its attestation as the last run did: what was admitted, the judgments the
owner may want to look at, the critic's findings, what was not done and why, returns to an earlier stage. Commit transcripts and logs with the work. Run `scripts/preflight.sh` with `GUIDEBOOK_DB_PATH` unset, so that it reads the canonical file.
Run `db.py next-run` once more on the migrated database: the item just done must be gone from it, or the record says what it still owes.
A software row of the register (`gaps.category` SW) that this run opened for a refusal that was right is closed with
`close-gap --status CLOSED-INVALID --resolution-kind reason --resolution-ref '<why the refusal was right>'`. A run closes no other
software row. A research gap its own evidence answers is closed as before.

**9. One pull request, merged by the session that started the run** (owner, 2026-12-24: "This session to orchestrate and
handle all merging"). Titled `research run: <item>`, ready for review, opened last. Unsubscribe from it at once
(unsubscribe_pr_activity) and schedule no check-in. It holds rows and records only. **Do not merge it.** In its text give
what was admitted, the coverage reads `/batch-done` prints, the adjudication's outcome, open questions by OD-n, and what
`next-run` names next. Then send a message (send_message) to the session your brief names with the pull request number and those points,
and end. That session checks the tests, merges, and then runs `/refresh-dashboard`.

**The repository is public.** Everything committed can be read by anyone, transcripts and command logs included.
Do not commit a large PDF or page: the retrieval log says where it came from.
