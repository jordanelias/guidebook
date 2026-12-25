# Quality control of research run 15 (French topics; the Danish street handbook read whole), 2026-12-25

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below, once another instance has read the 6 changed rows. No figure that I read was wrong. The main fault was in who asks for what: two demands on stair nosings were credited to the French order of 15 January 2007, which does not contain them, and the height of the handrail was not credited to it, though it does. I opened the order itself to decide this. Of the critic's 10 points, 3 are accepted, 5 accepted in part, 2 disputed.

## Decisions

The number in brackets is the finding in the database.

| Point | Decision | What was done |
|---|---|---|
| 1 Demands credited to the order of 2007 (843) | In part | The order as printed in the official journal, and the ministry's summary of the amended order (June 2024), say nothing of non-slip nosings or of nosings that stand out. Rows 4978 and 5050 no longer name it. The other ten rows are right: their figures are in the order. |
| 2 Grade of the Geneva guide, REF-01207 (844) | In part | It stays tier 2, like the guides of RNIB (REF-01092) and of the Montreal institute for blind people (REF-01139). The owner's answer on institutes does not ask that a body be run by disabled people. The note now says that the grade is our reading, and that the association works for blind people and is not shown to be run by them. |
| 3 "Nothing with measures by wheelchair users", GAP-996 (845) | Accepted | It now names the unread theses, one with 13 users on slopes, and the hospital sheet's remark on 1:12. |
| 4 Height of the handrail (846) | Accepted | The order asks for 0.80 to 1 m. Row 4986 stays the confederation's demand, with the order named. The note on the reading says how the two editions differ. |
| 5 Bibliographic cells of REF-01207 (847) | In part | The ISBN is in its cell and the subtitle in the note. The title is right: the cover shows "Voir+". |
| 6 Author rows and states (848) | Disputed | The whole database holds them this way. |
| 7 One demand under two parameters (853) | Disputed | One passage asks for even paving, the other for even paving free of objects. Nothing counts them as two sources. |
| 8 Loosely filed rows (849) | In part | The settings of 4987, 4989 and 5053 are rewritten. The width of a ramp stays under corridor width, as decided in run 2 (GAP-709). |
| 9 Figures only in the settings (850) | In part | 4.20 m and three steps are conditions and stand where they belong. The table cell on fewer than three steps is named in GAP-1000. |
| 10 "Voir++" (851) | Accepted | A dated remark gives the right name. |

## My own findings

- **The order of 15 January 2007 is not yet a source.** Eleven rows hold it at second hand. It is now a lead (REF-01213), marked as first to read for France. The copy opened is the text of 2007; it has been amended since, and the official site refused the request. GAP-1000 says what was found in it.
- **The ministry's advice of 2024 on stairs** goes further than the order: a handrail of at most 0.90 m, a second one for people of short stature, no nosings that stand out. Named in GAP-1000; no row holds it.
- **The Danish handbook's duty that areas for people on foot slope at most 50 per mille** (checklist, page 84) was in no row and no gap. Now named in GAP-992.

## What was checked

- **The rows changed after the last reader:** 5029 and 5057 hold as they stand (`work/qc_read_out.json`).
- **By machine, all 348 live rows of the three sources:** each quote stands on the page named, each value in words stands in its quote, and the English has the same numbers as the original. The exceptions are seven rows read from drawings and six older rows that name a section and no page.
- **By eye, value and setting against the quote:** all 27 live rows of the French sheet, the rows of the Geneva guide, and about 100 of the Danish ones. The French sheet was read whole. For the Danish handbook and the guide I opened only the pages in doubt.
- **The four connections, the addition to CONF-0003 with the four rows it cites, and the gaps** 992 to 997. They hold, but for what is named above.
- **The readers' lists of missing things,** by comparing them with the rows written afterwards.
- **REF-01206 at tier 2:** it is the sheet of a confederation of associations of blind and partially sighted people. It stands.

## Not checked

- The drawings and page images of the Danish handbook; the seven rows that rest on them were not read again.
- The English translations as prose (only their numbers), the new terms one by one, and the links to groups.
- The notes of the candidates against their documents. None of the theses was opened.
- Repairs of run 14: rows 37, 40 and 69 were read against their stored quotes only, not their sources; the five population notes were not read.
- A few small items on the readers' lists still have no row and are in no gap I saw: the glass end of a bus shelter that reaches the ground, and guiding fields at both doors of a light rail stop.
- No test suites were run. The foreign keys hold on the scratch copy.

## In numbers

- Rows added: none. Withdrawn: none. Changed: 6 (4978, 4986, 4987, 4989, 5050, 5053), all preliminary; 4986 and 5050 had been marked verified.
- One new gap (GAP-1000), one new lead (REF-01213). No cell was changed by hand.

## Still open

- **The six rows** must be read by another instance: `work/qc_rows.json`. For 4978, 4986 and 5050 the reader also needs the order (`retrieval-log/session_2026-12-25-research-run-15-topics-fr/8c42a4fd5aad3b9b.pdf`, article 1, 7°).
- **No new question for the owner.** OD-183 was not used. That a guide by an organisation working for disabled people is tier 2 remains our reading of OD-175 and OD-176, and the note on REF-01207 says so.
