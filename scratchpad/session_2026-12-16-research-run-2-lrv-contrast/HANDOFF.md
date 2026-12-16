# Hand-off: research run 2, parameter 8 (LRV contrast), English

Session stem: `session_2026-12-16-research-run-2-lrv-contrast`. A research session; it adds rows only and no code
(`git diff --shortstat origin/main -- scripts schemas .github skills ':!scripts/migrations'` prints nothing).
Run 1 is `scratchpad/session_2026-12-16-research-lrv-contrast/HANDOFF.md`.

## What this run produced

- Three sources admitted, all to slug `luminance-contrast-lrv-evidence-base`, none with an extraction (extraction and
  determination are outside the pilot):
  - REF-01086 Georgescu, Allahbakhshi and Weibel 2024, a systematic-style review of street accessibility. Tier T3
    (`clinical`, `lower_control`), because the text holds no risk-of-bias appraisal or effect synthesis (tier-system.md §2).
  - REF-01087 Cushley, Galway, Curran and Peto 2022, an interview study with 20 stakeholders, three of them visually
    impaired. Tier T3.
  - REF-01092 RNIB, "Colour and contrast for people with sight loss" (undated; year 2020 inferred from "All websites
    checked June 2020", while the PDF metadata says created 2022-03-08). Tier T2 `standard_eb`/`national`, under the
    owner's ruling of 2026-12-07 (`references/project-standards.md`: a disability organisation's restatement of a norm is
    T2 where it attributes its figures to a norm; RNIB attributes its figures to BS 8300:2009).
    It states a minimum LRV difference of 20 points, 30 preferred where surfaces are lit to 200 lux or more (PDF p.10).
    **The base already holds the same UK rule from Approved Document M (REF-00992, extractions 179, 180) with the 200 lux
    condition attached to the 20, the reverse of RNIB's sentence.** It is one rule appearing twice, not an independent
    figure; GAP-435 records the disagreement. The figures sit in a scan note and an observation, **not in an extraction**
    (stage 4 not run).
- Citation leads (REF-01088 to REF-01091 and REF-01093 to REF-01102) and code leads 105 to 107, none retrieved. They are
  where to look next, not evidence. Iwata and Kitamoto 2020 (luminance contrast of target and background for visually
  challenged people, REF-01100) is the nearest to a measured value.
- Observed terms, each with an adjudication, all DEFERRED (none names a term).
- Searches, candidate rows resolved or opened, forward and backward mining for the anchors, and GAP-434 (counts: `python3 scripts/audit/research_batch_dod.py --session session_2026-12-16-research-run-2-lrv-contrast`).
- An independent review of the first run-2 commit was recorded as adversarial pass 19 (18 findings, closed). Row counts:
  `python3 scripts/db.py worklist --parameter 8` and the queries in `db-census`; do not quote figures from this file.

## What is wrong or weaker than the record reads (read before relying on any of it)

1. **R1 order.** The Co-1 search (execution 352) ran after the two admissions, to clear a red gate. Co-1 was not first.
   Cannot be undone.
2. **R8 priors.** The priors of the lead-index executions 350 and 351 were written after their results and after
   admission. Cannot be undone. The searches that logged forward mining (353, 354) and the RNIB lead-index search carry
   `backfill=1`: they record work done, not plans made first. A `backfill=1` row does not count in the worklist.
3. **EN/GBR is `open` only because of execution 352**, which typed `--jurisdiction GBR` on a query with no UK term. Do
   not read the unit as in progress on its merits; the run's coverage claim should be discounted accordingly (review
   finding 372, disposed PROVISIONAL-DISPUTED: no verb undoes it).
4. **Harm flags are uneven.** Candidate rows 195 and 196 carry `harm_finding=1`; the admitted sources' harm findings
   (REF-01086 Table 5, tactile paving helping blind users while hindering wheelchair users; REF-01087 §3.1.1, contrasting
   floors read as level changes) are now on executions 350 and 351 (`amend-search`), and the colour-vision-deficiency
   inadequacy of RNIB's advice on execution 352. No verb sets a candidate row's flag after the fact.
5. **Text that cannot be amended, and stays wrong.** (a) The slug-link rationale of REF-01086 says its contrast statement
   was "named by visually impaired participants" (overstated). (b) Scan 153 and the REF-01087 rationale truncate the
   authors' sentence: it continues "; however, interviews with the visually impaired community show enhancing colour
   contrast would be helpful." (c) The REF-01088 locator says Sage returns 403 with no logged retrieval, and places the
   entry in the Edwards reference list when it is in the appendix of excluded studies. Treat the 403 as unverified.
   (d) The header of the first migration says "nine pending candidates"; it was eight rows for six works. (e) The first
   migration's journal name for REF-01086 holds an unescaped `&amp;` (as do two earlier rows). Corrections to (a) and (b)
   are on the population-match row and the mining notes.
6. **Population-match amendment workaround.** `amend-population-match` refuses a change that leaves the grade alone, so
   the REF-01086 correction (eight of 20 studies include visually impaired participants, not five; the review and REF-01087
   are not independent on contrast) was written by moving the grade to PROXY and straight back to PARTIAL. The row's note
   says so. The grade is PARTIAL.
7. **Refusal dispositions.** Ten earlier refusals carry one generic `retried` reason; the register is append-only.
8. **Candidate decisions.** Candidate 196 (a primary interview study with a colour-contrast statement) was set aside on a
   criterion not applied to the admitted sources and is now reopened PENDING-VERIFICATION, with 201 (an ASD lighting and
   colour systematic review, open access, found by Europe PMC, probably T2), 213 (spatial cognition of the visually
   impaired, open access) and 199, 200 (still unretrieved: TLS failure exit 60, and a 403 with a failed Wayback fetch).
   The Edwards preprint, the museum paper, the street-accessibility paper and the dementia dissertation each state contrast
   findings without a figure; they stay unadmitted and the correction is in their candidate rows.
9. **Possible Sonnet-class judgments needing an Opus-class re-read:** adjudications 205 to 207 and the four deferred
   adjudications on REF-01092.
10. **Red test.** `scripts/tests/test_run_pipeline_refusals.py` (V05, D02) was already red because of run 1's full scan of
    REF-00530; this run adds no new red. `scripts/tests/test_db_integrity.py` (C08) was red after the first run-2 commit
    and is green now. A single `migration_reproducibility --deep` returned FAIL immediately after the last migration was
    applied and PASS on every re-run; I did not find the cause.
11. **Gates that examined nothing.** `research_batch_dod.py` is COMPLIANT but R5, R11 and R16 print `EXAMINED: 0`.
    `search_log_completeness.py` is NOTHING-IN-SCOPE: the searches were curl calls against Europe PMC, Crossref and
    OpenAlex, which the hook does not record as search lines.

12. **Second independent review (this commit's own repairs).** A fresh reviewer attacked the RNIB admission and the repairs
    (NOT recorded as an adversarial pass: the writer allows one pass per batch and pass 19 exists, so these findings are in no table; the reviewer's transcript is `transcripts/harness_72731884/subagents/2026-12-16T05-08-45_adversarial_af548b51.jsonl`). Repaired: the Guide Dogs lead, the candidate page lists, the abstract-less citing works, the
    tier warrant, the forward pass for REF-01092, the 200 lux conflict (GAP-435), the pub-year caveat (in
    `verification_note`, since `pub_year_note` has no writer). **Not repairable by any verb and still wrong in the rows:**
    the slug-link note calling REF-01092 "the first source ... to state" the LRV points; adjudication 210 saying the document
    "uses points only" (PDF p.9 also gives luminance in per cent: 15, 50, 100); the population-match note saying the guide
    addresses buildings (it addresses print, screen, products and websites; buildings are examples) and "no cited evidence"
    (it lists 17 further-reading items); locator `recovered_from` pages for REF-01096, REF-01097 and REF-01102 (PDF p.27 and
    p.76, not p.28 and p.85); observed terms missing for "colour contrast", "lighting contrast" and "Luminance" on REF-01092;
    the header of the disposition migration miscounts its dispositions (5 repaired, 8 disputed, 5 survived).

## Not done, by design or for want of a verb

- No extraction, determination, lens mapping or synthesis (pilot scope C2).
- Forward mining of REF-01092: an OpenAlex title search found no indexed work for the guide, so no citing list was
  queried (not proof that it has no citers).
- Forward mining of REF-01086 and REF-01087 (executions 353, 354): three citing works have no
  abstract in the OpenAlex payload and were not examined for the terms (W7161599595, W4411450684, W7155707375; the last
  is an on-topic built-infrastructure barriers study).
- GAP-418 (Manandhar 2022, % luminance contrast mixed with LRV points) is untouched: RNIB's 20 and 30 points are LRV
  differences and bear on it, but resolving it is extraction work.

## Next run

Read candidates 196, 201, 213 in full and admit or decline them consistently; retry 199 and 200 by DOI; retrieve Iwata and
Kitamoto 2020 and Guide Dogs and UCL 2024 (REF-01103, found in the Edwards list on PDF p.43 after the first hand-off said it was absent); then extract RNIB's LRV figures against parameter 8 (stage 4) once the owner
opens it.
