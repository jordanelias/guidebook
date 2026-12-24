# Quality control of research run 7 (circulation and sound, Norway), 2026-12-24

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below. Every value, unit and quote read is right, and no English text was wrong. The main faults: the report on wheelchair tests was graded too low; the report on sound did not say that the association of hard-of-hearing people helped make it; and what went wrong on the ramp, as well as what hard-of-hearing people find good at home, had no rows. Of the critic's 16 confirmed findings, 14 are accepted, two of them only in part, and two are rejected.

## What was checked

- REF-01161 (wheelchair tests at Gjøvik): the text but for the pages on equipment, the test methods on pages 10 to 14 and most statistical tables; the tables of results, of felt difficulty and risk, and of other countries' rules; one chart; all its rows.
- REF-01162 (sound at home): the text but for parts of the review of studies and the list of references, the charts, and all its rows.
- REF-01106 (hospital in Beijing): the passages behind its rows and its population note, not the whole article again.
- All 104 English texts of the run, against the Norwegian.
- The two cells changed through `correct-cell` (the kind of the word "snusirkel", the ISBN). Both are right.
- What the search tool wrote for each search, against the notes on candidates.

## The findings

| Finding | Decision | What was done |
|---|---|---|
| 627 grade of REF-01161 | accepted | Tier 2, not grey: a laboratory for universal design counts as a disability institute by the recorded reading of OD-175, as REF-00468 did |
| 628 who made REF-01162 | accepted | The association (HLF) and the Institute of Public Health now stand in the source's cells. Still grey |
| 629 harms on the ramp | accepted | 12 rows (1949 to 1960), one of them an old row written again as a harm; GAP-845 |
| 631 reassuring findings on sound | accepted | Six rows (1970 to 1974 and 1976) |
| 632 other countries' rules | accepted in part | Two rows (Danish and Swedish turning circles); the note and GAP-846 corrected. The slopes stay out, because the page that gives them leaves out what the report's own table says |
| 633 notes without a saved ground | accepted | The words agree with the search tool's written answers; 13 notes now say so. One note claimed too much |
| 634 charts looked at | accepted in part | They were, but for two pages, on a sheet kept only in the transcript. The two were looked at now |
| 635 definitions | accepted | Five reworded |
| 636 pages of the tables | accepted | 13 rows, and four places in REF-01162 wrong for the same reason |
| 637 comparator and root | accepted | Rows 1863 and 1853 |
| 640 OD-179 not registered | accepted | The cell states the question in full. The author enters it in the record |
| 642 Steinfeld counted twice | accepted | Row 1898 has the held report as its root |
| 643 who walked the routes | accepted | Population note and two settings |
| 646 order of reading and review | rejected | True, but no cell says otherwise. The second reader's transcript shows that the texts were read before the verdict |
| 647 "exceeds" links of run 6 | rejected | They stand on withdrawn rows, as history. The new rows have none |
| 649 run 6's echo cells | accepted | Five rows: the repeated work is named alone, and the grounds have their own column |

Points outside the findings: 14 is finding 646. Of 15, the page count stays, since the field holds the pages of the file for other reports too; the ISSN was left out, because no verb writes it and a number is not to be entered by hand. 18 is part of 649. 19 (the count of 70 cells and the two words for "stellerom") concerns a closed record and wording that does not mislead; nothing was changed.

## Found besides

- **The 24 m between rests is weaker than the report says.** Its chart of distances shows that one of the two people who drove an all-round manual chair themselves gave up after about 20 m at 1:15. The text does not mention it. The setting of row 1852 and GAP-845 now do. The note of the reading said that all chart data stand in tables; these do not.
- At 1:10, seven of the 16 disabled people did not go the whole way. The five chairs that staff pushed all did.
- **The 160 cm for a chair with an attendant** is a width at which someone felt at considerable or great risk, by the report's own table (rows 1966 and 1967, GAP-844).
- Five rows on doors (1961 to 1965): pain from twisting, the chair jammed in the corridor, poor balance with a rollator, and that the wall beside the door matters little when going through with the swing.
- Two rows on reverberation at home (1977, 1978): what the association itself names as the main problem, and what the firm that measured asks for. One on the kitchen (1975).
- A wish for advice stood under a term about a landlord's leave. It has a term of its own now (TERM-334). "Sound quality of a home" is new too (TERM-333).
- Eight rows of REF-01162 were marked as what respondents found, although they are the authors' advice; three of REF-01106 were marked as measured, although they were said or seen. Marked anew.
- Three figures repeated from British and American studies had Norway as their country.

Counts: two rows withdrawn, 31 written (1949 to 1979), all with English. 47 cells were changed by hand (49 lines in `spot-repairs.jsonl`). Nine kinds of problem are in `issues.jsonl`. Two new terms.

## Checks

The batch check says COMPLIANT. Relations, tiers, observations, aliases and the hand-off shape pass. The check on readings fails on 122 old rows, the same number as before this work, none from this run's sources. No refusal is left open. The 31 new English texts need a second reader: `work/translations_for_review_qc.json`.

## Left, and why

- OD-177 and OD-178 are unanswered, so REF-01140, REF-01147, REF-01155 and REF-01156 were not touched.
- The other report of the Gjøvik laboratory (candidate 534) should be tier 2 for the same reason when it is read.
- How far each person drove at each slope is read off a chart, and therefore stands in a gap and a setting, not in rows.

## For the owner

OD-179: is an inside review by a named colleague, in a project made with a disabled people's organisation, enough to leave the grey grade? REF-01162 is held as grey until then. The association took part in the questions and found the respondents, but no author writes for it.
