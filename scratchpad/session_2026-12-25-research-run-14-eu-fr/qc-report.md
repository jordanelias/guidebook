# Quality control of research run 14 (European Union in French; the Portuguese decree read whole), 2026-12-25

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below, once another instance has read the 6 new and changed rows. No figure that I read was wrong. The main faults were in what the run wrote around the figures: one connection gave the width of a railway platform as 160 or 180 cm, when both papers mean the free way beside the danger zone, and three notes said that a term has no figure, or is no quantity, when a source of this run gives one. Of the critic's 9 points, 6 are accepted, 2 accepted in part, and 1 disputed.

## Decisions

The number in brackets is the finding in the database.

| Point | Decision | What was done |
|---|---|---|
| 1 Figures held only in words (825) | In part | The 100 m between repeated signs has its own parameter (144) and a figure row (4698); 4622 is withdrawn. The untrue reasons at "low-reflection surface", "time given to cross a street" and "horizontal scrolling speed" are rewritten. The other figures (characters a second, gloss, contrast 0.6, 350 kg, 50 % of light through glass, 0.4 m/s) have no unit or kind in the project; they are named in GAP-980 and GAP-974. The reasons at three other terms stand: those terms are provisions, and the figure beside each is of another quantity. |
| 2 Width of a platform, CON-0063 (826) | Accepted | It now says: two ways of 80 cm or of 90 cm, beside the danger zone. The ramp is said to be measured at the floor (120 cm) or between the rails (160 cm). |
| 3 Conflict on announcements, CONF-0008 (834) | In part | It now says that the source names no conflict and offers one measure for both groups, and that the opposition is our reading. It stays open, because at one fixed level the two needs do pull apart. The access need stays: the vocabulary puts hard of hearing people under it. |
| 4 Footnote 5 (836) | Accepted | Taken out of the list. |
| 5 Eighteen or nineteen results (835) | Accepted | A dated note on search 560 says nineteen. |
| 6 Who was heard on the decree (838) | Accepted | All five notes now say it as the preamble does. |
| 7 Scope of the forum's paper (831) | Disputed | "International" would make the paper tier 4, against the owner's answer to OD-176, by which it is tier 2. REF-01193 is filed the same way. |
| 8 The rule that marks figures as verified (842) | Accepted, open | True of the code and not exploited in this run. Entered in the register for a repair session. |
| 9 Spot repairs that added words (840) | Accepted for one row | Row 33 now holds the source's own words. Rows 37, 40 and 69 say nothing that their quotes do not. |

## My own findings

- **Turning on the spot (CON-0064)** said that a half turn takes less floor than a full one. By the decree's own figures it takes slightly more (1.80 against 1.77 square metres); what is less is the width. Corrected.
- **Stairs with a ramp or lift beside them (4308)** left out two exceptions of the decree: stairs inside a home, and existing schools where neither can be built. Added.
- **Tactile paving (GAP-979)** said that the forum wants nothing else in a floor above 5 mm. It wants that studied, and allows sills up to 1.5 cm. Corrected.
- **Two demands of the forum that no row held:** tactile guidance to and from car parks (4695), and displays that one can come close to and that do not reflect light (4696, 4697).
- **Small things named in GAP-974 and GAP-980 instead of rows:** two other tests for slippery floors; drains, plants and covered ways; the numbers of parking and wheelchair places in larger car parks and halls.

## What was checked

- **The rows changed after the last reader:** ten hold as they stand (4302, 4307, 4482, 4579, 4656, 4668, 4671, 4680, 4693, 4694; `work/qc_read_out.json`). The eleventh, 4308, I changed.
- **By eye, value and setting against the text:** nearly all live rows of the forum's paper, of the railway guide, and of the decree, well over the thirty asked for.
- **The connections, the conflict and the gaps** 933, 974 and 979; the French translations and about 45 Portuguese ones. They hold, but for what is named above.
- **The previous repairs:** 15 of the 45 settings, against the Australian housing standard and the Spanish order. They hold. The harm marks were read against the stored quotes only, not against the whole sources.
- **The readers' lists of missing things:** each item that matters now has a row or is named in a gap.

## Not checked

- The drawings of the decree on the page images; I relied on the second readers for the letters.
- The other 30 settings of the repair, the candidates, the terms one by one, and the figures and tables that GAP-933 cites from the guide's annex.
- No test suites were run. The foreign keys hold on the scratch copy.

## In numbers

- Rows added: 4 (4695 to 4698). Withdrawn: 1 (4622). Changed: 2 (33, 4308). All six are preliminary.
- Changed by hand: 5 cells (three reasons, one origin of a lead, one value), logged in `spot-repairs.jsonl`.

## Still open

- **The six rows** must be read by another instance: `work/qc_rows.json`.
- **Nothing new for the owner.** OD-177 to OD-182 stay open.
