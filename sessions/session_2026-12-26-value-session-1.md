# Value session 1: door width, visual contrast and ramp slope taken to an answer

The first session under the owner's answer OD-186: held evidence taken through to a value for the owner to look at. Rows only; no code, schema or check changed. No source was searched for or admitted. It started from run 21's branch (pull request 342).

## The answers a reader now gets

- **Door width, wheelchair users: 900 mm (●).** From drawings of a public toilet by the Norwegian association of disabled people. The one study that measured people in wheelchairs and scooters asks for at least 860 mm; the widest in its own tables measured 1008 mm.
- **Door width, blind and low-vision people: at least 1200 mm (●).** From RNIB's handbook, for outside doors, for a person with a guide dog or a sighted guide. Nothing held gives an inner door.
- **Door width, walking: at least 900 mm (○).** Rules alone; the 900 mm is for an escape route in German workplaces.
- **Visual contrast, blind and low-vision people: at least 70 points (●).** From RNIB's handbook, for lettering and small shiny controls; it asks for 30 to 60 points elsewhere, and the question beside the answer says so.
- **Ramp slope, wheelchair users: at most 5 percent, 1:20 (●, provisional).** From FUB in Sweden and a French association of disabled people. It stays provisional until an American study known only from its summary is read (GAP-016).

A question in plain words stands beside each of these but the one on walking, and is shown with it.

## The page

It is read from the database when run, and nothing it writes is committed:

```
python3 scratchpad/session_2026-12-26-value-session-1/work/render_page.py 9 /tmp/door-width.html
```

`8` gives visual contrast and `3` ramp slope. The page was looked at in a browser at 1200 and 360 pixels. Its accessibility was not tested further.

## What was repaired

- **Door width held two measures.** Figures that give the width of the door and not the opening left to pass (Québec, Switzerland, a rule of Taiwan, a French memento) now stand under a measure of their own, "width of the door itself" (parameter 151).
- Eleven code figures on door width had been read once and never translated; they are translated, read again and mended. Ten figures that these codes hold and no row had were added.
- Three figures recorded as exact are least values by the words of their source (extractions 5412, 5431, 5433).
- The origin of figures that repeat a rule was recorded for the Swiss, Finnish, Québec, French and Spanish ones met here.
- Two figures on ramp slope that the engine could not read (1:20 and 8 percent) can be read now; GAP-821 is closed.
- 43 figures on contrast and slope whose groups were joined by context alone now name the held source that ties them.
- An old question on ramp slope, written in the project's own terms, gave way to one a reader can follow.

## Judgments the owner may want to look at

- **The figure shown is not always the most accommodating one held.** The owner's answer of 2026-11-14 is that the most accommodating value stands unless research shows worse results. The engine takes the figure from the strongest kind of source alone. So 900 mm is shown where Norway asks for 1160 mm in buildings for many people, and 5 percent where a Danish handbook recommends 4. No value was typed; the wider rule is named beside the answer, and the fault is GAP-1137.
- **The Norwegian 0.9 m was first left out, wrongly.** The author read the drawing as giving the width of the door. The critic showed that it measures from the frame to the leaf standing open. With it the answer went from 860 to 900 mm.
- **Contrast is one measure for four kinds of thing** (GAP-1128). Its one headline is the highest of them.
- **No answer is shown for contrast under the need to work without sight:** contrast does nothing for a person who sees nothing.

## What could not be settled

- A clear inner door for a person who is guided (GAP-1123); door width for fat people (GAP-1124) and from people who walk with difficulty (GAP-1125).
- Where RNIB takes its points of contrast from (GAP-1127).
- About ninety rule figures on door width still reach wheelchair users by context without the source that ties them, though one is held; no verb adds it to a link that exists (GAP-1140).
- About twenty rule figures on ramp slope keep a condition in their unit and cannot be read by the engine. They change no answer today.

Not taken: movement space and reach height have no direction and cannot give a value; corridor width is contested between groups and gives none by rule.

## Readers, critic, repairs

Every figure written or changed was read by an instance that had not written it, and all are verified. One independent critic (adversarial pass 48, an Opus instance, the same model as the author's) sustained twelve findings; ten are repaired in a second migration, and two are the engine's fault above, accepted and left open. The three rows changed after it were read again; the repaired answers were not read by a second critic, and the next run's critic takes them.

**Two cells were changed by hand, after the critic.** The engine marks an answer as resting on unverified sources when any source it gathered is unverified; the blocking check asks this of the sources the answer rests on. The mark was emptied on two ramp answers (specifications 18 and 20), logged in `spot-repairs.jsonl`, and the engine's fault registered. No other instance has read this; the next critic takes it. The three answers for blind people were worked out again at the same time, so that they account for every figure held; their value is the same.

The critic also read run 21's last three migrations, which no critic had read, and found that they hold.

## Software faults registered, not patched

In `scratchpad/session_2026-12-26-value-session-1/issues.jsonl` and the register: the shown value taken from the strongest kind of source alone; an exact figure read as a most value too; a misprinted decimal that cannot be entered; no verb that adds a connecting source to a link; the text of a question that cannot be corrected; no renderer of a specification page; the mark for unverified sources set too widely.

## Questions for the owner

None. His earlier rulings settle what came up.

## Returns to an earlier stage

- Judgment to base: one term and one parameter, "width of the door itself", and the definition of door width said in plain words.
