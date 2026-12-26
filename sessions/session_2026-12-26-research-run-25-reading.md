# Research run 25: a Japanese order, the American guidelines for streets, and signals for blind people at crossings

A research session and a reading run: rows only, no code, schema or check changes. No keyword search was made. Counts of rows are given by the command at the end; the figures here describe a source or the run's own checks.

## What was read

- **REF-00990, the Japanese order that carries the Barrier-Free Act (Cabinet Order 379 of 2006, as in force from 1 June 2025)**, whole, in Japanese. The queue's first source; four of its figures were held and two of them had been skimmed only.
- **REF-01248, the American guidelines for streets and pavements (2023)**, whole. Newly admitted. First of the American leads of run 24.
- **REF-01249, "Accessible Pedestrian Signals", a chapter of the Pedestrian Safety Handbook of the American Council of the Blind**, whole. Newly admitted. Two mobility teachers wrote it for the organisation of blind people; it bears no date and was written before 2012.

## Judgments the owner may want to look at

- **Blind people disagree on a voice that counts down the seconds left to cross a street.** Some fear that it covers the sound of cars. Others hold that they have a right to what sighted people are shown. The authors advise against it until there is research. No test is held (gap).
- **Two tones that tell two streets apart led blind people to wrong decisions; a rapid tick was found more easily in traffic noise and led to quicker and better ones** than a spoken message. The chapter reports this from tests it does not describe; the test of 2008 that it names is staged as the first to read.
- **The American guidelines are law for some streets only.** They bind for federal grounds since July 2024 and for new and altered bus and tram stops since December 2024, by the Access Board's own pages. No adoption for the other streets of cities and states is known here (GAP-1216). They were filed as binding nobody at first; the critic objected, the pages were fetched, and they stand at tier 6 now. The mark shown is the same.
- **A wheelchair user gets more room on an American pavement than in an American building**: 48 inches (1220 mm) against 36 (915 mm) under the rules for buildings held here. In Japan a corridor on the accessible route needs 120 cm and a door 80 cm.
- **Japan asks for a contrast at steps, ramps and warning paving and gives no measure of it.**

## The answers worked out again

New figures on ramp slope and door width would have failed a blocking check (K02), so all eleven answers on the two quantities were worked out again. **No shown value, mark or state differs:** at most 5 percent for a ramp, provisional; at least 900 mm for a door, and 1200 mm for blind people.

**One text differs: the note beside six of the answers now says how many recorded figures ask for more than the answer** and that nobody has judged them to be the same case (one for ramps, 4 percent; eleven for doors, the furthest 1160 mm). That comes from the new version of the engine (#348), not from this run's figures. No figure of this run asks for more than an answer, so no such judgment was recorded.

What was recorded on the answers stands; the open question on ramp slope lives on the quantity and its groups. The marker that a source is unverified was emptied by hand again on the ramp answers for people with reduced mobility and for effort (GAP-1144), as on the answers before. The comparisons are the four `answers_compared*.txt` in the `work` folder of this session; the last is the one that counts.

## The second reading, the critic and the adjudication

Every row marked verified was read by an instance that had not written it. The first reading faulted 68 of 262 rows, no number among them; nearly all were conditions left out. The last left none.

One critic of another model (adversarial pass 52) left nine findings to decide. A further Opus instance, which had written none of the rows, mended four, one of them in part, and rejected five. It also mended four ties of the chapter on signals that named the wrong thing as falling short; one had it the wrong way round. The reports are `critic-report.md` and `qc-report.md` in the folder of this session.

**Earlier work no critic had read.** The critic read one of run 22's two repair migrations whole and tested the rows of the other against the Finnish text: they hold. The adjudicator read the rest of the changes to figures and ties, and all rows of the two Canadian statements: they hold but for two ties, which claimed that their quote names a rule and are mended. Of run 24's repairs the critic read nothing; the adjudicator read them, one through its script. **Still read by nobody:** the lists of figures behind run 22's answers, the gaps its software made, and the texts of its critic's findings.

## Rule R1

No search of its own was made, so the check on R1 counts none for this run. The rule was kept over sessions: before either source was admitted, its topic had, in English, searches for disabled people's own work, systematic reviews, standards that rest on evidence and occupational therapists' work (searches 600, 604, 605 and 610; 306, 309, 589 and 590). The check's own written exemption was used and says this.

## What was not done, and why

- **The Autistic Self Advocacy Network's notes on access, the lead on autistic people's own work, could not be read.** Its site refused, and a safety check of this environment did not let an archived copy be fetched. Its topic also still owes two kinds of search before anything may be admitted under it.
- The reasons printed before the American guidelines, which answer what organisations of blind people said, were not read (GAP-1216).
- Retrieved and not judged, because the run reads three sources: four pages of the RNIB on how blind people get around, and the conclusions of the Access Board's study on toilets for older people who are helped. Both are staged as next to read.
- The other chapters of the American Council of the Blind's handbook were saved and not read.
- What the Japanese minister lays down in notices (toilet cubicles, wheelchair places, lifts, paving for blind people) is not held.
- Measures that no quantity holds stand in two gaps (GAP-1214 for the streets, GAP-1217 for Japan).
- Three new quantities bear names cut from a sentence, because the tool takes only words of a source (registered).
- No direction was set for the five new quantities. No page was rendered. Economics was not searched or recorded.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). The gap that the owner's order asked for is **GAP-1213**: nothing recorded can say that more of something gave worse results, so the engine cannot apply the owner's harm test of 2026-11-14. New besides: the batch check on rule R1 cannot see that an earlier session made the searches (GAP-1225), a declined term cannot be reopened although its own reason calls for it (GAP-1223), and names of terms cannot be put in plain words (GAP-1224).

## Questions for the owner

None. The adjudicator notes, not urgently, that the ledger assumes later documents of disability organisations to be tier 2 like the four the owner named (OD-176).

## Returns to an earlier stage

- Judgment to base: nine new terms, five of them quantities.
- Judgment to research: the test of 2008 with blind people and two more works from the chapter's bibliography are staged.
- Evidence, corrected after judgment: the grade of the American guidelines.

## Next

The queue names REF-00991 to clear first (the Japanese ordinance beside the order read here), then the topics of sound for deaf people and of buildings for people with reduced mobility, in English. Of the leads: the test of 2008 with blind people at signalled crossings, the RNIB's four pages, and the study on toilets for people who are helped.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-25-reading'` for any table (withdrawn figures carry `retired_at`).
