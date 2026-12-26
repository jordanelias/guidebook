# Research run 19: a reading run. Norway's building rules, Nova Scotia's accessibility section, and a wheelchair user on toilet rails

A research session: rows only, no code, schema or check changes. It is the first reading run (OD-188): it read leads that earlier runs had found and searched only what the queue still owed.
Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole.

- **REF-01233: chapter 12 of the Norwegian building regulation TEK17**, as in force on 26 December 2026. Tier 6. All paragraphs but 12-6, which was held already, and two figures of 12-16 held under REF-01012.
- **REF-01234: Schedule C of the Nova Scotia Building Code Regulations**, which puts an accessibility section of its own (3.8) in place of that of the Canadian code. Tier 6. Kitchens, toilets, showers, doors, ramps, halls, and what every new home must have so that it can be adapted.
- **REF-01235: a wheelchair user's answer to the Norwegian building authority, 2017, on the rails beside a toilet**, with pictures of good and bad rails and the decision of the equality tribunal on a hospital's toilets. 11 pages in Norwegian. Grey, tier 3.

**The source the queue names first, REF-01018 (the Irish guidance on access, about 180 pages), was not read.** The brief asked for these three, which fill the limit. It stays first in the queue, and at its length it needs a run of its own.

The survey of the charity Euan's Guide on toilets (2020), first choice for disabled people's own work on bathrooms, is gone from its site, and the Internet Archive did not answer in time, twice. The Norwegian submission was read in its place.

## What was searched

Six web searches in English, one for each kind the queue still owed for the two topics, each planned before it was fired. The leads they gave are staged and not judged. No guide by an organisation of disabled people was listed (GAP-1056).

## Judgments the owner may want to look at

- **Norway asks for a turning space for a wheelchair in nearly every room and never says how large.** The measures stand in a guide that was not read (GAP-1057).
- **In Norway "step-free" means an edge of up to 25 mm.** This stands in the regulation's definitions. Two rows hold it and the rows that say "step-free" name it.
- **The code of Nova Scotia turns a wheelchair in 1700 mm**, where the Norwegian rules of 2010, as the tribunal quotes them, had 1500 mm.
- **Rules can be met and the toilet still not be usable.** The tribunal found no breach at the hospital and wrote that there is little purpose in accessible toilets that meet the rules but do not work as intended.
- **Rails on the wall or on the toilet** is recorded as a conflict (CONF-0010). The hospital says that rails fixed to the toilet let staff come from both sides; the patient, who needs a strong assistant, says that they come loose and stand in the helper's way. No trial is held on either side.

## Questions for the owner

- **OD-192: does a statement by one disabled person who gives no name count as disabled people's own work (Co-1)?** The writer of REF-01235 says only that they are a wheelchair user with long experience. The rule asks that the record name who produced the work, and the tool asks for a name. Held as grey, tier 3, meanwhile. Recommendation: leave it so, and let such statements point to what should be studied.

## The second reading, the critic and the adjudication

**No figure was marked verified before another instance had read it as it stands and said that it is right.** The first reading, by seven instances, found 162 of 582 rows wrong in some cell. No number was wrong; four values were cut short and one figure was kept in words. Most faults were settings that left out a condition or an exception; 28 rows shared one of them, that suites of care are bound too. The statements they named as missing were written as rows, with the few exceptions listed in `reader-faults.md`. Corrected and added rows were read again.

One critic of another model (adversarial pass 45) read the first migration and run 18's repairs. It left twelve findings to decide and one point for the owner. A further Opus instance, which had written none of the first rows, decided them: **five accepted, five in part, two without a change to the database.** The gravest of the critic's: rows said "any building in Norway" where small detached homes and holiday homes are not bound. The gravest the adjudicator found itself: what "step-free" means. Its report is `scratchpad/session_2026-12-26-research-run-19-reading/qc-report.md`. Two other instances then read the 87 rows it wrote or changed, or that had been corrected late.

**Four figures stay preliminary.** 6090 and 6091 (the height of the rails and the distance between them that the wheelchair user proposes) and 5980 (the turning area before a toilet) were faulted at their last reading: the first two lacked that adjustable rails may be used instead, which was then added and not read again; the third is a question of vocabulary. For 6092 (rails at most 10 cm longer than the toilet) the reader and the author differ on where the figure comes from. The reasons are in `reader-faults.md`.

Statements on provisions stay preliminary: OD-191 allows the mark, but the tool still refuses it (GAP-1054).

**The repairs were not read by a second critic**: the next run's critic takes the migrations of this session after its first, with `spot-repairs.jsonl`.

## What was not done, and why

- **To read next:** the guide of the Norwegian authority and its proposal of 2024, for the measures of the turning space; the final report of the Ontario committee of 2025; the British research report on toilets (171 pages, a run of its own).
- The notes to Nova Scotia's section, the articles of the national code it points to (handrails, grab bars) and the standard CSA B651, which is sold (GAP-1058).
- The tribunal's decision is held inside the submission and not as a source of its own (GAP-1060).
- No direction was set: no sentence read says that more or less of a measure is better for disabled people.
- The list of clauses kept with each reading is a list of paragraphs, articles or pages.
- No determination was computed and no page rendered. Economics was not searched or recorded.
- PDFs and saved web pages are not committed; the retrieval log says where they came from. The texts read are.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). To be mended between runs:

- a statement on a provision cannot be marked verified, though the owner allows it (GAP-1054);
- `add-term` takes any word as the domain of a term, and no verb corrects it; nor the text of a clause, the subject of a conflict, or who was heard in a population grade;
- no verb withdraws a relation when its row is withdrawn;
- `add-alias` refuses a word that a term already holds for another country;
- no unit holds an area, a load, or a contrast on a scale of 0 to 1 (GAP-1041, GAP-1059).

**Slips of this session.** The first commands were logged in a folder of their own and were moved into the session's. The script gave the first four new terms a wrong domain. One statement was first filed under the height of a shower seat by a wrong number.

## Returns to an earlier stage

- Judgment to base: new terms (drinking fountains, adaptable seat, bathtub, teletypewriter telephone, shared waste system, doors and gates, soap holders, stair landing), and words of the three sources for terms held.
- Judgment to research: twelve leads from the searches; one lead from the submission.

## Next

The two topics in English are gone from the front of the queue. `next-run` still names REF-01018 to clear first, and then the United Kingdom in English. The next reading run is run 22 (OD-188).

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-19-reading'` for any table (withdrawn figures carry `retired_at`).
