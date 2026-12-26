# Adjudication of research run 29

By an instance that wrote none of the rows, 2026-12-26, on the scratch copy.

**Verdict: the run may merge once row 9425 (the care cushion) has been read by another instance.** The seven rows of `work/qc_rows.json` were read by another instance and found right. The blocking check on aliases is green. No figure was wrong. What was wrong stood in notes, settings, two word lists and one English sentence. No answer was worked out again and none needs to be. My script changed no cell by hand; the author changed cells of two aliases afterwards, see the end. `work/qc_apply.py` ran with 31 steps done and none failed.

## The critic's points

| Finding | Decision | What was done |
|---|---|---|
| 1169, advice that takes control from the person | Accepted in part | The recorder's judgment stood in the setting, which should describe the source's case. Settings 9391, 9393, 9398 and 9423 now say what the measure does and what the text leaves out; the judgment stands in the note, marked as ours. No harm mark, since the guide reports no harm. GAP-1272 now also names the strap on the stairlift, the camera that watches day and night and the device worn on the body. The critic is wrong that 9402 and 9403 had carried the mark: both stand at 0. Only 9389 had it. |
| 1170, two words under the wrong term | Accepted | "Toegangscontrole" now names TERM-595, the control of who goes in or out. The care cushion has a provision of its own, TERM-597; my first judgment that it is not ours was wrong, since the catalogue holds other loose furnishings. The alias rows 3859 and 3862 follow their words to these terms, see "The two retired aliases" at the end. |
| 1171, credit | Accepted in substance | The note on REF-01255 gives the page foot, everyone thanked, the drawings' marks and the running title. The regional mobility commission is added as contributor. That "Ruimten-Mobiliteit" is Espace Mobilité is written as a possibility only. |
| 1172, tier of REF-01255 | Settled: tier 5. Not a question for the owner | See below. The tool takes no disposition for a finding withheld for the owner, so it is not in `qc_dispositions.json`. |
| 1173, direction of cross slope | Accepted in part | The direction stands. The reason now names the measurements held and the risk for blind people. |
| 1174, searches | Accepted in part | Notes of 681, 684, 689 and 690 corrected by addition. That the search for disabled people's own work ran last on circulation cannot be repaired; it ran before any admission. The missing absence class is no fault: the schema allows it only where a search found nothing at all. |
| 1175, the Changing Places drawings | Accepted in part | 8558 names the hook at 140 cm; 8707 no longer says what the curtain divides. The 115 cm of the door is in GAP-1247, so that part is wrong. |
| 1180, grade note for MOB | Accepted | The note says that the drawings carry the association's initials. |
| 1176 to 1179, 1181, survived | Agreed | The authors' own limits for REF-01035 (treadmill, mild disease, no walking aid) stood in no cell; they are now in the note on its reading, with the cost of walking downhill. |
| 1182, not reached: counted twice? | Read by me: no | All eight answers rest on a single line of evidence. Wherever REF-01255 or the Brussels rule REF-01044 is listed in them, it stands as discounted, so neither adds weight. |

**The critic's point 8** is right about run 27's migrations. It changes no row.

## Tiers and grades

- **REF-01255 stays tier 5.** The owner's answer of 2026-12-07 puts a disability organisation's own publication at tier 2. This is the ministry's: it stands first in the foot and as issuer, and page 71 thanks the confederation as an outside association for taking part. OD-177 holds that taking part is not leading the work. Much of the text also repeats the region's rules.
- **REF-01256 stays tier 5**: the advice of a government agency, with no study named. 2020 is the date on which the file was made (28 May 2020, read from the file); the row says so.
- **PROXY holds for every group.** Neither text says that anyone was asked or tested; nobody with a brain injury took part in REF-01035.

## Cross slope

I read every live row held on the quantity (about 45). Every limit is a greatest slope, and one guide allows none on a ramp. Measured results agree: the force on the wheels and in the shoulder rises with the slope. For blind people one source says that too much slope leads them off the way. One Scottish statement (7389) says that people who see badly can sometimes use a slope to find their direction; it does not ask for a steeper one. So the groups do not want opposite things, and "contested" would be wrong. The drawing on page 22 shows the pavement falling towards the road, so setting 9304 is right.

## My own findings

- **9424, English corrected.** "Als iemand gaat zitten" was given as "sits down". The passage is about someone lying at rest, so it is "sits up". As it stood, the alarm would have warned at the wrong moment.
- **Observation 94** ("uphill and downhill slopes") is adjudicated: a test condition on a treadmill and no name of a ramp. The figures stay where they are.
- **9372** (gap of 6.5 cm at the vehicles): the harm mark is weakly grounded, as the sentence only sets the gap against a recommendation. The same page says that the gap limits access, so I left it. I changed its relation and put it back in the same script, since my change turned the meaning round; both steps show in its notes.
- **Kerb of 2 cm.** The handbook allows it for wheelchairs and does not say how a blind person finds it. GAP-1271 holds this rightly.
- **Titles.** The English of both is right and is reviewed.
- **Aliases.** The other alias types and adjudications of the run fit their terms.
- **Links to groups.** The reasons fit their rows. REF-00468 is named only where room to pass or turn is meant. The other context links have no source and are thin, not false.
- **`reader-faults.md`** describes decisions I agree with.

## What I read

- All 185 live rows of the run, English beside Dutch. Of the Brussels handbook, the 113 rows that stand on 20 of its pages (5, 6, 11, 12, 21 to 25, 27, 29, 31, 42, 43, 45, 54 to 56, 60, 61) against the page text, and pages 22 to 24 as images. The rows of the other pages were read against their stored quotations only, and so were those of REF-01035, of which I read the discussion. REF-01256 I read whole, 13 pages.
- `work/answers_compared.txt`: I compared the main cells and the governing figures of the eight answers with those before. They are the same.
- **No new figure is the same case as an answer.** The author is right.
- Part A: the rows from the government's report on the Flemish rule (REF-00995, articles 13 to 31), about 30, of which articles 19 to 21 against the text; no fault. The first drawing of REF-01253. Of run 28, the dispositions of 1153, 1156, 1157 and 1161 beside the findings, and the first part of its `qc_apply.py`, which does what they say for 1153, 1156 and 1157. The answers made by run 27 are all withdrawn since, so they were not read.
- Not read: `fix6.py` of run 28, the end of its `qc_apply.py`, and the repair of 1161 in the database.

## Left open

- Nothing for the owner.
- A verb that moves or withdraws an alias (GAP-1269).
- The definition of TERM-597 says "big and firm enough for an older child or an adult". Row 9425, filed under it, speaks of ordinary cushions that are too small. The size is what the guide asks for, not what the thing is. Better: "A loose cushion on which a person lies while another cares for them." This holds up nothing.
- `pmcid` of REF-01035 is empty and no verb sets it; the number stands in the note on its reading.
- The refusals from my trials are disposed, as the author reports.

## The two retired aliases

Checked on 2026-12-26, read-only. **Accepted as it now stands.** The two rows were moved, not retired.

- **Rejected before.** The author's first hand fix kept the rows under the old terms and marked them DEPRECATED, with their origin first as "unrecorded" and then as made by a model. I rejected it because those values were untrue, and the tools refuse to write DEPRECATED and the model mark for that reason.
- **3859, "verzorgingskussens",** stands under TERM-597 with its own observation 1758. That observation was judged to the term by verb, and the term was made by verb from the caption on page 8 of the guide.
- **3862, "toegangscontrole",** stands under TERM-595 by its place, page 13 of the guide. Form 3866 holds the same occurrence, and the note says that it is one and not two.
- **Checked.** Every cell of the two rows agrees with `spot-repairs.jsonl` (21 lines), and each before-value follows from the line before it. TERM-289 and TERM-360 no longer have either word. `alias_provenance_audit.py` ends green, and no value in the rows is untrue.
- **No rule is got past.** No verb moves an alias, so this is a hand fix that section 4 of the plan allows. Earlier runs moved forms to the term they name in the same way.
- **The harm is a row again.** 9425 says that ordinary cushions are mostly too small for bigger children and adults, with its harm mark. GAP-1270 says that the cushion has its place.
