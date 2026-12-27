A value session (OD-186): held evidence taken through to answers for the owner to look at. Rows and records only: no code, schema or check changed, no source searched for or admitted.

## What a reader now gets

| Measure | For whom | Answer | Before |
|---|---|---|---|
| Free height above a way | blind and low-vision people | at least 2.5 m ● | none |
| Free height above a way | tall people | at least 2.30 m ○ | none |
| Length of a ramp between level places | wheelchair users, people who walk with difficulty | at most 6 m ○, for ramps of at most 6 percent | none |
| Length of a landing on a ramp | wheelchair users | at least 1500 mm ● | none |
| Depth of a stair tread | people who walk with difficulty, blind people | 300 to 450 mm ● | none |
| Height of a step | people who walk with difficulty | 150 to 180 mm ● | none |
| Height of a step | blind people | 125 to 180 mm ● | none |
| Ramp slope | wheelchair users, people who walk with difficulty | at most 5 percent ● | the same |

**One judgment that two figures are the same case:** the German 6 m between level places on a ramp, for the 10 m of a Belgian guide. The German rule covers every ramp up to 6 percent, so the Belgian 5 percent too. No finding held says a shorter stretch is worse. The large figure cannot show the 6 percent limit; the text beside it opens with it.

**A recorded fault mended:** a Norwegian test of wheelchairs and rollators was recorded as held outdoors. It was held indoors, on a ramp of 12 m, and its longer distances are sums of climbs. 26 rows changed.

## See the pages from main

```
python3 scratchpad/session_2026-12-27-value-session-4/work/render_page.py 11 /tmp/headroom.html
```

`11` headroom, `12` ramp length between level places, `35` landing length, `70` tread depth, `71` step height, `3` ramp slope, `66` slope of a path.

## Checks

- Every changed row and every question was read by an instance that had not written it. Three rows it found right stay preliminary, because their sources have no full reading recorded for the measure (116, 11513, 11514); no answer rests on them.
- One critic (adversarial pass 66, the same model as the author's) sustained fourteen findings; twelve led to repairs, two are rejected with reasons. It had answers for tall people at 2.5 m and for people with dizziness on stairs taken back. It also read run 36's two repair migrations; what it did not read there is listed in the record. No critic has read this session's repairs.
- This session searched nothing, so the batch gate is red on R1, R9a and R9b and on no other rule (OD-84).
- The full pre-push gate passes: every blocking check is green. Nine non-blocking checks are red. The five that read the data (scan debt, verified figures without a full reading, group links of code figures, translation pointers and their test) were compared with main and show the same failures there; author fidelity, the mining backlog and the two on vocabulary were not compared.

Nothing was changed by hand in the database. It is 88.4 MB (87.2 at the start; GitHub refuses a file over 100 MiB).

Questions for the owner: none. The full account is `sessions/session_2026-12-27-value-session-4.md`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01Ub36iN9qkVmu8tQh4t1mvh
