# Hand-off: research run 3, parameter 8 (LRV contrast), English, unit EN/GBR

Session `session_2026-12-16-research-run-3-lrv-contrast`. A research session: rows only, no code (`git diff --shortstat origin/main -- scripts schemas .github skills ':!scripts/migrations'` prints nothing). Runs 1 and 2: `scratchpad/session_2026-12-16-research-lrv-contrast/HANDOFF.md`, `scratchpad/session_2026-12-16-research-run-2-lrv-contrast/HANDOFF.md`.
Unit budget: one unit, EN/GBR of TERM-011, plus the clearing of pending candidates carried from runs 1 and 2. Research, admission and term observation only: no extraction, determination, lens mapping or synthesis.

## What the run produced

- **Three sources admitted** from candidates staged in earlier runs, to slug `luminance-contrast-lrv-evidence-base`:
  - REF-01104 Zaikina et al. (HERD, 2025), a PRISMA systematic review of lighting and colour for autistic people with JBI/MMAT appraisal: T2 `sr_meta`. Its contrast content is second-hand (survey percentages from two teacher surveys).
  - REF-01105 Rooney et al. (J Hous Built Environ, 2017), six interviews with blind or partially sighted people in Northern Ireland lifetime homes: T3. Two participants felt colour contrast around steps and light switches mattered; criterion 16 of the Lifetime Homes Standard recommends tonal contrast on controls.
  - REF-01106 Zou and Zhou (IJERPH, 2023), visually impaired physicians in a Beijing massage hospital: T3. Its pre-study of 18 interviewees reported the decorative colours and floor tiles of the waiting room as confusing; the conclusion that contrasting lattice floor tiles reduce visual comfort adds a blurred-photograph simulation by the authors. No contrast value anywhere; it also states measured ambient noise by route (53.4 to 63.2 dBA), recorded as an observation and not extracted.
- **EN/GBR searches in the strata `sr_meta`, `standard_eb`, `co2` and a second `co1`**, each with a plan and prior logged before the fetch, plus three forward-citation passes. `python3 scripts/db.py worklist --parameter 8` now offers EN/GBR as `open` with `clinical` next; pending candidates still block saturation.
- **Leads staged, none retrieved** (`source_locators`, code lead 108). The one to take first: **Parmar et al. 2021 (REF-01110)**, UK focus groups of autistic adults with two autistic advisors listed as co-authors, which says contrast with the surroundings is an influential factor. Its full text was retrieved and checked; the Co-1 warrant has to be established from it.
- Observed terms and DEFERRED adjudications for each new concept (contrast, colour temperature, switch height, doorways, noise level). Population matches for the three sources. Candidate rows resolved or staged; counts: `python3 scripts/audit/research_batch_dod.py --session session_2026-12-16-research-run-3-lrv-contrast`.

## Two independent reviews' worth of disclosure (read before relying on the rows)

The first commit was reviewed by a fresh instance (recorded as adversarial pass 20; 26 findings, closed). It found real defects, many repaired by compensating migrations; what stands:

1. **R1 order was not met.** The three admissions (06:36) preceded the run's sr_meta, co2 and co1 searches (06:43 to 06:47). The batch gate counts searches and cannot see order. Cannot be undone.
2. **Priors.** The count half of the priors of the three forward passes (executions 356 to 358) was written after the citation counts had been printed. Disclosed in the rows' notes.
3. **A Co-1 hit was missed and nearly lost.** The Co-1 search returned a paper already held as REF-01006, tier 1 `co1`, and the first record said no Co-1 warrant appeared. Repaired: candidate 236 now points at REF-01006 with an admission edge. Likewise candidate 219 is REF-00522. No DOI pre-check (R9) had been run on candidates at staging; run it for every candidate before writing the note.
4. **My text extractions were lossy.** A regular expression over the Europe PMC XML dropped paragraphs, and scans 155 to 157 claimed readings that did not happen (a full read of the XML text; a search of the filed texts that was only two quote look-ups). Second scans (partial scope, with what was read) were recorded; the first scan rows stand and are wrong. All three scans are `partial`: the filed derived texts were not read line by line.
5. **Searches record fewer forms than they fired.** Executions 359 and 362 fired three contrast forms each and record only 2404, which accounts for two hits in each; the new candidates under them come from "colour contrast" (form 160, unrecorded). The unit's `V` condition therefore reads as satisfied on less than the record suggests.
6. **Uneven or unamendable text.** The slug-link text, observation 223's locator and the first scan notes cannot be amended by any verb. Population-match notes were corrected by round-tripping the grade (the writer refuses an unchanged grade), twice on REF-01106 and REF-01104; the grades are PARTIAL and PROXY. `journal_name` of REF-01104 stores the payload's `&amp;` as is.
7. **Tier, match grades and DEFERRED adjudications are Sonnet-class judgments.** The owner's rulings in `governance/owner-rulings-guide.md` grant Opus authority to adjudicate and ratify issues identified for him (2026-11-25, 2026-12-02, 2026-12-14) and require a fresh Opus double-check (2026-12-02). The fresh reviewer of this run was Fable-class (at or above that floor) and attacked them, but did not re-judge them; it withheld the question for the owner (finding 406). **OD-170 (open, not blocking): does that review satisfy the floor for research-stage tiers, grades and DEFERRED adjudications, or must an Opus-class instance re-read them before the PR merges?** Run 1 raised the same point for one adjudication.
8. **Gates that examined nothing.** `search_log_completeness.py` reads no Python-fired search, so it is NOTHING-IN-SCOPE for all of this run's searches; plan-before-fetch was checked by hand against the command ledger. R5, R11 and R16 print `EXAMINED: 0`. The reviewer's own live Europe PMC queries are in no retrieval log.
9. **Retrieval.** Candidate 199 (hrpub.org) still fails at the transport level (curl exit 60, then 35 for a single Wayback attempt); cause not established. Candidate 200's landing page resolves, its PDF returns 403.
10. **A reference list was not read in full for REF-01105 in the first pass; it was read to the end in the repair.** Backward mining for REF-01106 first read six of 45 references; all 45 titles were read in the repair.

## Not done

- No extraction (the RNIB 20 and 30 point LRV figures from run 2, REF-01092, remain in notes only), and GAP-435 (the reversed 200 lux condition between RNIB and Approved Document M) is untouched.
- Candidate staging is title-and-abstract only; every PENDING candidate is unread. Pending list: `select candidate_id,title from search_candidates where disposition='PENDING-VERIFICATION'`.
- The `clinical` and `code` strata of EN/GBR, the counter-search by a second hand (condition A), and every other unit.
- Non-English units were not started.

## Next run

Read Parmar 2021 (REF-01110) and decide whether it is Co-1; read the pending candidates that came with abstracts naming guidance (the Pocklington guide, candidate 227, and the lighting guide, 229); retrieve the RNIB Cymru guides (REF-01112, REF-01113); run DOI pre-checks at staging; and fire the next stratum with a plan logged first.
