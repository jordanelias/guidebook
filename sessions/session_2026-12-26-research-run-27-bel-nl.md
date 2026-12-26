# Research run 27: Belgium in Dutch — the Flemish accessibility rule with its reasons, homes in Brussels, and Changing Places toilets

A research session: rows only, no code, schema or check changes. Counts of rows are given by the command at the end; the figures here describe a source or the run's own checks.

## What was searched

Eight searches in Dutch for Belgium: four for disabled people's own work, one for reviews, one for standards that rest on evidence, one for occupational therapists' work, one for the rules. All were made before anything was admitted.

**No text by Flemish disabled people with measures for buildings could be read.** A text of 2011 by the federation of deaf organisations and a working paper of the Belgian Disability Forum answered 404. The search for the Flemish advisory council of disabled people brought mostly Dutch pages and shows little. No guideline of an occupational therapy body was listed.

## What was read

- **REF-00995, the Flemish accessibility rule of 2009**, whole, with the report in which the government gives its reasons. It was held for one article only.
- **REF-01252, the common frame of reference of the Brussels region for adapted homes (December 2025)**, whole, 88 pages. Newly admitted, tier 5.
- **REF-01253, a sheet of the Flemish agency Inter on Changing Places toilets (August 2025)**, 7 pages. Newly admitted, tier 5.
- **REF-01002, the queue's first source, could not be read.** Its text has not been reachable by any route since September. That is now recorded in the field the queue reads, so it has left the list. Its two figures still rest on the abstract.

## Judgments the owner may want to look at

- **A ramp alone is not enough.** The Flemish government says that people with balance disorders or a hip prosthesis may be unable to walk up one, and asks for a stair or a lift beside it above 18 cm.
- **Small rules with a stated reason:** rails on both sides of a stair, because a person paralysed on one side needs the other; a rail that starts before the ramp, so that a blind person notices it in time; toilet doors that open outwards, so that help can reach a person who has fallen; a level landing before a shut door, so that nobody has to roll down backwards.
- **Where rules fall short, in the government's own words:** the old counter height of 110 cm is too high for small people and wheelchair users; a lift of 140 by 110 cm holds a wheelchair but does not let it turn; platforms along a stair are not usable by everyone.
- **What was left out for deaf people:** Brussels asks for light signals beside sound signals. Flanders did not take this over, because it cannot be read off a building plan.
- **Belgium still asks for 150 cm to turn a wheelchair**, the Brussels text of 2025 included. The answer shown here is 1800 mm. Neither text names a study (GAP-1248).
- **No rule in Belgium asks for a Changing Places toilet**; the agency says so itself.
- **The Brussels guide stands at tier 5.** Four wheelchair users are named as its group of users, without a word on what they did. They are credited; it is not counted as their own work.

## The answers worked out again

The new figures bear on ramp slope, turning circle, door width and threshold height. All 23 live answers were worked out again. **No shown value, mark, state or note differs.** The comparison is `answers_compared_2.txt` in the `work` folder.

No new judgment that two figures are about the same thing was recorded. The figures that ask for more than an answer are 95 cm for entrance doors and doors to a terrace (the answer of 900 mm is for a toilet door) and 1 cm for the rim of a shower tray (the answer of 13 mm is for doorways). Each carries that condition.

The mark that a source is unverified was emptied by hand on two ramp answers again, after each working out (GAP-1144).

## The second reading, the critic and the adjudication

Every row was read by an instance that had not written it. The first reading faulted 50 of 231 rows, mostly for conditions left out. It also showed that the saved text of the Flemish report was cut short, which led to the part with most of the reasons above. None of the run's rows is left preliminary.

**The critic, another model (adversarial pass 55),** read value session 2's repairs and this run. Its thirteen findings:

- **Accepted (ten).** The gravest two were mine and stood in the first migration: ten live answers had not been worked out again, and the two new sources did not record that they have no DOI, so two blocking checks were red. One American wheelchair study was named as the ground for 45 figures it says nothing about; they stand without it now. Of value session 2: the setting of a German door figure, and a question on thresholds that told only half of a test's result.
- **Rejected (two).** The mark emptied by hand, as decided before; and the record of REF-01002, which rests on the attempts of September.
- **Disputed (one).** Tying the 900 mm to toilet doors: tried on a copy, it would make the answer 860 mm, a narrower door.

**Value session 2's repairs hold** otherwise. The critic read its scripts and live rows, not the migrations as such. **Run 26's repairs:** the critic did not reach them; the adjudicator found no fault, but only counted the new rows.

One point the critic held back for the owner, the grade of the Brussels guide. The adjudicator holds that the rulings settle it at tier 5, and the pass is closed with it noted.

After the adjudicator, a reader found that two questions on thresholds left out that the American 13 mm needs a bevelled edge. Both are reworded; the new wording is the reader's own and was not read again.

## What was not done, and why

- **The design guide of the Belgian collective CAWaB (2017, 165 pages) is the first to read for Belgium.** Five associations wrote it to go further than the rules. It is too long for a run that searches and suits a reading run. The file is not kept in the repository; address and checksum are in the retrieval log.
- Other leads are staged, among them a Flemish manual on pavements and a guide on tourist places.
- Measures that no quantity holds stand in GAP-1247.
- The Internet Archive cannot be reached from here, apart from its question whether a copy exists.
- No direction was set for a quantity. No page was rendered. Economics was not searched or recorded.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New:

- **The text tool cuts a web page short at a bare "smaller than" sign, without a warning (GAP-1254).** Here it dropped about 34,700 characters. Other pages read before may have lost text the same way; that was not checked.
- Which answers must be worked out again (GAP-1255): every live answer of a quantity, not only those of the groups the new figures carry.
- No verb corrects the title of a source without a DOI (GAP-1256). The title and pages of REF-00995 were corrected by hand.
- Correcting the reason of a link writes the account of the correction into the reason (GAP-1257).

## Questions for the owner

None.

## Returns to an earlier stage

- Judgment to base: one new term, the socket beside a toilet, not a quantity.
- Judgment to evidence: the lost part of the Flemish report was read from the saved page.
- Specification to judgment: a German setting and the grounds of 45 figures, after the critic.

## Next

`next-run` names REF-01004 to clear, then two topics in Dutch: circulation, and stairs, ramps and thresholds. Run 28 is a reading run. Belgium in Dutch is gone from the queue.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-27-bel-nl'` for any table (withdrawn figures carry `retired_at`).
