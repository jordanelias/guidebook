# Plan of changes from the audit of the research runs of 23 to 25 December 2026

Third and last version, 2026-12-25, after both rounds of the adversarial check in `CRITIC.md`. Written against
commit 61f34f8f, which holds research run 15. **Every count quoted below was taken before run 15 merged and may
have moved: re-run the command beside it, never trust the figure.** Line numbers are of that commit; **locate by symbol, not by line**.
Read `AUDIT.md` for what was found and `handshake.json` for which finding each part answers.

## What changed from the first version

- **Added: P-14**, the owner's answer of 2026-12-06 on GAP-388 ("Yes, accept a figure with no lens"), which the
  first version wrongly put to him again.
- **Dropped whole: P-10** (the translation number check), **P-13** (the wider population gate) and **P-8**
  (`correct-cell` on an alias's note: for 338 aliases the provenance is read from words inside that note, so
  rewriting it can lose or forge it; critic 1, second round, ran it).
- **Dropped in part:** the refusal of "closed as fixed" in P-4; the candidate's edge, pointer and re-attribution
  changes in P-6; the alias retyping, `--replaces` and derived labels in P-7; the reason strings in P-9; the stale-copy refusal in
  P-12; the Internet Archive sentences and the rule on the session record in P-1 to P-3.
- **Third version:** P-8 dropped; P-11 moved to implementer 2 so that no file is shared; the second round's eight
  and seven points fixed in place; a section on research run 15 added.
- The settling of each critic finding is in "The critics' findings, settled" near the end.

## How to read this plan

- **Tooling only** (rule 10): no research rows, no data repair, no hand SQL. **No part changes the database schema,
  `data/guidebook.db`, or any file under `scripts/migrations/`.** A research run is live; nothing here needs it stopped.
- Section 8's order was applied to each cause: nothing, then an instruction, then reuse, then deletion, then the
  smallest code. No table, verb, check, view or script is added. One agent file is added (P-2); it replaces a
  brief each run rewrote. P-14 removes two refusals and one test assertion.
- A change that could put wrong content on main to save time was dropped, not guarded (owner: least machinery).
- Every behaviour change that alters a result already seen is marked **Changes results**.
- **For the implementer.** Follow the text literally. Where a part gives "exact text", the old text may run over
  line breaks in the file: find it by its first words, replace all of it. Each part names every test expected to
  go red and how it is rewritten; a test not named that goes red means stop and report, never loosen it.
  **`scripts/tests/test_db_amend_writers.py` has two failures on untouched code, T126-29 and T126-34** (both near
  the string `T126-29`, about the scope marker and list (iv) of `code_value_identity_audit`). They are not caused
  by this plan and are not to be fixed, skipped or edited here; record their state before the first edit
  (`GUIDEBOOK_DB_PATH=<scratch> python3 scripts/tests/test_db_amend_writers.py 2>&1 | grep -E "FAIL|T126-(29|34)"`)
  and report the same two, and only those, after the last.
- `.claude/skills/run-pipeline/SKILL.md` is a symbolic link to **`skills/run-pipeline_SKILL.md`**. Edit and grep
  the `skills/` file; `grep -r .claude/skills` does not follow the link.

## Implementation order and who touches what

| Implementer | Parts, in this order | Files |
|---|---|---|
| 1 (instructions) | P-1, P-2, P-3 | `.claude/commands/research-run.md`, `.claude/agents/second-reader.md` (new), `.claude/agents/antagonist.md`, `skills/run-pipeline_SKILL.md`, `governance/owner-browser.yaml` (one sentence, P-3 item 7) |
| 2 (`scripts/db.py` and the quote check, one person, one after another) | P-11, P-14, P-4, P-5, P-6, P-7, P-9 | `scripts/research/retrieval_log.py`, `scripts/tests/test_scan_contract.py`, `scripts/db.py`, `scripts/tests/test_db_amend_writers.py`, `scripts/tests/test_db_integrity.py`, `scripts/tests/test_issue_register.py`, `scripts/tests/test_run_pipeline_refusals.py` |
| 3 (other scripts) | P-12 | `scripts/research/emit_batch_sql.py`, `scripts/migrate_db.py` |

Implementer 2 does **P-11 first**: until its fixture is rewritten, `test_scan_contract.py` stops early and P-7's new
cases in that file would never run.

No file is shared between implementers. Implementer 1 writes the prose that names what 2 changes (P-2 states the
report P-5 reads; P-1 and P-3 state P-14's rule): **one tooling pull request holds all three**, merged by the
orchestrating session **between runs, when no research run stands between its second reading and its marking**
(P-5 changes what a report must hold).

For every part, after the edit: `python3 scripts/run_checks.py --selftest`, then the part's own test; once at the
end `scripts/preflight.sh`. Run every `db.py` call of a test on a scratch copy (`GUIDEBOOK_DB_PATH` inline).

---

## P-1 The run instruction: say the rules whose absence caused the findings

**Without it.** Wrong content on main: a loading script set, by one constant for every row of a run, whose figure
it is, how it was measured and which group it concerns (58 `echo_of`, 25 `root_ref_id` and 15
`measurement_paradigm` cells later changed by hand; findings F-443, 466, 473, 488, 498, 567, 575, 604, 605, 642,
650, 652, 655, 680, 681, 702). Notes rest on a search tool's answer that is saved nowhere (F-570, 609, 633, 661,
725, 748). Time: one mistake in a loading script refused once per row (GAP-783: 145 in eight seconds; GAP-476:
156; GAP-581: 83 in 11 sessions; GAP-481 in 8 of 14 runs).
(The first version said a constant also set the kind of synonym. It did not: every run's `terms.py` types each
word. Those 43 cells were misjudged one by one; P-3 item 3 and P-9 item 3 answer them.)

**File.** `.claude/commands/research-run.md`. Keep every sentence not named here.

**Changes.**

1. Step 1, replace the last sentence (`Read \`db.py issues --open\`, so that a problem met before is not met as new.`) by:
   "Read `db.py issues --open --match <verb>` for the verbs the run will use (`add-extraction`, `add-lens-link`,
   `add-alias`, `add-candidate`, `log-search`, `relate-extraction`, `record-translation`), not the whole list.
   Look a table's columns up before the first SELECT on it:
   `python3 -c "import sqlite3,sys;print([r[1] for r in sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True).execute('select * from pragma_table_info(?)',(sys.argv[1],))])" <table>`."
   (No file is written: the first version's `schema.txt` needed a folder `/session-open` does not make.)
2. Step 3, add these four bullets (the fourth is a sentence moved from the end of the file):
   - "A note on a search, a candidate or a gap says only what the saved result list or a fetched page shows. What
     the search tool's written answer adds (a figure, a date, a description) is saved nowhere and is not written
     down until the page is fetched."
   - "A source reached without a keyword search is admitted through the record of how it was reached: a list, an
     index or a source the owner supplied is logged as one (`log-search --origin lead-index` or
     `owner-supplied`, R17); a reference list is citation mining; an older candidate keeps its own search. Never
     through a keyword search fired after the source was found. Fetch it with `retrieval_log.py` first and read the
     logged file only."
   - "A search made to close a gap is logged with `log-search --gap-id`."
   - Move here, from the file's last paragraph, the sentence "Never type the owner's e-mail address into a
     command, a query or a file, nor give one to a service that asks for contact details." and add: "Unpaywall and
     Crossref's polite pool ask for one: use them without it or not at all." Leave "The repository is public ..."
     and the sentence on large files where they are.
3. Step 5, add these bullets (before the bullet that begins "Translations are reviewed"):
   - "**Judged cells are written per row, by whoever read the passage, in the rows file**; never by a constant, a
     table of defaults or a pattern in a loading script. They are: whose figure it is (`--figure-role`,
     `--root-type`, `--root-ref-id`, `--echo-of`), how it was measured (`--measurement-paradigm`, `--device-class`),
     each group with its basis, its words and its reason, `--stated` of a relation, an alias's type, and the harm
     mark. The owner's worked default for mounting heights and clearances (`run-pipeline` section 4) is written
     on a row because its reader judged the row to be such a value."
   - "**A figure whose passage and context settle no group is written with no lens flag** (owner, 2026-12-06:
     'Yes, accept a figure with no lens'); a group is never added to get a row past a tool. Judgment adds the
     groups: before the second reading, list the figures and statements that have none
     (`python3 -c "import sqlite3;print([r[0] for r in sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True).execute('select extraction_id from source_value_extractions x where retired_at is null and not exists (select 1 from v_live_lens_links k where k.extraction_id=x.extraction_id) order by 1')])"`,
     with `GUIDEBOOK_DB_PATH`'s file in place of `data/guidebook.db` while on the scratch copy) and add each group
     the passage or its context warrants (`add-lens-link`). The pull request text gives that list's length as left
     at the end, by the same command, not by hand."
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
     related (`relate-extraction --relation condition_on`) in the same step; a form the term holds as a legacy
     `TRANSLATION` is typed first with the `correct-cell` call the refusal prints, then `add-alias`; a wrong group
     link is retired (`retire-lens-link`) and the right one added; a length written `1m30` is rendered `1 m 30` in
     English, as the reviewed translations 1633 to 1644 do (`1.30 m` is refused by the number check)."
   - "Mint the terms and parameters a reading found (`add-term`, `add-parameter`) before
     `record-scan --mode catalogue`: a catalogue reading covers the parameters that existed when it was recorded."
   - "A wrong quote, or a qualitative value that should be other words of the quote, is not corrected in place and
     not by hand: `retire-extraction`, then write the row again."
   - "Each identity group that figures of a tier 1 to 3 source are linked to has a grade for that source
     (`add-population-match`, which takes identity codes); the grade says who was studied, whatever the link's
     basis."
   - "A source whose grade waits on an open OD question is not regraded by a later run."
4. Step 5, replace the whole bullet that begins "Translations are reviewed by a second instance" (to "before it is marked.") by:
   "Translations are reviewed by a second instance. An English text the reviewer changed is recorded as a new
   translation in the reviewer's name and reviewed by another instance; the script that applies a review copies
   verdicts and writes no wording or reason of its own. Figures are written preliminary and every one is read
   against the source by the `second-reader` agent (`.claude/agents/second-reader.md`), whose brief is passed
   unchanged with the packet's path and the list of files to read. Its packet and its answer have the shape that
   file gives, both saved under `scratchpad/<session>/` and named by repository-relative path. Every entry under
   `missing` becomes a row or a line of a named gap, and every fault is applied, or answered in
   `scratchpad/<session>/reader-faults.md` (one line per fault not applied, with the reason), which the critic's
   brief names, before the critic. Mark verified the figures found right, giving the answer's path in `--reason`
   (`amend-extraction` compares the packet with the row as it stands). A corrected figure is read again as it
   stands, by someone who did not write the correction's words, before it is marked."
5. Step 5, the bullet "A question only the owner can answer: ...", replace by: "A question only the owner can
   answer: take the more cautious choice that can be undone, tag it, and number it with the next OD-n: the highest
   in `git grep -ohE 'OD-[0-9]+' origin/main -- ':!transcripts' | sort -t- -k2 -n | tail -1`, plus one (fetch
   first)."
6. Step 6, add as first sentence: "This step is the one home of the hand-fix rule for a research run."
7. Step 7: replace the words "**and the previous run's repairs, which nobody has read since they were made**: the
   migrations this names, with that session's `spot-repairs.jsonl`:" by "**and everything written to main since
   the last research run's first migration, which no critic has read**: the migrations this names (leave out this
   run's own), with the `spot-repairs.jsonl` of each session named in them:". Replace the code block's command by:
   ```
   python3 -c "import sqlite3; c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True); print(c.execute('''SELECT migration_id FROM data_migrations WHERE applied_at > (SELECT min(applied_at) FROM data_migrations WHERE migration_id LIKE '%' || replace((SELECT subject_session FROM adversarial_passes WHERE subject_session LIKE '%-research-run-%' ORDER BY pass_id DESC LIMIT 1), 'session_', '')) ORDER BY applied_at''').fetchall())"
   ```
   Keep "Run it before this run's own pass is recorded." Add: "The critic's brief also hands over this run's
   `spot-repairs.jsonl` and names the cells no second reader was asked about (an alias's type, a relation's
   `--stated`), so that its sample starts there."
8. Step 7b, add: "Rows and English texts the adjudicator itself writes or changes are read by a `second-reader`
   before they are marked; those not read stay preliminary and are named in the pull request text."
9. Step 8, add: "A software row of the register (`gaps.category` SW) that this run opened for a refusal that was
   right is closed `CLOSED-INVALID` with `--resolution-kind reason`. A run closes no other software row. A
   research gap its own evidence answers is closed as before."

**Not in this part, on purpose.** Nothing is added to the session record (`sessions/<stem>.md`): the owner's
answer of 2026-12-05 (item 2) says it is no longer required for every session, so new duties go to the pull
request text, which step 9 already requires. Step 3's mention of `multilingual-research` is left: retiring that
skill is an owner answer not yet applied (list (c)).

**Callers to sweep.** `workplan/2026-12-23-research-routine/PLAN.md` section 2.2: no edit. `.claude/commands/batch-done.md`:
`grep -n "issues --open\|spot-repairs" .claude/commands/batch-done.md`; edit only a sentence that contradicts the
above. `skills/run-pipeline_SKILL.md`: P-3.

**Rules.** Rule 7a: figures quoted in the new text carry their gap or translation number. CLAUDE.md is not edited.

**Shows it works.** Run the step 7 command on the database: it prints every data migration applied after the
first one of the last research run that has a recorded critic's pass (on 61f34f8f that run is run 15 and five
migrations are printed; the old command printed at most the one a `REPAIRED` finding names). Run the step 1 command with `gaps`. No test goes red
(prose only). Then the measure, over the next five runs, with `db.py issues`: occurrences per session of GAP-581,
GAP-526, GAP-783, GAP-476 and GAP-481, and findings whose claim is a constant applied to all rows.

**Honest limit (critic 2, finding 7).** This asks the author who wrote the constants to stop. What reads the
result: the second reader, for the cells P-2 now names (role, `echo_of`, measurement, groups, harm); the critic's
sample, for an alias's type and a relation's `--stated`. If the measure does not fall, a committed loading
script is the next step ("Not done").

**Makes deletable.** Each run's `reader_brief.md`. **Risk.** The file grows by about 40 lines read every run.
**Answers.** A-1, A-2 (order), A-10 and B-5 (by instruction), A-21, A-23, B-4, B-9, C-3, C-4, C-7, C-10, C-11,
C-12, C-13, C-16, C-N6; T-1, T-3, T-7, T-8, T-13.

## P-2 One standing brief for the second reader

**Without it.** Each run writes its own brief; only three runs kept one and no two agree. None asked whether a
sentence states a harm, and readers' lists of missing statements were applied in part (35 findings under C-1, in
every run from 2 to 12; F-720, 743, 770, 809). Packets and answers change shape per run, so scripts guess keys
(`KeyError: 'unit'` 48 times).

**Files.** New `.claude/agents/second-reader.md`; two sentences in `.claude/agents/antagonist.md`.

**Change.** Create the agent file with front matter `name: second-reader`, a one-sentence `description`,
`tools: Read, Grep, Glob, Bash`, `model: opus`. Body: the text of
`scratchpad/session_2026-12-25-research-run-14-eu-fr/work/reader_brief.md` made general (no source list, no session
name: the caller appends the packet path and the saved files of each source), with these changes:

- Check 5 becomes: "role: claim = the source asks for it itself; finding = it reports it or says something falls
  short. `echo_of` names the standard or work the source takes the figure from, and is empty when the source
  states the figure as its own. Report a wrong role as a fault with field `role`, a wrong or missing `echo_of`
  with field `echo_of`. **Do not fault `root_type` or `root_ref_id`**: a figure a source states as its own rightly
  carries the source's own number as `root_ref_id` and a kind as `root_type`."
- Add check 8: "harm: a sentence saying a thing hurts, endangers, fails or shuts people out is a finding with the
  harm mark, and the favourable figure beside it is a row too. Report a missing mark as a fault with field `harm`."
- Add check 9: "measurement: `measurement_paradigm` and `device_class` say how the source measured; report one the
  passage does not support as a fault with field `measured`."
- Add check 10: "groups: each group linked must be warranted by the passage or its context as the link's basis
  says. A figure with no group whose passage names one, or plainly concerns one, is a fault with field `groups`
  naming the group; a figure rightly left with none is `ok`."
- Add: "Look a table's columns up with `PRAGMA table_info` before a SELECT on it. The database is opened
  read-only. You have no Write tool: write your answer file with one Bash command."
- **The packet** (state it exactly): a JSON file under `scratchpad/<session>/`, `{"rows": [ ... ]}`, one object per
  figure, holding `id` (the `extraction_id`) and the six cells as stored, under the column names `claimed_value`,
  `claimed_unit`, `value_as_written`, `comparator`, `figure_role`, `setting` (JSON `null` where empty), and beside
  them the quote, its place, the subject, the English, the group links with their bases, the relations, `echo_of`,
  `root_type`, `root_ref_id`, `measurement_paradigm`, `device_class` and `harm_finding`.
- **The answer** (state it exactly): `{"packet": "scratchpad/<session>/<file>.json", "rows": [{"id": N, "ok": true},
  {"id": N, "ok": false, "faults": [{"field": "...", "problem": "...", "correct": "..."}]}, {"id": N, "ok": null,
  "why": "..."}], "missing": [{"clause": "...", "page": N, "quote": "...", "what": "..."}]}`. `packet` is the
  repository-relative path, never an absolute one. Every row of the packet appears once. `field` is one of quote,
  value, unit, comparator, subject, setting, where, role, echo_of, measured, harm, english, groups.

In `antagonist.md`, after the paragraph "**Read-only, always.**", add: "Look a table's columns up with
`PRAGMA table_info` before a SELECT on it."
(The first version also told the critic that the session record is not its subject. Dropped: critics found false
statements in records, F-525 and F-665, and nothing else reads that prose.)

**Callers.** `research-run.md` steps 5 and 7b (P-1 items 4 and 8). `amend-extraction` reads the answer (P-5): the
key names here and in P-5 must be identical. CLAUDE.md section 1 lists the agents by name: the owner's file
(OD-188).
**Rules.** Doctrine-adjacent (what counts as a fault): edited only by an Opus-class session.
**Shows it works.** P-5's test writes a packet and an answer of exactly this shape. No existing test goes red.
**Makes deletable.** `reader_brief.md` and `export.py`'s key choices in each run folder.
**Risk.** Readers may over-mark harm; the critic's harm lens and the writer's refusal of a harm mark without its
edge still bound it. **Answers.** C-1, C-8, C-9, C-11, N-8; T-8, T-13.

## P-3 The pipeline skill: remove the contradiction on hand fixes, add the missing tests of judgment

**Without it.** Two sentences forbid any hand fix while the run instruction and the owner's rulings (OD-123,
OD-129) allow a logged one; five findings were spent on the disagreement (F-568, 810, 811, 816, 824). General
words were filed as synonyms of narrow terms in five runs (F-441, 475, 547, 566, 611) because nothing says how to
choose a type.

**File.** `skills/run-pipeline_SKILL.md` (the real file behind the link).

**Changes.** Each old text below runs over a line break in the file; find it by its first words.
1. Old (lines 37 to 38): `If a verb or field you need does not exist, stop and file a GAP with \`add-gap\` (rule 10); never hand` + newline + `SQL.`
   New: "If a verb or field you need does not exist, file the problem (`issues.jsonl`) and go on. A cell no verb
   can write is fixed by hand only as `.claude/commands/research-run.md` step 6 allows (OD-123, OD-129): logged,
   on the scratch copy, never a way past a refusal that was right." Keep the sentence that follows ("If two rulings conflict ...").
2. In the paragraph "**When a writer refuses**" (one long line), old: "Never write the row by hand: the content
   waits in the refusal record, not in the database (`CLAUDE.md` rules 3 and 10; OD-54 is open)." New: "A row a
   writer refused for breaking a rule is corrected at the call and never written by hand (OD-129); the content
   waits in the refusal record. For a cell no verb reaches, see research-run step 6."
3. In section 1, after the sentence that holds `add-alias --alias-type` (line 68 and the lines it runs on to; add
   after that sentence's full stop): "SYNONYM only if the phrase alone, without its sentence, names the term and
   nothing wider; a general word used for it in context is BROADER. A definition says what the thing is, never why
   it is asked for."
4. In section 3 (line 255), before the sentence "Read the derivation against **every** parameter and lens, then
   `record-scan`", add: "Mint the terms and parameters the reading found before the catalogue `record-scan`."
5. In section 4 (lines 354 to 356), old: "`add-extraction` per stated" + newline + "figure: parameter, at least one
   lens (`--identity`, `--icf` code and name, `--needs`; an extraction" + newline + "is stated in at least one lens,
   D-0182)." New: "`add-extraction` per stated figure: parameter, and each group the passage or its context
   warrants (`--identity`, `--icf` code and name, `--needs`). A figure that settles no group is written with no
   lens flag (owner, 2026-12-06, GAP-388) and judgment adds the groups with `add-lens-link`; `cell-status` lists
   under judgment those of a parameter still without one." In the next sentence, "with a lens as for a figure" stays.
6. In the last paragraph ("**The issue register**"), old: "lists the known problems of a tool with how often each
   occurred" (runs over lines 589 to 590). New: "lists the known problems of a tool, those met in the most
   sessions first, with those closed and met again since".
7. `governance/owner-browser.yaml`, the description of `extraction_lens_links`: replace "A link can be retired,
   never the last one." by "A link can be retired." (P-14). Then `grep -rn "never the last one" governance skills .claude scripts --include=*.md --include=*.yaml --include=*.py`
   must print nothing.

Not edited: the three mentions of Wayback (lines 183, 202, 582) and "Open once"'s sentence that the emitter "does
NOT see a value `main` has since corrected" (it stays true: P-12).

**Callers.** `grep -rnE "never hand|Never write the row by hand" skills .claude/commands .claude/agents governance`
(the first pattern is one line's end; read each hit's next line) and edit any second copy the same way. CLAUDE.md
rule 10's clause on hand SQL disguised in a migration does not conflict and is not edited.
**Shows it works.** `grep -c "Never write the row by hand" skills/run-pipeline_SKILL.md` prints 0 (1 today);
`grep -c "is stated in at least one lens" skills/run-pipeline_SKILL.md` prints 0 (1 today);
`python3 scripts/run_checks.py --changed-from origin/main --explain` (the skill is read by checks that resolve the
verbs and flags it names). `skill_vocabulary_audit` is red on untouched code (42 words when critic 2 ran it): the
new prose must not raise that count; if it does, report the word, do not reword the rule. No test goes red.
**Risk.** Wording only. **Answers.** C-6, T-8; prose caller of P-4 and P-14 (rule 4; rule 7a, third shape).

---

## P-14 A figure that names no group is accepted; judgment adds the groups (owner, 2026-12-06)

**The ruling, applied, not asked again.** `references/project-standards.md`, "Owner answers 2026-12-06 (second
set)", item 4: *GAP-388: "Yes, accept a figure with no lens". `db.py add-extraction` stops refusing a figure
that names no lens; judgment adds the groups later.* Also `governance/owner-rulings-guide.md` section 2b ("Refuse
evidence lacking a classification? No", RULED). It supersedes, for a figure, the sentence "a value attached to no
lens is a value about nobody". D-0182 still governs a determination (a cell states at least one lens): untouched.
**Not ruled and not planned:** the mapping from a parameter's domain to groups, and accepting a figure with no
domain (halves 2 and 3 of GAP-388); the row stays open for them.

**Without it.** A refusal the owner overruled still stands on the commonest writer, and it is why a loading
script supplies a group for every figure: 8,735 of the live links have basis `context`
(`select basis, count(*) from v_live_lens_links group by 1`).

**Every consumer that assumes a figure has a group** (traced on 3ea6452a):

| Consumer | Assumes | Change |
|---|---|---|
| `db.py insert_extraction`, block `# --- the lenses ---` | refuses no lens | **changed** (1) |
| `insert_extraction`, block `# THE LENS WARRANT` | a basis and its words are always given | **changed** (1) |
| `db.py derive_extraction` | passes its lens through `insert_extraction` | follows; no edit |
| `db.py retire_lens_link` | refuses a figure's last live link, citing the overruled sentence | **changed** (2) |
| `db.py add_lens_link` | the figure exists and is live | none; it is how judgment adds a group |
| `db.py _warn_identity_omitted`, `_print_identity_proposals` | read the live links | none: the first prints nothing; the second prints its header and a "(none ...)" line |
| `governance/owner-browser.yaml`, description of `extraction_lens_links` | "never the last one" | P-3 item 7 |
| `db.py cell_status` | a lens filter selects figures by link | **changed** (3): lists the figures with none |
| view `v_live_lens_links` | lists links | none; a figure with none has no row |
| `scripts/assess/assess_cell.py` `_lens_clause`, `gather_extraction_links` | a figure reaches a cell only through a link | none: a figure with no link is linked `excluded` in every cell of its parameter with the reason "not stated in this cell's lens ... no live lens link", and hashed `:out`; adding a link later moves the hash, so `derivation_handshake_integrity` (K01) calls the determination stale |
| `assess_cell` "a cell states at least one lens (D-0182)" | about the cell | none |
| `scripts/audit/code_value_identity_audit.py` | its subject is figures **with** a link | none; its lists do not cover these figures: `cell-status` and P-1's command do |
| `scripts/audit/research_batch_dod.py` | no test of a figure's links (only its selftest seeds one) | none |
| `scripts/tests/test_db_integrity.py` T018-05 | every live figure has a live link | **assertion removed** (4) |
| `scripts/tests/test_db_amend_writers.py` T018-02, T018-09, T018-16, T126-07, T078-27, T078-22 | the two refusals; the line `[✓] T018-05` | **rewritten** (5) |
| `specifications` CHECK, `validate_evidence_state.py`, `validate_verification_consistency.py`, `test_evidence_cell_state_2_3.py`, `test_assess_cell_pilot.py` | the cell's lens | none |
| render | reads determinations | none |
| `skills/run-pipeline_SKILL.md` lines 354 to 356; `research-run.md` step 5; `second-reader.md` check 10 | prose | P-3 item 5; P-1; P-2 |
| `CLAUDE.md` section 6, "Zero links **after judgment** is a defect" | stands | the owner's file; nothing to change |

**Changes** (`scripts/db.py`).
1. `insert_extraction`. Replace the five lines from `if not any(lens.values()):` to the closing `"lens is a value about nobody.")` by:
   ```python
        # A figure that settles no group is recorded as it is; judgment adds the groups (owner 2026-12-06, GAP-388).
        if not any(lens.values()) and any(v is not None for v in (lens_basis, lens_basis_text, lens_basis_reason,
                                                                  lens_connection_ref)):
            raise Refusal("add-extraction: a lens warrant (--lens-basis, --lens-basis-text, --lens-basis-reason or "
                          "--lens-connection-ref) was given with no --identity / --icf / --needs. A warrant with no "
                          "group links nothing: give the group, or leave the warrant out and let judgment add both "
                          "(db.py add-lens-link). Nothing was written.")
   ```
   Further down, under `# THE LENS WARRANT`, put the three calls (`_require_lens_warrant`, `_require_connection_ref`,
   `_refuse_all_by_context`) inside `if any(lens.values()):`. After the INSERT, when `links` is empty, print to
   stderr `NOTE: extraction {extraction_id} states no group; judgment adds them (db.py add-lens-link).` and, only
   when `pid is not None`, the further words ` cell-status --parameter-id {pid} lists it under groups_unrecorded.`
   (a statement about a provision has no parameter and is in no `cell-status` list: the run instruction's command
   lists it). In the docstring replace the bullet "NO LENS AT ALL ..." (down
   to "land in one transaction.") by: "NO LENS IS ACCEPTED (owner 2026-12-06, GAP-388): a figure that settles no
   group is written with no link and judgment adds them. A warrant given with no group is refused. Since
   migration 131 (OR-1c) the lens is a set of LINKS ..." keeping the rest of that bullet from "Since migration 131".
   In the parser, the comment above `_add_lens_flags(p_ax)`: replace "At least one is required (D-0182);" by
   "None is required (owner 2026-12-06, GAP-388);".
2. `retire_lens_link`. Delete the comment line "# The link table's own live links ..." and the `if conn.execute("SELECT COUNT(*) ...) == 1: raise Refusal(...)`
   block under it. In the docstring replace "; and the figure's LAST live link, because a figure with no lens is a
   value about nobody (D-0182) and the schema no longer holds that rule." by ". A figure's last live link may be
   retired: a wrong group is worse than none, and judgment adds the right one (owner 2026-12-06, GAP-388)." In the
   `retire-lens-link` parser help delete " (never the figure's last live one)". In `add_lens_link`'s docstring
   delete the clause "since retire-lens-link refuses its last live link" with its brackets or commas.
3. `cell_status`, the dict `judgment = {... "owed": {...}}`: add the key
   `"groups_unrecorded": ids("SELECT e.extraction_id FROM source_value_extractions e WHERE e.parameter_id = ? AND e.retired_at IS NULL AND NOT EXISTS (SELECT 1 FROM v_live_lens_links l WHERE l.extraction_id = e.extraction_id) ORDER BY e.extraction_id", parameter_id)`
   with the comment "figures that state no group yet: owed `add-lens-link` at judgment (GAP-388); not narrowed by
   the cell's lens, since such a figure is in none". It sits beside `languages_unrecorded`, the same kind of list.
4. `scripts/tests/test_db_integrity.py`: delete the T018-05 block (the comment, the `try`/`except` and the
   `record("T018-05", ...)` call) and leave one comment: "T018-05 (every live figure has a live lens link) was
   removed with the rule it floored: owner 2026-12-06, GAP-388. Figures with no group are listed by
   `db.py cell-status` (judgment, groups_unrecorded)." **This is a supersession (rule 0), not a loosening:** left
   in, the assertion would turn the blocking battery red on main the first time the ruling is used.
5. `scripts/tests/test_db_amend_writers.py` (**expected red after 1 and 2, each rewritten so**):
   - **T018-09**: the call passes `*BASIS` and no lens code. Keep it and assert the new refusal:
     `r09.returncode != 0 and "links nothing" in out_of(r09)` and no figure or link written. Add **T018-09b**: the
     same call without `*BASIS` → `returncode == 0`, `n_figures() == nf + 1`, `n_links_now() == nl`, and
     `db.cell_status(<its parameter>)["stages"]["judgment"]["owed"]["groups_unrecorded"]` holds the new
     extraction id; then `add-lens-link` on it → the id is gone from that list. **Directly after T018-09b, read the
     baseline again: `nf, nl = n_figures(), n_links_now()`**, because T018-10 to T018-15 compare with it and
     T018-09b wrote one figure and one link.
   - **T126-07**: it passes `*CTX(...)` and no code. Assert `"links nothing" in out_of(r07_)`, nothing written;
     description "a code row with a warrant and no group is refused and writes nothing".
   - **T018-02**: now `r02.returncode == 0`; the figure has 0 live links; the count of rows in
     `extraction_lens_links` is unchanged; description "retire-lens-link retires a figure's last live link".
     Then put a link back on `fig_b` (`add-lens-link`, same code and warrant as the fixture gave) so that later
     cases meet the state they expect; a later case that compares a link count re-reads its baseline after that.
   - **T018-16**: `r2.returncode == 0` (drop the `"last live link"` test), `live01 == []`, `total01 == 2`;
     description without "and the last LIVE link".
   - **T078-27**: second half `r27b is None` and the figure then has 0 live rows in `extraction_lens_links`;
     description "add-lens-link refuses a retired figure; retire-lens-link retires its last link".
   - **T078-22** (near the string `"[✓] T018-05" in integ`): it requires the line change 4 deletes. Delete the
     `record("T078-22", ...)` call (two lines) and, in the comment above the fixture (`# R15 K02 and T018-05, read by
     test_db_integrity ...`), delete the words " and T018-05". T078-21 stays as it is.
   Any other case of this file that goes red: stop and report (T126-29 and T126-34 were red before).

**What makes sure judgment still adds the groups.** (a) The run instruction: groups are judged per row before
the second reading, and the count still without one goes in the pull request text by command (P-1). (b) The
second reader checks every figure's groups and reports a missing one as a fault (P-2, check 10). (c)
`cell-status` lists a parameter's figures under judgment as owed; a statement about a provision is listed only
by the run instruction's command (P-1), which prints ids. (d) The engine never uses such a figure silently: every cell of
its parameter records it as excluded with the reason, and a group added later makes the determination stale.
**What does not:** nothing on main goes red for a figure left without a group. That is the ruling; a gate at
merge would bring back the pressure to tag a group to get through. No column says "judgment has looked at this
figure", so "zero links after judgment" cannot be computed; none is added.

**Inputs and outputs that change.** **Changes results**: `add-extraction` with no lens flag succeeds;
`retire-lens-link` on a last link succeeds; `cell-status` JSON gains one key (`grep -rn "languages_unrecorded" scripts`
shows who reads its neighbour: `test_translations.py` only).
**Rules.** Rule 0 (recorded in the commit: supersedes "at least one lens" for a figure; names D-0182 as still
governing the cell). Rule 4: the table above. Rule 5, 8: the list is computed, nothing stored.
**Makes deletable.** `add-lens-link --replaces` of the first version (a wrong sole link is now retired, then
added); the register rows GAP-591 and, as to its first half, GAP-388.
**Risk.** Medium: figures may sit without a group. They are listed, never shown wrongly. **Answers.** GAP-388
(first half), GAP-591, B-3; T-1 (the pressure behind the constant).

## P-4 The register: show what recurs, by sessions; one refusal names every twin

**Without it.** Time, and a wrong picture of what needs repair. `issues --open` hides 29 rows closed as invalid
that have 320 occurrences since (GAP-581: 79), and sorts by bursts (GAP-783's 145 in eight seconds outranks a
problem met in 15 sessions). `add-gap` names one twin per refusal, so one filing takes several tries (16 register
rows, 14 sessions). Derive the counts:
`select status, count(*), sum(since_closed) from v_issue_register where status like 'CLOSED%' and since_closed > 0 group by 1`.

**File and functions.** `scripts/db.py`: `print_issues`, `insert_gap`; the `issues` help string.

**Changes.**
1. `print_issues`: in the SQL replace `(status = 'CLOSED-FIXED' AND since_closed > 0)` by `since_closed > 0`, and
   `ORDER BY occurrences DESC, gap_id` by `ORDER BY session_count DESC, handfixes DESC, occurrences DESC, gap_id`.
   Printed line: `f"{r['session_count']} session(s), {r['occurrences']}x  {r['gap_id']}  {r['status']} {r['priority']}  {r['first_at'][:10]} to {r['last_at'][:10]}, hand fixes {r['handfixes']}"`,
   keeping the "since it was closed" tail and the text line. Docstring: "met in the most sessions first". `--open`
   help: "open problems, and closed ones met again since".
2. `insert_gap`: in the twin query delete ` LIMIT 1` and use `.fetchall()`; `twins = [t[0] for t in ...]`; when
   not empty refuse with the same sentence, naming the first ten ids, and ending "say so with --distinct-from
   {' '.join(twins)}" (all of them).

**Dropped (critic 1, finding 6; critic 2, finding 14).** The refusal of `CLOSED-FIXED` without a commit or task: a
gap fixed by rewriting rows has no commit when it is closed (`_resolution_ref_refusal` says so itself), and its
only other route would be `CLOSED-INVALID`, which is false for it (GAP-090, 681, 864). The 58 rows marked fixed
on a reason stay as they are; `issues --open` now shows those that recur.

**Changes results**: `issues --open` lists about thirty more rows, in another order and line shape. No script
parses it (`grep -rn "print_issues\|issues --open" scripts .claude skills governance`).
**Tests.** Expected red: none (`test_issue_register.py` does not call `print_issues`; its twin case at the string
`"--distinct-from" in twin` still passes with one twin; T013-20 in `test_run_pipeline_refusals.py` likewise).
Add to `test_issue_register.py`, after the case that closes `shape_gap` as `CLOSED-INVALID` and sees
`since_closed = 1`: capture `db.print_issues(open_only=True)` (redirect stdout) and assert `shape_gap` is in it
(red on today's code); assert a gap met in two sessions prints before one met more often in one; assert
`insert_gap` with two open twins raises once naming both ids.
**Risk.** Low. **Answers.** B-1, B-7 (the display half), A-N1, T-10.

## P-5 A figure is marked verified only against what its reader was given

**Without it.** A figure whose value, unit, comparator, role or setting was changed after its second reading can
be marked verified on the old report: the check reads the row number and the word `true`. Not known to have
happened (run 14 compared its 245 rows by hand); the setting is the cell most often corrected after a reading.
GAP-990, F-808, F-842.

**File and functions.** `scripts/db.py`: `_read_as_right` and its one caller in `amend_extraction`.

**Change.** Replace the whole function by:
```python
def _read_as_right(reason, row):
    """None when `reason` names a reader's report under scratchpad/ that calls this figure right and names the packet
    the reader was given, whose read cells (_READ_CELLS) equal the row as it stands; else the sentence saying why not."""
    why = "no report named in --reason calls this figure right"
    for f in re.findall(r"scratchpad/[\w./-]+\.json\b", reason):
        if ".." in f or not (dbcore.REPO_ROOT / f).is_file():
            continue
        try:
            said = json.loads((dbcore.REPO_ROOT / f).read_text(encoding="utf-8"))
        except ValueError:
            why = f"{f} is not JSON"
            continue
        rows = said.get("rows") if isinstance(said, dict) else None
        if not any(isinstance(r, dict) and r.get("id") == row["extraction_id"] and r.get("ok") is True
                   for r in (rows if isinstance(rows, list) else [])):
            continue
        p = said.get("packet")
        if not (isinstance(p, str) and re.fullmatch(r"scratchpad/[\w./-]+\.json", p) and ".." not in p
                and (dbcore.REPO_ROOT / p).is_file()):
            why = f'{f} names no packet ("packet": "scratchpad/<session>/<file>.json", repository-relative)'
            continue
        try:
            given = json.loads((dbcore.REPO_ROOT / p).read_text(encoding="utf-8"))
        except ValueError:
            why = f"{p} is not JSON"
            continue
        given = given.get("rows") if isinstance(given, dict) else given
        obj = next((o for o in (given if isinstance(given, list) else [])
                    if isinstance(o, dict) and o.get("id") == row["extraction_id"]), None)
        if obj is None:
            why = f"{p} holds no row with id {row['extraction_id']}"
            continue
        bad = next((c for c in sorted(_READ_CELLS) if c not in obj
                    or (None if obj[c] is None else str(obj[c])) != (None if row[c] is None else str(row[c]))), None)
        if bad is None:
            return None
        why = (f"{p} lacks {bad}" if bad not in obj else
               f"{bad} was {obj[bad]!r} when it was read and is {row[bad]!r} now: it is read again as it stands")
    return why
```
In `amend_extraction` replace `if not _read_as_right(reason, extraction_id):` and its `raise Refusal(...)` by:
`why = _read_as_right(reason, row)` / `if why:` / the same `raise Refusal(` text with, before "Nothing was written.",
the added sentence `f'The report also names the packet the reader was given ("packet": "scratchpad/<session>/<file>.json"), whose row holds id and the six read cells under their column names. Here: {why}. '`.
The existing words "second reader" stay in the text (V06 tests for them).

**Not covered, said plainly.** `source_section` is amendable and is not in `_READ_CELLS`, so a place changed
after the reading does not unmark or refuse; adding it would be a second list beside `_unread` (rule 8). The
author writes both files, so this stops honest drift, not a session set on marking.

**Changes results**: a report of the old shape no longer warrants a mark. Stored statuses are not touched.
**Callers.** `grep -n "_read_as_right" scripts/` (one). Shapes restated in `research-run.md` step 5 (P-1 item 4)
and `second-reader.md` (P-2): the three must agree.
**Tests.** **Expected red: V06** in `scripts/tests/test_run_pipeline_refusals.py` (the block beginning
`full_row = scalar(`; skipped when every figure of the fixture source is verified: then edit it all the same).
Its last report, `[{"id": full_row, "ok": True}]` with no packet, expected `None`; it is now refused. Rewrite: all
six existing answers contain "second reader"; then (7) write `scratchpad/packet.json` in the temporary root as
`{"rows": [{"id": full_row, <the six _READ_CELLS read from the row with a SELECT>}]}` and the report with
`"packet": "scratchpad/packet.json"` → `None`; (8) the same packet with `"setting"` changed to another string →
refused and the text names `setting`; (9) the packet row without `comparator` → refused, "lacks comparator";
(10) the packet written as `{"nothing": 1}` → refused, no traceback. Case (8) is the one today's code passes
wrongly. `grep -rn '"ok"' scripts/tests` shows no other fixture report.
**Makes deletable.** `verify.py`'s own comparison in the run folders. **Risk.** Low. **Answers.** A-17, C-2, T-5.

## P-6 A candidate takes its slug from its search; a candidate set aside is not said to be read

**Without it.** Time: `--found-under-slug` refused 46 times in three sessions though the search holds the slug;
a candidate can be filed under another slug than its search's (one live row). The note of a candidate set aside
unread says "re-described from the source" (GAP-818: four notes corrected by hand). `--admitted-ref-id` beside a
disposition other than ADMITTED writes a pointer to a source the candidate did not become.

**File and functions.** `scripts/db.py`: `insert_search_candidate`, `resolve_candidate`.

**Changes.**
1. `insert_search_candidate`: replace the block from `slugless = data.get("exec_id") is not None and conn.execute(`
   to the refusal ending ``is not in `slugs`.")`` by the same logic with the search's slug read once:
   `search_slug = None if data.get("exec_id") is None else conn.execute("SELECT slug FROM search_executions WHERE exec_id=?", [data["exec_id"]]).fetchone()[0]`;
   `slugless = data.get("exec_id") is not None and search_slug is None`. Then, in this order:
   (a) `found_under_slug` not given and `search_slug` is not None → `data["found_under_slug"] = search_slug`
   (check that the INSERT below reads `data`; if a row dict was already built from it, set it there too);
   (b) not given otherwise and not `slugless` → the existing "found_under_slug is required ..." refusal;
   (c) given and `slugless` → the existing refusal; (d) given and not in `slugs` → the existing refusal
   (**before** the next test; a slug given with **no `--exec-id` at all** passes (d) and is accepted, as today:
   40 live candidates have no search); (e) given, **`search_slug is not None`** and `!= search_slug` → refuse: "found_under_slug {given!r} differs from
   the slug of exec {exec_id} ({search_slug!r}). A candidate is found under the slug its search had; where it
   belongs is --suggested-slug. Nothing was written."
2. `resolve_candidate`:
   - `detail = "R15, re-described from the source" if disposition == "ADMITTED" else f"R15, resolved {disposition}"`
     (the verb cannot know whether a candidate set aside was read; the re-description the caller gives says it);
   - before the UPDATE: `if admitted_ref_id and disposition != "ADMITTED": raise Refusal(f"{subject}: --admitted-ref-id names the source a candidate became; with --disposition {disposition} it would point at a source it did not become. Nothing was written.")`;
   - add `exec_id` to the SELECT of the row, and to the result, when `disposition == "ADMITTED"`, the row has an
     `exec_id` and `search_admissions` holds no row for `(exec_id, admitted_ref_id)`:
     `"edge_owed": f"db.py link-admission --exec-id {row['exec_id']} --ref-id {admitted_ref_id} --reason ... --session ..."`.
     Nothing is written for it.

**Dropped.** Writing the edge automatically (L03 and L05 would lose the case that shows `link-admission` raising
the count, and a candidate staged directly as ADMITTED would still not be covered); dropping `resolved_ref_id`
when a candidate leaves ADMITTED (it would leave a live edge no candidate supports, critic 1 finding 5);
`reattribute_candidate` (it could make `found_under_slug` equal a REHOME destination and leave an old quote; one
live row, corrected in the data work). GAP-735, 766, 991 and 487 stay open; the hint line is their answer for now.

**Changes results**: `add-candidate` without `--found-under-slug` succeeds on a slugged search; a slug other
than the search's is refused; new RESOLVED notes of candidates set aside read differently (old notes stand).
**Callers.** `scripts/audit/research_batch_dod.py` reads the literal `RESOLVED`, not the sentence. `correct_cell`'s
search-slug refusal reads `found_under_slug IS NOT ?`: still true. Prose:
`grep -n "found-under-slug" skills/run-pipeline_SKILL.md` and add "(taken from the search when omitted)".
**Tests.** **Expected red: N04** in `test_db_amend_writers.py` (at the string `found_under_slug is required`):
`r_no = ls_cand(ex_slug)` now succeeds. Rewrite: `r_no.returncode == 0`, the new row's `found_under_slug` equals
the slug of `ex_slug`, the count is `c_before + 1`; `r_bad` (`NOT-A-SLUG`) is still refused with "is not in
`slugs`" and writes nothing more; `r_slug_on_bare` unchanged. Add: a real slug other than the search's → refused
with "differs from the slug"; **a real slug with no `--exec-id` → accepted** (the helper `ls_cand` always passes
`--exec-id`: call `run_cli("add-candidate", ...)` with the same other flags and without it). No test passes `admitted_ref_id` beside another disposition
(`grep -n "admitted_ref_id=\|--admitted-ref-id" scripts/tests/*.py`: lines 241 and 311 of this file and one in
`test_run_pipeline_refusals.py`, all ADMITTED). Add: resolve EXHAUSTED → the new note line lacks "re-described
from the source"; EXHAUSTED with `admitted_ref_id` → refused; resolve ADMITTED on a candidate with a search and
no edge → result holds `edge_owed`. L03 and L05 must stay green untouched.
**Risk.** Low. **Answers.** A-9, B-2 (slug), B-6 (wording).

## P-7 One refusal says what happened

**Without it.** Time: a figure for a parameter minted after the catalogue reading is refused as "no source_scans
row covers" (GAP-481, 8 of 14 runs), which reads as "never read".

**File and function.** `scripts/db.py`, `insert_extraction`, the refusal "no source_scans row covers".

**Change.** Before that `raise`, when `pid is not None`: `v = conn.execute("SELECT max(catalogue_version) FROM source_scans WHERE ref_id=? AND mode='catalogue'", (ref,)).fetchone()[0]`;
if `v is not None`, raise instead: `f"add-extraction: {ref} was read against the catalogue before parameter {pid} existed (that reading covers parameters up to {v}). If the reading read for it, record so: db.py record-scan --ref-id {ref} --mode targeted --target-parameter-id {pid} ...; next time mint parameters before the catalogue record-scan. Nothing was written."`
Otherwise the existing refusal.

**Dropped.** Retyping a held `TRANSLATION` form inside `add-alias` (a label changed in passing to save one call),
`add-lens-link --replaces` (P-14 makes it unnecessary) and a derived `local_ref_id` on a mixed topic: critic 1
ran it and it labels a source with another country's prefix (`EU-84`, `SE-02`); the refusal stays and the label
stays typed (GAP-013 open). Each is an instruction in P-1.

**Tests.** Expected red: none known; check `grep -n "no source_scans row covers" scripts/tests/*.py` and, for a
case whose source has a catalogue scan older than its parameter, assert the new words instead. Add one such case
to `test_scan_contract.py` (yours since P-11; do P-11 first) beside the existing scan-refusal cases, and one with
no scan at all (old words).
**Risk.** None seen (a message). **Answers.** A-2 (message half).

## P-9 Help text and three parser slips

**Without it.** Time only: sessions probe `amend-extraction --field zzz` to see the list (GAP-482, 7 sessions)
and each probe is filed as a problem; a repeated `--distinct-from` keeps the last value (five tries in run 11); a
sentence typed in `--locator-status` is refused only by the writer (12 in run 1).

**File.** `scripts/db.py`, parser section of `main()`.

**Changes.**
1. `p_amx.add_argument("--field", ...)` help: append
   `f" Not amendable: {', '.join(sorted(_NOT_AMENDABLE_SVE))}. correct-cell reaches: {', '.join(_CORRECTABLE_CELLS['source_value_extractions'][1])}."`
   `p_ams.add_argument("--field", ...)` help: append `f" Amendable: {', '.join(_AMENDABLE)}."` (confirm `_AMENDABLE`
   is the name `amend_source` tests the field against; a `%` in a help string must be written `%%`).
2. `p_ag.add_argument("--distinct-from", ... nargs="+" ...)` (the `add-gap` one): add `action="extend"`.
   `p_cand.add_argument("--locator-status")`: add `choices=dbcore.schema_choices("search_candidates", "locator_status")`.
   `p_ls.add_argument("--harm-finding", type=int, default=0, ...)` (the `log-search` one): add `choices=[0, 1]`.
3. `add-alias --alias-type` help: append " SYNONYM only if the phrase alone names the term and nothing wider; a
   general word used for it in context is BROADER."

**Dropped (critic 1, finding 8).** Editing the reason strings of `_NOT_AMENDABLE_SVE`: the locator group's one
string also covers `file_anchor` and `clause_id`, which `correct-cell` does not reach, and `_sve_locator_fields`
selects the group by that string. The dict is not touched.

**Tests.** Expected red: none. `db.py amend-extraction --help | grep -c "Not amendable"` prints 1; in `test_issue_register.py`, beside P-4's twin case: with **two open gaps on one typed subject** (the fixture
P-4's case builds), file a third on that subject naming each twin with its own flag (`--distinct-from <a> --distinct-from <b>`,
through the CLI, not the function) and assert exit 0 and one more row. On today's code only the last flag is kept
and the call is refused, so the case is red before the edit;
`python3 scripts/audit/derived_not_curated_audit.py` stays CLEAN (critic 1 ran it with `choices=[0, 1]`).
**Risk.** None seen. **Answers.** A-3, A-20, B-8, C-6 (help half).

---

## P-11 A quote that runs over a plain page break is found; a mining refusal names its real cause

**Without it.** Wrong content on main: a sentence crossing a page cannot be quoted, so quotes were cut at the
break and lost the part that decides them (F-742: a braille duty; F-772, the repair cut again; both HIGH).
GAP-760, GAP-962.

**What it does not fix (critic 2, finding 2, checked in the file).** F-495, the German clause on slopes above
6 %: in `retrieval-log/session_2026-12-23-research-run-1-deu/efd0b35345a96a8b-full-text.txt` a page number and a
three-line running head stand between the halves (lines 684 to 690). That sentence still cannot be quoted whole;
it stays two rows or a gap. **GAP-760 is not closed by this part**; its description is narrowed in the data work.

**File and functions.** `scripts/research/retrieval_log.py`: `_Artefact.body`, `check_artefact_link`. **Implementer 2,
before any other part.**

**Changes.**
1. `_Artefact.body`: `self._body = normalise_quote(PAGE_MARKER.sub("", text)) if text is not None else None`
   (`PAGE_MARKER` is defined further down the module and read when the method runs). One comment line: the tool's
   own page marks are not the source's words.
2. The `ValueError` holding "a payload fetched before 2026-09-13" reads: `f"{rel_path!r}: was fetched with no --ref-id, so it cannot be linked to a mining search; fetch the list again with --ref-id {mined_ref_id}."`

**Changes results**: a quote spanning a page mark verifies. A quote that **is** a page mark no longer does: none
is stored (`select count(*) from source_value_extractions where claim_text like '%[PDF page %'` gave 0; re-run it).
**Callers.** `body()` is read only by `locate_quote` (`grep -n "\.body()" scripts/`). `record-scan`'s page count
reads the file with `PAGE_MARKER.finditer`, not `body()`. `grep -rn "fetched before 2026-09-13" scripts/tests`.
**Tests.** **Expected red: `scripts/tests/test_scan_contract.py`** (critic 2 measured 238 passing falling to 108
of 112 and a TypeError): the fixtures at `E_FULL, E_SKIM, E_ONLY_SKIM = (claim(REF_A, "3", "full-read", "[PDF page 2 of 3]"), claim(REF_A, "2", "skim", "[PDF page 2 of 3]"), ...`
use the page mark itself as the quote, so E01, E02, E03 and XX fail and what follows never runs. The mark was
chosen because it holds the digits 2 and 3, the two claimed values, and the writer needs the claimed number in
the quote. Rewrite exactly so (critic 2 ran it: 238 of 238): in the list `PAGES`, the second string becomes
`"Fixture page two: the clear width of a corridor route is measured here. Fixture limits: 2 mm and 3 mm."`; in
both `claim(REF_A, ...)` calls replace `"[PDF page 2 of 3]"` by `"Fixture limits: 2 mm and 3 mm"`. Nothing else of
the fixture changes. The suite must then pass whole: its old total, 0 failed
(`python3 scripts/tests/test_scan_contract.py | tail -3`); after the new cases below, the old total plus those.
Add to the same file, with its own logged fixture text `"... the sign is also to be given in\n\n[PDF page 2 of 3]\nbraille at the door ..."`:
the quote "the sign is also to be given in braille at the door" is `scoped` (today `missing`); the same text with
a running head line between the halves stays `missing` (the limit above, pinned); a quote not in the text stays
`missing`.
**Risk.** Low. **Answers.** C-5, B-10; GAP-760 in part; T-11 (second point).

## P-12 Two messages say which database was meant

**Without it.** Time: with `GUIDEBOOK_DB_PATH` set to the scratch copy, `emit_batch_sql.py` refuses "same file"
without saying that `--canonical` defaulted to the scratch (A-12), and `migrate_db.py` does not say which file it
migrated (A-13).

**Changes.** `scripts/research/emit_batch_sql.py`, `emit`, the same-file refusal: append " GUIDEBOOK_DB_PATH is
set to the scratch copy and --canonical defaults to it: name the canonical database with --canonical
data/guidebook.db." `scripts/migrate_db.py`, `run_migrations`: first printed line `print(f"Database: {DB_PATH}")`.

**Dropped (critic 2, findings 4 and 5): the refusal of a scratch copy main has moved past.** The capture compares
the scratch with the local file, never with `origin/main`, so it would catch one of four ways a correction is
undone; its exemption for the session's own migrations lets a session undo its own repair from a second scratch
copy; and `scratchpad/CURRENT`, which it read, is untracked and absent in a resumed session. **The hazard stays
open** (GAP-065, GAP-359, P1): an UPDATE the capture emits carries no old value. The real fix is an UPDATE that
names the value it replaces and a migration that fails when it is not there; that changes the emitter, the
migration format and every committed replay, and is not planned here ("Not done"). The skill's warning sentence
stays, and the orchestrating session's rule stands: merge repairs between runs.

**Tests.** Expected red: none (`grep -rn "Current schema version\|Database:" scripts/tests` finds no test that
reads `migrate_db`'s first line; re-run it). `python3 scripts/research/emit_batch_sql.py --selftest` unchanged.
**Risk.** None seen. **Answers.** A-12, A-13 (messages); T-9 is **not** answered.

---

## The critics' findings, settled

"Checked" means on the code or the ledger by this step; "measured by the critic" means taken from its run.

| Finding | Settled |
|---|---|
| C1-1 P-10 breaks 12 reviewed translations | **Taken; P-10 dropped.** Checked: the pattern skips a spaced small `m`, so "1m30" would read 1.30 against "1 m 30" reading 1 and 30. The instruction says to render `1 m 30`. |
| C1-2 derived labels name the wrong country | **Taken; dropped** (measured by the critic). |
| C1-3, C1-4 titles: orphaned English; fragment passes | **Taken; dropped.** Checked: `_saved_text_has` tests that the string occurs. |
| C1-5 pointer dropped, edge left | **Taken; dropped** with the automatic edge. |
| C1-6 no honest closing for a data fix | **Taken; refusal dropped.** Checked: `_resolution_ref_refusal`. |
| C1-7 `term_id` | **Taken; dropped.** |
| C1-8 false instruction for `file_anchor`, `clause_id` | **Taken; the dict is not edited.** Checked. |
| C1-9 tests | **Taken**; each part now names its tests. L03, L05, S00, T026-16 and T013-21 no longer change (their causes were dropped). |
| C1-10 direct ADMITTED staging | Moot: the automatic edge is dropped. |
| C1-11 smaller points | P-6(2) dropped; `source_section` named as not covered; wrong-shape JSON handled in the given code; the rest moot. |
| C2-1 GAP-388 | **Taken: P-14.** Checked in the ledger and in `db.py`. |
| C2-2, C2-3 P-11 | **Taken.** Checked: the file's lines 684 to 690 and the two fixture lines. |
| C2-4, C2-5 P-12 | **Taken; refusal dropped**, hazard stated as open. |
| C2-6 the query | **Taken; replaced** by one over `data_migrations` since the last run's first migration (run on the database). |
| C2-7 nothing reads the judged cells | **Taken in part:** the reader's checks 5, 9 and 10 now cover origin, measurement and groups. **Not taken:** a reader for an alias's type; it is named to the critic. The synonym claim is corrected. |
| C2-8 record taken from the critic | **Taken; sentence dropped**, and no duty is put on the session record. |
| C2-9 R17 | **Taken; reworded** with `lead-index` and `owner-supplied`. |
| C2-10 wrapped text, the link | **Taken**; checked (`ls -l`, lines 37 to 38). |
| C2-11 Wayback | **Taken; removed** from P-1 and P-3. It stays the owner's (OD-188). |
| C2-12, C2-13 P-13 | **Taken; P-13 dropped.** Checked besides: `assess_cell.population_match` returns no grade for a group with no match row, and the source is then NOT_ASSESSED and down-weighted, not read as exact; so the gate's premise ("shown with no note") was overstated. The instruction names identity groups. |
| C2-14 closing | **Taken**: "software row" defined; refusal dropped. |
| C2-15 the 847 | **Taken** in `AUDIT.md`: 744 in the window. |
| C2-16 smaller | `schema.txt` dropped; no Write tool said; repository-relative said; the restored answers read (list (c)). |

**Second round** (both critics re-checked the second version; all taken): P-6's test (e) now applies only to a
candidate with a search; T078-22 named; the baseline re-read after T018-09b; P-8 dropped (the smaller choice);
statements about provisions listed by a command that prints ids, and the NOTE no longer says otherwise;
`test_scan_contract.py` and P-11 moved to implementer 2; the owner-browser sentence added; P-9's test specified;
P-2's check 5 corrected (a source's own figure rightly carries its own number as root: only `echo_of` is judged);
P-11's fixture given exactly; faults answered in a file of the session folder, since the pull request does not
exist yet; P-1's proof stated without run numbers; the word `groups_unrecorded` kept out of the prose.

Nothing of either critic was rejected outright. Two were taken only in part: C2-7 (above) and C1-9's request that
L03 keep a fixture reaching `link-admission`, which is met by leaving L03 alone.

## Research run 15, read for new problems (not audited)

Run 15 merged after the audit. It is not in `derived/` or `handshake.json`. Read here: its 22 register problems
(`select gap_id, count(*) from gap_occurrences where occurred_in_session like 'session_2026-12-25-research-run-15%' group by 1`),
findings 843 to 853, and two sections of `sessions/session_2026-12-25-research-run-15-topics-fr.md`.

| Item | What | Answered by |
|---|---|---|
| GAP-1001, GAP-947; the session's slip of a migration applied to the scratch copy | `migrate_db.py` does not say which database it opened | **P-12** (`Database:` line) |
| GAP-1002 | The ground of a link to a group cannot be corrected, and a last link cannot be retired | **P-14**, by route: any link, the last included, is retired and the right one added. The ground itself stays outside `correct-cell`, on purpose: a ground is checked against words when a link is written, and a corrected one would skip that check |
| GAP-811 (5 times) | `add-gap` names one twin at a time | **P-4** |
| GAP-998 | A form held as a legacy `TRANSLATION` | P-1 (the refusal's own `correct-cell` call first) |
| GAP-789 (3), GAP-620 (4) | A label already used on a topic; a source mined under a topic it is not linked to | Right refusals; nothing |
| GAP-501, 599, 631, 718, 722 | Right refusals met once | Nothing |
| GAP-644, GAP-645 | Publisher blocks | Outside the repository |
| GAP-964, GAP-496 | A title of a source without a DOI | Not done (see "Not done": titles) |
| **GAP-1003** (new) | Slopes in per mille cannot be written as a value | Not done: a unit enters by a schema change; OD-186 |
| **GAP-1004** (new) | A wrong word in a search's note can only be followed by a dated remark | Not done: one occurrence; whether an audit reads words inside `findings_note`, as one does an alias's note, was not checked, so it is not safe to open |
| **GAP-1005** (new) | `correct-cell` refused a new gap description that dropped a dated line | **No data was lost**: the call was refused and nothing written (GAP-992 holds both the line and the later line correcting it; read its description). The refusal is the design: a dated line is history. Close as a right refusal in the data work |
| GAP-999 (4), GAP-832 (1) | An exemption must name the page image read; `add-source` has no `--isbn` | Not done: one run each; `correct-cell` sets an ISBN |
| Findings 843, 846 | Whose demand a figure is (`echo_of`) | P-1 (judged per row), P-2 check 5 |
| Findings 849, 850 | A row under the wrong parameter; figures of a source in no row | P-2 (the reader's faults and `missing` list are applied) |
| Finding 851 | A search note naming the wrong guide | P-1 (notes rest on the saved list) |
| Findings 844, 845, 847 | A tier, a gap's wording, bibliographic fields against the payload | Reader's judgment; repaired in the run |
| Findings 848, 853 rejected; 852 undisposed | | Nothing |
| "Every row stood on the wrong source number" when the run was replayed on a fresh copy | Source numbers are given in order, so a replay renumbers | Seen from a refusal before anything was emitted. Not done: belongs with the stale-copy design (P-12, "Dropped") |
| The adjudicator's two searches logged after the fact | | The instruction already says plan, search, log; nothing |

**No new problem of run 15 needs a change now.** None is both small and clearly safe beyond what P-4, P-12 and
P-14 already do.

## Not done, and why

| Proposed by | What | Why not now |
|---|---|---|
| Top-down T-1 | One committed loading script in `scripts/research/` | The part every run shares is a 40-line caller; the constants are in each run's own `load_rows.py`. P-1 states the rule; its measure says when to revisit. |
| Top-down T-4 | Critic before the first migration | Withdrawing and rewriting a row is possible after the first migration as before it. Hand fixes: `select fixed_in_session, count(*) from gap_handfixes group by 1`. Re-check after five runs. |
| Top-down T-4, A-6 | Turn the list of correctable cells into a list of exclusions | Which cells are a recorder's own words is a judgment; a list of what may be corrected fails safe when a column is added. |
| Top-down T-6 | File a figure with no unit as a statement about a provision | Glossary section 7 item 58: open for the owner. OD-186. |
| Top-down T-8 | Take the per-verb refusal lists out of the pipeline skill | Each sentence would have to be checked against the refusal that replaces it. Later. |
| Top-down T-9, A-11 | Stop a stale copy from writing an old value back | P-12, "Dropped". Needs an UPDATE that carries its old value: a change of the migration format, to be designed on its own. |
| Top-down T-11 | Derive a quote's page; count the result list | The page is correctable by `amend-extraction`; a new derivation for a cell a reader checks. |
| Top-down T-10 | List open rows that have no occurrence (178) | `db.py gaps` lists them; changing the view rewrites the database file. |
| First version P-10 | `1m30` in the translation check | Breaks reviewed translations; an instruction covers it. |
| First version P-13 | A grade for every linked group at the batch gate | The engine already down-weights an ungraded group; five sessions of the window would have gone red on a rule no instruction then stated. |
| A-4 | `amend-source` cannot set a verification method | Not met by any of the 14 runs. |
| A-5, A-6, A-8, B-11 | Titles, an alias's term or note, a study's participants, a declination's reason by `correct-cell` | Titles: the guard accepts any fragment of the file and a corrected title orphans its reviewed English. An alias's term: a label pick, a seed and NOT-OURS are unguarded. An alias's note: it carries the provenance marker of 338 aliases. Participants: two runs. A declination: `revoke-declination`, then `decline-parameter`. All stay logged hand fixes. |
| A-7 | A verb to change a quote or a qualitative value | Another quote is another row (D-0168): retire and rewrite (P-1). |
| A-14 | Exemption flag on `relate-extraction` | Two occurrences; it loosens the rule that a quote be in the bytes. |
| A-15 | `REPAIRED` accepting a commit | No research run changes code. |
| A-16 | Replace a parameter's direction or its kind's warrant | Instruction in force since 24 December; two runs. |
| A-18 | Verified for statements about provisions | The owner's (OD-187). |
| A-19 | A verb that adds a unit | A wrong factor corrupts every comparison; OD-186. |
| A-23 | Delete `gap_mining`, its verb and its audit (0 rows) | A schema migration while runs are live; next schema change. |
| C-14 | Widen the attestation's commit pattern | `adherence_log_audit` matches the value by exact text. One occurrence. |
| N-1 | A refusal of e-mail addresses in commands | The sentence is moved to where the services are called; weigh a hook if it fails again. |

## (a) Data work for a later, separate change (research-side pull request, verbs only)

1. Close register rows: the 21 right refusals of group A-N1 and the 8 network rows of A-N2 (`CLOSED-INVALID`,
   reason); the 24 rows of A-N4 as fixed with their commit (d6a94353, 83b52e20, 9ef5168a, 1ea60de, bb79b11); 088
   as duplicate of 034; 086, 091, 092, 034 with their own analysis; GAP-990 after P-5; GAP-591 after P-14;
   GAP-481 after P-7. Amend, not close: GAP-388 (its first half is done by P-14; the mapping and the domain stay)
   and GAP-760 (plain breaks done; running heads and footnote marks stay).
2. Group links written only to get a figure past the refusal (override O12 of
   `session_2026-11-28-param-13-rise-landings`, and any run's constant group): read by judgment, retired where the
   passage and context do not warrant them. Not a bulk change: each is a judgment.
3. Titles of REF-01017 and REF-00994, by logged hand fix with their translations superseded
   (`record-translation --supersedes`); aliases the provenance audit lists as re-judged.
4. Retire and rewrite the seven live short quotes of GAP-372; the English renderings of GAP-368.
5. Grade the ungraded source-and-identity pairs of tier 1 to 3 sources (10 of 58 since 23 December; the sessions
   are named in `CRITIC.md`, critic 2 finding 13).
6. One candidate whose `found_under_slug` differs from its search's slug.
7. Files of eight sources of `session_2026-12-06-acoustics-research` logged under other sources' numbers (GAP-752,
   GAP-012; merge the two rows).
8. Figures held in words in gaps for want of a unit or parameter (GAP-447, 882, 902, 903, 974, 980): refile when
   OD-186 is answered.
9. Rows and English texts the adjudicators of runs 8 and 10 to 14 left "to be read by another instance": read or
   name as preliminary.
10. Repairs no critic has read: `repair-1-register`, `repair-2-queue`, `qc-adjudication` (76 cells by hand, no
    pass recorded), migration `...003232` of the repair of runs 9 to 13, run 14's later migrations.
11. The three pre-reset locator rows holding another work's DOI or title (GAP-008, 030, 445).

## (b) Questions only the owner can answer

**The labels OD-184 to OD-188 below were never registered and now name other questions in the ledger. For the current questions read `workplan/2026-12-25-resume/PLAN.md`, section 6.**

Highest number registered: OD-183 (the pull-request audit, #327: does `multilingual-research` stay). The five below are labelled OD-184 to OD-188
here, are not registered, and take the next free numbers when put to the owner (the dashboard pull request, #329,
registers OD-184). Looked up
first in `governance/owner-rulings-guide.md` and in the restored answers of 2026-12-05 and 06: none is settled
there. GAP-388 is not here: it was answered and is applied (P-14). OD-177 to OD-182 stand open and are not asked
again.

- **OD-184. How many recorded statements may one run write?** The limit is three sources read whole; a whole code
  gave 616 statements in one run and 443 in another in 48 minutes. The critic and the adjudicator read a sample of
  much the same size whatever the run's size. *Default meanwhile:* the limits stay; nothing is planned.
- **OD-185. May a topic leave the queue while leads found for it are unread?** 453 leads wait unread against 62
  admitted (`select disposition, count(*) from search_candidates group by 1`). *Default:* as now; a run's report
  says "searched", not "read".
- **OD-186. Units the vocabulary lacks.** Figures in torque, speed, angle, frequency, gloss, area ratio and counts
  are kept in the words of gaps. Should a run be able to add a unit, or do you want the list to approve in
  batches? *Default:* figures stay in gaps, with their quotes.
- **OD-187. May a statement about a provision be marked verified?** Today none can (1,759 are preliminary:
  `select count(*) from source_value_extractions where provision_term_id is not null and retired_at is null`).
  *Default:* they stay preliminary.
- **OD-188. Two sentences of `CLAUDE.md` section 7, yours to change.** (1) "Run it whenever the grep below prints
  0 ...": the permission check refuses the script every time, and the run instruction says not to run it.
  Proposed: "SessionStart runs it; a session does not. If the grep prints 0, tell the owner." (2) The Internet
  Archive paragraph: 23 snapshot fetches failed and none succeeded on 23 to 25 December (critic 2's count from the
  manifests). Proposed: add "one attempt per blocked source". Also section 1's list of agents: `second-reader`.
  *Default:* `CLAUDE.md` is not edited and the run instruction keeps your rule as it is.

## (c) Owner answers of 2026-12-05 and 06 (restored by 529b71ce) not yet applied in code

**Do not apply this list as it stands** (added after the pull-request audit; `INTEGRATION.md`). The branch
`claude/awesome-maxwell-5fgbe2`, never merged, holds an owner statement of 2026-12-14, later than these answers,
on six skills including `multilingual-research` and `session-consolidator`: "Adjudicate whether these have been
superseded. If no, then rewrite or fold into a more relevant skill." The coordination session is adding it to the
ledger (#325). It, and the work done under it on that branch, are to be read against these answers before any of
them is applied.

Listed, not planned. Checked on 3ea6452a by whether the file or text they retire still exists. **No part of this
plan adds a duty one of them removed**: nothing is added to the session record (2026-12-05, item 2), and nothing
new rests on `multilingual-research`, `sessions/LATEST-RESEARCH` or `session-consolidator`.

- 2026-12-05: item 2 (session record not required for every session; `sessions/LATEST-RESEARCH` retired: the file
  exists, `research_batch_dod.py` and `citation_mining_completeness.py` read it, and research-run step 8 still
  writes a record); item 4 (`references/toc.md`, `references/connections/` exist); item 6 (CODEOWNERS names only
  `.claude/settings.json`); item 7 (`scripts/bootstrap.sh` exists); item 8 (research contract R2 still says
  "Depth 2-3"); item 9 (not checked file by file). Item 5 is applied (0 such rows in `lang_jur_map`).
- 2026-12-06, first set: item 1 (`skills/multilingual-research_SKILL.md` and `functional-deficit-researcher`
  exist; research-run step 3 names the first); item 2 (`references/fdr/` exists); item 3
  (`references/standards-supersession-tracker.md` exists); item 4 (not checked).
- 2026-12-06, second set: item 4 (GAP-388: **P-14**); item 6 (`skills/session-consolidator_SKILL.md` exists);
  item 7 (`doctrine_recheck` is still `blocking` in the registry; its skill and governance file exist); item 8
  (`workplan/2026-12-06-fable-plan.md` is not in the tree); item 9 (`scripts/generate/owner_browser_build.py` and
  `governance/owner-browser.yaml` exist). Items 1 to 3 and 5 (the marker among several sources, an unverified
  source's marker, a source that could not be retrieved, corrected source rows) are engine and writer rules:
  **not checked here**; `owner-rulings-guide.md` still lists OD-92 as open and delegated.
