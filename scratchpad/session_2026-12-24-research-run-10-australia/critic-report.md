ADVERSARIAL PASS: research run 10 at 79e38fe8 (Subject A) and the run 9 repair migrations (Subject B). Read-only; nothing written to the repository. Scratch renders are in /tmp/claude-0/s/481281223026/scratchpad/. No check batteries run. One outside retrieval was made (the public kristinehamn.se door sheet PDF, generic client name).

All paths below are relative to /home/user/guidebook unless absolute.

## FINDINGS, worst first

### 1. HIGH (S4-sequence): rows are stamped `verified` at insertion; 47 of them had no second reader
- Artefact: `scratchpad/session_2026-12-24-research-run-10-australia/work/load_rows.py` line 63: `if par: a += ["--extraction-status", "verified"]`.
- Claim: the run's `verified` rows were checked.
- Failure: the status is set by "has a parameter", not by a checking event. `review_part_1.json` and `review_part_2.json` hold 218 `e.*` keys (REF-01028) and 2 older rows, and no `l.*` or `k.*` key. So REF-01178 (45 rows) and REF-01179 (rows 2804, 2810) are `verified` with nobody but their author having read them.
- The REF-01028 second readers saw only original, English, value and setting. They never saw comparator, unit, parameter or article. They ran 46 s and 39 s for 110 entries each (`transcripts/harness_b6afa6b6/subagents/2026-12-24T19-29-09_other_*.jsonl`).
- This is finding 697 of pass 33 (HIGH, accepted, repaired about an hour earlier) with the same line 63 reused.
- Command: `grep -n verified scratchpad/session_2026-12-24-research-run-10-australia/work/load_rows.py`; count key prefixes in `review_part_*.json`.

### 2. HIGH (L6-contrary): forward mining of REF-01179 dismissed on-topic works under a false description
- Artefact: `citation_mining` row for REF-01179 and exec 509, against `retrieval-log/session_2026-12-24-research-run-10-australia/e410883d9063cff4.json`.
- Claim: "four taken as candidates, the rest on smart devices, tourism, hygiene or law by their titles", with `results_screened` = 21.
- Failure: the 17 not taken include, by title:
  - "Bathroom Deserts: Spatiotemporal Inequities in Restroom Access and Reliability in New York"
  - "BathMap: Designing a Platform for Mapping University Bathroom Accessibility"
  - "Indoor accessibility for the visually impaired: Voice-Guided Accessible Toilet Assistant…"
  - "Necesidades percibidas sobre servicios higiénicos públicos…"
  - "Toilet Rooms"
  - "Executive Carriages Toilet … Universal Design"
  - "Modeling Accessible Streets and Sidewalks in South Sulawesi"
- None of these is smart devices, tourism, hygiene or law, and none has a candidate row or a disposition.
- Command: print `title` for `results[]` in e410883d9063cff4.json.

### 3. MEDIUM (L2-fidelity): GAP-897 says figures have "no unit or parameter", and several do; other figures are in neither a row nor the gap
- Artefact: `gaps` GAP-897, against `retrieval-log/session_2026-12-06-visual-aids-wayfinding/6c3b1865d0b18bd1-full-text.txt`.
- Figures the gap lists that a live parameter and unit already hold:

| Article | Figure | Parameter that holds it |
|---|---|---|
| 22.2 | inclined plane ≤ 12% | 3 (ramp gradient); the same run filed art. 20.6 "planos inclinados" there as rows 2894/2896 |
| 22.2 | platform ≤ 4 cm | 49 or 112 |
| 17.1 b) | moving walkway ≤ 12% | 3 or 66 |
| 17.1 a) | width ≥ 1.00 m | 4 |
| 25 a) | 40 cm from the kerb | 43 |

- 12% is the steepest gradient the order allows and no row carries it.
- Figures in neither a row nor the gap:
  - art. 47.4, screen height 0.80 to 1.20 m "asegurando la visibilidad de una persona sentada" (the gap lists only its angle)
  - art. 34.4 and 34.5, transfer spaces 0.80 × 1.20 m (the shower's are rows 2978/2979)
  - art. 28 a), "pudiendo elevarse dicha altura hasta 1,70 m" (row 2933 gives 0.70 to 1.20 with no exception in its setting)
  - art. 15.4, landing 1.20 m at a change of direction (the ramp twin is row 2850)
  - art. 9.4 and 15.8, 2.20 m
  - art. 46.4 b), strip 80 to 120 cm
  - art. 14.2 a) and 15.2, handrail projection 12 cm
- Command: the uncovered-figure sweep (regex of number+unit over the text, minus every `claim_text` span of REF-01028).

### 4. MEDIUM (L2-fidelity): row 100 holds an English sentence in `claimed_unit`, and this run certified it
- Artefact: `source_value_extractions` 100; migration `scripts/migrations/data_20261224193233_…sql`, `UPDATE … WHERE "extraction_id" = 100`.
- State: `claimed_unit` = "% longitudinal slope for ramps linked to an accessible pedestrian itinerary in urbanised public space: <=10% for runs up to 3.00 m, <=8% for runs up to 9.00 m (horizontal projection); run capped at 9.00 m"; `setting` is NULL.
- This run changed `claimed_value` from '8%' to '8' with the reason "The sign stands in the unit", and set the row `verified` ("value, comparator and article are right").
- Failure: CLAUDE.md item 2, "never English into claimed_value or claimed_unit". The unit also restates the 10% / 3 m tier that new rows 2846/2847 now hold.
- Command: `select claimed_value, claimed_unit, setting from source_value_extractions where extraction_id=100`.

### 5. MEDIUM (L7-recognition): row 3038 cuts the list before sign language; the second reader said so and nothing moved
- Artefact: `source_value_extractions` 3038 (art. 47.3); `work/review_part_2_out.json` key `e.inter`.
- State: `claim_text` ends "…audiodescripción, ampliación de caracteres,". The source goes on "video-comunicación, lengua de signos, video-interpretación, lectura fácil u otras adaptaciones".
- The reviewer wrote: "(The quoted list is cut short: it ends 'u otras adaptaciones')". The row was written unchanged and its translation was marked "Compared with the Spanish in full; accurate and complete."
- Effect: the DEAF link stands on `context` while the words that name Deaf people's provision are cut out; easy read is cut too and ID is not linked.
- Same lens, second case: rows 2814 and 2815 (lever taps, automated taps) are linked only to LMB/d440/A-PRECISION. The speakers are "most participants", who are wheelchair users, and no MOB link exists.

### 6. MEDIUM (S1-harm-reached-row): harms the toilet paper states that no row carries, and one carried with the flag off
- Artefact: `retrieval-log/session_2026-12-24-research-run-10-australia/a6c0daf8c1fdb9c7-full-text.txt`.
- Row 2818 quotes "it presents significant hygiene and safety issues for wheelchair users" with `harm_finding` = 0. Row 2793 (face over the bowl) is also 0.
- Stated harms with no row:
  - wet hands: "having dry hands is paramount for people using manual wheelchairs – leaving with wet hands makes propelling the wheelchair slippery and difficult" (Discussion A; participant 9)
  - participant 11: "if there is not an automatic door I cannot get out of the locked toilet on my own"
  - the toilet in full view of an opening door (participants 3 and 10)
  - falls during transfer and infection after self-catheterisation (Discussion B, "All participants…")
  - being locked in by badly kept mechanical locks (participant 4)
  - taps spraying the face at seated eye level (participant 1)
  - a backrest that stops the seat staying up to empty a leg bag (participant 11)
- Command: `grep -n -i "wet hands\|attachment on the front\|full view\|Fall risk" <text>`; `select extraction_id, harm_finding from source_value_extractions where extraction_id in (2793,2818)`.

### 7. MEDIUM (L5-population): identities are linked with no population grade
- Claim: grades cover the populations the rows serve. The run itself added BLIND and DEAF grades for REF-01028.

| Source | Linked identities | Graded | Ungraded |
|---|---|---|---|
| REF-01028 | BLIND, DEAF, DEAFBLIND, ID, LMB, LPA, MOB | BLIND, DEAF, MOB | DEAFBLIND, ID, LMB, LPA |
| REF-01179 | LMB, MOB | MOB (EXACT) | LMB |

- REF-01179 is twelve wheelchair users, and rows 2814/2815 carry only LMB.
- Row 2944 (lower handrail 0.70 to 0.75 m) is linked only to LPA/A-SIZE, a reading the clause does not state.
- Command: distinct live `identity_code` per ref in `extraction_lens_links`, minus `evidence_population_match.target_population`.

### 8. MEDIUM (L3-independence, Subject B): run 9's repair left two increments standing as signal-to-noise ratios, untied
- Artefact: rows 2727 (= 5 dB) and 2728 (= 10 dB), added by `data_20261224182439` under parameter 107.
- Claim (qc-report.md, finding 703): the 30 dB "is tied to the figures it is summed from. The 5 and 10 dB behind it were added."
- Failure: only relations 382 and 383 exist (2637 from 2636 as base, 2682 as delta). Rows 2727 and 2728 have no relation.
- Parameter 107 now shows 5, 10, 15, 20, 6 to 9 and 30 dB from one passage of one report (one chain citing Gustafsson 2009), beside the ADA's 10 dB for lifts. The 5 and 10 are differences between groups, not ratios.
- Row 2727's own setting says "children of any hearing", yet it is linked to DEAF.
- Command: `select * from extraction_relations where from_extraction_id in (2727,2728) or to_extraction_id in (2727,2728)` returns nothing.

### 9. MEDIUM (L4-tier): REF-01178 is tier 6 with no currency statement, though the run found its successor
- Artefact: `evidence_sources` REF-01178; lead 124; exec 506.
- State: `code_currency_status`, `code_currency_notes` and `notes` are all NULL.
- The run retrieved the 2025 edition (file d612f8ca6eaab97c.pdf; its version table reads "1.4 (this document), 1 May 2026") and recorded that states adopt at different dates. That sits only in a lead and a scan note.
- `source_slug_links.relevance_note` says "The least a new Australian home must have." The payload (p. 4, Application) says application "is determined according to the particular regulation or guideline in which the ABCB Standard may be referenced", and 1.1/2.3 apply to Class 1a only.
- From general knowledge, not checked here: not every state adopted the 2022 provisions.
- Minor: `pub_year` 2023 under a title that says 2022, with `pub_year_note` NULL; `standard_number` holds name, version and date in one cell.

### 10. MEDIUM (L2-fidelity): claims rest on the search tool's prose summary, which the cited artefact does not hold
- Artefact: the eight WebSearch artefacts hold only `{title, url}`.
- Claims that resolve only in `transcripts/harness_b6afa6b6/main.jsonl`:
  - candidate 625 and exec 508: "raised from 800 mm to 850 mm for the 90th percentile"
  - lead 124 and exec 506: "Published … on 1 February 2026" (the three ncc.abcb.gov.au fetches returned 503)
  - exec 507: "15 neurodivergent adults"
- Command: `grep -c "800 mm to 850" transcripts/harness_b6afa6b6/main.jsonl` gives 4; `grep -l` over the session's `*.json` gives 0.

### 11. LOW (S2-mismatch-note-vs-payload): REF-01179's mismatch note is partly false
- Note: "the disabilities behind their use of a wheelchair are not told."
- Payload: participant 4, "We quads don't have this tricep ability" and "Somebody with a high-level injury [like me]"; participant 10, "I don't weight bear through my legs at all".
- `sample_size` is NULL though the study has 12 and the column exists.
- `co1_provenance` says the organisations "recruited the twelve participants"; the paper says each "committed to helping to recruit six".

### 12. LOW (L1-existence): candidate 615's locator does not resolve; the README points at a file that is not there
- Candidate 615 stores `https://cpd.nccb.gov.au/…Voluntary-Standard-1.1.pdf` (curl exit 60, 0 bytes in `issues.jsonl`). Its own note says "Retrieved from abcb.gov.au", and the manifest holds the working URL (dcf686ffb2f8c48c.pdf).
- `scratchpad/session_2026-12-24-research-run-10-australia/README.md` names `sessions/session_2026-12-24-research-run-10-australia.md`; `ls sessions/` has no such file.

### 13. LOW (L2-fidelity): provisions and parameters that do not fit what is filed under them
- Row 2901 (crossing perpendicular to the pavement, art. 21.3) is under TERM-336 "street crossing with sound and light signals".
- Row 2900 (protect the side drops of a dropped kerb) is under TERM-335, the term of parameter 90 "dropped kerb width".
- Row 2790 ("transferring in diverse ways") is under TERM-168 "movement space".
- Row 2769 (one toilet on the entry level) is under TERM-352 "complete home on the entrance floor". The standard says the shower "is not required to be located on the ground or entry level". The setting "home of more than one floor" is not in clause 4.1.
- Row 2771 (450 mm from pan centreline to a basin or vanity) is under parameter 81 "distance of the toilet axis from the side wall". The clause that does concern a wall, 6.2(1)(c) "within 460 mm of the centreline", has no row.
- Parameter 124's warrant cites clause "6.2(2)(a)" with the quote "150 mm 800 to 810 mm 800 to 810 mm", which is the label text of Figure 6.2c.
- Row 2766's setting drops "on the ground or entry level" and the garage.
- No row for 2.4(c) fall 1:40 (parameter 111) or Figure 6.2b's 900 mm / 225 mm.
- Subject B: row 2710 drops the clause's second condition ("3½ inches (90 mm) maximum from the front edge").

### 14. LOW (L2-fidelity): prose that contradicts the database
- Rows 198 to 206, 221 and 222 still carry "Lens ALL: … [ASSUMPTION: … ALL is the scope marker…]" in `notes`. This run retired their ALL links ("ALL names nobody") and linked MOB/BLIND/LMB.
- Row 205's notes still say "the text was not read end to end" beside `extraction_method` = full-read.
- `data_capture_status` is 'pending' for REF-01178 and REF-01179 beside full scans 211 and 212.
- Subject B: `qc-report.md` says "The door sheet prints no year, so emptying it was right" and "Nine English texts … must be read". The year was put back at 18:33 and the nine were reviewed at 18:24.

### 15. LOW (L1-existence, Subject B): REF-01176 carries a year its own text disproves
- State: `pub_year` = 2018, the scanner's date. Confirmed by re-retrieval (sha 3fd7bef476415ceb, creationDate 2018-03-26, creator RICOH MP C5503), so the note is true.
- The text cites "ALM 1" and "EN 81-70:2003", so the sheet is years older, as the note admits.
- The origin sits in `notes`; `pub_year_note` is NULL. The year exists to satisfy test D05.
- Same shape in Subject A: REF-01179 has `pub_year` 2024 with volume 14(6), pp. 1729-1751, which Crossref dates to print 2025-12-02; no `pub_year_note`.

### 16. LOW (S4-sequence): translation provenance
- Translations 2167 and 2170 hold text the reviewer wrote. They are stored as translated by claude-opus-5-6 and reviewed by the same reviewer ("Stands as the reviewer corrected it"), so no second reading of that text exists.
- Translation 2373 (row 202) was written at 19:32 after the review round and is `translated`, not reviewed.
- `reviewed_by_name` is "claude-opus (independent reviewing instance)" with no version, though the transcripts show claude-opus-5-6.

### 17. LOW (L8-query-shape): exec 506's "Nothing on the premises standards" comes from a compound query never re-put
- One query asked for both NCC 2025 adoption and the Premises Standards guidelines.
- GAP-898 words it as "not read", which is honest; the `findings_note` reads as absence.
- Exec 502 listed a Canadian Association of Occupational Therapists "Home Assessment and Modifications" PDF and a Housing LIN case study. Neither is in the note or a candidate, against `results_screened` = 10.

### 18. LOW (L2-fidelity): CON-0045 types a sum the source does not state
- "2.20 m with 1.50 m beside it, 3.70 m together": 3.70 is the recorder's arithmetic.
- Art. 35.3 lets two bays share the zone, and in-line bays (35.4) have the zone behind, not beside.
- It compares reserved street bays with a private dwelling's space.

## WITHHELD FOR OWNER
Co-1 for REF-01179 under OD-51 ("on retrieved proof of authorship"). The paper says "One of the research team and one of the industry collaborators were wheelchair users" and, elsewhere, "two people in the core research team are wheelchair users". No author is named as such. The two organisations recruited and gave venues, and are stored as `contributor` rows that the Crossref payload does not list. `co1_provenance` reports this honestly. Whether it meets the warrant is doctrinal.

## ATTACKED AND HELD
- [NULL: REF-01179 authors, title, DOI, volume, issue, pages against `ce8c9d31f8971375.json` and manuscript p. 1 — examined, nothing found]
- [NULL: five `source_locators` (REF-01180 to REF-01184) against the paper's reference list; Caple "52 … 31 powered and 21 manual", 44 pages, against the retrieved PDF — examined, nothing found]
- [NULL: all 233 REF-01028 rows of this run, quote present in the text and stated article equal to the article the quote stands in — one miss, row 200, where an older row's quote joins two sentences; nothing else found]
- [NULL: all 55 REF-01178 quotes verbatim; the ten figure rows 2778 to 2787 against rendered pages 17 to 20 (1600 and 1850 run to the floor) — examined, nothing found]
- [NULL: lead 124 "same measures": number tokens of the 2022 and 2025 texts compared — only difference is Figure 6.2a dimensioned 600 + 1000 in place of 1600, same geometry]
- [NULL: 219 translations, numbers preserved and `source_sha256` bound; 14 read in full — examined, nothing found]
- [NULL: art. 32 and 47 rows carry "wording in force until 1 January 2027" in `source_section` — examined, nothing found]
- [NULL: run 10 migration containment: 15 extraction updates all REF-01028, 11 ALL links retired, no DELETE, no `gap_handfixes` — examined, nothing found]
- [NULL: Subject B, seven parameter warrants (103, 107, 110 to 114) found in the payloads at the stated page or clause; `spot-repairs.jsonl` 30 lines against 29 + 1 `gap_handfixes`; ADA settings 184, 2385, 2493, 2519, 2567, 2501 against their clauses; Bild 6 on p0003.png; the nine QC translations were read by the earlier second reader, which had read p0002 to p0005 — examined, nothing found beyond findings 8, 13, 14, 15]
- [NULL: ALL-lens retirement against the owner ruling of 2026-11-06 (`references/project-standards.md`, "The lens ALL") — consistent]

Not examined: the 93 observed terms, aliases and adjudications one by one; `source_clauses` (73); the 1,033 lens links beyond the patterns above; `data_20261224182443` beyond its statement counts; the ADA rows of run 9 outside the 47 added and 9 amended.

```json adversarial-findings
[
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "2737", "claim_attacked": "the run's rows marked verified were checked before they were written", "method": "read load_rows.py line 63, which stamps verified on every parameter row at insertion, and counted key prefixes in review_part_1.json and review_part_2.json (e 218, older 2, l 0, k 0): 45 REF-01178 rows and rows 2804 and 2810 had no second reader, repeating finding 697 of pass 33", "artefact": "scratchpad/session_2026-12-24-research-run-10-australia/work/load_rows.py line 63; work/review_part_1.json and review_part_2.json", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L6-contrary", "subject_table": "citation_mining", "subject_key": "REF-01179", "claim_attacked": "of 21 citing works four were taken and the rest are on smart devices, tourism, hygiene or law by their titles", "method": "printed the 21 titles of the OpenAlex payload; at least seven untaken titles are on access to or accessibility of toilets or streets and have no candidate row or disposition", "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/e410883d9063cff4.json", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "gaps", "subject_key": "GAP-897", "claim_attacked": "the measures of REF-01028 without a figure row have no unit or parameter, and the gap names them all", "method": "swept every number with a unit in the text against all claim_text spans of REF-01028; the 12% planes of art. 22.2 and 17.1 b), 4 cm, 1.00 m and 40 cm have units and parameters 3, 49, 4 and 43, and art. 47.4 (0.80 to 1.20 m), 34.4 and 34.5 (0.80 x 1.20 m), 28 a) (1.70 m), 15.4 and 9.4 are in neither a row nor the gap", "artefact": "retrieval-log/session_2026-12-06-visual-aids-wayfinding/6c3b1865d0b18bd1-full-text.txt arts. 9, 15, 17, 22, 25, 28, 34, 47", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "100", "claim_attacked": "row 100 is verified: value, comparator and article are right", "method": "read the row as amended by this run: claimed_unit holds an English sentence restating both slope tiers and the run cap, setting is NULL, and the run changed claimed_value on the ground that the sign stands in the unit", "artefact": "scripts/migrations/data_20261224193233_2026-12-24-research-run-10-australia.sql UPDATE of extraction_id 100", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "source_value_extractions", "subject_key": "3038", "claim_attacked": "row 3038 gives what art. 47.3 asks of interactive machines, and its DEAF link stands on the clause", "method": "compared the quote with the article: it stops before video-comunicación, lengua de signos, video-interpretación and lectura fácil; the second reader flagged the cut in review_part_2_out.json (e.inter) and the row was written unchanged; rows 2814 and 2815 link wheelchair users' statements to LMB only", "artefact": "scratchpad/session_2026-12-24-research-run-10-australia/work/review_part_2_out.json key e.inter; retrieval-log/session_2026-12-06-visual-aids-wayfinding/6c3b1865d0b18bd1-full-text.txt art. 47", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "2818", "claim_attacked": "the harms REF-01179 states reached rows flagged as harms", "method": "read results and discussion whole against the 33 rows: row 2818 quotes hygiene and safety issues with harm_finding 0, and wet hands on push rims, participant 11 unable to leave a locked toilet, the toilet in view of an opening door, falls in transfer and infection, and being locked in by failed locks have no row", "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/a6c0daf8c1fdb9c7-full-text.txt manuscript pp. 12-21", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "REF-01179", "claim_attacked": "the population grades cover the groups the rows are linked to", "method": "took distinct live identity codes per source from extraction_lens_links and subtracted graded target populations: REF-01179 links LMB with no grade and rows 2814 and 2815 carry LMB alone; REF-01028 links DEAFBLIND, ID, LMB and LPA with no grade though this run added BLIND and DEAF", "artefact": "scripts/migrations/data_20261224193233_2026-12-24-research-run-10-australia.sql evidence_population_match and extraction_lens_links inserts", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "2727", "claim_attacked": "the 5 and 10 dB added by run 9's repair are tied to the 30 dB they are summed into", "method": "listed extraction_relations of the repair: only 382 and 383 exist (2637 from 2636 and 2682); rows 2727 and 2728 have none and stand under parameter 107 as ratios beside 15, 20, 30 and 6 to 9 dB of the same passage of the same report", "artefact": "scripts/migrations/data_20261224182439_2026-12-24-research-run-9-topics-sv.sql extraction_relations inserts; retrieval-log/session_2026-12-24-research-run-9-topics-sv/e4cf2c2b4bcb825e-full-text.txt pp. 3 and 13", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01178", "claim_attacked": "REF-01178 stands as a tier 6 code that is the least a new Australian home must have", "method": "read the source row and the payload's Application section: code_currency_status, code_currency_notes and notes are NULL though the run retrieved the 2025 edition (version 1.4, 1 May 2026) and recorded staggered state adoption; the payload leaves application to the referencing regulation and limits 1.1 and 2.3 to Class 1a", "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/444af218b645aead-full-text.txt p. 4", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "search_candidates", "subject_key": "625", "claim_attacked": "the search summary says the doorway was raised from 800 mm to 850 mm, and lead 124's publication date of 1 February 2026 is evidenced", "method": "grepped the eight search artefacts, which hold title and url only, and the transcript: the figures and dates occur only in transcripts/harness_b6afa6b6/main.jsonl, and the three ncc.abcb.gov.au fetches returned 503", "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/9bbffff02efac5ed.json and ef6eb2b2bacd0988.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-24-resea-REF-01179-MOB", "claim_attacked": "the disabilities behind the participants' use of a wheelchair are not told", "method": "searched the payload for participants' own statements: participant 4 names quadriplegia and a high-level injury, participant 10 no weight bearing through the legs; sample_size is NULL for a study of 12; co1_provenance says the organisations recruited the twelve where the paper says they committed to helping recruit six each", "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/a6c0daf8c1fdb9c7-full-text.txt manuscript pp. 6, 8, 15, 19", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "search_candidates", "subject_key": "615", "claim_attacked": "candidate 615's locator resolves to the document", "method": "read the manifest and issues.jsonl: the stored cpd.nccb.gov.au URL returned curl exit 60 and 0 bytes while the note says it was retrieved from abcb.gov.au, whose URL the manifest holds; the session README also names a sessions/ record that does not exist", "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/manifest.jsonl; scratchpad/session_2026-12-24-research-run-10-australia/issues.jsonl", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "2901", "claim_attacked": "each provision or parameter fits what is filed under it", "method": "read term definitions against quotes: 2901 (crossing alignment) under the term for signalised crossings, 2900 under the term of the parameter dropped kerb width, 2769 (one toilet) under complete home on the entrance floor, 2771 (obstruction) under toilet axis to side wall while 6.2(1)(c) 460 mm has no row, parameter 124's warrant cites clause 6.2(2)(a) for a quote from Figure 6.2c", "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/444af218b645aead-full-text.txt pp. 13-18; retrieval-log/session_2026-12-06-visual-aids-wayfinding/6c3b1865d0b18bd1-full-text.txt arts. 20-21", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "198", "claim_attacked": "the notes of the amended rows agree with their links and method", "method": "read notes of rows 198 to 206, 221 and 222 after this run's amendment: they still state Lens ALL as a scope marker though the ALL links were retired, and row 205 still says the text was not read end to end; qc-report.md of run 9 still says the year was rightly emptied and nine translations are unread", "artefact": "scripts/migrations/data_20261224193233_2026-12-24-research-run-10-australia.sql UPDATEs of extraction_lens_links and source_value_extractions; scratchpad/session_2026-12-24-research-run-9-topics-sv/qc-report.md", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "evidence_sources", "subject_key": "REF-01176", "claim_attacked": "the year 2018 of REF-01176 is a publication year fit to show", "method": "re-retrieved the PDF (same sha 3fd7bef476415ceb, creationDate 2018-03-26, creator a RICOH scanner), which confirms the note; the text itself cites ALM 1 and EN 81-70:2003, so the sheet is years older, and pub_year_note is NULL; REF-01179 likewise carries 2024 with an issue Crossref dates to print 2025-12-02", "artefact": "retrieval-log/session_2026-12-24-research-run-9-topics-sv/3fd7bef476415ceb-full-text.txt pp. 2 and 5; scripts/migrations/data_20261224183330_2026-12-24-research-run-9-topics-sv.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S4-sequence", "subject_table": "translations", "subject_key": "2167", "claim_attacked": "every English text of the run was reviewed by an instance other than its writer", "method": "compared review_part_1.json with stored text and read apply_review.py: 2167 and 2170 hold the reviewer's own wording under the translator's name and are marked reviewed by that reviewer; 2373 was written after the round and is unreviewed; the reviewer's name omits the version the transcript shows", "artefact": "scratchpad/session_2026-12-24-research-run-10-australia/work/apply_review.py; work/second_reader.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "506", "claim_attacked": "nothing on the premises standards or their guidelines was listed", "method": "read the query and the 17 results: one compound query asked for NCC 2025 adoption and the premises standards together and was not put again, unlike exec 503 which was re-put as 504; exec 502's list holds a Canadian occupational therapists' document the note and candidates omit", "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/ef6eb2b2bacd0988.json; ed6d323d5910494a.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "connections", "subject_key": "CON-0045", "claim_attacked": "the Spanish order gives 2.20 m with 1.50 m beside it, 3.70 m together", "method": "read art. 35.3 and 35.4: the sum is not stated, two bays may share the zone, and in-line bays have it behind", "artefact": "retrieval-log/session_2026-12-06-visual-aids-wayfinding/6c3b1865d0b18bd1-full-text.txt art. 35", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01179", "claim_attacked": "REF-01179 is Co-1 on retrieved proof of authorship (OD-51)", "method": "read the paper's two statements of who in the team uses a wheelchair, which differ and name no author, and the organisations' role (recruitment and venues); co1_provenance reports this honestly, so the open point is whether that meets the warrant", "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/a6c0daf8c1fdb9c7-full-text.txt manuscript pp. 6-7", "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01179", "claim_attacked": "authors, title, DOI, volume, issue and pages of REF-01179 and the five locators mined from it are what the payloads print", "method": "diffed stored fields against the Crossref payload and manuscript p. 1, and the five source_locators against the reference list; checked Caple's 52, 31 and 21 against the retrieved report", "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/ce8c9d31f8971375.json and a6c0daf8c1fdb9c7-full-text.txt pp. 1, 23-28", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "REF-01028", "claim_attacked": "every REF-01028 row of this run quotes the text and names the article its quote stands in, and the English keeps every number", "method": "normalised the text and all 233 claim_text values, located each quote and compared its article with the row's locator (one miss, older row 200, a quote joined from two sentences); compared number tokens of 219 translations with their originals and recomputed source_sha256; read 14 pairs in full", "artefact": "retrieval-log/session_2026-12-06-visual-aids-wayfinding/6c3b1865d0b18bd1-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "2778", "claim_attacked": "the figure rows of REF-01178 (2778 to 2787) say what the drawings show, and lead 124's edition of 2025 gives the same measures", "method": "rendered pages 17 to 20 of the PDF and enlarged Figures 6.2a and 6.2d (1600 and 1850 run to the floor); compared number tokens of the 2022 text with the 2025 preview draft, whose only difference is Figure 6.2a dimensioned 600 plus 1000 in place of 1600", "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/444af218b645aead-full-text.txt pp. 17-20, with the uncommitted 444af218b645aead.pdf and d612f8ca6eaab97c.pdf rendered locally", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "REF-01028", "claim_attacked": "run 10 moved nothing outside its stated subject and holds no hand fix; run 9's 30 logged hand repairs are what its migrations hold", "method": "listed every UPDATE of the run 10 migration (15 extraction rows, all REF-01028; 11 ALL links retired; one alias; translations 337 and 338) and found no DELETE and no gap_handfixes; counted spot-repairs.jsonl lines against gap_handfixes inserts of migrations 182439 (29) and 183330 (1)", "artefact": "scripts/migrations/data_20261224193233_2026-12-24-research-run-10-australia.sql; scratchpad/session_2026-12-24-research-run-9-topics-sv/spot-repairs.jsonl", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "translations", "subject_key": "2154", "claim_attacked": "the nine English texts the run 9 quality control wrote were read by an instance other than their writer before being marked reviewed", "method": "read the second reader's transcript: resumed at 18:24:02 with translations_for_review_qc.json, having read page images p0002 to p0005 and both texts at 17:45, it answered at 18:24:09; the rows are marked reviewed at 18:24", "artefact": "transcripts/harness_34241ad2/subagents/2026-12-24T17-45-41_other_a36b3a87.jsonl", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "503", "claim_attacked": "exec 503's zero yield on Blind Citizens Australia is a query-shape failure and not an absence", "method": "read both result lists: 503 returned only Vision Australia service pages, and the shorter query of exec 504 listed at least eight submissions of Blind Citizens Australia; the run recorded the cause and re-put the query", "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/684b3cc674a668ed.json and bac501f32e5ee471.json", "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": "gaps", "subject_key": "GAP-899", "claim_attacked": "the two reports that washbasins are too high for wheelchair users are separate evidence", "method": "read the retrieved UNSW page beside REF-01179: different universities, participants and method, and the gap states the UNSW study was made for a maker of fittings and not found as a paper", "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/a6c0daf8c1fdb9c7-full-text.txt p. 14, with the uncommitted 85c67eb9e3f9cef4.html", "verdict": "SURVIVED"}
]
```