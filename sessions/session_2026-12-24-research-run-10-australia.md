# Research run 10: Australia in English

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave the item: Australia in English, owing disabled people's own work, occupational therapy, and codes; and REF-01028 to clear first.
Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-01028 (cleared first): the Spanish order on accessible public space, TMA/851/2021.** Read whole, 25 pages. The 13 figures that had only been skimmed were checked and stand. Most of the run's rows come from it: ramps, stairs, lifts, kerbs, crossings, benches, toilets, parking, signs and tactile paving outdoors.
- **REF-01179, Carnemolla, Mackinnon, Darcy and Almond (2024): twelve wheelchair users in Australia on public toilets.** Each acted out the use of a public toilet and was interviewed after it. Co-produced evidence (Co-1): wheelchair users were in the research team, and two organisations of disabled people were partners. It gives no measure; it says what fails people in toilets built to the standard.
- **REF-01178, the Australian building codes board's Livable Housing Design Standard 2022, version 1.3.** What a home must have where the national code's provisions apply: a step-free way in, doors of 820 mm, corridors of 1000 mm, one toilet, one step-free shower, and walls ready for grab rails. Tier 6. It calls itself a set of minimum necessary provisions.

## What was searched

Eight web searches, each planned before it was fired: four for disabled people's own work (bathrooms; blind people, twice; autistic people), one for occupational therapy, two for codes and one for national rules. A ninth listed the works that cite REF-01179.

- **No guideline of Occupational Therapy Australia with measures was listed** (GAP-900). One search: thin, not proven absent.
- Blind Citizens Australia has many submissions to parliament and government; none is read yet.
- **The main Australian standard, AS 1428.1, is only sold** (GAP-898). Its door width (GAP-433) is still known only from others' reports.

## Judgments the owner may want to look at

- **The toilet backrest helps some and endangers others.** It keeps a person who cannot hold their trunk upright from falling; eight of the twelve found that it makes the toilet harder to use safely, because it pushes them forward. Recorded as a conflict, unresolved.
- **What the standard provides is not what is used.** People who move over from a wheelchair hold on to the toilet seat, which is not made for it, more than the grab rails.
- **REF-01179 stands as Co-1.** The critic withheld this for the owner. The adjudicator found it settled by OD-51 (proof of authorship): the third author's university page says that he has used a power wheelchair since 1983.
- **A newer edition of the housing standard exists.** The code of 2025 was published in February 2026, by the search tool's answer; New South Wales and others take it up in 2027. Its preview draft gives the same measures. The edition of 2022 is recorded with its currency not checked.

## Questions for the owner

No new one. OD-177 to OD-180 are unanswered; the grades of REF-01140, REF-01147, REF-01155, REF-01156, REF-01162, REF-01172 and REF-01173 were not touched.

## The independent critic, and the adjudication

One critic of another model (adversarial pass 34) read this run's first migration and the four repairs of run 9 that nobody had read: `data_20261224182439`, `data_20261224182443` (its statement counts only), `data_20261224183330` and `data_20261224184630`. It sustained eighteen objections, found seven claims to hold and withheld one for the owner. No figure differed from its source. The gravest: rows were marked verified though only their writer had read them, the same fault as in run 9; and later works on toilets had been set aside under a wrong description. Others: harms the study states were left out, a list was cut just before sign language, and measures of the Spanish order were passed over.

A further Opus instance, which had written none of the rows, decided each: **twelve accepted, six in part, none rejected; all led to repairs.** It read all rows of the three sources against the texts and found no wrong figure; it corrected comparators and settings, wrote 51 rows, ten of them in place of the ten it withdrew, and changed 8 cells by hand, each logged. Its report is `scratchpad/session_2026-12-24-research-run-10-australia/qc-report.md`.

**The repairs of run 9** held but for two rows (2727 and 2728, steps of 5 and 10 dB), which stood as if they were ratios and are now tied to what they are added to, and one setting that lacked a condition (2710).

Every English text was read by an instance that had not written it. Of the 220 in the first migration two were corrected, with the settings of fifteen rows; the 21 of the adjudication stand, and a further instance read its 51 rows and found no error. The author, the adjudicator and the readers are the same class of model; the critic is not. **The repairs were not read by a second critic**: the next run's critic takes the migrations of this session after its first.

## What was not done, and why

- **To read next for Australia:** the building codes board's measurements of 52 people in occupied wheelchairs (2014; a lead, retrieved), then the voluntary housing standard that goes beyond the minimum (candidate 615), the premises standards of 2010, and the submissions of Blind Citizens Australia (candidates 616 and 617).
- Measures of the Spanish order for which no unit or parameter exists (angles, speeds, areas, loads) are named in GAP-897.
- The journal's own version of REF-01179 was not seen; the accepted manuscript was read.
- No determination was computed and no page rendered. Economics was not searched or recorded.
- PDFs and saved web pages are not committed; the retrieval log says where they came from. Two of those pages are a person's university profile with private contact details. A telephone number and address printed once in a subagent's transcript are masked in the committed copy.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New: no verb corrects the reason a source is filed under a topic, writes a note on a year, rewords who was studied, or replaces a candidate's address. The entry of the check on follow-ups still says that its table is empty, so the check is reported red; a repair session has one line to change. A follow-up raised on an absent value puts its source back at the head of the queue; the two raised here were closed, and what is still to be found became gaps (GAP-902, GAP-903).

## Returns to an earlier stage

- Judgment to base: the sources brought new provisions and parameters, and the adjudication four more provisions.
- Judgment to research: five works the toilet study cites were filed as leads, and works that cite it as candidates.

## Next

Australia is gone from the queue, and REF-01028 with it. `next-run` names two topics in English next, `acoustics-speech-intelligibility-disability` (occupational therapy only) and `stair-ramp-threshold-biomechanics-accessibility`, and REF-01031 to clear first.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-24-research-run-10-australia'` for any table (withdrawn figures carry `retired_at`).
