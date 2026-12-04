# Adjudication of the parameter 13 owed candidates and contested readings (OD-126), for the owner's later vetting

Requested 2026-12-04: "Opus to adjudicate the parameter 13 owed candidates". Adjudicator: an Opus-class subagent, read-only (no database or repository write). Its quoted evidence is re-checked by the writers (`add-extraction` refuses a claim text absent from a persisted artefact); the orchestrator (a Sonnet-class model) records the outcomes below and does not re-judge them.
Question put: does the source state a limit on the rise of ONE flight between landings (TERM-095), as against a total rise (TERM-090), a trigger for another requirement, or a run (parameter 12)?

| Source | Outcome | Reading |
|---|---|---|
| REF-00990 (JP) | EXTRACT-13, two rows | A landing within every 75 cm of height; the total height only triggers it. Same national regime as REF-00991. |
| REF-00991 (JP) | EXTRACT-13, two rows | Same sentence under the voluntary (誘導) standard; not independent of REF-00990. |
| REF-01017 (FI) | EXTRACT-13 | Limit on the height of a continuous ramp, after which a landing follows; the total is a separate figure. The same figure sits as prose in an earlier row's `claimed_unit` (second home, rule 5). |
| REF-01031 (KR) | EXTRACT-13 | A rest landing within every 0.75 m of height. REF-01019 stays excluded as its mirror. |
| REF-00995 (BE) | EXTRACT-13, contested | The decree's own explanatory report says "per" 50 cm of level difference, and the 10 m in the same disjunct is already filed as a per-flight run. TERM-095's scope note calls it a total; the adjudicator disagrees. |
| REF-01021 (NL) | EXTRACT-13, contested | More than the stated height needs two ramps with an intermediate floor, so one ramp is one flight. T5 restatement of Bbl 4.30, which is not held. |
| REF-01032 (PT) | HELD on GAP-119 | Reads as per-flight (a flight beyond its stated projection must be split by landings; the rise equals the run times the gradient). Same shape as REF-00992 Table 1, so it waits on the ruling that holds Table 1. |
| REF-01020 (NL) | SCAN-NONE | The amending instrument inserts gradient bands only; band edges are not limits. Contested reading: indeterminable. |
| REF-00139, 01013, 01016, 01027, 01028, 01030, 00998, 00997 | SCAN-NONE | Runs, handrail triggers, total rises or no figure. REF-00997 and REF-00998 were read on copies whose manifest lines carry no ref_id. |

Conflicts the adjudicator found in earlier work, for the owner:
1. Extractions 237 and 238 (REF-01032) were retired as "the ramp's level difference"; clause 2.5.5 contradicts that reason.
2. TERM-095's scope note reads REF-00995 Art. 19 as a total; the decree's report says otherwise.
3. OD-126 holds REF-00992 Table 1's rows off while GAP-119 is open, yet extractions 232 and 233 are live, as are the Irish rows of the same shape. The hold is not applied consistently.
4. GAP-070 listed REF-00997 and REF-00998 as candidates, but the registry cannot find their only readable payloads (manifest lines with a null ref_id).
5. The JP 75 cm, KR 0.75 m and CN 750 mm figures are equal; common lineage is not asserted, only flagged.
6. Two earlier rows carry rise figures inside `claimed_unit` prose (REF-01017 row 80; the PT rows 109 and 110): a second home if a parameter 13 row is filed.
