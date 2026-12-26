# Research run 18: the European Union in English, and the German brochure on contrast read whole

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave the European Union in English (disabled people's own work, occupational therapy, standards) and REF-01033 to clear first.
Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-01033 could not be cleared.** The publisher refuses this environment and the index OpenAlex lists no open copy. A request to the Internet Archive and to the repository index CORE was refused by this session's permission check, and was not tried another way. The source is marked as having no full text; its four figures from the abstract stay unverified.
- **REF-01069, next in the queue: "Kontrastreiche Gestaltung öffentlich zugänglicher Gebäude", the brochure of the German association of blind and partially sighted people, 2016.** 31 pages in German, read whole from the copy held since 6 December. Contrast, glare, stairs, glass, doors, ways, lettering. Tier 2.
- **REF-01229: European Concept for Accessibility, 1996.** 24 pages. Drawn up at the European Commission's request by a group of experts, members of disabled people's organisations among them. Nearly all its measures stand in drawings, which were read as images. Tier 5: it binds nobody and names no study.
- **REF-01230: page of the European Federation of Hard of Hearing People on the standard EN 17210, 2024.** What the standard, which is sold, asks for people who hear badly. Tier 2 for the federation's own words; what it reports names the standard (OD-180).

## What was searched

Twelve web searches in English, each planned before it was fired.

- **The European bodies of disabled people say little on buildings that a search lists**: statements on policy, one page on EN 17210, slides (GAP-1038).
- **Occupational therapists at European level: nothing**, as in German and French (GAP-1040).
- **Standards:** the concept of 1996 is the only European set of measures for buildings found that is free to read. The standards bodies' inventory of 2011, 432 pages, was found and not read.

## Judgments the owner may want to look at

- **The European concept is graded with frameworks that bind nobody (tier 5), not with disabled people's guidance (tier 2).** Their organisations sat in the group, but the document does not say that they wrote it.
- **The Nordic countries wanted more than the rest of Europe on nearly every point where both are given**: a way of 1800 mm where people pass now and then, not 1200; a door that opens with 10 N, not 30; 450 mm beside the handle, not 200. The concept prints both. The Nordic figures are recorded as reports.
- **In the example of an institute for blind people, its users chose a yellow guide strip although white or black would have stood out more.** How many chose is not said.
- **"The higher the contrast, the better"** stands in the brochure. No direction was set from it, because it speaks of another scale of contrast than the one the quantity is defined by (GAP-1041).
- **A contrast of 0.7 alone is not enough**: black on red has it and can hardly be seen in weak light, says the brochure.

## Questions for the owner

None new. The critic asked whether a disability organisation's page that only reports a standard is tier 2; the adjudicator found the answer in the record (OD-176, OD-180, OD-181). [ASSUMPTION: OD-176 holds for later documents of the same kind — the recorder's reading, which the owner has not confirmed.]

The orchestrating session passed on, while this run was at work, a guiding question it gives as the owner's words of today: what does accessible design aim to accomplish? It was used to orient the adjudication; it was not in the ledger of this branch.

## The second reading, the critic and the adjudication

**No figure was marked verified before another instance had read it as it stands and said that it is right.** The first reading, by four instances, found 33 of 232 rows wrong in some cell; none in a value or a unit. Most were settings that left out a condition: above all, that the lighter surface must reflect at least half the light. They named 44 statements that no row held; two are not rows: one is about law, the other a principle without a measure, named in GAP-1043. Corrected and added rows were read again.

One critic of another model (adversarial pass 44) read the first migration, run 17's repairs and those of the directions session, which hold. It left ten findings and one point for the owner. A further Opus instance, which had written none of the first rows, decided them: **five accepted, three in part, two without a change to the database.** The gravest: the German association stood recorded as finding a minimum too low, when it says that a keypad does not reach it. The next: 18 rows gave the brochure and not the German standard as their origin, so that they would have carried the wrong grade. Its report is `scratchpad/session_2026-12-26-research-run-18-eu-en/qc-report.md`. Another instance then read the 24 rows it wrote or changed.

**Three figures stay preliminary**: 5837, 5854 and 5938, whose settings were faulted at the last reading; the corrections, in the readers' words, were not read again. Statements on provisions stay preliminary too: OD-191 allows the mark, but the tool still refuses it (GAP-1054).

**The repairs were not read by a second critic**: the next run's critic takes the migrations of this session after its first, with the four cells in `spot-repairs.jsonl`.

## What was not done, and why

- **To read next for the European Union in English:** the standards bodies' inventory of 2011 (a run of its own); the federation's statement on hearing loops; the guide of the AccessibleEU centre to cognitive accessibility; Autism-Europe on tourism; the Network on Independent Living on homes. The limit of three sources did not let them be judged.
- A copy of the standard ISO 21542, which is sold, is listed on a university's course page. It was not opened.
- The edition of 2003 of the European concept was not listed. The concept of 1996 leaves some figures unclear (GAP-1043).
- The research on marks on steps that the brochure speaks of has no name there (GAP-1039).
- Three older rows of the brochure (403, 405, 406) still give it as the origin of figures of standards. Applying OD-180 to older rows is a task of its own.
- The list of clauses kept with each reading is a list of pages or sections.
- No determination was computed and no page rendered. Economics was not searched or recorded.
- PDFs and saved web pages are not committed; the retrieval log says where they came from. The texts read and the page images are.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). To be mended between runs:

- a statement on a provision cannot be marked verified, though the owner allows it (GAP-1054);
- no verb corrects the quote of a relation (GAP-1049) or of an observed phrase (GAP-1050), nor the section of a gap (GAP-1055), nor a contributor's name printed in two ways;
- the term "accessible means of entry" (TERM-384) is defined for swimming pools only, and its name misled the author (GAP-1052);
- no unit holds contrast by Michelson's formula, a speed or a load.

**Slips of this session.** The first commands were logged in a folder of their own, before the session's folder was named, and were moved into it. A parameter for the load of a lift was made and taken out of the scratch copy again before anything was emitted, because the kind of quantity did not fit. Eleven figures that had passed the last reading were left unmarked by the marking script and marked in a fourth migration.

## Returns to an earlier stage

- Judgment to base: new terms (evacuation lift; safety zones or refuges; hoisting power; the speed at which people are able to move; entrance area; contrasting materials and textures), and words of the three sources for terms held.
- Judgment to research: two leads from the brochure, twelve candidates from the searches.

## Next

The European Union in English is gone from the queue, and REF-01033 and REF-01069 with it. `next-run` names REF-01018 to clear first and two topics in English, `jurisdiction-matrix-accessibility-standards` and `accessible-bathroom-and-grab-bar`. Run 19 is a reading run (OD-188).

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-18-eu-en'` for any table (withdrawn figures carry `retired_at`).
