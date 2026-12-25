# Repair session after research runs 9 to 13

A repair session: no new research and no new source. Code and rows are in two pull requests, code first. Figures below describe this session's work; the commands at the end regenerate the counts.

## Figures marked "verified" that only their writer had read

**The cause is closed.** Each run copied its loading script from the last, and the script stamped every figure verified as it wrote it. The tool now refuses that. A figure is marked verified afterwards, and only on a reader's saved report that says this figure is right. If its value, role or setting is changed later, it falls back to "preliminary" by itself.

**318 figures had no second reading on record**, or none that could be shown: what the adjudicators of runs 4 to 9 had added themselves (148), part of runs 10 to 13 and the first adjudication (138), and 32 older than the routine. All were read against the saved sources by instances that had not written them. **No number and no unit was wrong**, and one "at most" should have been a plain figure. What was wrong, in about a third of them, was the setting: a condition or an exception of the clause was left out, so that a figure seemed to hold more widely than it does. Examples:

- the British 1:12 for a ramp holds only for a run of 2 m; the Japanese 1:8 only for a rise of at most 16 cm;
- two widths of the Saxon housing study read the same, though one is for manual and one for electric wheelchairs;
- the Australian measures for walls behind a toilet hold only where no side wall is near.

They now stand so: 272 verified, 17 "reviewed" (the figure was checked, but no reading of the whole source is on record), 28 preliminary, one withdrawn. The 28 are named in GAP-968: twelve are filed under a subject they do not state or need a drawing that is not held, and sixteen had their setting completed twice and await one more look.

## Gates that were wrong

- The refusal test counted withdrawn figures (GAP-896); the register of checks called a table empty that is not (GAP-915); the author check read only the online year and the main title (GAP-926). All three are repaired.
- The check on corrected titles flagged every corrected source for ever. Once that was put right it could not fail at all, since nothing writes a state it would catch. It is deleted.
- The check on closed research questions took a file name for research. It now asks only questions of the research kind, or that a recorded search was run to close.

Still red, and rightly: sources not yet read against every parameter; 100 old rows whose source or reading is not on record; four sources whose references were not followed up; five titles or names not found in the saved text; old words in old documents (two checks); five figures for which the maps propose a group.

## Most frequent machinery faults

The setting of a figure was the cell most often corrected by hand (GAP-528, 126 times). A command now does it and keeps the old text; the same command reaches the notes on figures, topic links, mined reference lists, open questions, reasons for a direction, and what a year stands for. Milliseconds are a unit (GAP-963). Nineteen rows of the register are closed. Most of the other frequent entries are right refusals or blocked websites.

## The critic and the adjudication

One critic of another model (adversarial pass 38) read the code, the rows and run 13's two unread migrations. **Run 13's repairs hold.** It sustained eleven objections against this session. The gravest: the first form of the new rule accepted any file that held the figure's number; the list of unread figures had missed 138; rewriting a note could erase its history. An Opus instance that wrote none of the work accepted seven of its twelve points, two in part, disputed two, and found one already on the list of open work. Its report is `scratchpad/session_2026-12-25-repair-run-9-to-13/qc-report.md`. It adds that six old figures are now recorded as something their source asks for itself. Its own repairs were not read by a second critic: the next run's critic takes them.

The critic held one point back for the owner: whether a filled setting may be corrected in place. It is not put to the owner, because the answer of 2026-11-20 ("Yes, you can correct in place") was given for the recorder's own words that misstate a source. `[ASSUMPTION: that answer, given for eleven worded values, covers a setting too, which is also our wording and not the source's]`

## What is left

- GAP-968, as above.
- Five worded values were changed by hand, each logged; no command does that (GAP-759).
- An old reader's report still counts after its figure has changed; only the instruction for a run guards against it.
- Seven sources whose saved text is logged under another source's number (GAP-752), and two more found today.
- Determinations were not computed again. None is in force, so nothing published moves.
- A command of this session held part of the owner's e-mail address. It was masked in the log and the transcript before anything was committed for good or pushed.

## Questions for the owner

No new one. OD-177 to OD-182 are unanswered; no grade of the sources they concern was touched.

## Where the counts are

`python3 scripts/db.py issues --open`; the 318 figures are listed in `work/unread.json` of the session folder, by reader (the keys marked "for information" are not part of them); `SELECT extraction_status, count(*) FROM source_value_extractions WHERE updated_by_session = 'session_2026-12-25-repair-run-9-to-13' GROUP BY 1`.
