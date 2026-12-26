# Quality control of research run 18 (European Union, in English), 2026-12-26

By an Opus instance that wrote none of the run's first rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below, once another instance has read the 24 rows in `work/qc_rows.json`. I found no wrong figure. The gravest fault was the critic's first: the German association of blind people stood recorded as finding the standard's minimum reflectance of 0.5 too low, when it says that a keypad does not reach it. The next gravest: 18 rows with the demands of German standards gave the brochure as their origin. They would have carried the brochure's grade and not the standard's. Of the critic's ten findings, 5 are accepted, 3 accepted in part, 2 rejected without a change to the database.

## Decisions

The number is the finding in the database; the critic's own point is in brackets.

| Finding | Decision | What was done |
|---|---|---|
| 920 The keypad that is too dark (1) | Accepted | What falls short is now the keypad's steel plate. That it was measured against the minimum of 0.5 is a relation of its own. |
| 921 Page images not in the commit (2) | Rejected | The fault was real, but the images were committed after the pass. No cell was wrong. |
| 922 The factors in the table on p. 16 (3) | In part | Two new rows (5937, 5938): the lighter surface reflects at least 2.5 or 6 times as much light as the darker. GAP-1041 says how this leads from one scale of contrast to the other, and where it does not. The marking of steps was not missing: rows 5840 and 5810 hold the same 0.4. |
| 923 Demands of a standard under the brochure's name (4) | Accepted, and carried further | The critic named eight DIN 32975 rows and 5840; the fault was in 18 rows. All now name the standard and not the brochure as origin. Ten of them now stand as reports of what the standard asks. |
| 924 Who is credited for the European concept (5) | In part | All 27 members of the supervisory group are credited, not six. The note on people with reduced mobility names the bodies as the document does. The editor stays an author, for want of any other place. |
| 925 Lift and refuge as one term (6) | Accepted | The lift is a lift only. "Safety zones or refuges" is a new term with two rows (5935, 5936); 5792 is withdrawn. |
| 926 Three words said to name a term (7) | Accepted | "Leitsystem" now names wayfinding. The words for serif typefaces and for walking under a stair name no term of ours. |
| 927 Rows read but not marked (8) | Rejected | The tool refuses the mark for a statement on a provision. The owner has allowed it (OD-191); the tool has still to follow. Noted in `issues.jsonl`. |
| 928 Damaged words (9) | Accepted | "Taktil-visuelles" has its hyphen again (row 5934 in place of 5910). The contributor is C. W. Noble, as the document's own list on p. 24 has it. |
| 929 When the brochure was fetched (10) | In part | The date was that of the reading, which is right. The note now adds that the copy is of 2026-12-06. |

## The point withheld for the owner (930): the record settles it

It is not a new question. REF-01230 stays tier 2.

- The owner put the letters, policy statements and methods of disability organisations at tier 2 (OD-176, "Move all four to tier 2"). The ledger reads this as holding for a like document met later. That reading is the recorder's and the owner has not confirmed it.
- OD-181, on statements that name no study, is about professional bodies. Its text says: "Publications of disability organisations are not touched."
- What the page reports from EN 17210 does not gain by this: under OD-180 it carries the standard's grade. Eleven of its 13 rows name the standard. The other two (5795, 5798) are the federation's own words.

## My own findings

- **The rule for the size of letters was held nowhere.** The brochure gives 20 mm per metre of reading distance for DIN 32975. An older row was rightly withdrawn, because it is unclear whether the 20 mm are the type size or the height of a capital letter, but nothing was put in its place. It is now GAP-1044.
- **Four more rows with a standard's contrast demands** (5866, 5870, 5882 and 5885) and two on markings on glass (5857, 5858) had the fault of finding 923. For the last two I compared the text of DIN 18040-1: strips of 8 cm on average, at least 50 per cent filled. It is there.

## What was checked

- **The European concept (REF-01229):** the drawings on PDF p. 15, 19 and 20 against rows 5670 to 5686 and 5715 to 5732. The critic had not read the last two pages. Every measure agrees. The other rows were compared with the text by eye.
- **The federation's page (REF-01230):** all 13 rows against the whole page.
- **The brochure (REF-01069):** its rows against the text of p. 6 to 28, and all its live English translations against the German. None needs a change.
- **Groups:** every link to deaf, short, tall and stout people, to people with intellectual disabilities and to people with dementia. Each rests on its passage or says that it is inferred. The links to blind people and to people with reduced mobility were seen in number only.
- **Words and terms:** all 22 new words with their types, and the five new terms. Only the lift was wrong.
- **Connections** CON-0074 to CON-0077 and the gaps, against the sources: they hold.
- **Grades:** REF-01229 is rightly tier 5. It calls itself a basis for a future standard, and it binds nobody. Disabled people's organisations sat in its group, but it does not say that they wrote it.
- **Earlier sessions:** run 17's two added rows (5656, 5657) and the reasons for the directions of parameters 6, 9 and 68 were read in the database, not against their sources. I saw nothing amiss.

## Not checked

- The twelve searches against their lists, and the candidates and leads, beyond what the critic did.
- The migrations of run 17 and of the directions session row by row.
- No test suites were run. The foreign keys hold on the scratch copy.

## In numbers

- Rows added: 5. Withdrawn: 2. Origin or role changed: 18, all preliminary again. Contributors added: 21.
- 4 cells were changed by hand, each a line in `spot-repairs.jsonl`. Five entries were added to `issues.jsonl`.

## Still open

- **The 24 rows** must be read by another instance, with three new translations (of 5934, 5937 and 5938).
- **Three older rows of the brochure** (403, 405 and 406) still give it as the origin of figures of SIA 500 and DIN 32975. Applying OD-180 to older rows is a task of its own.
- **Refusals:** four trial calls of mine were refused and stand in `refusals.jsonl`, with one more from this script's first runs; they have to be settled before the run is closed.
- **No new question for the owner.**
