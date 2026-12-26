# Plan: three owner answers into the tools (OD-180, OD-187, OD-191)

Written 2026-12-26 by the adjudicating model (Claude Fable 5.2) from `DOSSIER.md` in this folder, the ledger, the code and
a prototype run on a scratch copy of the database. Nothing in the repository other than this file was changed and nothing
was committed. Every count below is a measurement of that day; the command that recomputes it stands beside it
(`CLAUDE.md` rule 7a). Re-run, do not trust.

---

## Part 1. For the owner

### What changes in what a reader sees

**1. A figure taken from a rule shows the rule's mark (OD-180).**
When a guide or a disability organisation asks for a figure that it took from a building rule or a standard, the figure
keeps its place: it is still the value shown where it is the most accommodating, and the cell keeps its state. What
changes is the circle beside it. It now shows the rule's mark, not the mark of the publication that repeated it, unless a
study is recorded as confirming that figure. The mark only ever goes down by this rule, never up.

- Measured on today's rows: 14 of 951 computed answers change their mark, and none changes its value or its state.
- More will follow as the origin of older figures is corrected by reading (see "data steps"): 52 of 951 in a rough
  upper-bound simulation, again marks only. Your own example (a tactile-paving depth an organisation took from a
  standard) is among those: its row does not yet say that its origin is a rule, so it changes only after that repair.

**2. The project may say which way is better (OD-187).**
Where no source says whether more or less is better for a disabled person, a run may now record the project's own
judgment, but only where every figure held for that measure sets a limit on the same side (all "at least", or all "at
most") and the run has found no source saying the opposite. The reason is written, and the answer itself carries the words
"the project's own judgment". Where a source says the opposite for some people, the measure is recorded as contested with
both groups named, and no single value is shown, as today.

- 37 measures qualify on the mechanical half of the test today. If every one were judged, 148 cells that today show
  nothing would show a value. That is an upper bound: several of the 37 are plainly not safe to judge without thought
  (noise, door closing speed, signal level), and a run must write a reason for each one and have it checked.
- The judgment undoes itself. If a later figure sets the limit on the other side, the engine stops using the judgment
  and the cell shows no value until someone looks again.

**3. Statements about what a building must provide can be marked verified (OD-191).**
A statement such as "a hearing loop is to be provided" can now be marked verified once a second reader has been shown the
statement's words and the provision it is filed under, and found it right. The tool checks that both were on the page
the reader was given, and that the whole source had been read.

- 216 statements already have such a second reading on file from run 17 and can be marked at once.
  The remaining statements (2,365 live in all) need a second reading in later runs.

### What I decided on your behalf, and why

I applied your test to each conflict: what is accessible design for, and what serves a disabled person best here.

- **The rule's mark, not the rule's weight.** The number that was simulated for you with OD-180 ("44 of 605") did
  something different from the option as worded: it took the figures away altogether, so shown values changed, some to
  less accommodating ones (a ramp slope shown as 5 % would have become 8 %). I rejected that. A disabled reader is best
  served by seeing the most accommodating value anyone asks for, with an honest mark saying it rests on a rule. So the
  option is built as: same value, same state, the rule's mark.
- **A rule that is named but not yet held here counts as the lowest rule mark (○)** until it is fetched and admitted.
  Claiming less than we know is the safe side; the mark corrects itself when the rule is held.
- **A study named as the origin of a figure is not a rule.** Its figure keeps the publication's mark.
- **"Every rule found on the same side" is read strictly.** One figure that is a single point, a range or "about"
  means no judgment by the project. A wrong direction would pick the least accommodating value and call it best, so
  the test errs toward saying nothing.
- **A direction with no source named is the project's judgment.** No new column: the empty source cell is the mark.
  Two old directions are in that state. Ramp run length passes the test and stands as our judgment. Ramp gradient does
  not pass (one figure is a single point), but its written reason quotes sources that state it, so the first data step
  restates it from its source.
- **A judgment gives way to a source.** If a source is later found that states the direction (or the opposite for
  some group), it replaces our judgment.
- **One small part of an earlier answer of yours is built with this (OD-92, "Strongest verified, non-grey").** Without
  it, three ramp cells where one source's figure now shows the rule's mark and another source states the same value at
  full mark would have been refused. With it they keep their value at the stronger mark. Only the part with no
  unverified, grey or thin source involved is built; the rest of OD-92 and OD-99 stay as they are.
- **For statements, "shown" is checked by the tool.** The reader's page must carry the statement's words and the
  provision's name exactly as stored. Figures are checked as before.

### What I ask

Nothing. The ledger, your rulings guide and your test settle every point above. The highest question number in use is
still OD-191 (`git grep -ohE 'OD-[0-9]+' origin/main -- ':!transcripts' | sort -t- -k2 -n | tail -1`).

Two things you may want to look at when the work lands, neither blocking:

- Between the tooling being merged and the first data step, seven ramp-gradient cells compute as "no value" (the
  judgment test fails on one point figure). No stored answer exists today, so nothing shown changes; the first data step
  restores them.
- The mark changes will be most visible on tier 2 guides that restate national standards.

---

## Part 2. Adjudications

The lens, verbatim: *"what does accessible design aim to accomplish, and based on that, how does this question/conflict
fit into the paradigm of how best to design accessibility for people with disabilities?"*

Each line gives the ruling, how it follows from the lens, and what it supersedes (rule 0). `RR` is
`.claude/commands/research-run.md`, `SK` is `skills/run-pipeline_SKILL.md`, `AC` is `scripts/assess/assess_cell.py`.

### OD-180

| | Ruling | From the lens | Supersedes / must be corrected |
|---|---|---|---|
| C1 | The 2026-12-07 "T2" grades the publication. OD-180 grades the figure. Both stand. | A disability organisation's voice keeps its standing; a reader is not told a rule's number is research. | Nothing. |
| C2 | No source is re-tiered. Grey sources are untouched (they already show ⚠). | Re-tiering would remove an organisation's own demands from anchoring and lower what a reader is shown. | Nothing. OR-19 / GAP-118 left as they are. |
| C3 | The shown value's mark is the grade of the figures that state it. A figure taken from a rule carries the rule's mark where that is weaker than its source's. | The mark tells a disabled reader and an advocate how far a number can be leaned on. | `governance/tier-system.md` §5, the OD-59 sentence "the marker of its own source"; `AC` comment "OD-59's 'its own source'". |
| C4 | A norm's figure a source adopts as its own demand is "taken from a rule". It stays a `claim`, still supplies the value, and shows the rule's mark. | The most accommodating value asked for stays visible; only the honesty of the mark changes. | `SK:411` "The engine weighs it at the source's own tier; whether it should is an open owner question (OD-180)"; `_no_rule_repeat` docstring "weighed at that source's tier". |
| C5 | One definition: a figure is taken from a rule when `root_type = 'committee_assertion'` and it names another work (`root_ref_id` is another source, or `echo_of` is set). Held rule: that source's band. Named and not held: ○. | Where we do not hold the rule we claim the least; the reader is never over-assured. | `second-reader.md` check 5 "Do not fault `root_type` or `root_ref_id`" is narrowed (step 5). |
| C6 | "Unless a study confirms" is the existing `confirms` edge to that row (R39). No new machinery. | A confirmed figure is research-backed and should say so. | Nothing. |
| C7 | The docs in C3 and C4 are corrected; `RR:119-122` already says the right thing and stays. | | As listed. |
| — | Rejected: the simulation behind "44 of 605" (removing the figures); reclassifying the source; a tier column on `external_root_registry`; admitting unfetched rules; applying the rule to studies named as origin. | Each either lowers what a reader is shown or adds machinery the goal does not need. | |
| — | OD-92 in part: where every source stating the shown value is verified and none is grey or thin, the value takes the strongest mark. | Without it OD-180 would cost three cells their answer. | `governance/owner-rulings-guide.md` rows for OD-92 ("Not yet built") become "built in part". |

### OD-187

| | Ruling | From the lens | Supersedes / must be corrected |
|---|---|---|---|
| C8 | A direction is from a source, or is the project's judgment under the owner's two conditions. | A value nobody can pick helps no one; a guessed direction can harm. The conditions are the guard. | Ledger "Owner rulings 2026-10-30" ACTION (6) "recorded from an admitted source and not hand-set", in part; `governance/pipeline-contract.yaml` `base-direction-from-source` "never hand-set"; `db.py` verb docstring, refusal and `--ref-id` help; test D01. |
| C9 | A rule that sets only a least or a most value still does not *state* a direction. It can ground the project's judgment. | Keeps "a source said it" distinct from "we judged it", which is what the reader is told. | `RR:79-84` "never from an inference; if none does, it stays empty" and "A rule that only sets a least or a most value does not state one"; `SK:114-119`. |
| C10 | "Every rule found" = every live value-supplying quantity figure of the parameter, any tier, less those a second reader rejected. Same side = all `>=`/`>` or all `<=`/`<`. A point, a range, an approximate figure or one with no comparator means no side. | Strictness errs toward showing nothing, which cannot mislead. | Nothing. |
| C11 | "No source says the opposite" is read, not computed: the run reads the parameter's sentences, writes the reason, and the second reader confirms. Where a group may plausibly be harmed and nothing was searched for it, the run files the gap and does not judge. | The people a direction can harm are the ones least often in the sources; absence of a sentence is not their consent. | `RR` text (step 5). |
| C12, C13 | `contested` as built satisfies "record that the groups differ and show no single value". It always names the source that says the opposite. A direction per lens (OR-21) is not owed by this answer. | No single value is honest where groups differ. | `SK:119`, `SK:486`, `skills/cross-population-conflict-mapper_SKILL.md:235`: "open owner question 7 of the 2026-11-06 round-3 adjudication" is answered as to both halves. |
| C14 | A judged direction may be replaced by a source's statement (the same or the opposite or `contested`) once no live determination of the parameter stands, and it lapses by itself when the same-side test stops holding. A sourced direction stays write-once. | A judgment made in ignorance must not outlive the evidence that corrects it. | Verb docstring "RE-STATING A DIRECTION IS REFUSED" narrowed. GAP-640 / GAP-1037 untouched. |
| C15 | "Marked as our judgment" = `direction_ref_id IS NULL`, derived; the reason is `direction_rationale`; who judged is `updated_by_session`. The answer's `value_note` says so. | The reader sees it on the answer; no second home for the fact (rule 5). | Contract text "rows written before the column carry NULL and are history". |
| C16 | The T-136 redesign is not needed for this. | Least machinery. | Nothing. |

### OD-191

| | Ruling | From the lens | Supersedes / must be corrected |
|---|---|---|---|
| C17 | A statement may be marked `verified` by `amend-extraction`, never at insert. | What a building must provide is what a disabled person relies on; it deserves the same second look as a number. | `SK:365-366`; `db.py` `_require_full_scan_for_verified` refusal; `insert_extraction` docstring. |
| C18 | The reading that covers a statement is a catalogue reading of the whole source, `text_scope='full'` and `method='full-read'`. A pre-screen does not count for a statement. | A pre-screen looks for parameter words only and says nothing about provisions. | `scripts/audit/verified_scan_integrity.py` docstring, comment and SQL; the test oracle `CLASSES`; `governance/pipeline-contract.yaml` `verified-reading`. |
| C19 | "Shown" is checked: the packet row must hold `quote` equal to the row's `claim_text` and `subject` equal to the provision term's `canonical_en`, beside the six read cells. Statements only; the figure rule is not changed. | The owner's condition is the whole warrant for the mark, so the tool holds it. | `second-reader.md` packet description (those two keys become required for a statement). GAP-968 (figures) is left open. |
| C20 | "Verified" covers figures and statements. | | Glossary **verified**; `RR:123-133` "Mark verified the figures found right"; `second-reader.md`. |

---

## Part 3. Implementation

### 3.0 Shape, order and sequencing between runs

- **No schema migration is needed for any of the three, and the tooling PR does not touch `data/guidebook.db`.**
  So the tooling PR cannot collide with a research run on the database file.
- **One tooling-only PR** (rule 10), branch `claude/answers-into-tools` from `origin/main`. It may be opened and merged
  at any time; merge it while no research run's PR is waiting on tests, so a run does not rebase its instruction file
  mid-flight. The coordinating session merges, then runs `/refresh-dashboard`.
- **Data steps come after, each through verbs on a scratch copy, as data migrations** (Part 4). Step D1 is run by the
  coordinating session immediately after the tooling merge and before the next research run starts (run step 0 of
  `RR` first: it must print nothing). D2 to D4 are done inside research runs.
- A run that started before the merge finishes under the old instructions; nothing it writes is invalidated.
- Commit format: `governance: <action> [YYYY-MM-DD HH:MM]` (rule 1). Open the PR last, unsubscribe at once (rule 9).

The exact code is **Appendix A** (a diff that applies to `origin/main` as of 2026-12-26 with `git apply`; it was run
through the three test files named below). Steps 1 to 4 describe it so that it can be re-made by hand if `main` has moved.
Apply the appendix, then add the tests (Appendix B and step 4), then the prose (step 5).

**Do not touch, in any step:** `gather_sources`, `classify`, `anchoring`, `_no_rule_repeat`'s SQL, `derivation_sha`'s
payload, `schemas/tier_derivation.py`, `own()`, the OD-99/OD-100 refusal, any migration file, `data/guidebook.db`,
`external_root_registry`, `_READ_CELLS`, `_NOT_AMENDABLE_SVE`, the figure branch of the verified gate, `add-conflict`,
the rule that a sourced direction is write-once, and `CLAUDE.md` (nothing in it becomes false).

### Step 1. OD-180 in the engine (`scripts/assess/assess_cell.py`, `scripts/dbcore.py`)

1. `RULE_VERSION = "pilot-11"`, with the comment in Appendix A. The sha payload is unchanged, so
   `scripts/tests/test_db_integrity.py` needs no edit. No live determination exists
   (`python3 -c "import sqlite3;print(sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True).execute('select count(*) from specifications where retired_at is null').fetchone())"`),
   so no stored answer goes stale.
2. New constant `UNHELD_RULE_BAND = EvidenceMarker.WEAK` and new function `rule_bands(conn, parameter_id)`, placed
   directly above `_confirmed_bands`. Behaviour: returns `{extraction_id: band}` for live figures of the parameter with
   `root_type = 'committee_assertion'` AND (`root_ref_id` names a different source OR `echo_of IS NOT NULL`), where the
   rule's band (`band(tier, evidence_type)` of the `root_ref_id` source, else `UNHELD_RULE_BAND`) has a lower `ordinal`
   than the row's own source's band. Returns `{}` when any of the three columns is absent (old fixtures).
3. `_confirmed_bands(..., bands, rule_bands=None)` returns a third value `by_row`: for each governing extraction id, the
   floor-mean of its confirming studies' bands if it has a `confirms` edge, else `rule_bands.get(id, bands[ref])`. The
   per-source band is the floor-mean of its rows' `by_row`. The early return when `extraction_relations` is absent is
   replaced so that `by_row` is still computed.
4. In `determine`: call `rule_bands`, pass it in, and compute the shown value's marks from the stating rows:
   `own(by_ref[g], floor_mean([row_band[e] for e in stating_ids if _ref_of[e] == g]))`. Add report key
   `"rule_graded"`: the sorted governing extraction ids found in `rule_bands`. Add `"rule_graded"` to the report key list
   printed by `main()` (the tuple near `"pending_for_direction"`).
5. OD-92 in part, same block: `circles = all(m is not None and m is not EvidenceMarker.WARNING for m in marks.values())`;
   the OD-92 refusal fires only when `not circles`; the mark is `max(marks.values(), key=lambda m: m.ordinal)` when
   `circles`, else as before.
6. `_no_rule_repeat` docstring: replace the sentence ending "weighed at that source's tier" with: "A source that puts the
   norm's figure forward as its own demand keeps it as a `claim`; it supplies the value and carries the rule's mark
   (`rule_bands`, OD-180)."
7. `dbcore.ENGINE_EXTRACTION_COLUMNS`: append `"root_ref_id"` (the engine now reads it; `amend-extraction` then refuses
   to change it under a live determination, as for `root_type`).

Tests (in `scripts/tests/test_assess_cell_pilot.py`, a new function `od180_cases()` called from `main()` beside
`batch_e_cases()`; code in Appendix B, cases OD180-00 to OD180-08):

| Case | Before the change | After |
|---|---|---|
| OD180-01 held rule: T2 claim rooted in a T6 source shows ○; value 1500 and `stated` unchanged; `rule_graded` non-empty | FAIL (●) | PASS |
| OD180-02 rule named in `echo_of`, not held: ○ | FAIL (●) | PASS |
| OD180-07 T3 clinical figure rooted in a T5 standard: ○ | FAIL (◐) | PASS |
| OD180-00, -03, -04, -05, -06, -08 controls (own figure; study origin; committee figure naming no work; confirmed by a study; never raised; only the stating row counts) | PASS | PASS |
| T117-08 (existing): a VERIFIED T4 and a VERIFIED T6 state the shown value | expects refusal naming OD-92 | **rewrite**: expects `state == "stated"` and `marker == PARTIAL`, label "…=> the strongest mark (OD-92, owner 2026-12-06)". Keep T117-07 and the THIN case at ~1048 as they are: both must still refuse. |

Check: `python3 scripts/tests/test_assess_cell_pilot.py` (prototype result: PASS, 1 SKIPPED-NO-FIXTURE T019-14 which is
skipped on `main` too).

### Step 2. OD-187 (`scripts/dbcore.py`, `scripts/db.py`, `scripts/assess/assess_cell.py`)

1. `dbcore.limit_side(conn, parameter_id)`, placed above `comparator_refusal` (it uses `VALUE_SUPPLYING_ROLES` and
   `QUANTITY_CLAIM_TYPES`, both already there). Returns `"higher_is_better"` when every live, not-`contradicted`,
   value-supplying quantity row of a non-superseded source has comparator `>=` or `>`; `"lower_is_better"` when every one
   has `<=` or `<`; else `None` (including no rows).
2. `db.set_parameter_direction(..., ref_id=None, our_judgment=False, ...)`:
   - exactly one of `ref_id` / `our_judgment`, else refuse (text contains "exactly one of --ref-id and --our-judgment");
   - `our_judgment` with `contested`: refuse;
   - the two source checks run only when `ref_id` is given;
   - an existing direction is replaced only when it has no `direction_ref_id`, the call gives `ref_id`, and no live
     `specifications` row exists for the parameter; otherwise the existing refusal (extended as in Appendix A);
   - `our_judgment` requires `dbcore.limit_side(conn, parameter_id) == direction`, else refuse naming the comparators held;
   - the SELECT that loads the row also reads `p.direction_ref_id`;
   - docstring as in Appendix A.
   CLI: `--ref-id` loses `required=True`; new `--our-judgment` (`store_true`); the dispatch passes `our_judgment`.
3. Engine, in `determine` after the direction is read: if the direction is higher/lower, `direction_ref_id` is NULL and
   `base_parameters` has that column, then it is ours; if `dbcore.limit_side` does not equal it, set `_direction = None`
   and remember `direction_lapsed`. When a value is shown under a judged direction, append to `value_note`: "the direction
   (…) is the project's own judgment: no source held states which way is better, and every figure held sets the limit on
   that side (owner 2026-12-26, OD-187)". Report keys `direction_is_our_judgment`, `direction_lapsed`; add both to the
   key list in `main()`.
4. `gap_account`: the two remedy texts name `--our-judgment` beside `--ref-id`, and a lapsed judgment is named in the
   cause (Appendix A). Existing test F01 still passes (`"set-parameter-direction" in remedy`).

Tests:

- `test_assess_cell_pilot.py`, in `od180_cases()` or a sibling `od187_cases()` (Appendix B, OD187-01 to -03): all three
  FAIL before (no such report keys), PASS after.
- `scripts/tests/test_run_pipeline_refusals.py`, section A6. Replace D01 and add D04 to D08. `P_FULL` already has a
  direction after D03, so the new cases use their own parameter, built by hand in a `scratch()` copy so they cannot
  switch themselves off:

  ```python
  r = refusal(db.set_parameter_direction, parameter_id=P_FULL, direction="higher_is_better",
              rationale="no admitted source read", session=S, dry_run=True)
  record("D01", "set-parameter-direction refuses with neither --ref-id nor --our-judgment", r and "exactly one" in r, r)
  # ... D02, D03 unchanged ...
  with scratch() as c:
      # HAND: a parameter with no direction whose live value rows all set a least value.
      pj = c.execute("SELECT x.parameter_id FROM source_value_extractions x JOIN base_parameters p USING (parameter_id) "
                     "WHERE x.retired_at IS NULL AND p.status='active' AND x.figure_role IN ('claim','derived') "
                     "AND x.claim_type IN ('numerical','range') ORDER BY x.parameter_id LIMIT 1").fetchone()
      if pj is None:
          for t in ("D04", "D05", "D06", "D07", "D08"):
              skip(t, "no active parameter holds a live value-supplying figure")
      else:
          pj = pj[0]
          rj = c.execute("SELECT ref_id FROM source_value_extractions WHERE parameter_id=? AND retired_at IS NULL LIMIT 1", (pj,)).fetchone()[0]
          hand("UPDATE base_parameters SET accessibility_direction=NULL, direction_rationale=NULL, direction_ref_id=NULL WHERE parameter_id=?", pj)
          hand("UPDATE source_value_extractions SET comparator='>=' WHERE parameter_id=? AND figure_role IN ('claim','derived') "
               "AND claim_type IN ('numerical','range')", pj)
          hand("UPDATE specifications SET retired_at='2026-01-01 00:00' WHERE parameter_id=? AND retired_at IS NULL", pj)
          J = dict(parameter_id=pj, rationale="every figure held sets a least value; no source read says less is better", session=S)
          r = refusal(db.set_parameter_direction, direction="lower_is_better", our_judgment=True, dry_run=True, **J)
          record("D04", "--our-judgment is refused for the side the figures do not set", r and "OD-187" in r and "other side" in r, r)
          r = refusal(db.set_parameter_direction, direction="contested", our_judgment=True, dry_run=True, **J)
          record("D05", "--our-judgment is refused for contested", r and "names that source" in r, r)
          res, err = ok(db.set_parameter_direction, direction="higher_is_better", our_judgment=True, dry_run=False, **J)
          got = c.execute("SELECT accessibility_direction, direction_ref_id FROM base_parameters WHERE parameter_id=?", (pj,)).fetchone()
          record("D06", "--our-judgment is accepted where every figure sets the limit on that side; no source is stored",
                 res is not None and tuple(got) == ("higher_is_better", None), err or tuple(got))
          r = refusal(db.set_parameter_direction, direction="higher_is_better", our_judgment=True, dry_run=True, **J)
          record("D07", "a second judgment over a judgment is refused", r and "already carries" in r, r)
          res, err = ok(db.set_parameter_direction, direction="contested", ref_id=rj, dry_run=False, **J)
          got = c.execute("SELECT accessibility_direction, direction_ref_id FROM base_parameters WHERE parameter_id=?", (pj,)).fetchone()
          r = refusal(db.set_parameter_direction, direction="higher_is_better", ref_id=rj, dry_run=True, **J)
          record("D08", "a source's statement replaces the project's judgment, and is then write-once",
                 res is not None and tuple(got) == ("contested", rj) and r and "already carries" in r, err or tuple(got))
  ```

  (`c` is the scratch connection; `hand` writes through its own connection, so read after it with a fresh query as the
  file's other scratch cases do. If `c` holds a read snapshot, use `q()`/`scalar()` in its place.)
  Before: D01's new assertion FAILS (text says "--ref-id is required"); D04 to D08 raise `TypeError` on `our_judgment`,
  which `refusal`/`ok` report as a defect. After: all pass. One more hand case, **D09**: in the same scratch, one row set
  to `comparator='='`, then `our_judgment` for `higher_is_better` on a parameter with no direction is refused with "do
  not all set it on one side".
- `scripts/tests/test_db_amend_writers.py` case T078-11 calls the verb with `ref_id`; it needs no change. Run the file.

Check: `python3 scripts/tests/test_run_pipeline_refusals.py` (prototype with Appendix A: PASS all cases);
`python3 scripts/tests/test_db_amend_writers.py` (**not verified in the prototype**: it needs a git checkout).

### Step 3. OD-191 (`scripts/db.py`, `scripts/audit/verified_scan_integrity.py`)

1. `_require_full_scan_for_verified`: delete the `parameter_id is None` refusal. Refuse when the covering scan is
   missing, is not `text_scope='full'`, or (for a provision row) is not `method='full-read'`. Docstring and message as in
   Appendix A.
2. `_read_as_right(reason, row, shown=None)`: compares `{six read cells} ∪ shown` against the packet row. In
   `amend_extraction`, for a row with `provision_term_id`, `shown = {"quote": row["claim_text"], "subject": <terms.canonical_en of the term>}`;
   for a figure `shown = None` (behaviour unchanged). The refusal text names the two keys for a statement.
3. `insert_extraction` docstring bullet: as in Appendix A. The insert-time refusal of `verified` stays.
4. `verified_scan_integrity.py`: the VERIFIED-WITHOUT-FULL-READING clause becomes
   `x.extraction_status = 'verified' AND NOT <cover with: s.text_scope = 'full' AND (x.parameter_id IS NOT NULL OR s.method = 'full-read')>`;
   docstring and comment as in Appendix A.

Tests, `scripts/tests/test_run_pipeline_refusals.py`:

- The oracle near `CLASSES`: change the comment's last sentence to "A provision row is covered by a catalogue reading of
  its source; `verified`, it needs that reading at full scope and read, not pre-screened (OD-191)." and the first class to
  `"x.extraction_status='verified' AND NOT " + COVER.format(full=" AND s.text_scope='full' AND (x.parameter_id IS NOT NULL OR s.method='full-read')")`.
- New cases after V06c, in a `scratch()` copy, with `dbcore.REPO_ROOT` pointed at a temp dir exactly as V06 does:

  | Case | Build (HAND) | Expect |
  |---|---|---|
  | V07 | pick a live `preliminary` row with `provision_term_id`; if none, `skip` all V07 cases. HAND: set every catalogue scan of its source to `text_scope='full', method='full-read'`. Write the report `{"packet": "scratchpad/packet.json", "rows": [{"id": row, "ok": true}]}` and a packet row with id, the six cells, `quote` = `claim_text`, `subject` = term `canonical_en`. `amend_extraction(row, "extraction_status", "verified", "Second reader: scratchpad/read.json.", dry_run=True)` | accepted. **Before: refused ("record-scan records a reading against parameters only").** |
  | V07b | same packet without `quote` | refused, text contains "lacks quote" |
  | V07c | same packet with `subject` = another term's name | refused, text contains "subject was" |
  | V07d | HAND: the source's catalogue scans set to `method='pre-screen'`; full packet | refused, text contains "full-read" and "OD-191" |
  | V07e | run V07 with `dry_run=False`, then `integrity(<scratch path>)` | the row's source is not listed under VERIFIED-WITHOUT-FULL-READING. Then HAND the scans to `pre-screen` and run `integrity` again: it is listed. **Before: listed in both.** |

  The existing oracle comparison (`rc, ex, got = integrity(DB)` and the cases after it) must still agree with the script.
- `python3 scripts/audit/verified_scan_integrity.py`: VERIFIED-WITHOUT-FULL-READING stays at its present count on today's
  rows (0 in the prototype).

### Step 4. Dashboard (`scripts/generate/coverage_dashboard_build.py`)

Reads: `base_parameters`. Without it the owner cannot see how many directions are the project's own.

- Add one tuple to `MEASURES` directly after "Parameters whose accommodating direction comes from a source":

  ```python
  ("base", DONE, "Parameters whose accommodating direction is the project's own judgment", "base_parameters",
   PARAMETERS + " AND accessibility_direction IS NOT NULL AND direction_ref_id IS NULL", PARAMETERS,
   "No source says which way is better; every figure held sets the limit on the same side and no source says the opposite. The reason is written with each.", False),
  ```
  (Match the last element to what the neighbouring informational measures use; `False` is "no target".)
- Line ~156, meaning text of "Extractions verified": replace "The mark does not show who made the check." with "Figures
  and statements about provisions, each marked after a second reader found it right."
- Regenerate after merge with `/refresh-dashboard`; do not hand-edit `coverage_dashboard.html`.

### Step 5. Instruction and governance text (prose callers, rule 4)

Each replacement is exact; the old text is quoted enough to find it.

1. **`governance/tier-system.md` §5**, the bullet "**Sources that differ:** …(OD-59)." Replace with:
   > - **Sources that differ:** the value shown carries the mark of the figures that state it, with `⚠` only where that value's own basis is grey, unverified or thin (OD-59). Where several verified sources, none grey or thin, state it at different marks, it takes the strongest (OD-92).
   > - **A figure taken from a rule:** a figure a source takes from a rule or standard carries the rule's mark where that is weaker than its source's, unless a study is recorded as confirming the figure; a rule that is named and not held here counts as `○` until it is admitted. The value and the state are not changed by this (owner 2026-12-26, OD-180).
2. **`SK:403-411`**, last sentence "The engine weighs it at the source's own tier; whether it should is an open owner
   question (OD-180)." → "Give it `--root-type committee_assertion`: the engine then shows the figure at the norm's mark
   where that is weaker than the source's, unless a study is recorded as confirming it (`relate-extraction … confirms`);
   a norm not held here counts as the lowest mark until it is admitted (owner 2026-12-26, OD-180)."
3. **`SK:114-119`**, from "`set-parameter-direction --ref-id` records" to "round-3 adjudication." → 
   > - `set-parameter-direction --ref-id` records which way is better **from an admitted source** that holds an extraction for the parameter (ledger 2026-10-30, ACTION 6; stored in `base_parameters.direction_ref_id`). Where no source states it, `--our-judgment` records the project's own (owner 2026-12-26, OD-187): accepted only where every figure held for the parameter sets the limit on the same side, never for `contested`, with the reason in `--rationale`. A direction that names no source is the project's judgment (derive: `SELECT parameter_id FROM base_parameters WHERE accessibility_direction IS NOT NULL AND direction_ref_id IS NULL`); it gives way to a source's statement, and the engine stops using it when a figure sets the limit on the other side. `contested` always names the source that says the opposite. Without a direction stage 6 cannot select a value and says so in its gap.
4. **`SK:484-486`**, from "A parameter whose direction stands with no source" to "round-3 adjudication." → "A parameter
   whose direction names no source is read by that direction as the project's own judgment while every figure held sets
   the limit on that side; the report says so (`direction_is_our_judgment`, and `direction_lapsed` when it no longer
   holds) and the value's note carries it (OD-187)."
5. **`SK:365-366`**, "Its source needs a catalogue reading, and the row is not marked `verified` until a reading's
   coverage of a provision can be recorded." → "Its source needs a catalogue reading. It is written preliminary and marked
   `verified` as a figure is, once a second reader has been shown its words and the provision it is filed under and found
   it right; the source's catalogue reading must be full and read, not pre-screened (owner 2026-12-26, OD-191)."
6. **`skills/cross-population-conflict-mapper_SKILL.md:235`**: replace from "but the writer requires" to the end of the
   sentence with "naming with `--ref-id` the admitted source that says the opposite for some group, and both groups and
   both sources in `--rationale` (owner 2026-12-26, OD-187)".
7. **`RR:79-84`** → 
   > - A parameter's direction is set from a source that states it (`set-parameter-direction --ref-id`). Before the critic, go through the sentences this run recorded for each parameter that has none: one saying that wider, lower, gentler or lighter is better for disabled people states it. A rule that only sets a least or a most value does not state one. Where no source states it, the project may say it (`--our-judgment`; owner 2026-12-26, OD-187), only where every figure held sets the limit on the same side (the verb checks this) and no source says the opposite: read the parameter's recorded sentences for one, write the reason in `--rationale`, and have the second reader confirm it first. Where a group may plausibly be served by the other side and no search was made for it, file the gap and leave the direction empty. If a source says the opposite for some group, record `contested` with `--ref-id`, with both groups and both sources in the reason, and file the pair with `add-conflict`. A direction a source states cannot be changed once set: use `--dry-run`. One that is the project's judgment gives way to a source's statement. A stored reason that begins "No direction is set" was true on its date only.
8. **`RR:123-133`**: "Figures are written preliminary and every one is read" → "Figures and statements about provisions
   are written preliminary and every one is read"; "Mark verified the figures found right" → "Mark verified the figures and
   statements found right"; after "(`amend-extraction` compares the packet with the row as it stands)" add ". For a
   statement the packet row also holds `quote` (the row's `claim_text`) and `subject` (the provision's name), and the verb
   compares both".
9. **`.claude/agents/second-reader.md`**:
   - In the packet description (around line 52), add: "A statement about a provision carries no number: its packet row
     holds, beside the id and the six cells, `quote` (the statement's words as stored) and `subject` (the name of the
     provision it is filed under), with the provision's definition. Find it right only if the source says those words at
     that place and they are about that provision."
   - Check 5, "Do not fault `root_type` or `root_ref_id`" → "Do not fault `root_type` or `root_ref_id`, with one
     exception: where the row's `echo_of` or `root_ref_id` names a standard, code or rule and `root_type` is not
     `committee_assertion`, or `root_type` is `committee_assertion` and the work named is a study, fault it under the
     field `root_type` and say what the source shows the work to be. The mark a reader sees depends on it (OD-180)."
     Add `root_type` to the list of fault fields that file gives.
   - Wherever the file says the reader checks "figures", it now reads "figures and statements" (two or three places;
     keep every other sentence).
10. **`governance/pipeline-contract.yaml`**:
    - `base-direction-from-source` criterion → "A parameter's accessibility direction is recorded from an admitted source
      that holds an extraction for the parameter (base_parameters.direction_ref_id, migration 122), or is the project's
      own judgment where no source states it, every figure held sets the limit on the same side and no source says the
      opposite (owner 2026-12-26, OD-187). The empty direction_ref_id is what marks a judgment (derive: SELECT
      parameter_id FROM base_parameters WHERE accessibility_direction IS NOT NULL AND direction_ref_id IS NULL). Held by
      the writer (db.py set-parameter-direction refuses a direction with neither, a source with no row for the parameter,
      and a judgment the figures do not bear, dbcore.limit_side) and re-asked by the determination engine on every run."
      Add to `references:` `"Owner rulings 2026-12-26" OD-187`. `check: null` stays.
    - `verified-reading` criterion: after "(catalogue mode at a catalogue_version >= the parameter, or targeted at it)"
      add "; a verified statement about a provision rests on a FULL-scope catalogue reading by method full-read, and was
      marked from a second reader's packet that showed its words and its provision (owner 2026-12-26, OD-191)". Add the
      reference.
    - Then `python3 scripts/run_checks.py --selftest` (the contract is read by checks).
11. **`governance/glossary.md`**:
    - **verified**, Means: "the figure was checked" → "the figure, or the statement about a provision, was checked"; add
      to Authority: `"Owner rulings 2026-12-26" OD-191`.
    - **root**, Means: append "A figure whose `root_type` is `committee_assertion` and which names another work
      (`root_ref_id` or `echo_of`) is taken from a rule and shows the rule's mark (OD-180, `governance/tier-system.md` §5)."
    - **accessibility direction** has no entry of its own: add nothing.
12. **`governance/owner-rulings-guide.md`** §2b: add three rows (OD-180, OD-187, OD-191), each "ANSWERED 2026-12-26; built"
    with the ruling in the owner's words from the ledger and the tool that holds it (`rule_bands`; `--our-judgment`,
    `dbcore.limit_side`; `amend-extraction` on a provision row). In the two OD-92 rows change "Not yet built; until it is,
    the engine refuses the cell and names OD-92" to "Built where every stating source is verified and none is grey or
    thin; otherwise the engine still refuses the cell and names OD-92."
13. **`governance/evidence-architecture.md:122`**: no change (it speaks of the direction being recorded, not by whom).
14. **Ledger** (`references/project-standards.md`, append only): one entry "Recording 2026-12-26: OD-180, OD-187 and
    OD-191 built", in the file's own entry shape (DECISION / CONDITION / ACTION / DATE), stating the readings adopted in
    Part 2 as the recorder's readings, and these trailer lines in the grammar
    `scripts/audit/supersession_backpointer_audit.py` reads (each quote must occur exactly once in its file; shorten a
    quote if it does not, and add the matching "SUPERSEDED … BY" marker line in the paragraph after the target, as the
    audit's docstring says):
    - `SUPERSEDES: governance/pipeline-contract.yaml :: "never hand-set"` — only if the old words are kept beside the new;
      since step 10 rewrites the sentence in place, record this supersession in the entry's prose instead and add no
      trailer for it.
    - Prose in the entry: OD-187 supersedes "Owner rulings 2026-10-30" ACTION (6) as to "not hand-set"; OD-191 supersedes
      the `verified` refusal for provision rows (2026-12-09 build); OD-180 supersedes the default (a) runs followed.
    Touching the ledger needs no attestation; if a `decisions/` or `sessions/` file is added, it does (rule 2). Add none.
15. **Sweep after editing** (prose callers are not checked by any gate):
    ```
    git grep -n -i "never hand-set\|round-3 adjudication\|coverage of a provision\|covering a provision\|source's own tier\|marker of its own source\|OD-180)" -- . ':(exclude)transcripts' ':(exclude)scratchpad' ':(exclude)sessions' ':(exclude)_archived' ':(exclude)audits' ':(exclude)versions' ':(exclude)workplan' ':(exclude)references/project-standards.md' ':(exclude)scripts/migrations'
    ```
    Expected to remain: `SK:58` and `scripts/db.py` (owner question **5** of the round-3 adjudication, a different
    question), `decisions/DR-2026-05-29…` ("not hand-set" about tiers), and the two attestation files. Anything else is
    a missed caller.

### Step 6. Gate, once, when the diff is ready

```
bash .claude/hooks/ensure-deps.sh
python3 scripts/run_checks.py --selftest
python3 scripts/tests/test_assess_cell_pilot.py
python3 scripts/tests/test_run_pipeline_refusals.py
python3 scripts/tests/test_db_amend_writers.py
python3 scripts/audit/derived_not_curated_audit.py
scripts/preflight.sh
git diff --shortstat origin/main -- scripts schemas .github skills ':!scripts/migrations'
sha256sum data/guidebook.db        # must equal origin/main's: the tooling PR does not move it
```

PR text (section 8 of `CLAUDE.md`): what the added code reads (`source_value_extractions` origin cells and comparators,
`base_parameters.direction_ref_id`, the second reader's packet), what wrong thing reaches the guidebook without it (a
rule's number shown at a research mark; cells with no value where the direction is plain; statements that can never be
verified), and what it replaces (the provision refusal; the OD-92 refusal for all-circle cases).

---

## Part 4. Data steps (after the tooling PR is on `main`)

All through verbs on a scratch copy, emitted as data migrations (`CLAUDE.md` section 4). One branch at a time: each
starts only when `RR` step 0 prints nothing.

**D1. Ramp gradient's direction restated from its source** (coordinating session, at once after the merge).
Parameter 3 carries `lower_is_better` with no source; one figure of it is a point (`=`, extraction 5079), so the engine
no longer uses it as a judgment. Its stored reason quotes REF-00996, REF-00987 and REF-00994. Read REF-00996's sentence
(extraction 457) and REF-00987's advisory to 405.2 in the held text; have a second reader confirm the sentence; then

```
python3 scripts/db.py set-parameter-direction --parameter-id 3 --direction lower_is_better --ref-id <the source whose held sentence states it> --rationale "<the sentence, its place, and the English>" --session <session>
```

Check: `python3 scripts/assess/assess_cell.py` for parameter 3 / MOB gives a value again. If the held texts do not state
it, leave it and file the gap; do not judge it (the point figure forbids a judgment).
Parameter 12 (ramp run length) needs no step: it passes the test and stands as the project's judgment.

**D2. Origin repair, by reading** (research and reading runs, a few sources per run).
Rows whose `echo_of` names a standard, code or rule while `root_type` is `untraced` or `measurement_primary`:

```
python3 -c "import sqlite3;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);[print(r) for r in c.execute(\"select x.extraction_id,x.ref_id,x.figure_role,x.root_type,x.echo_of from source_value_extractions x where x.retired_at is null and x.parameter_id is not null and x.echo_of is not null and x.root_type<>'committee_assertion' order by x.ref_id\")]"
```

For each, decide from the source whether the named work is a rule or a study (a judgment; many name studies and stay as
they are). For a rule: `amend-extraction --field root_type --value committee_assertion --reason "<what the source shows>"`,
and `--field root_ref_id` where the rule is held. The second reader's new check 5 covers these. Upper bound measured:
73 rows; with all of them changed, 52 of 951 cells change their mark and none its value.

**D3. Statements already read twice** (first research run after the merge, or the coordinating session).
Run 17's second readings name packets that already carry `quote` and `subject`. For each row id answered `ok: true` in
`scratchpad/session_2026-12-26-research-run-17-low-vision-and-failures/**/*.json` reports that name a packet, and whose
row is a live preliminary statement:

```
python3 scripts/db.py amend-extraction --extraction-id <id> --field extraction_status --value verified --reason "Second reader found it right: <report path>" --session <session>
```

Prototype result: 216 accepted, 1 refused (its `setting` was corrected after the reading; it is read again). Other
statements are read by the `second-reader` in the runs that touch their sources; no backlog run is ordered here.

**D4. Directions by the project's judgment** (research runs, under `RR` as amended; at most a few per run).
Candidates: `python3 -c "import sqlite3,sys;sys.path.insert(0,'scripts');import dbcore;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);[print(p,dbcore.limit_side(c,p)) for (p,) in c.execute(\"select parameter_id from base_parameters where status='active' and accessibility_direction is null\") if dbcore.limit_side(c,p)]"`.
The list is where to look, not what to write: each needs its written reason, the read for an opposite sentence, and the
second reader's confirmation.

After each data PR merges: `/refresh-dashboard`.

---

## Part 5. Risks, and what was not verified

**Verified by running** (scratch copy; canonical database sha unchanged before and after):

- Appendix A applies to the tree (`git apply --check`), and with it `test_assess_cell_pilot.py` passes except T117-08
  (which step 1 rewrites), `test_run_pipeline_refusals.py` passes, Appendix B's cases fail before where the table says
  and all pass after, the verb accepts and refuses as listed in step 2, and 216 statements are marked from run 17's
  reports.
- The effect on today's rows, with the commands in Appendix C: tooling alone changes 21 of 951 cells: 14 marks only
  (9 ◐→○ provisional, 3 ●→◐ stated, 2 ●→○ stated) and the 7 ramp-gradient cells that wait on D1. No other value or
  state moves, and no cell is refused.
- The "44 of 605" simulation: its logged command (repair session `commands.jsonl`, 2026-12-24T16:22Z) set
  `figure_role='finding', echo_of='x', root_type='committee_assertion'` on every figure with an `echo_of` or a foreign
  `root_ref_id` in a tier ≤ 3 source. That removes the figures' values and directions, includes figures taken from
  studies, and has no "unless a study confirms". Re-run on today's rows it changes 49 of 951 cells, 34 of them in state
  and 27 in value. It did not simulate option (b) as worded.

**Not verified:**

- `scripts/tests/test_db_amend_writers.py` could not run in the prototype tree (it needs git-tracked files). Run it.
- The new cases for `test_run_pipeline_refusals.py` (D04 to D09, V07 to V07e) are specified, not run. The behaviour they
  pin was exercised by hand through the CLI on a scratch copy.
- The dashboard build was not run with the new measure.
- No row was re-read against its source. D1's claim that REF-00996 or REF-00987 states the ramp direction rests on the
  stored reason, not on my reading of the documents.
- `audits/` and most of `sessions/` were not read; the ledger and the rulings guide were.
- Whether `supersession_backpointer_audit` accepts the ledger entry as drafted: step 5.14 avoids trailers for sentences
  rewritten in place; run the check.

**Risks:**

- **A rule named but not held shows ○ even if the rule is a tier 4 instrument (◐).** Under-claims until the rule is
  admitted. Chosen deliberately; reading runs (OD-188) reduce it.
- **Origin cells decide a visible mark.** A wrong `root_type` now shows a wrong circle. The second reader's widened
  check 5 is the guard; the critic's brief should sample these cells.
- **"No source says the opposite" is a judgment.** The tool holds only the same-side half. A wrong judged direction
  shows the least accommodating value as best. Guards: written reason, second reader, the instruction not to judge where
  a group may be harmed and was not searched for, the lapse rule, and replacement by a source. Of the 37 candidates
  several should not be judged (for example parameters 100, 106, 110).
- **The lapse rule can remove a shown value** when a new figure arrives with `=`. That is intended; the gap text names
  the cause and the remedy.
- **Statements only get the `quote`/`subject` check.** A figure's packet is still not checked for its words (GAP-968).
- **OD-92 is built only for all-circle cases.** Mixed cases with ⚠ or unverified sources still refuse, as before.
- **Per-lens direction** (one group better served by more, another by less, each shown its own value) is not built;
  `contested` shows no value for everyone. Not owed by these answers (OR-21 stands open as before).

---

## Appendix B. Engine test cases (add to `scripts/tests/test_assess_cell_pilot.py`)

Add as `def od180_od187_cases():` and call it from `main()` after `batch_e_cases()`. `synth_db`, `determine`, `expect`,
`FULL`, `PARTIAL`, `WEAK` are the file's own. Run as written in the prototype (through a wrapper that imported the test
module); inside the file drop nothing but the wrapper.

```python
def od180_od187_cases():
    """Owner 2026-12-26. OD-180: a figure taken from a rule carries the rule's mark where weaker, unless a study confirms
    it; value and state do not move. OD-187: a direction that names no source is the project's judgment and holds only
    while every figure sets the limit on its side. OD180-01, -02, -07 and OD187-01 to -03 go red without the change."""
    T2 = {"tier": 2, "evidence_type": "co2", "ref_id": "REF-ORG", "claimed_value": "1500", "claimed_unit": "mm", "comparator": ">="}
    T6 = {"tier": 6, "evidence_type": "code", "ref_id": "REF-RULE", "jurisdiction": "GB", "claimed_value": "1200",
          "claimed_unit": "mm", "comparator": ">="}
    T1 = {"tier": 1, "evidence_type": "clinical", "ref_id": "REF-STUDY", "figure_role": "finding",
          "claim_type": "qualitative", "claimed_value": "wider was easier"}

    def cell(sources, root_type="committee_assertion", root_ref="REF-RULE", echo=None, confirm=False,
             where="ref_id='REF-ORG'"):
        c = synth_db(sources, direction="higher_is_better")
        c.executescript("ALTER TABLE source_value_extractions ADD COLUMN echo_of TEXT; "
                        "ALTER TABLE source_value_extractions ADD COLUMN root_type TEXT; "
                        "ALTER TABLE source_value_extractions ADD COLUMN root_ref_id TEXT; "
                        "CREATE TABLE extraction_relations (relation_id INTEGER PRIMARY KEY AUTOINCREMENT, "
                        "from_extraction_id INT, relation TEXT, to_extraction_id INT, to_label TEXT)")
        c.execute("UPDATE source_value_extractions SET root_ref_id = ref_id")
        c.execute(f"UPDATE source_value_extractions SET echo_of=?, root_type=?, root_ref_id=? WHERE {where}",
                  (echo, root_type, root_ref))
        if confirm:
            c.execute("INSERT INTO extraction_relations (from_extraction_id, relation, to_extraction_id) SELECT "
                      "(SELECT extraction_id FROM source_value_extractions WHERE ref_id='REF-STUDY'), 'confirms', "
                      f"extraction_id FROM source_value_extractions WHERE {where}")
        return determine(c, 1, {"identity_code": "MOB"}, "syn-slug", "od180")

    d = cell([T2, T6], root_type="measurement_primary", root_ref="REF-ORG")
    expect("OD180-00 fixture: an organisation's own figure is stated at 1500 mm with the full mark",
           (d["state"], d["marker"], d["value_min"]) == ("stated", FULL, 1500.0), str((d["state"], d["marker"], d["value_min"])))
    d = cell([T2, T6])
    expect("OD180-01: a figure taken from a rule that is held carries the rule's mark; the value and the state do not move",
           (d["state"], d["marker"], d["value_min"]) == ("stated", WEAK, 1500.0) and d.get("rule_graded"),
           str((d["state"], d["marker"], d["value_min"], d.get("rule_graded"))))
    d = cell([T2, T6], root_ref=None, echo="Approved Document M")
    expect("OD180-02: a figure taken from a rule that is named and not held carries the lowest rule mark",
           (d["state"], d["marker"], d["value_min"]) == ("stated", WEAK, 1500.0), str((d["state"], d["marker"])))
    d = cell([T2, T6], root_type="untraced", root_ref=None, echo="Steinfeld 2010")
    expect("OD180-03: a figure reported from a study keeps its source's mark",
           d["marker"] == FULL and not d.get("rule_graded"), str(d["marker"]))
    d = cell([T2, T6], root_ref="REF-ORG")
    expect("OD180-04: a committee's own figure that names no other work keeps its source's mark", d["marker"] == FULL, str(d["marker"]))
    d = cell([T2, T6, T1], confirm=True)
    expect("OD180-05: a study that confirms the figure gives it the study's mark",
           (d["marker"], d["value_min"]) == (FULL, 1500.0), str(d["marker"]))
    d = cell([dict(T2, figure_role="finding", claim_type="qualitative", claimed_value="wider is easier"), T6],
             where="ref_id='REF-RULE'", root_ref="REF-ORG")
    expect("OD180-06 control: the rule's grade never raises a mark: a rule that names a stronger work keeps its own",
           d["marker"] != FULL and d["value_min"] == 1200.0 and not d.get("rule_graded"),
           str((d["marker"], d["value_min"], d.get("rule_graded"))))
    d = cell([dict(T2, tier=3, evidence_type="clinical"), dict(T6, tier=5, evidence_type="standard")])
    expect("OD180-07: a partial-mark source's figure taken from a weak-mark rule shows the weak mark", d["marker"] == WEAK, str(d["marker"]))
    c = synth_db([dict(T2, extractions=2), T6], direction="higher_is_better")
    c.executescript("ALTER TABLE source_value_extractions ADD COLUMN echo_of TEXT; "
                    "ALTER TABLE source_value_extractions ADD COLUMN root_type TEXT; "
                    "ALTER TABLE source_value_extractions ADD COLUMN root_ref_id TEXT;")
    c.execute("UPDATE source_value_extractions SET root_ref_id = ref_id")
    lo = c.execute("SELECT MIN(extraction_id) FROM source_value_extractions WHERE ref_id='REF-ORG'").fetchone()[0]
    c.execute("UPDATE source_value_extractions SET claimed_value='1300', root_type='committee_assertion', "
              "root_ref_id='REF-RULE' WHERE extraction_id=?", (lo,))
    d = determine(c, 1, {"identity_code": "MOB"}, "syn-slug", "od180")
    expect("OD180-08: the mark is the stating figure's: a source's other, rule-taken figure does not lower the mark of the one shown",
           (d["marker"], d["value_min"]) == (FULL, 1500.0), str((d["marker"], d["value_min"])))

    def judged(direction, figures, ref=None):
        c = synth_db([dict(T6, ref_id=f"REF-R{i}", jurisdiction=j, comparator=cmp, claimed_value=v)
                      for i, (j, cmp, v) in enumerate(figures)], direction=direction)
        c.executescript("ALTER TABLE base_parameters ADD COLUMN direction_ref_id TEXT; "
                        "ALTER TABLE source_value_extractions ADD COLUMN retired_at TEXT; "
                        "ALTER TABLE source_value_extractions ADD COLUMN extraction_status TEXT DEFAULT 'preliminary';")
        c.execute("UPDATE base_parameters SET direction_ref_id=?", (ref,))
        return determine(c, 1, {"identity_code": "MOB"}, "syn-slug", "od187")
    d = judged("higher_is_better", [("GB", ">=", "1200"), ("US", ">=", "915")])
    expect("OD187-01: a direction that names no source holds while every figure sets the limit on its side, and the answer says it is ours",
           d["state"] == "stated" and d["value_min"] == 1200.0 and d.get("direction_is_our_judgment") is True
           and "project's own judgment" in (d.get("value_note") or ""), str((d["state"], d["value_min"], d.get("value_note"))))
    d = judged("higher_is_better", [("GB", ">=", "1200"), ("US", "=", "915")])
    expect("OD187-02: once a figure is not a limit on that side the judgment lapses: no value, pending, and the report says so",
           d["state"] == "pending" and d["value_min"] is None and d.get("direction_lapsed") == "higher_is_better",
           str((d["state"], d["value_min"], d.get("direction_lapsed"))))
    d = judged("higher_is_better", [("GB", ">=", "1200"), ("US", "=", "915")], ref="REF-R0")
    expect("OD187-03: a direction a source states is not asked the question",
           d["state"] == "stated" and d.get("direction_is_our_judgment") is False, str((d["state"], d.get("direction_is_our_judgment"))))
```

## Appendix C. Commands that recompute the effect on the rows

Save the two scripts below in a scratch folder `$S`. `cells.py` runs the engine of a given tree over every
(parameter, single lens code) cell of a database copy; `diff.py` compares two outputs.

```
cp data/guidebook.db $S/base.db
python3 $S/cells.py <tree at origin/main> $S/base.db $S/before.json
python3 $S/cells.py <tree with the change>  $S/base.db $S/after.json
python3 $S/diff.py $S/before.json $S/after.json v
```

To reproduce the earlier simulation ("44 of 605"), on a second copy run the UPDATE quoted in Part 5 and compare with the
`origin/main` tree on both copies.

`cells.py`:

```python
"""Run the engine over every (parameter, single lens code) cell of a scratch db. argv: repo db out.json"""
import sys, sqlite3, json, io, contextlib
repo, db, out = sys.argv[1:4]
sys.path[:0] = [repo, repo + '/scripts', repo + '/scripts/assess']
import assess_cell as A
A.SESSION = 'session_x'; A.STAMP = '2026-12-26 00:00'
KEEP = ('state', 'marker', 'tier_basis', 'value_min', 'value_max', 'value_unit', 'regulatory_stratum_only',
        'code_floor_only', 'rests_on_proxy_inference', 'governing_refs', 'supporting_refs', 'accessibility_direction',
        'pending_for_direction', 'value_note')
c = sqlite3.connect(f'file:{db}?mode=ro', uri=True)
res = {}
for col in ('identity_code', 'icf_code', 'needs_code'):
    for p, code in c.execute(f"select distinct x.parameter_id,k.{col} from v_live_lens_links k join source_value_extractions x "
                             f"using(extraction_id) where k.{col} is not null and x.parameter_id is not null and x.retired_at is null"):
        lens = {k: None for k in ('identity_code', 'icf_code', 'needs_code')}; lens[col] = code
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                d = A.determine(c, p, lens, None, '')
            r = {k: d.get(k) for k in KEEP}
        except Exception as e:
            r = {'refused': type(e).__name__ + ': ' + str(e)[:400]}
        res[f'{p}|{code}'] = r
json.dump(res, open(out, 'w'), default=str, ensure_ascii=False, indent=0)
print(len(res))
```

`diff.py`:

```python
import json, sys, collections
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
F = ('state', 'marker', 'value_min', 'value_max')
verbose = len(sys.argv) > 3
any_, core = [], []
c = collections.Counter(); kinds = collections.Counter()
for k in a:
    if a[k] != b.get(k):
        any_.append(k)
        x, y = a[k], b[k]
        if 'refused' in x or 'refused' in y:
            if ('refused' in x) != ('refused' in y) or x != y:
                core.append(k); kinds[('refused' in x, 'refused' in y)] += 1
            continue
        d = [f for f in F if x[f] != y[f]]
        if d:
            core.append(k)
            for f in d: c[f] += 1
            kinds[(x['state'], x['marker'], '->', y['state'], y['marker'],
                   'value' if (x['value_min'], x['value_max']) != (y['value_min'], y['value_max']) else '')] += 1
print('cells', len(a), 'differ on any kept field', len(any_), 'differ on state/marker/value or refusal', len(core))
print(dict(c))
for k, v in sorted(kinds.items(), key=lambda t: -t[1]): print(' ', v, k)
if verbose:
    for k in core:
        x, y = a[k], b[k]
        print(k, {f: (x.get(f), y.get(f)) for f in set(x) | set(y) if x.get(f) != y.get(f) and f in F + ('refused', 'tier_basis')})
```

## Appendix A. The code change, as a diff against `origin/main` of 2026-12-26

Apply with `git apply` from the repository root. If it no longer applies, re-make it from steps 1 to 3; the diff is the
authority on wording.

````diff
--- a/scripts/assess/assess_cell.py
+++ b/scripts/assess/assess_cell.py
@@ -130,7 +130,11 @@
     ConvergenceAssessment, EvidenceStateRecord, ProvisionalConfidenceFlag,
 )
 
-RULE_VERSION = "pilot-10"  # pilot-10 (GAP-872): a finding that only repeats a rule's figure supplies no direction
+RULE_VERSION = "pilot-11"  # pilot-11 (owner 2026-12-26): a figure taken from a rule carries the rule's mark where that is
+#   weaker than its source's, unless a study confirms it (OD-180, `rule_bands`); a direction that names no source is the
+#   project's own judgment and holds only while every figure sets the limit on its side (OD-187, `dbcore.limit_side`).
+#   The sha payload is as pilot-10's.
+#   pilot-10 (GAP-872): a finding that only repeats a rule's figure supplies no direction
 #   (`_no_rule_repeat`); before, a tier 2 source quoting a building rule made that rule's own figure look backed by a
 #   finding. The sha payload is unchanged.
 #   pilot-9 (T-117, OD-57, OD-59, OD-64; T-056 item 3a, OD-48): the marker is the tier-system
@@ -309,6 +313,36 @@
                 f"ORDER BY e.ref_id", params)]
 
 
+#: The grade a figure takes from a rule that is named and not held: the lowest rule tier, until the rule is admitted
+#: and the row points at it (`root_ref_id`). One home; `governance/tier-system.md` section 5 states it.
+UNHELD_RULE_BAND = EvidenceMarker.WEAK
+
+
+def rule_bands(conn, parameter_id):
+    """{extraction_id: band} for the live figures of the parameter that carry a RULE'S grade, not
+    their source's (owner 2026-12-26, OD-180: "A figure a source takes from a rule or standard carries the rule's grade
+    unless a study confirms the figure"; the confirmation is R39's `confirms` edge, `_confirmed_bands`).
+
+    A figure is taken from a rule when its row says a committee laid it down (`root_type='committee_assertion'`) and
+    names a work other than its own source: a held one (`root_ref_id`), whose grade is read from its own row, or one
+    named only in `echo_of`, which is graded `UNHELD_RULE_BAND`. The rule's grade is carried only where its circle is
+    weaker than the source's own (`band`): a mark is never raised by naming a rule, and a figure whose rule has the
+    same circle changes nothing. The source's tier is not changed. A fixture without the cells has no such figure."""
+    if not all(_has_column(conn, "source_value_extractions", c) for c in ("echo_of", "root_type", "root_ref_id")):
+        return {}
+    out = {}
+    for eid, tier, etype, r_tier, r_type in conn.execute(
+            "SELECT x.extraction_id, e.tier, e.evidence_type, g.tier, g.evidence_type "
+            "FROM source_value_extractions x JOIN evidence_sources e ON e.ref_id = x.ref_id "
+            "LEFT JOIN evidence_sources g ON g.ref_id = x.root_ref_id AND g.ref_id <> x.ref_id "
+            "WHERE x.parameter_id = ? AND x.root_type = 'committee_assertion' "
+            f"AND (g.ref_id IS NOT NULL OR x.echo_of IS NOT NULL) {_live_figure(conn, 'x')}", (parameter_id,)):
+        rule = band(r_tier, r_type) if r_tier is not None else UNHELD_RULE_BAND
+        if rule.ordinal < band(tier, etype).ordinal:
+            out[eid] = rule
+    return out
+
+
 def gather_sources(conn, parameter_id, lens):
     """The sources holding an EXTRACTION FOR THIS PARAMETER. Not the slug's sources.
 
@@ -1342,14 +1376,16 @@
     return thin
 
 
-def _confirmed_bands(conn, parameter_id, links, confirmer_anchors, lens, bands):
+def _confirmed_bands(conn, parameter_id, links, confirmer_anchors, lens, bands, rule_bands=None):
     """R39: each governing source's band under confirmation by study. One confirmed clause does
     not confirm the code (owner 2026-10-21): an unconfirmed row takes its source's own band
     (`bands`, the tier-system section 5 table; it was weak while a regulatory source could be
     nothing else), and a source takes the floor of the mean of its rows, so it reaches the
-    confirming band only when every row does. Returns (bands, confirmed): every governing source's
-    band, and the sources every governing row of which a study confirms (only those are a "confirmed
-    claim, not a regulation-only floor", OR-22 and OR-22b).
+    confirming band only when every row does. Returns (bands, confirmed, by_row): every governing source's
+    band, the sources every governing row of which a study confirms (only those are a "confirmed
+    claim, not a regulation-only floor", OR-22 and OR-22b), and every governing row's own band. A row
+    no study confirms that takes its figure from a rule (`rule_bands`, from `rule_bands`) carries the
+    rule's band, not its source's (OD-180).
 
     A row is confirmed by a `confirms` edge, whose referent is that row, from a VERIFIED
     anchoring source (`confirmer_anchors`, from `gather_confirmers`: not the direction set, which
@@ -1364,8 +1400,7 @@
     (`_lens_clause`, as in `gather_confirmers`): a finding tagged for another group confirms nothing
     here, though its source is a confirmer through a row that is."""
     rows = {l["extraction_id"]: l["ref_id"] for l in links if l["role"] == "governing"}
-    if not rows or not _table_exists(conn, "extraction_relations"):
-        return dict(bands), set()
+    rule_bands = rule_bands or {}
     confirmer_bands = {r["ref_id"]: band(r["tier"], r["evidence_type"])
                        for r in confirmer_anchors if _verified(r)}
     skim, skim_params = _publishable_clause(conn, "e")
@@ -1377,15 +1412,17 @@
             "WHERE r.relation = 'confirms' AND e.parameter_id = ? "
             "AND e.figure_role IN (%s) %s %s AND r.to_extraction_id IN (%s)"
             % (",".join("?" * len(DIRECTION_SUPPLYING_ROLES)), skim, lens_sql, ",".join("?" * len(rows))),
-            (parameter_id, *DIRECTION_SUPPLYING_ROLES, *skim_params, *lens_vals, *rows)):
+            (parameter_id, *DIRECTION_SUPPLYING_ROLES, *skim_params, *lens_vals, *rows)
+            ) if rows and _table_exists(conn, "extraction_relations") else ():
         if from_ref in confirmer_bands:
             confirmers.setdefault(to_id, {})[from_ref] = confirmer_bands[from_ref]
+    by_row = {eid: floor_mean(confirmers[eid].values()) if eid in confirmers else rule_bands.get(eid, bands[ref])
+              for eid, ref in rows.items()}
     by_source = {}
     for eid, ref in rows.items():
-        by_source.setdefault(ref, []).append(
-            floor_mean(confirmers[eid].values()) if eid in confirmers else bands[ref])
+        by_source.setdefault(ref, []).append(by_row[eid])
     return ({**bands, **{ref: floor_mean(rb) for ref, rb in by_source.items()}},
-            {ref for ref in by_source if all(eid in confirmers for eid, r in rows.items() if r == ref)})
+            {ref for ref in by_source if all(eid in confirmers for eid, r in rows.items() if r == ref)}, by_row)
 
 
 def determine(conn, parameter_id, lens, slug, note):
@@ -1721,6 +1758,15 @@
                 (parameter_id,)).fetchone()
             _direction = _dir_row[0] if _dir_row else None
             _direction_ref = _dir_row[1] if _dir_row and len(_dir_row) > 1 else None
+    # OUR OWN JUDGMENT OF DIRECTION (owner 2026-12-26, OD-187). A direction that names no source is the project's, and
+    # holds "only where every rule found sets the limit on the same side": asked again of the rows on every run
+    # (`dbcore.limit_side`), never trusted from the day it was written. Where it no longer holds, the cell is computed
+    # as having no direction and says why. A fixture whose `base_parameters` has no source column records nobody's.
+    _ours = (_direction in ("higher_is_better", "lower_is_better") and _direction_ref is None
+             and "direction_ref_id" in _cols)
+    _direction_lapsed = None
+    if _ours and dbcore.limit_side(conn, parameter_id) != _direction:
+        _direction_lapsed, _direction, _ours = _direction, None, False
     value_min, value_max, value_unit, value_note, value_notations, stating_ids = \
         compose_value(conn, links, _direction)
     # NO DIRECTION, NO ANSWER (owner 2026-12-14, OD-144; run-pipeline section 6). When the only thing that stops a value
@@ -1731,6 +1777,12 @@
     pending_for_direction = (
         _direction is None and state in ("stated", "provisional") and value_min is None and value_max is None
         and any(compose_value(conn, links, d)[:2] != (None, None) for d in ("higher_is_better", "lower_is_better")))
+    if _ours and (value_min is not None or value_max is not None):
+        # Marked as ours on the answer itself (OD-187, "marked as our judgment"); the reason is the parameter's
+        # `direction_rationale`.
+        value_note = ((value_note + "; ") if value_note else "") + (
+            f"the direction ({_direction}) is the project's own judgment: no source held states which way is better, "
+            f"and every figure held sets the limit on that side (owner 2026-12-26, OD-187)")
     if pending_for_direction:
         # Pending as every other pending cell is: no answer, so no basis, convergence, flag or falsification is claimed.
         # The links keep their roles, so the junction still says which figures would give the value.
@@ -1841,13 +1893,18 @@
     if state in ("stated", "provisional"):
         by_ref = {r["ref_id"]: r for r in recs}
         bands = {g: band(by_ref[g]["tier"], by_ref[g]["evidence_type"]) for g in governing}
-        confirmed, wholly_confirmed = _confirmed_bands(conn, parameter_id, links, confirmer_anchors, lens, bands)
+        _rule = rule_bands(conn, parameter_id)
+        confirmed, wholly_confirmed, row_band = _confirmed_bands(
+            conn, parameter_id, links, confirmer_anchors, lens, bands,
+            _rule)
         if value_min is not None or value_max is not None:
             _ref_of = {l["extraction_id"]: l["ref_id"] for l in links}
             basis = sorted({_ref_of[e] for e in stating_ids})
             if not basis:
                 raise AssertionError("engine defect: a value is shown that no governing row states")
-            marks = {g: own(by_ref[g], confirmed[g]) for g in basis}
+            # The band of the figures that state the value (OD-59 "its own"; OD-180: a figure taken from a rule carries
+            # the rule's grade, whatever else its source states in the cell).
+            marks = {g: own(by_ref[g], floor_mean([row_band[e] for e in stating_ids if _ref_of[e] == g])) for g in basis}
             marks = {g: (EvidenceMarker.WARNING if m is not None
                          and all(e in thin for e in stating_ids if _ref_of[e] == g) else m)
                      for g, m in marks.items()}
@@ -1861,7 +1918,11 @@
                     f"carries the warning marker or its tier's circle, and whether a source that "
                     f"could not be retrieved may govern at all, the owner answered on 2026-12-06; "
                     f"this engine does not apply those answers yet.")
-            if len(basis) > 1 and any(
+            # OD-92 (owner 2026-12-06: "Strongest verified, non-grey"), applied where it can be without OD-99: when every
+            # source stating the value is verified and none is grey or thin, the marks are all circles and the value
+            # takes the strongest. With an unverified, grey or thin source among them the cell is still refused below.
+            circles = all(m is not None and m is not EvidenceMarker.WARNING for m in marks.values())
+            if len(basis) > 1 and not circles and any(
                     len({m or alt(g) for g, m in marks.items()}) > 1
                     for alt in (lambda g: EvidenceMarker.WARNING, lambda g: confirmed[g])):
                 blocked.append(
@@ -1874,7 +1935,7 @@
                 raise OpenQuestion(
                     f"parameter {parameter_id} ({lens_key(lens)}): the cell is refused, naming every "
                     f"question that blocks it. " + " ".join(blocked) + " Nothing written.", links)
-            mark = next(iter(marks.values()))
+            mark = max(marks.values(), key=lambda m: m.ordinal) if circles else next(iter(marks.values()))
         else:
             basis = [g for g in governing if _verified(by_ref[g])]
             mark = floor_mean([confirmed[g] for g in basis] or [EvidenceMarker.WEAK])
@@ -1891,6 +1952,9 @@
         "marker": marker,
         # Research owed (OD-140): the figures in this cell that no recorded source connects to its group.
         "thin_extractions": sorted(thin),
+        # OD-180: the governing figures that carry a rule's grade, not their source's (`rule_bands`).
+        "rule_graded": sorted(l["extraction_id"] for l in links if l["role"] == "governing"
+                              and l["extraction_id"] in rule_bands(conn, parameter_id)),
         # OD-144: pending only because no accessibility_direction is recorded (`gap_account` names the verb).
         "pending_for_direction": pending_for_direction,
         # Left out whatever their role: rejected by a second reader, or not yet translated (`unusable_figures`).
@@ -1911,6 +1975,9 @@
         "value_note": value_note, "value_notations": value_notations,
         "accessibility_direction": _direction,
         "direction_ref_id": _direction_ref,
+        # OD-187: the direction is the project's own judgment (it names no source), or was and no longer holds.
+        "direction_is_our_judgment": _ours,
+        "direction_lapsed": _direction_lapsed,
         # The two counts name their scope: the figures of the parameter the cell's lens reaches, and
         # those it does not. Neither is "the parameter's extractions".
         "n_extractions_in_lens": n_extractions, "n_extractions_outside_lens": n_outside_lens,
@@ -2026,9 +2093,14 @@
         cause = (f"{held}, from {det_at} source(s) whose figures would give a value, but no "
                  f"accessibility_direction is recorded for parameter {parameter_id}, so the most "
                  f"accommodating value cannot be picked and none is shown (owner 2026-12-14, OD-144)")
+        if det.get("direction_lapsed"):
+            cause += (f". The project's own judgment ({det['direction_lapsed']}) no longer holds: not every figure held "
+                      f"sets the limit on that side (owner 2026-12-26, OD-187)")
         remedy = ("record which way is better for a disabled person, from an admitted source that holds a "
                   f"finding for the parameter: `db.py set-parameter-direction --parameter-id {parameter_id} --direction "
-                  "... --rationale ... --ref-id REF-NNNNN`; then retire this "
+                  "... --rationale ... --ref-id REF-NNNNN`; where no source states it, every figure held sets the limit "
+                  "on the same side and no source says the opposite, as the project's own judgment (`--our-judgment` in "
+                  "place of `--ref-id`; OD-187); then retire this "
                   "pending determination (`db.py retire-specification`) and run the engine again for the cell")
     elif det_at == 0 and _excluded_unusable(det):
         # EVERY FIGURE THAT COULD GIVE A VALUE IS EXCLUDED BEFORE USE (unusable_figures): not translated, its source's
@@ -2130,7 +2202,8 @@
                   f"no value could be selected even with anchoring evidence")
         remedy += ("; record which way is better for a disabled person, from an admitted "
                    "source that holds a finding for the parameter: `db.py "
-                   "set-parameter-direction --ref-id REF-NNNNN`")
+                   "set-parameter-direction --ref-id REF-NNNNN` (or `--our-judgment` where no source states it, every "
+                   "figure held sets the limit on the same side and no source says the opposite; OD-187)")
     return cause, remedy
 
 
@@ -2712,6 +2785,7 @@
         report.append({k: det[k] for k in
                        ("value_min", "value_max", "value_unit", "value_note",
                         "value_notations", "accessibility_direction", "direction_ref_id",
+                        "direction_is_our_judgment", "direction_lapsed", "rule_graded",
                         "parameter_id", "lens", "lens_key", "slug", "note", "state", "design_scale",
                         "tier_basis", "governing_refs", "supporting_refs", "code_floor_only",
                         "regulatory_stratum_only", "rests_on_proxy_inference", "marker",
--- a/scripts/dbcore.py
+++ b/scripts/dbcore.py
@@ -548,7 +548,7 @@
 ENGINE_SOURCE_COLUMNS = ("tier", "evidence_type", "co1_source_type", "verification_status",
                          "verification_disposition", "scope", "jurisdiction")
 ENGINE_EXTRACTION_COLUMNS = ("figure_role", "claim_type", "extraction_method", "claimed_value",
-                             "claimed_unit", "comparator", "echo_of", "root_type")
+                             "claimed_unit", "comparator", "echo_of", "root_type", "root_ref_id")
 
 #: The `source_value_extractions.claim_type` values that state a QUANTITY, so a `claimed_value` of
 #: that type must contain a number. A JUDGED rule, not a derived one: no CHECK says which claim
@@ -816,6 +816,25 @@
 VALUE_SUPPLYING_ROLES = ("claim", "derived")
 
 
+def limit_side(conn, parameter_id):
+    """`higher_is_better` when every figure held for the parameter sets a least value, `lower_is_better` when every one
+    sets a most value, else None: the half of the owner's condition for the project saying a direction itself that the
+    rows can answer ("only where every rule found sets the limit on the same side", 2026-12-26, OD-187). The figures are
+    the live value-supplying quantity rows of sources not superseded, less those a second reader rejected. A point, a
+    range, an approximate figure or one with no comparator sets a limit on both sides or on neither, so one such row
+    leaves no side; so does a parameter with no such row. Whether a source says the opposite is read, not computed.
+    One definition, read by `db.py set-parameter-direction` when it writes and by `assess_cell` every time it computes."""
+    sides = {{">=": "higher_is_better", ">": "higher_is_better", "<=": "lower_is_better", "<": "lower_is_better"}.get(c)
+             for (c,) in conn.execute(
+                 "SELECT x.comparator FROM source_value_extractions x JOIN evidence_sources e ON e.ref_id = x.ref_id "
+                 "WHERE x.parameter_id = ? AND x.retired_at IS NULL AND e.superseded_by_ref_id IS NULL "
+                 "AND x.extraction_status <> 'contradicted' "
+                 f"AND x.figure_role IN ({','.join('?' * len(VALUE_SUPPLYING_ROLES))}) "
+                 f"AND x.claim_type IN ({','.join('?' * len(QUANTITY_CLAIM_TYPES))})",
+                 (parameter_id, *VALUE_SUPPLYING_ROLES, *QUANTITY_CLAIM_TYPES))}
+    return sides.pop() if len(sides) == 1 else None
+
+
 def comparator_refusal(figure_role, claim_type, comparator):
     """The sentence that refuses a value-supplying numerical row with no comparator, else None. One definition
     for `add-extraction` and for `amend-extraction --field figure_role` (a `finding` row amended to `claim`)."""
--- a/scripts/db.py
+++ b/scripts/db.py
@@ -3282,11 +3282,16 @@
                             "single value is anchored, DR-2026-07-21 section 5)")
     p_spd.add_argument("--rationale", required=True,
                        help="WHY, for a disabled person. Required by the schema too.")
-    p_spd.add_argument("--ref-id", dest="ref_id", required=True,
+    p_spd.add_argument("--ref-id", dest="ref_id",
                        help="the admitted source the direction was READ FROM (ledger "
-                            "2026-10-30 ACTION 6: never hand-set); it must hold an "
+                            "2026-10-30 ACTION 6); it must hold an "
                             "extraction for this parameter. Stored in "
-                            "base_parameters.direction_ref_id")
+                            "base_parameters.direction_ref_id. Exactly one of this and --our-judgment")
+    p_spd.add_argument("--our-judgment", dest="our_judgment", action="store_true",
+                       help="no source states the direction: record the project's own judgment (owner 2026-12-26, "
+                            "OD-187). Refused unless every figure held for the parameter sets the limit on the side "
+                            "given, and for `contested`. --rationale is the written reason; direction_ref_id stays "
+                            "empty, which is what marks the direction as ours")
     p_spd.add_argument("--session", required=True)
     p_spd.add_argument("--dry-run", action="store_true")
 
@@ -5082,7 +5087,7 @@
     elif args.command == "set-parameter-direction":
         _emit(set_parameter_direction(
             parameter_id=args.parameter_id, direction=args.direction,
-            rationale=args.rationale, ref_id=args.ref_id, session=args.session,
+            rationale=args.rationale, ref_id=args.ref_id, our_judgment=args.our_judgment, session=args.session,
             dry_run=args.dry_run))
 
     elif args.command == "add-parameter":
@@ -9753,7 +9758,7 @@
 
 
 def set_parameter_direction(*, parameter_id: int, direction: str, rationale: str,
-                           session: str, ref_id: str = None, dry_run: bool = False):
+                           session: str, ref_id: str = None, our_judgment: bool = False, dry_run: bool = False):
     """Record which way is BETTER FOR A DISABLED PERSON on this parameter.
 
     THE JUDGMENT THE ENGINE CANNOT MAKE, and the one it has been blocked on since
@@ -9777,10 +9782,20 @@
     between two populations; leaving the field NULL would let a later session mistake "not
     yet examined" for "nothing to see".
 
-    RE-STATING A DIRECTION IS REFUSED. The direction conditions every determination already
+    RE-STATING A DIRECTION A SOURCE STATES IS REFUSED. The direction conditions every determination already
     computed for the parameter, so changing it silently re-points those determinations at a
     rule they were not computed under. Retire the parameter or open a decision; do not
     overwrite.
+
+    FROM A SOURCE, OR SAID BY THE PROJECT (owner 2026-12-26, OD-187). `ref_id` names the admitted source that states
+    the direction. Where no source does, `our_judgment` records the project's own: "only where every rule found sets
+    the limit on the same side and no source says the opposite, with the reason written and marked as our judgment".
+    The first half is computed (`dbcore.limit_side`) and the direction must be that side; the second is read by the
+    session and its second reader, and `rationale` is the written reason. The mark is the empty `direction_ref_id`:
+    a direction that names no source is the project's, and nothing else is stored to say so. `contested` is never
+    ours: it records that a source says the opposite for some people, so it names that source. A direction that
+    names no source gives way to a source's statement (the same call with `ref_id`), once no live determination
+    of the parameter stands.
     """
     if not (rationale or "").strip():
         raise Refusal(
@@ -9793,40 +9808,61 @@
     # what a document says about the quantity, not recalled. A walk-through on 2026-11-06
     # recorded a direction whose rationale was "no admitted source read".
     ref_id = dbcore.fold_ref(ref_id) if ref_id else None
-    if not ref_id:
+    if bool(ref_id) == bool(our_judgment):
         raise Refusal(
-            "--ref-id is required: the direction is recorded FROM an admitted source "
-            "(ledger 2026-10-30, ACTION 6), never hand-set. Name the evidence_sources.ref_id "
-            "whose extraction for this parameter states which way is better.")
+            "give exactly one of --ref-id and --our-judgment. --ref-id names the admitted source whose extraction for "
+            "this parameter states which way is better (ledger 2026-10-30, ACTION 6). --our-judgment is for a parameter "
+            "no source states it for, where every figure held sets the limit on the same side and no source says the "
+            "opposite (owner 2026-12-26, OD-187). Nothing was written.")
+    if our_judgment and direction == "contested":
+        raise Refusal(
+            "--our-judgment with --direction contested is refused: `contested` records that a source says the opposite "
+            "for some people, so it names that source (--ref-id), with both groups and both sources in --rationale "
+            "(owner 2026-12-26, OD-187). Nothing was written.")
     with dbcore.connect(dry_run) as conn:
         row = conn.execute(
             "SELECT p.parameter_id, t.canonical_en, p.accessibility_direction, "
-            "p.direction_rationale FROM base_parameters p JOIN terms t "
+            "p.direction_rationale, p.direction_ref_id FROM base_parameters p JOIN terms t "
             "ON t.term_id = p.term_id WHERE p.parameter_id = ?", [parameter_id]).fetchone()
         if row is None:
             raise Refusal(
                 f"parameter_id {parameter_id}: no such parameter. Mint one from a term "
                 f"first: db.py add-parameter --term-id TERM-NNN --quantity-kind K --quantity-kind-quote Q --quantity-kind-source-url U --quantity-kind-source-page P --session ...")
-        if not dbcore.exists(conn, "evidence_sources", "ref_id", ref_id):
+        if ref_id and not dbcore.exists(conn, "evidence_sources", "ref_id", ref_id):
             raise Refusal(f"--ref-id {ref_id} is not an admitted source. The direction is "
                           f"read from a document this project holds; admit it first.")
-        if not conn.execute("SELECT 1 FROM source_value_extractions WHERE ref_id=? AND "
-                            "parameter_id=? AND retired_at IS NULL", (ref_id, parameter_id)).fetchone():
+        if ref_id and not conn.execute("SELECT 1 FROM source_value_extractions WHERE ref_id=? AND "
+                                       "parameter_id=? AND retired_at IS NULL", (ref_id, parameter_id)).fetchone():
             raise Refusal(
                 f"--ref-id {ref_id} holds no extraction for parameter {parameter_id}, so "
                 f"nothing it states about this quantity is on record. Extract the finding "
                 f"that gives the direction (db.py add-extraction --figure-role finding ...) "
                 f"first; then the direction points at it.")
-        if row["accessibility_direction"]:
+        live = [r[0] for r in conn.execute("SELECT specification_id FROM specifications WHERE parameter_id=? "
+                                           "AND retired_at IS NULL ORDER BY 1", (parameter_id,))]
+        if row["accessibility_direction"] and (row["direction_ref_id"] or our_judgment or live):
             raise Refusal(
                 f"parameter {parameter_id} ({row['canonical_en']!r}) already carries "
                 f"direction {row['accessibility_direction']!r}: "
                 f"{row['direction_rationale']!r}.\nA direction conditions every "
                 f"determination computed for the parameter, so overwriting it silently "
                 f"re-points those at a rule they were not computed under. If it is wrong, "
-                f"that is a decision (governance/decision-protocol.md), not an amendment.")
+                f"that is a decision (governance/decision-protocol.md), not an amendment. Only a direction that "
+                f"names no source gives way, to a source's statement (--ref-id)"
+                + (f", once live determination(s) {', '.join(map(str, live))} of the parameter are retired "
+                   f"(db.py retire-specification)" if live and not row["direction_ref_id"] and not our_judgment else "")
+                + ". Nothing was written.")
         dbcore.check_declared(conn, "base_parameters", "accessibility_direction",
                               direction, "set-parameter-direction")
+        if our_judgment and dbcore.limit_side(conn, parameter_id) != direction:
+            raise Refusal(
+                f"--our-judgment {direction} for parameter {parameter_id} ({row['canonical_en']!r}) is refused: the "
+                f"project says a direction itself only where every figure held sets the limit on that side (owner "
+                f"2026-12-26, OD-187), and the figures held "
+                f"{'set it on the other side' if dbcore.limit_side(conn, parameter_id) else 'do not all set it on one side (a point, a range, an approximate figure, both sides, or no figure)'}: "
+                f"comparators held "
+                f"{sorted({str(c) for (c,) in conn.execute('SELECT DISTINCT comparator FROM source_value_extractions WHERE parameter_id=? AND retired_at IS NULL AND figure_role IN (?,?) AND claim_type IN (?,?)', (parameter_id, *dbcore.VALUE_SUPPLYING_ROLES, *dbcore.QUANTITY_CLAIM_TYPES))})}. "
+                f"Record it from a source that states it (--ref-id), or leave it empty. Nothing was written.")
         stamp = dbcore.stamp_for(conn, "base_parameters", session)
         sets = ["accessibility_direction = ?", "direction_rationale = ?", "direction_ref_id = ?"]
         vals = [direction, rationale.strip(), ref_id]
@@ -12437,23 +12473,20 @@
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
+    A statement about a provision (parameter_id None) may be verified too (owner 2026-12-26, OD-191). The reading that
+    covers it is a catalogue reading of its whole source that was read, not pre-screened: a pre-screen lists where the
+    catalogue's parameter terms occur and says nothing about a provision. What the second reader must have been shown
+    is `amend_extraction`'s to check (`_read_as_right`)."""
     scan = _covering_scan(conn, ref_id, parameter_id)
-    if scan is None or scan["text_scope"] != "full":
+    if scan is None or scan["text_scope"] != "full" or (parameter_id is None and scan["method"] != "full-read"):
         have = "no reading covers it" if scan is None else (
             f"the strongest covering reading is scan {scan['scan_id']} at "
-            f"text_scope={scan['text_scope']!r}")
+            f"text_scope={scan['text_scope']!r}, method={scan['method']!r}")
         raise Refusal(
             f"{context}: extraction_status='verified' requires a full-scope reading of "
-            f"{ref_id} that covers parameter {parameter_id} (OR-11a, owner 2026-10-29); "
+            f"{ref_id} that covers "
+            f"{f'parameter {parameter_id}' if parameter_id is not None else 'its provisions (a catalogue reading of the whole source, method full-read; owner 2026-12-26, OD-191)'} "
+            f"(OR-11a, owner 2026-10-29); "
             f"{have}. Derive the whole text (scripts/research/full_text.py), record it "
             f"(db.py record-scan --text-scope full), then mark the row verified. Nothing "
             f"was written.")
@@ -13487,8 +13520,8 @@
 
     * NEITHER OR BOTH of `parameter_id` and `provision_term_id` (migration 170). A provision row also refuses a
       term `terms` lacks, no claim_type or a quantity claim_type, a unit or a comparator (a figure is filed under its
-      parameter), a source with no catalogue reading, and `verified` (`_covering_scan`,
-      `_require_full_scan_for_verified`).
+      parameter) and a source with no catalogue reading (`_covering_scan`). Like a figure it is written preliminary
+      and marked `verified` by `amend-extraction` after a second reading (owner 2026-12-26, OD-191).
 
     * A `parameter_id` whose row is not `status='active'`. A
       determination keyed on a parameter folded into another is a determination about
@@ -14586,9 +14619,12 @@
     return {}, ""
 
 
-def _read_as_right(reason, row):
+def _read_as_right(reason, row, shown=None):
     """None when `reason` names a reader's report under scratchpad/ that calls this figure right and names the packet
-    the reader was given, whose read cells (_READ_CELLS) equal the row as it stands; else the sentence saying why not."""
+    the reader was given, whose read cells (_READ_CELLS) equal the row as it stands; else the sentence saying why not.
+    `shown` is what else the packet must hold, as {packet key: value}: for a statement about a provision, its words
+    and the provision it is filed under (owner 2026-12-26, OD-191; `amend_extraction` builds it)."""
+    want = {**{c: row[c] for c in _READ_CELLS}, **(shown or {})}
     why = "no report named in --reason calls this figure right"
     for f in re.findall(r"scratchpad/[\w./-]+\.json\b", reason):
         if ".." in f or not (dbcore.REPO_ROOT / f).is_file():
@@ -14618,12 +14654,12 @@
         if obj is None:
             why = f"{p} holds no row with id {row['extraction_id']}"
             continue
-        bad = next((c for c in sorted(_READ_CELLS) if c not in obj
-                    or (None if obj[c] is None else str(obj[c])) != (None if row[c] is None else str(row[c]))), None)
+        bad = next((c for c in sorted(want) if c not in obj
+                    or (None if obj[c] is None else str(obj[c])) != (None if want[c] is None else str(want[c]))), None)
         if bad is None:
             return None
         why = (f"{p} lacks {bad}" if bad not in obj else
-               f"{bad} was {obj[bad]!r} when it was read and is {row[bad]!r} now: it is read again as it stands")
+               f"{bad} was {obj[bad]!r} when it was read and is {want[bad]!r} now: it is read again as it stands")
     return why
 
 
@@ -14705,14 +14741,24 @@
         if field == "extraction_status" and value == "verified":
             _require_full_scan_for_verified(conn, row["ref_id"], row["parameter_id"],
                                             "amend-extraction")
-            why = _read_as_right(reason, row)
+            # OD-191: a statement about a provision is verified once its reader was shown its words and the provision
+            # it is filed under, so the packet holds both as they stand: `quote` (claim_text) and `subject` (the term's
+            # name). Neither can be amended in place, and a renamed term is read again.
+            shown = None if row["provision_term_id"] is None else {
+                "quote": row["claim_text"],
+                "subject": conn.execute("SELECT canonical_en FROM terms WHERE term_id=?",
+                                        (row["provision_term_id"],)).fetchone()[0]}
+            why = _read_as_right(reason, row, shown)
             if why:
                 raise Refusal(f"amend-extraction: --reason must name the second reader's report (scratchpad/<session>/....json), "
                               f'whose "rows" hold {{"id": {extraction_id}, "ok": true}}: a figure is verified when someone who did '
                               f"not write it has read it against the source as it stands and found it right. One read as wrong is "
                               f"corrected and read again. "
                               f'The report also names the packet the reader was given ("packet": "scratchpad/<session>/<file>.json"), '
-                              f"whose row holds id and the six read cells under their column names. Here: {why}. "
+                              f"whose row holds id and the six read cells under their column names"
+                              + ("" if shown is None else ", and for a statement about a provision `quote` (its words, the "
+                                 "row's claim_text) and `subject` (the name of the provision it is filed under)")
+                              + f". Here: {why}. "
                               f"Nothing was written.")
         if field == "figure_role":
             if row["claim_type"] == "absent" and value != "finding":
--- a/scripts/audit/verified_scan_integrity.py
+++ b/scripts/audit/verified_scan_integrity.py
@@ -25,8 +25,8 @@
                                  mode with catalogue_version >= parameter_id, or targeted at
                                  the parameter -- the rule v_scan_ledger states; a provision
                                  row, a catalogue reading of its source): record-scan
-A provision row that is `verified` is VERIFIED-WITHOUT-FULL-READING whatever its readings:
-no reading can yet be recorded as covering a provision (db._require_full_scan_for_verified).
+A provision row that is `verified` (owner 2026-12-26, OD-191) needs a FULL-scope catalogue reading of its
+source by method full-read (db._require_full_scan_for_verified): a pre-screen reads for parameters only.
 A row can sit in more than one class. FAIL when any class is non-empty.
 
 ADVISORY, and red on main while the legacy rows stand (derive: run it). Re-grading them is
@@ -55,14 +55,14 @@
                   file=sys.stderr)
             return 2
         # db._covering_scan's rule: a provision row (parameter_id NULL, migration 170) is covered by a catalogue
-        # reading of its source only, and is never `verified` (no reading can yet be recorded as covering a provision)
+        # reading of its source only; `verified`, it needs that reading at full scope and read, not pre-screened (OD-191)
         cover = ("EXISTS (SELECT 1 FROM source_scans s WHERE s.ref_id = x.ref_id{full} "
                  "AND ((s.mode = 'catalogue' AND (x.parameter_id IS NULL OR s.catalogue_version >= x.parameter_id)) "
                  "  OR (s.mode = 'targeted' AND s.target_parameter_id = x.parameter_id)))")
         rows = conn.execute(
             "SELECT x.extraction_id, x.ref_id, COALESCE(x.parameter_id, x.provision_term_id), "
-            "  x.extraction_status = 'verified' AND (x.parameter_id IS NULL OR NOT "
-            + cover.format(full=" AND s.text_scope = 'full'") + "), "
+            "  x.extraction_status = 'verified' AND NOT "
+            + cover.format(full=" AND s.text_scope = 'full' AND (x.parameter_id IS NOT NULL OR s.method = 'full-read')") + ", "
             "  COALESCE(e.verification_status, '') <> 'VERIFIED', "
             "  NOT " + cover.format(full="") + " "
             "FROM source_value_extractions x "
````

---

## After the critic (coordinating session, 2026-12-26)

The critic of the first build sustained findings; findings 1 to 9 of its hand-back were repaired before the pull request. Not built, each to be entered in the issue register by the next data step:

- A derived figure does not look through its inputs for a rule-taken one.
- Equal evidence split across one source or two gives different marks.
- `set-parameter-direction --ref-id` accepts a source that only sets a limit, and `contested` from one source.
- A one-character reason is accepted for a judged direction.
- A study-typed row that names another work could still confirm a rule-taken figure if an edge were filed from it (row 218 is such a row).
- Rows 5279, 5937 and 5938 name another work, are typed as a study's own and get no unsettled-origin note.
- The verified check sees only the reports named in `--reason`.
- A judged direction's reason is copied into `value_note`, a second home for it (rule 5).
- The refusal tests keep database copies in `/tmp` when they fail; they filled the disk once.

Data steps, in the first research run after the merge: D1; D3 (name only the report that found the row right); and D2 for rows 218, 1108, 1109, 1115 and 4155 first, which show the full mark today.
