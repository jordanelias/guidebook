ADVERSARIAL PASS: repair session `session_2026-12-25-repair-run-9-to-13`, commits 9ef5168 (code) and 0efb2bb (rows). Read-only on the repository and on `data/guidebook.db`. Every write test ran on `/tmp/claude-0/s/422529728359/scratchpad/g.db` (a copy of HEAD's database); `/tmp/claude-0/s/422529728359/scratchpad/pre.db` is the database at 9ef5168, used for before/after diffs. If the command hook follows `scratchpad/CURRENT`, my shell calls were appended to that session's `commands.jsonl`; I wrote nothing else.

## Findings, gravest first

**1. HIGH. The "second reader's report" gate checks that a file contains an integer, nothing more (claim a).**
- Artefact: `scripts/db.py`, `amend_extraction`, the block after `_require_full_scan_for_verified` (the `re.findall(r"scratchpad/[\w./-]+\.(?:json|md)\b", reason)` test).
- Claim: marking a figure verified needs a second reader's report that names it.
- Failure case: extraction 2701 is a figure reader C marked `ok: false`, which the author set back to preliminary ("awaits filing anew"). It was accepted as verified by naming the loader's own id file.
- Command: `GUIDEBOOK_DB_PATH=<scratch> python3 scripts/db.py amend-extraction --extraction-id 2701 --field extraction_status --value verified --reason "scratchpad/session_2026-12-25-repair-run-9-to-13/work/repair_ids.json" --session x` returned `"changed": true`.
- The gate does not test who wrote the file, whether it is a report, or what it says about the figure. A report saying "2701: wrong" passes equally.
- Not demonstrated: the pattern also admits `..` (for example `scratchpad/../<any>.md`). My one traversal attempt was refused only because the file did not hold the number.

**2. HIGH. `repair.py` stamps "verified" on rows the second reader called wrong and the author overruled.**
- Artefact: `scratchpad/session_2026-12-25-repair-run-9-to-13/work/repair.py`, the `# standing` loop and `SKIP`.
- Claim: the note written on each row, "Checked against the source by a second instance … its corrections are in the row."
- Failure case: the loop never reads `ok` and never consults `SKIP`. These rows are verified with that sentence although the reader's correction was refused by the author alone:
  - 18, 26, 458: reader D says role should be `claim`; still `finding`.
  - 2727: comparator fault skipped.
- 39 rows with `ok: false` are now `verified`. Fault fields other than setting, comparator and where were applied only where hand-listed.
- Not applied at all:
  - 1622: the reader asked for a d310 (context) link; only the A-NOSOUND removal was done.
  - 39, 43, 456: the reader said harm; `harm_finding` is still 0 on all three.
- 1976 is `verified` after its `claimed_value` was changed by hand SQL that no one re-read.
- Command: cross `read_*_out.json` faults against `source_value_extractions` (status, figure_role, harm_finding) for those ids.
- GAP-969 is closed with "every one has been read since". Read, yes; agreed with, no.

**3. HIGH. `correct-cell --set setting=` is the verb the previous day's session recorded as going past OR-3, and it has no guard.**
- Artefact: `scripts/db.py`, `_CORRECTABLE_CELLS["source_value_extractions"]`, and the reworded refusal in `_refuse_unless_reformat`.
- Ruling already recorded: GAP-528's description carries "CORRECTED 2026-12-24: Left open on purpose: OR-3 lets only an empty setting be filled in place, so a verb that corrects a filled one would go past the ruling" (written by `scratchpad/session_2026-12-24-repair-run-4-to-8/work/file_register.py` line 28).
- `register.py` closes GAP-528 as CLOSED-FIXED by this commit. There is no owner statement on settings after 2026-12-07 in `references/project-standards.md` (headings checked through 2026-12-24, sixth), and the commit adds no ledger entry.
- Failure cases on scratch:
  - 4255: `--set "setting=a wholly different case: bathtubs for children"` was accepted. Nothing separates "the description was incomplete" from "a figure for another case", which OR-3 and D-0168 make a second row.
  - 4256 (verified): `--set "setting=anything at all"` was accepted and the row stays `verified`. A verified figure's applicability is rewritable with no re-reading.
- 55 settings in `data_20261225003232_*.sql` moved by this route.
- Unproven, not clean: `correct_cell` makes no live-determination check. No changed row is linked to a live determination (`dbcore.live_determinations_linked` returned nothing for all 194 changed rows), so that path could not be exercised.
- Whether the 2026-12-07 statement ("log … for future tool correction") licenses a general verb over OR-3 is the owner's question; it is withheld in the closing block.

**4. HIGH. `correct-cell --set notes=` on a figure erases the ledger that OR-3 and amend-extraction keep there.**
- Artefact: `correct_cell`, `new = {**sets, trail: append_dated_note(sets.get(trail, row[trail]) …)}`. When the corrected column is the trail column, the old text is discarded.
- Failure case on scratch: row 41 `--set notes=clean`. Notes became `clean || CORRECTED 2026-12-25 by session_x-attack: rewritten: r`. The prior text is not kept anywhere.
- A figure's notes hold every `|| <date> <field> SET old -> new (reason)` line, including status history and the "old text kept in notes" that OR-3 requires. One call removes them.
- The same shape now reaches `gaps.description` (which holds the dated CORRECTED lines, including GAP-528's above), `citation_mining.notes` and `source_slug_links.relevance_note`.
- [NULL: `[UNVERIFIED-QUANT]` in live figures' notes — examined, no live row carries it, so that specific drop could not be shown.]

**5. HIGH. `unread.py` says runs 10 to 13 "had readers for all (checked here by id)"; its own output says 94 were not found, and none went to a reader.**
- Artefact: `work/unread.py` docstring and its `(by id, for information)` keys; `work/unread.json`; `export.py` `parts` (covers runs 4 to 9 and older rows only).
- Counts unmatched: 76 (run 10), 12 (run 11), 3 (run 12), 3 (run 13). All are still `verified`.
- The id match cannot work: those runs' reader outputs key rows by loader key, or carry only a count (run 10 `review_part_1_out.json` is `"read": 110` plus corrections).
- Resolved by loader key (`row_ids.json`):
  - Run 10, 26 rows (3039 to 3089 with a parameter) were written by run 10's adjudicator. Its `qc-report.md` line 65 says "26 figure rows added here are not marked verified, because nobody else has read them".
  - They were stamped verified at 20:01 with "Read against the source text by a second instance". The only trace in the folder is the loader file `read2_ids.json`; no reader output is there.
  - Run 11's `qc-report.md` line 15 covers "21 rows of run 10 (3039 to 3059)" only. So 3067, 3081, 3082, 3083, 3085, 3086, 3088 and 3089 have no named second reading anywhere I could find.
  - 44 more run-10 rows (2737 onward, REF-01178) and 12 run-11 rows (REF-01031: 3402, 3405 to 3411, 3413, 3416 to 3418) have keys in no reader input or output. Their only cover is the prose "all rows" in the QC reports.

**6. MEDIUM. `unread.py` never looks at the 44 verified figures written by `session_2026-12-24-qc-adjudication`.**
- Artefact: `work/unread.py`; no branch names that session.
- The rows: 16 on REF-01120, 16 on REF-01126, 4 on REF-01134, 3 on REF-01128, 2 on REF-01121, and 3 more. They are verified, created by the adjudicator, and absent from `unread.json`.
- The docstring's "runs 1 to 3 were read whole by qc-adjudication" covers what that session read, not what it wrote.
- That folder holds `work/for_review.json` and `a75_review.py`. I did not establish whether a reader covered these rows; neither did the author.
- Command: `select count(*) … where created_by_session='session_2026-12-24-qc-adjudication' and extraction_status='verified' and retired_at is null` on the 9ef5168 database gives 44, with 0 in unread.

**7. MEDIUM. `research_protocol_audit` CHECK 1 was narrowed to `category = 'RP'` and now has one subject (claim b, "none made blind").**
- Artefact: `scripts/audit/research_protocol_audit.py`, the `research_closed` query.
- The stated reason is that GAP-084 matched on a file path. GAP-084 is an EG gap, CLOSED-FIXED, whose `resolution_ref` says diagrams of a held source were read and rows filed under parameter 5. That is a gap closed by reading evidence, and its four DR-2026-05-09 fields are NULL.
- After the change, closed EG, ST and CONF gaps are never asked. Live: 2 EG and 2 ST CLOSED-FIXED, all with NULL fields. Closed RP gaps with status CLOSED-FIXED or CLOSED-RESOLVED: 1.
- The run prints `[CHECK 1] … 0` and `EXAMINED: 1298`.

**8. MEDIUM. `metadata_integrity_audit` checks 1 and 3 can no longer fire on any value a writer produces.**
- Artefact: `scripts/audit/metadata_integrity_audit.py`, `CLOSED`.
- `evidence_sources.metadata_integrity_status` has no CHECK (`dbcore.check_values` returns the empty set).
- The one writer I found (`scripts/db.py` near line 8430) writes `CORRECTED` on every field amendment except currency, overwriting whatever stood there.
- Live values: 92 CORRECTED, 40 NULL, nothing else.
- With CORRECTED closed, the audit prints `[1] PASS`, `Total: 0 rows`, `EXAMINED: 132`. It passes over a predicate that selects nothing and cannot.

**9. MEDIUM. The five hand fixes change `claimed_value` past amend-extraction's D-0168 refusal and are registered as a missing verb.**
- Artefact: `spot-repairs.jsonl` (rows 33, 37, 40, 69, 1976); `register.py` issue `claimed-value-names-the-example` ("no verb changes them").
- The refusal is deliberate: D-0168 makes a wrong value a second row, and OR-3 narrows that "for reformatting only". PLAN.md section 4 lists "getting past a rule that is correctly enforced" under never by hand.
- Row 40's new text is the author's own, not the reader's `correct` ("ramp ascent transfers…" kept, where the reader wrote "pushing up a ramp transfers…").
- Row 69 drops half the value instead of lengthening the quote, which was the reader's first option.
- 1976 was then marked verified (finding 2).
- A precedent exists for correcting paraphrases in place (`references/project-standards.md` line 8256, itself an [ASSUMPTION] on eleven named rows). Whether it extends here is the owner's.

**10. LOW. REFILE leaves figures the reader says are not ramp gradient live under parameter 3.**
- Artefact: `repair.py` `REFILE`; GAP-968 (open).
- 42 (5.50 %) and 43 (9.01 %), trail slopes, remain live numerical findings under parameter 3, now preliminary.
- 36, 39, 41 and 456 likewise.
- Whether a preliminary row is gathered by the engine was not checked.

**11. LOW. `extraction_follow_up_audit`'s new `min_items: 1` is met by rows that cannot fail.**
- Artefact: `governance/check-registry.yaml`, entry `extraction_follow_up_audit`.
- The run prints "follow-ups: 2 raised, 0 open" and "live determinations: 0 -- none exists, so the second half examines nothing", then PASS.
- The floor is satisfied by two closed follow-ups.

**12. LOW. Hand-typed figures and assertions in the session's own record.**
- `register.py` issue text: "180 figures" (39+51+58+32 recomputes to 180 today).
- The `unread.py` docstring's four coverage assertions; one is false (finding 5) and one is untested (finding 6).
- `README.md` is one line.

## Examined, nothing found

- [NULL: run 13 repairs against source text — examined, nothing found.]
  - REF-00468: rows 193, 194, 195, 216, 220, 4086, 4132, 4133, 4162 against `retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt`. Quotes are at lines 3157 to 3165, 5244, 5431 to 5440, 5652 and 5678. Sample sizes 339, 15, 368, 19 and 41, the 3622 maximum, and 1008 and 818 are in the tables.
  - REF-01194: rows 4213, 4214, 4215, 4252, 4256 against `540d4520722a7012-full-text.txt` (38 CI users, 17 hearing, 26.7 years, 49.9 to 64.6, 3520 m³, 65 dB, 4.5 dB, DIN 18041 900 ms and 1.2 s). The three authors match the stored author string.
  - REF-01195: rows 4229 to 4231, 4253, 4254 against `e5979ec7edce6ec5-full-text.txt`. The title repair holds (the motto repeats as a page header), and "ASR 3.7" is at line 160.
- [NULL: harm flag on figures — `harm_finding=00` and `=01` are refused by the column CHECK; `=0` is refused by R7; `=1` needs an `insufficient` relation in the code path.]
- [NULL: emptying a figure's place — `--set col=` with an empty or blank value is refused, and `--clear` is refused by the `None in sets.values()` test, so R3's locator cannot be emptied this way.]
- [NULL: old rows (created before 2026-12-23) left out of unread — all 109 carry a dated `extraction_status SET … -> verified` line from a routine run. Run 8's 22 are named in its critic report line 124.]
- [NULL: reader parts A to D — every id of `unread.json` parts appears exactly once in the outputs; no `ok: null`.]
- [NULL: live determinations — none linked to any of the 194 changed rows.]
- Not reached:
  - A rebuild for migration 181 (the live row `ms / time / 1 / 1000` is present, `user_version` 181).
  - A numerical row written in ms.
  - The T067 fixture.
  - A run of `--verify-authors` (diff read only: a year in any of three payload fields, or title plus one subtitle, is accepted).
  - Retired-figure refusal in correct-cell (code read, not run).
  - Heading-warranted links: correct-cell accepted `loc_section=zzz` on 615, but that link rests on `source_section`, which the verb does not reach.
  - The glossary edit and `skills/run-pipeline_SKILL.md`.
- Economics and the grades under OD-177 to OD-182 were not touched.

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "2701",
   "claim_attacked": "a figure is marked verified only when --reason names a second reader's report that names it",
   "method": "on a scratch copy, amended extraction 2701 (reader C: ok false, set back to preliminary) to verified naming the loader's own repair_ids.json; accepted",
   "artefact": "scripts/db.py amend_extraction, the scratchpad-path regex after _require_full_scan_for_verified", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "18",
   "claim_attacked": "rows marked verified on 2026-12-25 carry the second reader's corrections",
   "method": "crossed read_A..D_out.json faults against the live rows: 18, 26, 458 (role) and 2727 (comparator) verified with the reader's fault refused in SKIP; harm asked for on 39, 43, 456 not set; d310 link for 1622 not added; 1976 verified after a hand-changed value",
   "artefact": "scratchpad/session_2026-12-25-repair-run-9-to-13/work/repair.py standing loop and SKIP", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "4256",
   "claim_attacked": "correct-cell reaches a figure's setting without opening a way past OR-3 and D-0168",
   "method": "on a scratch copy rewrote the setting of 4255 to another case and of verified 4256 to arbitrary text; both accepted, 4256 stays verified; GAP-528's 2026-12-24 line records that such a verb goes past OR-3 and no later owner statement or ledger entry exists",
   "artefact": "scripts/db.py _CORRECTABLE_CELLS and correct_cell; gaps GAP-528 description", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "41",
   "claim_attacked": "correct-cell keeps the replaced value in the row's dated notes",
   "method": "on a scratch copy set notes=clean on extraction 41: the whole prior note, with its amend ledger, was replaced and is kept nowhere",
   "artefact": "scripts/db.py correct_cell, the line building `new` when the corrected column is the trail column", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L6-contrary", "subject_table": "source_value_extractions", "subject_key": "3067",
   "claim_attacked": "runs 10 to 13 had readers for all figures (checked by id), so only 180 figures lacked a second reading",
   "method": "re-ran the id match: 94 unmatched and none given to a reader; resolved by loader key: 26 run-10 rows were written by its adjudicator, whose report says they are not verified; run 11 covers 3039 to 3059 only; 44 run-10 and 12 run-11 rows are in no reader file",
   "artefact": "scratchpad/session_2026-12-25-repair-run-9-to-13/work/unread.py and unread.json; scratchpad/session_2026-12-24-research-run-10-australia/qc-report.md line 65", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L8-query-shape", "subject_table": "source_value_extractions", "subject_key": null,
   "claim_attacked": "unread.py found every verified figure without a second reading",
   "method": "partitioned live verified rows of the 9ef5168 database by created_by_session: 44 written by session_2026-12-24-qc-adjudication fall under no branch of the script and were never examined",
   "artefact": "scratchpad/session_2026-12-25-repair-run-9-to-13/work/unread.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "gaps", "subject_key": "GAP-084",
   "claim_attacked": "research_protocol_audit was wrong on GAP-084 and has not been made blind to a real fault",
   "method": "read GAP-084: an EG gap closed by reading a held source, protocol fields NULL; the narrowed query (category RP only) leaves one subject and drops 2 EG and 2 ST closed gaps with NULL fields",
   "artefact": "scripts/audit/research_protocol_audit.py research_closed query", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L1-existence", "subject_table": "evidence_sources", "subject_key": null,
   "claim_attacked": "metadata_integrity_audit passes having examined its subject",
   "method": "the column has no CHECK, the one writer found writes only CORRECTED, live values are 92 CORRECTED and 40 NULL; checks 1 and 3 now select nothing and cannot, under EXAMINED: 132",
   "artefact": "scripts/audit/metadata_integrity_audit.py CLOSED", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "1976",
   "claim_attacked": "the five hand fixes are repairs no verb can make, within PLAN section 4",
   "method": "read spot-repairs.jsonl against amend-extraction's D-0168 refusal and PLAN section 4: claimed_value changed by hand past a deliberate refusal; row 40's text is the author's, not the reader's; 1976 marked verified after the unread change",
   "artefact": "scratchpad/session_2026-12-25-repair-run-9-to-13/spot-repairs.jsonl", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L5-population", "subject_table": "source_value_extractions", "subject_key": "42",
   "claim_attacked": "REFILE disposes of rows filed under a subject they do not state",
   "method": "read the live rows: 42 and 43 (park trail slopes) and 36, 39, 41, 456 stay live under parameter 3, preliminary, with GAP-968 open",
   "artefact": "scratchpad/session_2026-12-25-repair-run-9-to-13/work/repair.py REFILE", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": null, "subject_key": "extraction_follow_up_audit",
   "claim_attacked": "the registry entry of extraction_follow_up_audit is right now with min_items 1",
   "method": "ran the audit: 2 follow-ups raised, 0 open, 0 live determinations, second half examines nothing; the floor is met by rows that cannot fail",
   "artefact": "governance/check-registry.yaml entry extraction_follow_up_audit", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "193",
   "claim_attacked": "the run 13 repairs of REF-00468 state what the report states",
   "method": "checked quotes, sample sizes and table figures of rows 193, 194, 195, 216, 220, 4086, 4132, 4133, 4162 in the saved full text",
   "artefact": "retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt lines 2118-2136, 3157-3165, 3222-3287, 5244, 5431-5440, 5652, 5678", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "4256",
   "claim_attacked": "the run 13 rows of REF-01194 and REF-01195, and the title repair of REF-01195, match the source texts",
   "method": "checked 4213, 4214, 4215, 4252, 4256 and 4229 to 4231, 4253, 4254 against the two saved texts; authors of REF-01194 against the byline",
   "artefact": "retrieval-log/session_2026-12-24-research-run-13-topics-de/540d4520722a7012-full-text.txt and e5979ec7edce6ec5-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "source_value_extractions", "subject_key": "4086",
   "claim_attacked": "the note in 4086's setting that figure 3-13 gives 3622 mm, not 4200, for these 41 people",
   "method": "read the table on PDF page 66: power chairs and scooters, clockwise, n 41, max 3622; the text on page 65 says about 4200",
   "artefact": "retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt lines 3161, 3195-3245", "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": null,
   "claim_attacked": "the 109 older verified rows left out of unread.json had a reading by someone other than their writer",
   "method": "parsed their notes: every one carries a dated status amend to verified by a routine run; run 8's 22 are named as examined in its critic report",
   "artefact": "scratchpad/session_2026-12-24-research-run-8-sweden/critic-report.md line 124", "verdict": "SURVIVED"},
  {"lens": "L7-recognition", "subject_table": null, "subject_key": null,
   "claim_attacked": "group links changed by repair.py are faithful to the people the sources describe",
   "method": "Not reached in the time allowed: I compared the readers' requested link changes with what repair.py did (1622's d310 link is missing, reported under S1) but did not read the six added links against their sources.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": null,
   "claim_attacked": "whether the owner's statement of 2026-12-07 on spot repairs licenses a general verb that rewrites a filled setting (OR-3) and hand changes to claimed_value (D-0168)",
   "method": "read OR-3, the 2026-12-07 entry, the line-8256 assumption and GAP-528's recorded reading; the readings conflict and none is the owner's words on this point",
   "artefact": "references/project-standards.md lines 4632, 8256, 9503-9510", "verdict": "WITHHELD-FOR-OWNER"}
]
```