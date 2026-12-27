# Research run 37: a handbook by the Spanish organisation of the blind, sizes for schools, and what Spain accepts in old buildings

A reading run: rows only, no code, schema or check changes. It started from value session 4's branch (pull request 369). Counts of rows are given by the command at the end; the figures here describe a source or the run's own checks.

## What was read

- **REF-01274, "Accesibilidad para personas con ceguera y deficiencia visual" (2003)**, 167 pages, in Spanish. Newly admitted, tier 2: the handbook of ONCE, the organisation of the blind, by seven of its rehabilitation staff.
- **REF-01275, "Guía básica de accesibilidad para Centros Educativos" (2020)**, 13 pages, in Spanish. Newly admitted, tier 2: sizes for schools by COCEMFE, the confederation of people with physical and organic disabilities.
- **REF-01276, "DA DB-SUA / 2" (29 June 2018)**, 16 pages, in Spanish. Newly admitted, tier 5: what the Spanish ministry accepts in buildings whose permit was asked for before 12 September 2010, where the building code cannot be met.
- **REF-01003, the queue's first source, could not be had.** It is a closed article on slopes of outdoor paths (2003). The Internet Archive holds no copy of the publisher's file. OpenAlex lists an author's version in a repository; the session's permission check refused the request, and it was not tried another way. The source is marked paywalled and leaves the list.

## One shown answer changed

**Height of a step, for blind and low-vision people: 125 to 150 mm ●, where 125 to 180 mm ● stood.** The Spanish handbook asks for at most 150 mm, in streets and in buildings. The least, 125 mm, is from Québec. The question beside the answer says that the two ends come from two sources, that the handbook names no test, and that only a step of 150 mm meets the Spanish, Québec and British sources together.

Sixty-three answers on twelve quantities were worked out again, because the new figures reach them. **No other shown value, mark or state differs.** The five on step height were worked out once more after the critic, with no difference.

## What the handbook of the blind says that was not held

- **Corridors meet at right angles, and corners are never cut off aslant:** slanted corners make it hard to find one's way. Guidelines for autistic people ask for the opposite (GAP-1391).
- **A kerb at a crossing is never flush with the road:** at least 2 cm, so that a blind person does not walk into the road unawares and can line up to cross.
- **Green cycle tracks draw people on foot onto them,** more than red ones; how this was found is not said.
- Bollards trip people, above all old people who see a little badly.
- Light in patches of bright and dark disorients people with low vision; passing between rooms of different light makes them unsure.
- Too much tactile paving confuses, because the sense of touch is soon overloaded.
- Touch switches, signs that hang from a ceiling and queue numbers shown only on a screen shut blind people out.
- Doors are 120 cm wide at the entrance of a public building, so that a person passes beside a guide or a guide dog.
- Signs stand with their middle at 160 cm, 10 cm lower in homes for old people, and a second one at 110 cm where many children come.

## What the ministry accepts in old buildings

- Ramps of 12 percent up to 3 m, 10 percent up to 10 m, 8 percent up to 15 m, 6 percent without limit.
- Passages 90 cm wide in private use and small shops, 110 cm elsewhere; it says itself that this is not enough where one has to turn or open a door.
- Turning room of 1.20 m; less does not let a wheelchair user manage alone.
- Stairlifts with a chair and stair climbers do not count: a wheelchair user cannot use them alone.

## Judgments the owner may want to look at

- **The German 6 m of a ramp's run stands in for the Spanish 9 m,** as it did for the Belgian 10 m: both are for ramps of at most 6 percent, and no finding held says that a shorter stretch serves anyone worse. So the answer stays at 6 m.
- **One sign was read as "at least":** the turning room of 150 cm in a school toilet, printed without a sign. The guide prints "at least" for the same measure three times on that page. Left as "exactly", it emptied the answer on turning room; that is how it came to light. The adjudicator then read thirteen more figures of the guide in the same way.
- **REF-01274 is not disabled people's own work in the strict sense (Co-1):** it does not say whether any of its makers is blind.
- **Size of a lifting platform now has a direction:** larger is better, because the ministry says that smaller platforms cannot be used by wheelchair users.

## Searches

Eight in Spanish, on ways and on stairs, one for each kind still owed. No review, no study that measured disabled people or steps, and no guide by occupational therapists could be told from the lists. **That is no proof that there is none.** Nine leads are staged; first to read of them is a guide of 2014 on the site of the region of Aragon, which may be by occupational therapists.

Two look-ups for works that cite the new handbooks found works holding their titles; whether those cite them was not checked, so the mark "looked for" was taken back.

## The readers, the critic and the adjudication

Every row was read by an instance that had not written it. The first reading faulted 36 of 318 rows, mostly for a condition left out of the setting; no figure was wrong. The second faulted 1 of 69, an English sentence. The last rounds are named below.

**The critic, another model (adversarial pass 67),** read value session 4's repairs first. It found three of its findings called repaired where only a gap had been filed; a past decision cannot be reworded, so the gaps now say what was recorded and not mended. In this run its gravest finding was the answer on step height. It sustained ten findings.

**The adjudicator** accepted six and four in part. Nine are mended; the one on value session 4 stays open. It found what the run and the critic had both missed: the handbook's closing table asks for the 150 mm in buildings too.

The 25 rows it touched were read again by an instance that had written none of them, and all are right. No row of this run is left unconfirmed.

## By hand

Three cells, by the adjudicator, all logged: the mark "citing works looked for" of two sources, and the words on why REF-01003 could not be read. No verb reaches them. A reason the adjudicator wrote beside each mark made the check of sources red, because it marks the whole row as put off; it was taken off again by hand, also logged.

## What was not done, and why

- **The Spanish building code (REF-01027) is held whole, 79 pages, and has never been read whole.** Both COCEMFE's guide and the ministry's paper lean on it. It is the first national code to read in Spanish (GAP-1392).
- COCEMFE's guide prints a second width of 200 cm for the toilet door; it cannot be told from a slip and is not recorded (GAP-1394).
- What no quantity or unit holds is listed in GAP-1393: light in lux, spacing of keys, size of a washbasin and others.
- The question on ramp length does not name the ministry's longer ramps for old buildings: they are a tolerance, not advice.
- No page was rendered. Economics was not searched or recorded.

## What is in the repository

No PDF and no web page of the sources. Their extracted texts are committed whole, because the checks look for the quotes in them.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`), none patched:

- No verb lowers the mark "citing works looked for" (GAP-1376).
- No verb mends the words a run writes on why a source could not be read.
- The size of the database (GAP-1285): 88,449,024 bytes at the start, 92,381,184 at the end. The next runs have room for one or two of this size. The limit set for these runs is 98,000,000.
- Refusals this run met were right and are closed as such.

## Questions for the owner

None new.

## Returns to an earlier stage

- Specification to judgment: a sign on one row, and the ramp run judged the same case.
- Evidence to research: leads from the eight searches.

## Next

`next-run` names REF-01012 to clear, then Finland in Finnish: disabled people's organisations, occupational therapists, and national rules.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-27-research-run-37-reading'` for any table (withdrawn figures carry `retired_at`).
