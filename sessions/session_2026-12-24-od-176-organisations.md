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
| REF-01052 | Policy statement on cafés, pubs and restaurants, by Action on Hearing Loss, the trading name of The Royal National Institute for Deaf People, United Kingdom (2018) |

The type's name reads as "standard", which none of them is. Each source's notes say what it is, quote the ruling, keep the words of the cleared grey reason, and say why it is not claimed as co-produced (Co-1).

**Two sources of OD-175 had their notes completed.** The notes of REF-00468 and REF-01060 had dropped what their grey reasons said: that REF-00468 is a measurement study, that REF-01060 is the French edition of an English report.

**An earlier ruling on REF-00468.** On 2026-11-06 the owner had ruled on government reports ("if government report is academically sound then it can be t3 I think"), and the ledger recorded REF-00468, REF-01005 and REF-01008 as staying grey,
tier 3. The OD-175 answer supersedes that for REF-00468. The session before did not say so, and the owner was told only afterwards. The source's notes and GAP-075 now do. REF-01005 and REF-01008 are not from disability institutes and stay as they were.

## Effect

**Nothing stored or shown changes.** No determination is live (`SELECT count(*) FROM specifications WHERE retired_at IS NULL`), and none was computed.

**No future answer changes its state, marker or value.** The engine was run on throwaway copies for each single lens code under which one of the four holds a figure (`scratchpad/session_2026-12-24-od-176-organisations/work/engine_od176.tsv`). There is one such cell,
ramp slope for wheelchair users (MOB): at most 5 percent, full circle, before and after. One figure stood behind it before, three do now.

Two of the three tier 2 figures that now stand behind that answer cannot be read by the engine: the Swedish letter's 1:20 and the Madrid method's 8 percent, because of how value and unit are stored. With both made readable on a copy, the answer
is still 5 percent. GAP-821 says how, and what to weigh first: the Swedish figure is a request, not a measurement, and the Madrid figure repeats a Spanish order since repealed.

## The rows were written twice

They were first written on the main branch as it stood before research run 5, and the critic read that version. Run 5 was merged first, so the two provisional migrations were dropped, never having reached the main branch, and the rows were written again on
the new one, with the critic's repairs. On the old main the same cell went from 6 percent to a full circle with no value; the source run 5 brought in (REF-01147, 5 percent) removed that. The critic's first report describes the old state and calls the
gap GAP-802.

## The independent critic

One critic (adversarial pass 28) read the work twice: the first writing, and then the rows as they now stand. The pass is recorded from the second reading. It confirmed the four rows, the notes, the engine's answer and every statement of GAP-821 it
tried, and that nothing else moved. The faults of the first reading are repaired above. Six points stood at the second, none against a grade, and all are accepted: extractions 447 and 448 still say their source is "filed T3 grey", which
no verb can change (GAP-825); the reason logged for completing REF-01060's note speaks of an earlier ruling that only REF-00468 had; the ledger, which another session writes, did not yet show that OD-175 replaces the 2026-11-06
ruling for REF-00468; and three smaller ones, in the pass's own rows.

## A correction to the record of the session before

`sessions/session_2026-12-24-od-172-regrade.md` misdescribed two parameters: 36 is the height of edge protection, and 49 the height of a kerb or raised edge, not the gap between platform and vehicle. Both descriptions are corrected; no row was wrong.

## Checks

A batch that searches and admits nothing fails rules R1, R9a and R9b of the research gate by construction (OD-84). `sessions/LATEST-RESEARCH` is not moved.
