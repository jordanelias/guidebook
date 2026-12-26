# Which way is better: directions that held sources already state

A data session: rows only, no code. It searched nothing and admitted nothing. It carries out step 4 of `workplan/2026-12-25-resume/PLAN.md`.

No value can be shown for a quantity until the record says which way is better for disabled people. For most quantities nobody had gone back to look. This session read every recorded sentence of every active quantity that had no direction, proposed 42, and recorded the ten a second reader found stated.

## What was recorded

| Quantity | Direction | Source | Group the source speaks of |
|---|---|---|---|
| door width (9) | wider is better | REF-00468 | people who use wheelchairs and scooters |
| clear distance beside a door handle (30) | more is better | REF-01161, REF-01176 | wheelchair users; people with a short reach |
| speech above noise (107) | more is better | REF-01175 | children with a hearing loss |
| height of letters on signs (15) | larger is better | REF-01215 | a person with a developmental disability |
| lowest edge of an object that stands out (78) | lower is better | REF-01139 | people who use a white cane |
| reach depth (26) | less is better | REF-00468, REF-01156 | wheeled mobility users; people who sit |
| pile of a carpet (99) | lower is better | REF-00987, its advisory | wheelchair users |
| noise of furniture and objects in use (109) | less is better | REF-01175 | children with a hearing loss |
| **corridor width (4)** | **contested** | REF-01147, REF-01139 | people with reduced mobility: wider. People with a visual impairment: very wide makes it harder to find the way |
| **reverberation time (7)** | **contested** | REF-01119, REF-01060 | hard-of-hearing people: as short as possible. People with a visual impairment: too much absorption makes distances hard to judge |

Two directions of earlier sessions keep their direction and now rest on a source that states it, since the critic showed that the sentence given did not: operating force (6, now REF-00468) and the gap between platform and train (68, now REF-01203).

Lift car size (94), set by run 17, was read again in the same way: the sentence bears it.

## Judgments the owner may want to look at

- **Door width was disputed.** One study (REF-01105) reports that people who are blind or see badly found "extra wide doorways" demanding. The critic, and at first the adjudicator, took that as disagreement between groups. Two readers separately found that what burdened them was the weight and the price of those doors, not the width, and that one of them valued the width; the adjudicator then agreed. The reason on the row keeps the burden, and the report's own reserve that doors wider than the 1041 mm it tried could pose problems.
- **Noise in a room (14) has no direction**, though a source says lower is better, because RNIB says that places without any sound make life much harder for blind people, and the quantity as recorded covers all sound. With a definition limited to unwanted noise it could be set.
- **Contrast (8) has none**: the study that asks for more measures contrast on another scale than the one the quantity is defined by.
- **Reach height (25) has none**: too high and too low both fail. The reader had called it contested; it is a band and not a disagreement about which way is better, and the choice of leaving it open can be undone.

## Refused, and why

The readers' answers are in `scratchpad/session_2026-12-26-directions-from-sources/packet-directions-1-answer.json` and `-2-answer.json`, with a reason for each. Most of the refused sentences only set a least or a most value, or say that one size is too small (OD-187 is open). The nearest: contrast (8), distance of a control from a corner (89), cross slope (34), sound of a hand dryer (85), reflectance of walls and ceilings (79).

## The critic and the adjudication

One critic of another model (adversarial pass 43) read the ten directions and the hand repairs of six earlier sessions. It sustained eleven points; an Opus instance that had written none of the rows decided them (`qc-report.md` in the session's folder). Its gravest besides door width: a figure of RNIB for a person with a guide dog, 1.2 m, was linked to people with mobility impairments on words from another sentence. The three links are withdrawn; with them the trial had shown 1200 mm for doors instead of 860 mm.

**Hand repairs no critic had read.** Of the cells changed by hand that the critic did not reach, the adjudicator read 63; none was wrong. The critic's own sample found the two reasons named above. Not read by either: the figures, group links and translations that `session_2026-12-24-qc-adjudication` wrote through verbs, the register rows of `session_2026-12-23-repair-1-register`, and 189 figure updates of `data_20261225003232` made through verbs, 123 of which change notes only.

GAP-990 is closed by commit 0057e8c2 (merged): a figure is marked verified only against the packet its reader was given. GAP-602 stays open: no commit answers it, and it waits on OD-191.

## What was not done, and why

- No determination was written. The engine was run on throwaway copies; the result is `engine-trial.json`.
- About ninety quantities were never proposed: the author found no sentence in them. The critic sampled five of these and twelve refusals and found nothing missed.
- Statements filed under provisions were searched for opposing sentences by pattern, not read whole.
- Group links of the ICF and access-need lenses were not tried in the engine.

## Slips of this session

- The first reason for door width named the wrong page and called the objection one of force alone. Both were corrected.
- The first packet left out RNIB's sentence on places without sound; it was found before anything was written, and the reader changed its answer.
- One command printed the beginning of an e-mail address into the transcript. It is masked in the copy that is committed.
- One of the first engine trials was run on the largest group only; it was repeated for every identity group.

## Problems with the machinery

- No verb changes a recorded direction or the source it points at: three cells were changed by hand and one changed back, each a line in `spot-repairs.jsonl`.
- No verb retires a relation: 748 stands on a retired row.
- `correct-cell` keeps whole old wordings in the notes, so the notes of 6, 9 and 68 are long.
- The price of powered doors, which REF-01105 names, is in no live row (economic findings are ignored for now).
- Row 599 (reverberation in an office) records no place; it stands on PDF p. 11.
- Row 1107 states a preferred door width of 1200 mm with "=", so the engine reads it as a most value as well as a least one.

## Next

The queue is unchanged: `python3 scripts/db.py next-run`. The next critic takes this session's last two migrations.
