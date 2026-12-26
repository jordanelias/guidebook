# Research run 30: Switzerland in Italian — what a session of disabled people asks of public buildings, a Ticino summary of the Swiss rules, and the Danish access rules read whole

A research session: rows only, no code, schema or check changes. Counts of rows are given by the command at the end; the figures here describe a source or the run's own checks.

## What was searched

Eleven web searches in Italian for Switzerland: five for disabled people's own work, one for reviews, two for standards that rest on evidence, one for occupational therapists' work, two for rules and national guidance. All ran before anything was admitted.

**No guide to buildings by deaf, hard-of-hearing or blind people's organisations of Italian-speaking Switzerland was found, and nothing by an occupational therapy body** (GAP-1293). That is no proof that nothing exists. The search for the hard-of-hearing association gave pages on solar power and induction hobs; it was put again in other words.

## What was read

- **REF-01260, a petition of the session of persons with disabilities (Switzerland, 2026)**, 5 pages. Newly admitted as disabled people's own work (Co-1). 44 disabled people were elected to the session; its two authors, Sina Eggimann and Tatjana Binggeli, are among them and are credited. No measures.
- **REF-01261, "La costruzione senza ostacoli"**, 28 slides of the Ticino association inclusione andicap ticino (2020). Newly admitted, tier 2, as a disability organisation's restatement of a norm.
- **REF-01041, the Danish access rules (BR18, paragraphs 48 to 62)**, the queue's first source. Two of its figures had only been skimmed. It is now read whole and all its measures and duties are recorded.

## Judgments the owner may want to look at

- **What disabled people in Switzerland ask for:** the same main entrance for everyone; fire alarms that are seen and felt and not only heard; emergency calls in lifts that deaf and deafblind people can use alone; quiet places with few stimuli; escape routes without barriers; a part in planning and inspection. They say that stairs without ramps, heavy revolving doors, missing floor guides and alarms that only sound "systematically exclude" them. These stand as findings of harm.
- **The Danish rules ask for less than the project's answers:** doors 77 cm clear, with 50 cm beside the handle, and sills of up to 2.5 cm. The answers stay at 900 mm (1200 mm for blind people) and 13 mm.
- **The Swiss summary disagrees with itself** on the worktop between sink and hob (25 to 90 cm in words, 50 to 90 cm in the drawing), and calls a bathroom of 1.8 by 1.8 m the best while asking for at least 3.8 square metres, which such a room does not reach (GAP-1292).
- **New:** a provision, escape route without barriers; a provision, check of accessibility in building applications; a quantity, the radius of a curve in a way (1.90 m).
- **No direction was set.** No sentence of the three sources says that more or less of something is better.

## The answers worked out again

The new figures bear on ramp slope, door width and threshold height. All 19 live answers were worked out again, once, after the change that slows the database's growth was taken in. **No shown value, mark or state differs.** In ten nothing at all differs but the list of figures looked at; in the others a count in the note changed, or the Swiss 25 mm joined the figures that govern threshold height (`work/answers_compared.txt`). No new judgment that two figures are about the same thing was recorded.

## The second reading, the critic and the adjudication

Every row was read by an instance that had not written it. The first reading faulted 18 of 128 rows, mostly conditions left out; the second 6 of 33; the third none of 22. After the adjudicator, 49 changed or new rows were read once more, all right. All rows of the run are marked as checked.

**The critic, another model (adversarial pass 58),** read what runs 28 and 29 had left and this run. It sustained fourteen points, none of them grave. The adjudicator

- **accepted nine whole and three in part, rejected one and left one unmended because no verb can mend it.** The gravest: rows on parking and outdoor ways named the norm SIA 500 and kinds of building that the slides do not give for them. Two norms are named on the slides, and those rows now say so. The Swiss settings had also dated the rules to 2020, where only the summary is of that year.
- corrected the notes on who wrote the petition: the organiser's list files the second author under visual disabilities, while she calls herself a deaf woman. Both are recorded; which is right is not decided.
- **found no figure, quotation or answer wrong** in all 137 rows it read.
- held that the rulings settle whether the two authors may be named with their disabilities: they are published as authors, speak for themselves, and the record of disabled people's own work must show why it counts as such (D-0178).

**What runs 28 and 29 had left unread is read now,** but for run 29's second migration, of which the script that made most of it was read, not the file line by line. Three corrections came of it: a Dutch word for ordinary care cushions stood as another name for the big cushion it is contrasted with; a note said that the Internet Archive refuses to be asked about REF-01004, where nobody had asked; and one Dutch word stands in two rows, which no verb can mend (GAP-1269).

## What was not done, and why

- **First to read on hearing in Italian:** a sheet of the same Ticino association on installations for deaf and hard-of-hearing people (2016), read but not judged, because a run takes three sources.
- **First to read on stairs in Italian:** the documentation on stairs of the Swiss council for accident prevention, 24 pages.
- A further petition of the same session on public transport, amendments of a sitting on disability in the parliament of Ticino, and leaflets on falls are staged. A thesis and a leaflet for occupational therapy could not be fetched.
- Figures no unit or quantity holds stand in GAP-1291.
- The building act of Ticino, article 30, refers to the Swiss norm and gives no measure; it is kept as a lead.
- No page was rendered. Economics was not searched or recorded.

## By hand

Nothing was changed by hand.

## What is in the repository

No file over 500 kB was committed but the database, the migration and the transcripts. **The extracted texts of the petition (5 pages) and of the slides (28, few words each) are committed whole**, because the checks look for the quotes in them; neither forbids reproduction. The file of the slides, the pages and the leads fetched and not admitted are logged by address and checksum. The organiser's list of the 44 members was left out because no check needs it and it pairs people with impairments.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`).

- New: an advisory test takes its example from the newest source and mistakes the number of a standard (SN 640 075) for a figure; it stops before its first case (`test_run_pipeline_refusals`).
- Met again: the size of the database, 71.0 MB at the start and 72.4 MB at the end; GitHub refuses 100 MB. The change that keeps an identical answer was in place but had nothing to keep, because each of the three quantities had gained figures (GAP-1285).
- Met again: a withdrawn row keeps its relations (GAP-1076); no verb moves a word filed under the wrong term (GAP-1269).

## Questions for the owner

None.

## Returns to an earlier stage

- Judgment to base: two provisions and one quantity, one of them after the second reader found a row under a provision it was not about.

## Next

Run 31 is a reading run. For the run that searches after it, `next-run` names REF-00522 to clear, then two topics in Italian: room to move along ways, and stairs, ramps and thresholds. Switzerland in Italian is gone from the queue.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-30-che-it'` for any table (withdrawn figures carry `retired_at`).
