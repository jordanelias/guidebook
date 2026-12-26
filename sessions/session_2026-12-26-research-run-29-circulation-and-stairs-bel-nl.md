# Research run 29: ways and stairs in Belgium in Dutch, and a study of slopes in multiple sclerosis

A research session: rows only, no code, schema or check changes. Counts of rows are given by the command at the end; the figures here describe a source or the run's own checks.

## What was searched

Twelve web searches in Dutch for Belgium, for two topics: room to move along ways (circulation), and stairs, ramps and thresholds. Every kind of search that rule R1 puts first was made for both topics before anything was admitted. For circulation, the search for disabled people's own work came last of its four; an earlier session had made one in Dutch for Belgium.

**Disabled people's own words and the bodies of occupational therapists were not found.** Three searches asked for the first and three for the second. They gave handbooks, government files, Dutch pages and hospital leaflets. That is no proof that nothing exists: the titles in the result lists are often missing.

## What was read

- **REF-01035, a study of walking on slopes with multiple sclerosis (2023)**, the queue's first source. Only its abstract had been read, and the source was marked so. The whole article is free to read. The slope was 5 degrees. The 18 people with multiple sclerosis, who all walk without an aid, rated the effort going up at 4.1 of 10, healthy people at 2.9. Going down felt harder than the level to them, and not to healthy people. The oxygen used does not explain it.
- **REF-01255, a handbook of the Brussels ministry on people with reduced mobility in public space (2008)**, 74 pages. Newly admitted, tier 5. The Belgian confederation of blind and partially sighted people is named at the foot of every page, and associations of blind and of disabled people are thanked for taking part. They are credited. The handbook binds nobody and names no study.
- **REF-01256, a guide of the Flemish agency for accessibility on homes for people with an intellectual or cognitive disability whose behaviour is hard to live with**, 13 pages. Newly admitted, tier 5. It names nobody who was asked.

## Judgments the owner may want to look at

- **A slope across a pavement: lower is better.** The handbook states it: above 2 percent it tires a person in a wheelchair and can tip the chair over, above 5 percent the pavement cannot be used. A second reader read every recorded sentence on the matter and found none that says the opposite. Some people who see badly can sometimes find their way by such a slope; the reason names that.
- **Kerbs of 2 cm.** The handbook allows them and says on the same page that a wheelchair riding forward cannot take 2 cm (GAP-1271).
- **Room to pass:** 90 cm for a blind person with a cane, 110 cm with a guide dog, 150 cm of free pavement, 150 cm to turn.
- **Advice that takes control away from a person.** The Flemish guide advises to lock windows, to put switches and the flush outside the room, and to let a carer decide who goes in and out. It does not speak of the person's own wishes or rights. The rows say what the guide says; the gap (GAP-1272) asks what people with an intellectual disability themselves say of it.
- **Five new provisions**, all from that guide: padding on walls and floors, a fence round a garden, control of who goes in or out of a home, an alarm that tells a helper that a person gets up, and a cushion on which an older child or adult is cared for lying down (ordinary ones are too small, the guide says).

## The answers worked out again

The handbook and the study bear on ramp slope and turning circle. All eight live answers on these were worked out again, once. **No shown value, mark or state differs**, and no cell of the comparison does (`work/answers_compared.txt`). Four new gaps note that the study's figures are linked to the need to save effort without a source that connects the two.

No new judgment that two figures are about the same thing was recorded.

## The second reading, the critic and the adjudication

Every row was read by an instance that had not written it. The first reading faulted 36 of 173 rows, mostly conditions left out; the second 6 of 53; the third none.

The last changes were read too: seven rows changed by the adjudicator and one written after it, all right. All rows of the run are marked as checked.

**The critic, another model (adversarial pass 57),** read run 27's rows, a part of run 28's repairs and this run. It sustained seven points. The adjudicator

- **accepted two whole, one in substance and four in part.** My own judgment had stood in cells that describe what the source says, on the advice that takes control from a person; it stands in the notes now, marked as ours. Two words had stayed under provisions from which their rows had been moved. The note on the handbook now tells who is named at the foot of its pages and that the housing association for disabled people drew its figures. Four notes on searches said more than the lists show.
- found one fault of its own: an alarm was translated as warning when someone "sits down", where the guide means "sits up".
- **settled the grade that the critic held back for the owner:** the handbook stays at tier 5. It is the ministry's, and taking part is not leading the work (OD-177).

**Run 27's new rows,** which the critic of run 28 had not read, stand in its first migration and not in the second, as run 28's record and my brief had it. Samples of all three sources were read by the critic and the adjudicator. No figure was wrong; two rows taken from a drawing were made more exact. Not read of run 28: one correction script (`fix6.py`), the end of the adjudicator's, and one repair (finding 1161).

## What was not done, and why

- **First to read next time on shops:** a Brussels guide on access to shops. Its address gave the home page of the site in place of the file.
- Sixteen numbered files of the Flemish publication site that the searches list are gone (404). The repository of Hasselt University did not answer.
- A Flemish guideline on preventing falls (2017) and a leaflet of a hospital's occupational therapists are staged, not judged.
- Three studies of people after a stroke on slopes, named by REF-01035, are kept as leads.
- Measures that no quantity holds stand in GAP-1270.
- No page was rendered. Economics was not searched or recorded.

## By hand

**Two rows, twenty-one logged cells, all in the list of words** (forms 3859 and 3862). Two words had been judged again, and a blocking check then rightly refused the rows that still held them under their former provisions; no verb moves such a row. My first fix marked them as given up and as the model's own; the check accepted that, and **the adjudicator rejected it, because it said something untrue of words that stand in the source**. In its place each row now follows its word to the provision it names, as was done once before. The adjudicator accepted that.

## What is in the repository

No file over 500 kB was committed but the database, the migrations and the transcripts. The handbook (5 MB) and the other large PDFs are logged by address and checksum. **The extracted text of the handbook (109 kB) is committed**, because the checks look for the quotes in it; so are that of the 13-page guide, of the article, and four images of pages with drawings.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New:

- **The database file nears GitHub's limit of 100 MB** (GAP-1285): 71 MB after this run, 48.5 MB on main. Each working out of an answer writes a link for every figure again, and the links of withdrawn answers stay. This run therefore worked its answers out once, not twice.
- No kind of measurement for what people themselves rate, such as effort (GAP-1284).
- Files of the Flemish publication site are gone (GAP-1286).
- An answer that comes out as pending files its gap again each time it is worked out (GAP-1290); tried on a throwaway copy. No answer of this run is pending.
- The migration tool can be aimed at the working copy by a variable that is still set (GAP-1287); it rolled back whole.
- No verb sets the PubMed Central number of a source (GAP-1288).
- Met again: no verb moves a word filed under the wrong term (GAP-1269).

## Questions for the owner

None.

## Returns to an earlier stage

- Judgment to base: five provisions, three of them after the second reader found that rows stood under provisions they were not about.
- Judgment to research: three leads from the reference list of REF-01035.

## Next

`next-run` names REF-01041 to clear, then Switzerland in Italian.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-29-circulation-and-stairs-bel-nl'` for any table (withdrawn figures carry `retired_at`).
