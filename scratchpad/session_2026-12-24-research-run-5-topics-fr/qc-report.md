# Quality control of research run 5 (acoustics and circulation geometry, in French), 2026-12-24

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below. Its figures are right; one comparator and one parameter were not. Its main faults: figures of the French rules stood as an association's own, general French words stood as synonyms of narrow terms, and some marks and notes said more than the sources. Of the critic's 16 confirmed findings, 14 are accepted, some in part, and repaired; 2 are rejected. One is left for the owner (OD-178, at the end).

## What was checked

- REF-01147 (memento of an APF France handicap group on building a house): the whole text and all 79 rows, and the drawings of pages 9, 10 and 13. Its wording was compared by script with the French rules of 2017 and 2014 (REF-01037, REF-01038) and the state's guide of 2019 (REF-01030).
- REF-01060 (Carleton report on acoustics): all 56 rows. Chapter 4.5, chapter 6 and the recommendations were read again; the other chapters only around the rows.
- REF-01104 (review on light and colour for autistic people): all 31 rows, against its results section.
- Every numerical row of the run: value, unit, comparator, parameter. A script also compared the numbers in the French and the English; no difference.
- The English of all rows was read beside the French. Only the recess (finding 573) was wrong.
- The four population grades, all 18 hand fixes of the run, and the 38 new terms. The grades stand; one note was corrected. The hand fixes are right. No new term repeats a held one, but "control switches" (TERM-284) is a poor name for a person's own control of the light, and no verb renames it.

## The findings

| Finding | Decision | What was done |
|---|---|---|
| 566 French words as synonyms | accepted | 19 forms retyped; "sols glissants" judged not ours, "dallage qui accroche" takes its place |
| 567 figures of the rules | accepted | 22 rows now have the French rule as their root. The other rows stay the group's own |
| 568 the eleven values like 1m40 | rejected | The values are right and the check was faulty, so writing them by hand and logging them was within section 4 of the plan |
| 569 Ryhl 2013 | accepted | Staged as REF-01154; mining note corrected |
| 570 notes without a saved ground | accepted in part | "By the search page" rests on the search tool's written summary, which is in the transcript and agrees with the notes. Five search notes and GAP-805 now say so. Four candidates no longer claim to have been read |
| 571 edges for "not enough" | accepted | Four rows written again (1599, 1608, 1609, 1611); eight edges corrected in kind |
| 572 harm marks | accepted in part | Five rows written again with the mark (1600 to 1603, 1610). Loud or sudden sound names no thing that falls short, and stays unmarked |
| 573 recess | accepted | No counter in the source. Rows 1604 and 1605 say so; 1606 and 1607 hold what the memento says of the rule |
| 574 figures with no row | accepted | Ten rows (1618 to 1626 and 1629); the rest listed in GAP-803 and GAP-806 |
| 575 grounds of the links | accepted for the clear errors | Three links withdrawn, one note corrected. The warrant by heading stays, as in every run |
| 576 connections | accepted | All three filed anew (CON-0024 to CON-0026) |
| 577 smaller misfilings | accepted but for one | Two rows moved to the colour scheme (1612, 1613), 29 rows name who is restated, one setting corrected. The row on shadow stays: the project files such statements there |
| 578 hand fixes not in the database | accepted | Answered at closing, when the logs are loaded |
| 579 tier of REF-01147 | the owner's | OD-178, below. Tier 2 meanwhile |
| 586 figures of REF-01139 | rejected | All of them are listed in GAP-779, which run 4 filed because no parameter holds them. The critic did not search the gaps |
| 587 harm marks of earlier rows | accepted | Four rows written again (1614 to 1617); two rows for dangers the source states (1627, 1628) |
| 588 lighting society, "doux" | accepted | Fifteen amounts are now the society's claims; the word is now "soft to the touch" |

## Other corrections

- The review also reports a recommendation of bright colours for autistic people who are under-sensitive. It had no row, and stands against the calm scheme for all (1629).
- Row 1583 (a resting place every 10 m) stood under paths that are not ramps. The source speaks of ramps; it is now 1598, under ramp run length, where the same rule is held.
- Row 1591 (2.20 m before a door) said "at least"; the source gives a length and no such word.
- The drawing of page 9 shows an aisle from the state's guide, 0.90 m wide and 1.05 m at floor level. The memento's caption makes cut-off corners of it. GAP-803 says so.
- The meaning of "calm colour scheme" (TERM-155) covered texts only; it now covers rooms, for which it was already used.

Counts: 18 rows withdrawn, 32 written (1598 to 1629); 184 rows of this run are live. 58 cells were changed by hand, each logged in `spot-repairs.jsonl` with its reason; six problems were added to `issues.jsonl`. 39 of the 58 cells only name who is restated.

## Checks

The batch check says COMPLIANT. Relations, observations, hand-off shape, tiers and aliases pass. No translation of this run is owed. The check on readings (verified_scan_integrity) fails on 122 old rows, as many as before this work, none of them from this run. The 27 new English texts need a second reader: `work/translations_for_review_qc.json` (three are from German).

## Not reached

Whether later editions of REF-01147 or REF-01060 exist; the French rule for private houses, which is not held, so that figures of the memento may repeat it without our knowing (the 1.20 m between bed and door, and the 90 cm of a corridor inside a home); the supplementary files of REF-01104. REF-01140 was left as it is (OD-177).

## Open

- **OD-178.** A local group of a disabled people's association wrote its own guide to building a house. Some of its figures repeat the French rules, others go further. Is such a guide disabled people's own evidence (tier 1), or an organisation's guidance (tier 2)? Your answer of 2026-12-07 makes a restated norm tier 2, and covers only figures that the publication attributes to a norm. This one does so for the entrance door and the recess, and says that it does not mean to repeat the rules. OD-51 asks for proof of authorship: the group is named as author, but the guide does not say who its members are. Recommendation: tier 2, as it is filed now, since nothing shows that disabled people wrote it. It can be changed in one call.
