# Research run 20: Ireland's building guidance read whole; first searches for the United Kingdom

A research session: rows only, no code, schema or check changes.
Counts of rows are given by the command at the end; the figures here describe the source or the run's own checks.

## What was read

- **REF-01018: Ireland's Technical Guidance Document M, "Access and Use", edition of 2022.** 180 pages, tier 6, the source the queue named first. It has been held since September with nine figures on ramps. It is now read whole, with its 37 drawings: ways to a building, parking, entrances, doors, corridors, lifts, stairs, toilets, bathrooms, Changing Places toilets, halls, bedrooms, switches, signs, light and hearing systems, the smaller measures allowed in existing buildings, and what a new home must have so that disabled visitors can use it. Nothing new was admitted.

**The text saved before was only little more than half of the document.** In this PDF the lettered lists, the headings and most of the reasons given are pictures, and the tool that takes the text out leaves pictures away without saying so. The text was put together anew, with character recognition checked against the pages, and the drawings read by eye.

## What was searched

Six web searches for the United Kingdom in English: two for disabled people's own work, one for the occupational therapists' college, three for rules and national guides (Scotland, Northern Ireland, streets and transport). They gave sixteen leads, staged and not read. No report by an organisation of disabled people on the British building rules was found (GAP-1081).

## Judgments the owner may want to look at

- **Two quantities now have a direction, because the source states it.** A larger difference of light reflectance is easier to see for people who see badly (quantity 8). A deeper stair tread lets people place the whole foot and helps avoid accidents (quantity 70); the same document asks for no more than 450 mm outside.
- **Ireland turns a wheelchair in 1800 mm and says that this is not enough for some.** "Some powered wheelchairs and scooters may require larger turning spaces." The British document held has 1500 mm. In small buildings and existing ones Ireland too allows 1500 mm.
- **A Changing Places toilet is "not suitable for Bariatric use"**, says the document. It is recorded as a failure for people in larger bodies.
- **The document gives reasons, and they are recorded.** Ramps tire wheelchair users above 2 m of rise; steps are easier than a ramp for some; a dark lift floor looks like an open shaft; revolving doors and doors with closers shut people out.
- **REF-01015 is the edition of 2010**, out of force since 2024, held as if it were that of 2022. One of its figures still stands beside that of the edition in force. It was left so, because the repair takes a figure out of answers already computed (GAP-1082).

## Questions for the owner

None from this run. OD-192 of run 19 is still open.

## The second reading, the critic and the adjudication

**No figure was marked verified before another instance had read it as it stands and said that it is right.** The first reading, by eight instances, found 217 of 615 rows wrong in some cell, the nine older ones included. No figure was misread from the text; one drawing was read wrongly, and three plain measures were marked as least values or the other way round. Most faults were settings that left out a condition, an exception or a level. The statements they named as missing were written as rows or stand in a gap. A second round of five instances read the 306 rows corrected or added and faulted twelve.

One critic of another model (adversarial pass 46) read the first migration and run 19's repairs. It left nine findings to decide. A further Opus instance, which had written none of the rows, decided them: **four accepted, three in part, two without a change to the database.** The gravest fault it found itself: 200 mm in the drawing of a small toilet run to the washbasin and not, as the row said, to the wall. The upper limit of 450 mm on a deep step now stands with the direction. Its report is `scratchpad/session_2026-12-26-research-run-20-gbr-en/qc-report.md`. Another instance then read the 22 rows corrected last and faulted one, a statement cut short (7368), which stays preliminary.

Statements on provisions stay preliminary: OD-191 allows the mark, but the tool still refuses it (GAP-1054).

**The repairs were not read by a second critic**: the next run's critic takes the migrations of this session after its first, with `spot-repairs.jsonl`.

## What was not done, and why

- **To read next for the United Kingdom:** the research on people's measurements behind the British rules, the Scottish handbook, the occupational therapists' toolkit of 2026 (first in the notes of the leads).
- What the Irish document sends its reader to was not read: BS 8300, the guides of the National Disability Authority, which go beyond the least provision, and the guide on streetscapes (GAP-1080).
- Lux, loads and some distances have no unit or quantity and stand in words (GAP-1078). The document disagrees with itself in a few places (GAP-1079).
- No determination was computed and no page rendered. Economics was not searched or recorded.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). To be mended between runs:

- **the text taken from a PDF leaves out every line that is a picture, without a word** (`scripts/research/full_text.py`). A count over the PDFs held finds the same kind of picture on many pages of REF-01015 (the edition of 2010) and on 27 pages of REF-00139; whether those are text was not looked at. In the others there are few or none;
- `log-search` takes the word "None" as what was expected of a search, and no verb corrects it;
- a statement on a provision still cannot be marked verified (GAP-1054);
- one case of the test of refusals is red since quantity 8 has a direction: the test then takes another quantity as its sample and meets a gap it has written itself (GAP-1094). The refusal is right and no row is at fault;
- the Internet Archive is closed to this environment by its network rules, so the way round a page that refuses is not to be had.

**Slips of this session.** The script that logs the searches stored "None" in place of the six expectations written before them. They were put back by hand from the harness's log (`spot-repairs.jsonl`). For the same reason the check on searches says that no plan came first: the plans were fired through a short name that the check does not know. They stand in `commands.jsonl`, seconds before the searches.

## Returns to an earlier stage

- Judgment to base: words of the source for terms held (rise, going, access zone, setting down area, manifestation and others). No new term.
- Judgment to research: sixteen leads.

## Next

The next run is one of two topics in English, reach range and accessible controls, and threshold and level access; REF-01034 stands first to clear.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-20-gbr-en'` for any table (withdrawn figures carry `retired_at`).
