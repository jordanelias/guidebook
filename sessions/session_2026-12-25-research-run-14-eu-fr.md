# Research run 14: the European Union in French, and the Portuguese accessibility decree read whole

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave the European Union in French (disabled people's own work, occupational therapy, regulation), and REF-01032 to clear first.
Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-01032 (cleared first): Portugal's Decree-Law 163/2006.** Read whole, 20 pages. The nine skimmed figures were checked and are right. Most of the run's rows come from it: streets, stairs, ramps, lifts, parking, toilets, homes, reach, doors. Tier 6. A consolidated text of 2019 marks no change to its technical rules; a later change, Law 44/2026, could not be opened.
- **REF-01203: the European Disability Forum's proposals for the European rail rules, January 2026.** 42 pages, by the umbrella organisation of disabled people's organisations. What it asks for in stations is recorded; what it asks for inside trains is not, because a train is not a building. Tier 2. It is in English, found by a French search.
- **REF-01204: the railway agency's guide to the same rules, in French, 2015.** 44 pages. It says what the rules leave open on purpose. Tier 5.

## What was searched

Sixteen web searches in French, and one in Portuguese on whether the decree is in force. Each was planned before it was fired.

- **No document on buildings in French by the European organisations of disabled people was listed**, except a draft resolution on housing that gives no measure (GAP-976). None by occupational therapists at European level (GAP-977). Judged from titles: thin, not proven absent.
- **Two sites refuse this environment**: the International Transport Forum, whose guides of 1999 and 2006 may hold measures for footways and ramps, and the Council of Europe (GAP-978).
- The European standard EN 17210 and its technical report are sold and were not read.

## Judgments the owner may want to look at

- **What the European rule calls a level entry to a train, most wheelchairs cannot cross.** So says the forum of the gap of 75 by 50 mm. It asks for none, with at most 50 by 25 allowed.
- **On several parts of one way the forum asks for more than the rule gives:** a sill of 1.5 cm, not 2.5; a ramp of 160 cm, not 120; two ways of 90 cm on a platform, not of 80 (CON-0063).
- **The question what a "moderate" slope is has half an answer.** The guide says that the rule leaves it open on purpose and names the standard ISO 21542:2011, which is sold (GAP-933).
- **Portugal sets slope, length and height of a ramp together**: 6 % for 10 m, 8 % for 5 m. No slope may be shown without the other two (CON-0061).
- **How high a seated person reaches falls with what lies between**: 1.40 m to the side near by, 1.00 m over a depth of 0.60 m (CON-0062).
- **For small steps in a floor, less is now held to be better**: the decree says that abrupt changes of level must be avoided.
- **Loud announcements are recorded as a conflict (CONF-0008), although the source names none.** It offers one measure for people overwhelmed by sound and people who hear badly: loudspeakers that follow the noise. The opposition is our reading, and the row says so.

## Questions for the owner

None new. OD-177 to OD-182 are unanswered; no grade of the sources they concern was touched. Measures that the forum takes from CEN/TR 17621 stay its claims, with the report named in the row (OD-180).

## The second reading, the critic and the adjudication

**No figure was marked verified before another instance had read it and said that it is right.** Five instances read 388 rows, two more the 150 rows corrected or added after them. No number and no unit was wrong; one plain figure became "at least". The faults were in the settings, as in earlier runs: a condition or an exception left out. All corrections were taken in the readers' words. Rows named missing were added.

One critic of another model (adversarial pass 39) read the first migration and the repair session's work that nobody had read: `data_20261225005818` and commit bb79b11. It makes nine points: nothing grave. **The repairs hold**, but for one value that added words to its quote (now the source's own words), and a gap in the new rule: a figure read as right and changed before it is marked can still be marked on the old report. That did not happen here.

A further Opus instance, which had written none of the rows, decided each of the nine points: **six accepted, two in part, one disputed.** Its report is `scratchpad/session_2026-12-25-research-run-14-eu-fr/qc-report.md`. The gravest correction: a connection gave the width of a platform where both papers mean the free way beside the danger zone. It wrote four rows, withdrew one and changed two; another instance then read those six: five hold, and one was misfiled and is written anew.

The author, the adjudicator and the readers are the same class of model; the critic is not. **The repairs were not read by a second critic**: the next run's critic takes the migrations of this session after its first.

## What was not done, and why

- **To read next for the European Union in French:** the AccessibleEU centre's guide to cognitive accessibility, announced in every language of the Union, whose page answered "too many requests"; then the transport ministers' guide of 2006.
- **To read when the European Union is searched in English:** the hard-of-hearing federation's page on EN 17210 and two statements of the Network on Independent Living.
- Measures with no unit or parameter are named in GAP-974 and GAP-980, among them scrolling speed, gloss, and the places of the rails at a bath.
- What a wheelchair or a person with a stick makes of tactile paving 4 to 5 mm high is not said by the forum (GAP-979).
- The critic did not reach 45 settings and 4 harm marks of the repair session; the adjudicator read 15 of the settings, and the harm marks against the stored quotes only.
- The list of clauses kept with each reading is a list of pages, as in earlier runs.
- No determination was computed and no page rendered. Economics was not searched or recorded.
- PDFs and saved web pages are not committed; the retrieval log says where they came from.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New: an older candidate can be admitted to a source without the search that listed it being linked, which the gate found at the end (GAP-991); the reason for declining a parameter and the origin of a lead cannot be corrected by a verb; the gap in the rule for marking figures described above. Every cell changed by hand is in `spot-repairs.jsonl` and in `gap_handfixes`.

**A slip of this session:** one search command held a fragment of the owner's e-mail address, although the brief forbids it. It was masked in the log and the transcript before either was committed or pushed.

## Returns to an earlier stage

- Judgment to base: eight new terms, and the first Portuguese words for held terms.
- Judgment to research: CEN/TR 17621 filed as a lead; fifteen documents as candidates.

## Next

The European Union in French is gone from the queue, and REF-01032 with it. `next-run` names two topics in French next, `stair-ramp-threshold-biomechanics-accessibility` and `visual-impairment-built-environment`, and REF-01072 to clear first.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-25-research-run-14-eu-fr'` for any table (withdrawn figures carry `retired_at`).
