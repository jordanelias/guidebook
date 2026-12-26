# Value session 2: door width held, ramp slope worked out again, turning circle and threshold height given an answer

The second session under the owner's answer OD-186. Rows only: no code, schema or check changed, and no new source was searched for or admitted. It started from research run 26's branch (pull request 351).

## The answers a reader now gets

| Measure | For whom | Answer now | Before | What it rests on |
|---|---|---|---|---|
| Door width | wheelchair users | 900 mm ● | the same | the drawing of a public toilet by the Norwegian association of disabled people |
| Door width | blind and low-vision people | at least 1200 mm ● | the same | RNIB's handbook, outside doors, with a guide dog or a guide |
| Door width | walking | at least 900 mm ○ | the same, without a question beside it | a German rule for doors on escape routes in workplaces |
| Ramp slope | wheelchair users | at most 5 percent, 1:20, ●, provisional | the same | FUB in Sweden and a French association of disabled people |
| Turning circle | wheelchair users | at least 1800 mm ○ | none | Irish building guidance on toilets, in place of the 1600 mm of the Norwegian association |
| Turning circle | need for room for larger bodies and chairs | at least 1850 mm ◐, provisional | none | one German study of homes, for powered chairs or a helper |
| Threshold height | wheelchair users, and walking | at most 13 mm ○ | none | the American rule for doorways and Nova Scotia's, in place of the 15 mm of RNIB's handbook |
| Threshold height | blind and low-vision people | at most 13 mm ○ | none | a rule of Québec's building code, taken over by an organisation for people with a visual impairment |

A question in plain words stands beside each of them and is shown with it.

## The judgments that two figures are about the same thing

Four stand. Before each, the recorded findings were looked through for a worse result at the more accommodating value; there is none.

- **Turning, Ireland's 1800 mm for the Norwegian 1600 mm.** Both are the clear floor in which a wheelchair turns in a toilet for disabled people outside the home. One is the side of a square, the other the width of a circle, and the circle of 1800 fits in the square.
- **Turning, Nova Scotia's 1700 mm for the same 1600 mm.** The same room, the same circle. Not shown, because Ireland asks for more.
- **Threshold, the American 13 mm for the British 15 mm.** Both are the most a threshold may be where there is one, in a doorway into or through a building.
- **Threshold, Nova Scotia's 13 mm for the same 15 mm.** The same, with a softened edge.

**One was withdrawn after the critic.** The author had taken Australia's 5 mm for the same case as the British 15 mm. The British figure is for a threshold that cannot be avoided, and for that case the Australian rule has 15 mm too. The answer went from 5 to 13 mm.

**On door width none was recorded.** Each of the twelve wider figures was read at its source, and each is for a door of another kind: entrances and outside doors (Brussels, England, Ireland, Japan's higher standard), Norwegian buildings for many people, lifts and platform lifts (three American figures and one of Nova Scotia), a deep opening, a Changing Places toilet, a door off a narrow corridor. The kind is now recorded with each. The question beside the answer names them.

**The Danish ramp of 1:25 was left beside the answer.** It is a recommendation for streets; the same handbook's most value is 1:20, which is the answer.

## The page

Read from the database when run; nothing it writes is committed:

```
python3 scratchpad/session_2026-12-26-value-session-2/work/render_page.py 9 /tmp/door-width.html
```

`5` gives the turning circle, `24` threshold height, `3` ramp slope. It is the page of value session 1 with three changes: a judgment of this project is said where one was made, a question about one group no longer appears under another, and notes meant for researchers are left out. The door page was looked at in a browser at 1000 pixels and does not overflow at 360; the text of the pages for turning circle and threshold height was read. The ramp page was not read through. Accessibility was not tested further.

## What was repaired

- The direction of the turning circle (more is better) is recorded from the American study that measured it, confirmed by a second reader.
- Three French figures of 1.50 m and the two of a Changing Places toilet in Ireland are least values by the words or the drawing of their source, and had been recorded as exact.
- Two figures of a German study describe wheelchairs and ask for nothing; they are findings now.
- Eleven rule figures on turning that had been read once were translated, and their origin recorded.
- The outcome of a Danish kitchen test stands in the row a reader sees, for thresholds and for turning; it had stood in a note only.
- An American finding on a door with a threshold of 6 mm carries its harm mark.
- The figures behind the answers on thresholds name the source that ties them to the groups.

## Readers and critic

Every changed row was read by an instance that had not written it, in five packets; all faults were applied and read again. Seven rows found right stay marked "read once", because their sources were not read to the end (GAP-1239).

One critic (adversarial pass 54, an Opus instance, the same model as the author's) sustained eleven findings, four of them grave. Eight led to changes in the rows: the threshold judgment, the questions beside threshold height and door width, the condition of the German 900 mm, the harm mark, the wording of the ties. Three were accepted without a change to a row. The questions were then read against their sources by another instance, and four reworded as it said. No second critic has read the repairs; the next run's takes them.

**The figure lists of run 25, which nobody had read:** the critic read those of its last eleven answers. One governing figure was wrong there, a ramp into a train, which run 26 had already withdrawn. One held on a condition nobody had recorded, the German 900 mm; it is recorded now. The reasons for leaving figures out were not checked one by one.

## What could not be settled

- **Door width is a toilet door's.** No figure of a strong source is held for entrances, where rules ask for 950 to 1200 mm. The question says so.
- **"None" cannot be shown as an answer.** RNIB asks for no threshold at all; the software can show only the figure that is still allowed (GAP-1246).
- **What turning space serves most people.** The largest study found 2100 mm for 95 percent of wheelchair users and 2500 mm on scooters, and its authors recommend no figure.
- **Turning with a rollator** (GAP-1238): the one rule gives 1200 mm, which a test speaks against, so no answer is shown.
- Further figures on turning in five rules (GAP-1239), none seen above 1800 mm.

Not taken: movement space and reach height have no direction; corridor width and kerb height are contested; path slope and operating force each put different things under one measure.

## Software faults registered, not patched

- **The mark for unverified sources** (GAP-1144, met again). Two checks ask for opposite values, so ramp answers 119 and 121 were emptied by hand again, logged in `spot-repairs.jsonl`. The check `derivation_handshake_integrity`, which only advises, therefore still reports both.
- A saved file whose log line names no source cannot be tied to it afterwards (GAP-1245). It keeps an Australian guide on ramps unverified, and with it the wrong mark on one ramp answer. The file was fetched again three times without success.
- "None" cannot be an answer (GAP-1246).

Value session 1's fault that a wider rule can never be shown (GAP-1137) is met by the judgments used here; it is still open in the register.

## Questions for the owner

None. His earlier rulings settle what came up.

## Returns to an earlier stage

- Specification to judgment: the threshold judgment and the condition of the German door, after the critic.
