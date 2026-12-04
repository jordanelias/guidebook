# Owed-items adjudication, parameters 12 and 13 (2026-12-04)

Source: the report of the Opus-class read-only agent a6ee237752c15860b ("Send to Opus to resolve owed"), condensed. The agent's words are model output; every action below was taken by the orchestrator and is on the record named. For the owner's vetting.

| # | Item | Ruling | Done here | Where |
|---|---|---|---|---|
| 1 | Parameter 12 `direction_rationale` | Correct it; `lower_is_better` not contradicted (REF-00992 l.2152-2154 and para 1.26(b) l.2177-2179; REF-00995 Art. 19 commentary, string verified byte-exact). Old text claimed NOT contested from fragment reads, copied REF-00995's figures and Table 1's pairing, carried REF-00996 lineage | Targeted scan 55 (REF-00995, parameter 12), hand fix H17 | GAP-389 note (old and new verbatim), migration `data_20261204170838` |
| 2 | Independence | JP 990/991: restatements under one Act, count once. UK Table 1 / IE Table 2: copy of a shared drafting, lineage inferred (medium confidence). JP/KR/CN 75 cm: coincidence; CN row restates GB 55019-2021 s.2.3.1(2), not held. FI/UK 500 mm: coincidence. Correction: `echo_of` has no reader, so no retire-and-re-add | GAP-070 note only | GAP-070, GAP-393 |
| 3 | REF-01032 refile (rows 237/238) | HOLD: `add-extraction --relation` is required and `none` is false for every item of 2.5.1 and 2.5.2; any real edge presupposes GAP-119. Four rows specified for when it is answered | Specified on GAP-119; nothing written | GAP-119 |
| 4 | `condition_on` edges, rows 229-233 | Owner's. Recommendation: each rise row conditioned on the gradient of the same table row (232 to 125, 233 to 26, 229 to 81, 230 to 126, 231 to 127); row 228 stays absolute | Recommendation on GAP-119; not applied | GAP-119 |
| 5 | Bbl 4.30 primary | Located and fetched (BWBR0041297, toestand 2026-07-01). Art. 4.30: "een hoogte van niet meer dan 1 m" is a limit on one hellingbaan, not a band edge; row 253 restates it correctly | REF-01043 added, scan 54, extraction 254, translation 231, search 227 (backfilled), observation 110 adjudicated to TERM-089; derived extract of the article logged | GAP-070 |
| 6 | REF-00997 | Re-fetch via the batch-13 Wayback form attempted | curl exit 35, empty body (manifest line e3b0c44298fc1c14, ref_id REF-00997); no other copy found; held by the tooling gap (GAP-383, GAP-044, GAP-371) | GAP-070 |
| 7a | Row 111 prose in `claimed_unit` | Reformat | Value 12%, then unit % (H16 order); the prose figures stay in the claim text, the old cell in the row's notes | extraction 111 |
| 7a | Translations 212, 213, 216-231 unreviewed | Needs a reviewer other than the translator | NOT done; listed on GAP-393 | GAP-393 |
| 7a | GAP-392 catalogue reading of REF-01037 to REF-01043 | Executable | NOT done (R16-scan waiver stands) | GAP-392 |
| 7b | Owner's: GAP-119 edge shape; GAP-391 sloped routes; GAP-390 ISO 21542 / EN 17210; D18/E7 approval not in `references/project-standards.md`; REF-00995 contested reading (row 252) | | Left | |
| 7c | Tooling PR (rule 10): verb for `direction_rationale` and parameter 12's NULL `direction_ref_id`; scans' `pages_read` over fragments; parameter 13 search row; GAP-368; untagged manifest lines; `echo_of` (delete or use); a verb for `contested` | | Left | GAP-389, GAP-393 |

Not verified by me: the agent's claim that the Wayback CDX is blocked by egress policy, and that `equipmentprogram.sa.gov.au` returns 403 (taken from its report). Its UK/IE lineage is inference, as it says.
