# Quality control of research run 26 (a Japanese ordinance, a guide for wheelchair housing, a hearing test), 2026-12-26

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward once the answers are worked out again and another instance has read the rows in `work/qc_rows.json`.

**The eleven answers on ramp slope and door width are withdrawn on the scratch copy at this moment.** `recompute.py open before_2.json` was run, because figures of ramp slope changed. The author has to run `recompute.py close before_2.json` with an output file. On a trial copy I worked out the four answers on slope: at most 5 %, the same mark and state as before. The seven on door width were not tried; no figure of door width was changed.

The gravest fault corrected: the slope of a movable ramp into a train (8 %) counted among the figures that govern ramps at buildings.

## Decisions

| Finding | Decision | What was done |
|---|---|---|
| 1096 Door width with 900 mm as least and most | In part | The drawing was looked at: 0.9 m at the open door, neither "at least" nor "at most". The figure is right as exact. The software makes a most value of it: GAP-1138, registered again. |
| 1097 Reason that names three causes | In part | True, and a fault of the software; registered. For the four sources the cause is the tier alone. |
| 1098 Figures taken from rules | Rejected | All four are typed as OD-180 asks. The mark of the 5 % rests on extraction 94, a demand in the organisation's own name. No mark would change. |
| 1099 Slope for people limited by effort | Answer stands, words mended | The Swedish paragraph says that 1:12 takes strength in the arms. Those words now stand as the reason for the group (94, 447). |
| 1100 Hand change of the mark on 97 and 99 | Rejected | As 1050, 1063 and 1078: every source that governs is verified. |
| 1101 A figure of another thing | In part | 4552 withdrawn and written again as 8419, under "ramp". 1848 and 1849 stay: their settings name the limit of 100 cm. |
| 1102 Bibliography of REF-01250 | Accepted | The PubMed Central number was written by hand (no verb does it; logged). The note on search 668 now says 2015. |

## Grades

- **REF-01250, tier 1, holds.** The same people were tested in both rooms, in a balanced order. It tests a way of testing hearing, not a building; GAP-1227 says so.
- **REF-01251, grey, tier 3, holds.** It was compiled by the therapists of a city council, not by a professional body, and it names no study.

## Found by me

- **The same sentence held twice.** Extraction 24 and extraction 8188 were both the 1:15 of article 11 of the Japanese ordinance. 24 is withdrawn; 8188 carries the groups.
- **The match of REF-01250 with deaf people was graded exact.** Its own note says that people who sign and people with implants were not tested. Now partial, as for the like tests, and the 18 hearing people are no longer counted in the sample (28).
- Tie 1053 now points to the figure of 1500 mm it speaks of (8198). Tie 1068 no longer says that the guide had a sample of its own.
- "Spy hole viewers" is wider than "wide angle viewers", not the same.
- Two groups added: steadiness for the slip-resistant ramp (8222), effort for the riser of steps outdoors (8180), as for the riser indoors.
- **Article 18 of the ordinance needs no row.** It changes no figure. For buildings the law obliges, it narrows paragraph 3 of article 7 to lifts used mainly by old or disabled people; lifts for the general public there come under paragraphs 4 and 5. The note on the reading says so now.
- **The 1200 mm for a main entrance is not the same case as the 900 mm.** One is the main entrance of a building, the other the door of a toilet. It is rightly held beside the answer.

## What I read

| Part | Read |
|---|---|
| A | Not repeated in full. The governing figures of the live answers 91, 94 and 97 to 100, and the sources of the disputed ones: the Norwegian drawing and the Swedish paragraph. Specifications 29 to 39 I did not open; the critic read them. |
| B, run 25 | Its second and third migrations whole. Its first: a count of all changes, and the changes to existing rows, long cells cut short; the lists of figures and the register rows were not read. Its report and hand changes: read. Its `qc_apply.py`: the beginning and the end. Its `answers_compared_d.txt`: not read. No fault found. |
| REF-00991 | All live rows with their English (long ones cut short) against the ordinance, articles 2 to 16 and 18. No wrong figure found. |
| REF-01251 | All live rows against the wording recorded, long quotes cut short; a few figures searched for in the saved text. Page images not opened. |
| REF-01250 | The figures 1.48, 4.17, 1.8 and 0.8 dB against the saved article: right. |
| Alias types, adjudications, the ties of this run, the four new terms, the two new gaps, GAP-1217, candidate notes, population grades, reasons of context links, searches 665 to 672 | All, as stored. The saved search lists were not opened. |
| Harm marks | On the rows of both English sources: they hold. |
| The three hand changes, `answers_compared.txt`, `reader-faults.md` | Whole. The three faults left standing are rightly left. |

No test suites were run. The foreign keys hold.

## Still open

- The author: work the answers out again, and have the rows in `work/qc_rows.json` read.
- Extraction 7502 names no country (Spain); its neighbour 101 does. Left, since it changes nothing shown.
- Candidate 911 is very likely the reviewed article of REF-01194, as its note says: both have the same comparison group (17 people, mean age 26.7) and come from Frankfurt. To be settled when it is admitted.
- For the owner: nothing new.
