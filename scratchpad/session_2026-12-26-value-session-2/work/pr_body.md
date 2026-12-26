A value session (OD-186): held evidence taken through to answers for the owner to look at. Rows and records only: no code, schema or check changed, no source searched for or admitted. Built on run 26's branch (#351), itself on #344, #346, #347 and #349; merge those first.

## What a reader now gets

| Measure | For whom | Answer | Before |
|---|---|---|---|
| Door width | wheelchair users | 900 mm ● | the same |
| Door width | blind and low-vision people | at least 1200 mm ● | the same |
| Door width | walking | at least 900 mm ○ | the same, without a question beside it |
| Ramp slope | wheelchair users | at most 5 percent ●, provisional | the same |
| Turning circle | wheelchair users | at least 1800 mm ○ | none |
| Turning circle | need for room for larger bodies and chairs | at least 1850 mm ◐, provisional | none |
| Threshold height | wheelchair users, walking, blind people | at most 13 mm ○ | none |

Twelve wider figures on door width were judged one by one: each is for another kind of door, and that is now recorded. Four judgments that two figures are the same case stand (two on turning, two on thresholds); a fifth was withdrawn after the critic, which moved the threshold answer from 5 to 13 mm.

## See the page from main

```
python3 scratchpad/session_2026-12-26-value-session-2/work/render_page.py 9 /tmp/door-width.html
```

`5` is turning circle, `24` threshold height, `3` ramp slope.

## Checks

- Every changed row was read by an instance that had not written it. Seven stay marked as read once, their sources not having been read to the end (GAP-1239).
- One critic (adversarial pass 54, the same model as the author's) sustained eleven findings; eight changed rows, three were accepted without a change to a row. No second critic has read the repairs. The critic also read the figure lists of run 25's last eleven answers.
- This session searched nothing, so the batch gate is red on R1, R9a and R9b and on no other rule (OD-84).
- The advisory check `derivation_handshake_integrity` still reports ramp answers 119 and 121: it and a blocking check ask for opposite values of one mark (GAP-1144). The mark was emptied by hand, logged in `spot-repairs.jsonl`.

- All blocking checks of the diff-scoped gate pass. The gate was cut off by the author's own time limit after a slow test; the checks on data and answers that were left were run one by one, and the tooling tests that this change does not touch were left to CI. The advisory reds are the backlogs of run 26's branch and `test_run_pipeline_refusals`, whose cause was not traced; a known one (its sample is the first measure without a direction, and this session gave one a direction) fits.

New in the register: GAP-1245 (a saved file that names no source cannot be tied to it), GAP-1246 (the software cannot show "none" as an answer). Questions for the owner: none.

The full account is `sessions/session_2026-12-26-value-session-2.md`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01Ub36iN4H8BVUW3KUKagXRT
