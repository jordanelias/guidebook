A value session (OD-186): held evidence taken through to answers for the owner to look at. Rows and records only: no code, schema or check changed, no source searched for or admitted. Built on run 31's branch (#360), itself on #344, #346, #347, #349, #351, #352, #354, #356, #358 and #359; merge those first.

## What a reader now gets

| Measure | For whom | Answer | Before |
|---|---|---|---|
| Ramp slope | people who walk with difficulty | at most 5 percent ● | none |
| Ramp slope | wheelchair users | at most 5 percent ●, provisional | the same |
| Slope of a path | wheelchair users, people who walk with difficulty, blind people | at most 2 percent ● | none |
| Slope to the side | the same three groups | at most 2 percent ● | none |
| Room beside a door, handle side | wheelchair users | 1000 mm ○ | none |
| Room beside a door | people who walk with difficulty | at least 500 mm ● | none |
| Room beside a door | blind people | at least 600 mm ○ | none |
| How far a thing may stand out into a way | blind people | at most 100 mm ● | none |
| Lowest edge of a thing that stands out | blind people | at most 250 mm ● | none |

**One judgment that two figures are the same case:** a Swedish agency's preferred 1 metre beside a door, for the 500 mm of a Belgian guide. In a Norwegian test that went no further than 500 mm, two people had somewhat more trouble at 450 or 500 mm than at some smaller distances. That speaks about 500 mm, not 1000, so the judgment stands; the reason and the page name the clearer of the two cases. A stricter reading would withdraw it, and the answer would be 500 mm ●.

## See the pages from main

```
python3 scratchpad/session_2026-12-26-value-session-3/work/render_page.py 30 /tmp/room-beside-a-door.html
```

`3` ramp slope, `9` door width (its question now names the Belgian guide), `34` slope to the side, `66` slope of a path, `77` how far a thing stands out, `78` its lowest edge.

## Checks

- Every changed row and every question was read by an instance that had not written it; none is left unconfirmed.
- One critic (adversarial pass 60, the same model as the author's) sustained eleven findings; nine led to repairs. No second critic has read the repairs. It also read run 30's first repair migration row by row, which run 31 owed.
- This session searched nothing, so the batch gate is red on R1, R9a and R9b and on no other rule (OD-84).
- All blocking checks pass, run against run 31's branch. The first run found one fault, answers for blind people that did not account for a finding added later; they were worked out again and the data and database checks run again on the result. The advisory reds of three data checks were compared with run 31's branch and are the same there; those of `scan_debt`, `author_fidelity`, `skill_vocabulary_audit`, `retired_vocabulary` and the mining backlog were not compared. The run was still in the advisory tests of the tools, which this change does not touch, when this was opened; those are left to CI.

Nothing was changed by hand in the database. It is 76.0 MB (74.8 at the start; GitHub refuses 100).

New in the register: GAP-1313 (the words of a group link cannot be corrected), GAP-1315 (an agency's preference is called a rule in a stored note). Questions for the owner: none.

The full account is `sessions/session_2026-12-26-value-session-3.md`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01Ub36iNaHv8BqMhQQFr7vDq
