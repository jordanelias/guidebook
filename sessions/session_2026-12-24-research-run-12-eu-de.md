# Research run 12: the European Union in German, and the Singapore code read whole

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave the European Union in German (disabled people's own work, occupational therapy, regulation), and REF-00139 to clear first.
Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-00139 (cleared first): Singapore's Code on Accessibility in the Built Environment 2025.** Read whole, 116 pages. The ten skimmed figures were checked and are right. Most of the run's rows come from it. What the Code only recommends is marked so in each row. Tier 6.
- **REF-01192: the European Union's rail regulation, (EU) No 1300/2014, in the consolidated German text of 28 September 2023.** For stations it asks for ways without barriers at least 160 cm wide, doors of 90 cm and sills of at most 2.5 cm. It sets no slope for a ramp: only a "moderate" one. Its figures for trains were read and left out, because a train is not a building (GAP-932). Tier 6.
- **REF-01193: "Barrierefreie Haushaltsgeräte" (accessible household appliances), June 2020, by the associations of blind people of Austria, Germany and Switzerland with a university.** Five pages of demands and no measure: smooth touch controls shut blind people out, and an appliance cannot be adapted once it is made. Tier 2.

## What was searched

Twelve web searches in German, each planned before it was fired, and one page of a blind association read for its list of publications: six for the work of disabled people or their associations, two for occupational therapy, four for regulations, standards and one guide.

- **No document on buildings in German by the European associations of disabled people was listed** (GAP-934), and no guidance of an occupational therapy body with measures (GAP-935). Judged from titles and addresses: thin, not proven absent.
- **Five documents that would serve could not be opened.** The Internet Archive lists a copy of each, but every connection to it was cut off from here, a control address included. They are candidates 687, 688 and 693 to 695, with the address of the copy.
- The European standard EN 17210 is sold and was not read.

## Judgments the owner may want to look at

- **The European Union's rail rule leaves the deciding measures open.** It sets no ramp slope, no parking bay, no turning space and no accessible toilet; what "moderate" means is left open (GAP-933).
- **The movable ramp from a platform into a train may be tested at up to 18 %.** This run first filed that as the European Union's ramp gradient, where it would have been the only figure. It is now held in words, as a fact about that device.
- **Singapore ties the slope of a ramp to its length**: 1:12 for a run of 6 m, 1:24 for 18 m. No slope of the Code may be shown without the run that goes with it (CON-0051).
- **For how far an object may stand out into a route, less is held to be better.** The direction rests on the Code's words that projections into the clear width "must be avoided"; the 100 mm it allows is a limit for people who find objects with a cane.
- **The position paper of the blind associations stands at tier 2** on the assumption recorded with the answer to OD-176: a like document of a disability organisation met later is graded the same way.
- **Groups linked by our own inference are marked as such**: intellectual disability, dementia and short stature are named in few of these provisions. Each such link gives its reason.

## Questions for the owner

None new. OD-177 to OD-181 are unanswered; the grades of REF-01140, REF-01147, REF-01155, REF-01156, REF-01162, REF-01172, REF-01173 and REF-01185 were not touched.

## The second reading, the critic and the adjudication

**No figure was marked verified before a second instance had read it.** Seven instances read the rows against the texts before the first migration and found no wrong number or unit; two comparators and some 250 faults of subject, setting, wording, quote or group were corrected. What is said about a provision, not a measure, stays preliminary: the tool cannot mark it.

One critic of another model (adversarial pass 36) read the first migration and the two repairs of run 11 that nobody had read: `data_20261224211155` and `data_20261224211159`. Its report makes seventeen points, recorded as twenty findings: thirteen sustained, six claims found to hold, one withheld for the owner (OD-181). No figure differed from its source. The gravest: the 18 % above; a reason given as the Code's words that was our own conclusion; and a Korean duty whose verb stood in English only, left by run 11's repair (the last reader found a second such row, now written again as 4081). **The rest of run 11's repairs hold.**

A further Opus instance, which had written none of the rows, decided each of the seventeen points: **seven accepted, seven in part, two disputed, one left for the owner.** It added seventy rows, most of them duties the second readers had listed as missing, and withdrew seven. Its report is `scratchpad/session_2026-12-24-research-run-12-eu-de/qc-report.md`. Another instance then read every row it had added or changed, and the English: no number, unit or comparator was wrong; twelve rows, two English texts and three notes were corrected in its words.

The author, the adjudicator and the readers are the same class of model; the critic is not. **The repairs were not read by a second critic**: the next run's critic takes the migrations of this session after its first.

## What was not done, and why

- **To read next for the European Union:** the guide of the European Union Agency for Railways to the same regulation, in German, 43 pages (retrieved); then the five documents above, and the draft position of the European Disability Forum on standards under Directive (EU) 2019/882 (candidate 697, in English).
- **Six new measures have names that do not say what they measure** ("TGSI", "from the shower floor"), because the tool takes only words of the source (GAP-877). A page that shows them without the definition would mislead.
- Measures of the Code and of the regulation for which no unit or parameter exists are named in GAP-931 and GAP-932.
- The list of clauses kept with each reading is a list of pages, as in runs 8 to 11; no verb splits it.
- The drawings of the Code were looked at where a figure depends on them, not all.
- A Korean sentence that crosses a page still stands in halves (GAP-760).
- No determination was computed and no page rendered. Economics was not searched or recorded.
- PDFs and saved web pages are not committed; the retrieval log says where they came from.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New: a measure whose source writes the number as a word cannot become a parameter (GAP-946); `migrate_db.py` applies to a scratch copy without saying so (GAP-947); the reason for a parameter's direction and the note of a topic link cannot be corrected once written (GAP-948, GAP-949). Met again: a setting cannot be corrected (GAP-528), a word judged again leaves its old form behind (GAP-734). Every cell changed by hand is in `spot-repairs.jsonl` and in `gap_handfixes`.

## Returns to an earlier stage

- Judgment to base: the Code and the regulation brought new provisions and parameters; four doubles were folded into held ones, and eight definitions were widened to what is filed under them.
- Judgment to research: documents the texts name were filed as leads.

## Next

The European Union in German is gone from the queue, and REF-00139 with it. `next-run` names two topics in German next, `accessible-circulation-geometry` and `acoustics-speech-intelligibility-disability`, and REF-00468 to clear first.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-24-research-run-12-eu-de'` for any table (withdrawn figures carry `retired_at`).
