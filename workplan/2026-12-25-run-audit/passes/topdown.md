# Top-down pass: why the runs of 23 to 25 December keep needing hand fixes and drawing findings

Written 2026-12-25 against commit 3bbdfe9e, on a scratch copy of the database. Figures were computed today; the
command stands beside each where it is short. Nothing in the repository was changed but this file.

## The picture in one paragraph

The verbs take one row at a time and a figure needs twenty or more flags; a run records 200 to 600 figures in under
an hour. So every run writes its own bulk loader in its scratch folder, about a thousand lines, copied from the last
run. That loader is the real write path. It fills the judged cells (whose figure it is, how it was measured, which
group it concerns, what kind of synonym a word is) from constants and patterns, nobody reviews it, and it can step
round a refusal because it calls the writer inside its own process. The faults it makes in bulk are then found one
sample at a time by readers, a critic and an adjudicator, after the first migration is already committed, so they
can only be corrected in place, and most cells had no verb for that. Hence the hand fixes. The repairs themselves
merge unread. The register counts the loader's bursts, hides the refusals that recur most, and is read as a 30 KB
list that every run "meets again". Sorted by what can reach the guidebook: T-1 to T-7 put wrong or missing content
on main; T-8 to T-13 mostly cost time.

Sizes behind this, per research run (`select created_by_session, count(*) from source_value_extractions where
created_by_session >= 'session_2026-12-23' group by 1`): 81, 144, 175, 198, 206, 209, 225, 329, 356, 367, 376, 423,
443, 616 figure rows. Findings sustained per run (register.md section 1): between 9 and 20, with no relation to the
row count.

---

## T-1. Each run writes its own bulk loader, and the loader sets judged cells by constant

**Mechanism.** `add-extraction` has 70 flags (`db.py add-extraction --help | grep -cE '^\s+--'`). No verb takes
many rows. Each run therefore invents a row notation (`tag § clause § quote § setting § groups § targets § options
§ English`, `work/rows_*.txt`) and a loader that expands it. `lib.py` is byte-identical in 9 runs, `hand.py` in 9,
`issue.py` in 12, `dispose.py` in 8; `load_rows.py`, `post.py`, `qc_apply.py` are rewritten each time. Total for the
14 research runs: 12,213 lines (`cat scratchpad/session_2026-12-2*research-run*/work/*.{py,sh} | wc -l`). This is
code written in a research run, which rule 10 and research-run.md:73 ("No code is changed in a research run") do
not see because it lives under `scratchpad/`.

The loader decides, for every row at once, cells that are judgments:

| Cell | How the loader sets it | What the critic then found |
|---|---|---|
| `root_type`, `root_ref_id`, `echo_of` | `"--root-type", "committee_assertion"` and the source's own ref for every row (run 14 `load_rows.py`, `write()`; runs 11 to 14 share the line) | A standard's figure counted again as the organisation's own voice: F-443, F-473, F-488, F-567, F-604, F-605, F-642, F-650, F-652, F-680, F-681; 25 + 58 cells by hand (`root_ref_id`, `echo_of`) |
| `measurement_paradigm`, `device_class` | constants `stated_unmeasured`, `not_device_scoped` (10 runs) | F-498, F-655; 15 cells by hand |
| lens links and their reason | a table of group letters (`G = {"W": ("MOB", ["d465"], ["A-REACH"], regex, "Typically concerns wheelchair users…")}`), `named_in_text` by regex | run 9 critic-report.md:59 ("fires on objects, not groups"), F-466, F-575, F-619, F-702; 62 + 30 cells by hand (`connection_ref_id`, `basis_reason`) |
| `extraction_status` | `if par: a += ["--extraction-status", "verified"]` (runs 9 and 10, `load_rows.py:63`) | F-697, F-716, F-788, F-809, F-812, all HIGH |
| alias type | `"SYNONYM"` typed beside every form (`terms.py`, all runs) | F-441, F-475, F-547, F-566, F-611; 43 cells by hand |
| relation `stated` | `"--stated", "named"` for every edge | GAP-581, refused in 10 of the window's sessions |
| page of the quote | first page on which the words occur (`quotes.py find()`) | "the script took the first page": 27 + 10 cells by hand; run 7 rebuilt its scratch copy twice for page numbers |

Because `lib.call()` runs `db.main()` in the loader's own process, a loader can replace what a refusal reads. Run 5
did: `load_rows.py:55-58` swaps `retrieval_log.number_tokens` for a wrapper, writes eleven values the writer
refuses, and restores it (critic-report.md:27, F-568; the values were right, the route is the fault). Nothing
prevents the same with any other guard.

The lens constants are not the runs' invention: run-pipeline SKILL.md:328 ("Worked defaults") tells the recorder to
give mounting heights and clearances the wheelchair identity with the reason "typically concerns wheelchair users".
A loader table is the cheapest way to obey that across 400 rows.

**Evidence that it is the mechanism and not the model.** Run 4's own record: "A heading warrant was refused some 145
times because the loader named the group's heading outside the figure's place; that was this run's mistake, made
once and repeated by a script" (GAP-783, 145 refusals in 8 seconds). Hand-fix reasons name "the script" or "the
loader" (register.md section 4). The same finding classes return in every run although each was "repaired".

**Smallest change.**
1. Rule (rung 2), research-run.md step 5: the judged cells are written per row in the rows file, never from a
   loader constant: role, root and `echo_of`, paradigm, device class, alias type, `stated`, and the group with its
   reason. A row that leaves one out is not written. The second reader's brief already checks most of these; this
   makes the author state them.
2. Reuse then add (rungs 3 and 5): one committed loader in place of twelve copies. `lib.py`'s `Run` (40 lines:
   call a verb, keep the id, skip what is done) is the part every run needs. Put it in `scripts/research/` as a
   subprocess caller of `db.py`, not an in-process import, so that no guard can be replaced. What reads it: every
   run. What it replaces: `lib.py`, `l.py`, `f.py`, `g.py`, `issue.py`, `hand.py` in each session folder. No row
   notation is committed: that stays the run's.
3. Do nothing about speed. The in-process call exists "so the interpreter is started once, not once a row"; 400
   subprocess calls cost a minute or two per load.

**What could break.** Loads get slower. A committed loader becomes machinery the owner did not ask for: keep it to
the caller and the resume file. Rule 1 lengthens each row line, and a run that keeps the old habit will simply put
the constant in the rows file by search-and-replace; the reader's brief (T-8) has to ask for the reason per row.

---

## T-2. A run is limited by sources and searches, not by rows, and review is by sample

**Mechanism.** research-run.md:51-55 sets the limits from three runs that gave "between 81 and 225 recorded
statements" and "none had room for more". The limit written is three sources read whole. A whole code is hundreds
of rows: run 12 wrote 616, run 14 wrote 443 in 48 minutes (commits c8eb906c 01:38 to 39b93252 02:26). Second
readers do read every figure now, but the critic and the adjudicator sample: run 14's adjudicator read "well over
the thirty asked for" and "15 of the 45 settings"; "the critic did not reach 45 settings and 4 harm marks"
(sessions/session_2026-12-25-research-run-14-eu-fr.md). Sustained findings stay at 9 to 20 a run whether the run
has 81 rows or 616, which is what a fixed sample of a growing set gives.

**What reaches the guidebook.** Settings that leave out a condition or exception ("by far the commonest fault",
research-run.md:69; 155 `setting` cells by hand), in rows no critic opened.

**Smallest change.** Rule (rung 2): add a row limit to step 4 and to `run_size` in `next-run` (one number in the
contract `next_run` already reads). A source that would pass it is read in parts over runs; `record-scan` and
`defer-reading` already record a part reading. The number is the owner's or is taken from the runs that finished
with every row read by the critic's sample rate the owner accepts; I do not propose one.

**What could break.** A code read in parts stays in `clear_first` across runs; check that `next-run` offers a
partly read source again and does not count it done (not verified here).

---

## T-3. Repairs reach main unread, and the reading that is owed is tracked nowhere

**Mechanism.** One critic per batch (adversarial.md, the 2026-08-19 rule); its repair "is not reviewed again"; "the
next batch's critic brief names this batch's repair migrations". research-run.md:84-85 finds them with a query on
the newest pass whose session is named `%-research-run-%`. Three holes:

- the query cannot return a repair session's migration (`repair-run-9-to-13` does not match the pattern); run 14
  read it only because its brief said so;
- when the next critic runs out of room the remainder is dropped with a sentence in the record, and no row says
  "unread";
- the last run before a pause is never read at all.

**Evidence.** Faults found in an earlier run's repairs, each already on main: F-476, F-488, F-515, F-545, F-587,
F-605 (HIGH), F-614, F-649, F-652 (HIGH), F-707, F-723, F-772 (HIGH), F-797, F-840. F-703's hand-fix reason: "the
earlier hand fix was wrong; the article is grey again". Run 14: "The repairs were not read by a second critic".

**Smallest change.** Derive the debt instead of trusting the brief (rung 3, reuse): the rows are already there.
A repair is a migration named in `adversarial_findings.disposition_ref` or a session with `gap_handfixes`; it has
been read when a later pass names that session or migration as subject. Replace the query in research-run.md:84-85
by one that lists every such migration no later pass covers, of any session name, oldest first, and have step 7
say that what the critic does not reach stays on that list. No table, no verb. If `adversarial_passes` cannot name
more than one subject (not checked), the list is computed from `subject_session` alone and a repair session counts
as its own subject.

**What could break.** The list is long on the first day (every repair of runs 1 to 14 not fully read). The critic's
brief grows; with T-2's row limit that is affordable, without it not.

---

## T-4. The critic comes after the first committed migration, and correction is by a typed list of cells

**Mechanism.** research-run.md:79: "Emit and commit the first migration, then `/adversarial`". A committed migration
is immutable (rule 3), so everything the critic and the adjudicator find is a change to stored rows. The writers
were built write-once; what may be corrected is `_CORRECTABLE_CELLS` (scripts/db.py:471), a typed dictionary of
table to columns whose own comment lists the gaps that grew it, plus `_AMENDABLE` and the amendable extraction
fields. Each run met a cell not yet on the list, changed it by hand, and a repair session added the column:
research records of runs 7, 9, 10, 12, 13 and 14 each open "Problems with the machinery" with "no verb corrects…"
and a new cell.

**Evidence.** 847 hand-fixed cells, 78 register rows (`select count(*), count(distinct gap_id) from gap_handfixes`).
Of the 630 I could attribute, 432 are on rows the same session had written (joined on `created_by_session`); the
rest are earlier runs' rows. Still open with hand fixes: GAP-663, 664, 665, 666, 671, 672, 673, 705, 759, 962, 964,
988, 989. This is rule 8's named anti-pattern (a list kept beside the thing it describes) and GAP-013 has said so
since before the window.

**Smallest change, in ladder order.**
1. Rule (rung 2): move the critic and the adjudication before the first emit. The critic reads the scratch copy's
   delta (`emit_batch_sql.py --out` writes it without registering a migration); one migration is emitted after the
   repairs. Then a wrong row of this run is withdrawn and written again through the verb that checks it
   (`retire-extraction` and the loader, which is resumable for exactly this), and most same-session hand fixes have
   no reason to exist. `SUBJECT_COMMIT` in adversarial.md becomes the commit that holds the uncommitted-to-main SQL
   file in the session folder.
2. For rows of earlier sessions, do not add columns one by one. Either leave the list as it is and accept a hand
   fix per new cell (do nothing, and say so), or invert it: a recorder's own words (notes, reasons, labels) are
   correctable by default and the list names what is never corrected in place (quote, value, identifiers, tier,
   authors, titles), which is PLAN.md section 4's "never by hand" list made into the refusal. The second is a
   change of behaviour: F-810, F-811 and F-824 were disputes over exactly how far `correct-cell` may reach, and
   F-824 was put to the owner. It needs his word, not a plan's.

**What could break.** With 1, the critic's subject is a file that is not a migration: `record-adversarial-pass`
and `adversarial_pass_audit.py` may require a migration path or a commit that holds one (not checked). Withdrawn
rows multiply (run 1 already retired 39 of 225). Rows written again get new ids, so readers' reports keyed by id
must be redone for them, which is right.

---

## T-5. "Verified" rests on a file the session itself writes, matched by id

**Mechanism.** Since 9ef5168 a figure cannot be inserted as verified, and since bb79b11 `amend-extraction` asks for
a report under `scratchpad/` whose `rows` hold `{"id": N, "ok": true}` (`_read_as_right`, scripts/db.py:14561).
The check reads the id and the word `true`. It does not know what the reader saw. A preliminary row changed after
the reading is still marked on the old report (`_unread` only resets rows already verified, db.py:14554). The
repair session's critic marked a figure verified by naming the loader's own id file
(repair-run-9-to-13/critic-report.md:8, :124). The author writes the export, the brief and the marking script
(`export.py`, `reader_brief.md`, `verify.py`), all per run.

**Evidence.** GAP-990 (open), F-808, F-842; before the code change F-697, F-716, F-788.

**Smallest change.** Add to the smallest existing thing (rung 5, a few lines): the report row carries the cells the
reader read (`_READ_CELLS` already names them: value, unit, as written, comparator, role, setting), and
`_read_as_right` compares them with the row as it stands. What reads it: `amend-extraction`. One committed export
(part of T-1's loader file) writes those cells into the reader's packet so they come back unchanged.

**What could break.** Reports of runs 1 to 14 have no such cells; the check must apply to marks made from now on
and leave stored statuses alone. A reader who corrects a setting in its answer returns a different text, which is
then, correctly, not a yes.

---

## T-6. What a source states and the vocabulary cannot hold goes into the prose of a gap that nothing reads

**Mechanism.** A figure needs a parameter with a quantity kind and a unit. There are 14 units and no verb adds one
(GAP-260; run-pipeline SKILL.md:383: "until then the figure waits on a gap"). A parameter cannot be made from a
quantity the source writes as a word (GAP-946). Harm not tied to a parameter "has no judgment row" (SKILL.md:417).
So each run closes with a gap listing figures in words: GAP-882 (ADA), GAP-974 and GAP-980 (run 14), GAP-902, 903.
A gap that names no parameter is offered by `next-run` only beside its topic while that topic is owed, then never
again (GAP-745, open; PLAN.md:145 calls it an "open problem").

The other way out is the nearest existing parameter, which is the bias CLAUDE.md section 7 describes for the item
layer: F-465 (HIGH: a path's slope under ramp gradient), F-499, F-537 (HIGH), F-610, F-696 (HIGH), F-768 (HIGH),
F-769.

**What reaches the guidebook.** Figures a source states are absent from every table a determination reads, with no
mark that they exist; others stand under a parameter whose definition does not hold them.

**Smallest change.** Reuse (rung 3) before any new verb: a statement under a provision term already takes
`--claim-type qualitative` with the source's words. Say in step 5 that a figure with no unit or parameter is
written so, under the term it concerns, with the number in its quote, and a gap names the missing unit once, by
unit and not by source. Then the words are a row with a quote, a locator and a lens, and the gap is short. Whether
units and parameters should be minted inside a run is a doctrine question (base is the owner's request layer) and
not mine to plan.

**What could break.** Qualitative rows that hold numbers are invisible to comparison; they must be found again
when the unit arrives (a query on provision rows whose quote holds a numeral). The reader's brief must not then
flag them as "a number it states is a figure".

---

## T-7. Tier and grey are graded on questions the owner has not answered

**Mechanism.** The grey rule and its exception ("unless a disability institute published it") are applied by each
run to reports, position statements and surveys the rulings do not name. research-run.md:71 says to take the
cautious choice and number the question. 15 findings are WITHHELD-FOR-OWNER, 11 of them on tier (F-468, F-507,
F-539, F-579, F-666, F-667, F-679, F-715, F-734, F-757, F-778); OD-177 to OD-182 are open; F-715 covers the grades
of seven sources. Runs regrade each other's sources (F-467, F-627 HIGH, F-703).

**What reaches the guidebook.** The tier decides the marker. Every figure of those sources carries a marker that
one answer may change.

**Smallest change.** Do nothing in code. Put the six questions to the owner as one list with the sources each
decides. Until then one sentence in step 5: a source whose grade waits on an open OD is not regraded by a later
run.

**What could break.** Nothing; the regrade session (od-172) already shows what an answer costs to apply.

---

## T-8. The instructions conflict, are too long to hold, and the parts that decide quality are not in the repository

**Conflicts.**
- Hand fixes. run-pipeline SKILL.md:37: "If a verb or field you need does not exist, stop and file a GAP… never
  hand SQL"; SKILL.md:587: "Never write the row by hand"; CLAUDE.md rule 10: "never patched with hand SQL". Against
  them research-run.md:74-76 and :93, PLAN.md section 4 and rule 3's amendment, which allow it. The skill's own
  last paragraph (:596) then lists cells that "need no hand fix". Findings spent on the disagreement: F-568, F-810,
  F-811, F-816, F-824.
- `fix_stop_hook_loop.sh`: CLAUDE.md section 7 "Run it whenever the grep prints 0"; research-run.md:77 "Do not
  run"; GAP-642 is the classifier refusing it.
- The reader's answer: research-run.md:66 asks for `{"rows": [{"id", "ok"}]}`; run 13's brief asked for
  `{"checked", "faults", "missing"}`, and run 13's record says "the step that marks rows as checked does not read
  the readers' answers".

**Mass.** A run is told to hold research-run.md (11 KB), run-pipeline (73 KB, lines up to 900 characters, every
refusal of every verb inline), multilingual-research (30 KB), batch-done (12 KB), CLAUDE.md (43 KB), the glossary
(177 KB), the rulings guide (61 KB), `issues --open` (30 KB) and `add-extraction --help` (15 KB). The rule on
settings, the commonest fault, entered research-run.md only on 2026-12-25 (9eb703b0).

**Not in the repository.** The second reader's brief, the critic's brief and the adjudicator's brief are written
by each run (`work/reader_brief.md` differs in each of the three sessions that kept one). They decide what gets
checked.

**Missing.** The search tool's written answer is not saved, by design (`.claude/hooks/record-command.py:230`), and
no instruction says a note may not rest on it: F-570, F-609, F-633, F-661, F-748; 34 `search_candidates.notes`
cells by hand. The order "record the reading before the figures" is only in the skill: GAP-481, refused in 15
sessions, 8 of them in the window.

**Smallest change.** All rung 2, and mostly deletion:
- one home for the hand-fix rule (research-run.md step 6); the two skill sentences and rule 10's clause point to it;
- delete `research-run.md:77`'s first sentence or CLAUDE.md's, whichever the owner's 2026-12-04 word does not cover;
- commit one reader's brief and one adjudicator's brief (`.claude/agents/`, beside `antagonist.md`), run 14's
  wording, with the answer shape the writer reads;
- two sentences in step 3 and step 5: notes rest on the saved list or a fetched document; `record-scan` before
  `add-extraction`;
- take the per-verb refusal lists out of run-pipeline section 4: `--help` is "the one home of a verb's flags"
  (SKILL.md:35) and the refusal text says the rest.

**What could break.** A reader's brief in the repository will be edited by repair sessions like any other file;
it is doctrine-adjacent (what counts as a fault) and wants the Opus floor.

---

## T-9. A scratch copy taken before another merge reverts that merge's corrections, and nothing refuses it

**Mechanism.** `emit_batch_sql.py` diffs the scratch copy against the canonical database as it is at emit time and
writes UPDATEs with absolute values keyed on the primary key (GAP-065, GAP-359, both open; SKILL.md:32 states the
hole and leaves it to the reader). Step 0 stops a second research run. It does not stop a repair session's data
migration from merging while a run is at work: the repair of runs 9 to 13 merged (#320, #321) between run 13 and
run 14, in sequence this time by the orchestrator's care. Runs 3 and 11 kept a `canon.sha` by hand.

**What reaches the guidebook.** A correction silently undone. `migration_reproducibility` compares counts only.

**Smallest change.** A few lines (rung 5): `/session-open` or step 1 writes the canonical file's sha256 into the
session folder (two runs already do); `emit_batch_sql.py` refuses when the canonical file no longer has it and says
"copy again from main and replay". What reads it: the emitter. T-1's resumable loader is what makes the replay
cheap.

**What could break.** Any merge of any data migration during a run forces a replay; with hourly runs and repair
sessions in between that will happen. That is the correct cost, but it argues for the orchestrator not merging
repairs mid-run.

---

## T-10. The register records, but it ranks by the wrong number, hides what recurs and closes loosely

- **Counts are loader bursts.** 1,512 occurrences in the window are 460 (problem, session) pairs. GAP-783: 145 in
  8 seconds; GAP-476: 89 in four minutes, then 67 in three seconds. `issues --open` orders by occurrences
  (db.py:450), and PLAN.md:135 sends repair sessions to "the register's highest counts".
- **`issues --open` leaves out the right refusals that recur.** The filter is open, or `CLOSED-FIXED` with
  occurrences since (db.py:447). 143 rows were closed `CLOSED-INVALID` on 2026-12-23 with "counted here if it
  recurs". They are not shown: GAP-581 has 79 occurrences since, in 10 sessions; GAP-526 58; GAP-645 39; GAP-635
  34; GAP-479 30 (`issues --open | grep -c 'GAP-581\|GAP-526'` prints 0). PLAN.md:113-114 calls exactly this "a
  tool or instruction that invites the mistake".
- **178 open rows have no occurrence** and so are in no listing at all (the view joins occurrences): among them
  the P1s GAP-359 and GAP-388.
- **Closure does not say what happened.** GAP-867 is `CLOSED-FIXED`, closed by a research run, resolution "A right
  refusal", 134 occurrences since. 58 `CLOSED-FIXED` rows have a sentence and no commit; 10 have nothing.
  A new occurrence files under a closed row and the row stays closed.
- **One row is one message shape, not one cause.** GAP-631 was fixed by commit 1ea60de and has 14 occurrences
  since: other calls, same sentence.
- **Hand fixes are logged by a script each run copies** (`hand.py`), and a change made without it is in no log:
  F-774 (22 settings), F-578, F-626. Nothing compares the migration's UPDATEs with `spot-repairs.jsonl`.
- **Not captured:** 128 failure shapes of the runs' own scripts and queries (section 6; U-1 `KeyError: 'unit'`
  48 times); four lines written after the last load (section 7).
- **Read by the next run:** every record says "In the register" and then "met again". Reading 30 KB at step 1 did
  not prevent GAP-481 in 8 window sessions.

**Smallest change.** Delete and reorder before adding:
- db.py:447: drop `status = 'CLOSED-FIXED' AND`, so any closed row with occurrences since is shown (a deletion);
- db.py:450: order by sessions, then hand fixes, then occurrences; print sessions first;
- research-run.md:25: read `issues --open --match <verb>` for the verbs about to be used, as PLAN.md:67 and
  SKILL.md:589 already say, not the whole list;
- rule: a research run does not close a register row; a row closed as fixed names a commit (`close-gap` can refuse
  `CLOSED-FIXED` without one: a few lines);
- hand fixes: move `hand.py` into the committed loader of T-1 so there is one copy. Whether the emitter can list
  UPDATEs that no verb stamped, I did not establish.

**What could break.** The open list grows by the recurring right refusals (about 40 rows); with `--match` that is
bearable. Old `CLOSED-FIXED` rows without a commit stay as they are; the refusal applies to new closures.

---

## T-11. Things typed that the writer already knows

- **The page of a quote.** The writer finds the quote in the saved text, which carries `[PDF page N of M]` marks
  (`retrieval_log.PAGE_MARKER`, :1097; `record-scan` already counts pages from them). The page is typed anyway, by
  each run's `find()`. 37 cells by hand, GAP-758, GAP-855, GAP-856. Smallest: the writer states the page when the
  quote stands on one page, and asks when it stands on several.
- **A quote across a page break** is refused because the mark stands between its halves (GAP-760, GAP-962), so
  quotes were cut before their verb: F-742 and F-772 (both HIGH). Smallest: the comparison reads a page mark as
  white space. A footnote mark between the halves is a harder case and stays a gap.
- **`--results-found`** is typed, the saved list is counted by each run's `l.py`; `log-search --result-artefact`
  could count it (F-835: "eighteen or nineteen").
- **`--jurisdiction` of a figure** is typed per row beside a source that holds one.

Each is a few lines in an existing function (rung 5). **What could break:** stored rows whose typed page disagrees
with the derived one will show up; that is a finding list, not a migration, and must not be auto-corrected.

---

## T-12. "Covered once" counts searches, while the leads found pile up

**Mechanism.** An item leaves the queue when each kind of search has been logged. A run reads two new sources and
stages 16 to 39 leads (run 3: 175). `select disposition, count(*) from search_candidates`: 453
PENDING-VERIFICATION against 62 ADMITTED. `next-run` shows a topic's `unread_leads` (28 for the next item) and
step 2 says to "settle those before searching for more", which the size limit makes impossible.

**What reaches the guidebook.** Nothing wrong; a claim of coverage that the lead list contradicts. And 1,317 topic
items remain at two a run.

**Smallest change.** Do nothing in code. Say in PLAN.md and in the run's report what "done" means (searched, not
read), and let the owner decide whether a topic with unread co-1 leads may leave the queue.

---

## T-13. Agents guess the schema

About 70 of the unregistered failures are `no such column` or `no such table` from readers', critics' and
adjudicators' ad hoc queries (U-3, U-6, U-8 to U-12, U-14, U-17 to U-25). Time only. Smallest change: one line in
the committed briefs of T-8 (`PRAGMA table_info` first, and the two views the export already uses). No code.

---

## What the gates did

Few register rows in the window come from a check (GAP-656, 734, 766, 991 open; GAP-738, 739, 869, 896, 970, 971
fixed). Checks were rarely wrong and rarely the thing that caught a fault: the critic was. One pattern recurs: the
writer lets a state in and a test at the end finds it (GAP-766, again as GAP-991: an older candidate admitted
without its search linked). That belongs in `resolve-candidate`'s refusal, not in a new check.

## Order I would take them in

T-8 (instructions, no code) and T-10's two one-line changes first, since they are cheap and runs are live. Then
T-4.1 with T-1 (one loader, critic before the emit), which together remove most hand fixes and most burst
refusals. Then T-5 and T-9, small code that closes a hole each. T-2, T-3, T-6, T-7 and T-12 need a number or a
word from the owner before anything is written.

## What I did not read or could not verify

- The item-by-item texts: I read register.md's sections and about twenty register rows in full, not the 913 items.
- The transcripts themselves; section 6 of register.md stands for them.
- `multilingual-research` beyond its headings; `governance/research-contract.yaml`; the glossary and the rulings
  guide; `.claude/rules/`; `antagonist.md`.
- `next_run`'s code beyond its output: whether a source read in parts is offered again (T-2) is unverified.
- `record-adversarial-pass` and `adversarial_pass_audit.py`: whether a pass can take a subject that is not a
  committed migration (T-4.1) or name several subjects (T-3) is unverified.
- `emit_batch_sql.py` beyond a grep for a base hash; `migrate_db.py`; `emit_data_migration.py`.
- Whether the emitter can tell a hand UPDATE from a verb's (T-10).
- Critic and quality-control reports: run 14's quality-control report in full, the others by search for the
  loader and its defaults. The session records: their "Problems with the machinery" sections and run 14 whole.
- No test suite or check was run. `db.py --help`, `issues --open`, `next-run` and `load-issues --dry-run` were run
  on the scratch copy only.
- The 198 hand fixes on earlier sessions' rows and the 217 on tables without a session column were counted, not
  read; the split "432 same-session" covers only tables with a single key and `created_by_session`.
- Run 15, at work while this was written.
