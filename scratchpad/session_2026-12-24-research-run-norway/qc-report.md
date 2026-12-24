# Quality control of research run 6 (Norway), 2026-12-24

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below. Every value, unit, comparator and quote that was read is right. The main faults: three measures of the Norwegian booklet stood as the association's own although a standard or a SINTEF sheet has them too; three links said the opposite of what the booklet asks; and some statements of the sources had no row. All 16 confirmed findings of the critic are accepted, three of them only in part.

## What was checked

- REF-01156 (booklet on toilets and bathrooms): the whole text, the two pages of drawings, and all its rows.
- REF-01155 (checklist of the association of the deaf): the whole text and all its rows.
- REF-01105 (six people in lifetime homes): pages 1 to 20 with the tables, but for part of pages 4 and 5 (background and method), without the reference list, and all its rows.
- Every quote was looked for by script on the page it names. All are there. The only differences are hyphens at line ends and the three measures read from drawings.
- All numerical rows, by hand, against the text and the drawings.
- The English of all Norwegian rows. Three texts were wrong or too sure (1645, 1764, 1780).
- The three population grades stand. Both hand fixes of the run are right.
- The label of every link to something that falls short. Nine were in our words and not the source's.
- The French figures of finding 605, in the saved text of the rules.

## The findings

| Finding | Decision | What was done |
|---|---|---|
| 604 the booklet's measures | accepted | 0.85 m, 0.48 to 0.50 m and 0.8 m now name the document that has the same measure, and count for no voice of their own. The documents themselves are not held |
| 605 figures of REF-01147 | accepted | Four rows have the French rule or the state's guide as their root. The rule's 0.30, 0.60 and 0.70 m for feet and knees are now rows (1811 to 1813) |
| 606 the search behind the booklet | accepted | Candidate and admission moved to search 461 |
| 608 copies read before they were logged | accepted | The six files are the same bytes as the logged ones. The notes name the web page and the leaflet that are not in the log |
| 609 notes without a saved ground | accepted | The words come from the search tool's written answers, which are in the transcript and agree. The notes now say so |
| 610 rows under a wrong term | accepted but for one | Six rows written again (1817 to 1822). The door that opens outward stays: the project files that half of the term there already |
| 611 general words as synonyms, definitions that add reasons | accepted | 13 forms retyped, one more moved and retyped, 14 definitions reworded, four scope notes |
| 612 statements without a row | accepted | Ten rows (1823 to 1830, 1832, 1835); the rest in GAP-828 |
| 613 links "exceeds", works repeated | accepted | All three links were wrong. Rows written again (1808 to 1810); seven rows name the work they repeat |
| 614 connection CON-0024 | accepted | Withdrawn and not filed anew, see below |
| 616 bibliography | accepted in part | ISBN entered. The positions do not collide: authors and contributors are numbered apart |
| 619 groups | accepted in part | Mobility added on eight rows and tall people on one. "Blind" stays, since all six people are blind or partially sighted. 26 reasons on the regulation's rows corrected |
| 621 needs without a stated reason | accepted | Withdrawn from three rows |
| 623 harms without a row | accepted | Three rows (1831, 1833, 1834) |
| 625 leavings of the hand fixes | accepted | One definition, three settings and two English texts corrected |
| 626 run 5 details | accepted | Row 1590 corrected; 1620 written again with the mark (1816). Its report should say 59 cells and not 58; a closed record, left as it is |

The smaller points under number 14 of the critic's report have no finding of their own. All were right and are corrected.

## Found besides

- **CON-0024 does not hold.** It said that a corridor of 0.90 m has to widen at a door. The French rule gives the space in front of a door the same width as the corridor, and only the length changes. The note of row 1592 was corrected too.
- Row 1637 (plain floors) had needs for which the guide gives no reason, like the two rows that the critic named.
- Three terms carry a word that the source does not say, or name the opposite of the phrase ("raised" stage, caps "against noise", the toilet used as a store). No verb renames a term; the scope notes explain it.
- The association's larger booklet of 2017 (REF-01157, saved, not admitted) sets the building rules and its own requirements side by side. It lists 1.6 m, 0.85 m, 0.48 to 0.50 m and 0.8 m as its own, beyond the rules, and says that they agree in the main with the standard and the SINTEF sheets.

Counts: 12 rows withdrawn, 28 written (1808 to 1835), of which 6 are not of the run's three sources. 70 cells were changed by hand, each logged with its reason in `spot-repairs.jsonl`; 26 of them are the reasons on the regulation's rows. Eight kinds of problem were added to `issues.jsonl`. Four new terms (TERM-324 to TERM-327).

## Checks

The batch check says COMPLIANT. Translations, relations, aliases, observations and the hand-off shape pass. The metadata check fails on 62 old rows, exactly as on the real database, none of them from this run. No refusal is left open. The 26 new English texts need a second reader: `work/translations_for_review_qc.json` (six are from French).

## Left, and why

- NS 11001-1 and the SINTEF sheets are sold and not held. Other figures of the booklet may stand there too: 1.6 m, 1.5 x 1.8 m, 0.5 m, 0.9 to 1.1 m.
- The rows of REF-01037 are marked preliminary: the passages on the space for feet and knees were read, not the whole rule again.
- The larger booklet of 2017 remains the first Norwegian source to read.

## For the owner

No new question. For OD-178 (is an association's own guide tier 1 or tier 2) this run adds a fact: the Norwegian association says that its requirements build on the building rules and agree in the main with the national standard, and also that its details rest on the experience of members who use wheelchairs.
