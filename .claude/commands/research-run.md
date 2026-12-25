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
and write nothing. Otherwise take your own branch, whatever branch the session was given (this file is the permission):
`git switch -c claude/research-run-$(date -u +%Y%m%d-%H%M) origin/main`, and run `bash .claude/hooks/ensure-deps.sh`.

**1. Open.** `/session-open research-run-<what it takes>`. Copy the database to a scratch file and give `GUIDEBOOK_DB_PATH` on every
call (`CLAUDE.md` section 4). **Claim the run before anything else:** commit the new session folder and `git push -u origin HEAD`;
this is what step 0 of the next run sees. Push each later checkpoint too, so the claim stays fresh: one untouched for three
hours is taken for abandoned. Read `db.py issues --open`, so that a problem met before is not met as new. Then run
`/refresh-dashboard`, so that the owner's page shows everything merged before this run.

**2. Take the work.** `python3 scripts/db.py next-run`. It is derived from the search log; nobody keeps a list. In this order:

- clear_first: phrases never adjudicated are adjudicated (`db.py adjudicate-term`). Then the one source named is retrieved whole and
  read against every parameter (`/run-pipeline from-evidence <ref_id>`): figures `only skimmed` are checked against the full text and their method amended,
  an open follow-up is resolved. A text that cannot be had takes `amend-source --field processing_blocked_reason`, and leaves the list.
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

**4. Size.** The limits are run_size in what `next-run` prints: items of one kind, searches, and
**sources read whole, the one from clear_first included**. The three runs by hand (2026-12-23 and 24) each admitted three sources with 20 to 25 searches
and took 55 to 70 minutes, most of it judging: three sources gave between 81 and 225 recorded statements, each needing a translation and a second
reader. At that size every run finished; none had room for more. Stop searching at either limit. Leads beyond it are staged as candidates with their
topic, not read.

**5. Finish what is admitted** (`run-pipeline` sections 3 and 4, and 5 for links and conflicts between figures). Nothing admitted is left for the next run. In this routine:

- No determination, no rendered page, no economics.
- A parameter's direction is set only from a source that states it, never from an inference. If none does, leave it empty.
- A commissioned report that no one outside its authors reviewed is `grey` unless a disability institute published it
  (`governance/glossary.md`, **grey**). A disability institute's report is tier 2, filed as other
  disability organisations' guidance is (`standard_eb`), with a note that it is a research report (OD-175). A disability organisation's letter, policy
  statement or method is tier 2 the same way, with a note saying what it is (OD-176).
- Translations are reviewed by a second instance, and every figure is read by one against the source. Figures are written preliminary. The reader's
  answer, `{"rows": [{"id": N, "ok": true}]}` with `"faults"` where one is wrong, is saved in the session folder; mark verified the figures it finds
  right, giving that file in `--reason`. A corrected figure is read again as it stands, by someone who did not write the correction's words, before it is marked.
- A setting names every condition that decides when the figure holds: the scope of the article, the exceptions of the clause, the level (minimum or
  recommended), and whether the figure is an example. Read the clause's opening and its exceptions before writing it; this was by far the commonest fault of the readings of 2026-12-25.
- "Absent" with no tested value takes `raise-follow-up`; what is thin or missing takes `add-gap`; a lead takes `add-candidate`.
- A question only the owner can answer: take the more cautious choice that can be undone, tag it, number it with the next OD-n.

**6. When a tool fails.** Write the problem to `scratchpad/<session>/issues.jsonl` at once (`db.py load-issues --help` gives the shape). No code is changed
in a research run. A fix by hand is made only within `workplan/2026-12-23-research-routine/PLAN.md` section 4: the content is right and no verb can write it; on the
scratch copy; one line per cell in `spot-repairs.jsonl`. Never by hand: a way past a rule correctly enforced, a source's tier, a new
code or number, a critic's finding, any author, title or figure not in something fetched, a committed migration.
Do not run `scripts/fix_stop_hook_loop.sh`. When the stop hook fires only for transcripts or command logs, do not commit for it.

**7. One independent critic.** Emit and commit the first migration, then `/adversarial` (the `antagonist` agent, a different model from the author's where one is available). Its brief names this run's rows and
hand fixes, **and the previous run's repairs, which nobody has read since they were made**: the migrations this names, with that session's
`spot-repairs.jsonl`:

```
python3 -c "import sqlite3; c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True); print(c.execute('''SELECT DISTINCT p.subject_session, f.disposition_ref
FROM adversarial_findings f JOIN adversarial_passes p USING (pass_id) WHERE f.disposition='REPAIRED' AND p.pass_id=(SELECT max(pass_id) FROM adversarial_passes WHERE subject_session LIKE '%-research-run-%')''').fetchall())"
```

Run it before this run's own pass is recorded.

**7b. Opus adjudication and quality control, before anything is merged** (owner, 2026-12-24). A further Opus instance
(a subagent, `model: opus`) that wrote none of the rows decides each of the critic's findings, sustained or disputed with its
reason, and checks the run's rows itself: figures against the source text, the translations it has reason to doubt, the
grades, and every hand fix. It corrects what it finds wrong, through a verb where one exists and otherwise by hand within
section 4 of the plan. Repairs go in a second migration. **Every correction is tied to the register:** the problem is a line
in `issues.jsonl`, each cell changed by hand a line in `spot-repairs.jsonl` with the same `issue_key`, its `reason` saying
what the solution is, and `load-issues` files both, so that `db.py issues` shows the fix under its row.

**8. Close.** `/batch-done`, with `load-issues` for this session's folder. Write `sessions/<session>.md` and its attestation as the last run did: what was admitted, the judgments the
owner may want to look at, the critic's findings, what was not done and why, returns to an earlier stage. Commit transcripts and logs with the work. Run `scripts/preflight.sh`.
Run `db.py next-run` once more on the migrated database: the item just done must be gone from it, or the record says what it still owes.

**9. One pull request, merged by the session that started the run** (owner, 2026-12-24: "This session to orchestrate and
handle all merging"). Titled `research run: <item>`, ready for review, opened last. Unsubscribe from it at once
(unsubscribe_pr_activity) and schedule no check-in. It holds rows and records only. **Do not merge it.** In its text give
what was admitted, the coverage reads `/batch-done` prints, the adjudication's outcome, open questions by OD-n, and what
`next-run` names next. Then send a message (send_message) to the session your brief names with the pull request number and those points,
and end. That session checks the tests, merges, and then runs `/refresh-dashboard`.

**The repository is public.** Everything committed can be read by anyone, transcripts and command logs included. Never type the owner's e-mail address into a
command, a query or a file, nor give one to a service that asks for contact details. Do not commit a large PDF or page: the retrieval log says where it came from.
