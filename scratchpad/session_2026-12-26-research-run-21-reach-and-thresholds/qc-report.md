# Quality control of research run 21 (reach and thresholds, the Scottish kerb study, and the data steps), 2026-12-26

By an Opus instance that wrote none of the run's first rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below, once another instance has read the 6 rows in `work/qc_rows.json`.

The gravest fault was the critic's first point. The run had recorded that a study confirms the American rule of 457 mm of free wall beside the latch of a recessed door. The study never tried 457 mm. It found a door with 406 mm no harder to go through than one with 800 mm, and its authors concluded from this that the rule is acceptable. With the wrong link the answer for a wheelchair user showed the full mark, ●. Computed again on a copy, it shows the same 457 mm with the empty mark, ○, and says that no study is recorded as confirming it.

Why the cautious side: accessible design is to give a person in a wheelchair the room to reach and work a door. If the mark is too weak, nobody loses room, because the value stays. If it is too strong, a designer may take 457 mm as proven and stop there.

Of the critic's ten sustained findings, 8 are accepted, 1 accepted in part, 1 rejected. Its eleventh point, which stands in its text only, needs no change now.

## Decisions

The number is the finding in the database; the critic's own point is in brackets.

| Finding | Decision | What was done |
|---|---|---|
| 985 "A study confirms the 457 mm" (1) | Accepted | Row 4177 is withdrawn and written again as 7484, without the relation and with the authors' conclusion told as theirs. |
| 986 Shaking grows with the height of the threshold (2) | Accepted | Row 7410 names the earlier study to which the paper credits this. GAP-1096 says that it was not read. |
| 987 The university left out (3) | Accepted | Edinburgh Napier University is credited as a contributor. Authors can be set from a data payload only. |
| 988 Year of the kerb study (4) | Accepted | 2023, the date on the cover, stays, with a note on the final issue of 19 December 2024 and the publisher's page of 9 July 2025. The note of the reading says that the pages are marked restricted and that Transport Scotland has published them. |
| 989 Lead REF-00037 (5) | Accepted | It is another work, and a live lead again. Its wrong DOI has no verb. REF-VERIFIED-003 holds nothing but the DOI and stays retired. |
| 990 GAP-1098 (6) | Accepted | Rewritten: it names what was listed and not read. The report of Scope is staged (candidate 854). The Canadian document did not need staging: it was read before (candidate 86). |
| 991 Year in the note on search 628 (7) | Accepted | The note says that the list gives no year. |
| 992 74 relations marked "unnamed" (8) | In part | Relation 930 falls short of a rule and now says so. For the other 73 the point is rejected, as on run 20: the table has no kind for a kerb or a pothole. |
| 993 Row 4155 "observed" (9) | Accepted | It now says that the figure was stated, not measured. |
| 994 Relation of a withdrawn row (10) | Rejected | No verb withdraws a relation. The engine leaves it out, as the computation for finding 985 showed. |
| (11) Other rows of REF-01139 | No change | The plan ordered five rows first; the others are for a later run. |

## My own findings

- **How much the height of a kerb matters to a blind person.** The study says in one place that the height is of low importance so long as the kerb is found, and in its conclusion that it plays a crucial role for users of a cane. Row 7383 and the conflict on kerbs (CONF-0003) told only the first. Both now tell both.
- **A review and two of its studies are all held.** REF-01239 takes in REF-00979 and REF-00983. What it says on slopes must not be counted as separate support. Filed as GAP-1118 on ramp slope.
- **Row 7457** had no harm mark, though its sentence reports a difficulty for people who move with great difficulty and for people who see very badly. It has one now.
- **Who hears badly.** Table 3-1 counts four people; section 4.5 says that the user of a guide dog wears hearing aids too. The grade for DEAF says so.

## What was checked

- **Rows:** the 114 live rows of the run, read beside pages 24 to 70 and 86 of the kerb study, the results and tables of the review and the text of the conference paper. The counts of studies and people in the settings of the review's rows were counted again from its tables 1 to 5. Apart from the rows above, no fault.
- **D1:** the advisory sentence, in the saved page. It asks for the least slope and names nobody better served by a steeper ramp.
- **D2:** all five rows. The figures are the rules'.
- **D3:** 25 of the 914 rows, drawn by lot: the report named in the row found it right, and the packet it read is equal to the row, groups included. Quote, setting and groups agree. No fault.
- **Grades and who was studied:** all three sources. The ten studies with people without a disability, which the critic did not check, stand in the review (section 3). They hold.
- **Gaps** GAP-1095 to GAP-1098, **aliases** (all nine) and **CONF-0003**. "Standard kerbs" as a wider word for the height of a kerb is loose, but does no harm.
- **Searches 622 to 631:** the notes against the saved lists. Only that of 628 said more than its list. Of 633 to 635, the lists were looked at in part.
- **Run 20's repairs:** the eleven rows whose groups or relations were changed, by their words and grounds. They hold.

## Not checked

- The list of clauses, the notes on topic links and the nine gaps on software, beyond the one corrected.
- Search 632, which looked for the text of one source.
- No test suites were run. The foreign keys hold on the scratch copy, and the check of relations is clean.

## In numbers

- Rows added: 1. Withdrawn: 1. Rows with changed cells or relations: 5. All six live ones are preliminary.
- Gaps added: 1. Candidates added: 1. Cells changed by hand: none.
- Three entries were added to `issues.jsonl`. `work/qc_apply.py` ran again with no failures. No web search was made.

## Still open

- **The 6 rows** must be read by another instance. For 7484 and 4155 the saved text is `retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt`.
- **No question for the owner.**
