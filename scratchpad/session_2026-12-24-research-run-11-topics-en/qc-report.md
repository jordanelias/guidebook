# Quality control of research run 11 (stairs and sound in English, and the Korean annex read whole), 2026-12-24

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below. No figure read was wrong. The main faults: one Korean sentence cut in the middle, so that a duty of braille was lost; three measures of one kitchen test shown as three separate findings; a test condition left out; and works by or with disabled people passed over on the strength of their titles. Of the critic's 15 findings for decision, nine are accepted, three accepted in part and three disputed. The sixteenth (757) is a question for the owner.

## What was checked

- **The British statement on acoustics (REF-01185):** all nine rows against the whole text.
- **The Danish kitchen study (REF-01186):** all 54 rows against the text, and every bar of figures 1 to 3 against the pictures.
- **The Korean annex (REF-01031):** the whole text read beside all the run's rows: value, unit, comparator, item, subject and groups, with the English of each. The drawings of toilets, urinals and showers were looked at as pictures.
- **The three hand fixes, the grades of who was studied, the four connections, the search notes and the gaps of the run.** Three of the four connections stand as written.
- **21 rows of run 10** (3039 to 3059) beside the Spanish order, for finding 756. No error.

## Decisions

| Finding | Decision | What was done |
|---|---|---|
| 742 Cut Korean sentence | Accepted | Withdrawn and written again as two rows, one for each page (3450, 3451). The closing reason of GAP-090 is narrowed: it holds for line breaks, not page breaks. |
| 743 Items passed over | In part | Ten rows added; drawn measures and two nursing-room items named in GAP-916. Some of the items were already in a gap or in a setting. |
| 744 One test shown as three | Accepted | Six rows withdrawn; one row for each group instead (3457, 3458). |
| 745 Deaf children linked by context only | Accepted | All rows of the statement now rest on its own words, "deaf CYP". |
| 746 Objects stood at the front of the shelf | Accepted | Added to 14 settings. |
| 747 "Nothing found" judged from titles | Accepted | Seven candidates (668 to 674). Two searches and GAP-918 say what they rest on. |
| 748 Claims with no file behind them | In part | The words do stand in the session's transcript, which was committed after the critic's copy. The six notes now name the file. |
| 749 Citing works wrongly described | Accepted | Five more candidates (675 to 679); the rest are named with the reason. |
| 750 Condition missing from CON-0047 | Accepted | All three conditions, the relaxation of the path, and the 9 m marked as our own sum. |
| 751 A result kept in another row's setting | Accepted | Rows of their own (3459, 3460); the whole-kitchen answers are 3461 to 3463. |
| 752 Reviews that had not seen the text | Accepted | Both texts compared again and right; the record names this reading. |
| 753 People of short stature | In part | The link stays, marked as thin. The grade now says that it is our own inference. |
| 754 "Rollator" tagged Danish | Disputed | The cell says where the word was attested, not whose word it is. It was empty before. |
| 755 Flashing light in item 13 | Disputed | It is in item 18, on pages 17 and 18. Item 13 speaks only of a bell. |
| 756 Second reading of run 10 | Disputed | The report names no row numbers, which is true. The rows were read again by the critic and here, and hold. |
| 757 Tier of the British statement | For the owner | Held at tier 5 until answered; see below. |

## Besides the critic's points

- The statement on acoustics speaks of nurseries, schools and colleges and names no room; six settings said "classroom" and are corrected.
- The annex's item 18 was stored only up to the page break. The second half, the emergency lights themselves, has a row (3452).
- One Korean exception (3441) was tied to no rule; it is tied to the braille board of item 17.
- At tier 5 a figure needs its clause number in cells of its own. They were filled for four rows.

## In numbers

- Rows added: 16 (3450 to 3465), all marked preliminary. Rows withdrawn: 7 (3114, 3115, 3116, 3139, 3140, 3141, 3427).
- New candidates: 12, none read. New term: 1 (TERM-461).
- Changed by hand: 37 cells, all logged in `spot-repairs.jsonl`: 21 settings, 12 clause numbers, 4 cells on who reviewed two English texts.
- The research check, the check of relations between rows and the foreign key check pass on the scratch copy.

## Still open

- **The 16 new rows and 6 English texts** must be read by another instance: `work/qc_rows.json`, `work/translations_for_review_qc.json`.
- **GAP-760:** a sentence that runs over a page still cannot be quoted whole. Three Korean items stand as halves for that reason.
- **The seven candidates on disabled people's experience of steps and streets** should be read before anything is said about what exists. The first is "The shops were only made for people who could walk" (673).
- One result of search 516, `core.ac.uk/download/4898469.pdf`, is listed without a title and was not opened.
- The check `verified_scan_integrity.py` fails on the whole database with the same count before and after this work, so none of it comes from here.

## Not checked

- The new words of the vocabulary one by one, apart from those under which rows were read.
- Whether the change of tier alters a value shown for noise or reverberation; no page was computed.

## Draft question for the owner

**OD-181: which tier does a professional body's position statement take when it cites no study?**

The example is the acoustics statement of the British Association of Teachers of Deaf Children and Young People (REF-01185). It asks for at most 35 dB(A) of noise in the empty room, at most 0.4 s of reverberation, and speech 20 dB above the noise. It says that it rests on a national consultation and on professional judgement, and that it follows a survey of 2025 whose results it does not give. It is not an organisation of deaf people, and it does not name deaf people among those consulted.

- **(a) Tier 2, full circle (●).** The tier system lists "professional-body standards" there and says that a claim may rest on a professional body's position.
- **(b) Tier 5, empty circle (○).** The tier system puts "professional-body design guides" there as recommended practice, and the wording of tier 2 is "evidence-based", which this document does not show.
- **(c) By what the document shows.** Tier 2 where it names the studies or gives the results it rests on; tier 5 where it does not.

*What depends on it:* the mark beside these three figures, and the same choice for the statements of the American Academy of Audiology and the American Speech-Language-Hearing Association, which wait as candidates (654, 655). Publications of disability organisations are not touched; they were settled on 2026-12-07.

*Recommendation:* (c). It keeps the words "evidence-based" meaningful, and the statement would move up if the survey were published. Until answered it stands at tier 5, which one command can undo.
