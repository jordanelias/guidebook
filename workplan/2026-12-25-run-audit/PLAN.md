# Plan of changes from the audit of the research runs of 23 to 25 December 2026

Written 2026-12-25 against commit f954fd69. Line numbers are of that commit; **locate by symbol, not by line**.
Read `AUDIT.md` for what was found and `handshake.json` for which finding each part answers.

## How to read this plan

- **Tooling only** (rule 10): no research rows, no data repair, no hand SQL. **No part changes the database schema,
  `data/guidebook.db`, or any file under `scripts/migrations/`.** A research run is live; nothing here needs it stopped.
- Section 8's order was applied to each cause: nothing, then an instruction, then reuse, then deletion, then the
  smallest code. Three parts are instructions only (P-1 to P-3). Ten are small edits inside functions that exist.
  No table, verb, check or script is added. One agent file is added (P-2) and it replaces a brief each run rewrote.
- Every behaviour change that alters a result already seen is marked **Changes results**.
- A test named below as pinning the old behaviour is rewritten to assert the new one. It is never deleted, skipped
  or loosened to get green.

## Implementation order and who touches what

| Implementer | Parts, in this order | Files |
|---|---|---|
| 1 (instructions) | P-1, P-2, P-3 | `.claude/commands/research-run.md`, `.claude/agents/second-reader.md` (new), `.claude/agents/antagonist.md`, `.claude/skills/run-pipeline/SKILL.md` |
| 2 (`scripts/db.py`, one person, one after another) | P-4, P-5, P-6, P-7, P-8, P-9, P-10 | `scripts/db.py`, `scripts/tests/test_issue_register.py`, `scripts/tests/test_db_amend_writers.py`, `scripts/tests/test_scan_contract.py`, `scripts/tests/test_run_pipeline_refusals.py`, `scripts/audit/alias_provenance_audit.py` (one sentence) |
| 3 (other scripts) | P-11, P-12, P-13 | `scripts/research/retrieval_log.py`, `scripts/research/emit_batch_sql.py`, `scripts/migrate_db.py`, `scripts/audit/research_batch_dod.py` |

Implementers 1 and 3 can work beside implementer 2: no file is shared. P-2 states the report shape P-5 reads, and
P-3 carries the prose that names P-8's cells; merge all three together, in one tooling pull request, or 2 before 1.
**Merge when no research run stands between its second reading and its marking** (P-5 changes what a report must
hold): the orchestrating session merges between runs.

For every part, after the edit: `python3 scripts/run_checks.py --selftest`, then the part's own test, then once at
the end `scripts/preflight.sh`. Run every `db.py` call of a test on a scratch copy (`GUIDEBOOK_DB_PATH` inline).

---

## P-1 The run instruction: say the rules whose absence caused the findings

**Without it.** Wrong content on main: one constant decided, for every row of a run, whose figure it is, how it
was measured, which group it concerns and what kind of synonym a word is (findings F-443, 466, 473, 475, 488, 498,
547, 566, 567, 575, 604, 605, 611, 642, 650, 652, 655, 680, 681, 702; 58 `echo_of`, 25 `root_ref_id`, 43
`alias_type`, 15 `measurement_paradigm` cells set by hand). Notes rest on a search tool's answer that is saved
nowhere (F-570, 609, 633, 661, 725, 748). Time: one mistake in a loading script refused once per row (GAP-783: 145
in eight seconds; GAP-476: 156; GAP-581: 83 in 11 sessions; GAP-481 in 8 of 14 runs).

**File.** `.claude/commands/research-run.md`. Keep every sentence not named here.

**Changes** (wording may be tightened; the content of each may not be dropped):

1. Step 1, replace the last sentence (`Read db.py issues --open, so that ...`) by:
   "Read `db.py issues --open --match <verb>` for the verbs the run will use (`add-extraction`, `add-lens-link`,
   `add-alias`, `add-candidate`, `log-search`, `relate-extraction`, `record-translation`), not the whole list.
   Before the first SELECT of the run, write every table's columns to the work folder and look names up there:
   `python3 -c "import sqlite3;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);[print(n,[r[1] for r in c.execute(f'pragma table_info(\"{n}\")')]) for (n,) in c.execute(\"select name from sqlite_master where type in ('table','view')\")]" > scratchpad/<session>/work/schema.txt`."
2. Step 3, add four bullets:
   - "A note on a search, a candidate or a gap says only what the saved result list or a fetched page shows. What
     the search tool's written answer adds (a figure, a date, a description) is saved nowhere and is not written
     down until the page is fetched."
   - "A source reached without a search (a link on a page, a reference list, an older candidate) is admitted
     through that route's own record: citation mining, or the candidate's own search. Never through a search fired
     after the source was found. Fetch it with `retrieval_log.py` first and read the logged file only."
   - "A search made to close a gap is logged with `log-search --gap-id`."
   - "A blocked page: ask the Internet Archive's availability service once and try the snapshot once in the `if_`
     form. If that connection is reset or refused, record the block and go on; do not try further snapshots.
     Snapshots could not be fetched from this routine's environment on 23 to 25 December 2026."
   - Move here, from the file's last paragraph, the sentence on e-mail addresses, and add: "Unpaywall and
     Crossref's polite pool ask for one: use them without it or not at all." Leave "The repository is public ..."
     and the sentence on large files where they are.
3. Step 5, add these bullets (before the bullet on translations):
   - "**Judged cells are written per row, by whoever read the passage, in the rows file**; never by a constant, a
     table of defaults or a pattern in a loading script. They are: whose figure it is (`--figure-role`,
     `--root-type`, `--root-ref-id`, `--echo-of`), how it was measured (`--measurement-paradigm`, `--device-class`),
     each group with its basis, its words and its reason, `--stated` of a relation, an alias's type, and the harm
     mark. A row that lacks one is not written. The owner's worked default for mounting heights and clearances
     (`run-pipeline` section 4) is written on a row because its reader judged the row to be such a value."
   - "A loading script passes cells through and calls the verbs unchanged. It never replaces, wraps or imports
     around a function under `scripts/`. Where a verb refuses, the script stops; the call is corrected or the
     problem filed (step 6)."
   - "Write the first row of each source, and the first call of each kind, with `--dry-run`; stop a loading script
     at the first refusal of a kind not yet met."
   - "Refusals met most often, and what is right: a tier 4 to 6 source takes `--locator-scheme` and at least one
     `--loc-*` (a sheet that numbers no clauses: its heading in `--loc-section`, its page in `--loc-paragraph`); a
     row that finds something inadequate is `--figure-role finding`, not claim; `--stated named` only when the
     label stands letter for letter in the quote, otherwise `unnamed` or `inferred`; a `study_participants` warrant
     is copied from the `study_population` recorded with `add-population-match`, a `heading` warrant from the
     row's own `--source-section`; a term's English name is a phrase of the observed words; a condition row is
     related (`relate-extraction --relation condition_on`) in the same step."
   - "Mint the terms and parameters a reading found (`add-term`, `add-parameter`) before
     `record-scan --mode catalogue`: a catalogue reading covers the parameters that existed when it was recorded."
   - "A wrong quote, or a qualitative value that should be other words of the quote, is not corrected in place and
     not by hand: `retire-extraction`, then write the row again."
   - "Every group that figures of a tier 1 to 3 source are linked to has a grade for that source
     (`add-population-match`); a group linked only by context takes `PROXY` with a note." (read by P-13)
   - "A source whose grade waits on an open OD question is not regraded by a later run."
4. Step 5, replace the bullet that begins "Translations are reviewed by a second instance" by:
   "Translations are reviewed by a second instance. An English text the reviewer changed is recorded as a new
   translation in the reviewer's name and reviewed by another instance; the script that applies a review copies
   verdicts and writes no wording or reason of its own. Figures are written preliminary and every one is read
   against the source by the `second-reader` agent (`.claude/agents/second-reader.md`), whose brief is passed
   unchanged with the list of files to read. Its packet and its answer have the shape that file gives; the answer
   is saved in the session folder. Every entry under `missing` becomes a row or a line of a named gap, and every
   fault is applied or answered in the record, before the critic. Mark verified the figures found right, giving the
   answer's path in `--reason` (`amend-extraction` compares the packet with the row as it stands). A corrected
   figure is read again as it stands, by someone who did not write the correction's words, before it is marked."
5. Step 5, the bullet on owner questions, replace by: "A question only the owner can answer: take the more cautious
   choice that can be undone, tag it, and number it with the next OD-n: the highest in
   `git grep -ohE 'OD-[0-9]+' origin/main -- ':!transcripts' | sort -t- -k2 -n | tail -1`, plus one (fetch first). Write the question under that
   number in the session record in the same commit as the first cell that cites it."
6. Step 6, add as first sentence: "This step is the one home of the hand-fix rule for a research run." Leave the
   sentence on `fix_stop_hook_loop.sh` as it is (see OD-187).
7. Step 7: in the query, replace `p.pass_id=(SELECT max(pass_id) ...)` by `p.pass_id>=(SELECT max(pass_id) ...)`,
   so that a repair or other session recorded after the last research run is returned too. Replace "the previous
   run's repairs" by "the repairs made since the last research run's critic". Add: "Add what the last research
   run's record lists under 'Not read by the critic'. What this critic does not reach of all that is listed under
   the same heading in this run's record. The session record, its attestation, the `gap_handfixes` rows and the
   closing of the pass are written after the critic and are not its subject."
8. Step 7b, add: "Rows and English texts the adjudicator itself writes or changes are read by a `second-reader`
   before they are marked; those not read stay preliminary and are named in the record."
9. Step 8, add: "A register row this run opened for a refusal that was right is closed `CLOSED-INVALID` with
   `--resolution-kind reason`. A run closes no other row and never closes one as fixed."

**Callers to sweep.** `workplan/2026-12-23-research-routine/PLAN.md` section 2.2 step 2 already says "the register
entries for the tools the run will use": no edit. `.claude/commands/batch-done.md`: grep for `issues --open` and
`spot-repairs`; edit only a sentence that contradicts the above. `.claude/skills/run-pipeline/SKILL.md`: P-3.

**Rules.** Rule 7a: the three figures quoted in the new text are dated or carry their gap number. CLAUDE.md is not
edited. Glossary words only (no "loader" as a term of art: "loading script").

**Shows it works.** `python3 -c` of the step 7 query on the database returns the repair session's migrations when a
repair pass is newer than the last research run's (today it returns run 14's only: run it). Then the measure, over
the next five runs, with `db.py issues`: occurrences per session of GAP-581, GAP-526, GAP-783, GAP-476 and GAP-481,
and findings whose claim is a constant applied to all rows. If they do not fall, the instruction failed and a
committed loading script is the next step (see "Not done").

**Makes deletable.** Each run's `reader_brief.md`; the boilerplate line "was not run, as instructed".
**Risk.** The file grows by about 40 lines read every run. An instruction already failed once (the e-mail sentence).
**Answers.** A-1, A-2 (order), A-21, A-23, B-9, C-3, C-4, C-7, C-10, C-11, C-12, C-16, C-N6; T-1, T-3, T-7, T-8, T-13.

## P-2 One standing brief for the second reader

**Without it.** Each run writes its own brief; only three runs kept one and no two agree. None asked whether a
sentence states a harm, and readers' lists of missing statements were applied in part (35 findings under C-1, in
every run from 2 to 12; F-720, 743, 770, 809). Packets and answers change shape per run, so scripts guess keys
(`KeyError: 'unit'` 48 times).

**Files.** New `.claude/agents/second-reader.md`; two lines in `.claude/agents/antagonist.md`.

**Change.** Create the agent file with front matter `name: second-reader`, a one-sentence `description`,
`tools: Read, Grep, Glob, Bash`, `model: opus`. Body: the text of
`scratchpad/session_2026-12-25-research-run-14-eu-fr/work/reader_brief.md` made general (no source list, no session
name: the caller appends the packet path and the saved files of each source), with these changes:

- Check 5 becomes: "role: claim = the source asks for it itself; finding = it reports it or says something falls
  short; `echo_of` names the standard from which the source takes it".
- Add check 8: "harm: a sentence saying a thing hurts, endangers, fails or shuts people out is a finding with the
  harm mark, and the favourable figure beside it is a row too. Report a missing mark as a fault with field `harm`."
- Add: "Look names of tables and columns up in `scratchpad/<session>/work/schema.txt`, or with
  `PRAGMA table_info`, before a SELECT. The database is opened read-only."
- **The packet** (state it exactly): a JSON file under `scratchpad/<session>/`, `{"rows": [ ... ]}`, one object per
  figure, holding `id` (the `extraction_id`) and the six cells as stored, under the column names `claimed_value`,
  `claimed_unit`, `value_as_written`, `comparator`, `figure_role`, `setting` (JSON `null` where empty), beside
  whatever else helps the reader (quote, place, subject, English, groups, relations, `echo_of`, `harm_finding`).
- **The answer** (state it exactly): `{"packet": "<path of the packet as given>", "rows": [{"id": N, "ok": true},
  {"id": N, "ok": false, "faults": [{"field": "...", "problem": "...", "correct": "..."}]}, {"id": N, "ok": null,
  "why": "..."}], "missing": [{"clause": "...", "page": N, "quote": "...", "what": "..."}]}`. Every row of the
  packet appears once. `field` is one of quote, value, unit, comparator, subject, setting, where, role, echo_of,
  harm, english, groups.

In `antagonist.md`, after the paragraph "**Read-only, always.**", add: "Look table and column names up with
`PRAGMA table_info` before a SELECT. In a research run, the session record, its attestation, the `gap_handfixes`
rows and the closing of your own pass are written after you and are not your subject."

**Callers.** `research-run.md` steps 5 and 7b (P-1 items 4 and 8). `amend-extraction` reads the answer (P-5):
the key names above and in P-5 must be identical. CLAUDE.md section 1 lists the agents by name: it is the owner's
file; the new agent is named in OD-187's note, not edited in.
**Rules.** Doctrine-adjacent (what counts as a fault): edited only by an Opus-class session.
**Shows it works.** P-5's test writes a packet and an answer of exactly this shape.
**Makes deletable.** `reader_brief.md` and `export.py`'s key choices in each run folder.
**Risk.** Readers may over-mark harm; the critic's harm lens and the writer's refusal of a harm mark without its
edge still bound it. **Answers.** C-1, C-8, C-9, C-11, N-8; T-8, T-13.

## P-3 The pipeline skill: remove the contradiction on hand fixes, add the missing tests of judgment

**Without it.** Two sentences forbid any hand fix while the run instruction and the owner's rulings (OD-123,
OD-129) allow a logged one; five findings were spent on the disagreement (F-568, 810, 811, 816, 824). General
words were filed as synonyms of narrow terms in five runs (F-441, 475, 547, 566, 611) because nothing says how to
choose a type.

**File.** `.claude/skills/run-pipeline/SKILL.md`.

**Changes.**
1. In "Open once" (the paragraph holding "never hand SQL"), replace "If a verb or field you need does not exist,
   stop and file a GAP with `add-gap` (rule 10); never hand SQL." by "If a verb or field you need does not exist,
   file the problem (`issues.jsonl`) and go on. A cell no verb can write is fixed by hand only as
   `.claude/commands/research-run.md` step 6 allows (OD-123, OD-129): logged, on the scratch copy, never a way
   past a refusal that was right."
2. In "**When a writer refuses**", replace "Never write the row by hand: the content waits in the refusal record,
   not in the database (`CLAUDE.md` rules 3 and 10; OD-54 is open)." by "A row a writer refused for breaking a rule
   is corrected at the call and never written by hand (OD-129); the content waits in the refusal record. For a cell
   no verb reaches, see research-run step 6."
3. In section 1, after the sentence that introduces `add-alias --alias-type`, add: "SYNONYM only if the phrase
   alone, without its sentence, names the term and nothing wider; a general word used for it in context is BROADER.
   A definition says what the thing is, never why it is asked for."
4. In section 3, before "Read the derivation against **every** parameter and lens, then `record-scan`", add: "Mint
   the terms and parameters the reading found before the catalogue `record-scan`."
5. In the last paragraph ("The issue register"), the list of cells that "need no hand fix: `db.py correct-cell`":
   add what P-8 adds (the note on an alias, the term an alias is filed under once its phrase is judged again, the
   reason for declining a parameter, the people a study included, the title or publisher of a source without a DOI
   as printed in its logged text). In the same paragraph replace "At the start of a run, `python3 scripts/db.py
   issues --open --match <tool>` lists the known problems of a tool with how often each occurred" by "... lists the
   known problems of a tool, those met in the most sessions first, with those closed and met again since".
6. Section 3, both mentions of Wayback: add "(one attempt; research-run step 3)".

**Callers.** `grep -rn "never hand SQL\|Never write the row by hand" .claude governance skills` and edit any
second copy the same way. CLAUDE.md rule 10's clause ("never patched with hand SQL disguised inside the batch's
data migration") is about disguise, does not conflict, and is not edited.
**Shows it works.** `grep -c "never hand SQL" .claude/skills/run-pipeline/SKILL.md` prints 0;
`python3 scripts/run_checks.py --changed-from origin/main --explain` (the skill is read by checks that resolve the
verbs and flags it names).
**Risk.** None beyond wording. **Answers.** C-6, T-8; prose caller of P-4 and P-8 (rule 4, rule 7a third shape).

---

## P-4 The register: show what recurs, by sessions; a row closed as fixed names what fixed it; one refusal names every twin

**Without it.** Time, and a wrong picture of what needs repair. `issues --open` hides 29 rows closed as invalid
that have 320 occurrences since (GAP-581: 79 in 10 sessions), sorts by bursts (GAP-783's 145 in eight seconds
outranks a problem met in 15 sessions), and 58 rows stand "fixed" on the words "a right refusal". `add-gap` names
one twin per refusal, so one filing takes several tries (16 register rows, 14 sessions).
Derive the counts: `select status, count(*), sum(since_closed) from v_issue_register where status like 'CLOSED%' and since_closed > 0 group by 1`.

**File and functions.** `scripts/db.py`: `print_issues`, `close_gap`, `insert_gap`; the `issues` and `add-gap`
help strings.

**Changes.**
1. `print_issues`: in the SQL, replace `(status = 'CLOSED-FIXED' AND since_closed > 0)` by `since_closed > 0`.
   Replace `ORDER BY occurrences DESC, gap_id` by `ORDER BY session_count DESC, handfixes DESC, occurrences DESC,
   gap_id`. In the printed line put the sessions first: `f"{r['session_count']} session(s), {r['occurrences']}x
   {r['gap_id']}  {r['status']} {r['priority']}  {first} to {last}, hand fixes {n}"` and keep the "since it was
   closed" tail. Update the docstring ("met in the most sessions first") and the `--open` help ("open problems,
   and closed ones met again since").
2. `close_gap`: after the `resolution_kind not in kinds` refusal add: if `status == "CLOSED-FIXED"` and
   `resolution_kind not in ("commit", "task")`, raise `Refusal`: "close-gap {gap_id}: CLOSED-FIXED says something
   was changed: name it with --resolution-kind commit or task. A refusal that was right, or a problem outside the
   tools, closes as CLOSED-INVALID with --resolution-kind reason. Nothing was written."
3. `insert_gap`: in the twin query drop `LIMIT 1` and `fetchall()`; refuse when the list is not empty, naming at
   most ten ids and giving the whole flag ready to paste: `--distinct-from GAP-a GAP-b ...` (all of them, also
   beyond ten). Keep the rest of the sentence.

**Inputs and outputs that change.** The text and order of `db.py issues` output (a human and a model read it; no
script parses it: `grep -rn "issues --open\|print_issues" scripts .claude governance workplan/2026-12-23-research-routine`
found research-run.md, the skill and `test_issue_register.py`). **Changes results**: `issues --open` lists about
thirty more rows; `close-gap --status CLOSED-FIXED --resolution-kind reason|ledger|duplicate` is now refused.

**Callers to sweep.** `scripts/tests/test_db_amend_writers.py` (`closed144`, taken from the live statuses) and
`scripts/tests/test_run_pipeline_refusals.py` (`CLOSED_STATUS`): if either resolves to `CLOSED-FIXED` beside
`--resolution-kind reason`, make the fixture pick a closing status other than `CLOSED-FIXED` for that case; the
new refusal gets its own case. `v_issue_register` is read, not changed. Prose: research-run.md step 1 and the
skill's last paragraph (P-1, P-3). `workplan/2026-12-23-research-routine/PLAN.md` line "the register's highest
counts": leave (a dated plan).

**Rules.** Rule 8: the two kinds are named in code because the CHECK holds kinds, not which kind proves a change;
say so in a comment of one line. Old rows are not touched.

**Test that can go red.** In `test_issue_register.py`, after the existing case that closes `shape_gap` as
`CLOSED-INVALID` and sees `since_closed = 1`: capture `print_issues(open_only=True)` and assert `shape_gap` is in
it (red today); assert a gap met in two sessions prints before one met more often in one; assert
`close_gap(g, "CLOSED-FIXED", "the refusal was right", S, resolution_kind="reason")` raises and with a real commit
sha and kind `commit` succeeds; assert `insert_gap` with two open twins raises once naming both.

**Makes deletable.** Nothing. **Risk.** Low. **Answers.** B-1, B-7, A-N1 (how recurring right refusals are seen), T-10.

## P-5 A figure is marked verified only against what its reader was given

**Without it.** A figure whose value, unit, comparator, role or setting was changed after its second reading can
be marked verified on the old report: the check reads the row number and the word `true` (`_read_as_right`).
Not known to have happened (run 14 compared its 245 rows by hand and found none); the setting is the cell most
often corrected after a reading (155 by hand in the window). GAP-990, F-808, F-842.

**File and functions.** `scripts/db.py`: `_read_as_right`, its one caller in `amend_extraction`
(`field == "extraction_status" and value == "verified"`).

**Change.** `_read_as_right(reason, row)` takes the stored row and returns `None` when a report warrants the mark,
else the sentence saying why not. For each path matched in `reason` (same pattern, same `..` and `is_file` tests):
load the report; find the entry of `rows` with `id == row["extraction_id"]` and `ok is True`; then
`packet = said.get("packet")`: must be a string matching `scratchpad/[\w./-]+\.json`, without `..`, an existing
file; load it; its rows are `p["rows"]` if it is an object, else the list itself; find the object with the same
`id`; for every `c` in `_READ_CELLS` require `c in obj` and
`(None if obj[c] is None else str(obj[c])) == (None if row[c] is None else str(row[c]))`. On the first report that
passes all of it return `None`. Otherwise return the most specific failure met: no report names the row as right;
the report names no packet; the packet has no such row or lacks a cell (name it); "`{cell}` was {packet value!r}
when it was read and is {stored!r} now: it is read again as it stands". In `amend_extraction`:
`why = _read_as_right(reason, row)`; `if why: raise Refusal(...)` with the existing sentence, the packet shape
(`{"packet": "scratchpad/<session>/....json", "rows": [{"id": N, "ok": true}]}`, packet rows holding `id` and the
six cells under their column names) and `why`. A JSON file that does not parse is a failure with its path, not a
traceback.

**Inputs and outputs that change.** The report file a run writes gains `"packet"`; the packet's rows must hold
the six cells under their column names. **Changes results**: a report of the old shape no longer warrants a mark.
Stored statuses are not touched. A run caught between reading and marking when this merges renames its packet's
keys and adds `"packet"` to its reports; nothing is read again unless a cell changed.

**Callers to sweep.** `_read_as_right` has one caller (`grep -n "_read_as_right" scripts/`). The refusal text is
restated in `research-run.md` step 5 (P-1 item 4) and the shapes in `second-reader.md` (P-2): the three must agree.
`scripts/tests`: `grep -rn '"ok"' scripts/tests` and bring any fixture report to the new shape.

**Rules.** Rule 8: the cells compared are `_READ_CELLS`, the set `_unread` already uses; no second list.
Rule 5: the report points at the packet and copies nothing from it.

**Test that can go red.** In `test_db_amend_writers.py`, on a scratch copy with a preliminary figure covered by a
full reading: (a) report without `packet` → refused; (b) packet and report agreeing with the row → verified;
(c) same files after `correct-cell --set setting=...` on a second preliminary figure → refused, the message names
`setting`; (d) packet row lacking `comparator` → refused. Case (c) passes wrongly on today's code.

**Makes deletable.** `verify.py`'s own checks in the run folders. **Risk.** Low to medium: the author writes both
files, so this stops honest drift, not a session set on marking; that is the critic's subject. **Answers.** A-17,
C-2, T-5.

## P-6 Candidates: the slug comes from the search; a set-aside candidate drops its pointer; admitting one writes its edge

**Without it.** A candidate can be filed under a slug other than its search's (accepted today; one live row).
A candidate moved from admitted to exhausted keeps pointing at the source (GAP-735). The note of a candidate set
aside unread says "re-described from the source" (GAP-818: four notes by hand). The admission edge waits for a
second verb, so a blocking test fails at the end of the run (GAP-766, 991) or the second verb is refused when run
first (GAP-487). Time: `--found-under-slug` refused 46 times in three sessions.

**File and functions.** `scripts/db.py`: `insert_search_candidate`, `reattribute_candidate`, `resolve_candidate`,
`link_admission`.

**Changes.**
1. `insert_search_candidate`: fetch the search's slug once (`SELECT slug FROM search_executions WHERE exec_id=?`
   when `exec_id` is given). If `found_under_slug` is not given and the search has a slug: use the search's slug
   (set it in `data`/`row`). If given and the search has a slug and they differ: refuse ("a candidate is found
   under the slug its search had ({slug}); where it belongs is --suggested-slug. Nothing was written."). The
   existing refusals for a slugless search and for no `exec_id` stay.
2. `reattribute_candidate`: the refusal "surfaced_in is already ... needs a new exec" applies only when
   `row["exec_id"] == exec_id`; when the exec changes, `--surfaced-in` is checked against the new exec as now and
   written. In the UPDATE of the true reattribution add `found_under_slug = (SELECT slug FROM search_executions
   WHERE exec_id = ?)` for the new exec, and say `found_under_slug a -> b` in the `REATTRIBUTED` note when it
   moves. (The SELECT at the top of the function must fetch `found_under_slug`.)
3. `resolve_candidate`:
   - fetch `exec_id` and `resolved_ref_id` with the row;
   - `detail`: `"R15, re-described from the source"` only when `disposition == "ADMITTED"`; otherwise
     `f"R15, resolved {disposition}"`. The verb cannot know whether a candidate set aside was read, so it no
     longer says so; the re-description given by the caller says it;
   - in the UPDATE replace `resolved_ref_id=COALESCE(?, resolved_ref_id)` by `resolved_ref_id=?` with the value
     `admitted_ref_id if disposition == "ADMITTED" else None`; when a pointer is dropped add
     `; resolved_ref_id {old} dropped` to the note. Refuse `--admitted-ref-id` beside a disposition other than
     `ADMITTED` ("names a source only when the candidate became it");
   - after the UPDATE, when `disposition == "ADMITTED"` and the row has an `exec_id` and `search_admissions` holds
     no row at all for `(exec_id, admitted_ref_id)` (live or retired): call
     `link_admission(exec_id, admitted_ref_id, f"candidate {candidate_id} resolved ADMITTED", session, conn=conn)`
     and return its result under `"admission"`. A retired edge is left alone and reported as
     `"admission": "edge retired earlier; not written"`.
4. `link_admission`: add keyword `conn=None` and open with `with _txn(conn, dry_run) as conn:` (as `insert_gap`
   does), so the edge and the resolution are one transaction.

**Inputs and outputs that change.** `add-candidate` without `--found-under-slug` succeeds where it refused.
**Changes results**: `resolve-candidate --disposition ADMITTED` now raises `results_admitted` on the candidate's
search by the ratified rule `_results_admitted_after` (never lowered); `link-admission` run afterwards reports
"edge already present". Notes already written keep their wording.

**Callers to sweep.** `scripts/tests/test_db_amend_writers.py` near the string `found_under_slug is required`
(the case with a slugged search now expects success and the search's slug; keep a case with no `--exec-id`, still
refused). `grep -n "link_admission(" scripts/` (the CLI dispatch passes no `conn`: unchanged).
`scripts/audit/research_batch_dod.py` reads the literal `RESOLVED` in notes, not the sentence: unchanged.
`correct_cell`'s search-slug refusal reads `found_under_slug IS NOT ?`: still true. Skill prose naming
`--found-under-slug` as required: `grep -n "found-under-slug" .claude/skills/run-pipeline/SKILL.md` and add
"(taken from the search when omitted)".

**Rules.** Rule 5 and 8 (the slug is reached through the search, not retyped). The owner's 2026-09-26 ruling on
`results_admitted` is applied through its one function.

**Test that can go red.** Same test file: add-candidate with a slugged `--exec-id` and no slug → row holds the
search's slug; with another slug → refused; resolve ADMITTED → one live `search_admissions` row and integrity
check S01 (`scripts/tests/test_db_integrity.py`) passes with no `link-admission` call; resolve the same candidate
EXHAUSTED → `resolved_ref_id IS NULL` and the new note line does not contain "re-described from the source".

**Risk.** Low to medium (the edge is written on the recorded candidate's word, as `link-admission` already does).
**Answers.** A-9, B-2, B-6.

## P-7 Four refusals that are right in what they protect and wrong in what they cost

**Without it.** Time in nearly every run, and a model-typed label: a form held as a legacy translation takes two
calls (8 register rows, 7 sessions; 985 such rows remain: `select count(*) from term_aliases where alias_type='TRANSLATION'`);
a figure's only link in a group can be neither retired nor replaced (GAP-591: 29 refusals in the window); a new
source on a topic whose labels mix schemes is refused and labelled by a hand-typed value (24 of 44 topics; GAP-013,
six runs); a figure for a parameter minted after the reading is refused as "never read" (GAP-481, 8 runs).

**File and functions.** `scripts/db.py`: `add_alias`, `add_lens_link` (and its parser), `_next_local_ref_id`,
`insert_extraction` (the refusal "no source_scans row covers").

**Changes.**
1. `add_alias`, the block `if held and held["alias_type"] in ("TRANSLATION", "DEPRECATED")`: keep the refusal for
   `DEPRECATED`, and for `TRANSLATION` on the seed route. For `TRANSLATION` on the observation or base route do
   not refuse: in the promotion UPDATE add `alias_type = <the --alias-type given>` (already refused above if it is
   itself a legacy type), append to the row's notes `alias_type TRANSLATION -> {new}` with the session and date
   (`dbcore.append_dated_note`, label `CORRECTED`), and return `"alias_type": new, "alias_type_was": "TRANSLATION"`
   in place of `alias_type_kept`.
2. `add_lens_link`: new keyword `replaces: int = None` and parser flag `--replaces LINK_ID` ("the live link of
   this figure and code that this one corrects; it is retired in the same act"). The held link is replaced when
   it is `carried`, or `context` replaced on another basis (as now), **or `replaces == held["link_id"]`**. In the
   last case refuse when the new basis, basis text, reason and connection are all equal to the held ones ("nothing
   would change"), and write the retirement reason `corrected by link {id}` instead of `superseded by judged link`.
   `--replaces` naming anything but this figure's live link for this code is refused. The existing refusal
   "already holds a live ..." gains the tail: "To correct this link's warrant in one act, add
   `--replaces {held['link_id']}`." Return `"retired_link_id"` for that case. Fetch `basis_text, basis_reason,
   connection_ref_id` with `held`.
3. `_next_local_ref_id`: when more than one prefix is present, do not refuse. Take the prefix most rows of the
   slug carry (`collections.Counter` over the parsed prefixes in `rowid` order, so a tie goes to the oldest),
   number from the highest number **of that prefix** plus one at that prefix's width, and return it. Update the
   docstring; the sentence on GAP-013 goes.
4. `insert_extraction`: when `_covering_scan` is `None` and `pid` is not `None` and a catalogue scan of the source
   exists (`SELECT max(catalogue_version) FROM source_scans WHERE ref_id=? AND mode='catalogue'`), the refusal
   says instead: "{ref} was read against the catalogue before parameter {pid} existed (the reading covers
   parameters up to {version}). If that reading read for it, record so: db.py record-scan --ref-id {ref} --mode
   targeted --target-parameter-id {pid} ...; next time mint parameters before the catalogue record-scan."

**Inputs and outputs that change.** `add-lens-link` gains one optional flag. **Changes results**: `add-alias` on
a held TRANSLATION form succeeds and retypes it; `add-source --slug <mixed>` and `link-source-slug` succeed with a
derived label.

**Callers to sweep.** Tests: `test_scan_contract.py` near `"legacy type"` (the observation-route case now expects
promotion with the new type; keep or add a DEPRECATED case that still refuses); `test_db_amend_writers.py` S00/S01
("add-source --slug <mixed-scheme slug> with no label refuses" becomes "takes the next label of the slug's
commonest prefix, unused on that slug") and the cases at `"already holds a live"` (unchanged: no `--replaces`
given). `_check_link_label` calls `_next_local_ref_id`: unchanged contract. `citation_mining` joins the label as
text: uniqueness within the slug holds because the number is the prefix's highest plus one. Skill prose: the
sentence in run-pipeline section 1 that sends a TRANSLATION form to `correct-cell` first, and any that names the
mixed-scheme refusal: `grep -n "T-107\|type it first\|mixes local_ref_id\|--local-ref-id" .claude/skills` and
bring them into line.

**Rules.** Rule 8: the label and the type are no longer typed twice. The deliberate absent refusals of CLAUDE.md
section 4 are untouched.

**Test that can go red.** The rewritten cases above, and: a figure with one `named_in_text` link for a code →
`add-lens-link` same code, basis `context`, no flag → refused, message names `--replaces N`; with `--replaces N`
→ one live link for the code, the old one retired "corrected by link"; identical warrant with `--replaces` →
refused. A figure for a parameter minted after a catalogue scan → the new sentence.

**Makes deletable.** Part (3) of GAP-013 (a declared scheme column) need never be built. **Risk.** Medium for 2:
it is explicit by link number so that a script re-adding links cannot replace one by accident. **Answers.** A-2,
A-10, B-3, B-5.

## P-8 correct-cell: the cells still fixed by hand that no writer verifies

**Without it.** Hand fixes, each a logged way round the tools: an alias left under the wrong term after its phrase
was judged again (GAP-734, 797: 15 cells in four runs; a blocking audit then fails and says "no verb"), the reason
for declining a parameter (run 14's only repeated hand fix), a study's described participants (runs 5 and 10), an
alias's note (5 sessions), and the title or publisher of a source without a DOI (GAP-964, 799, 496; two sources
still hold wrong titles).

**File and functions.** `scripts/db.py`: `_CORRECTABLE_CELLS`, `correct_cell`; `scripts/audit/alias_provenance_audit.py`
(one sentence).

**Changes.** In `_CORRECTABLE_CELLS`:
- `"term_aliases": ("notes", ("alias_type", "notes", "term_id"))`;
- `"evidence_sources"`: add `"pub_title", "publisher"` (the existing block already refuses a value not in the text
  logged for that source, a value under four normalised characters, and a DOI source's payload fields);
- `"evidence_population_match"`: add `"study_population"`;
- new `"parameter_declinations": ("reason", ("reason",))`.

In `correct_cell` add two guards beside the existing per-table ones:
- `table == "term_aliases" and "term_id" in sets`: the row's `observation_id` must not be NULL and the latest
  adjudication of it (`SELECT term_id FROM term_adjudications WHERE observation_id=? ORDER BY adjudication_id DESC
  LIMIT 1`, the audit's own query) must name the new term; else refuse ("a form moves to the term its phrase is
  now judged to name: adjudicate-term first"). A collision with a form the target term holds is already refused
  through the `IntegrityError` branch.
- `table == "evidence_population_match" and "study_population" in sets`: for every live `study_participants` link
  of a figure of that source (`v_live_lens_links l JOIN source_value_extractions x USING (extraction_id) WHERE
  x.ref_id = row["source_ref"] AND l.basis = 'study_participants'`) whose `basis_text` is not, by
  `_as_whole_words`, in the new text **or in another match row of the source**: refuse, naming the figure
  ("retire that link first"), as the `source_clauses` guard does.
- Emptying (`--clear`) `term_id`, `study_population`, `pub_title` or a declination's `reason` is refused.

Update the comment above the dict (one line per new entry: which gap, why no writer verifies it), the docstring's
REFUSES list and the `correct-cell` parser help. In `alias_provenance_audit.py` replace "or retire the alias; no
verb retires one yet" by "then move the alias to the term now named (db.py correct-cell --table term_aliases --row
<form_id> --set term_id=...)".

**Not added, on purpose** (each stays a logged hand fix or has another route): `extraction_lens_links.connection_ref_id`
(use `add-lens-link --replaces`, P-7); `search_candidates.title` and `.locator` (a candidate's description is a
hypothesis that is appended to, R15; its locator is checked against its result list); `extraction_relations.to_extraction_id`
(another edge: retire and relate again); `translations.reviewed_by_name` and `review_reason` (who reviewed is one
of the three things never to be got wrong); `source_locators` cells (pre-reset rows, data work); an alias's
`attestation` and `observation_id` (taking an attestation back is a withdrawal, which has no ruling); author rows
(Co-1: co-producers are evidence).

**Why the list stays a list.** Which cells are a recorder's own words and which are a source's is a judgment
(rule 8's second half: name who judged it). A list of what may be corrected fails safe when a column is added: the
cell is fixed by hand and logged. A list of what may not would open every new column silently.

**Callers to sweep.** `p_cc.add_argument("--table", choices=sorted(_CORRECTABLE_CELLS))` follows by itself.
Prose: the skill's last paragraph (P-3 item 5); `add_alias`'s refusal text that names `correct-cell --set
alias_type` (still true for DEPRECATED). `scripts/audit/derived_not_curated_audit.py`: run it and read what it
says of `_CORRECTABLE_CELLS` before and after (it should not change).

**Test that can go red.** `test_db_amend_writers.py`: move an alias to another term with no new adjudication →
refused; after `adjudicate-term` to the new term → moved, old term in the dated note, `alias_provenance_audit`'s
re-judged count for it 0; `study_population` rewritten dropping the words a live link rests on → refused, keeping
them → written; `pub_title` of a DOI-less source to words not in its logged text → refused (this is the
2026-08-19 class: the case must exist); a declination's reason corrected → old reason is not lost (it stands in
the returned `was` and the migration; say so in the docstring, since the table has no notes column).

**Risk.** Medium. Titles are the field class of the 2026-08-19 fabrication: the guard is "in the bytes logged for
this very source", and GAP-752 names eight sources whose files are logged under another source's number, for
which a true title is refused (right) until that data is repaired. **Answers.** A-5, A-6, A-8, B-11, part of B-12;
T-4 (second half).

## P-9 Help text and three parser slips

**Without it.** Time only: sessions probe `amend-extraction --field zzz` to see the list (GAP-482, 7 sessions in
the window) and each probe is filed as a problem; a sentence is passed to `--harm-finding`; a repeated
`--distinct-from` keeps the last value (five tries in run 11); a sentence typed in `--locator-status` is refused
only by the writer (12 in run 1).

**File.** `scripts/db.py`, parser section of `main()` and `_NOT_AMENDABLE_SVE`, `amend_extraction`.

**Changes.**
1. `amend-extraction --field` help: append `f" Not amendable: {', '.join(sorted(_NOT_AMENDABLE_SVE))}."`.
   `amend-source --field` help: append `f" Amendable: {', '.join(_AMENDABLE)}."`.
2. `_NOT_AMENDABLE_SVE` reasons: for `notes`, `harm_finding` and the locator group (`locator_scheme`, `loc_*`)
   end the reason with "; corrected with db.py correct-cell --table source_value_extractions (or source_clauses
   for a figure placed by its clause)". Split `notes` and `harm_finding` out of the tuples they share if the
   shared reason would otherwise become false for the other members. **Keep `_sve_locator_fields` working: it
   selects the locator group by comparing reason strings, so change that group's one shared string, not single
   members.** In `amend_extraction`'s first refusal, when `field in _NOT_AMENDABLE_SVE`, append
   `f" {field}: {_NOT_AMENDABLE_SVE[field]}."`.
3. `add-gap --distinct-from`: add `action="extend"` (keep `nargs="+"`). `add-candidate --locator-status`:
   `choices=dbcore.schema_choices("search_candidates", "locator_status")`. `log-search --harm-finding`:
   `choices=[0, 1]`, help "1 if the search surfaced a failure or harm; its words go in --findings-note".
4. `add-alias --alias-type` help: append "SYNONYM only if the phrase alone names the term and nothing wider; a
   general word used for it in context is BROADER."

**Callers.** `_sve_locator_fields` (above). `python3 scripts/audit/derived_not_curated_audit.py` after the edit.
**Test.** `db.py amend-extraction --help | grep -c "Not amendable"` prints 1; `db.py add-gap ... --distinct-from
GAP-1 --distinct-from GAP-2 --dry-run` keeps both (assert in `test_db_amend_writers.py`); an existing test that
`add-extraction --clause-id` refuses each locator field still passes (it reads `_sve_locator_fields`).
**Risk.** None seen. **Answers.** A-3, A-20, B-8, C-6 (help half).

## P-10 A length written `1m30` is one number for the translation check too

**Without it.** `record-translation` refuses a correct English "1.30 m" for a French "1m30" (dropped 1 and 30,
added 1.30), while `add-extraction` reads it as 1.30 since GAP-815. The next items in the queue are French
(`db.py next-run`). Eleven values were set by hand before the first half was fixed.

**File and functions.** `scripts/db.py`: `_require_stated_numbers`, `translation_number_gaps`.

**Change.** Give the pattern one home: a module constant
`_METRES_CENTIMETRES = re.compile(r"(?<![\d.,])(\d+)(?:[mM]|\sM\s)(\d{2})(?!\d|[.,]\d|\s?(?:mm|%))")` with the
comment now above the inline regex. `_require_stated_numbers` uses `_METRES_CENTIMETRES.findall(text)` (no change
of behaviour). In `translation_number_gaps`, before `_cjk_to_arabic`, pass both texts through
`_METRES_CENTIMETRES.sub(r"\1.\2 m", text)`, so the original states 1.30 and not 1 and 30.

**Callers.** `translation_number_gaps` is read by `record-translation` and the review path
(`grep -n "translation_number_gaps" scripts/`). `retrieval_log.number_tokens` is not touched (it "names no word
of any language", and every number rule reads it).
**Test that can go red.** `db.translation_number_gaps("Un espace de 1m30 de long", "A space 1.30 m long", "1.30")`
returns `([], [])` (today `(['1', '30'], [])`); `("3 m 10 places", "3 m, 10 places")` still `([], [])`;
`("1m30", "1 m")` reports 1.3 dropped. Add to the test file that holds the T-008 cases.
**Risk.** Low; the pattern is as narrow as it was. **Answers.** B-4.

---

## P-11 A quote that runs over a page break is found; a mining refusal names its real cause

**Without it.** Wrong content on main: a sentence crossing a page cannot be quoted, so quotes were cut at the break
and lost the part that decides them (F-742: a braille duty; F-772, the repair cut again, both HIGH; F-495: a
clause on slopes above 6 %). GAP-760, GAP-962.

**File and functions.** `scripts/research/retrieval_log.py`: `_Artefact.body`, `check_artefact_link` (the message
"a payload fetched before 2026-09-13").

**Changes.**
1. `_Artefact.body`: `self._body = normalise_quote(PAGE_MARKER.sub("", text)) if text is not None else None`.
   `PAGE_MARKER` is the module's own pattern, defined further down the file; it is read when the method runs.
   One comment line: the tool's own page marks are not the source's words.
2. The `ValueError` for a manifest line with no `ref_id` reads: "{rel_path!r}: was fetched with no --ref-id, so it
   cannot be linked to a mining search; fetch the list again with --ref-id {mined_ref_id}."

**Inputs and outputs that change.** **Changes results**: a quote spanning a page mark now verifies; nothing that
verified before stops verifying, unless a stored quote itself holds the literal text of a page mark: none does
today (`select count(*) from source_value_extractions where claim_text like '%[PDF page %'` gave 0 on 2026-12-25;
re-run it).

**Callers to sweep.** `body()` is read only by `locate_quote` (`grep -n "\.body()" scripts/`): both loops. The
page count for `record-scan` reads the file itself with `PAGE_MARKER.finditer`, not `body()`: unchanged. A check
that places a quote on a named page: none exists (`grep -rn "PAGE_MARKER" scripts/`). Tests that pin the old
mining message: `grep -rn "fetched before 2026-09-13" scripts/tests`.

**Test that can go red.** In the test file that exercises `locate_quote` (`grep -ln locate_quote scripts/tests`):
a derived text "… Bei mehr als 6 % Nei-\n[PDF page 12 of 30]\ngung ist ein Hublift …" logged for a source; the
quote "Bei mehr als 6 % Nei- gung ist ein Hublift" is `scoped` (today `missing`); a quote not in the text stays
`missing`.

**Not covered.** A running head or footnote printed between the halves still splits the quote: such a sentence is
two rows or waits on a gap. A hyphen at the break stays in the quote as the file has it.
**Makes deletable.** GAP-760 closes. **Risk.** Low. **Answers.** C-5, B-10, GAP-760; T-11 (second point).

## P-12 The capture refuses a scratch copy that main has moved past

**Without it.** A correction merged to main while a run works is silently written back to its old value by that
run's migration: the capture compares the scratch copy with main cell by cell and emits the scratch's value. The
blocking reproducibility check compares row counts and sees nothing. Repair sessions merged between runs on 24 and
25 December; step 0 stops a second research run only. No reverted cell was found; none was searched for. GAP-065,
GAP-359 (P1).

**Files and functions.** `scripts/research/emit_batch_sql.py`: `emit`; `scripts/migrate_db.py`: `run_migrations`.

**Changes.**
1. `emit`, after the schema-version test: when both databases have a `data_migrations` table, compute
   `ahead = canonical migration_ids - scratch migration_ids`. Read the running session from
   `scratchpad/CURRENT` (`dbcore.REPO_ROOT / "scratchpad" / "CURRENT"`, stripped, `session_` prefix removed; absent
   file → no own session). `foreign = [m for m in ahead if m.split("_", 2)[-1] != own]` (an id is `data_<14 digits>_<stem without session_>`). If `foreign`:
   exit with "ERROR: main has moved since the scratch copy was taken: {n} data migration(s) of other sessions are
   applied to the canonical database and not to the scratch ({first three}). An UPDATE captured now could write an
   old value back over their corrections. Copy the scratch again from the current canonical database and replay
   the batch." The session's own first migration (applied to canonical between its two captures) is not foreign.
2. `emit`, the same-file refusal: append "GUIDEBOOK_DB_PATH is set to the scratch copy: --canonical defaults to
   it, so name the canonical database with --canonical data/guidebook.db."
3. `migrate_db.run_migrations`: first printed line `print(f"Database: {DB_PATH}")`.

**Inputs and outputs that change.** **Changes results**: a capture that succeeded on a stale copy is now refused;
the session replays on a fresh copy (runs keep a replay script). No new file, no new step.

**Callers to sweep.** `emit(` is called by `main` and by `selftest` (synthetic databases without a
`data_migrations` table: the test is skipped for them, by the "both have the table" condition); other callers:
`grep -rn "emit_batch_sql" scripts .claude governance/check-registry.yaml`. Tests that parse `migrate_db` output's
first line: `grep -rn "Current schema version" scripts/tests`. Skill prose: run-pipeline "Open once" says the
emitter "does NOT see a value `main` has since corrected": replace by "refuses a scratch taken before another
session's data migration was applied" (implementer 1 makes this edit with P-3).

**Rules.** Rule 8: the base is read from the table that already records it; nothing is typed. `scratchpad/CURRENT`
holds the session stem (CLAUDE.md section 7) and migration ids end in the stem without `session_`
(`emit_data_migration.slugify_session`): verify on `select migration_id from data_migrations order by rowid desc limit 5`.

**Test that can go red.** In `selftest()`: two copies with a `data_migrations` table; add a row
`data_20990101000000_other-session` to the canonical only → `emit` exits naming it (today it emits); add instead a
row ending in the stem written to a temporary `CURRENT` → emits. Give `emit` an optional `own_session=None`
argument for the test rather than writing the real `scratchpad/CURRENT`. Registered as `emit_batch_sql_selftest`.

**Makes deletable.** The hand-kept `canon.sha` of runs 3 and 11; the skill's warning sentence.
**Risk.** Medium: any data migration of another session applied mid-run forces a replay near the run's end. That
is the cost of not losing a correction, and a reason for the orchestrating session not to merge repairs while a
run is at work. A session that merges `origin/main` into its branch and applies the new migrations to its
canonical copy mid-run is refused, correctly. **Answers.** A-12, A-13, T-9.

## P-13 The batch gate asks for a grade for every group a study's figures are linked to

**Without it.** A study's figure is shown for a group the study did not include, with no note that it is a proxy:
the gate asks only that the source has some grade (F-722, F-779). Of the source-and-group pairs written since
23 December on tier 1 to 3 sources, 10 of 58 have no grade (the query below; re-run it).

**File.** `scripts/audit/research_batch_dod.py`, the R13 block.

**Change.** Keep the existing test. Add, with the same session scope and under the same rule id: the pairs
`(x.ref_id, l.identity_code)` from `v_live_lens_links l JOIN source_value_extractions x USING (extraction_id)
JOIN evidence_sources s ON s.ref_id = x.ref_id` where `l.identity_code IS NOT NULL`, `s.tier BETWEEN 1 AND 3`,
the link was created by the session in scope (`l.created_by_session`), and no `evidence_population_match` row has
that `ref_id` (or `source_ref`: the block above reads `ref_id`; use the column it uses, after checking which is
filled: `select count(*), count(ref_id), count(source_ref) from evidence_population_match`) and
`target_population = l.identity_code`. Fail naming the first five pairs: "linked to figures of this source with no
population grade for the group: grade it EXACT, PARTIAL or PROXY (add-population-match)". The pass line prints
both counts examined.

**Changes results**: a run that links a group to a study's figure without grading it goes red at `/batch-done`
until it grades the pair. Rows of earlier sessions are out of scope of the gate, as now.
**Callers.** `governance/check-registry.yaml` entries naming `research_batch_dod.py`: read their `note:` and
`floor_basis:` for a sentence that restates R13 as "presence only" and correct it. research-run.md step 5 (P-1).
**Test that can go red.** Run the gate with `--session` of a window session known to have an ungraded pair (take
one from the query) on a scratch copy: FAIL R13 naming it; after `add-population-match` for the pair: pass. If the
file has a selftest or fixture test (`grep -ln research_batch_dod scripts/tests`), add the case there.
**Risk.** Low; the remedy is one call per pair. **Answers.** C-13.

---

## Not done, and why

| Proposed by | What | Why not now |
|---|---|---|
| Top-down T-1 | One committed loading script in `scripts/research/` | The part every run shares is a 40-line caller; the constants that caused the findings are in each run's own `load_rows.py` and would stay there. Nothing would make a run use the committed one. P-1 states the rule; its measure says when to revisit. |
| Top-down T-4 | Critic before the first migration | Withdrawing and rewriting a row is possible after the first migration exactly as before it; what forced hand fixes was cells with no verb. Hand fixes fell from as many as 108 in a run to 5 in run 14 (runs 4 and 10 also had under ten) (`select fixed_in_session, count(*) from gap_handfixes group by 1`). One run is thin evidence: re-check after five. |
| Top-down T-4, bottom-up A-6 | Turn the list of correctable cells into a list of exclusions | P-8, "Why the list stays a list". |
| Top-down T-6 | File a figure with no unit as a statement about a provision | Glossary section 7 item 58: open for the owner, "nothing is built until the owner answers". OD-185. |
| Top-down T-8 | Take the per-verb refusal lists out of the pipeline skill (73 KB) | Each sentence would have to be checked against the refusal that replaces it; not verified here. Later instruction work. |
| Top-down T-11 | Derive a quote's page; count the result list | The page is now corrected by `amend-extraction`; a new derivation is new code for a typed cell that a reader checks. |
| Top-down T-10 | List open rows that have no occurrence (178) | They are listed by `db.py gaps`; the register view joins occurrences, and changing a view rewrites the database file. |
| A-4 | `amend-source` cannot set a verification method | Not met by any of the 14 runs. |
| A-7 | A verb to change a quote or a qualitative value | A different quote is another row (D-0168): retire and rewrite, by instruction (P-1). |
| A-11 | Order of UPDATEs when two rows exchange a unique value | Met in one run; fails loudly at migration time. |
| A-14 | Exemption flag on `relate-extraction`; narrower "would have verified" test | Two occurrences; narrowing the test loosens the rule that a quote be in the bytes. |
| A-15 | `REPAIRED` accepting a commit | No research run changes code; the reason text already says "accepted". Counts of "disputed" overstate dispute until then: say so when quoting them. |
| A-16 | Replace a parameter's direction or its kind's warrant | The instruction against inferred directions is in force since 24 December; kind warrants: two runs. |
| A-18 | Verified for statements about provisions | Nothing reads that status today; what "verified" means is the owner's (OD-186). |
| A-19 | A verb that adds a unit | A wrong factor corrupts every comparison of that unit; OD-185. |
| A-23 | Delete `gap_mining`, its verb and its audit (0 rows) | A schema migration while runs are live. P-1 says where a gap's search is logged. Do it in the next schema change. |
| C-14 | Widen the attestation's commit pattern | `adherence_log_audit` looks the value up by exact text in the list of doctrine states: a longer id would validate and match nothing. One occurrence. |
| N-1 | A refusal of e-mail addresses in commands | The instruction is moved to where the services are called; if it fails again, weigh a hook then. Told to the owner. |
| collate.py | Its error pattern matched 16 ordinary lines | This audit's own tool; re-run it for run 15, read section 6 of `register.md` with that in mind. |

## (a) Data work for a later, separate change (research-side pull request, verbs only)

1. Close register rows: the 21 right refusals of group A-N1 and the 8 network rows of A-N2 (`CLOSED-INVALID`,
   reason); the 24 rows of A-N4 as fixed with their commit (d6a94353, 83b52e20, 9ef5168a, 1ea60de, bb79b11) or
   migration; 088 as duplicate of 034; 086, 091, 092, 034 with their own analysis; GAP-760 after P-11; GAP-990
   after P-5; GAP-735, 818, 766, 991, 487 after P-6; GAP-481 after P-7.
2. The 58 rows closed as fixed with a reason only cannot be re-closed (no verb reopens): leave; `issues` now shows
   those that recur.
3. Correct with the new cells of P-8: titles of REF-01017 and REF-00994; any alias the provenance audit lists as
   re-judged.
4. Retire and rewrite the seven live short quotes of GAP-372; the English renderings of GAP-368.
5. Grade the ungraded source-and-group pairs P-13's query lists.
6. One candidate whose `found_under_slug` differs from its search's slug (P-6's query).
7. Files of eight sources of `session_2026-12-06-acoustics-research` logged under other sources' numbers (GAP-752,
   GAP-012; merge the two rows).
8. Figures held in words in gaps for want of a unit or parameter (GAP-447, 882, 902, 903, 974, 980): refile when
   OD-185 is answered.
9. Rows and English texts the adjudicators of runs 8 and 10 to 14 left "to be read by another instance"
   (`work/qc_rows.json`, `work/translations_for_review_qc.json` in each folder): read or name as preliminary.
10. Repairs not yet read by any critic: run 14's second migrations; whatever run 15 leaves.
11. The three pre-reset locator rows holding another work's DOI or title (GAP-008, 030, 445).

## (b) Questions only the owner can answer

Highest number in use: OD-182 (`git grep -ohE 'OD-[0-9]+' -- ':!transcripts' | sort -t- -k2 -n | tail -1`; a
transcript of 2026-12-25 offers "OD-183 (next number)" to a subagent and the question was never put). Run 15
(`origin/claude/research-run-20261225-0245`) was at work when this was written and held no OD-183 at 03:14 UTC; if
it has taken the number since, renumber these before they are put. Looked up first in
`governance/owner-rulings-guide.md`: none is settled there. OD-177 to OD-182 (tier and grey of reports, position
statements and surveys; the weight of a norm a source takes over) stand open and decide the markers of the sources
listed under findings F-468, 507, 539, 579, 666, 667, 679, 715, 734, 757, 778; they are not asked again here.

- **OD-183. How many recorded statements may one run write?** The limit is three sources read whole; a whole code
  gave 616 statements in one run and 443 in another in 48 minutes. The critic and the adjudicator read a sample of
  much the same size whatever the run's size, so the share of rows nobody but the second reader opened grows with
  the run. *Default meanwhile:* the limits stay; nothing is planned.
- **OD-184. May a topic leave the queue while leads found for it are unread?** An item counts as covered when each
  kind of search has been logged. 453 leads wait unread against 62 admitted
  (`select disposition, count(*) from search_candidates group by 1`), disabled people's own work among them.
  *Default:* as now; a run's report says "searched", not "read".
- **OD-185. Units the vocabulary lacks.** Figures in torque, speed, angle, frequency, gloss, area ratio and counts
  are kept in the words of gaps because a unit enters only by a schema change with its quantity kind. Should a run
  be able to add a unit, or do you want the list to approve in batches? *Default:* figures stay in gaps, with their
  quotes; one schema change per batch of units when you say.
- **OD-186. May a statement about a provision be marked verified?** Today none can (1,759 are preliminary:
  `select count(*) from source_value_extractions where provision_term_id is not null and retired_at is null`),
  because a reading is recorded against parameters only. A full reading of the whole source plus the second
  reader's report would be the same warrant a figure has. *Default:* they stay preliminary; nothing shown reads
  that status yet.
- **OD-187. Two sentences of `CLAUDE.md` section 7, yours to change.** (1) "Run it whenever the grep below prints
  0 ... if the harness classifier blocks it, ask the owner to run it": the permission check refuses the script
  every time, and the run instruction says not to run it. Proposed: "SessionStart runs it; a session does not. If
  the grep prints 0, tell the owner." (2) The Internet Archive paragraph: snapshots were unreachable from the
  routine's environment on 23 to 25 December (28 failed fetches in 7 sessions). Proposed: add "one attempt per
  blocked source". Also for section 1's list of agents: `second-reader`. *Default:* `CLAUDE.md` is not edited; the
  run instruction carries the cautious form of both.
