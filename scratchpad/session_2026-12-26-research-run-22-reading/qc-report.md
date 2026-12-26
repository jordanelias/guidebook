# Quality control of research run 22 (reading: the Finnish decree and two statements of the Canadian Association of the Deaf), 2026-12-26

By an Opus instance that wrote none of the run's first rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below, once another instance has read the rows in `work/qc_rows.json`.

The gravest fault was the critic's first point. The Finnish decree allows a ramp of 8 percent only where the whole height difference is at most 1000 mm, and then asks for a level landing after every 500 mm of rise. The three figures stood as if they always held. A designer could have taken 8 percent as Finland's general limit, which is steep for a person who pushes their own wheelchair. Each figure now hangs on its condition.

Of the critic's 14 sustained findings, 9 are accepted, 5 accepted in part, none rejected.

## Decisions

The number is the finding in the database; the critic's own point is in brackets.

| Finding | Decision | What was done |
|---|---|---|
| 1024 Conditions of the decree (1) | Accepted | 7520 (8 %) hangs on a new row, 7625 (at most 1000 mm in all). 250 (500 mm) and 7521 (2000 mm) hang on 7520. The turning place and its interval (7538, 7539) hang on a new row, 7626 (way narrower than 1500 mm). |
| 1025 Connecting source named too widely (2) | Accepted | Even surfaces (7513, 7516) now rest on REF-01237, lift cars (7546, 7547) on REF-01223. Edge protection, the landing between runs and the interval between turning places (7518, 7521, 7539) stand without a source, so they count as thin. The other links stay. |
| 1026 Answers that leave out new figures (3) | Accepted | Worked out again by the author after this. Tried on a copy with these corrections: no shown value, mark or state changes. |
| 1027 Row 7527, space beside the door (4) | In part | The figure stays. Most rules held here measure from the edge of the door; it was the definition of the term that was too narrow. It is rewritten, and a new gap says that the German rows measure from the handle. |
| 1028 Row 1725, seat height (5) | Accepted | See below. |
| 1029 What falls short (6) | Accepted | Relations 947, 950 and 951 now name the rules or requirements, and so does 956, which had the same fault. |
| 1030 Other names of terms (7) | In part | Four types changed (3582 to 3585). The decision on "smoke alarm" stays: it misleads no reader. |
| 1031 DeafBlind people (8) | In part | The paper's title names them and it asks for alerts that are felt, so the links stay. The reasons now say only that; the old ones said that nothing but a felt alert reaches them, which is untrue of many. The need for touch is taken off 7599, 7601 and 7606. |
| 1032 Tier guesses (9) | Accepted | None is guessed on 827, 828 and 856 before they are read. The notes on the first two give OD-181 as the ground. |
| 1033 Rows 4132, 4142, 4250 (10) | Accepted | They now confirm the American standard. The study measured how many of its people reach 1220 mm and work 22 N, so it tried the rule's own figure, which was not so for row 4177 in run 21. |
| 1034 GAP-1090 (11) | Accepted | A note answers what was open. The gap stays closed. |
| 1035 Grade of REF-01240 (13) | Accepted | The note names all whom the statement speaks of. |
| 1036 Harm marks (14) | In part | Set on candidates 761 and 762. No verb sets it on a stored search. |
| 1037 Old wording of section 1 (15) | In part | The clauses are the text of the file read. The setting of 7511 now names the act in force since 1 January 2025. |
| (12) Rows 670 and 671 | No change | The source names the standard for one and not for the other. |
| (16) `data_capture_status` | No change | No verb writes this cell any more. |
| (17) Tier 2 for the two statements | For the owner | See "Still open". |

**Row 1725.** `echo_of` does not name the Norwegian standard any more, and the names are gone from 1726 and 1809 too. The booklet says that its details rest on the experience of members who use wheelchairs, and that its demands agree in the main with the standard. It nowhere says that it took a measure from one. Naming the standard would present the members' experience as a copy of a rule. Calling the figure the association's own would claim more than is known. So the origin stays open, and the notes on 1725 and 1726 tell of the agreement.

## My own findings

- **Row 7512, a way of 1200 mm.** The width was linked to blind people and to people who walk with difficulty, for reasons about a surface that does not slip and is easy to notice. Those links are withdrawn. They stand rightly on 7513, which holds those words.
- **GAP-1149** did not say that two sources held speak of rounded corners, without a measure (REF-00139 and REF-01215). It does now.
- **The amending decree** was saved without the name of its source; entered in `issues.jsonl`.

## What was checked

- **Rows:** value, setting and groups of all live rows of the decree, and the rows of both statements in full, beside the saved texts. No fault but those above.
- **`work/d2.py`:** the rows by their quotes, settings and origins. Only the booklet of REF-01156 was opened again.
- **Grades** of REF-01240 and REF-01241, **gaps** GAP-1147 to GAP-1149, the **other names of terms**, and the **notes on searches 636 to 638** against the saved lists. They hold, apart from what is said above.
- **Software rows closed:** by their text and the list of cells the verbs now reach. They hold.

## Not checked

- The English of the decree's rows was not compared again.
- Value session 1: that its critic's findings are all disposed, and that its answers on ramps and doors come out the same when worked out again. Its migrations were not read line by line.
- No test suites were run. The foreign keys hold on the scratch copy, and the check of relations is clean.

## In numbers

- Rows added: 2, both conditions. Withdrawn: none. Gaps added: 1. Cells changed by hand: none.
- `work/qc_apply.py` ran again with no failures. No web search was made.

## Still open

- **The rows in `work/qc_rows.json`** must be read by another instance, and the English of 7625 and 7626 reviewed.
- **For the owner:** he moved four named documents of disability organisations to tier 2 (OD-176). That later documents of the same kind, such as these two statements, follow is the recorder's reading and was never confirmed. They stay at tier 2 meanwhile.
