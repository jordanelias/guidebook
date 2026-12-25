# Research run 13: two topics in German, and the American wheelchair measurements read whole

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave two topics in German, `accessible-circulation-geometry` (reviews, occupational therapy and trials owed) and `acoustics-speech-intelligibility-disability` (reviews, standards of organisations, occupational therapy and trials owed), and REF-00468 to clear first.
Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-00468 (cleared first): the final report of the Anthropometry of Wheeled Mobility Project (Buffalo, 2010).** Read whole, 173 pages. 495 people in manual and powered wheelchairs and on scooters were measured: their size with the device, the room they need to turn, what they reach, how hard they can grip, and how three doors served them. The ten skimmed figures were checked and are right; six did not say for whom they hold and now do. Tier 2.
- **REF-01194: Weißgerber, Eichenauer and Baumann (Frankfurt, 2017).** 38 people with cochlear implants and 17 hearing people listened to speech in noise in a simulated lecture hall. An echo of half a second made it harder for all, by 2 to 3 dB. Three pages, held as grey, tier 3, until OD-182 is answered.
- **REF-01195: "Öffentliche Räume hörgerecht gestalten" (making public spaces fit for hearing), 2025, by the German society of people with cochlear implants.** Open counters, hearing loops, absorbers, felt under chairs, faces in view, alarms that can be seen. No measure. Tier 2.

## What was searched

Eleven web searches in German, each planned before it was fired, six on circulation and five on sound; and one index search for works that name REF-00468.

- **No review, no guidance of an occupational therapy body and no participatory study was listed in German for either topic, and no trial with wheelchair users** (GAP-953, GAP-954). All eleven used one general web engine and were judged from titles: thin, and no proof that nothing exists.

## Judgments the owner may want to look at

- **The American standard of that time leaves many out.** Fewer than half of the wheelchair users and no scooter user could turn fully in the 1525 mm it asks for. 95 percent of wheelchair users managed with 2100 mm, of scooter users with 2500 mm. The authors decline to recommend a figure (GAP-956).
- **How wide a way must be depends on the turn made in it**: 1000 mm at a right angle, 1095 mm round the end of a wall, 1700 mm to turn back between two walls (CON-0057).
- **Most wheelchair users cannot reach a point straight before them at any height unless there is room for their knees.** A height for controls says nothing without the depth beneath (CON-0058).
- **A higher limit for controls serves wheelchair users and may shut out people of small stature**; the report says so and does not say that it tested any (CONF-0007).
- **The report contradicts itself in places**, most of all on doors: it says that 860 mm takes in its widest user, while its own table gives 1008 mm (GAP-952). The rows say so.

## Question for the owner

**OD-182: what grade does a study take that stands in the proceedings of a conference which do not say that it was reviewed?** Your answer on unreviewed reports (OD-172) spoke of commissioned reports; this is not one. (a) By its method: tier 1 when it is a controlled trial, full circle; (b) grey, tier 3, warning triangle, unless the paper or the proceedings say that it was reviewed; (c) tier 3 without the warning. It decides the mark beside the figures of REF-01194 and of later conference papers. Recommended: (b). Held as (b) meanwhile, which the ordinary commands undo.

OD-177 to OD-181 are unanswered; the grades of REF-01140, REF-01147, REF-01155, REF-01156, REF-01162, REF-01172, REF-01173 and REF-01185 were not touched.

## The second reading, the critic and the adjudication

**No row was marked verified before a second instance had read it.** Four instances read the rows against the texts before the first migration and found no wrong number, unit or comparator; about ninety faults of subject, setting, quote or group were listed and some fifty statements named as missing. All but three corrections were taken: those three concern sentences that cross a page. The critic rightly objected that these three rows were marked as checked all the same; they were corrected, read again and marked anew. What is said about a provision, not a measure, stays preliminary: the tool cannot mark it.

One critic of another model (adversarial pass 37) read the first migration and the two repairs of run 12 that nobody had read: `data_20261224224735` and `data_20261224224736`. It makes fourteen points, recorded as twenty findings: fourteen sustained, six claims found to hold. No figure differed from its source. The gravest: REF-01194 stood as tier 1 and was made to say that a German limit for echo is too lax, which it does not say; and run 12 had joined the lower and upper ends of rails under a name that fits neither. **The rest of run 12's repairs hold.**

A further Opus instance, which had written none of the rows, decided each of the fourteen points: **nine accepted, four in part, one left open** (contact addresses printed in the published documents, which stand in the saved texts). Its report is `scratchpad/session_2026-12-24-research-run-13-topics-de/qc-report.md`. It wrote seven rows, withdrew four and changed twelve. Another instance then read those nineteen: no figure, unit or comparator was wrong; nine rows and three texts were unclear or incomplete and were corrected in its words.

The author, the adjudicator and the readers are the same class of model; the critic is not. **The repairs were not read by a second critic**: the next run's critic takes the migrations of this session after its first.

## What was not done, and why

- **To read next on circulation in German:** the Swiss study of a design wheelchair for public transport (candidate 707, retrieved, read once); it is made for trains. What cites REF-00468: a dissertation of 2025 on the lived experience of wheelchair users with turning and passing (candidate, no address given).
- **To read next on sound in German:** the Austrian report on the foundations of inclusive acoustics (candidate 701), and a paper of 2014 on echo and cochlear implants (a lead).
- The guide of a Latvian disability organisation (candidate 687) was tried again: every connection to the Internet Archive is cut off from here.
- The other unread leads of both topics were not settled: 80 on circulation and 38 on sound stood in the queue at the start.
- Heights of head, eyes and armrests, and the place of the floor before a thing to be reached, have no parameter (GAP-951). Echo given in milliseconds stands in words, because the database has no such unit.
- The charts of the American report were not measured; some of its tables are pictures.
- No determination was computed and no page rendered. Economics was not searched or recorded.
- PDFs and saved web pages are not committed; the retrieval log says where they came from.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New: no unit for milliseconds; a quote once written cannot be lengthened; a title and a note on citation mining cannot be corrected by a verb. Met again: a setting cannot be corrected (GAP-528), a sentence that crosses a page cannot be quoted whole (GAP-760). The step that marks rows as checked does not read the readers' answers; a later run should mark only rows whose reader left nothing open. The safety check of the harness refused one command that cleared this session's own loader files; it was run in the guarded form the refusal names.

## Returns to an earlier stage

- Judgment to base: two new provisions (emergency call button; counter marked as good to hear in), and wider names for two measures joined by run 12.
- Judgment to research: seven works cited by the sources were filed as leads, five that name REF-00468 as candidates.

## Next

Both topics are gone from the queue in German, and REF-00468 with them. `next-run` names the European Union in French next, and REF-01032 to clear first.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-24-research-run-13-topics-de'` for any table (withdrawn figures carry `retired_at`).
