# Research run 8: Sweden, in Swedish

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave the item: Sweden in Swedish, which owed the work of disabled people's own organisations, of occupational therapy bodies, and the standards and codes; and REF-00992 to clear first.
Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-01172, Swedish association of the visually impaired (2015): survey of 318 street crossings.** Local groups held crossings in at least 24 municipalities against what the association asks: a kerb of 6 to 8 cm with a lowered part 90 cm wide beside it for wheelchairs, a sound signal, an arrow that can be felt, a post always in the same place. A quarter had signals; at about a third of those the sound was felt to be too low. Tier 2.
- **REF-01173, Förbundet FÖR delaktighet och jämlikhet (2020): answer to a proposal to thin out the Swedish rules for homes.** A federation whose members are disabled people sets the least sizes of the housing standard beside those proposed and goes through nine drawn flats for what a person in a wheelchair could not reach, open or turn in. Tier 2.
- **REF-00992 (cleared first): Approved Document M volume 2, England.** Read whole at last, the figures in its drawings included. The 22 figures that had only been skimmed were checked and are right.

## What was searched

Eleven web searches, one at a time, each planned before it was fired: seven for disabled people's own work, two for occupational therapists, one each for the code and for the national standard. With that everything the queue asked for was searched.

- **The most important Swedish documents could not be read.** The hearing answers of 2023 to the accessibility rules now in force have been taken down by the housing agency, and the Internet Archive refuses this machine. Six are staged with their addresses, among them the blind association's and that of people harmed by thalidomide (GAP-858).
- **Nothing of the occupational therapists' association on how to build was listed** (GAP-859), nor any document of the associations of autistic people, people with ADHD or people with intellectual disability on buildings (GAP-862). Thin, not proven absent.
- The Swedish building rules changed in July 2025 and, by a report of the association of people with impaired mobility, give no measures and name no standards any more; a further change for altered buildings is announced for 1 January 2027. Neither was checked in the rules themselves.

## Judgments the owner may want to look at

- **A figure that a source only repeats no longer counts as that source's own.** The federation repeats the Swedish housing standard, sometimes to say that it is too little: the standard gives a helper 60 cm beside a bed, the federation asks for 80. As first written, both counted as the federation's word at tier 2. The adjudicator made 20 such rows of this run and 10 of run 7 reported findings, which no determination draws a value from. Earlier runs hold at least 52 more of the same kind, left as they are (GAP-864).
- **The higher kerb is asked for with its remedy.** The blind association wants 6 to 8 cm where the road authority advises 4 to 6 cm, and asks in the same sentence for the lowered part for wheelchairs beside the post. It gives no trial for the height (GAP-861).
- **England warns against tactile warning surfaces indoors:** none is known that is sure not to trip people.
- **REF-01161 (run 7) stays at tier 2** because a university's laboratory for universal design is taken for a disability institute. That reading of the answer to OD-175 is the recorder's and unratified; the critic withheld it for the owner. If it is narrowed, REF-00468 and REF-01060 move with it.

## Questions for the owner

No new one. OD-177, OD-178 and OD-179 are unanswered; REF-01140, REF-01147, REF-01155, REF-01156 and REF-01162 keep their grades. **OD-178 now reaches REF-01172 too:** the survey was made by the association's own local groups, but the report does not say which of its makers is visually impaired. It is held at tier 2.

## The independent critic, and the adjudication

One critic of another model (adversarial pass 31) read this run's first migration and the repairs of run 7 (`data_20261224140752`, `data_20261224140806`). No quotation, value or English text differed from its source. It sustained sixteen objections and withheld two for the owner. The gravest is the first judgment above; others: harms and favourable findings without rows, and drawings said to be read on images that had not been kept.

A further Opus instance, which had written none of the rows, decided each: **thirteen accepted and repaired, three of them only in part; three true but about documents, not rows.** It wrote 42 rows and withdrew two. 63 cells were changed by hand by the adjudicator and one by the author on the second reader's advice, each logged. Its report is `scratchpad/session_2026-12-24-research-run-8-sweden/qc-report.md`.

**Run 7's repairs** held, but for the building rules of three countries that they had put under a Norwegian test report as its own figures; corrected.

Every English text was read by another instance; nine were corrected before the first migration, none after. The author, the adjudicator and the readers are the same class of model; the critic is not. The repairs were not read by a second critic: the next run's critic takes them.

## What was not done, and why

- **To read next for Sweden:** the report of 2025 by the association of people with impaired mobility on the new building rules (four pages, retrieved), then the hearing answers once the archive can be reached, then the study of steps in housing by Lund University (2022, retrieved).
- The gap on Swedish sound limits (GAP-411), listed beside this item, was not taken up: it concerns a held source whose reading would have been a fourth.
- Ten of the eleven searches read as unplanned in the check of the search log. Each plan stands on the ledger before its search, but was written through a shell shortcut that the check does not recognise. The check stays red for them.
- Several kinds of measure in the English document have no parameter to hold them (GAP-863); four parameters mix width and length and are to be split before a direction is set (GAP-865).
- No determination was computed for the project and no page rendered. Economics was not searched or recorded.
- The PDFs are not committed; the retrieval log says where they came from. The texts read are.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New: changing the evidence of a recorded conflict silently erases what stood there (caught on the scratch copy); a figure read in a drawing points at the wrong image. The engine does not see that a figure is second-hand.

## Returns to an earlier stage

- Judgment to base: the sources brought new provisions and parameters, and the adjudication one more.
- Adjudication to research: five documents passed over in the result lists were staged.

## Next

Sweden is gone from the queue, and REF-00992 with it. `next-run` names two topics in Swedish next, `accessible-circulation-geometry` and `acoustics-speech-intelligibility-disability`, and REF-00987 to clear first.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-24-research-run-8-sweden'` for any table (withdrawn figures carry `retired_at`).
