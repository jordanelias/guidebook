# Hand-off: research batch, parameter 8 (LRV contrast), English

Session `session_2026-12-16-research-lrv-contrast`. A supervised pilot run under `workplan/2026-12-15-autonomous-research-design/DESIGN.md` §6.2 (C1 to C10): one parameter, research, term observation and one reading; no determination, no lens mapping, no synthesis, no extraction.

## Outcome

**No new source was admitted.** The batch logged four searches, staged 25 candidates, read one held source in full, and recorded three observed terms. It moved no research unit's state, by design of the repair described below. What it found that matters:

1. **The unit's only attested English search form, "tonal contrast", is a poor key.** It collides with phonology and music (7 of the 9 hits of the review-stratum search are about sound), and the Australian paper the unit's gap concerns (REF-00530) never uses the word "tonal"; it uses "luminance contrast" throughout. The form "luminance contrast" (form 158) is held but `unrecorded`, so it is not required and was not fired. The next useful vocabulary step is to attest it from an observation (observation 181 already carries a NAMES-EXISTING adjudication, 173; no `add-alias` followed).
2. **One on-topic find outside the expected places:** Chirico et al. 2021 (candidate 208, DOI 10.3390/ijerph18073422), a content analysis of 26 national dementia plans, lists under environmental design "providing good tonal contrast between flooring, skirtings, walls and doors" in its open-access full text (PMC8036745, logged). Staged PENDING-VERIFICATION; the full text was searched for the phrase, not read.
3. **GAP-418's retrieval half is closed and its reading half is partly closed.** The DSpace REST route returned the open-access postprint of REF-00530 (the bitstream URL returns a 1,062-byte app shell). It was read line by line against all 21 parameters. The gap note now records what the paper says about its metrics and figures, 18 quotations checked verbatim by script. **The paper does not state the metric of its 65 percent**, and the "Australian 30% is equivalent to the UK 30-point LRV" statement recorded in the gap is Zali et al.'s (REF-00522) own description of this paper; this paper does not make it. That bears on whether the project's LRV-point and percentage figures may be placed in one cell.

## Rows, by stage and table

| Stage | Table | Rows |
|---|---|---|
| research | `search_executions` | 4 (execs 346 to 349), all flagged `backfill = 1` |
| research | `search_execution_forms` | 4 (form 2404 each) |
| research | `search_execution_artefacts` | 4 |
| research | `search_candidates` | 25 (11 PENDING-VERIFICATION rows covering 9 distinct works, 14 OUT-OF-SCOPE) |
| research | `search_admissions` | 2 (REF-00522 linked from two searches) |
| research | `gaps` | 1 UPDATE: note appended to GAP-418 |
| evidence | `source_scans` | 1 (scan 151, REF-00530, catalogue, text_scope full) |
| evidence | `observed_terms` | 3 (Michelson contrast, CIE Metric Lightness, tactile ground surface indicators) |
| judgment | `term_adjudications` | 3 (two DEFERRED, one NAMES-EXISTING TERM-010 via held form 141) |

## Units

Unit EN/AUS (TERM-011) ran four of R1's strata (co1, sr_meta, standard_eb, co2) on one form. **None of it counts toward the unit's state**, because all four search rows are flagged `backfill = 1`: the rows were re-recorded after a review (below), and a reconstructed row does not count (`unit_state`). Nine other English units were credited by the three jurisdiction-less searches in the first recording; that crediting is gone. `db.py worklist --parameter 8` therefore reads as before. `GAP-418` stays unaddressed on every unit.

## What went wrong in this session, and what was repaired

An independent adversarial pass (the `antagonist` agent) attacked the first recording and found real defects: a scan row claiming a full reading that the ledger showed was done through filtered excerpts; a gap note that misread the paper on the metric question; candidate dispositions and reasons untrue of their payloads; an invented formula in an adjudication rationale. Nothing had reached the canonical database. The batch was rebuilt from a fresh copy, the paper was read in full, and a second fresh pass attacked the rebuild; it found one more disposition error (candidate 208, above), a false adjudication rationale (the phrase was a held form of TERM-010), a mis-described OpenAlex payload, truncated abstract reads, unsupported claims about indexes, tier guesses on the wrong rung, and uneven harm flags. All of those were repaired in a third rebuild, which is what was applied. Superseded scratch copies are `guidebook.v1-superseded.db` and `guidebook.v2-superseded.db` (not committed). The rebuilt search rows carry `backfill = 1` and say so in their notes.

## Not repaired, and why it matters for reading this batch

- **Both gates examined almost nothing about this batch.** `research_batch_dod.py` prints COMPLIANT with `EXAMINED: 0` on R2, R5, R10b, R11, R11-harvest, R16, R16-adjudicate, R16-scan and R17, because REF-00530 was admitted by an earlier session. `search_log_completeness.py` prints NOTHING-IN-SCOPE (its reader looks for WebSearch lines; these were Python fetches inside Bash). The only check of the plan-before-search rule is the ledger by hand: for searches 1 and 2 the dry-run line precedes the fetch line; for searches 3 and 4 the dry-run and the fetch ran in one Bash call, so only the order inside that command shows it.
- **Extraction debt.** About ten figures the paper states for parameter 8 sit only in the GAP-418 note; extractions 380 and 391 are still abstract-only `preliminary` rows. The scan ledger will read REF-00530 as EXTRACTED over them. Stage 4 is outside a pilot batch.
- **Three mining leads** (the paper's references 10, 14 and 25) are in the gap note only, with no locator row.
- **Figures 1 to 7 of the PDF were not examined**; the text extraction holds only their captions.
- **Stale state on REF-00530:** `processing_blocked_reason` still reads `paywalled`, `citation_mining_status` `pending`, and scan 110's note says the full text was not obtained. By the source-writer rules a full reading outranks the block; nothing was amended.
- **Pre-existing discrepancies seen, not touched:** REF-00522 is held as 2025 where the index dates it 2026; the `source_locators` row for REF-00530 carries a Chinese book's authors and title beside Manandhar's DOI; the postprint's own page 2 gives a different citation (Work 70(4):1219-1227, 2021) from the stored 73(4):1265-1278, 2022.
- **Two titles are not in English** (a Hungarian dissertation, a Ukrainian proceedings volume) and no `translations` row records an English rendering; both are marked [UNVERIFIED-TRANSLATION] in their candidate rows.
- **Reviewers' own queries are not in the retrieval log.** The reviewers ran a few unlogged live queries to test claims; this batch rests on none of them except the PMC8036745 finding, which was then fetched and logged here.
- **No session record or attestation** was written; nothing here touches `sessions/`, `decisions/` or `references/connection-reasoning/`.
- Hand fixes: none.

## Next

1. Vocabulary: attest "luminance contrast" (and decide the Michelson/ΔL*/LRV question) at the judgment stage, then rerun the unit's strata with the attested forms.
2. Read the PENDING-VERIFICATION candidates, Chirico et al. first.
3. Stage 4 for REF-00530.
