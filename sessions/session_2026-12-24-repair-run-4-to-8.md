# Repair session after research runs 4 to 8

A repair session: no new research and no new source. Tools and rows are in two pull requests, tools first. Figures below describe this session's work; the commands at the end regenerate the counts.

## What was repaired

**Figures a source only repeats (GAP-864).** 78 rows that stood as a source's own claims are reported findings now, each naming the work it repeats; after the critic, 907 went back to a claim and 906 became a finding. Examples: thirteen figures of the Saxon housing survey stand in a table that compares other bodies' values, which only the picture of the page shows; fifteen amounts of light in the Quebec criteria stand under the heading of an American society's standard; fourteen Norwegian figures stand in an excerpt from the building regulation. The set was taken from three sides: rows naming a repeated work, rows with no traced origin, and the wording around every other claim of a source of tier 1 to 3.

**Figures a source takes over from a norm and asks for itself stay its claims,** and the norm is named or pointed at.

**The engine (GAP-872), in part.** A finding that only repeats a rule gives no direction any more. Two of 605 cells change by it on the final rows; rows and engine together change 18. No determination is in force, so nothing published moves. The table is in `scratchpad/session_2026-12-24-repair-run-4-to-8/qc-report.md`.

**Tools.** Verbs now reach what was changed by hand in runs 4 to 8: the work a figure repeats, its origin, how it was measured, its section; the notes on a candidate, a reading, a link, a match, a connection. A wording that the figure does not need is left out instead of refused (57 refusals, the commonest). `1m30` is read as 1.30. A figure read in a picture names that picture. A search plan written through a shell shortcut is recognised, and run 8's check passes. `governance/context-map.yaml` is deleted with its generator and its check: nothing read it, and it went stale with every run.

## Question for the owner

**OD-180: when a source takes a figure from a building rule and asks for it as its own, does the figure show the source's grade or the rule's?** Example: a door threshold of 13 mm, taken from the Quebec code by an institute for blind people, shows a full circle now; read in the code itself it would show the code's weaker mark. The answer "T2" of 2026-12-07 graded such publications and left the origin of their figures open. Recommendation: the rule's grade, unless a study confirms the figure. 44 of 605 cells would change. Until answered nothing is changed. The draft in full is in the report named above; it is not yet in the ledger, which this session was told not to edit. OD-177 to OD-179 are untouched.

## The critic and the adjudication

One critic of another model (adversarial pass 32) sustained fourteen objections and withheld one for the owner. An Opus instance that wrote none of the work rejected one (the Saxon catalogue: its authors do ask for those figures), had four answered in rows and nine in code or documents. It took out half of the engine change, which no ruling settles, and added two figures that the review REF-01058 puts forward itself. No cell was changed by hand. The adjudicator's repairs were not read by a second critic: the next run's critic takes them.

## What is left

- GAP-872, until OD-180 is answered.
- Correcting a setting already filled (GAP-528, the most frequent hand fix still without a verb): the ruling OR-3 allows only an empty one to be filled.
- Seven sources of 2026-12-06 whose saved text is logged under another source's number (GAP-752).
- Whether the German standard gives every figure for which the Saxon rows point at it was not checked.
- Frequent refusals that are right (a reading not recorded first, GAP-481; a clause not given, GAP-476) stay open: the count shows where the instructions invite the mistake.

## Where the counts are

`python3 scripts/db.py issues --open`; `SELECT count(*) FROM source_value_extractions WHERE updated_by_session = 'session_2026-12-24-repair-run-4-to-8'`.
