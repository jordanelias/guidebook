# Value session 3: slopes of paths, slope to the side, room beside a door, and things that stand out into a way given an answer; ramp slope answered for people who walk

The third session under the owner's answer OD-186. Rows only: no code, schema or check changed, and no new source was searched for or admitted. It started from research run 31's branch (pull request 360).

## The answers a reader now gets

| Measure | For whom | Answer now | Before | What it rests on |
|---|---|---|---|---|
| Ramp slope | people who walk with difficulty | at most 5 percent, 1:20 ● | none | a guide by five Belgian associations; its reason speaks of wheelchairs |
| Ramp slope | wheelchair users | at most 5 percent ●, provisional | the same | the same guide, FUB in Sweden and a French association of disabled people |
| Slope of a path along its length | wheelchair users, people who walk with difficulty, blind and low-vision people | at most 2 percent ● | none | the Belgian guide, as the ideal, only where a level way cannot be had |
| Slope to the side | the same three groups | at most 2 percent, 1:50 ● | none | the Belgian guide; for blind people the handbook of the RNIB too |
| Room beside a door, on the side of the handle | wheelchair users | 1000 mm ○ | none | the preference of a Swedish government agency, in place of the 500 mm of the Belgian guide |
| Room beside a door | people who walk with difficulty | at least 500 mm ● | none | the Belgian guide |
| Room beside a door | blind and low-vision people | at least 600 mm ○ | none | the building code of Québec, for a door that is pulled |
| How far a thing may stand out into a way | blind and low-vision people | at most 100 mm ● | none | criteria from Québec for people with a visual impairment |
| Lowest edge of a thing that stands out | blind and low-vision people | at most 250 mm ● | none | the RNIB's handbook, for the rail of a low sign on two posts |

A question in plain words stands beside each of them and is shown with it.

## The one judgment that two figures are about the same thing

**The Swedish 1 metre for the Belgian 500 mm, beside a door.** Both are the free distance on the handle side of a door opened by hand, up to an inside corner, so that a person in a wheelchair can come beside the door and reach the handle. The Belgian guide measures to the handle, the Swedish sheet to the edge of the door, so the Swedish figure asks for at least as much.

**What speaks against it, and why it stands.** The author first wrote that nothing held finds more room worse for anyone. The critic showed that this was wrong. In the Norwegian test one person in a powered wheelchair with very little reach had more trouble at 500 mm than at 350 to 450, and could not open the door at 300 or less. A second person had slightly more trouble at 450 and 500 mm than at 300 to 400. No one was tested above 500 mm. The findings therefore speak about 500 mm, the figure replaced, and not about 1000. The first is now recorded as a finding, stands on the page, and is named in the reason; the second is in GAP-1316. Whoever reads the rule more strictly can withdraw the judgment, and the answer goes back to 500 mm ●.

## Judged and left alone

- **English 1:60 beside the 2 percent on paths.** It is what the English guidance calls level; where a slope is needed it allows up to 1:20 with places to rest. The Belgian 2 percent is for a slope that is needed.
- **An Irish rail for the cane at 150 mm, barriers at 100 and 51 mm, beside the 250 mm.** They are rails under a projection and bars that close a way, not the rail of a sign.
- **An American 1065 mm beside a door.** It holds for one way of coming to the door, and 915 mm meets the same rule.
- **A bar at 150 mm in the railing at the end of a railway platform** was first the answer for things that stand out. It belongs to a railing that closes a way, and the condition is recorded now.
- **The figures of runs 27 to 31 on the measures already answered** change none of them. Belgium's five associations ask for 950 mm at entrance doors; the question beside door width now says so.

## What was repaired

- People who walk with difficulty were not joined to the figures of the Norwegian test of rollators, nor to the Belgian guide's; blind people not to two of its slopes.
- Six findings of the Norwegian test that no row held were added.
- About a hundred links that named no source tying the group to the measure name one now.
- The Norwegian door test had 45 people, not 45 tests; fourteen rows say so. The direction in which one goes through the door was missing on several.
- 36 rows from a Swiss summary (run 30) said "blocks of flats" where it has residential buildings, and did not say that it leaves open which rule each measure comes from.
- The question of an unread American study of wheelchair users had also held back the ramp answer for people who walk. It is written again for wheelchair users only.

## The pages

Read from the database when run; nothing they write is committed:

```
python3 scratchpad/session_2026-12-26-value-session-3/work/render_page.py 30 /tmp/room-beside-a-door.html
```

`3` ramp slope, `9` door width, `34` slope to the side, `66` slope of a path, `77` how far a thing stands out, `78` its lowest edge. All seven were opened in a browser at 1000 and 360 pixels and none overflows; one was looked at. The answers and questions of each were read, the long tables by country were not. Accessibility was not tested further. The page script is value session 2's, with notes for researchers left out of "Not known".

## Readers and critic

Every changed row and every question was read by one of two instances that had not written them. All faults were applied and read again; no row is left unconfirmed.

One critic (adversarial pass 60, the same model as the author's) sustained eleven findings, two of them grave: the false sentence above, and that the 2 percent on paths had been withheld from blind people though the guide names them. Nine led to repairs; one is a sentence of the software; one is disputed in part. No second critic has read the repairs; the next run's takes them (the three migrations of this session after the first).

**Owed from run 31:** the critic read run 30's first repair migration row by row, 43 rows and 23 links, and found the two faults named above and no wrong number. Ten readings of drawings could not be checked, because the PDF of the Swiss summary (REF-01261) is not kept here: 9475, 9482, 9486, 9496, 9501, 9502, 9506, 9507, 9508, 9556. It also read run 31's repairs, which hold; one author entry (679) was not compared.

## What could not be settled

- What slope of a path, and what slope to the side, people who walk with difficulty can manage (GAP-1307, GAP-1308), how much room a rollator needs beside a door (GAP-1306), whether more than 500 mm there helps (GAP-1316).
- For people who see little, a slope to the side can lead off the way, and can also help to keep it (GAP-1309).
- Contrast for people who walk with difficulty: no figure is held, so no answer (GAP-1310). For people who see nothing contrast does nothing.

Not taken: movement space, reach height, lift cars and parking bays, although some hold more figures. Reach height has no direction. The others put length and width, or several kinds of room, under one measure (GAP-865), and one number would mislead. Operating force does the same.

## Software faults registered, not patched

- The words that warrant a group link cannot be corrected (GAP-1313).
- An agency's preference is called "a building rule or standard" in the stored note (GAP-1315). The page does not print it.
- Met again: no verb adds a connecting source to a link (GAP-1140).

## By hand

Nothing was changed by hand in the database.

## Size of the database

74.8 MB at the start, 76.0 MB at the end. GitHub refuses 100.

## Questions for the owner

None. His earlier rulings settle what came up.

## Returns to an earlier stage

- Specification to judgment: the findings and groups the critic showed to be missing.
