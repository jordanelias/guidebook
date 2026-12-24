# Research run 6: Norway, in Norwegian

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave the item: Norway in Norwegian, which owed the work of disabled people's own organisations,
of occupational therapy bodies, and the standards and codes. Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-01105 (cleared first): six people who are blind or partially sighted, in homes built to the Lifetime Homes standards in Northern Ireland.** Read whole at last. Wide inner fire doors were too heavy for a
  woman of 83; heating controls and meters could not be read; low-energy lamps gave too little light for two people, while one disliked light. It measured nothing.
- **REF-01156, Norges Handikapforbund (2012): toilets and bathrooms, details that matter.** Eight pages by the association of disabled people. It asks for a turning circle of 1.6 m where the building rules had 1.5 m,
  and shows what goes wrong: wall-hung toilets shorter than the wheelchair, support rails that do not fold up, washbasins built in. Tier 2.
- **REF-01155, Norges Døveforbund (2024): guide to universal design.** Four pages by the association of the deaf: less glass, plain dark backgrounds for signing, no patterns, horseshoe and round tables, light on faces,
  alarms that are seen and felt. No measures and almost no reasons. Tier 2.

## What was searched

Twelve web searches, one at a time, each planned before it was fired. All kinds the queue asked for were covered: seven for disabled people's own work, two for occupational therapists, one each for the code and the national standards,
and one for research with disabled co-researchers.

- **No document of the Norwegian association of occupational therapists was found** in two searches (GAP-826). Two cities' design tools edited by occupational therapists were.
- **No work by autistic people, and no study with disabled co-researchers on buildings, was found** (GAP-831). Both are thin, not proven absent.
- The standards and codes were located and not read. The building authority proposed changes in 2024, among them a new section on turning space; whether they are in force is not known (GAP-827).

## Judgments the owner may want to look at

- **OD-178 reaches these two Norwegian guides too.** They stand at tier 2 meanwhile, the more cautious choice. The booklet bears on the question from both sides: it says that its details rest on the experience of members who use
  manual and powered wheelchairs, and that its requirements build on the rules and agree in the main with the national standard.
- **Three of the booklet's measures are not counted as its own voice:** 0.85 m from the wall to the front of the toilet, a seat at 0.48 to 0.50 m, rails at 0.8 m. A tribunal's ruling quotes the same figures from the national standard and
  from a building institute's sheet. Neither is held, so other figures of the booklet may stand there too (GAP-828).
- **A wider door is often a heavier one.** One man valued the width, one woman could not open the door. Recorded as a connection.
- **A short toilet cancels the space beside it.** A person in a wheelchair cannot come far enough back and may fall when moving over. Recorded as a connection.

## The independent critic, and the adjudication

One critic of another model (adversarial pass 29) read this run's first migration and the repairs of run 5 (`data_20261224095314`, `data_20261224100140`), which nobody had read since they were made. No quotation, value or page differed from
its source. It sustained sixteen objections, three of them grave: the standard's figures credited to the association; more figures of the French rules credited to the French association of run 5; and the booklet tied to a search that had not led to it.

A further Opus instance, which had written none of the rows, decided each: **all sixteen accepted, three only in part, and repaired.** It withdrew 12 rows and wrote 28, moved several statements to the term they speak of, retyped general words that stood as
synonyms of narrow terms, and changed 70 cells by hand, each logged. (The run changed five more, on the advice of the readers of the translations.) Its report is `scratchpad/session_2026-12-24-research-run-norway/qc-report.md`. Every English text was read by another instance.

**Run 5's repairs:** the 22 figures given to the French rules, the rows withdrawn and written and the cells changed by hand were found right, but the repair was incomplete. Four more rows now name the rule or the state's guide, and the rule's own
measures for feet and knees under a washbasin have rows. **One connection of run 5 was false and is withdrawn:** that a corridor of 90 cm must widen at a door; the French rule gives both the same width.

The adjudicator and the author are the same class of model; the critic is not. The repairs were not read by a second critic: the next run's critic takes them.

## What was not done, and why

- **The first Norwegian source to read is staged, not read:** the same association's 64 pages of 2017 on accessible buildings and outdoor areas (REF-01157), which sets its own requirements beside the rules. It is too large for the limit.
- After it: the letter of the association of the blind of 2015, with measures for step marking and warning domes; the letter of 2014 on why the tests at Gjøvik cannot carry a smaller turning circle; a wheelchair user's letter of 2017 on support rails.
- Four such documents were opened to choose between them, first from unlogged copies; the logged files were later shown to be the same bytes.
- REF-01140 and REF-01147 were left at their tier (OD-177, OD-178). The adjudicator did correct where single figures of REF-01147 come from.
- No determination was computed and no page rendered. Economics was not searched or recorded.
- The PDFs are not committed; the retrieval log says where they came from. The texts read are.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). The web search tool returns a written answer beside its links, and only the links are saved; notes that rest on that answer can be checked in the transcript only. Several cells still have no verb
that corrects them, which is why so many were changed by hand.

## Returns to an earlier stage

- Judgment to base: the sources brought new terms and three parameters, and the adjudication four more terms; the readings were recorded at the enlarged catalogue.
- Adjudication to research: the booklet's admission was moved to the search that led to it.

## Next

Norway is gone from the queue. `next-run` names two topics in Norwegian next, `accessible-circulation-geometry` and `acoustics-speech-intelligibility-disability`, and REF-01106 to clear first.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-24-research-run-norway'` for any table (withdrawn figures carry `retired_at`).
