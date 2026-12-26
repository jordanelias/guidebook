# Research run 28: a reading run — the design guide of five Belgian associations for accessible buildings

A research session: rows only, no code, schema or check changes. Counts of rows are given by the command at the end; the figures here describe a source or the run's own checks.

## What was searched

Nothing. This is a reading run. The kinds of search that must come first had been made in Dutch for Belgium by run 27, before the guide was admitted.

## What was read

- **REF-01254, the design guide for accessible buildings of the Belgian collective CAWaB (2017)**, whole, 165 pages in Dutch. Newly admitted, tier 2, as other guidance by disability organisations is. It wants to go further than the rules of the three Belgian regions. It binds nobody, names no study, and does not say that disabled people wrote it, tested it or were asked.
- **REF-01004, the queue's first source, could not be read.** The article is closed, and no free copy is known. That now stands in the field the queue reads. Its two figures still rest on the abstract, which was read again.

One source of this length filled the run. The limit is three sources, but this guide alone gave more rows than run 27's three sources together.

## Judgments the owner may want to look at

- **The smallest toilet that the Brussels and Walloon rules allow is not good enough**, the associations say: a wheelchair user must ride in backwards, and a person paralysed on one side is not served.
- **Entrance doors of 95 cm.** The guide takes this to be needed for a wheelchair moved with the hands on the wheels, and 85 cm to be an absolute minimum inside. It names nobody who measured it (GAP-1259).
- **Ramps of at most 5 percent, at most 10 metres long.** Steeper ones only as an exception and only when short; above 12 percent it calls a ramp dangerous.
- **150 cm to turn a wheelchair**, as everywhere in Belgium, without a study (GAP-1248). The answer shown here is 1800 mm.
- **For people who are not wheelchair users:** glass doors marked at three heights, the lowest for people who look at the ground; windows low enough to sign through; alarms that flash slowly enough not to set off a seizure; stairs kept beside lifts because some people understand a building better from them; a rail on both sides because some people can use one hand only.
- **Things no term here had a place for, or few sources ask for:** a room for changing adults wherever people stay four hours or more, a safe place for an assistance dog, and room under a bed or bath for the legs of a hoist.
- **Contrast of 70 percent is held in words.** The guide reads it off its own table of colours; it is no difference in points of light reflectance. As a number it would have left the answer of 70 points without a value.
- **Two directions set from the guide:** more movement space is better, and a larger parking place for disabled people is better. A second reader confirmed both sentences and found no sentence that says the opposite.

The guide disagrees with itself in several places. The width beside a shower seat is given as 135, 125, 145 and once 35 cm. The rows say so.

## The answers worked out again

The guide's figures bear on ramp slope, turning circle, contrast, door width and threshold height. All 25 live answers on these were worked out again, twice. **No shown value, mark or state differs.** On twelve of them the guide now stands among the sources, and eight of these have a new note that counts it. The comparisons are `answers_compared.txt` and `answers_compared_2.txt` in the `work` folder.

No new judgment that two figures are about the same thing was recorded. The only new figure that asks for more than an answer is the 95 cm for entrance doors and emergency exits; it carries that condition.

## The second reading, the critic and the adjudication

Every row was read by an instance that had not written it. The first reading faulted 72 of 444 rows: mostly conditions left out, and sentences filed under the wrong subject. The worst was mine: four lengths of ramps stood under colour temperature, because I had misread a number. One row is left preliminary: 9115, on the height of a soap dispenser. It was faulted three times and corrected in the third reader's words, and there is no fourth round. All the others were right at their last reading.

**The critic, another model (adversarial pass 56),** read run 27's second and third migrations and this run. It sustained eight findings. The adjudicator

- **accepted six**, two of them in part. The gravest: the American wheelchair study was named as the ground for things it never measured. The critic found one such row left over from run 27; the adjudicator found seven more in this run. Also mended: the five associations are now credited by name; the record says that the Dutch text is a translation, by all signs from French; the reason for the direction on movement space claimed more than the guide says; three words were filed too narrowly or too widely; and the record on REF-01004 now says that the Internet Archive could not be asked.
- **rejected two** that are true but touch nothing in the database.

**The grade was held back for the owner by the critic.** Three of the five associations may be bureaus for access rather than organisations of disabled people. The adjudicator holds that the rulings settle it at tier 2, because the collective whose members represent the different kinds of disability issues the guide. The pass is closed with this noted.

**Run 27's repairs hold** otherwise. The critic did not reach four changes of its last correction script, nor the second migration line by line; the adjudicator read those and found no fault, but only counted the new rows.

## What was not done, and why

- The other leads for Belgium in Dutch (a manual on pavements, a guide on tourist places) stay staged.
- Measures that no quantity holds stand in GAP-1258.
- The French original of the guide was not looked for.
- Only a few of the guide's drawings and tables were opened as images; the drawings looked at repeat the text.
- The Internet Archive cannot be reached from here.
- No page was rendered. Economics was not searched or recorded.

## A mistake with the repository

**The guide itself, a file of 38 megabytes, was committed and pushed by a script that takes the whole folder.** It is too large for the repository and may not be reprinted. The commit was made again without it on a new branch, the one this record is on. The old branch, `claude/research-run-20261226-1554`, still holds the file on GitHub: deleting a branch is refused from here. It should be deleted by hand, and not merged.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New:

- No verb moves a word from one term to another or withdraws it (GAP-1269). One word, for tip-up seats, still stands under a toilet seat raised by a spring.
- The writer accepts a length for a quantity of another kind, such as colour temperature, where the quantity has no kind recorded (GAP-1267).
- The script that saves files took the large PDF with them (GAP-1268).

The mend of the text tool (GAP-1254) reached main during this run and is taken in. This run read no web page.

## Questions for the owner

None.

## Returns to an earlier stage

- Judgment to base: two provisions (waiting place for an assistance dog; evacuation chair or mat) and one quantity (free height under a bed or bath for a hoist).
- Specification to judgment: the scale of the contrast, and the warrant of three figures, after the answers had been worked out on a trial copy.

## Next

`next-run` names REF-01035 to clear, then two topics in Dutch: circulation, and stairs, ramps and thresholds.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-28-reading'` for any table (withdrawn figures carry `retired_at`).
