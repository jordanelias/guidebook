# Quality control of research run 19 (reading run: Norway, Nova Scotia, a wheelchair user's submission), 2026-12-26

By an Opus instance that wrote none of the run's first rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below, once another instance has read the 87 rows in `work/qc_rows.json`. I found no wrong figure and no wrong translation.

The gravest fault was one the critic did not see. The Norwegian regulation says in paragraph 1-3 what "step-free" means: a threshold or difference in level of up to 25 mm. The rows said "step-free", and the one on thresholds said that no height is given. A reader would have taken it for a floor without any edge. The figure now has two rows, and eight rows name it.

Of the critic's twelve sustained findings, 5 are accepted, 5 accepted in part, 2 rejected without a change to the database.

## Decisions

The number is the finding in the database; the critic's own point is in brackets.

| Finding | Decision | What was done |
|---|---|---|
| 943 "Any building in Norway" (1) | Accepted | 34 rows now name the buildings that paragraph 1-2 leaves out: small detached homes and holiday homes, and for ramps also farm buildings. The rule for student homes (a fifth is enough) has a row of its own, 6635. It is not repeated in the rows it cuts. |
| 944 The version read (2) | Accepted | It stands with REF-01233 and REF-01234. GAP-423 and GAP-1057 say that REF-01012 and REF-01083 still lack it. |
| 945 Contrast in words and in numbers (3) | In part | No unit holds a contrast on a scale of 0 to 1 without a formula, so the six figures stay in words. GAP-1041 now names all nine rows. |
| 946 Groups resting on the writer's word for themselves (4) | In part | 25 rows now say that the group is our judgment and why. The row on seat height rests on the words about the seat. In the other two sources the passage names the people and the function goes with them, as in earlier sessions; that stays. The row on tall people already gave its ground as a judgment. |
| 947 The conflict on rails (5) | Accepted | Rewritten: both sides speak for people who are helped. The patient says that rails folded up are in the helper's way; the tribunal says that the toilets stand too far from the walls. It stays under the height of the rail, for want of a closer measure, and says so. |
| 948 Four guides in one cell (6) | Accepted | Each of the three rows now names one origin. The other guides are named in the setting. |
| 949 The tribunal under the writer's name (7) | In part | The reason for the grade said that the writer gives a name; that is corrected, also in the notes on who was heard. Three rows now say that the words are the tribunal's of 2013. Filing the decision as a source of its own needs a new admission: GAP-1060. |
| 951 Aliases (8) | In part | "mellomrepos" is narrower than the landing of a stair, "access aisle" wider than its width. "Repos" stays as a wider word for the landing of a ramp, which is true. Plural names mislead nobody. |
| 952 Distances between and length of rails (9) | Accepted | The definition now admits distances from centre to centre where the row says so; four rows do. The 850 mm have a row as the reach of the rail, 6636. |
| 953 Relations of withdrawn rows (10) | Rejected | They hang on withdrawn rows. No verb withdraws a relation; entered in `issues.jsonl`. |
| 954 The proposal of 2024 (11) | In part | Its address is marked as resolved. It stays open because it was read only in part; its note said so already. |
| 955 The outcome of finding 921 (12) | Rejected | The reason given there is open about the fault. A finding's outcome is never changed by hand. The critic is right that two page images are held, not three. |

Point 13 (rows 6629 and 6631): both settings are corrected and both translations reviewed.

## The point withheld for the owner (950)

It is the question already open as OD-192: may a statement by one disabled person who gives no name count as disabled people's own work? REF-01235 stays grey, tier 3, until he answers. The rule asks that the record name who produced the work, and here nobody is named.

## My own findings

- **What "step-free" means** (above): rows 6633 and 6634. From 20 mm up the edge must be sloped, no steeper than 45 degrees.
- **Homes:** eight rows on homes, seven of them on the bathroom, also left out that holiday homes and small detached homes are not bound.
- **The note of the reading** left out farm buildings, temporary buildings and the change of a room's use. It has them now.

## What was checked

- **Norway, chapter 12 (REF-01233):** all live rows and their translations against each other, with the text of paragraphs 1-2, 1-3, 12-5, 12-11 and 12-13 to 12-15; the ground of every group link.
- **The submission (REF-01235):** all 80 rows, with translations, against the whole text, and the ground of every group link.
- **Nova Scotia (REF-01234):** 33 rows against their quotes, and for the drinking fountains and bottle stations the clause that asks for only one at each place. All hold.
- **The two translated titles:** right, and reviewed.
- **The new words, terms, gaps, the conflict and the three grades of who was heard.** The list of the search for a guide by disabled people (613) names none, by its titles, as its note says.
- **Hand fixes of run 18 the critic had not reached:** the hyphen in "taktil-visuelles" and GAP-1044 on the size of letters agree with the brochure.

## Not checked

- The other rows of Nova Scotia, beyond what the readers and the critic did.
- Five of the six searches against their lists; the leads staged from them.
- No test suites were run. The foreign keys hold on the scratch copy.

## In numbers

- Rows added: 4 (6633 to 6636). Withdrawn: none. Settings rewritten: 47. Figures whose checked cells changed are preliminary again.
- 4 cells were changed by hand, each a line in `spot-repairs.jsonl`. Four entries were added to `issues.jsonl`.

## Still open

- **The 87 rows** must be read by another instance, with the four new translations.
- **Three refused calls** of mine (one trial, two from the script's first run) stand in `refusals.jsonl` and must be settled before the run is closed.
- **No new question for the owner**; OD-192 is his.
