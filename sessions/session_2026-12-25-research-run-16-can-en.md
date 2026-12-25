# Research run 16: Canada in English, and the British guidance on tactile paving read whole

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave Canada in English (disabled people's own work, occupational therapy, and the standards and codes) and REF-01070 to clear first.
Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-01070 (cleared first): "Guidance on the Use of Tactile Paving Surfaces", British transport department, 2021.** 82 pages, read whole with the drawings of 30 pages. Heights of studs and bars; depth of the paving at crossings, steps, level crossings and platforms; dropped kerbs; paths to follow. Tier 5. The four figures skimmed before were right; a fifth statement stood under the wrong heading and was written anew.
- **REF-01214: "Quiet Waves", Canadian Association of the Deaf, 2025.** 38 pages. 88 deaf, deafblind and hard of hearing people interviewed in sign language by deaf interviewers. Co-1: the report calls itself Deaf-led and Deaf-produced, and names its team, who are credited.
- **REF-01215: Chidiac and Reda, a paper of 2026.** 20 pages. Five people with intellectual or developmental disabilities in ten public buildings that had been altered to meet the standards in force, and what the authors then ask of the Canadian standard. Tier 3.

## What was searched

Fourteen web searches in English, each planned before it was fired: nine for disabled people's own work and occupational therapy, three for standards and codes, one for a review, one for a trial. One look in a citation index for works that cite the paper.

- **The national standard on accessible buildings (CSA/ASC B651:23) and the national building code of 2025 were not read** (GAP-1009). The standard is free on its publisher's site, which refuses this environment; the code's text did not come up.
- **Occupational therapists:** two searches found one paper, held already in French and without measures (GAP-1010).
- **Deafblind people:** nothing by or about them came up (GAP-1011).

## Judgments the owner may want to look at

- **Deaf people in Canada ask for a light alarm in every room where a person can be alone.** They tell of alarms that miss bedrooms and bathrooms, or are too small to see in bright places. No brightness or size is given (GAP-1008).
- **Buildings altered to meet the standard still failed five people with developmental disabilities**: dim or uneven light, echo, small and low signs, no seat in long hallways. The authors say that the standard describes what is wanted on understanding and gives no specifics.
- **Tactile paving helps blind people and troubles others.** The British guidance says so itself and asks for as little of it as will do its work. Recorded as a conflict (CONF-0009); its account of kerbs at crossings is added to CONF-0003.
- **A field that warns works only with room to stop.** Depth and distance from the danger belong together (CON-0069).
- **The limit of 50 dB in the paper is at second hand**, from work on autistic children in schools that nobody here has read. It should decide nothing until that is read.

## Questions for the owner

None new. OD-177 to OD-182 are unanswered; no grade of the sources they concern was touched.

## The second reading, the critic and the adjudication

**No figure was marked verified before another instance had read it as it stands and said that it is right** (GAP-990). Five instances read the first 237 rows, 44 of them wrong in some cell; no value, unit or comparator was wrong. The faults were conditions left out, a heading that did not fit, or a group taken from another half of a sentence. One value had lost its first words and said the opposite of the source: that a kerb, and not its absence, is essential to wheelchair users. It was mended before anything entered the database. Corrected and added rows were read again, some twice more, until each was found right. Statements on provisions stay marked preliminary, since no verb can mark them otherwise.

One critic of another model (adversarial pass 41) read the first migration and run 15's repairs: `data_20261225032645`, `data_20261225032649`, `data_20261225032712`, `data_20261225032747` and `data_20261225032822`. **In the database those repairs stand as their report says, but one was wrong:** row 5053 named a French order that its source does not name; the name is taken out. The critic could not fetch the order again, nor could the adjudicator, so what it says of the other rows rests on run 15's two readings. No wrong number and no wrong quote was found in this run's rows.

A further Opus instance, which had written none of the rows, decided the nine points: **five accepted, three in part, one disputed.** Its gravest correction was its own finding: thirteen rows on light alarms, screens and texts were tied to the need for touch, of which the report says nothing there; a reader could have taken a light alarm as an answer for a deafblind person. The seventeen rows it wrote or changed were read by another instance; all are right. Its report is `scratchpad/session_2026-12-25-research-run-16-can-en/qc-report.md`.

The author, the readers and the adjudicator are the same class of model; the critic is not. **The repairs were not read by a second critic**: the next run's critic takes the migrations `data_20261225043219` and `data_20261225043221`, with the two cells in `spot-repairs.jsonl`.

## What was not done, and why

- **To read next for Canada in English:** the final report of the Ontario committee on built places (2025); Schedule C of the Nova Scotia building regulations, which replaces the access section of the national code there; the guidelines of CNIB for blind people; the two position papers of the Canadian Association of the Deaf; the Carleton report on neurodivergent people. All are staged. British Columbia was named in one search, which listed nothing of it.
- **For Britain:** Inclusive Mobility, the wider guidance (REF-01217, a lead).
- Measures with no parameter are named in GAP-1006 and GAP-1012, among them the width and spacing of bars.
- The critic did not reach the terms, the links to groups, the gaps or the notes on candidates; the adjudicator looked at gaps, terms and links, and did not read the tables of participants' words against the text again (the second readers had).
- The list of clauses kept with each reading is a list of pages, as in earlier runs.
- No determination was computed and no page rendered. Economics was not searched or recorded.
- PDFs and saved web pages are not committed; the retrieval log says where they came from. The texts read are.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New: the tool that draws pages counts them from zero while everything else counts from one; no verb corrects the year or note of a lead.

**Slips of this session.** Eighty-eight rows were refused at the first try for two cells that must agree, and written at the second. Four images of wrong pages were drawn and are named in the log only. A request to the citation index with a dummy number was fired once as a trial; it looked for nothing.

## Returns to an earlier stage

- Judgment to base: ten new terms, two of them quantities (the distance of a tactile field from a platform edge; the slope of the kerbs beside a dropped kerb).
- Judgment to research: seven leads, and one candidate from the citation index.

## Next

Canada in English is gone from the queue, and REF-01070 with it. `next-run` names two topics in English next, people who are blind or see badly in buildings and accessible design that fails, and REF-01083 (the Norwegian building rule) to clear first.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-25-research-run-16-can-en'` for any table (withdrawn figures carry `retired_at`).
