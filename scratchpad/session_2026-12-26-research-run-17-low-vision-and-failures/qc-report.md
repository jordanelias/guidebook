# Quality control of research run 17 (people with low vision; design that fails), 2026-12-26

By an Opus instance that wrote none of the run's first rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below, once another instance has read the 25 rows in `work/qc_rows.json`. I found no wrong figure. The main fault was the critic's first: a script had written the same answer on all 64 statements that something falls short, so ten that criticise the Australian draft standards of 2009 did not say so. The next gravest: six measures of tactile paving in RNIB's handbook stood as its own, though they are those of the British government's guidance. Counted later, one origin would have looked like two. Of the critic's ten findings, 6 are accepted, 2 accepted in part, 2 disputed.

## Decisions

The number is the finding in the database; the critic's own point is in brackets.

| Finding | Decision | What was done |
|---|---|---|
| 880 What each failing refers to (1) | Accepted | All 64 judged one by one, with a reason each: `work/qc_relations.txt`. 12 changed: 10 to the Australian draft (two name it in the words quoted, eight by context), 1 to RNIB's own measuring of light, 1 to the two lift rows 5516 and 5517. The other 52 name nothing, by their passages. |
| 881 Scope of the four Norwegian rows (2) | Accepted | 5581, 5582, 5652 and 5653 now give all of § 1-2 in one short formula. |
| 882 Those rows not read again (2, 7) | Accepted | Read (`work/again_4_out.json`) and rewritten; the last reader has them, with translations 3637 and 3638. |
| 883 Origin of the tactile paving measures (3) | Accepted | All six are in the guidance (REF-01070). The drawing on the handbook's p. 42 is the guidance's Figure 17. Rows 5374, 5375, 5378, 5602, 5603 and 5654 name it and point to it. |
| 884 Types of four words (4) | In part | "Luminance contrast" is wider than a difference in LRV points: now BROADER. "Pull cord", "glazed surfaces" and "ledelinje" were already marked as wider than their terms, which is right. |
| 885 Source class of five Norwegian words (4) | Accepted | Read in the regulation itself, so now `instrument`. By hand: no verb does it. |
| 886 Settled leads (5) | In part | 774 (Ontario Human Rights Commission) and 633 are open again. 617 has its address confirmed. 768 stands: the page now shows something else, and the Internet Archive has no copy. |
| 887 Lift connection (6) | Accepted | CON-0073 no longer gives the car's size as the reason for the place of the controls. |
| 888 Forward citation search (8) | Disputed | With a reason for deferral beside it, the mark means "not searched". |
| 889 Two old words now tied to a country (4) | Disputed | This is what the tool is made to do when a word is met in a source. |
| Not in the database: marking of level changes (9) | Accepted | New row 5656, § 12-6 (3), "tydelig merket". |
| Not in the database: 32 per cent (10) | Accepted | The shares by age (20, 27 and 32 per cent) are in GAP-1024. None of the three was in a gap before. |

## My own findings

- **A danger was hidden.** RNIB says that shadows can lead people into walls. Row 5607 held it only in its setting, behind an illusory gap at a platform. It has its own row now, 5657.
- **Leads 616, 618 and 647** were retrieved, but their addresses were still marked unconfirmed. Corrected.

## What was checked

- **By machine:** the quotes of all 276 live rows of the two new sources stand on the page named, but for 5603 and 5654, which are read from drawings. I looked at the drawing for 5603; for 5654 I compared the measures with the guidance.
- **By eye, value and setting against the quote:** the 68 measured rows of the handbook. Vision Australia's 15 pages and the Norwegian § 12-6 with § 1-2 were read whole, and their rows compared.
- **Groups:** every link to deaf, deafblind and short people, to people with limited use of arm or hand, to people with learning disabilities and to people with reduced mobility. Each is warranted by its passage or a fair inference from it.
- **CONF-0002** cites rows 5500 and 5507 rightly. **CON-0072** agrees with pages 60 and 61. **The direction of parameter 94** (a larger lift car is better) is in the handbook's words.
- **Grades:** RNIB's handbook is tier 2 like its earlier guide (REF-01092). Vision Australia's submission is tier 2 by our reading of the owner's answer to OD-176: it is a statement of an organisation for blind people that says blind people work at all its levels. Neither is co-produced evidence.
- **The readers' lists of missing things** against rows 5601 to 5655 and GAP-1018 and GAP-1024: what matters is held or named.

## Not checked

- The groups of the rows on blind people, about 250, but for those of the rows read.
- The eight searches against their lists, and the notes of leads not named here.
- Run 16's repairs beyond what the critic read.
- No test suites were run. The foreign keys hold on the scratch copy.

## In numbers

- Rows added: 2 (5656, 5657). Withdrawn: none. Settings or origins changed: 11, all preliminary; six of them had been marked verified.
- 21 cells were changed by hand, each a line in `spot-repairs.jsonl`: 12 of `stated`, 4 quotes of relations, 5 classes of words. Two entries in `issues.jsonl` say which verbs are missing.
- One retrieval was added to the log (the Internet Archive, for 768). A line I had written to the retrieval log and to `issues.jsonl` by a mistyped command was taken out again.

## Still open

- **The 25 rows** must be read by another instance. For the six tactile rows the reader also needs the guidance: `retrieval-log/session_2026-12-06-visual-aids-wayfinding/a4994db43e55fd3b-full-text.txt` and the PDF beside it (p. 47).
- **A lead to read soon:** 774, on a building code that falls short.
- **No new question for the owner.**
