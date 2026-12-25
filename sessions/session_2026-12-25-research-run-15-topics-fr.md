# Research run 15: two topics in French, and the Danish handbook on accessible streets read whole

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave two topics in French, stairs, ramps and sills (`stair-ramp-threshold-biomechanics-accessibility`) and people who are blind or see badly in buildings (`visual-impairment-built-environment`), and REF-01072 to clear first.
Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-01072 (cleared first): "Færdselsarealer for alle", the Danish road directorate's handbook on accessible streets, 2017.** 108 pages, read whole with its drawings. Most of the run's rows come from it: widths, even paving, slopes, guide lines, kerbs at crossings, bus stops, ramps, stairs, parking, benches, light, road works. Tier 5. Six of the seven skimmed figures were right; the seventh, a contrast of 30 points, is the figure of an ISO standard that the handbook only reports, and is recorded so now.
- **REF-01206: "Escaliers en voirie", a sheet of the French confederation of associations of blind people, 2021.** Five pages on stairs in the street: what the order of 2007 asks for, and beside it what the confederation asks for. Tier 2.
- **REF-01207: "Voir+", a guide to light, contrast and signs in homes for old people, Geneva, 2020.** 68 pages by an occupational therapist and an architect, published by an association for blind people. Tier 2.

## What was searched

Nine web searches in French, one for each kind the two topics owed. Each was planned before it was fired.

- **No review and no trial in French was listed on either topic** (GAP-996, GAP-997). One search of each kind, judged from titles: thin, not proven absent.
- Two French leads of an earlier run were taken up first. The slides on street edges made with blind people in Montreal (candidate 452) were read whole and hold no measure of their own. The Quebec criteria for streets (candidate 453) have 191 pages and wait for a run of their own.

## Judgments the owner may want to look at

- **A way can be wide enough and still fail a wheelchair.** The Danish handbook asks for a band of even paving 80 cm wide within the way; the common Copenhagen footway gives 62.5 cm (CON-0065).
- **The French rules let a stair in the street have only its first and last step marked; blind people ask for every step.** They also ask that single steps go altogether, being hard to see and enough to make one fall.
- **A contrast in points and a contrast as a ratio cannot be compared.** The Geneva guide asks that the lighter surface have at least 60 points and be two, four or six times as light as the darker. A difference of 30 points, as other sources ask, can be met by two dark surfaces (CON-0068, GAP-994).
- **The Danish handbook says itself that its kerbs at crossings are a compromise** between people on wheels and people who cannot see: a level part beside a part at least 6 cm high. Added to the conflict already recorded (CONF-0003).
- **It also disagrees with itself in three places**: the height of a step (15 or 18 cm), the width of a little-used way (1.3 or 1.5 m), and the room to keep free beside a guide line (50, 80 or 150 cm) (GAP-993).
- **Scent helps blind people to find their way and troubles people with allergy.** No group for allergy or asthma stands in the list of identities, so this could not be recorded as a conflict (GAP-995).

## Questions for the owner

None new. OD-177 to OD-182 are unanswered; no grade of the sources they concern was touched. One reading to look at when convenient: a guide by an organisation that works *for* disabled people, and is not shown to be run *by* them, stands at tier 2 (REF-01207), as earlier ones do (REF-01092, REF-01139). This is our reading of OD-175 and OD-176 and the note on the source says so.

## The second reading, the critic and the adjudication

**No figure was marked verified before another instance had read it as it stands and said that it is right.** Six instances read 303 rows, two more the 126 corrected or added after them, and one the 24 corrected again. Before a row was marked, it was compared with what its last reader had seen (GAP-990); none had changed. Most faults were in the settings, a condition or an exception left out. Four were graver and the author's own: two heights of low bars filed under the reflectance of a surface by a slip of a number, a zone for safety signs taken for a free height, and a quote cut so that it said the opposite of the source. Those rows were withdrawn and written anew.

One critic of another model (adversarial pass 40) read the first migration and run 14's repairs that nobody had read: `data_20261225021904`, `data_20261225021907` and `data_20261225022637`. **Those repairs hold.** It made ten points: no wrong number and no wrong quote. The gravest: the French sheet's rows named an order as the origin of demands that the sheet does not tie to it.

A further Opus instance, which had written none of the rows, decided each: **three accepted, five in part, two disputed.** It opened the order of 2007 itself. Two demands on step edges are not in it, and its name was taken off them; the height of the handrail is in it, and its name was put back. It changed six rows; another instance read those: five hold, and for the sixth the order is now named, as that reader asked. Its report is `scratchpad/session_2026-12-25-research-run-15-topics-fr/qc-report.md`.

The author, the adjudicator and the readers are the same class of model; the critic is not. **The repairs were not read by a second critic**: the next run's critic takes the migrations of this session after its first.

## What was not done, and why

- **To read next in French:** for stairs, the survey of 529 public stairs by the Swiss council for accident prevention (candidate 737); for ramps, the page of the Rick Hansen Foundation (739); for people who see badly, the confederation's sheet on signs (746), then the 191 pages of candidate 453. For France, the order of 15 January 2007 (REF-01213). For Denmark, the guide of the Danish Association of the Blind (2015), a lead.
- The leads of both topics in other languages were not taken up: the run was in French.
- Measures with no unit or parameter are named in GAP-422, GAP-992 and GAP-994, among them light in lux, gloss, and the breadth of ribs.
- The critic did not reach most settings of the handbook, the translations, the links to groups, the saved lists against the search notes, or CONF-0003; the adjudicator read CONF-0003 and about 180 rows, not the drawings.
- The list of clauses kept with each reading is a list of pages, as in earlier runs.
- No determination was computed and no page rendered. Economics was not searched or recorded.
- PDFs and saved web pages are not committed; the retrieval log says where they came from. The texts read are.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New: the program that applies a migration follows the variable that names the scratch copy and does not say which database it opened; the ground of a link to a group cannot be corrected; slopes in per mille cannot be written as a value.

**Slips of this session.** One commit (2f20652a) held the first migration without the database, because it had been tried on the scratch copy; the next commit put this right. When the run was written again on a fresh copy the two new sources changed numbers and every row stood on the wrong one; this was seen from a refusal and mended before anything was emitted. The adjudicator's two web searches had no plan and were logged after the fact (they say so).

## Returns to an earlier stage

- Judgment to base: twelve new terms, four of them quantities, and the first Danish forms for many held terms.
- Judgment to research: six leads and eighteen candidates; two searches by the adjudicator for the text of an order.

## Next

Both topics are gone from the queue, and REF-01072 with them. `next-run` names Canada in English next (disabled people's own work, occupational therapy, and the code), and REF-01070 to clear first.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-25-research-run-15-topics-fr'` for any table (withdrawn figures carry `retired_at`).
