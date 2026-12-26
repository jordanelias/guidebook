# Quality control of research run 28 (the Belgian design guide for accessible buildings), 2026-12-26

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward once another instance has read the figures in `work/qc_rows.json` and the author has worked out the answers again. No figure was found wrong. The gravest fault corrected: the American study of wheelchairs again stood as the source behind things it never looked at, such as slots in a drain and the slope of a shower floor. It is the fault that was corrected in run 27.

The answers on ramp slope, turning circle, contrast, door width and threshold height are withdrawn on the scratch copy, as I found them.

## Decisions

| Finding | Decision | What was done |
|---|---|---|
| 1152 American study in run 27 | Accepted in part | The sentence of 8431 names wheelchairs itself, and its groups now rest on that word. 8479 has a reason of its own. 8710 is about reach, which the study measured, and stays. The links without a source are weaker, not false. |
| 1153 More movement space is better | Accepted in part | The direction stands. Its reason no longer says "more room serves more people"; it names what the guide says for each group, and its two reservations. |
| 1154 The five associations | Accepted | Credited as contributors, described in the collective's own words. |
| 1155 Tier 2 (held back for the owner) | Tier 2 holds | See below. |
| 1156 The Dutch is a translation | Accepted | Said in the note on the source and in the note on the reading. |
| 1157 Four alias types | Accepted for three | "Vrije ruimte" and "strapontijnen" are now broader, "brandweerliften" narrower. "Evacuatieroute" stays broader. |
| 1160 Reason in the log of run 27 | True, nothing to change | The page does use "betreffende" once, in an article of its own. The title is that of its heading and holds. |
| 1161 REF-01004 | Accepted | The record says that the Internet Archive could not be asked from here. |
| 1162 Eight or fourteen conditions | No fault in the data | Six start from slopes withdrawn before the first migration; the eight live ones hold. |

What the critic found to hold (1158, 1159, 1163 to 1166) I also accept. Of the two it did not reach: 1167, I read all 85 relations beside their figures, long quotations cut short, and found no wrong one; 1168, run 27 searched for users' own organisations, for reviews of research and for occupational therapists before anything was admitted, so the order was kept.

## Grades

- **Tier 2 holds.** The guide is published by the collective, whose 19 members represent the different kinds of disability; Ligue Braille, Inclusion and Spina Bifida are among them. The owner's answers put the work of such an organisation at tier 2 (OD-175, OD-176, and the answer of 2026-12-07). That some members are bureaus for access does not change who issues it. Nothing in it makes it disabled people's own work: no user is said to have been asked.
- **PROXY holds for every group.** Nobody was tested or asked, by the foreword and by the page of credits.

## The two directions

- **Movement space (48): holds.** The guide lists more room as a need of wheelchair users (page 13), people who walk with an aid (14) and people who see little or nothing (16, 17). Every held limit on this quantity that has a side is a least one, and no source held asks for less of it. Two held statements come near and are about other things: some autistic people do not want too large a home (1424), and large spaces may need sound or other guidance for blind people (1569).
- **Parking bay (96): holds**, for wheelchair users, as the guide says it: wider or longer.

## Found by me

- Seven figures of this run named the American study for something it did not measure: 8755, 8869, 8808, 8867, 8900, 8901 and 8904. Corrected.
- Ready-made reasons that did not fit their sentence. "A person who uses a wheelchair cannot get past it" stood under a sentence on unclear rules, under mirrors, a view, a parking distance and a door that opens outwards. Corrected in 8722, 8723, 8758, 8780, 8793, 8794, 8878, 8879, 8892, 8897, 8898, 8927 and 9113. So were 8771 (seeing a screen, not reaching it) and 9155 (an alarm that shakes, not only shows). Other rows carry the same stock sentence where it is loose but true.
- 9114 (soap dispenser) had the fault that its sister 9115 was corrected for. Corrected, and to be read again.
- When who stood behind the guide is corrected, the software puts the whole account of the change into the note on the mismatch, twelve times. It is the kind of fault run 27 registered for reasons of links.
- **No new figure is the same case as an answer.** I agree with the author. The 95 cm is for entrance doors and emergency exits; the guide itself asks for 85 cm inside. Its turning circle of 150 cm is smaller than the answer, and its slope of 5 percent is the answer.

## What I read

| Part | Read |
|---|---|
| The run's 483 live figures | All, with setting, groups and English; long texts cut short. |
| Against the guide | Printed pages 38, 51, 55, 58, 60, 65, 66, 67, 71, 101, 102, 130, 143, 146 and 147 beside their figures, about 90 figures and their English. They hold, but for 9114. |
| Contrast (9232, 9233) | Held in words for a true reason: page 130 explains its 70 percent as a share of one colour's reflectance in the other's. The table of colours was not looked at as an image. |
| Alias types, adjudications, relations, gaps, harm marks, `reader-faults.md`, `answers_compared.txt` | All. The faults left standing are rightly left. |
| 9115, 9234, 9235 | Their settings now say what pages 147, 109 and 40 say. All three stay preliminary. |
| Title in English | Reviewed: "Design guide for accessible buildings". |
| Part A | `fix5.py`: the reason for people who cannot walk up a ramp is in the Flemish report's own words; the other changes do what they say. `answers_compared_2.txt` whole. Of the first migration every change to an existing row, long cells cut short; new rows by count. The second only closes the pass. No fault found but 1152. |

No test suites were run. The foreign keys hold.

## Still open

- The author: have `work/qc_rows.json` read, then work out the answers again. The figures there whose groups changed keep the mark "verified" until then; only 9114 went back by itself.
- The author: the guide prints a contact address on its page of credits, and my output showed it. Mask it before my transcript is kept.
- REF-01004 reads "captured" beside "paywalled". I did not trace who set the former.
- The word "strapontijnen" stays under a term for toilet seats until a verb can move it (registered).
- For the owner: nothing that must be answered.
