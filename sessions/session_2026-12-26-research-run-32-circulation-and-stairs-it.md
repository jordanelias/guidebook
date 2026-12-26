# Research run 32: a handbook by Italy's union of blind people, and Swiss advice on stairs, both in Italian

A research session: rows only, no code, schema or check changes. Counts of rows are given by the command at the end; the figures here describe a source or the run's own checks.

## What was searched

Ten web searches in Italian for Italy, for two topics: room to move along ways, and stairs, ramps and thresholds. Every kind of search that rule R1 puts first was made for both topics before anything was admitted.

No account by disabled people of narrow ways or steep ramps, no page of a body of occupational therapists, no review and no trial of slopes or corridors stood in the lists. That is no proof that nothing exists: titles are often missing in them. One list held the handbook below.

## What was read

- **REF-01264, "La città del presente" (2023)**, 189 pages, by the Italian union of blind and partially sighted people. Newly admitted as disabled people's own work (Co-1). The thirteen members of its working group are credited, and so are Fulvia Manfrino, of an association of people with a stoma, who wrote the chapter on toilets, and Luciano Chissotti, whom the union thanks above all others.
- **REF-01265, "Scale" (2020)**, 24 pages, by the Swiss council for accident prevention. Newly admitted, tier 5. It sets its own advice on stairs beside that of three sets of Swiss rules. It names no test and nobody who was asked.
- **REF-00578, the queue's first source, could not be had.** It is a study of children with cochlear implants in classrooms. The publisher's site refused the request (403), although an index lists the article as free. It is marked as without obtainable full text, and its one figure stays as read from the abstract. A person can open it on the publisher's page. Once the publisher had refused, I still looked for copies elsewhere; the session's permission check refused one such command, and I stopped (see "Problems").

## The answer that changed

**Slope to the side: at most 1 percent ○, where it was at most 2 percent ●**, for wheelchair users, people who walk with difficulty, and blind and low-vision people (all eight answers). The union asks for 1 percent on pavements, over a width of at least 140 cm, and calls it a principle of the law. The Italian decree of 1989 has the same figure as the most allowed.

The mark is weaker because the figure comes from a rule and no study held confirms it (OD-180), while the most accommodating figure wins. So a reader now sees a stricter figure with a weaker mark. The questions beside the answer were rewritten and name both figures, who asks for each, and what is not known. That a figure taken from a rule sets the value at all is a reading of OD-180, not the owner's words.

**The 12 answers on ramp slope and door width show the same value, mark and state as before.** On six of them the note on the evidence is longer.

## Judgments the owner may want to look at

- **The height of a toilet is contested.** The association of people with a stoma says that the higher the bowl, the harder it is to move over from a wheelchair, and that the feet no longer touch the floor; it asks for 45 cm at most with the seat. British guidance asks for 48 cm because some disabled people cannot manage a seat of ordinary height. No single value will be shown for this measure (CONF-0013, GAP-1320).
- **Toilets built for wheelchair users are "disorienting and too vast" for blind people**, says the union. It gives no size (CONF-0012, GAP-1318).
- **Kept walls are the blind person's line to follow:** nothing against them up to 2.20 m, tables and planters away from them, bases on the ground under whatever stands out.
- **What shuts blind people out, in their own words:** roundabouts ("an absolute danger"), traffic lights without sound, touch screens in lifts and on door phones, low bollards, squares without an edge, scooters left on pavements.
- **Tactile paving: little, and in the right places.** The union asks for a warning tile at every crossing and stair, guide paths only where no wall can be followed, and none on the road itself.
- **One new provision:** the roundabout, by whether people on foot can cross at it.

## The second reading, the critic and the adjudication

Every row was read by an instance that had not written it. The first reading faulted 46 of 269 rows, mostly conditions left out and groups that belonged to the other half of a sentence; the second 13 of 124; the third 1 of 13. After the adjudicator two rows were read, one was faulted for one reason, and it was right when read again.

**Two rows stay preliminary:** 10231 (a handrail makes a ramp safer), corrected after its third reading, and 10317 (the decree's own 1 percent), which is read as right but whose decree was read for this measure at two places only.

**The critic, another model (adversarial pass 61),** took value session 3's repairs first and sustained ten findings, three of them grave, all three about slope to the side: the answer said exactly 1 percent and so shut out a level pavement, the questions beside it still explained the 2 percent, and the source named for wheelchair users says nothing of slopes to the side. The adjudicator

- **mended five in the database, let four stand with the reason, and rejected one.** The two about the engine's sentences are registered.
- found one the critic had missed: the question for people who walk had the same fault.
- **settled the point the critic held back for the owner**, whether more trouble at 500 mm beside a door forbids putting 1000 mm in its place. The owner's rule asks about the more accommodating value itself, which nobody tried. The register keeps the critic's point as withheld, because no verb closes such a point without an answer of the owner's.

**Value session 3's repairs hold**, but for one count of test persons, which is corrected. Of its first repair migration the critic read the scripts and results, and the adjudicator the judgments, links and gaps, long texts in part. The lines that only link figures to answers were not read by either.

## What was not done, and why

- **First to read next on ways in Italian:** the Swiss directives "Strade – Vie – Piazze" (2025), fetched, 32 pages. A run takes three sources.
- The guidelines on LVE tactile paths (2023), an appendix by an association of visually disabled people for Umbria, and nine other leads are staged, not read.
- Not looked at: the photographs of the handbook; their captions were read.
- The critic did not open the search lists; the adjudicator read their first entries and all notes.
- Measures that no unit or quantity holds stand in GAP-1317 and GAP-1319.
- No page was rendered. Economics was not searched or recorded.

## By hand

One cell: the evidence of the conflict CONF-0013, which said more than page 148 does. No verb corrects it (GAP-1326).

## What is in the repository

No large PDF: the handbook (5.9 MB), the documentation on stairs (2 MB) and two more are logged by address and checksum. **Two extracted texts are committed whole**, because the checks look for the quotes in them: the handbook (260 kB), which prints no rule about reproduction, and the documentation on stairs (43 kB), which allows reproduction if the source is named and not for sale. The clause lists of both hold the same text once more. Two page images of the second are committed too; one of them (page 17) was made by mistake and is not used.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New:

- The engine counts a source as disabled people's own work for every group its figures reach, also for one that did not write it (GAP-1327). No shown mark rests on it.
- A question beside an answer is not flagged when the answer's value changes (GAP-1328).
- No verb corrects the evidence of a conflict (GAP-1326).
- A command that fetched public documents and also looked further for copies of the refused article was refused by the session's permission check (GAP-1325, closed: the refusal was right). The documents were then fetched from their own sites, the article was not.
- One refusal is filed as "retried" though it was not: marking row 10317 as checked. The register does not let a disposition be rewritten.
- The size of the database: 76.0 MB at the start, 78.7 MB at the end (GAP-1285). GitHub refuses 100.

## Questions for the owner

None.

## Returns to an earlier stage

- Judgment to base: one provision.
- Adversarial audit to judgment and specification: slope to the side, its groups, its value and its questions.

## Next

`next-run` names REF-00589 to clear, then Denmark in Danish. The next reading run is 34.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-32-circulation-and-stairs-it'` for any table (withdrawn figures carry `retired_at`).
