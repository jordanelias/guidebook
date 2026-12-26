# Research run 26: a higher Japanese standard, a British guide for wheelchair housing, and how echo and talk hit people with hearing loss

A research session: rows only, no code, schema or check changes. Counts of rows are given by the command at the end; the figures here describe a source or the run's own checks.

## What was searched

Eight searches in English, for the four kinds that each of the two topics still owed: reviews, standards that rest on evidence, occupational therapists' work, and controlled studies. All found something. The topics are sound for deaf and hard-of-hearing people, and buildings for people with reduced mobility. Disabled people's own work had been searched for on both in earlier sessions (searches 575, 576 and 654).

**No guideline of an occupational therapy body on hearing was listed, and nothing from the site of the Royal College of Occupational Therapists.**

## What was read

- **REF-00991, the Japanese ordinance with the higher standard**, whole, in Japanese. The queue's first source. It holds for buildings whose owner asks to have the plan approved, and stands above the binding order (REF-00990). Two figures had been skimmed only; both hold.
- **REF-01251, "Design guide for wheelchair accessible housing" (2006)**, whole. Newly admitted. Drawn up by the occupational therapists of Portsmouth City Council out of building rules, a British standard of 2001 and housing providers' briefs. Filed as grey (tier 3): it names no study and no user who was asked, and a council's service is not a professional body.
- **REF-01250, a hearing test in a simulated cafeteria (2015)**, whole. Newly admitted, tier 1. 28 people with hearing loss, 25 of them also with their hearing aids, and 18 hearing people.

## Judgments the owner may want to look at

- **An echoing cafeteria full of talk costs people with hearing loss far more than others.** Speech had to be on average 4.17 dB louder, against 1.48 dB for hearing people, and the worse a person hears, the more it cost. Echo and talk were changed together, so the part of each is not known (GAP-1227).
- **Japan's higher standard is well above its binding one:** corridors 180 cm (binding: 120), entrances 90 cm and the one straight outdoors 120 cm with a door that opens by itself (binding: 80), stairs with rails on both sides, steps at most 16 cm high.
- **The guide says why short steep ramps are bad:** the wheelchair can tip over, or the person can lose control going down.
- **The 120 cm entrance was not used to widen the answer on door width.** The answer of 900 mm comes from the drawing of a toilet door; the 120 cm is for the main entrance of a building. They are not the same case, so no such judgment was recorded.

## The answers worked out again

New figures on door width and ramp slope would have failed a blocking check (K02), so all eleven answers were worked out again, twice: once with the new figures, once after a repair. **No shown value, mark or state differs:** at least 900 mm for a door, 1200 mm for blind people, and at most 5 percent for a ramp, provisional.

**One text differs.** The note beside the door answers for wheelchair users now counts 12 recorded figures that ask for more, the furthest 1200 mm (before: 11, the furthest 1160 mm). The notes on the ramp answers no longer count the figure of the train ramp named below.

The marker that a source is unverified was emptied by hand again on two ramp answers, after each working out (GAP-1144). The comparisons are `answers_compared.txt` and `answers_compared_2.txt` in the `work` folder of this session.

## The second reading, the critic and the adjudication

Every row was read by an instance that had not written it. The first reading faulted 58 of 290 rows, no figure among them: conditions left out, groups that did not fit, harm marks missing. The last left none.

**The critic, another model (adversarial pass 53), read the figure lists behind run 22's answers, which no critic had read.** No held figure is missing from them and none of another quantity is in them. Its seven findings:

- **Accepted (three).** An 8 percent slope for a movable ramp into a train counted among the figures for ramps at buildings; it is moved. The words that tie the Swedish 5 percent to people for whom a slope is an effort were too thin; they are now the source's own on strength in the arms. The bibliography of the hearing test was filled in.
- **Faults of the software, registered (two).** The answer of 900 mm is stored as least and most, because the software reads an exact figure so; no source says that a wider door is worse (GAP-1138). The reason for leaving a source out names three causes without saying which (GAP-1236).
- **Rejected (two).** Figures taken from rules, and the marker emptied by hand: both as decided before.

A further Opus instance decided these, read the rows, and withdrew an older figure that said the same as a new one. The reports are `critic-report.md` and `qc-report.md` in the folder of this session.

**Read by the adjudicator and not by the critic:** run 25's repairs, two migrations whole and the first in part. Its lists of figures and register rows were read by nobody.

## What was not done, and why

- **The Irish booklet on the inside of buildings (National Disability Authority) is fetched and not judged.** It is long and the run had its three sources. It is the first to read on sound; the systematic review of accessible homes is the first to read on mobility.
- **A paper of 2024 on echo and cochlear implants was fetched and not admitted.** By its numbers it is the reviewed article of a test held as a conference paper (REF-01194). Taking it in would count one study twice until the older one gives way.
- The older leads on both topics are in German, French and Norwegian and were left for runs in those languages.
- Several addresses refused or were dead, among them the Carleton report on acoustics and the American report on transfers; they are staged.
- Measures that no quantity holds stand in GAP-1226 (the guide) and GAP-1217 (Japan).
- What the Japanese minister lays down in notices is not held.
- No direction was set for a quantity: no sentence read states one where it is missing. No page was rendered. Economics was not searched or recorded.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New: the number check misreads Japanese digits (GAP-1234), no verb writes a PubMed Central number (GAP-1235), the reason that names three causes (GAP-1236), and page images are counted from zero while everything else counts from one, so the first images saved were each a page off (GAP-1237). The hand-corrected "Z 8210" (translation 4295) keeps two advisory checks red, `translation_pointer_audit` and `test_translations`, until the number check is mended.

## Questions for the owner

None.

## Returns to an earlier stage

- Judgment to base: four new terms (kick plates, pull-out boards, cupboard doors, the waste pipe of a toilet), none a quantity.
- Judgment to research: sixteen leads staged.
- Specification to judgment: the train ramp and the words on effort, corrected after the critic.

## Next

`next-run` names REF-01002 to clear (two skimmed figures on ramps), then Belgium in Dutch. Both topics of this run are gone from it.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-26-deaf-and-mobility'` for any table (withdrawn figures carry `retired_at`).
