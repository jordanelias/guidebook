# Adjudicator's report on research run 37, 27 December 2026

**Verdict: fit to merge once the changed rows have been read again.** The run copied its three sources faithfully: the quotes of all 352 live rows are in the saved texts, letter for letter. The faults lay in what was said around the figures. The corrections are on the scratch copy only (`work/qc_apply.py`, no failures).

## The critic's findings

| Finding | Decision | What was done |
|---|---|---|
| 1354, step height for blind people | In part | See below. The answer stays; its setting and its question were rewritten |
| 1355, at least or exactly | Accepted | Thirteen figures without answers now say "at least" or "at most". Door width (11739) has live answers and was left; GAP-1334 names it |
| 1356, people with dizziness | Accepted | Five ties retired, and a sixth the critic had not named (11580). The one on 11806 was already gone |
| 1357, forward marks | Accepted | Both marks lowered by hand, as no verb does it; logged |
| 1358, value session 4's decisions | Accepted; stays open | A decision cannot be amended. GAP-119, GAP-1383 and GAP-1389 now say what was recorded and not mended |
| 1359, "paywalled" on REF-01003 | Accepted | The cell says that no fetch was made, and why |
| 1360, root in the building code | In part | Root taken off 11756. The mirror (11749) has the same figure in the code |
| 1361, size of lifting platforms | In part | The whole sentence is given. The direction stands |
| 1362, search notes | Accepted | Notes on searches 754 and 756, and GAP-1395 |
| 1363, one reason on many rows | In part | New reasons on 11597 and 11605; two aliases retyped. 11606 and 11607 have live answers and were left. The two "misfiled" rows are where the quantity's definition puts them |

Point 11 of the critic's report has no finding number: the counts in GAP-1392 were replaced by a command. Findings 1364 to 1368 survived and I agree with them. Finding 1369, the harm marks, is answered below.

### Step height (finding 1354)

The critic says the 150 mm is a street figure, and that indoors the handbook only asks for "close to 15 cm". The handbook says more. Its closing table of sizes, under buildings, stairs and ramps, prints "Altura máxima tabica 15 cm" (height of the riser at most 15 cm; PDF page 152). Neither the run nor the critic had seen this. So the 150 mm holds in buildings too, and it serves blind people better than the 180 mm that stood before.

The rule that twice the height and the tread make 62 to 64 cm sets the depth of the tread. It does not loosen the most for the height, so no condition was recorded. The five answers were worked out again: each is the same in every cell (`work/answers_compared_3.txt`).

What a reader was not told is now in the question: the 150 mm holds for streets and buildings, the handbook names no test, and only a step of 150 mm meets the Spanish, Québec and British sources together. The full mark is what the rule gives for two independent guides. Whether the Spanish 15 cm comes from a standard is not known.

## What the critic did not reach

- **Harm marks.** All 28 live rows were read in Spanish and English (the 29th, 11691, was taken back before the critic read). Each sentence states a harm, a danger or something that shuts people out. One label read "these widths"; it now names the widths (relation 1620, row 11798).
- **Search notes 750 to 757.** Compared with their saved lists: right except 754 and 756.
- **Aliases and adjudications.** All 39 and 43 read. "Ancho mínimo de paso libre de obstáculos" is now broader than corridor width, and "Itinerario accesible" narrower than circulation route. An older entry of the same words (lower case, still a synonym) was left.
- **Gaps of this run.** All five read. GAP-1391, on splayed corners, now adds that criteria from Québec for people with a visual impairment ask for right angles too.
- **Notes on readings and mining.** The notes on mining were compared by keyword with the sources, and the names they give are there. The number "some ninety works" was not counted.
- **GAP-1379.** The figure is right. On the page image of report REF-01005 (printed page 52, table 11 B), 65 of 67 went 30 to 40 feet at 1:12, one went 21 to 29 feet and one is missing. No change.
- **The four questions.** The three on step height were rewritten. The one on ramp length says nothing false; its American figures were checked against tables 11 and 12, the others against the rows only.

## Read and not read

Read: the 28 harm rows; 48 further rows drawn at random with their English and settings; the rows of REF-01275 against pages 6 and 7 of the guide, but not their English; the building code's annex on lifts, counters and toilets.

Not read: the other rows of REF-01274 and REF-01276, except that their quotes were matched by program; the drawings; the clause lists; the second readers' files.

## Left open

- Sixteen rows are preliminary and owed a reading by another instance: fifteen changed here, and 11563, left so by the run. `work/qc_rows.json` holds them with nine more whose groups, reasons or labels changed.
- The door width for wheelchair users still shows 900 mm at both ends. The question beside it says that this is not a most value (GAP-1138, GAP-1334).
- The ministry's paper for existing buildings allows ramps of up to 10 m at 10 percent and 15 m at 8 percent. The question on ramp length does not mention this; it is a tolerance and not advice.
- GAP-119 is still the owner's to answer. No new question for the owner arises from this pass.
