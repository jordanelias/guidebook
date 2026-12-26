# Adjudication of research run 33

By Claude, adjudicator of run 33, who wrote none of its rows. 2026-12-26. Corrections: `work/qc_apply.py`, run on the scratch copy with no failures, and one new row (`work/rows_R.txt`). The answers on low edges (78) were withdrawn and worked out again once (`work/answers_compared_4.txt`).

## Verdict

The run can be merged once another instance has read the ten figures in `work/qc_rows.json`. Row 10686 matters most: it alone states the 200 mm. No wrong value was found. The worst fault was in the question beside that answer.

## Low edges (78): 200 mm ● stays, on scaffolding alone

- **Display stands are out of the answer.** The guide wants them "uden for de naturlige gangarealer", outside the walking areas. Row 10369 now says so and is held under that condition (new row 10687).
- **Scaffolding stays in.** It is an open thing on the pavement that people walk into, and the guide wants the bar so that nobody falls in under it. That is the case RNIB's 250 mm speaks of too: an open thing on posts, in the way. Setting one apart and not the other would treat like cases differently.
- **By the rules**, the kind of thing belongs in the setting; a condition is for a figure that holds only when something else is met. The most accommodating figure of the strongest sources then states the answer.
- **What a reader must know** is in the new question (59): one guide, one kind of thing, no test, and no source held asks for 200 mm on things fixed to a wall.
- **"Exactly 200"** is a fault of the engine (GAP-1334). No value was typed; the question says that a lower bar is not said to be worse.

## Room beside a door (30): the withdrawal stands, on another ground

- Section 8 asks that both figures share element, setting and measurement "for every group they are recorded for". Whether that means the same groups on both is not settled by those words, nor by the owner's.
- It need not be settled. The two figures are not the same measurement: the Belgian guide measures from the handle to the corner, the Swedish sheet from the door to the corner. The stored reason now says this.
- The question beside the answer was true but thin. The new one (60) says that the numbers cannot be compared one to one, and names three more people who had some trouble with the most room (table C-4, read again).

## The critic's points

| Finding | Decision | What was done |
|---|---|---|
| 1252 display stands stand in the way | accepted | question, setting and condition put right |
| 1253 parting of the bars | in part | display stand set apart too; the other five stay as they were |
| 1254 unread row states the answer | accepted | 10686 waits for its reader |
| 1255 relation 1476 | accepted | marked as wrong by hand; no verb withdraws it |
| 1256 rule behind relation 1332 | accepted | reason replaced by hand |
| 1257 same groups or shared groups | left open | decides nothing now; not put to the owner |
| 1258 GAP-1316 | accepted | amended, with GAP-1150 |
| 1259 words for wheelchair users, 10007 | accepted in the reason | the links say that they are our judgment |
| 1260 comparator and origin, 10007 | disputed | decided in run 32, not reopened |
| 1261 words of 10317's links | accepted | the links say where the words stand |
| 1262 credits | accepted | CSU Slagelse and Signe Find Larsen added |
| 1263 "architects" | accepted | three notes put right |

By disposition: 8 repaired, 4 left standing with the reason (PROVISIONAL-DISPUTED), none rejected. The critic's remark on REF-00589 is mistaken: the repository of the University of Western Australia was tried and answered 403 (`issues.jsonl`).

## My own findings

- **Four figures the guide gives as "ca."** (10329, 10339, 10517, 10672) were stored as exact. They are now approximate and wait for a reader. Two older rows of another source (REF-01041: 9433, 9466) have the same fault and were left. No live answer exists on these four quantities.
- **Two alias types** were wrong: "Spejle" is broader than its term, "hylder, der kan trækkes ud" narrower.
- **Contrast, row 10570** as ">= 30" is right: the guide says "minimum 30" and "mindst 30" for the same measure, and the setting says where that comes from.
- **REF-01266** at tier 2 and not Co-1 is right: the page names its makers and does not say that any is blind. **REF-01267** as grey is right (OD-182). All four population grades (PROXY) are fair.
- **Title** of REF-01266 in English: reviewed and right.

## What I read

- **The words of every live row** of the run were compared by script with the saved texts: all are there, letter for letter.
- **Rows:** 32 drawn at random and the 11 of REF-01267, words against value, setting, groups, reasons and connection sources; the Danish ones also against their English. No wrong value.
- **Harm marks:** 30 of the 75, with their English; each reports trouble or danger.
- **Aliases and adjudications:** all 40 and 48. The six new provisions are sound.
- **Gaps** 1329 to 1334: the measures named in 1330 and 1331 mostly found again by searching the text; all of those match.
- **Searches:** the eight notes and the candidates' notes as far as candidate 984, not against the saved lists. `reader-faults.md`: fair.
- **Second readers:** the list of faults, cut short in places.
- **Part A (run 32's repairs):** the adjudicator's report, row 10007 with all its links, questions 52 to 55, page 54 of the handbook, point 8.2.1 of the decree. **Specification 353** (d450) counts 10007 through its live link 35270 and the two Belgian rows; run 32's last comparison shows every cell the same. The migration files were not read line by line.
- **Row 10317:** the sentence, value, "at most" and setting are right. A next reader may mark it.
- **Row 10231:** the sentence stands on page 19 and is a finding. Its link words are from the page on stairs, a general sentence, and no source connects them. A next reader may mark it as it is.

## Left open

- Nothing only the owner can answer.
- GAP-1329 says that OD-193 was decided on 2026-12-26 by an instance the owner asked to decide. `references/project-standards.md` still says "ASKED, unanswered". The coordinating session should record the decision there.
- `db.py` cannot correct the note of a relation or the reason of a withdrawal (issue `relation-notes-not-correctable`).
