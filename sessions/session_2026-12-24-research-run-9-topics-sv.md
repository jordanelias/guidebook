# Research run 9: two topics in Swedish

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave the item: `accessible-circulation-geometry` and `acoustics-speech-intelligibility-disability` in Swedish, each owing reviews, standards, occupational therapy and clinical sources; and REF-00987 to clear first.
Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-00987 (cleared first): the 2010 ADA Standards, United States.** Read whole. The 20 figures that had only been skimmed were checked. Most of the run's rows come from it. Its drawings were not looked at; clause 104.3 says that figures are for information unless noted otherwise.
- **REF-01175, a hearing clinic for children in Stockholm (2012): "Minska bullret!", on bringing noise down in classrooms.** Measured levels, what soft furnishings and quiet lamps do, and how much louder than the noise a teacher's voice must be for a child with hearing loss. Grey literature, tier 3.
- **REF-01176, Handisam, the state agency for disability policy: a sheet on accessible doors, undated.** Widths, floor beside the door, forces, controls. It gives no ground for its measures. Tier 5.

## What was searched

Nine web searches, one at a time. Eight were planned before they were fired: reviews, standards, occupational therapy and clinical sources, for each topic. The ninth looked for the year of the door sheet and was not planned.

- **No Swedish review and no trial was listed on either topic, and nothing by occupational therapists** (GAP-880, GAP-881). One search each: thin, not proven absent.
- The Swedish association of hard of hearing people has two documents on the subject: a survey of universities (2011), not read, and two pages of advice to workplaces (2014), read but not judged, since the limit of three sources was reached. The address of the HODA report on listening at school is dead.

## Judgments the owner may want to look at

- **Up to 30 dB between voice and noise for a child with hearing loss is a sum, not a measurement.** To the 6 to 9 dB that an adult with normal hearing needs, the clinic adds 5 dB for being a child, 10 dB for the hearing loss and 5 dB for another home language, from a book of 2009 that is not read. It calls the result a requirement, so it stands as the clinic's own claim at tier 3. The question behind that reading, OD-180, is unanswered.
- **A fire alarm may be as loud as 110 dB under the ADA Standards.** The clause names no group. It is a ceiling, lowered from 120 dBA in the fire code; whether 110 dB itself hurts autistic people or others is not known from any source held (GAP-884).
- **Text telephones and wheelchair users pull apart.** A keyboard high enough to type on standing puts the top of the telephone beyond a wheelchair user's reach; the document says so itself. Recorded as a conflict, CONF-0005.
- **The door sheet is held at tier 5 and not at tier 2.** It comes from a state agency for disability policy, which could be read as a disability institute. The lower grade was taken.

## Questions for the owner

No new one. OD-177 to OD-180 are unanswered; the grades of REF-01140, REF-01147, REF-01155, REF-01156, REF-01162, REF-01172 and REF-01173 were not touched.

## The independent critic, and the adjudication

One critic of another model (adversarial pass 33) read this run's first migration and the repairs that no critic had read: `data_20261224152006` and `data_20261224152022` (run 8), `data_20261224162806` and commit `7480d12` (the repair session). It sustained thirteen objections, found six claims to hold and withheld one for the owner (the grades that wait on OD-177 to OD-180). No figure differed from its source. The gravest: requirements for any listening system had been filed as requirements for hearing loops, and rows of the ADA Standards were marked verified though only their writer had read them. Others: harms in advice notes left out, a device's own noise mixed with the noise of a room, and reasons that said more than the clause.

A further Opus instance, which had written none of the rows, decided each: **nine accepted, four accepted in part, none rejected; all led to repairs.** It read all the rows of the ADA Standards against the text and found no wrong value, unit or clause. It wrote 47 rows, 16 of them in place of the 16 it withdrew. 28 cells were changed by hand by the adjudicator, each logged. The author changed one twice: the year of the door sheet was emptied, which the adjudicator approved, and put back when the database check rejected a source without a year. Its report is `scratchpad/session_2026-12-24-research-run-9-topics-sv/qc-report.md`.

**The earlier repairs** held but for two rows of REF-01173 (2240 and 2241), which claimed to know whose figure they repeat; their origin is untraced again. The critic's pass 32, left open by the repair session, was closed: nothing held it open.

Every English text was read by an instance that had not written it: 40 were corrected before the first migration, and the nine new ones of the adjudication stand. The author, the adjudicator and the reader are the same class of model; the critic is not. **The repairs were not read by a second critic**: the next run's critic takes the three migrations of this session after its first.

## What was not done, and why

- **To read next in Swedish on these topics:** the hard of hearing association's survey of universities (2011) and its advice of 2014 (candidate 551); then "Riv hindren", retrieved, 128 pages (candidate 106).
- Measures of the ADA Standards that no parameter holds are named in GAP-882. Rows of earlier runs filed as hearing loops though their sources speak of any listening system are in GAP-885, unchanged.
- The search for the year of the door sheet has no plan on the ledger, so the check of the search log stays red for it. The year was not found; the source carries the date of its scan (2018), as REF-01126 does, and its note says that the sheet is older.
- The check of authors against retrieved records could verify nothing: neither new source has a DOI. Titles, bodies and years were read from the documents.
- No determination was computed and no page rendered. Economics was not searched or recorded.
- The last part of the main transcript is not committed: a command that was refused held part of the owner's e-mail address, and the repository is public. The transcripts of the subagents are complete.
- The PDFs are not committed; the retrieval log says where they came from. The texts read are.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New: a setting already filled cannot be completed with a condition; the section heading of a row, the note on a mined reference list and the warrant of a parameter's kind cannot be corrected. Three assertions of the pipeline's refusal test (T067, advisory) are red because of this run's rows and are wrong: the test counts withdrawn figures as held, and all the ADA figures under one parameter were withdrawn and moved.

## Returns to an earlier stage

- Judgment to base: the sources brought new provisions and parameters, and the adjudication five more parameters.
- Judgment to research: two standards the sources name were filed as leads.

## Next

Both topics are gone from the queue, and REF-00987 with them. `next-run` names Australia in English next (disabled people's own work, occupational therapy, and the code), and REF-01028 to clear first.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-24-research-run-9-topics-sv'` for any table (withdrawn figures carry `retired_at`).
