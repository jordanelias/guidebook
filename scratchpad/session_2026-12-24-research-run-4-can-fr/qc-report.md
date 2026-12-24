# Quality control of research run 4 (Canada, French), 2026-12-24

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below. The figures it wrote are right. Its faults were in where some figures were filed, in statements left out, in missing marks for harm, and in notes that said more than was known. Of the critic's 18 confirmed findings, 15 are accepted and repaired and 3 are disputed. One finding is the owner's (OD-177, at the end).

## What was checked

- REF-01139 (criteria for blind and partially sighted people): the whole text was read again, and each statement was compared with the rows. The level of every row (minimum or recommended, new buildings or renovation) was compared by a script with the position of the letters M and R on the page. 226 rows matched by script. The other 57 were read one by one: 30 are lines of the lux table, which has no marks, and the rest follow a mark on the page before, sit under a combined mark, or are said in their setting to have none. No level was found wrong except the one the critic named.
- REF-01140 (homes of autistic adults): all 28 rows were read against chapters 3 and 4 and the conclusion. 27 say what the interviews say. One (1092) is the authors' recommendation resting on four other works; its origin is now marked as untraced.
- REF-01141 (occupational therapists' paper): read whole, all seven rows compared.
- Figures: every numerical row of the run was read against the French. For the 180 new rows a script also compared the numbers in the French and the English: no difference.
- Translations: those of the rows read were compared in passing; none was found wrong.

Not reached: chapters 1 and 2 and the annexes of REF-01140 (the rows were checked for having no source there, the review itself was not judged); whether a later edition of REF-01139 exists; the picture-only rows of earlier runs; the outdoor companion of REF-01139. Statements in REF-01140 on neighbourhoods (nearness of shops, transport, density, quiet streets) and on services say nothing on a building and still have no row.

## The findings

| Finding | Decision | What was done |
|---|---|---|
| 537 heights of visual characters | accepted | Ten rows written again under visual character height (1252 to 1261); the French phrase judged again and moved |
| 538 light in lux | accepted | Seven rows withdrawn; 38 written, one value to a row (1277 to 1314), the lighting society's amounts apart, stair and lift lines added |
| 539 tier of REF-01140 | the owner's | OD-177, below. Graded grey, tier 3, meanwhile |
| 540 therapists' paper | accepted for the rows | Six rows say that the paper lists a therapist's tasks (1271 to 1276); the one on contrast withdrawn. The type stays: the tier table names this association |
| 541 grade of the population | accepted | EXACT to PARTIAL |
| 542 note on who is missing | accepted, in part | Reworded. The critic missed that the report does say, on page 29, that nobody lives in a group setting |
| 543 harm marks | accepted | Three rows written again (1265 to 1267); the Quebec code called not sufficient has a row (1268) |
| 544 two older rows | accepted | Written again with the mark (1269, 1270) |
| 545 direction of corridor width | accepted | Unset by hand; parameters 3 and 12 are left, as an open question to the owner covers them |
| 547 types of French phrases | accepted | 22 retyped. Not for "barrier-free path of travel": a barrier-free route is a kind of route |
| 548 REF-00570 | accepted | Both index lookups made again and saved; the note now says what was seen. The mark stays |
| 549 statements with no row | accepted | 100 rows added for REF-01139 (1315 to 1414) and 17 for REF-01140 (1415 to 1431) |
| 550 signs before figures | accepted | 1126 is "at least", 1187 is "about" |
| 554 publisher | accepted for REF-01140 | Emptied by hand. Left for the two Swiss reports, which the federal office put out on its own site |
| 556 wheelchair links | accepted | Six links withdrawn; the cane bars have a row |
| 557 forward citations | accepted | Search for REF-01141 made and logged; the answer for REF-01139 linked; 26 references corrected to 24 |
| 559 order of staging | disputed | True, but no row is wrong and the times are history. The next run should stage first |
| 560 running head in the place of a figure | disputed | Title, sheet, section and page are one place, and the rule on headings asks for it |
| 562 where four corrections stand | disputed | All four stand; only the critic's brief named the wrong file |

From the critic's smaller items: the lift arrival lights have a parameter of their own (1262, 1263); row 1142 no longer claims a level that the sheet does not print (now 1264). The author of candidate 452 is not a guess: the name stands on the first slide of the saved file. The near-alike new terms were left, as each has a different subject. The time for opening a door was left, since the French does not say which time is meant.

## Other corrections

- Four new terms: light reflectance value of a surface, mounting height of a lift arrival signal (both parameters), object detectable with a white cane, and home that its occupant can make their own.
- Thirteen rows of the problem register (GAP-781 to GAP-793) were closed: 12 as right refusals or trials, and GAP-786 as the same problem as GAP-795. GAP-794 and GAP-795 stay open.
- Two connections were filed again (CON-0019, CON-0020), because figures under them were withdrawn.
- Seven cells were changed by hand, each logged in `spot-repairs.jsonl` with its reason: three for corridor width, two for the French phrase, one note, one publisher. Six problems are in `issues.jsonl`.

## Checks

The batch check says COMPLIANT. Relations, aliases, hand-off shape, observations, tiers and the search log pass. No translation of this run is owed. The metadata and citation-mining checks fail, and fail the same way on the copy taken before this work. The 180 new or rewritten English texts need a second reader: `work/translations_for_review_qc.json`.

## Open

- **OD-177.** Is a research report paid for by a government office, with no outside review stated, disabled people's own evidence (tier 1) because two autistic people were on its team of eight, or grey literature (tier 3)? OD-51, OD-146 and D-0178 say that co-production must be named and proven, which it is here, but also that this alone is not enough; OD-172 makes such a report grey; OD-175 lifts only institutes. None says which wins. Until the answer it is grey, which can be undone in one call; the two co-researchers stay credited.
- Amounts of light can be compared only once the owner admits a kind of quantity for them (GAP-447).
- Whether an archived copy of REF-00570 may be fetched (GAP-794).
