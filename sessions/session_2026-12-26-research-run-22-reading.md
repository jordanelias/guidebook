# Research run 22: a reading run. Finland's decree on accessible buildings, and two statements by deaf people in Canada

A research session: rows only, no code, schema or check changes. It is the second reading run (OD-188).
Counts of rows are given by the command at the end; the figures here describe a source or the run's own checks.

## What was read

- **REF-01017, Finland's decree 241/2017 on the accessibility of buildings**, whole, in Finnish. Tier 6. It was held already, but only its paragraph on ramps had been read. It now gives measures for ways, ramps, parking, doors, thresholds, turning, lifts, toilets and wash rooms, and what halls, hotels and swimming pools must have.
- **REF-01240, "Universal Design" (2015)** and **REF-01241, "Position Paper on Inclusive Emergency Alerting in Canada" (2024)**, both of the Canadian Association of the Deaf, whole. Tier 2, as the owner ruled for statements of disabled people's organisations (OD-176). The first was marked by an earlier run as the first to read next on deaf people in Canada.
- **REF-00979, which the queue named first, could not be read whole.** It is sold; the journal refuses this environment, and OpenAlex and Semantic Scholar know no free copy. It is marked so; its two figures stay skimmed.

None of the three sources is among those whose pages hold words as pictures.

## Judgments the owner may want to look at

- **What deaf people ask of a building besides alarms:** corners that are rounded or cut so that one sees who is coming, windows and mirrors inside, floors that carry a stamp of the foot, walls without busy patterns, light good enough to sign by. No source held gives a measure for any of it (GAP-1149).
- **The paper on alarms says why sound alone is not enough**, asks for alarms that are seen and felt in new homes and public buildings, and gives no brightness, no rhythm of flashing and no strength of vibration. It does not speak of people whom flashing light harms (GAP-1148).
- **Finland asks that a disabled person can use the toilet and the changing room with a helper of any gender.** The guidebook had no word for this; it has one now, beside words for the gap behind a toilet and for how often a corridor needs a place to turn.
- **Two sizes of turning space in Finnish homes:** 1300 mm in ordinary homes with a lift, 1500 mm in homes for assisted living.
- Finland's decree states nothing on reach heights, the force to open a door, contrast or signs that can be felt (GAP-1147).

## Origins of older figures (plan of 26 December, step D2)

A figure taken from a rule is to show the rule's mark, not that of the guide that repeats it (OD-180). Read against their sources and changed: the remaining figures with the mark of the Québec code in REF-01139, those of REF-01119 taken from a German standard, and those of REF-01173 taken from the Swedish standard for homes.

- **Left as they are, because the work named is a study or a guide:** the rows that name studies, those that name guidance sheets, and three of REF-00468, where the study tried the American standard's figure on its own people and would keep it; they are recorded as confirming it.
- **Two figures of the Dutch decree on buildings** (REF-01021) were put right when the ramp answers were worked out again.
- **Three rows of the Norwegian booklet on toilets** (REF-01156) no longer name a standard as their origin: the booklet says that its measures come from its members' experience and agree with the standard. Their origin stays open.
- **Waiting (GAP-1146):** three figures on contrast and one doubled figure on ramps.

## Problems of the tools, closed or left open

Each was tried on a copy of the database before it was closed. Closed as wholly mended: GAP-1033, 1049, 1050, 1053, 1054, 1055, 1062, 1064, 1072, 1073, 1074, 1075, 1086, 1087, 1090, 1091, 1094. **Left open: GAP-1089.** The word None is refused now, but no verb corrects an expectation already stored, and a plan fired through a shell function is still not seen.

Rows that had waited for these verbs: the guessed tiers of three leads were corrected, a Canadian word for tactile paving was added to its term, and a Finnish guide's figure was tied to the decree it repeats.

## Eleven answers worked out again

The Finnish figures on ramp slope and door width made a blocking check fail, because the answers of value session 1 did not list them. The brief had forbidden this run to write answers; the coordinating session, asked, told it to work the eleven out again. **No shown value, mark or state differs**, nor do the figures and sources each answer rests on; the comparison is `scratchpad/session_2026-12-26-research-run-22-reading/work/answers_compared.txt`. The questions in plain words that stand beside the answers are untouched. The mark for unverified sources was emptied by hand again on the two ramp answers where value session 1 had emptied it (GAP-1144). The answers are to be worked out once more when the engine's rule for the shown value is changed (GAP-1137).

## The second reading, the critic and the adjudication

**No figure or statement was marked verified before another instance had read it as it stands and said that it is right.** The first reading, by four instances, faulted 40 of 128 rows in some cell. No number was wrong. Most faults were settings that left out a condition or an exception. Three statements stay preliminary (7558, 7559, 7572): they were faulted at their third reading, corrected in the reader's words, and not read a fourth time.

One critic of another model (adversarial pass 49) left fourteen findings to decide. A further Opus instance, which had written none of the rows, accepted nine and five in part. **The gravest: Finland allows a ramp of 8 percent only where the whole height difference is at most 1000 mm, and the figure stood as if it always held.** It hangs on its condition now, and so do the landing and the rise that belong to it. The author had also named one study as the ground of links it does not speak to; those are undone. The report is `qc-report.md` in the folder of this session. Other instances then read the rows it had changed.

The critic only sampled value session 1's migrations and found that its two hand changes hold. **The repairs of this run were not read by a second critic**: the next run's critic takes the migrations of this session after its first, with the rest of value session 1's.

## What was searched

Three searches in English for the international standards body ISO, one of each kind the queue owed: disabled people's organisations, occupational therapists, and the standard itself. The first two found nothing on ISO 21542 by title. The standard in force (2021) is sold; a free sample is listed. Three leads are staged. Neither search was tried in a second wording.

## What was not done, and why

- **Rule R1 fails for this run:** the two statements were admitted before its own searches for disabled people's work. Both are such work, found by run 16's search for it (search 575), and the database says so. No exemption was written, on the coordinating session's word; the check is being corrected so that it reads that link.
- The Finnish decrees on handrails, guards, outer doors and exits, and the ministry's guide (GAP-1147); the Canadian codes and standards on alarms (GAP-1148).
- No direction was set: no sentence read says that more or less of a measure is better for disabled people.
- No page was rendered. Economics was not searched or recorded.
- Web pages and PDFs fetched and not used are not committed; the retrieval log says where they came from.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). Met in this run, to be mended between runs:

- any new figure on a quantity with a live answer turns a blocking check red until the answer is worked out again (GAP-1166), so reading and answering cannot be done apart;
- no cell of a figure can be changed while a live answer lists it, even one the answer sets aside (GAP-1163);
- a citation look put off cannot be logged after the other direction was made (GAP-1164);
- a page whose text stands only in a script yields an empty reading without a warning (GAP-1165);
- a saved file cannot be tied to its source afterwards (GAP-1167).

## Questions for the owner

None. For his information: he moved four named documents of disability organisations to tier 2 (OD-176). That later documents of the same kind, such as the two read here, follow that answer is the recorder's reading, marked as unconfirmed in the ledger.

## Returns to an earlier stage

- Judgment to base: seven new terms, two of them quantities, and Finnish words for terms held; the definition of the space beside a door was widened, because most rules measure it from the edge of the door (GAP-1150).
- Judgment to research: three leads.

## Next

The queue has done with ISO in English. It names REF-00983 to clear first, then two topics in English: contrast, and listening systems. The next reading run is run 25.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-22-reading'` for any table (withdrawn figures carry `retired_at`).
