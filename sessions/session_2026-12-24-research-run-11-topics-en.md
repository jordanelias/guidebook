# Research run 11: two topics in English, and the Korean annex read whole

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave two topics in English, `acoustics-speech-intelligibility-disability` (occupational therapy owed) and `stair-ramp-threshold-biomechanics-accessibility` (disabled people's own work, reviews, standards of organisations and occupational therapy owed), and REF-01031 to clear first.
Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-01031 (cleared first): the Korean detail standards for accessible buildings, Annex 1 of the enforcement rule.** Read whole, 22 pages. The skimmed figures were checked and stand; five were written again because their quotes were cut. Most of the run's rows come from it. The rule was amended in April 2026; the ministry's law service serves the same annex, byte for byte, for the version in force since 2 July 2026. A note at its end makes every item worded "may" a recommendation, and the rows say which.
- **REF-01186, Helle, Iwarsson and Brandt (2014), Denmark: thirty older people make lunch in a kitchen built to standard.** Ten used a wheelchair, ten a rollator, ten no aid. A threshold of 2.5 cm that met the standard stopped three of ten wheelchair users and one of ten rollator users; the upper wall shelf, at 165 cm, was out of reach for six of ten wheelchair users; the lowest shelf was worst for rollator users. Tier 3.
- **REF-01185, the position statement of the British Association of Teachers of Deaf Children and Young People (February 2026).** Noise of at most 35 dB(A) in the empty room, reverberation of at most 0.4 s, speech 20 dB above the noise. It rests on a consultation and cites no study. Held at tier 5 until OD-181 is answered.

## What was searched

Ten web searches, each planned before it was fired: seven on stairs, ramps and thresholds, two on sound, one on door sills. An eleventh listed the works that cite REF-01186.

- **No work on stairs made by disabled people, no systematic review with measures, and no guidance of an occupational therapy body was listed** (GAP-918, GAP-919). Judged from titles: thin, not proven absent. Seven works by or with disabled people on streets and access are candidates, not read.
- A scoping review of 114 studies (a candidate, read) says why figures for stairs stand on weak ground: studies of falls do not measure the stairs, and studies that measure do not count falls.

## Judgments the owner may want to look at

- **A kitchen can meet the standard and fail those it was made for.** The authors call the validity of the twelve standards poor, and warn that what serves wheelchair users need not serve others. Recorded as harms against each measure tested.
- **What height of threshold does serve is still unknown**: the study tried 2.5 cm only (GAP-917). Korea allows 2 cm where a sill cannot be avoided, on no stated ground.
- **Korea ties its steeper ramp (1:8) to people**: only in an existing building, only up to 1 m of height, and only with staff always at hand.

## Question for the owner

**OD-181: which tier does a professional body's position statement take when it cites no study?** The tier rules name professional bodies' standards at tier 2 ("evidence-based") and their design guides at tier 5. (a) Tier 2, full circle; (b) tier 5, empty circle; (c) tier 2 where the document names the studies or gives the results it rests on, tier 5 where it does not. It decides the mark beside the three figures of REF-01185, and later the statements of two American associations. Recommended: (c). Held at tier 5 meanwhile, which one command undoes. The full draft is in `scratchpad/session_2026-12-24-research-run-11-topics-en/qc-report.md`.

OD-177 to OD-180 are unanswered; the grades of REF-01140, REF-01147, REF-01155, REF-01156, REF-01162, REF-01172 and REF-01173 were not touched.

## The second reading, the critic and the adjudication

**No row was marked verified before a second instance had read it.** All rows were written as preliminary. Three instances read them against the texts and the drawings, a fourth read what was changed after that; they found no wrong number, unit or comparator, and some sixty faults of subject, setting, quote or wording, all corrected before the first migration. What is said about a provision, not a measure, stays preliminary: the tool cannot mark it.

One critic of another model (adversarial pass 35) read this run's first migration and the three repairs of run 10 that nobody had read: `data_20261224200123`, `data_20261224200127` and `data_20261224200858`. It sustained fifteen objections, found ten claims to hold and withheld one for the owner. No figure differed from its source. The gravest: the Korean duty to mark lift buttons in braille was lost where a sentence crosses a page. **The repairs of run 10 hold**; its one objection, that the record of their second reading names no row numbers, was disputed after the rows had been read again.

A further Opus instance, which had written none of the rows, decided each: **nine accepted, three in part, three disputed.** It added sixteen rows, withdrew seven and changed 37 cells by hand, each logged. Another instance then read its rows and changed settings. The report is the `qc-report.md` named above.

The author, the adjudicator and the readers are the same class of model; the critic is not. **The repairs were not read by a second critic**: the next run's critic takes the migrations of this session after its first.

## What was not done, and why

- **To read next:** on sound, the stories that 25 disabled people made with OCAD University (candidate 504, retrieved; a Word file that the full-text tool does not take); for blind people, "Building Sight" of the Royal National Institute of Blind People, 2023 (candidate 643, retrieved); on kerbs, the Scottish study of kerb heights; and "Lack of research-based standards for accessible housing" (a lead).
- The article on autistic people's life with sound (candidate 173) was refused by every address tried.
- Measures of the Korean annex for which no unit or parameter exists, or which only a drawing gives, are named in GAP-916.
- REF-01186 was read in the accepted manuscript, not in the journal's version.
- No determination was computed and no page rendered. Economics was not searched or recorded.
- PDFs and saved web pages are not committed; the retrieval log says where they came from.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New: the check of authors reads only the online date and the main title of a Crossref record, so it reports REF-01186 for a year and a subtitle that are right; `add-gap --distinct-from` keeps only the last of several flags. Known and met again: a setting once written cannot be corrected by a verb, and a sentence that crosses a page cannot be quoted whole (GAP-760).

## Returns to an earlier stage

- Judgment to base: the annex and the study brought new provisions and five parameters.
- Judgment to research: works the study cites were filed as leads, and works that cite it as candidates.

## Next

Both topics are gone from the queue, and REF-01031 with them. `next-run` names the European Union next, in German and in French, and REF-00139 to clear first.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-24-research-run-11-topics-en'` for any table (withdrawn figures carry `retired_at`).
