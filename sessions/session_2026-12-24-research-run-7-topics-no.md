# Research run 7: circulation geometry and acoustics, in Norwegian

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave two topics in Norwegian, `accessible-circulation-geometry` and `acoustics-speech-intelligibility-disability`, and REF-01106 to clear first.
Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-01161, Gjøvik University College (2014): tests with wheelchairs and rollators.** The report behind the smaller turning space proposed for Norwegian dwellings, which this project knew only from those who objected to it. People who use their own chairs and rollators drove a ramp at five slopes,
  passed a door and turned in a corridor made narrower step by step. It concludes: 130 by 180 cm to turn, or 160 by 200 cm with an attendant; 30 cm of wall beside a door; 1:10 at the steepest. Tier 2.
- **REF-01162, Institute of Transport Economics (2023): sound at home and hearing loss.** Made with the association of hard-of-hearing people (HLF) and the Institute of Public Health. Of 307 members, about half always or often cannot follow speech when a kitchen fan or dishwasher runs. Norway sets no limit on reverberation in homes;
  0.7 to 0.8 seconds was measured in new flats, where 0.4 to 0.6 would help. Grey, tier 3, until the owner answers OD-179.
- **REF-01106 (cleared first): blind and partially sighted doctors in the hospital where they work, Beijing.** Read whole at last. Patterned floor tiles and rich colours confuse; a regular sequence of rooms helps; cars at the entrance are a strain.

## What was searched

Ten web searches, one at a time, each planned before it was fired: every kind the queue asked for, four for circulation and six for acoustics.

- **No systematic review of the space wheelchair users need, and no document of the association of occupational therapists,** was listed (GAP-849). Design tools and reports of cities were, and are staged.
- **No hearing answer or guide on sound of the association of hard-of-hearing people was listed** (GAP-847), although REF-01162 names one of 2018 and announces a guide. Thin, not proven absent.

## Judgments the owner may want to look at

- **The turning space of 130 cm did not suffice for everyone tested.** At 130 cm one person found the turn hard and one impossible; at 140 cm no one did, attendant-steered powered chairs aside.
- **160 cm with an attendant is contradicted by the report's own table.** Three of nine powered chairs steered by an attendant were hard or impossible to turn at that width; only at 180 cm did none have such trouble. The report also disagrees with itself between summary and table (GAP-844). Neither figure should be shown without this.
- **The acceptance of 1:10 rests on the stronger users.** Seven of the 16 disabled people did not go the full distance at 1:10, many users of all-round chairs could not be recruited because they do not drive uphill, and no powered chair was tried on the long ramp (GAP-845).
- **REF-01161 is tier 2 because its publisher is a laboratory for universal design,** which the recorded reading of OD-175 counts as a disability institute. That reading is the recorder's and unratified; the run first filed the report as grey.

## Open question for the owner

- **OD-179: is a review by a named colleague inside the publishing institute, in a project made with a disabled people's organisation, enough for a report not to be grey?** REF-01162 states a review by a research leader of the institute, who is not an author; the association helped with the questions and found the respondents, but no author
  is named as writing for it. If it is enough, its figures lose the warning sign and stand as tier 3 research; if not, they keep it, and a value that rests on such reports alone is not shown. Grey meanwhile, the more cautious choice.
- OD-177 and OD-178 are unanswered. REF-01140, REF-01147, REF-01155 and REF-01156 keep their grades.

## The independent critic, and the adjudication

One critic of another model (adversarial pass 30) read this run's first migration and the repairs of run 6 (`data_20261224123305`, `data_20261224123315`). It found every quotation in its source and every hand fix of run 6 in the database as logged. It sustained sixteen objections. The gravest: the grade of REF-01161;
that the source row of REF-01162 did not name the association of hard-of-hearing people as a partner; and that people who gave up on the ramp at 1:10 had no row.

A further Opus instance, which had written none of the rows, decided each: **fourteen accepted, two of them only in part, and repaired; two rejected.** It withdrew 2 rows and wrote 31, reassuring findings as well as harms. Rejected were an objection to the order of reading and review, which no cell misstates, and one to three
links of run 6 that stand only on withdrawn rows. 47 cells were changed by hand by the adjudicator and three by the author on the second reader's advice, each logged. Its report is `scratchpad/session_2026-12-24-research-run-7-topics-no/qc-report.md`.

**Run 6's repairs** held, but for five rows that named a rule or a sheet as the thing repeated and mixed the ground for it into the same cell, or left the association as the root; corrected.

Every English text was read by another instance; none was wrong, and four settings were corrected or completed. The author, the adjudicator and the readers are the same class of model; the critic is not. The repairs were not read by a second critic: the next run's critic takes them.

## What was not done, and why

- **Leads of the two topics that were staged before were not worked through first,** as the routine asks. Most are in English or belong to other languages; the Norwegian ones were weighed against the test report, which they answer.
- **To read next on circulation:** the same laboratory's report of 2016 on the force to open a door and on handrail heights (retrieved, 61 pages, candidate 534; tier 2 for the same reason), then the letter of the association of disabled people of 2014 on why the tests cannot carry a smaller turning circle (candidate 507).
- **To read next on acoustics:** Knudtzon 2011, on how people with a visual or a hearing loss live with sound in halls, restaurants and offices; not located.
- The rules of other countries listed in REF-01161 at second hand were left but for three Nordic turning circles that its text uses (GAP-846).
- The adjudicator did not read the test report's pages on equipment, some on method, most statistical tables, nor REF-01106 whole again.
- No determination was computed and no page rendered. Economics was not searched or recorded.
- The PDFs are not committed; the retrieval log says where they came from. The texts read are.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`): nine kinds, mostly cells that no verb corrects. The scratch copy was built again twice before the first migration, once because printed page numbers of REF-01162 had been written one too high; nothing wrong left the scratch copy.

## Returns to an earlier stage

- Judgment to base: the sources brought new provisions, and the adjudication two more terms.
- Adjudication to evidence: the grade of REF-01161 and the cells that say who made REF-01162.

## Next

Both topics are gone from the queue, and REF-01106 with them. `next-run` names Sweden in Swedish next, and REF-00992 to clear first.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-24-research-run-7-topics-no'` for any table (withdrawn figures carry `retired_at`).
