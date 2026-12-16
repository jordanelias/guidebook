# Hand-off: research batch, parameter 8 (LRV contrast), English

Session `session_2026-12-16-research-lrv-contrast`. A supervised pilot under `workplan/2026-12-15-autonomous-research-design/DESIGN.md` §6.2 (C1 to C10). **Unit budget (C1): one unit, EN/AUS of TERM-011, with the three jurisdiction-less searches it needed.** Research, term observation and one reading; no determination, no lens mapping, no synthesis, no extraction. Hand fixes: none. Off-list searches: none.

## Outcome

**No new source was admitted.** Four searches were logged, 25 candidates staged, one held source (REF-00530) read in full, three terms observed. What matters:

1. **The unit's only attested English search form, "tonal contrast", is a poor key.** It collides with phonology and music: 7 of the 9 hits of the review-stratum search are about sound. The Australian paper the unit's gap concerns (REF-00530) never uses the word "tonal"; it says "luminance contrast" throughout. The form "luminance contrast" (form 158) is held but `unrecorded`, so it is not required and was not fired. Observation 181 of the same paper carries a NAMES-EXISTING adjudication (173) with no `add-alias` after it. The next vocabulary step is to attest it.
2. **An on-topic find in an unexpected place.** Chirico et al. 2021 (candidate 208, DOI 10.3390/ijerph18073422), a content analysis of 26 national dementia plans, lists in its open-access full text "providing good tonal contrast between flooring, skirtings, walls and doors" (PMC8036745, logged). Its abstract names no contrast. Staged PENDING-VERIFICATION; the full text was searched for the phrase, not read.
3. **GAP-418's retrieval half is closed; its reading half is recorded, not extracted.** The DSpace REST route returned the open-access postprint of REF-00530 (the bitstream URL returns a 1,062-byte app shell). Read line by line against all 21 parameters. The gap note records what the paper says about its metrics and figures; every paper quotation in it was checked verbatim by script. **The paper does not state the metric of its 65 percent.** The statement already in the gap that the Australian 30% "is equivalent to the UK 30-point LRV requirement" is Zali et al.'s (REF-00522) own description of this paper (Zali includes it as a study); this paper does not make it, so REF-00522 is not a second source for it. That bears on whether percentage and LRV-point figures may share a cell.

## Rows, by stage and table

| Stage | Table | Rows |
|---|---|---|
| research | `search_executions` | 4 (execs 346 to 349), all `backfill = 1` |
| research | `search_execution_forms` / `search_execution_artefacts` | 4 / 4 |
| research | `search_candidates` | 25: 11 PENDING-VERIFICATION rows covering 9 distinct works, 14 OUT-OF-SCOPE |
| research | `search_admissions` | 2 (REF-00522 linked from two searches) |
| research | `gaps` | GAP-418 note appended twice (migrations 1 and 2); GAP-433 new (a door-width figure in REF-00530 that nothing carries) |
| evidence | `source_scans` | 1 (scan 151, REF-00530, catalogue, text_scope full) |
| evidence | `observed_terms` | 3 (Michelson contrast, CIE Metric Lightness, tactile ground surface indicators) |
| judgment | `term_adjudications` | 3: two DEFERRED, one NAMES-EXISTING TERM-010 (via held form 141) |
| adversarial | `adversarial_passes` / `adversarial_findings` | pass 18 (reviewer read commit 777bf92), 19 findings, closed |

Three data migrations: the batch, compensating corrections, pass 18.

## What `backfill = 1` does and does not do (corrected)

The four search rows are flagged reconstructed because they were re-recorded after a review. In `unit_state` a reconstructed row neither counts nor is "tried", so **the unit's state label and strata do not move, and the same four queries would be offered again.** It does **not** keep them out of the other readers: the coverage views (`v_coverage_branch`, `v_coverage_jurisdiction`, `v_coverage_language`) count the four searches and credit REF-00522 as an admission under the co1 and sr_meta targets (REF-00522 is held as tier 3 `clinical`; a scoping review is not `sr_meta`). `db.py worklist --parameter 8` does **not** read as before: condition P (pending candidates) flips from true to false on all ten English units, because the three jurisdiction-less searches left 10 or 11 pending candidates on each. Also, `backfill = 1` takes the rows out of `search_log_completeness`'s plan-before-search rule; the plan was checked by hand against the ledger: for searches 1 and 2 the dry-run line precedes the fetch; for searches 3 and 4 the dry-run and fetch share one Bash call. The dry-run for search 1 carried `--gap-id GAP-418`; the row does not (noted on exec 346).

## Gates and checks

- `research_batch_dod.py`: COMPLIANT, but `EXAMINED: 0` on R2, R5, R10b, R11, R11-harvest, R16, R16-adjudicate, R16-scan and R17, because REF-00530 was admitted by an earlier session; no predicate reads the scan, observations, adjudications or gap note. R7 reports no `harm_finding = 1` row at the search level.
- `adversarial_pass_audit` (RC4): PASS, one closed pass. `search_log_completeness`: NOTHING-IN-SCOPE (its reader looks for WebSearch lines; these were Python fetches in Bash), plus one REPORTED line: a bare `curl` to www.hrpub.org by a reviewer, not in the retrieval log. `refusal_register`: 10 refusals, all this session's own corrected retries (an empty `--found-under-slug`, two non-ASCII titles, a dry-run without a deferred reason); all disposed `retried`.
- CUE checks run: `alias_provenance_audit`, `derived_not_curated_audit`, `provenance_artefact_audit`, `research_contract_baseline_ratchet`, `research_dod_selftest` pass (blocking); `dbcore_selftest`, `emit_batch_sql_selftest`, `provenance_attribution_audit`, `search_log_completeness`, `test_search_log_completeness`, `test_saturation` pass. **Red:** `author_fidelity`, `research_dod`, `research_protocol_audit` and `test_scan_contract` are red on `origin/main` too. **`test_run_pipeline_refusals` is red because of this batch** (V05 and D02; parent: all 631 cases pass): its `_live_abstract()` fixture picks REF-00530 for its abstract-only scan, and scan 151 gave it a full reading. The fixture fix is tooling and belongs in its own PR (rule 10). The registry entry `research_dod_session` was run by hand without its `@SESSION@` placeholder resolved and read red for that reason; against the real session the rules read COMPLIANT.
- `scripts/preflight.sh` and `migration_reproducibility` (counts and `--deep`) pass.

## Adversarial passes: three, and what is and is not recorded

An independent reviewer (`antagonist`) attacked the first recording and found real defects (a scan row claiming a reading the ledger did not support, a gap note misreading the paper, candidate reasons untrue of their payloads, an invented formula in a rationale). Nothing had reached the canonical database; the batch was rebuilt from a fresh copy. A second fresh reviewer attacked the rebuild and found more (candidate 208 set aside though its full text uses the phrase, a false adjudication rationale, a mis-described OpenAlex payload, abstracts read as excerpts, unsupported claims about indexes and websites, tier guesses on the wrong rung, uneven harm flags). A third rebuild repaired those and is what was applied. **A third reviewer read the committed result (commit 777bf92); that pass is recorded as pass 18.** The first two read uncommitted states, so they have no commit to name; they exist as transcripts under `transcripts/harness_72731884/subagents/` only. The third reviewer's confirmed findings: 4 repaired by the compensating migration (GAP-418 note, two search notes, GAP-433); 6 accepted and disposed `PROVISIONAL-DISPUTED` with reasons because a data row cannot repair them (above); 1 `WITHHELD-FOR-OWNER`, below.

## Not repaired, or not repairable here

- **Open for the owner or an Opus-class instance:** this session's model is Sonnet-class and it wrote three term adjudications. Two are DEFERRED; **adjudication 204 (NAMES-EXISTING, `tactile ground surface indicators` to TERM-010) is a judgment** that should be re-read at the Opus floor before it stands. Whether term adjudications are within the floor of `CLAUDE.md` §6 (which names synthesis text and determinations) is not ruled that I found.
- **Candidate harm flags are uneven** (198 and 199 unflagged; 195 and 196 flagged on comparable abstract statements) and **candidate 200** (a transit guidebook about printed material) stays PENDING-VERIFICATION while 193 is OUT-OF-SCOPE on a similar ground: no sanctioned verb amends a harm flag, and a disposition change needs a reading.
- **Wording slips in rows that cannot be amended:** adjudication 202 says the paper "expresses its graphs in" both metrics (Figure 6 is Michelson only); adjudication 204 says the paper "names the concept ... where it cites ISO 23599" (the phrase is only in the title of its reference 21); candidate 208's note quotes two table cells as one run, and its `surfaced_in` names the result list, not the XML that holds the phrase.
- **Extraction debt.** About ten figures the paper states for parameter 8 are in the gap note only; extractions 380 and 391 are abstract-only `preliminary` rows (379 was retired). The scan ledger reads REF-00530 as EXTRACTED over them. Stage 4 is outside this pilot.
- **Mining leads** (the paper's references 10, 14, 23, 24, 25, 28) are in gap prose only, no locator row.
- **Figures 1 to 7 were not examined**; the text extraction holds only their captions.
- **Stale state on REF-00530:** `processing_blocked_reason` still `paywalled`, `citation_mining_status` `pending`, scan 110's note says the text was not obtained. A full reading outranks the block by the writers' own rule; nothing amended.
- **Pre-existing, seen, untouched:** REF-00522 is held as 2025 where the index says 2026; the `source_locators` row for REF-00530 carries a Chinese book's authors and title beside Manandhar's DOI; the postprint's page 2 prints a different citation (Work 70(4):1219-1227, 2021) from the stored 73(4):1265-1278, 2022 (that it is the companion paper's is UNVERIFIED).
- **Two non-English titles** (a Hungarian dissertation, a Ukrainian proceedings volume) have no `translations` row; both are marked [UNVERIFIED-TRANSLATION].
- **`/session-open`**: the research session folder and `scratchpad/CURRENT` were made by hand, following that skill's steps, before the first command of the batch; the skill was invoked only for the earlier tooling session. C7: no research PR was open when the batch began (read from the GitHub API).
- **The reviewers' own live queries and fetches are not in the retrieval log**; this batch rests on none of them except the PMC8036745 finding, which was then fetched and logged here.

## Coverage reads (batch-done), against the database after the batch

(1) Lens by parameter, 21 active parameters: identity 23 codes, 6 with a live figure, 17 with none; needs 17 codes, 4 with, 13 none; ICF 136 codes, 7 with, 129 none. (2) Of 316 value-supplying figures with a live link, 157 carry identity links only and 30 are filed only to ALL or a parent code. (3) Group words with no parameter in this batch's sources: REF-00530 #210 "Michelson contrast" and #211 "CIE Metric Lightness", both DEFERRED. This batch added no figure and so changes none of (1) and (2).

## Next

1. Vocabulary: attest "luminance contrast"; decide the Michelson, delta L* and LRV question at the judgment stage; then run the unit's strata with the attested forms.
2. Read the PENDING-VERIFICATION candidates, Chirico et al. first.
3. Stage 4 for REF-00530. Tooling PR for the `test_run_pipeline_refusals` fixture and, if wanted, coverage views that honour `backfill`.
