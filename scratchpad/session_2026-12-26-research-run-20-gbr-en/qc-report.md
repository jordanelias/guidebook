# Quality control of research run 20 (the Irish guidance on access, and six searches on the United Kingdom), 2026-12-26

By an Opus instance that wrote none of the run's first rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below, once another instance has read the 22 rows in `work/qc_rows.json`.

The gravest fault was one the critic did not see. In the drawing of a toilet for a small home (Diagram 37), 200 mm run from the middle line of the toilet to the washbasin. The row held them as the distance to the side wall, which is 450 mm. A reader would have found a toilet far too close to a wall. The row is withdrawn and the figure stands in GAP-1078.

Of the critic's nine sustained findings, 4 are accepted, 3 accepted in part, 2 rejected.

## Decisions

The number is the finding in the database; the critic's own point is in brackets.

| Finding | Decision | What was done |
|---|---|---|
| 967 Expectations of the searches (1) | Accepted | All six are the words typed before the searches; compared one by one. |
| 968 Depth of a step (2) | In part | "Deeper is better" stands: both reasons the source gives say so, and it gives none for its upper end of 450 mm. The rationale now says that this holds only up to that end. The engine keeps a source's upper end beside its lower one. |
| 969 Saved text of the source (3) | In part | The note of the reading now names what the typed labels leave out. The rail "800 to 1400 mm" is right after all: it starts at 800 mm and is 600 mm long, and Diagram 33 marks its end at 1400 mm. The saved file is not rewritten, because the log holds its checksum. |
| 970 Relations 848 and 858 (4) | Accepted | The first points at the row of the 1800 mm. The second says that the source gives no height. |
| 971 36 relations marked "unnamed" (5) | Rejected | The table has no kind for a thing that the source names without a figure. The label and the words name it. Entered in `issues.jsonl`. |
| 972 GAP-1081 (6) | Accepted | It says that two organisations were named in a search, that only titles and addresses were seen, and which organisations come next. |
| 973 Relation of a withdrawn row (7) | Rejected | It is not shown. No verb withdraws a relation. |
| 974 Tiers guessed for candidates (8) | In part | No verb corrects the guess, and a tier is never changed by hand. The three notes say what is wrong with it. Entered in `issues.jsonl`. |
| 975 "Tip-up seat" (9) | Accepted | Added as a wider word for the fold-down shower seat. |

## My own findings

- **200 mm to the washbasin** (above): row 7366.
- **Groups that rested on words about another fitting:** nine rows read from drawings. A door width, a room size, a free floor and two seat heights rested on "grab rail" or "drop-down rail", a coin slot on the washbasin. Two rows on small homes said that the text names wheelchair users for the figure; the sentence is about the door. All now rest on their own words, or on whom the drawing is for. One headroom had no group and has one now.

## What was checked

- **Pages seen as pictures:** 95, 97, 102, 104, 106, 110, 118, 119, 130, 152, 168 and 169 of the PDF, with the rows read from their drawings: about 65 rows. Apart from row 7366 no figure is wrong.
- **The other rows read from drawings:** against the typed labels only, with their groups.
- **Text:** 42 rows drawn by lot, against their quotes, with setting and groups; the steps outside (pages 42 and 43) against the saved text. No fault.
- **The ground of every group that rests on context, outside the drawings:** read as a list, by reason.
- **Directions:** the contrast of surfaces (parameter 8) and the depth of a step (parameter 70), against the sentences.
- **Gaps:** in GAP-1078 a part of the measures; in GAP-1079 the drawings 31, 36 and 37 and the section that does not exist; in GAP-1080 most of the titles. They hold.
- **Aliases:** the twelve against the definitions of their terms. They hold.
- **Searches:** all six notes against the saved lists. They hold.
- **Run 19's repairs:** the four new translations, right; the note on the Norwegian regulation, read; 14 group links drawn by lot, sound.

## Not checked

- The remaining text rows of the guidance, beyond what the second readers and the critic did.
- The list of clauses, and most of run 19's changed settings.
- No test suites were run. The foreign keys hold on the scratch copy.

## In numbers

- Rows added: none. Withdrawn: 1. Rows with new grounds for their groups: 9. Those and two with corrected relations are preliminary again.
- 3 cells were changed by hand, each a line in `spot-repairs.jsonl`. Three entries were added to `issues.jsonl`.
- `work/qc_apply.py` ran again with no failures. No web search was made.

## Still open

- **The 22 rows** must be read by another instance.
- **Five rows**, three on headroom of 2100 mm (7232, 7242, 7332), one on the ordinary cubicle (6953) and one on the higher counter (7252), carry no group, because the source names nobody there.
- **GAP-1082:** the Irish guidance of 2010 is still not marked as replaced by that of 2022, so one rule counts twice. It needs no ruling, but answers already computed must be made anew with it.
- **My refused calls** stand in `refusals.jsonl` (from 05:49 on) and must be settled before the run is closed.
- **No question for the owner.**
