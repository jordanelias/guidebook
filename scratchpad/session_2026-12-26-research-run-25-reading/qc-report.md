# Quality control of research run 25 (streets, Japan's order, signals at crossings), 2026-12-26

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below, once the answers on ramp slope and door width are worked out again and another instance has read the twelve rows in `work/qc_rows.json`.

**The eleven answers are withdrawn on the scratch copy at this moment.** `recompute.py open before_4.json` was run, because the grade of REF-01248 is something the answers on slope read. The author has to run `recompute.py close before_4.json`. On a trial copy I worked out six of them (all four on slope; door width for wheelchair users and for blind people): same value, mark and state, and the three slopes of REF-01248 are left out for the same reason as before.

The gravest fault was that grade. The American street guidelines were filed as binding nobody, though two federal bodies had adopted them in 2024.

Of the critic's nine open findings, four are mended (one of them in part) and five are rejected.

## Decisions

| Finding | Decision | What was done |
|---|---|---|
| 1077 Tier of REF-01248 | Accepted | Now a code, tier 6. A note on the source says for whom it binds. GAP-1216, the note on the reading, candidate 886 and row 7808 are put right. |
| 1078 Hand change on answers 57 and 64 | Rejected | As 1050 and 1063: the mark is about the sources that govern the value. The reason in the log is loosely worded; "no source that governs the value is unverified" would be exact. |
| 1079 Hand changes in no table | Rejected | They are filed when the run closes. |
| 1080 Year of REF-01249 | Accepted | The note on the year says that it is inferred, and from what. There was a verb for it (`correct-cell`). |
| 1081 Tier 2 of REF-01249 | Rejected | The grade stands; see "Grades". Its ground is now on the source. |
| 1082 Names of new terms | In part | Two definitions written again. Three names stay, because the tool takes only words of a source; filed as an issue. |
| 1083 Relations 951 and 956 of run 22 | Accepted | Both read "inferred". |
| 1084 Rows 7625 and 7626 of run 22 | Rejected | No quantity exists for a difference in level; one exists for the width of a way. Both are marked as conditions. |
| 1085 Findings on old answers | Rejected | The question lives in GAP-1137, which is open. |

## Grades

- **REF-01248, tier 6.** The guidelines bind for federal buildings and grounds (not those of the housing and defense departments or the postal service) and for new and altered transit stops. The two rules of adoption were not read, nor whether they changed a measure. No adoption for the other streets of cities and states is known here. Tiers 5 and 6 carry the same mark.
- **REF-01249, tier 2.** Guidance that an organisation of blind people publishes under its own name (OD-176, as the ledger reads it for like documents), and it names its studies (OD-181).
- **The committee-assertion kind on REF-01249 is right** where the chapter says what is supposed to be, or speaks for itself: it is the kind for what a body states and does not measure. Where it reports a rule, the row names the rule and not the chapter as origin. One row did both (8044); mended. What it tells of tests done by others is rightly marked untraced.

## Found by me

- **Four ties of REF-01249 named the wrong thing as falling short.** Row 8099 said that the louder ticking tone is not enough; the chapter says that of the spoken countdown and prefers the tone. Rows 8054, 8055 and 8104 named what is wanted instead of what falls short. All four mended.
- Row 8044, as above.

## What I read

| Part | Read |
|---|---|
| Run 22, `091017` | The changes to figures, ties, leads and the note on people: all, long cells cut short. The rows of the Canadian statements (REF-01240, REF-01241): all 39 live, against both saved texts; they hold but for the two ties of 1083. Finnish: the 20 repaired or new rows; the slope, rise, landing and turning-place rows against the decree; they hold. Not read: the lists of figures behind the answers, the gaps the software made, the 21 findings. |
| Run 24, `103621` and `103635` | Whole. |
| Run 24, `103618` | Through its script (`qc_apply.py`), whole, and `answers_compared_2.txt` cut short. Not the lists of figures. |
| This run: REF-00990 | All 72 live rows and their English against the wording recorded; articles 9, 11, 13 to 22, 25 and 26 in the saved order. No fault found. |
| This run: REF-01248 | All 184 rows against the wording recorded; about 30 of them against the saved page as well. No fault found but 7808. |
| This run: REF-01249 | All 37 live rows against the whole chapter. |
| This run: alias types, quantities 155 to 159, the nine new terms | All. The alias types hold. |
| This run: reasons and connection sources of the context links | The list of all reasons with their counts. The two sources stand for what they are used for: reach and space of wheelchair users (REF-00468), effort on slopes (REF-01161). |
| Harm marks | On all rows. The marked rows of this run are all in REF-01249 and are right. |
| Hand changes, `answers_compared.txt`, `answers_compared_b.txt`, `answers_compared_c.txt` | Whole. |
| Rows 7875, 7890, 8041, 8070 | As they stand, against the text: right. |
| `reader-faults.md` | Read. Keeping "works without sight" on 7851 is right: the like rows carry it. |

Not read: the written reasons for each term decision, the clause lists, and the pages of the searches. No test suites were run. The foreign keys hold.

## In numbers

Rows withdrawn or added: none. Cells changed by hand: none. `work/qc_apply.py` ran with no failures.

## Still open

- The author: run `recompute.py close before_4.json`, then have the twelve rows read.
- GAP-1216: the two rules of adoption, and whether city and state streets are bound.
- The chapter says that a long press on the button can give more time to cross (its "Other features"). It has no row of its own; the American guidelines' row 8090 holds the like.
- For the owner, not urgent and not new: whether documents of disability organisations met after OD-176 are tier 2 as well. The ledger assumes yes.
