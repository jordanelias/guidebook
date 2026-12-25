# Audit of the research runs of 23 to 25 December 2026

For the owner. Written 2026-12-25, revised after two critics traced the plan against the code (`CRITIC.md`).
The plan is `PLAN.md`; the reconciliation is `handshake.json`.

## The outcome

Fourteen research runs and their repair sessions left 913 recorded items: register rows, hand edits, critics'
findings and errors. With 16 more found in the session records, all 929 are placed under 14 causes.

Nothing found is a fabricated source or an invented figure. The same kinds of fault came back in every run
although each was "repaired", and one reason outweighs the rest: **each run writes its own loading script, and
that script, not the reader, decided cells that need judgment.**

The critics found the first plan not ready, and they were right: it asked you again about something you had
already answered, and several changes could have put wrong labels, titles or translations on main to save time.
Those are dropped. What remains is smaller: instruction edits, one standing brief for the second reader, your
answer of 6 December applied, and a few small edits inside existing functions. No table, command, check or
script is added. The database file and its schema are not touched.

**One hazard is not fixed by this plan** (finding 4 below).

## What was found, worst first

**1. A script decided what a reader should have judged.** A figure needs twenty or more fields and a run records
200 to 600 figures in under an hour, so each run writes about a thousand lines of loading script, copied from the
last. That script filled in, by one constant for every row: whose figure it is (so a standard's figure was counted
again as the organisation's own voice), how it was measured and which group it concerns. *Checked by* reading the
scripts of runs 9, 10 and 14 and counting the cells later changed by hand: 58 and 25 for whose figure it is,
15 for the measurement. Change: the instruction says these cells are written per row by whoever read the passage,
and the second reader is now asked about each of them. It remains an instruction; its effect shows only after five more runs.

**2. Your answer on figures with no group was never applied.** On 6 December you answered "Yes, accept a figure
with no lens": the recording tool stops refusing, and judgment adds the groups later. The tool still refuses, and
that refusal is part of why scripts attach a group to everything: 8,735 group links rest on "context". Change:
the refusal is removed; a wrong group can be withdrawn even when it is the only one; figures still without a
group are listed where judgment works and checked by the second reader. Nothing blocks a merge over them, since
that would bring the pressure back. The mapping from a design domain to groups is not ruled and not touched.

**3. Quotes were cut at page breaks and lost the deciding words.** The saved text of a PDF carries a mark between
pages, and the check that a quote is in the source treated the mark as text. A duty to provide braille was lost
in one case. Change: the tool's own page marks are ignored. This fixes a plain page break only; where a page
number and running head stand between the halves (one German clause), the sentence still cannot be quoted whole.

**4. A run's copy of the database can undo someone else's correction. Not fixed.** A run works on a copy taken at
its start; its capture writes the copy's values without saying what they replace. The first plan's guard was
tested by a critic and caught one of four ways this happens, and could let a session undo its own repair. It is
dropped. A real fix changes the form of every migration and needs its own design. Until then the protection is
the rule already in force: repairs are merged between runs, not during one. No undone correction was found, and
none was searched for.

**5. The second reading differed in every run, and "verified" could outlive a change.** Only three runs kept
their reader's brief and no two agree; none asked whether a sentence reports harm. A figure is marked verified on
a report naming its row number, so one corrected after the reading could keep the mark. No case was found (run 14
compared all 245 by hand). Change: one standing brief; the mark is given only if the row still equals what the
reader was shown.

**6. Repairs reach main without a second look.** Each run's critic is pointed at "the previous run's repairs" by
a query that finds one repair in three and cannot find the three sessions that recorded no critic at all (76
cells by hand in one). Fourteen findings were faults in earlier repairs. Change: the query lists everything
written since the last run began.

**7. Corrections by hand.** 744 cells were changed by hand in these three days, all logged as you asked. Most
were cells no tool could correct. Repair sessions added tools as they went; the count per run went from 108 in
the first to 5 in the last, unevenly (runs 4 and 10 had 7 and 8, with 33 to 40 in the runs after them). No
change: titles, publishers and an alias's term or note stay logged hand fixes. The critics showed that a tool
for them would accept a wrong title, lose its reviewed translation, or lose an alias's record of where it came from.

**8. The problem register misleads.** It ranks by occurrences, so a script repeating one mistake 145 times in
eight seconds outranks a problem met in fifteen sessions, and it hides 29 problems closed as "the tool was right"
that have come back 320 times. Change: it lists by sessions and shows anything that recurs.

**9. Tools that cost time, and instructions that contradict.** A candidate's topic is asked for though its
search holds it; filing a gap names one clashing gap at a time; the pipeline skill says never fix by hand while
your rulings allow a logged fix. Each is a few lines.

## Where the two directions of audit disagreed

- **One shared loading script?** Top-down proposed it; item-by-item advised against. Not for now: the shared part
  would be forty lines carrying none of the faulty constants.
- **Does the register show a closed problem that recurs?** Item-by-item assumed yes. Top-down was right: only
  those closed as fixed.

## What the critics changed

Dropped: reading "1m30" as one number in the translation check (it failed twelve correct, reviewed translations);
labels derived for a new source (they named the wrong country); correcting titles by tool; a rule that "fixed"
must name a commit (a problem fixed in the data has none); a wider grading gate (the engine already down-weights
a group with no grade); the stale-copy guard; the sentences limiting the Internet Archive to one attempt, which
would have changed your rule before you answered.

## Your earlier answers not yet carried out

Restored to the ledger today; besides the one applied here, still not done in the repository: the session
record no longer required for every session; retiring the `multilingual-research`,
`functional-deficit-researcher` and `session-consolidator` skills; deleting the owner browser,
`scripts/bootstrap.sh`, `references/fdr/` and the prior-version files; citation mining at depth 1;
`doctrine_recheck` demoted. Listed in `PLAN.md` (c), not planned. No change here adds work one of them removed.

## Questions for you

OD-177 to OD-182, on how reports, position statements and surveys are graded, are still open. New (the cautious
choice is taken meanwhile):

- **OD-184** How many statements may one run record? Runs have grown to 616 while the critic's sample has not.
- **OD-185** May a topic count as done while leads found for it are unread? 453 wait, against 62 admitted.
- **OD-186** Figures in units the vocabulary lacks sit in the words of gaps. May a run add a unit, or will you
  approve lists?
- **OD-187** May a statement about a provision be marked verified? None can today; 1,759 are preliminary.
- **OD-188** Two sentences of `CLAUDE.md`: the stop-hook script the permission check always refuses, and the
  Internet Archive, where 23 fetches failed and none succeeded.

## What was not verified

- The critics applied the code changes to a copy twice and ran the tests; the last corrections and the
  rewritten tests have been run by no one.
- One test file has two failures on untouched code, not from this plan.
- Whether a correction was in fact undone by a stale copy was not searched for.
- Whether your answers of 6 December on markers (OD-92, OD-99, OD-100) are applied in the engine was not checked.
- Research run 15 merged afterwards. It was read for new problems (none needs a change now; `PLAN.md` lists
  them) but not audited, and the counts above were taken before it.
