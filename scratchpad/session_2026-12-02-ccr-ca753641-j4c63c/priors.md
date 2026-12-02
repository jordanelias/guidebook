# Priors for the R1 pass, parameters 12 and 13, written 2026-12-02 19:53 UTC BEFORE any query below was run (R8, OD-125 step 3, OD-131)
Each is logged verbatim with db.py log-search after its result is in hand; the prior is fixed here first and committed first.
Parameter 12 = run between landings (TERM-091, no term_aliases row exists); parameter 13 = rise of one flight (TERM-095, alias 'Maximum rise' en UK only). Query terms are the searcher's, unverified in-language (R11).

## P1 Co-1, EN, web (a fresh execution; exec 208 was an attempted pass whose 18 results were never stored)
Query: wheelchair users lived experience long ramps tiring need rest landing disabled people's organisation consultation
Expect: qualitative studies and advocacy pages naming fatigue on long ramps; no stated landing interval or per-flight rise in a Co-1 source. Low confidence (0.2) of a figure, moderate (0.6) of a qualitative statement that long ramps need a rest.

## P2 T2 systematic review, EN, pubmed
Query: (wheelchair[tiab]) AND (ramp*[tiab]) AND (gradient[tiab] OR slope[tiab] OR incline[tiab]) AND (systematic review[pt] OR meta-analysis[pt])
Expect: 0 to 3 results; reviews of wheelchair propulsion or ramp safety. No review states a landing interval. If 0, I expect query-shape failure (a 4-way AND-chain, R14) rather than genuine absence; will re-split.

## P3 Co-2 professional-body guidance, EN, web
Query: occupational therapy practice guideline home modification ramp wheelchair gradient maximum length landing
Expect: OT guidance (AOTA, CAOT, RCOT or a national equivalent) giving a gradient ratio and citing a building code for landings; rarely its own landing interval. Medium (0.5) confidence of a gradient figure, low (0.2) of a landing figure.

## P4 T2 named-organisation standard, EN, web
Query: disability organisation accessible design guidance ramp maximum run between landings wheelchair users best practice
Expect: access-guide pages repeating a code value (ADA, BS 8300, AS 1428.1) for landing spacing, with the code as the underlying source; a few DPO-authored guides. Medium (0.5) of at least one landing figure, all derivative of codes already held.

## P2b T2 systematic review, EN, pubmed, split of P2 (written 19:54 UTC, after P2 returned 0 and before this query ran)
Query: (wheelchair[tiab]) AND (ramp[tiab] OR ramps[tiab]) AND (systematic review[pt] OR meta-analysis[pt])
Expect: 0 to 4 results, general wheelchair or accessibility reviews; if any, none states a landing interval or a per-flight rise. P2's zero is expected to be query-shape failure (the gradient or slope clause), so a non-zero here would confirm that diagnosis.
Note on P2: the prior's PubMed query carried a truncation wildcard (ramp*) that the PubMed tool refuses; P2 was run as ramp OR ramps with the other terms unchanged, and that is the text logged.
