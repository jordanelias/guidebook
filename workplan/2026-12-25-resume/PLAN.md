# Resuming work after 25 December 2026: state of the repository, order of work, first brief

Written 2026-12-25 by an Opus instance for the orchestrating session, on the owner's instruction of that day. Read against `main` at
`a2c6d77e`. Counts were taken that evening; each stands beside its command or can be derived again. Trials were made on throwaway copies.

**Changed when carried out (2026-12-26).** A critic read the change before it was merged. (1) The patch of step 2a is not applied:
the audit of 25 December had classed the verified mark for provision statements as the owner's question, and the mark's check compares
neither a statement's words nor its provision. It is now OD-191 (section 6). (2) A direction that sources contest is recorded as
`contested` (`run-pipeline`, the verb and OR-21), so step 4's brief says so. (3) Found and left for the next tooling pass: a reading
recorded as the whole text but only pre-screened by a script is accepted as grounds for `verified`; no live verified row rests on one.

## 1. Verdict

**`main` is healthy and research run 17 can start. Nothing found would stop a run or corrupt the database.** One small tooling
change goes first, because each run without it leaves work behind that has to be done again.

**The gravest finding is not about the runs. It is that what they record cannot yet become a value in the guidebook.**
The database holds 2,593 verified figures and no live determination (the last was withdrawn on 2026-09-18). I ran the engine on ten
well-covered parameters. Nine gave no value. I opened the reason for five, and it was the same each time: nobody has recorded which way is
better for disabled people (is a wider door better, or a narrower one?). Of 139 parameters that hold verified figures able to
give a value, 128 have no such direction. More research on them changes nothing until that is recorded.

**Part of the answer is already in the database.** For door width the record says "No direction is set: no admitted source states
one". That was true on 23 December. A source read later says it: "A wider clear opening than current ADA-ABA standards 815 mm
(32 in.) would improve usability" (REF-00468, extraction 4152). With that one direction set on a copy, door width for people with
mobility impairments went from no value to 860 mm, resting on tier 2 evidence. No run was told to look back. Step 4 does it.

**Second finding: the queue counts a country as done once its code was searched for, not once it was read.** Norway, Sweden and
Canada left the queue with their national building rules located and unread (their session records say so). 524 leads wait unread; each
run adds about twenty and reads two or three.

## 2. What was run, and what it showed

| Tried | Result |
|---|---|
| CI on `main` | green on `a2c6d77e`; no pull request is open |
| All 91 registered checks | no blocking failure. Six advisory ones fail, as before: `scan_debt`, `verified_scan_integrity`, `citation_mining_backlog_t2`, `author_fidelity`, `skill_vocabulary_audit`, `retired_vocabulary` |
| Database | integrity and foreign keys clean |
| Step 0 of the run instruction (is another run open?) | works; prints nothing, so a run may start |
| `next-run`, and the critic's list of unread migrations (step 7) | work; the list gives run 16's two repair migrations |
| A figure with no group: written, listed, marked verified, linked, its last link retired | all work |
| Second reader's packet and answer in the prescribed shape | accepted; a row without a full reading is refused with a clear message |
| Clearing REF-01083 (record the full reading, change five methods) | works; it leaves the queue |
| Scratch copy to rows file to migration to database | works; the tool names the database it opened |
| The closing gates | run and give sensible answers. They were red only for what the rehearsal left out (no searches, no critic) |
| The verbs the instruction names whose help I opened (19) | all exist |

**Faults in the run instruction** (all small; step 2 mends them):

1. Step 1 asks for a session name that says what the run takes; step 2 is where the run learns it.
2. Step 2 says a source that cannot be had takes `processing_blocked_reason`. The cell takes one of nine fixed words, and the
   instruction names none.
3. Step 1 has the run refresh the dashboard; step 9 has the merging session do it straight after each merge. Once is enough.
4. Step 5 on directions says when not to set one, and never tells a run to look for a sentence that states one.
5. Statements about provisions (what must be there, as against how large) are read by the second reader like figures, but the tool refuses
   to mark any of them verified. 2,149 stand as "preliminary", each on a source recorded as read whole.

## 3. What is outstanding

**(a) Before the next run.** Nothing is strictly needed. Steps 1 and 2 below go first because they are short and stop loss.

**(b) Alongside the runs.**

| What | Why it reaches the guidebook |
|---|---|
| Directions that held sources already state (step 4) | without one, no value can be shown |
| Hand repairs no critic has read: `workplan/2026-12-25-run-audit/PLAN.md`, list (a) item 10 | wrong cells would stand under values |
| National codes located and not read (run 19) | the comparison of countries would lack them |
| Marking statements on provisions verified (OD-191) | the page must say "read, none yet verified" of them otherwise |

**(c) Can wait.**

| What | Why |
|---|---|
| The rest of list (a) in that plan (closing register rows, short quotes, titles, old group links) | tidying, or rows that stay marked preliminary; take a few in each repair session |
| OD-92, OD-99, OD-100 not built into the engine | the engine refuses such a cell, which is safe. Build before the first page that needs one |
| Missing units (per mille, torque, gloss, angle, speed) | figures are safe in the words of gaps. Add all in the next schema change; no question for the owner is needed |
| An old scratch copy writing an old value back | only when two sessions write at once; one writer at a time prevents it |
| Owner answers of 5, 6 and 14 December not carried out (deletions, two lost plan files, the shorter glossary) | none touches evidence. One tooling session, after OD-183 is answered |
| Duplicate leads (the same German study staged several times) | costs a reader seconds |

No new table, check or script is proposed.

## 4. The steps, in order

One session writes to the database at a time. Start nothing that writes rows until the one before is merged.

### Step 1. Governance: put the record on `main`

On branch `claude/bold-gauss-fyrcfp`, which already holds the owner's instruction (commit `08ac44ba`):

1. Add this file.
2. At the end of `references/project-standards.md`, add one entry, "Registration 2026-12-25 — OD-186 to OD-190", with the five questions of
   section 6, each followed by `OD-n STATUS: REFERRED BACK TO THE OWNER`.
3. In `workplan/2026-12-25-run-audit/PLAN.md`, directly under the heading "(b) Questions only the owner can answer", add: "**The labels
   OD-184 to OD-188 below were never registered and now name other questions in the ledger. For the current questions read
   `workplan/2026-12-25-resume/PLAN.md`, section 6.**"
4. `scripts/preflight.sh`, pull request, tests green, merge. This must be on `main` before a run starts: a run numbers its own questions
   from the highest number it finds there.

### Step 2. Tooling: one pull request, merged before run 17

*As carried out: 2b only, with the corrections above. 2a waits on OD-191.*

**2a. Statements about provisions can be marked verified.** Apply the patch in the appendix. It removes a refusal: a
statement is then held to the same rule as a figure, a recorded full reading and a second reader's report. Ground: the owner, 2026-10-30,
a source is covered when it "has been read and had information extracted from it then verified". That names no exception
`[ASSUMPTION: it covers statements as well as figures]`. Then add two cases to `scripts/tests/test_db_amend_writers.py`, built like its existing cases
on marking a figure verified: a provision row whose source has a full catalogue reading, with a right report, is accepted;
one whose source has only a partial reading is refused. Tried on a copy: a real row was marked, and
`test_run_pipeline_refusals.py` and `test_db_amend_writers.py` both passed with the patch (the two new cases are not written).

**2b. `.claude/commands/research-run.md`, five edits.**

| Where | Change |
|---|---|
| Step 1, first sentence | Replace "`/session-open research-run-<what it takes>`." by "`python3 scripts/db.py next-run` only reads: run it to learn what the run takes, then `/session-open research-run-<number from your brief>-<what it takes>`." |
| Step 1, last sentence | Delete "Then run `/refresh-dashboard`, so that the owner's page shows everything merged before this run." |
| Step 2, first bullet | After "`amend-source --field processing_blocked_reason`" insert " `--replacement no-full-text`" |
| Step 5, the bullet beginning "A parameter's direction" | Replace the bullet by: "A parameter's direction is set only from a source that states it (`set-parameter-direction --ref-id`), never from an inference; if none does, it stays empty. Before the critic, go through the sentences this run recorded for each parameter that has none: one saying that wider, lower, gentler or lighter is better for disabled people states it. A stored reason that begins 'No direction is set' was true on its date only. A direction cannot be changed once set: use `--dry-run`, and have the second reader confirm the sentence first. If another source says the opposite for some group, do not set it; name both in the pull request text." |
| Step 5, "Mark verified the figures found right" | Replace "the figures found right" by "the figures and the statements about provisions found right" |

Checks: `python3 scripts/run_checks.py --selftest`; the three tests that touch this (`test_run_pipeline_refusals.py`, `test_db_amend_writers.py`,
`test_db_integrity.py`); `scripts/preflight.sh` once. No database file in this pull request.

### Step 3. Research: run 17 (brief in section 5)

Then, to merge it, and every later run:

1. Fetch its branch, save its database to a file (`git show <branch>:data/guidebook.db > <file>`), and compare it with `main`'s. Expected: no row gone, no grade
   changed, integrity ok, no foreign key fault. Anything else is explained by the run's own text, or the pull request waits.

```
python3 - data/guidebook.db <file> <<'P'
import sqlite3,sys
c=sqlite3.connect(f"file:{sys.argv[1]}?mode=ro",uri=True); c.execute("attach ? as n",(f"file:{sys.argv[2]}?mode=ro",))
for (t,) in c.execute("select name from main.sqlite_master where type='table' and name not like 'sqlite_%'").fetchall():
    k=','.join(f'"{r[1]}"' for r in c.execute(f'pragma main.table_info("{t}")') if r[5]) or 'rowid'
    n=c.execute(f'select count(*) from (select {k} from main."{t}" except select {k} from n."{t}")').fetchone()[0]
    if n: print("ROWS GONE",t,n)
for r in c.execute("select o.ref_id,o.tier,e.tier,o.evidence_type,e.evidence_type from main.evidence_sources o join n.evidence_sources e using(ref_id) where o.tier is not e.tier or o.evidence_type is not e.evidence_type"): print("GRADE CHANGED",r)
print("integrity",c.execute("pragma n.integrity_check").fetchone()[0],"| foreign key faults",len(c.execute("pragma n.foreign_key_check").fetchall()))
P
```

2. All tests green, then merge. There is no required check on `main`, so look; GitHub will not stop you.
3. `/refresh-dashboard`. Rename the session "(CLOSED) ..." and archive it, once its last commit is on `main`.

### Step 4. Research side, rows only: record the directions that held sources already state

One Opus session after run 17 is merged. It searches nothing and admits nothing. Its brief:

> A data session: rows only, no code, no search, no new source. Read CLAUDE.md and `workplan/2026-12-25-resume/PLAN.md`. Work on a scratch copy and through the verbs.
> 1. For every active parameter with no `accessibility_direction`, those with most sources first, read its recorded sentences (`claim_text`, live rows). Where an admitted source
>    says which way is better for disabled people, prepare `set-parameter-direction` with that source and the sentence quoted in the rationale. A rule that only sets a least or a most value
>    does not say it: leave those (OD-187 is open). Door width: REF-00468, extraction 4152.
> 2. Where sources disagree by group, record `contested`, with both groups and both sources in the rationale, and list them. Corridor width is one: REF-01147 (extraction 1599) says wider is better; REF-01139 (extraction 1265) says a very wide space makes it harder
>    for blind people to find their way.
> 3. Before anything is written, a `second-reader` instance that did not choose the sentences reads each one in its source and says whether it states the direction. A direction cannot be changed once set.
> 4. Close GAP-602 and GAP-990 if what merged on 25 December and in the tooling pull request answers them, naming the commit.
> 5. One critic of another model, which also reads the hand repairs no critic has read: `workplan/2026-12-25-run-audit/PLAN.md`, list (a) item 10. An Opus adjudicator that wrote none of the rows decides its findings.
> 6. No determination is written. On a throwaway copy, run `scripts/assess/assess_cell.py` for each parameter that gained a direction, for the group its figures mostly concern, and put in the pull request text which would now give a value and
>    which not, with the reason the engine gives.
> A batch that searches nothing is red on R1, R9a and R9b and on nothing else; say so in the pull request text. Open one pull request, unsubscribe from it, do not merge it, and send its number to session_01Ub36iPaTrwAH43cQtQtdRN.
> The repository is public: never type any e-mail address, or the owner's name, into a command or a file.

A direction alone will not be enough everywhere. On a copy, corridor width with a wider-is-better direction set still gave no value: straight corridors,
turns and passing places stand side by side as one quantity, some of them without "at least" or "at most". That is work for the sessions OD-186 asks about.

### Step 5. Research: runs 18 to 21, then a repair session

As section 5 lists them. After run 21, one repair session (the existing rhythm is one in five runs), taking the register's most frequent
real faults and part of list (a).

## 5. The runs

**The queue's own choice, played forward on a copy** (each item treated as done, then asked again):

| Run | Queue gives | Keep? |
|---|---|---|
| 17 | English: people who are blind or see badly; design that fails. REF-01083 to clear | Yes. The first has a strong unread lead by the RNIB |
| 18 | European Union, in English | Yes. It was done in German and French, so little may be new; a short run is a good result |
| 19 | English: the topic that holds the national codes; bathrooms and grab bars | Yes, **as a reading run**: read codes already located (46 leads) rather than search. Reviews and trials hardly exist for "a table of standards" |
| 20 | United Kingdom, in English | Yes |
| 21 | English: reach range and controls; thresholds | Yes |

**Is the choice sound?** The order is: it follows the owner's ruling to cover everything once first, and the item just done does leave. Two weaknesses:

- "Done" means searched, not read (section 1). Run 19 eases it without any change to the tool; whether to make it a rule is OD-188.
- A search counts by its label, not its content. The queue holds the review search for "design that fails" as done in English, on a PubMed query
  limited to German papers. The brief for run 17 puts that right. No tool change: one case.

**How a run is launched**, as runs 4 to 16 were: `create_session` with title "Research run N", model `opus`, source `https://github.com/jordanelias/guidebook`,
revision `main`, in the "Research" environment (the default here; its network is open). No branch is named, since the run makes its own. One run at a time; the next starts only
when the last is merged. Earlier starts were one to two hours apart. Schedule nothing: the owner named no interval.

**What the brief must hold:** the number; whom to tell; how to treat sources whose grade waits on an open question; anything about the items that the queue does not show; the privacy rule.
Everything else is in the instruction. Drop from the old briefs the lists of unread repairs (step 7 derives them) and the lines about the stop-hook script (removed).

**The exact brief for run 17:**

> Do one research run, number 17. Read .claude/commands/research-run.md whole and follow it from step 0 to step 9: it says what to work on, how to check it, the Opus adjudication, and that you open one pull request and do not merge it. In step 9, send_message to session_01Ub36iPaTrwAH43cQtQtdRN.
>
> You are the first run since the instruction changed on 25 December. The second reader is now the `second-reader` agent with a fixed packet and answer. A figure whose passage settles no group is written with none. Judged cells are written row by row, never by a table in a script, so do not copy a loading script from an earlier run. Say in the pull request text where the instruction was wrong or unclear.
>
> About this run's items:
> - REF-01083 is one paragraph, § 12-6, of the Norwegian building rule. Its saved page (retrieval-log/session_2026-12-07-visual-aids-wayfinding-3/2837906ff0b1b8c1-full-text.txt) also holds the other paragraphs of chapter 12. Read § 12-6 whole, subsection 5 on dwellings included, and record that as the full reading, saying so in its note. Write no figure from another paragraph under REF-01083. Stage the rest of chapter 12 as one lead under jurisdiction-matrix-accessibility-standards, noted as Norway's national rule, located and not read.
> - For people who are blind or see badly, read lead 643 first (RNIB, Building Sight, 96 pages). It must be fetched again.
> - Of the unread leads, settle those in English in this run; leave those in other languages for the runs in their language.
> - For design that fails, the queue holds the review search as done, but that search was limited to German papers. Make one for reviews in English as well.
>
> OD-177 to OD-182 are unanswered. Leave the grades of REF-01140, REF-01147, REF-01155, REF-01156, REF-01162, REF-01172, REF-01173, REF-01185 and REF-01194. Under OD-180, a figure a source takes from a rule or standard and asks for as its own stays its claim at the source's grade, with the rule named in the row. Under OD-181, a professional body's position statement that cites no study and gives no results is held at tier 5. Under OD-182, a conference paper that nothing shows was reviewed is held as grey.
>
> The owner ignores economic findings for now. The repository is public: never type any e-mail address, or any part of the owner's address or name, into a command or a file, and do not search for it; a check reads for it. When the stop hook fires only for transcripts or command logs, do not commit for it.

For runs 18, 20 and 21, use the first, fourth and fifth paragraphs with the number changed. For run 19 add: "This is a reading run. Of the leads under
jurisdiction-matrix-accessibility-standards take national codes that were located and never read, Norway's and Canada's first, and one source by disabled people or their
organisation for bathrooms. Search only what the queue still owes, once each." If any of OD-177 to OD-182 is answered meanwhile, replace its sentence by the answer.

## 6. Questions for the owner

Looked up in the rulings guide and the ledger; these are what they leave open. Work goes on under the default until each is answered.

- **OD-186. Shall some sessions turn what is recorded into values now, or only when everything has been searched once?** You ruled "cover everything once first". What is left is 24 countries (counted by language) and 1,315
  topics (each counted once per language). At two topics a run that is about 680 runs, at an hour or more each, before any value is shown. *Recommendation:* after every five research runs, one session that takes
  the parameters with most evidence, door width first, through to a value for you to look at. It would also show early what the research is missing. *Default:* no value is written.
- **OD-187. Where no source says which way is better, may we say it ourselves?** Rules give "a door at least 85 cm wide" and do not say that wider is better. Until a direction is recorded no value
  can be shown, however many sources there are. *Recommendation:* yes, where every rule found sets the limit on the same side and no source says the opposite, with the reason written down and marked as our judgment. Where a source says the opposite for some people, as for very wide corridors and blind
  people, record that the groups differ and show no single value. *Default:* only from a source.
- **OD-188. Is a country or topic covered when its sources were found, or when they were read?** Norway, Sweden and Canada count as covered with their national building rules unread. *Recommendation:* every third run
  reads what was found and searches almost nothing, national codes and disabled people's own work first. That makes the first pass longer. *Default:* found is enough; run 19 reads codes in any case.
- **OD-189. Shall your e-mail address be removed from what is already public?** The audit of 25 December reports it in session logs and three retrieval files on `main`. New copies are now blocked. Removing it from today's files is simple; removing it from
  the history means rewriting the repository, which breaks every existing link to a commit. *Recommendation:* remove it from today's files, leave the history. *Default:* nothing is touched.
- **OD-190. Will you make GitHub refuse a merge whose tests fail?** The audit of 25 December found six that went in with failing checks. It is a setting only you can change (Settings, Branches, a rule for `main` that requires status checks). *Recommendation:* yes. *Default:* the merging session looks each time.

- **OD-191. May a statement about what a building must provide be marked verified, as a figure can?** Today none can, so a source holding only
  such statements never counts as covered. *Recommendation:* yes, once the second reader is shown the statement's words and the provision it
  is filed under. *Default:* they stay preliminary.

**Still waiting from before**, each with its recommendation in the ledger: OD-177 (keep REF-01140 grey), OD-178 (a disabled people's organisation's own guide: tier 2 without proof of who wrote it), OD-179 (a review by a colleague in the same institute does not count as outside
review), OD-180 (a figure taken from a rule carries the rule's grade), OD-181 (a professional body's statement: tier 2 if it names its studies, otherwise tier 5), OD-182 (an unreviewed conference paper is grey), OD-183 (keep the rewritten search skill), OD-184 (dashboard refreshed by sessions, as now).
"Yes to all recommendations" would settle them. OD-180 matters most: by the earlier repair session's own count, it changes what 44 of 605 computed answers show.

**Not asked, because no answer is needed:** units (a tooling matter); how many statements a run may write (the limits hold); the wording of `CLAUDE.md` section 7 (the script it named is gone).

## 7. What was not checked

- No search, download or subagent was run, so the web tools, the `second-reader` and `antagonist` agents and publishing the dashboard are untried here.
- The rehearsal used five old figures and one new one. New sources, translations, new words, conflicts, and recording and closing a critic's pass were not rehearsed. The full closing check on the copy failed one blocking check, and one advisory test failed too, because I had left the old transcripts out of the copy; it was not repeated on a complete one.
- The engine was tried for one group on each of ten parameters. The reason for "no value" was read for corridor width, door width, turning circle, contrast and landing length, corridor width twice; the other four without a value were not opened.
- The two sentences on door and corridor width were read in the database, not in their sources. The patch has not been read by a critic.
- The content of runs 1 to 16 was not audited again. That Sweden's and Canada's rules are unread rests on the session records.
- The e-mail address was not looked for.

## Appendix. The patch for step 2a

Save the block to a file and run `git apply <file>` on a branch from `main`.

```diff
diff --git a/scripts/audit/verified_scan_integrity.py b/scripts/audit/verified_scan_integrity.py
index 4c39ef62..355b2c8f 100644
--- a/scripts/audit/verified_scan_integrity.py
+++ b/scripts/audit/verified_scan_integrity.py
@@ -25,8 +25,6 @@ Three classes, each printed with its sources and its remedy:
                                  mode with catalogue_version >= parameter_id, or targeted at
                                  the parameter -- the rule v_scan_ledger states; a provision
                                  row, a catalogue reading of its source): record-scan
-A provision row that is `verified` is VERIFIED-WITHOUT-FULL-READING whatever its readings:
-no reading can yet be recorded as covering a provision (db._require_full_scan_for_verified).
 A row can sit in more than one class. FAIL when any class is non-empty.
 
 ADVISORY, and red on main while the legacy rows stand (derive: run it). Re-grading them is
@@ -55,14 +53,14 @@ def main():
                   file=sys.stderr)
             return 2
         # db._covering_scan's rule: a provision row (parameter_id NULL, migration 170) is covered by a catalogue
-        # reading of its source only, and is never `verified` (no reading can yet be recorded as covering a provision)
+        # reading of its source only
         cover = ("EXISTS (SELECT 1 FROM source_scans s WHERE s.ref_id = x.ref_id{full} "
                  "AND ((s.mode = 'catalogue' AND (x.parameter_id IS NULL OR s.catalogue_version >= x.parameter_id)) "
                  "  OR (s.mode = 'targeted' AND s.target_parameter_id = x.parameter_id)))")
         rows = conn.execute(
             "SELECT x.extraction_id, x.ref_id, COALESCE(x.parameter_id, x.provision_term_id), "
-            "  x.extraction_status = 'verified' AND (x.parameter_id IS NULL OR NOT "
-            + cover.format(full=" AND s.text_scope = 'full'") + "), "
+            "  x.extraction_status = 'verified' AND NOT "
+            + cover.format(full=" AND s.text_scope = 'full'") + ", "
             "  COALESCE(e.verification_status, '') <> 'VERIFIED', "
             "  NOT " + cover.format(full="") + " "
             "FROM source_value_extractions x "
diff --git a/scripts/db.py b/scripts/db.py
index 3be9c081..6955c1e2 100644
--- a/scripts/db.py
+++ b/scripts/db.py
@@ -12437,15 +12437,7 @@ def _refuse_figure_on_provision(cells: dict, context: str):
 def _require_full_scan_for_verified(conn, ref_id: str, parameter_id, context: str):
     """OR-11a (owner 2026-10-29): `verified` requires a recorded FULL-scope reading that covers
     the row's parameter. Before this, `verified` was a self-declared word nothing read.
-    A provision row (parameter_id None) is refused outright: no reading can yet be recorded as covering
-    a provision, so no reading can warrant `verified` for one."""
-    if parameter_id is None:
-        raise Refusal(
-            f"{context}: extraction_status='verified' requires a full-scope reading that covers the row's "
-            f"subject (OR-11a), and a provision row's subject is a provision: `record-scan` records a reading "
-            f"against parameters only, so no reading can yet be recorded as covering a provision. Leave the "
-            f"row preliminary or reviewed until a reading's coverage of a provision can be recorded. Nothing "
-            f"was written.")
+    A provision row (parameter_id None) is covered by a catalogue reading of its whole source (`_covering_scan`)."""
     scan = _covering_scan(conn, ref_id, parameter_id)
     if scan is None or scan["text_scope"] != "full":
         have = "no reading covers it" if scan is None else (
@@ -12453,7 +12445,8 @@ def _require_full_scan_for_verified(conn, ref_id: str, parameter_id, context: st
             f"text_scope={scan['text_scope']!r}")
         raise Refusal(
             f"{context}: extraction_status='verified' requires a full-scope reading of "
-            f"{ref_id} that covers parameter {parameter_id} (OR-11a, owner 2026-10-29); "
+            f"{ref_id} that covers "
+            f"{'its provisions' if parameter_id is None else f'parameter {parameter_id}'} (OR-11a, owner 2026-10-29); "
             f"{have}. Derive the whole text (scripts/research/full_text.py), record it "
             f"(db.py record-scan --text-scope full), then mark the row verified. Nothing "
             f"was written.")
@@ -13487,8 +13480,8 @@ def insert_extraction(data: dict, session: str, dry_run: bool = False,
 
     * NEITHER OR BOTH of `parameter_id` and `provision_term_id` (migration 170). A provision row also refuses a
       term `terms` lacks, no claim_type or a quantity claim_type, a unit or a comparator (a figure is filed under its
-      parameter), a source with no catalogue reading, and `verified` (`_covering_scan`,
-      `_require_full_scan_for_verified`).
+      parameter), a source with no catalogue reading, and `verified` without a full one
+      (`_covering_scan`, `_require_full_scan_for_verified`).
 
     * A `parameter_id` whose row is not `status='active'`. A
       determination keyed on a parameter folded into another is a determination about
diff --git a/scripts/tests/test_run_pipeline_refusals.py b/scripts/tests/test_run_pipeline_refusals.py
index e19e24c4..506c0d0b 100644
--- a/scripts/tests/test_run_pipeline_refusals.py
+++ b/scripts/tests/test_run_pipeline_refusals.py
@@ -2779,15 +2779,15 @@ record("T013-12", "log-search --help lists --gap-id; add-gap --help lists the su
 
 # The verified-scan reader: independent oracle (SQL over the base tables), not the script's own query.
 # A live extraction is not retired (migration 158) and names an active parameter or a provision's term (migration
-# 170; owner 2026-12-09). A provision row is covered by a catalogue reading of its source and is never `verified`.
+# 170; owner 2026-12-09). A provision row is covered by a catalogue reading of its source.
 LIVE = ("FROM source_value_extractions x JOIN evidence_sources e USING (ref_id) LEFT JOIN base_parameters p "
         "ON p.parameter_id = x.parameter_id WHERE e.superseded_by_ref_id IS NULL AND x.retired_at IS NULL "
         "AND (x.parameter_id IS NULL OR p.status='active')")
 COVER = ("EXISTS (SELECT 1 FROM source_scans s WHERE s.ref_id=x.ref_id{full} AND ((s.mode='catalogue' AND "
          "(x.parameter_id IS NULL OR s.catalogue_version>=x.parameter_id)) "
          "OR (s.mode='targeted' AND s.target_parameter_id=x.parameter_id)))")
-CLASSES = {"VERIFIED-WITHOUT-FULL-READING": "x.extraction_status='verified' AND (x.parameter_id IS NULL OR NOT " +
-           COVER.format(full=" AND s.text_scope='full'") + ")",
+CLASSES = {"VERIFIED-WITHOUT-FULL-READING": "x.extraction_status='verified' AND NOT " +
+           COVER.format(full=" AND s.text_scope='full'"),
            "SOURCE-NOT-VERIFIED": "COALESCE(e.verification_status,'')<>'VERIFIED'",
            "NO-COVERING-READING": "NOT " + COVER.format(full="")}
 
```
