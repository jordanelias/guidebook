# Quality control of research run 24 (visual contrast, slope, and the United States in English), 2026-12-26

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below, once the six answers on ramp slope and visual contrast are worked out again and another instance has read the row in `work/qc_rows.json`.

**The six answers are withdrawn on the scratch copy at this moment.** `recompute.py open` was run, because the grade of REF-00530 is something the answers on contrast rest on. The author has to run `recompute.py close`.

The gravest fault was that grade. The one study of how much contrast people with low vision want stood two tiers below a study of the same kind.

Of the critic's ten sustained findings, five are mended (one of them accepted in part), one is accepted and not mended, four are rejected.

## Decisions

| Finding | Decision | What was done |
|---|---|---|
| 1061 Grade of REF-00530 | Accepted | Now high control, tier 1. See "Grades". |
| 1062 No figure of REF-00530 reaches the answer | Rejected | They are findings. The authors say what people preferred, call the aim perhaps over ambitious and leave a minimum to later studies. What they do ask for, "some increase" on 30 percent, is held as a claim (7693). GAP-418 already says that their percent and the points cannot be compared. |
| 1063 Hand change on answer 42 | Rejected | As 1050 in run 23. The mark is about the sources that govern the value shown; 44 and 83 are special cases beside it. The change on 44 is right too. |
| 1064 Figures used before they were read | Accepted, not mended | 44 and 83 are older rows that no second reader has read. They do not change the value shown. |
| 1065 Ties 989 and 1007 | Accepted | Both now read "inferred". Ties 958 and 959 of run 22 had the same fault and are mended. The ties are right. |
| 1066 Swedish depths beside a door | Rejected | The tool refuses a tie that runs both ways, and each depth names its width in its setting. |
| 1067 Contributors and byline of REF-01247 | In part | The warrant now says that the author is taken from the copyright line, and which contributors the guide calls its true authors. The three professionals only thanked for help are not added. |
| 1068 "Older people" in the DeafSpace guide | Accepted | The note now says that the guide defines deafened people in its glossary and does not speak of old people. |
| 1069 Row 7691 | Rejected | It holds what the study found 30 percent to do for people with no or mild impairment, not the rule itself. |
| 1070 Ages in REF-00530 | Accepted | The note on its people now gives both: 87 in the table, 83 in the text. |
| (11) The guide is a draft | Accepted | Said on the source itself now. |

## Grades

The rule: tier 1 is a study that controls the thing under design (`governance/tier-system.md`, section 1). Run 23 applied it to REF-01244, and REF-00985 is graded so.

- **REF-00530 moves to tier 1.** Its authors set the contrast and held light, size and colour the same, with a sighted group in the same study. That the pictures were drawn, on a tablet, and the group small is in the note on its people.
- **What that changes.** On a trial copy all six answers show the same value, mark and state as before: at most 5 percent, and at least 70 points. The basis of the two answers on contrast now reads T1+T2 instead of T2. **This can mislead:** tier 1 enters through three sentences without a figure. The study does not test the 70 points. GAP-418 says so now.
- **REF-01247 stays co-1.** It calls people of the deaf and hard of hearing community its "true authors" and names them; a hearing architect only wrote it down.

## Found by me

- **A benefit marked as a harm.** Row 7727 says that ramps ease conversation and lessen hazards, and carried the mark of a harm, which belongs to stairs (7726). Withdrawn and written again as 7807.
- **A document of the RNIB** on how blind and partially sighted people get around was in the list of search 661 and not among the leads. Added.
- "Horizontal Datum" was entered as another name for any edge that can be followed; it is one kind of it.
- The definition of building vibration left out machines, though the guide's rows on machines stand under it.

## Direction of indoor noise

Lower is better: right. The words stand on printed page 86. I read all live rows on this quantity, and searched the recorded quotes for words such as masking and white noise. None says that more noise serves any group. The absence is only of what is recorded.

## What I read

| Part | Read |
|---|---|
| Run 22, `091041` | Whole, long cells cut short. Holds. |
| Run 22, `091017` | Sampled: ties, leads, names, the changes of figures cut short, `spot-repairs.jsonl` and `answers_compared.txt`. Not the lists of figures behind the answers. Holds but for ties 958 and 959. |
| Run 23, `095112` | All 29 ties. The conditions against the saved texts of Portugal, Spain, the United States and Australia, and in part of Quebec, Korea and Germany. Every condition looked up is in the source. Holds but for ties 989 and 1007. |
| This run: names and their kinds, leads, notes on searches 654 to 662, topic links | Whole. The notes agree with the saved lists. |
| This run: gaps | The four written by hand whole; of the 20 made by the software, a few. |
| REF-00530, REF-00985 | All live rows. REF-00530 against its method, discussion and conclusion; REF-00985 against its results and discussion. |
| REF-01247 | All live rows read; about 25 of them (sections 3.1 to 3.3, 4.3 and 5.1) against the page. |
| `work/links.py`, both hand changes, `answers_compared.txt` | Whole. The links are right: the study tested these very people. |

No test suites were run. The foreign keys hold.

## In numbers

Rows withdrawn: 1. Rows added: 1. Leads added: 1. Cells changed by hand: none. `work/qc_apply.py` ran with no failures.

## Still open

- The author: run `recompute.py close`, then have row 7807 read.
- Figures 44 (REF-01002) and 83 (REF-01019) wait for a second reader.
- Nothing here needs the owner.
