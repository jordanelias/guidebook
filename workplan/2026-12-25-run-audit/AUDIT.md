# Audit of the research runs of 23 to 25 December 2026

For the owner. Written 2026-12-25. The plan of changes is `PLAN.md`; the reconciliation is `handshake.json`.

## The outcome

Fourteen research runs and their repair sessions left 913 recorded items: register rows, hand edits, critics'
findings and errors. With 16 more found in the session records, all 929 are placed under 14 causes. Eight lead to changes, one waits on you, one is mostly the ordinary work of readers, and four need nothing.

Nothing found is a fabricated source or an invented figure. The same kinds of fault came back in every run
although each was "repaired", and one reason outweighs the rest: **each run writes its own loading script, and
that script, not the reader, decided the judged cells.**

The changes are three sets of instruction edits and ten small edits inside existing functions. No table, command,
check or script is added; one file is, a standing brief for the second reader. The database file and its schema are
not touched, so the live run is not disturbed.

## What was found, worst first

**1. A script decided what a reader should have judged.** A figure needs twenty or more fields and a run records
200 to 600 figures in under an hour, so each run writes about a thousand lines of loading script, copied from the
last run. That script filled in, by one constant for every row: whose figure it is (so a standard's figure was
counted again as the organisation's own voice), how it was measured, which group it concerns, and what kind of
synonym a word is. The critic then found these a sample at a time, after the rows were committed. *Checked by*
reading the scripts of runs 9, 10 and 14, and counting the cells later changed by hand: 58, 25, 43 and 15 for
those four kinds. Change: the run instruction says these cells are written per row by whoever read the passage,
a script never steps round a tool, and the first row is tried before the rest.

**2. Quotes were cut at page breaks and lost the deciding words.** The saved text of a PDF carries a mark between
pages, and the check that a quote is in the source treated the mark as part of the text. A sentence that crosses a
page could not be quoted, so it was cut: a duty to provide braille was lost in one case. *Checked by* running the
comparison on a sentence with and without the mark. Change: one line; the tool's own page marks are ignored.

**3. The second reading was different in every run, and "verified" could outlive a change.** Only three runs kept
their reader's brief and no two agree; none asked whether a sentence reports harm; readers' lists of missing
statements were applied in part. A figure is marked verified on a report that names its row number, so one
corrected after the reading could keep the mark. No case of that was found (run 14 compared all 245 by hand).
Change: one standing brief; the mark is given only if the row still equals what the reader was shown.

**4. A run's copy of the database can undo someone else's correction.** A run works on a copy taken at its start.
If a repair is merged meanwhile, the run's capture writes the old value back, and the check that guards this
compares row counts only. Repairs were merged between runs on both days. No undone correction was found, and none
was searched for. *Checked by* reading the capture code. Change: the capture refuses when main has moved.

**5. Repairs reach main without a second look.** Each run's critic is told to read "the previous run's repairs" by
a query that only finds research runs; a repair session's work is missed unless someone remembers. Fourteen
findings were faults in earlier repairs. *Checked by* running the query. Change: the query
takes in everything since the last run's critic, and what the critic does not reach is listed in the record for
the next one.

**6. Corrections by hand.** 847 cells were changed by hand, all logged as you asked. Most were cells no tool could
correct. Repair sessions added tools as they went, and the number fell from as many as 108 in a run
to 5 in the last. *Checked by* counting the hand-fix log by session and by cell. Change: the handful of cells still
corrected by hand that no tool verifies are added, each with a guard (a title only if it is printed in the logged
file; an alias moved only to the term its phrase was judged to name).

**7. The problem register misleads.** It ranks by occurrences, so a script repeating one mistake 145 times in
eight seconds outranks a problem met in fifteen sessions. It hides 29 problems closed as "the tool was right"
that have come back 320 times. Fifty-eight rows are marked fixed with nothing fixed. *Checked by* queries. Change: it lists by sessions, shows anything that recurs, and
"fixed" must name the change.

**8. Tools that cost time and protect nothing.** A candidate's topic is asked for though its search holds it;
filing a gap names one clashing gap at a time; a new source on a topic with mixed labels is refused, then labelled
by a made-up value; a French "1m30" is refused in translation though accepted as a figure. Each is a few lines.

**9. Instructions that contradict.** The pipeline skill says never fix by hand; the run instruction and your
rulings allow a logged fix. Notes were written from the search tool's own summary, which is saved nowhere. Both
are corrected.

## Where the two directions of audit disagreed

- **One shared loading script?** Top-down proposed it; item-by-item advised against. Not for now: the shared part
  would be forty lines carrying none of the faulty constants, and nothing would make a run use it. The instruction
  is tried first, with a measure that says when to revisit.
- **Critic before the first commit?** Top-down only. Not taken: a wrong row can be withdrawn and rewritten after
  the commit as before it.
- **Does the register show a closed problem that recurs?** Item-by-item assumed yes. It shows only those closed
  as fixed. Top-down was right.
- **Are the repairs read?** Item-by-item took the routine's word. The query cannot find a repair session.
  Top-down was right.
- **A number with no unit.** Top-down would file it as a statement about a provision. Not taken: the glossary
  leaves that open for you.
- **Three items set aside as one-off are real**: the page-break quote, a gap never offered again once its topic
  is done, and the row you marked mission critical on 28 November (groups following from a domain), which no run
  met and is yours to schedule.
- **One proposed fix was wrong** (a wider pattern for a commit id would pass a value another check cannot
  match). Dropped.
- **The group defaults** ("typically concerns wheelchair users") are your worked default of 14 November and
  stay; the fault was applying them with no reader judging the row.

## What will not change

No shared loading script; critic and commit keep their order; no new command for units, for changing a quote, or
for who reviewed a translation; the empty gap-mining table stays until the next schema change. See "Not done, and
why" in `PLAN.md`.

## Questions for you

OD-177 to OD-182, on how reports, position statements and surveys are graded, are still open and decide the
markers of the sources under eleven withheld findings. New (the cautious choice is taken meanwhile):

- **OD-183** How many statements may one run record? Runs have grown to 616 while the critic's sample has not.
- **OD-184** May a topic count as done while leads found for it are unread? 453 wait, against 62 admitted.
- **OD-185** Figures in units the vocabulary lacks sit in the words of gaps. May a run add a unit, or will you
  approve lists?
- **OD-186** May a statement about a provision be marked verified? None can today; 1,759 are preliminary.
- **OD-187** Two sentences of `CLAUDE.md`: the stop-hook script the permission check always refuses, and the
  Internet Archive, which the routine cannot reach.

## What was not verified

- No test or check was run and no change was made or tried. A separate critic traces the plan against the code next.
- The loading scripts were read, not run. The network was not tested: the Internet Archive finding rests on 28
  logged failures.
- Whether a correction was in fact undone by a stale copy was not searched for.
- This step read the four passes in full and re-read singly only the items a planned change rests on.
- Research run 15 was at work throughout and is not covered.
- Whether the instruction changes work can be read only after five more runs.
