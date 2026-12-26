# Quality control of research run 27 (the Flemish rule, homes in Brussels, Changing Places toilets), 2026-12-26

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward once the author has worked out the answers again and another instance has read the four figures in `work/qc_rows.json`. No figure of the run was found wrong. The gravest fault corrected: one American study of wheelchairs was named as the source behind 45 figures on things it never looked at, such as parking, floor slope and edge protection.

**The answers on ramp slope, turning circle, door width and threshold height are withdrawn on the scratch copy**, as I found them.

## Decisions

| Finding | Decision | What was done |
|---|---|---|
| 1130 Ten answers left behind | Accepted | Withdrawn with the others; to be worked out again by the author. |
| 1131 No word on a missing DOI | Accepted | Both sources now say that none is to be had. |
| 1132 One study behind 408 links | Accepted | Read quantity by quantity. 45 figures lost the study and have a reason of their own; one cross slope lost the Norwegian test, which was made on slopes along the way. The study stays where it measured something: floor space, turning, reach, knee room, doors, and by its own words corridors, landings, lifts and counters. |
| 1133 900 mm of a toilet door | Disputed, left | Tried on a trial copy: with a condition the software shows at least 860 mm for wheelchair users, a narrower door. The figure's setting and the question beside the answer both say that it is a toilet door. |
| 1134 Mark emptied by hand | Rejected | As 1050, 1063, 1078 and 1100 (GAP-1144). |
| 1135 What was said of the first searches | Accepted in part | The forum's working paper is now a lead (candidate 938). The note on the Leuven sheet gives the true reason: it holds no measure. |
| 1136 Search for NOOZO | Accepted | The note says that the empty result shows little. |
| 1137 REF-01002 cannot be had | Rejected | It rests on seven routes that failed in September and the owner's ruling of 2026-09-25, not on the new attempt. |
| 1138 Setting of 988 | Accepted | The limits of 20 and of 5 people now stand with the narrowing, not with the 1.00 m. |
| 1139 Half of the American result | Accepted | Question 18 closed; question 21 gives pushing (44 against 6 percent) and pulling (18 against 11). |
| 1140 Title of REF-00995 | Accepted | Title from the saved page, pages emptied, English title written again. By hand: no verb does it (registered). The old title also had a word that the page does not have. |
| 1141 Three alias types | Accepted | All three are now narrower. |
| 1142 Relation 1111 | Accepted | West Flanders has a relation of its own (1116). |

## Grades

- **REF-01252, tier 5, holds.** The Brussels government had it made as the region's common standard, and the region published it. Associations for accessibility wrote it with the public housing bodies. The four wheelchair users are named without a word on what they did, so it cannot count as their own work; they stay credited. The ruling on disability institutes (OD-175) is about reports that such a body publishes itself.
- **REF-01253, tier 5, holds.** Same agency and same kind as the handbook REF-00996; it names no study and no user.

## Found by me

- Two relations (1096, 1106) said that the common standard fell short. The source says that the lack of one did. Corrected.
- "Verticale plateauliften" was entered as the same as platform lifts, which also cover lifts along a stair. Now narrower.
- When the reason of a link is corrected with `correct-cell`, the account of the correction lands in the reason itself. 111 live links carry such text, 31 of them from value session 2. Registered in `issues.jsonl`; not changed.
- **No new figure is the same case as an answer.** I agree with the author. The rim of a shower tray (1 cm) is no threshold in a doorway, and the doors of 95 cm are entrance and terrace doors. The Brussels guide itself asks for 85 cm inside.

## What I read

| Part | Read |
|---|---|
| The run's 283 live figures | All, with setting, groups and English; long quotations cut short. |
| Against the texts | All quotations searched for by program in the saved texts: 276 found. The other 7 are words of the Changing Places drawing; I looked at that page and they are there. Articles 5, 21, 24, 25 and 27 and the report on article 19 read in full beside their rows; page 35 of the Brussels guide looked at. |
| Report from article 19 on | Its opening, and the sentences with measures. The three places where it differs from the rule are told in the note on the reading. |
| Alias types, relations, the two gaps, candidates, searches 673 to 680, harm marks, reasons of context links | All, as stored. The saved search lists were not opened, except for the forum's papers. |
| Adjudications | The seven that do not name a term already held: they hold. The others only through the aliases they led to. |
| `answers_compared.txt`, `reader-faults.md`, the hand changes | Whole. The two changes of the unverified mark are right; the faults left standing are rightly left. |
| Part A | Of the first migration the changes to existing rows, cut short; of the second the start. The four judgments and all open questions on these four quantities. Only question 18 was at fault. I did not check their figures again; the critic did. |
| Part B, run 26 | Of the first migration every change to an existing row, long cells cut short; new rows only by count. The second in outline, its report, hand changes, `qc_apply.py` and `answers_compared_2.txt` whole. Each change is one its report names. Its sources were not opened again. No fault found. |

No test suites were run. The foreign keys hold.

## Still open

- The author: work out all the answers again; have `work/qc_rows.json` read (988, 8560, 8690, 8716). `work/qc_rows_links.json` holds the 46 figures whose reason for a group changed, if these are to be read too.
- The author: my trials left four refusals to be disposed (`correct-source`, `correct-cell`, two of `assess_cell`). The contact address on the Leuven sheet was printed in my output, so mask it before my transcript is kept.
- Finding 1147 (grade of REF-01252) was held back for the owner. In my view the rulings settle it at tier 5.
- For the owner: nothing that must be answered.
