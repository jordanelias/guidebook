# Critic's report: research run 24 (part A) and the unread work of runs 22 and 23 (part B)

The run's quotes are sound, but twelve findings stand, three of them on why the contrast answer did not move. I ran out of time before several cells the brief put first, and before run 22's two migrations; both are listed under "Not reached".

D = `/home/user/guidebook/scratchpad/session_2026-12-26-research-run-24-contrast-and-usa-en/`, R = `/home/user/guidebook/retrieval-log/session_2026-12-26-research-run-24-contrast-and-usa-en/`. Database opened read-only throughout; nothing written.

## Findings, worst first

### 1. HIGH. REF-00530 is graded tier 3 `lower_control` beside REF-01244 at tier 1 `high_control`, and that grade is why the contrast answer did not move (L4-tier)
- **Rows:** `evidence_sources` REF-00530 (`tier=3, scope=lower_control`); REF-01244 (`tier=1, scope=high_control`).
- **Claim:** tier 3 holds beside REF-01244.
- **What breaks it:** the payload describes a controlled laboratory experiment with a concurrent control group, not the cross-sectional or observational work `governance/tier-system.md` line 19 puts in T3.
  - "A total of 28 participants were included in the study (exceeding the 18 indicated by the power calculation), 15 people had normal visual acuity and 13 people had a visual impairment."
  - "An ascending and descending method of limits method was used"; "identical lighting conditions"; ethics approval in 3.3.
  - Published in a journal: Crossref `R/311f313aee6053b2.json`, Work 73(4), 1265-1278.
- **The comparison:** REF-01244's own grade row says 16 people with low vision, "compared with 48 sighted people wearing blurring goggles in an earlier study", and "the authors call the group unrepresentative". That is a historical comparison, weaker than REF-00530's concurrent one, yet it sits two tiers higher. One of the two grades is wrong.
- **Same error in a second cell:** all 12 of REF-00530's own-measurement rows carry `measurement_paradigm='field_observation'` for ratings made on an iPad at 30 cm.
- **Consequence:** `D/work/answers_compared.txt` lines 5 and 6 list REF-00530 only as "supporting (non-governing) T3" on specifications 46 and 47.
- **Command:** `select ref_id,tier,scope from evidence_sources where ref_id in ('REF-00530','REF-01244')`.

### 2. MEDIUM. "No shown value differs" holds only because none of REF-00530's figures can reach the answer (L2-fidelity)
- **Rows:** `specification_extraction_links` for specifications 46 and 47; `specifications.retirement_reason` on 40 and 41.
- **Claim:** the answer was "worked out again so that it accounts for every figure held".
- **What breaks it:** 7683, 7685, 7688, 7689, 7690, 7691, 7782, 380 and 391 are all `excluded` on both cells with the reason "figure_role='finding' reports something ABOUT the parameter without asserting a value for it". Row 7684 is excluded for having no lens link.
- **Three of those do assert a value, in the authors' words:**
  - 7689 and 7690: "a contrast of about 40% is indicated for door frames and 60% for the door handle, light switch and stair nosings".
  - 391: "A contrast level of around 65% is needed to render all small area building elements easily visible".
- **Result:** the page shows "70 points" from tier 2 guidance, and the one study of what people with low vision need (60 to 80 % Michelson) changes one sentence of convergence rationale.
- **Scale:** the settings do say the percentages are Michelson and not reflectance points, and that part is right. Nothing recorded relates the two scales, so the answer cannot be compared with the study.
- **Command:** `select specification_id,extraction_id,role,exclusion_reason from specification_extraction_links where extraction_id in (7683,7685,7688,7689,7690,7691,391)`.

### 3. MEDIUM. The hand repair on specification 42 says no source the answer rests on is unverified; two of its conditioning figures are preliminary rows of unverified sources (S3-containment, S4-sequence)
- **Artefact:** `D/spot-repairs.jsonl` line 1 (`has_unverified_sources` 1 to 0 on 42).
- **What breaks it:** specification 42 links as `conditioning`:
  - extraction 44, REF-01002, `verification_status=UNVERIFIED`, `extraction_status=preliminary`, value 20 ft;
  - extraction 83, REF-01019, UNVERIFIED, preliminary, value 1:8.
- **Contradiction inside the same row:** REF-01002 is the study the specification's own gate text says "is not counted". It still supplies a special case of the answer.
- **Specification 44:** the repair is consistent there; its unverified sources are all `excluded` or `discounted`.
- **Prior ruling on this:** run 23's critic raised the flag as finding 1050 and it was REJECTED on "no source that governs". The conditioning rows are the part that rejection did not address.
- **Recurrence:** the same hand edit was made on 29 and 31 in run 22 and again here on 42 and 44. It will be needed at every recompute until GAP-1144 is fixed.
- **Command:** `select e.extraction_id,e.ref_id,e.extraction_status,s.verification_status from specification_extraction_links l join source_value_extractions e using(extraction_id) join evidence_sources s on s.ref_id=e.ref_id where l.specification_id=42 and l.role='conditioning' and s.verification_status<>'VERIFIED'`.

### 4. MEDIUM (part B). Run 23's `cond.py` computes a judged cell by pattern, and two ties are marked `named` on quotes that do not carry the condition (L2-fidelity)
- **Artefact:** `/home/user/guidebook/scratchpad/session_2026-12-26-research-run-23-contrast-and-listening/work/cond.py`, the `relate-extraction` line: `"--stated", "named" if ty != "qualitative" else "inferred"`.
- **Rule broken:** `.claude/commands/research-run.md` section 5 says `--stated` of a relation is judged per row, "never by a constant, a table of defaults or a pattern in a loading script", and `named` "only when the label stands letter for letter in the quote".
- **Rows it made wrong:**
  - relation 989 (3040 to 7670, the 1.50 m level space): `stated='named'`, quote "También podrán ejecutarse al mismo nivel de la calzada o sobre una plataforma situada hasta 4 cm por encima de la misma". No 1,50 m in it.
  - relation 1007 (3039 to 7670): `named`, quote "…un plano inclinado con una pendiente no superior al 12 %". Same defect.
- **Same script, other constants:** `--root-type committee_assertion`, `--measurement-paradigm stated_unmeasured`, `--device-class not_device_scoped` and `--figure-role condition` are one value for all 20 rows across seven sources.
- **Translations by pattern:** the "English translation" of the seven reading-distance rows is `claim_text.replace(",", ".")`, recorded under a model translator's name. The cells are numerals only, so no wording is wrong.

### 5. MEDIUM (part B). Three ties are one-way where the source gives a mutual pair (L2-fidelity)
- **Rows:** relations 994 to 996 (REF-01176, "Bild 5: 1,2 och 1,3; 1,0 och 1,5; 0,7 och 1,7").
- **What breaks it:** width 2603, 2605, 2607 is tied `condition_on` depth 2604, 2606, 2608. No relation runs from 2604, 2606 or 2608, so those depths stay unconditioned `claim` rows on parameter 48, though each holds only with its paired width. Their own settings say so ("which reaches 1.2 m beside…").
- **Same shape, Portuguese stairs:** relations 979 to 982 tie tread to riser. The riser values exist only as `figure_role='condition'` rows 7662 to 7665 on parameter 71. Whether REF-01032 holds any riser `claim` row I did not check.

### 6. MEDIUM. REF-01247's contributor list draws a line the payload does not draw, and the byline is read off a copyright notice (L7-recognition, L2-fidelity)
- **Payload, PDF page 3:**
  - "the true authors are the individuals … from the deaf and hard of hearing community", followed by names under four terms.
  - A separate paragraph of "Special acknowledgement" naming Bahan, H. Dirksen Bauman, Sirvage, Mitnick, Dangermond, Keane and Dunlop.
- **Recount of the 26:** 23 distinct term-list names, plus Bahan, H. Dirksen Bauman and Mitnick. The names match the payload and none is invented.
- **What breaks it:**
  - Steve Dangermond and Chris Keane ("refined and advanced the work through their diligent and artful preparation of this document") and Bruce Dunlop are left out, while Mitnick, credited in the same paragraph, is in. No cell records why.
  - One `role='contributor'` covers both the people the document calls its true authors and the acknowledged professionals. A reader of the table cannot tell the Co-1 co-producers from the rest.
- **Byline:** the payload never says "by Hansel Bauman". Page 1 carries "© Hansel Bauman Architect"; page 3 says "written and compiled by a (hearing) architect", unnamed; a later passage says "compiled by hearing architects", plural. `co1_provenance` calls him "the author on the title page", which is an inference from a copyright line.
- **Position clash:** author row 615 and contributor row 616 both have `position=1`.
- **Is co-1 warranted by its own words:** yes; see "What held".

### 7. LOW. REF-01247's `mismatch_note` says older people who lose their hearing late "are named" in the guide; a search of the payload finds no such words (S2-mismatch-note-vs-payload)
- **Row:** `evidence_population_match` `session_2026-12-26-resea-REF-01247-DEAF`.
- **Command:** `grep -n -i -E 'late.deaf|elder|older' R/7b7cc0cc4e88baa0-full-text.txt` returns nothing.
- **The other half holds:** "DeafBlind" is named at text lines 844 to 848 and 942.
- **Limit of my search:** one pattern, not a full read. A different wording, for example "lose their hearing", was not tried.

### 8. LOW. Row 7691 links the standards' 30 % to BLIND as a measured finding of this study (L5-population)
- **Row:** 7691, `claimed_value=30`, `comparator='='`, `root_type=measurement_primary`, `root_ref_id=REF-00530`, `echo_of` NULL.
- **Quote:** "The present requirement of 30% would provide easily visible elements for people with a LogMAR visual acuity ≤0.35, which are those in the mild or no vision impairment categories."
- **What breaks it:**
  - The 30 is the standards' figure, not a measurement. OD-177 to OD-182 say a figure taken from a rule is recorded with the rule named in the row.
  - The lens link's `basis_text` is "mild or no vision impairment", which are the people for whom 30 % is enough. It is the warrant for linking the figure to BLIND.
- **Same shape:** 7782, Legge's 30 % for reading speed, sits on parameter 8 with comparator `>=` and a BLIND link by context.

### 9. LOW. The age range "22 to 87" is written flat into 16 settings; the payload contradicts itself and the rows do not say so (L2-fidelity)
- **Payload:** text line 392, "range 22-83 years"; the table carries both 83 and 87.
- **Rows:** the settings of 7683 to 7692 and others, and REF-00530's `study_population`.
- **Partial credit:** the grade note says "in its table". No cell records that the prose says 83.

### 10. LOW. A third new term and a direction were written after the last reading (S4-sequence)
- **Row:** TERM-575 "Casual Seating", `created_at` 10:20. The brief names only TERM-573 and TERM-574.
- **Timing:** the commit that sent rows to the second readers is 10:17; the migration is 10:23.
- **Also:** the three new names are cased three ways: "conversation nodes", "Visual connection", "Casual Seating".

### 11. LOW. REF-01247 is `verification_status=VERIFIED` with `metadata_quality=GREY` and `grey_flag=0`, on a working draft (L4-tier)
- **Payload, page 1:** "Working Draft, 11 August 2010"; the section "Deaf Ways of Being" is "(not included at this printing)".
- **Gap in the record:** `pub_year_note` is empty; nothing in the row says it is a draft filed as a zoning exhibit ("EXHIBIT NO.36D" on the page, `Exhibit95.pdf` in the URL).

### 12. LOW (part B). Migration `data_20261226095200` updates publisher, ISSN and article number on REF-01243 and REF-01244; I did not diff them against a logged payload
- Reported as unverified, not as wrong.

## Part B, migration by migration

| Migration | Read | Verdict |
|---|---|---|
| `data_20261226095113` | whole | Holds. Eleven disposition updates and the pass close. The REJECTED disposition of finding 1050 is the one finding 3 reopens. |
| `data_20261226095200` | in part (statement kinds and both `evidence_sources` updates) | Not shown wrong; bibliographic fields undiffed (finding 12). Gap rows not read. |
| `data_20261226095112` | in part, through `cond.py` and the rows it produced | Does not hold as written: relations 989 and 1007 (finding 4), one-way ties (finding 5). |
| `data_20261226091017` | statement counts only | **Not read.** No verdict. |
| `data_20261226091041` | statement counts only | **Not read.** No verdict. |

Condition rows in `data_20261226095112` that I read and found right against the quotes held in the database:
- 7667, ADA 405.2 exception;
- 7668, the step ramp of the Livable Housing standard;
- 7672 to 7674, Korean sports-wheelchair doors;
- 7675 to 7681, reading distance tied to letter height, the right way round;
- 7666, 7669, 7671.

I did not open the saved source texts for any of them. Run 23's and run 22's `qc-report.md` and `answers_compared.txt`, and run 22's `spot-repairs.jsonl` beyond its two flag edits, were not read.

## Not reached

- `[NULL: alias types and term adjudications (29 and 33 rows) — not examined]`
- `[NULL: topic links, GAP rows of this session and the note on GAP-418 — not examined]`
- `[NULL: candidates and locators of this session (18 rows) — not examined]`
- `[NULL: notes on searches 654 to 662 — only results_found was checked; findings_note not read]`
- `[NULL: basis of the group links of 7686, 7687, 7710, 7712, 7784, 7785, 7786 and D/work/links.py — only 7686 and 7687 seen, where a context link was retired for a study_participants link; the others not examined]`
- `[NULL: REF-00985 rows against its payload beyond quote presence — not examined]`
- `[NULL: read_*_out.json and reader-faults.md — not read]`
- `[NULL: reasons on context links — not examined]`

## What held

- **Quotes.** All 124 `claim_text` cells of this session, the four retired rows included, stand in their payloads after whitespace and ligature folding. Every qualitative `claimed_value` is a substring of its quote. All 30 relation quotes stand in their payloads.
- **Co-1 for REF-01247.** Warranted by its own words: "the true authors are the individuals … from the deaf and hard of hearing community"; "Gallaudet students, faculty, and staff generated its core". `co1_provenance` quotes both accurately and declines to say who is deaf.
- **The 26 contributor names.** Each is in the payload; none invented, none of the community names dropped.
- **REF-00530's six authors, volume, issue and pages.** They match the Crossref payload logged this session.
- **Search counts.** `results_found` on 654 to 661 equals the count of results in each saved list (17, 10, 19, 10, 17, 14, 10, 17). The admitting search 655's saved list contains the fetched URL.
- **Direction of quantity 14.** The payload, PDF page 82 (printed 86), says "spaces should be acoustically quiet with a minimum of background noise"; the stored quote and page are right.
- **CONF-0011.** Rows 7734 and 7735 against 799 say what the conflict says they say.
- **Shown values.** Value, unit, mark and state are identical between 29 and 42, 40 and 46, and 41 and 47 in the database. Findings 1 to 3 say why that is not reassuring.
- **The scale note.** Michelson, not reflectance points, is correct against payload lines 308 and 334.
- **The 65 % conclusion.** It is carried by extraction 391.

```json adversarial-findings
[
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-00530",
   "claim_attacked": "REF-00530 is rightly tier 3 lower_control beside REF-01244 at tier 1 high_control",
   "method": "read the methods of the payload (concurrent control group, power calculation, method of limits, identical lighting) against tier-system.md line 19 and against REF-01244's own grade row, which records a historical comparison group",
   "artefact": "retrieval-log/session_2026-12-16-research-lrv-contrast/8762e118792f2a59-full-text.txt", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "specifications", "subject_key": "46",
   "claim_attacked": "the answer on visual contrast was worked out again so that it accounts for every figure held, and it is right that no shown value differs",
   "method": "listed the role and exclusion_reason of every REF-00530 figure on specifications 46 and 47; all are excluded as findings, including three whose quotes assert a value (is indicated, is needed)",
   "artefact": "scratchpad/session_2026-12-26-research-run-24-contrast-and-usa-en/work/answers_compared.txt lines 5-6", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "specifications", "subject_key": "42",
   "claim_attacked": "has_unverified_sources may be set to 0 by hand on 42 because no source the answer rests on is unverified",
   "method": "joined the conditioning links of specification 42 to evidence_sources.verification_status; extractions 44 (REF-01002) and 83 (REF-01019) are conditioning figures of UNVERIFIED sources",
   "artefact": "scratchpad/session_2026-12-26-research-run-24-contrast-and-usa-en/spot-repairs.jsonl line 1", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S4-sequence", "subject_table": "specification_extraction_links", "subject_key": "42/44, 42/83",
   "claim_attacked": "nothing was consumed by a determination before it was verified",
   "method": "read extraction_status of the conditioning rows of specification 42; 44 and 83 are preliminary. Also TERM-575 was minted at 10:20, after the 10:17 commit that sent rows to the second readers, and is not named in the brief",
   "artefact": "scripts/migrations/data_20261226102342_2026-12-26-research-run-24-contrast-and-usa-en.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "989, 1007",
   "claim_attacked": "run 23's condition ties carry a judged stated cell that is true of the quote",
   "method": "read cond.py, which sets stated by claim type, then compared each named tie's quote with the condition it points at; neither quote contains 1,50 m",
   "artefact": "scratchpad/session_2026-12-26-research-run-23-contrast-and-listening/work/cond.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "994, 995, 996",
   "claim_attacked": "each tie of run 23 is the right way round",
   "method": "checked for a reverse relation from the paired depth rows 2604, 2606, 2608; none exists, so they stay unconditioned claims though their own settings state the pairing",
   "artefact": "scripts/migrations/data_20261226095112_2026-12-26-research-run-23-contrast-and-listening.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "evidence_source_authors", "subject_key": "REF-01247",
   "claim_attacked": "the byline and the 26 credited contributors are right",
   "method": "recounted the acknowledgements page: 23 distinct term-list names plus Bahan, H. Dirksen Bauman and Mitnick are stored; Dangermond, Keane and Dunlop of the same paragraph are not; one role covers community authors and acknowledged professionals; the byline is read from a copyright notice",
   "artefact": "retrieval-log/session_2026-12-26-research-run-24-contrast-and-usa-en/7b7cc0cc4e88baa0-full-text.txt PDF pages 1 and 3", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01247-DEAF",
   "claim_attacked": "older people who lose their hearing late are named in the guide",
   "method": "grep -i -E 'late.deaf|elder|older' over the full text returned nothing; DeafBlind is named. One pattern only, not a full read",
   "artefact": "retrieval-log/session_2026-12-26-research-run-24-contrast-and-usa-en/7b7cc0cc4e88baa0-full-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L5-population", "subject_table": "extraction_lens_links", "subject_key": "7691",
   "claim_attacked": "REF-00530's percentages are linked to the right people",
   "method": "read the basis_text of each lens link; 7691 links the standards' 30 % to BLIND on the words 'mild or no vision impairment' and records it as this study's primary measurement with no echo_of",
   "artefact": "retrieval-log/session_2026-12-16-research-lrv-contrast/8762e118792f2a59-full-text.txt section 5.2", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "7683",
   "claim_attacked": "the settings of REF-00530 state the participants' ages as the source does",
   "method": "compared 'aged 22 to 87' with text line 392, 'range 22-83 years'; the table carries 87, the prose 83, and the settings record neither the conflict nor its source",
   "artefact": "retrieval-log/session_2026-12-16-research-lrv-contrast/8762e118792f2a59-full-text.txt line 392", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01247",
   "claim_attacked": "co-1 is warranted by the source's own words",
   "method": "read the acknowledgements page and the preface against co1_provenance; both quotes are verbatim and the cell declines to say who is deaf",
   "artefact": "retrieval-log/session_2026-12-26-research-run-24-contrast-and-usa-en/7b7cc0cc4e88baa0-full-text.txt PDF pages 3 and 8", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "source_value_extractions", "subject_key": "all 124 rows of the session",
   "claim_attacked": "every quote and relation quote of this run stands in its saved payload",
   "method": "whitespace- and ligature-folded substring test of 124 claim_text cells and 30 relation quotes against the three full-text files; none missing",
   "artefact": "retrieval-log/session_2026-12-26-research-run-24-contrast-and-usa-en/7b7cc0cc4e88baa0-full-text.txt and the two older full-text files", "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": "convergence_sources", "subject_key": "46, 47",
   "claim_attacked": "REF-00530's several percentages, all from one set of 28 raters, are not counted as several witnesses",
   "method": "read the convergence rationale of 46 and 47, which names REF-00530 once as a supporting source; the figure rows are all excluded, so none is counted twice",
   "artefact": "scratchpad/session_2026-12-26-research-run-24-contrast-and-usa-en/work/answers_compared.txt lines 5-6", "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "7692",
   "claim_attacked": "the harm the contrast study reports reached a row",
   "method": "checked that the sentence saying 30 % leaves people with severe vision impairment at 'Poorly visible' is held with harm_finding=1 and an insufficient relation (1008) to the standard",
   "artefact": "retrieval-log/session_2026-12-16-research-lrv-contrast/8762e118792f2a59-full-text.txt section 5.2", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "654-661",
   "claim_attacked": "results_found on each search equals the saved result list",
   "method": "counted title-and-url objects in each saved list and compared with results_found; all eight agree. Zero-yield classification was not in play, since no search returned nothing",
   "artefact": "retrieval-log/session_2026-12-26-research-run-24-contrast-and-usa-en/manifest.jsonl and the eight saved lists it names", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": null, "subject_key": null,
   "claim_attacked": "no recorded sentence says that more noise serves any group better (direction of quantity 14)",
   "method": "Not reached: I confirmed the positive quote on PDF page 82 but ran no search of the corpus for a contrary sentence, so the absence is untested",
   "artefact": null, "verdict": "NOT-ATTACKED"}
]
```