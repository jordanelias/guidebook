# Value session 4: headroom, the length of a ramp between level places, landings on ramps, and the depth and height of steps given an answer

The fourth session under the owner's answer OD-186. Rows only: no code, schema or check changed, and no new source was searched for or admitted. It started from research run 36's branch (pull request 368).

## The answers a reader now gets

None of these measures had an answer before.

| Measure | For whom | Answer now | What it rests on |
|---|---|---|---|
| Free height above a way | blind and low-vision people | at least 2.5 m ● | the guide of the Danish association of the blind, under signs, awnings and overhangs outdoors |
| Free height above a way | tall people | at least 2.30 m ○ | the Flemish building rule, whose report names them |
| Length of a ramp between level places | wheelchair users, people who walk with difficulty | at most 6 m ○ | the German standard, for ramps of at most 6 percent, in place of the 10 m of a Belgian guide |
| Length of a landing on a ramp | wheelchair users | at least 1500 mm ● | a guide by five Belgian associations |
| Depth of a stair tread | people who walk with difficulty; blind and low-vision people | 300 to 450 mm ● | the handbook of the British organisation RNIB, for stairs outside |
| Height of a step | people who walk with difficulty | 150 to 180 mm ● | the same handbook |
| Height of a step | blind and low-vision people | 125 to 180 mm ● | criteria from Québec for people with a visual impairment |

A question in plain words stands beside each and is shown with it.

**Ramp slope** was worked out again because rows behind it changed: at most 5 percent ● for the same people as before, provisional for wheelchair users. The question now also names a Swiss leaflet on ramps of at most 4 percent outdoors.

## The one judgment that two figures are about the same thing

**The German 6 m for the Belgian 10 m.** Both are the longest stretch a ramp at a public building may run before a level place. The Belgian figure is for 5 percent; the German one is for every ramp of at most 6 percent, so for 5 percent too. No finding held says that a shorter stretch serves anyone worse. In an American test of 1979 almost half the wheelchair users could not go 12 m up at 1:12. In a Norwegian test all 21 people went at least 10 m at slopes up to 1:10, and its authors think stretches longer than 6 m possible; that does not show 6 m to be worse. **The limit of 6 percent cannot be shown in the large figure;** the text beside it opens with it.

## Judged and left alone

- **Danish steps of at most 150 mm beside the British 150 to 180 mm.** I had judged them the same case. The critic showed that one is for streets and the other for the stairs outside a building, and that the two together gave exactly 150 mm, which neither source asks for. Withdrawn; the page names the Danish figure.
- **Irish landings of 1800 mm beside the Belgian 1500 mm.** They hold for the foot and head of a ramp only; between two runs Ireland too has 1500.
- **Ramps of at most 4 percent in Denmark and Switzerland beside 5 percent.** They are for ways outdoors.
- **Deeper treads in Ireland (350 mm) and Switzerland (350 to 520 mm).** Each is for a case of its own.

## What was repaired

- **A test was recorded as held outdoors that was held indoors.** The Norwegian test of wheelchairs and rollators on a ramp stood for slopes outdoors but was made in a heated hall, and its 24 and 60 metres are sums of climbs of 12 m. 26 rows, four reasons and the question beside the slope of a path said otherwise.
- Three steeper Belgian ramps (5, 2 and half a metre) are tied to their condition, that 5 percent cannot be had. Without it half a metre would be the answer for every ramp.
- Links between figures and groups that named no joining source name one now, on the figures these answers rest on.
- Four measures have a direction read from a source (headroom, ramp length, landing length, step height); that of ramp length had been the project's own judgment.
- Added: three German figures, one condition, three sentences of the English and Irish guidance and two of the Norwegian report.

## Readers and critic

Every changed row and every question was read by an instance that had not written it. Three rows stay preliminary though found right, because their sources have no full reading recorded for the measure: 116, 11513, 11514. No answer rests on them.

One critic (the same model as the author's) read the committed answers. It named fourteen faults. The gravest: the American ramp tests had not been met, because they are filed under slope; 2.5 m had been shown for tall people at full mark, though the guide does not name them; and steps had been answered for a need that is about dizziness and migraine. **Those answers are taken back or changed.** Two of the fourteen are rejected in part, with reasons in the register. No critic has read the repairs; the next run's takes them.

**Owed from run 36:** the critic read its two repair migrations. Two small faults: a mark that says a citing look-up was made for REF-01273 where only a title search was, and reasons that lean on a study of autistic people's homes without saying so. Both are mended in words; the mark itself no verb can lower (GAP-1376). Not read: the register rows, the stored findings of pass 65, one relation's label, one alias, candidates beyond their titles, and the study on homes itself.

## What could not be settled

- How far a person who walks with difficulty can go up a ramp before a rest.
- At what depth a tread is too deep, and why a step should not be lower than 100 to 150 mm.
- Where the Danish 2.5 m comes from. The road handbook of 2017 had the same figure; if it was taken from there, the mark is weaker.
- Free height for wheelchair users: the figures held are for vans, mixed with those for people on foot, so no answer is shown.
- Landings for blind people: Québec asks for 2120 mm before an outside stair, "without being excessively deep", and gives no upper figure.
- Ties of stair figures to the need about dizziness and balance need a reading of their own; the answer on thresholds for that need (value session 2) stands on ties of the same kind.

Not taken: background noise (three figures for deaf people), reach across a surface, letter height, operating force and rise of a ramp. The first is thin, the others put several things under one measure.

## The pages

Read from the database when run; nothing they write is committed:

```
python3 scratchpad/session_2026-12-27-value-session-4/work/render_page.py 11 /tmp/headroom.html
```

`11` headroom, `12` ramp length between level places, `35` landing length, `70` tread depth, `71` step height, `3` ramp slope, `66` slope of a path. The first five were opened in a browser at 1000 and 360 pixels and none overflows. The answers and questions were read; the long tables by country were not. Accessibility was not tested further.

## Software faults registered, not patched

- The large figure cannot carry the condition under which it holds.
- A judged figure and the other end of a range can together give a value no source asks for.
- A source read whole before a measure existed cannot have a figure on it verified without another full reading.

## By hand

Nothing was changed by hand in the database.

## Size of the database

87.2 MB at the start, 88.4 MB at the end. GitHub refuses a file over 100 MiB.

## Questions for the owner

None. His earlier rulings settle what came up.

## Returns to an earlier stage

- Specification to judgment: findings filed under a neighbouring measure, and groups the sources do not name.
