# Four works of disability organisations at tier 2 (OD-176)

A research-data session: rows only. No code, schema or check was changed, and nothing was searched for or admitted.

**The ruling.** OD-176 asked whether letters, policy statements and methods of disability organisations, still graded grey, follow the institutes of OD-175 to tier 2. The owner answered in this session (2026-12-24):

> "Move all four to tier 2"

The ledger is not edited here: the session that keeps it has the words to enter.

## What changed

Four sources go from grey, tier 3, to `standard_eb`, scope `national`. The tier is computed from that pair and is 2. It is the type used for the work of disability and professional organisations.

| Source | What it is |
|---|---|
| REF-01022 | Letter answering a government consultation, by Ieder(in), Netherlands (2023) |
| REF-01025 | Letter answering a government consultation, by FUB, Sweden (2007) |
| REF-01029 | Method for assessing accessibility in public space, by CERMI Comunidad de Madrid, Spain (2018) |
| REF-01052 | Policy statement on cafés, pubs and restaurants, by the RNID as Action on Hearing Loss, United Kingdom (2018) |

The type's name reads as "standard", which none of them is; each source's notes say what it is, quote the ruling, and keep the words of the grey reason that the change clears, including why none is claimed as co-produced (Co-1).

## Effect

**Nothing stored or shown changes.** No determination is live (`SELECT count(*) FROM specifications WHERE retired_at IS NULL`), and none was computed.

**One future answer would, and it needs work first.** The engine was run on throwaway copies for each single lens code under which one of the four holds a figure (`scratchpad/session_2026-12-24-od-176-organisations/work/engine_od176.tsv`). There
is one such cell: ramp slope for wheelchair users (MOB). Before, the engine answered at most 6 percent, half circle. Now the Swedish letter's 1:20 and the Madrid method's 8 percent outrank that figure, and it would show **a full circle
and no value**: the unit cells of both hold explanations beside the unit, and the engine cannot read them. By its own note the Madrid figure also repeats a Spanish order since repealed. This is filed as a P1 gap (`db.py gaps`,
parameter 3, MOB) and must be settled before that cell is determined. The figures were not touched.

## A correction to the record of the session before

`sessions/session_2026-12-24-od-172-regrade.md` called parameter 49 the gap between platform and vehicle. It is the height of a kerb or raised edge. The sentence is corrected; no row was wrong.
