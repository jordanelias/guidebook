# Critic's report: research run 26

Subject: commit 17244a62 (HEAD), read-only against `/home/user/guidebook/data/guidebook.db`. Part A was done in full for the governing lists and by tally plus a sample for the excluded ones. Part B was not reached. Part C was reached only for the two admissions, R1, the answers comparison, the `same_case_as` question and the spot repairs. The unreached list is at the end.

## Findings, worst first

### 1. HIGH — The live door-width answer for mobility (specs 94, 95, 96; the same in retired 33–35 and 83–85) stores a ceiling of 900 mm that no source states
- **Artefact:** `specifications` 94/95/96, `value_min=900.0, value_max=900.0`; `specification_extraction_links` role `governing`, extraction 7509.
- **Claim:** door clear width for MOB / A-REACH / d465 is 900 mm, marked ● and `stated`.
- **What breaks it:** the only figure reaching 900 is extraction 7509 (REF-01156). Its whole `claim_text` is `0,9 m`, comparator `=`, setting "door of a toilet … measured in the drawing". The `=` became both floor and ceiling.
- The parameter's direction is `higher_is_better`. A figure in the same governing list, 4154 (REF-00468), says: "wider doors are better for accessibility and there is no need to put an upper limit on the size of doors in regulations at this time".
- The other two numeric governing figures are floors: 216 (`>= 860 mm`) and 1488 (`>= 83 cm`). So the list contradicts its own stored maximum.
- The words of 7509 name no door, no group and no recommendation; everything that makes it a door-width claim sits in `setting`. The run's own brief concedes "the answer of 900 mm is for the door of a toilet", yet it is shown as the general answer.
- `answers_compared.txt` reports these three as unchanged in shown value, so the fault was carried from run 22 through run 25 into run 26.
- **Command:** `select specification_id,value_min,value_max from specifications where specification_id in (33,34,35,83,84,85,94,95,96)`; `select comparator,claimed_value,claim_text,setting from source_value_extractions where extraction_id in (7509,4154,216,1488)`.

### 2. HIGH — Tier-3 sources are excluded with a reason that names three causes and commits to none
- **Artefact:** `specification_extraction_links.exclusion_reason` on specs 94–100, emitted by `scripts/assess/assess_cell.py:708`.
- **Claim:** "REF-… is not in the governing set: it was disqualified on tier, verification or supersession before the value was reached".
- **What breaks it:** the identical sentence is written for REF-01251 (tier 3 grey, `VERIFIED`, admitted this run), REF-01126 (tier 3 clinical), REF-01008 and REF-01005 (tier 3 grey), and for the tier 5–6 regulatory sources. For REF-01251 two of the three causes are false on their face (verified today, superseded by nothing), and the cell does not say which one applied.
- **Figures kept out this way from the MOB cells:**
  - 693 (REF-01126, clinical): `lichte Durchgangsbreite von 90 cm`, entrance door.
  - 688 (REF-01126): `Rampe Neigung max. 6 %`.
  - 8238 / 8253 / 8267 (REF-01251): "Ideally the door opening should be 900mm wide"; "clear opening width of 900mm".
  - 8201 (REF-01251): "the gradient should ideally not be steeper than 1:20".
- Their place is taken by a drawing dimension (finding 1) and an advocacy demand (finding 4). Whether tier 3 should yield to tier 2 is doctrine; that the recorded reason cannot be checked against the row is fact.
- **Command:** `select distinct x.ref_id, s.tier from specification_extraction_links l join source_value_extractions x using(extraction_id) join evidence_sources s using(ref_id) where l.specification_id=94 and l.exclusion_reason like '%disqualified on tier%' and s.tier<=3`.

### 3. MEDIUM — Figures whose recorded root is a regulation govern at T2 with the full-strength mark
- **Artefact:** `source_value_extractions` 1464, 1488 (`root_ref_id='REF-01037'`, tier 6 `code`); 101, 7502 (`echo_of='Orden VIV/561/2010, art. 14.1 b)'`).
- **Claim:** the ramp answers 97, 98, 100 are `tier_basis='T2'`, marker ●, with the `%` notation `max_mark: stated`.
- **What breaks it:** the only governing figure that states 5 % as a percentage is 1464, `La pente doit être inférieure ou égale à 5 %`. Its own note says the French rule "has the same 5 %" (critic pass 27, finding 567).
- In spec 98 (A-REACH), three of the four governing figures (101, 1464, 7502) are restated regulation; the fourth is finding 4's demand.
- The same engine excludes `finding` rows because "it only repeats a rule (DIN 18040-2), so it supplies no direction". A claim that repeats a rule gets through at T2; a finding that repeats one does not.
- Door width carries the same shape in 1488 (83 cm, same root).
- **Command:** `select extraction_id,ref_id,root_ref_id,echo_of from source_value_extractions where extraction_id in (101,1464,1488,7502)`.

### 4. MEDIUM — The effort answer for ramp slope (spec 99, A-EFFORT, 5 %) rests on one consultation demand
- **Artefact:** spec 99 `value_notations` (`%` … `max_mark: converted`); governing extraction 94 (REF-01025).
- **Claim:** 5 % ● for people limited by effort.
- **What breaks it:** the other governing figures in that cell are 1:10, 1:10, 1:12, 8 % and two qualitative rows, so 5 % is the conversion of 94's `1:20` alone.
- Row 94's own note reads "A REQUESTED STANDARD (an advocacy demand), not a code value and not a measurement", and adds that 1:20 is also the Swedish general advice (REF-01024).
- The source is the reply of FUB, an organisation of people with intellectual disability. All four of its lens links (MOB, d465, A-EFFORT, A-REACH) have `basis_text` of one word, `rullstolen`.
- I did not open the Swedish payload to see what the sentence around `rullstolen` says; that part is unverified.
- **Command:** `select identity_code,icf_code,needs_code,basis,basis_text from v_live_lens_links where extraction_id=94`.

### 5. MEDIUM — The hand-zeroed `has_unverified_sources` on 97 and 99 is true of the governing rows only; skimmed rows are attached to live answer 97
- **Artefact:** `scratchpad/session_2026-12-26-research-run-26-deaf-and-mobility/spot-repairs.jsonl` lines 2–3; `specification_extraction_links` spec 97, role `conditioning`.
- **Claim:** "no source that governs the value is unverified".
- **What holds:** every governing extraction of 97–100 is `verified` and every governing source is `VERIFIED` (0 exceptions).
- **What does not:** spec 97 carries as `conditioning` four rows that are `skim` / `preliminary` — 12 (REF-00983), 44 (REF-01002, value `20 ft`), 46 (REF-00979), 50 (REF-01004) — and four more that are `preliminary` (83, 125, 128, 129).
- The same engine excludes skimmed claims from the same sources (45, 51) with "a skimmed figure is not publishable (owner ruling 2026-10-09)". The ruling is applied to a skimmed claim and not to a skimmed condition from the same paper.
- The repair's own text says the flag "stood emptied by hand on the answer before", so this is a hand edit that recurs on every recompute.
- **Command:** `select x.extraction_id,x.extraction_method,x.extraction_status from specification_extraction_links l join source_value_extractions x using(extraction_id) where specification_id=97 and role='conditioning' and (extraction_method<>'full-read' or extraction_status<>'verified')`.

### 6. LOW — Governing figures on ramp slope that are another quantity or carry a condition
- 4552 (REF-01203): "for platform ramps, the maximum gradient allowed should be 8%" — a movable boarding ramp from platform into train, governing building ramp slope in 97, 99, 100.
- 1848 and 1849 (REF-01161): `Stigningsforhold 1:12 og 1:10 kan anvendes innenfor 100 cm høydeendring` — conditional on a height change, filed as `claim` and governing, where like-conditioned figures of REF-00139 are `conditioning`.
- 1848 also duplicates 1847's 1:10.
- None sets the shown value today; each would if the 5 % figures fell.

### 7. LOW — REF-01250's stored record leaves out what the logged payload states, and one name is not as the payload has it
- **Artefact:** `evidence_sources` REF-01250; `retrieval-log/session_2026-12-26-research-run-26-deaf-and-mobility/488eb340804cb57f.html` lines 97–109 and 1357.
- The payload gives `citation_journal_title … International journal of audiology` and "Int J Audiol. 2015 Sep 2;54(10):682–690". Stored `journal_name`, `volume`, `issue`, `pages_start`, `pages_end` and `pmcid` are all NULL, though the URL is the PMC page.
- Stored given name `Jörg M.`; the payload has `J(x004E7)rg M Buchholz`, a garbled character. The `ö` does not come from this payload.
- Search 668's `findings_note` calls it "a study of 2016"; the stored year is 2015, which matches the payload.
- All four authors and their order match the payload. Nothing is invented; fields are empty.

## What was attacked and held

- **Completeness of the lists (A):** for every one of specs 29–39 and 90–100, every `source_value_extractions` row of the parameter that was live when the spec was created is in its list, and no row of another parameter is. Zero missing, zero foreign, over 235 / 136 / 258 / 153 linked rows per spec.
- **Lens exclusions (A):** the four rows excluded from MOB cell 94 as "not stated in this cell's lens" (1658, 5354, 5411, 5412) carry only BLIND / A-NOSIGHT links. The exclusion is true.
- **Blind door width (37–39, 91–93):** 5411 "A minimum of 1.2m is recommended" for an external door with guide dog or helper. Quantity, group and side hold. It is an external-door figure shown as door width generally.
- **Walking cell (36, 90):** ○ and `regulatory_stratum_only=1` agree with four governing sources at tiers 5–6. I did not open the page image behind 988 (`≥90`, read from a drawing).
- **"No shown value, mark or state differs":** `value_min`, `value_max`, `value_unit`, `marker`, `state` and `value_notations` of 79–89 and 90–100 are identical pairwise in the DB.
- **No `same_case_as` for 1200 mm:** 8111 (REF-00991) is an entrance leading straight outdoors, from a tier 6 code. It is not the same case as a toilet door. The statement holds, and it is the same fact as finding 1.
- **REF-01250 at tier 1, `clinical`, `high_control`:** within-subject, "The order of testing of the two environments … was counterbalanced across participants", 46 listeners, 28 with sensorineural loss. The control grade holds. That 18 of the 46 have normal hearing, and that the paper tests a speech test and not a room, I did not carry into its population grades or extractions.
- **REF-01251 as `grey`, tier 3:** a city council's occupational therapy service is not a professional body, so not Co-2. The corporate author is stored as such. It holds, though it was surfaced by a `co2` search.
- **R1:** both admission topics had English `co1` (2026-12-25), `sr_meta`, `standard_eb` and `co2` searches stamped 13:03–13:05, before the admissions at 13:07. This is by `created_at` only; I did not open the search artefacts or test whether ten results were really screened in each.

## Not reached — say so, do not read as clean

- **Part B entirely:** run 25's three migrations, its `spot-repairs.jsonl`, `qc-report.md`, `qc_apply.py`, `answers_compared_d.txt`.
- **Part C, cells nobody else read:** the 32 `term_aliases`, 34 `term_adjudications`, 16 `extraction_relations` (`stated`, `to_kind`), TERM-585 to TERM-588, topic links, the two new gaps, the notes on GAP-1217, population grades, reasons and connection sources on context links.
- **Candidate 911** and its claim that a 2024 paper is the reviewed article of REF-01194 — the note was seen truncated only. REF-01194 is a 2017 German conference paper with no DOI stored.
- The second-reader files; the ten preliminary lift rows; REF-00991's translations and its extractions against the Japanese text; REF-01251's page images; the translation spot repair (row 4295).
- The excluded lists were tallied by reason and sampled by listing; no excluded figure was re-read against its payload.
- `adversarial_findings` holds 0 rows for this session; this pass is not yet recorded.

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "specifications", "subject_key": "94",
   "claim_attacked": "door clear width for MOB, A-REACH and d465 (specs 94, 95, 96) is 900 mm as both least and most",
   "method": "read every governing claim_text; the 900 comes from extraction 7509 whose text is only '0,9 m', a toilet-door dimension measured in a drawing with comparator '=', while governing extraction 4154 says there is no need for an upper limit and the other numeric figures are floors",
   "artefact": "data/guidebook.db specifications 94-96 and source_value_extractions 7509, 4154, 216, 1488", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L4-tier", "subject_table": "specification_extraction_links", "subject_key": "94",
   "claim_attacked": "REF-01251, REF-01126, REF-01008 and REF-01005 were left out because they were 'disqualified on tier, verification or supersession'",
   "method": "joined excluded rows to evidence_sources; these are tier 3 sources, REF-01251 verified today and superseded by nothing, and the reason cell names three causes without saying which applied",
   "artefact": "scripts/assess/assess_cell.py line 708 and exclusion_reason on specs 94-100", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "1464",
   "claim_attacked": "the 5 % ramp answer (specs 97, 98, 100) stands on T2 evidence at full strength",
   "method": "read root_ref_id and echo_of of the governing rows: 1464 and 1488 are rooted in REF-01037 (tier 6 code), 101 and 7502 echo Orden VIV/561/2010; three of four governing figures in spec 98 restate a regulation, while findings that repeat a rule are excluded for that reason",
   "artefact": "data/guidebook.db source_value_extractions 101, 1464, 1488, 7502", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L5-population", "subject_table": "specifications", "subject_key": "99",
   "claim_attacked": "5 % is the ramp slope answer for people limited by effort (A-EFFORT)",
   "method": "listed the governing figures of spec 99: 5 % is the conversion of extraction 94 alone, a consultation demand by an organisation of people with intellectual disability whose own note calls it an advocacy demand and not a measurement, lens-linked on the single word 'rullstolen'; the Swedish payload was not opened",
   "artefact": "data/guidebook.db source_value_extractions 94 and v_live_lens_links", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "specifications", "subject_key": "97",
   "claim_attacked": "has_unverified_sources may be set to 0 by hand on specs 97 and 99 because no source that governs the value is unverified",
   "method": "checked status of every governing and conditioning row: governing rows are all verified, but spec 97 carries four skim/preliminary and four preliminary rows as conditioning, while skimmed claims of the same sources are excluded as not publishable",
   "artefact": "scratchpad/session_2026-12-26-research-run-26-deaf-and-mobility/spot-repairs.jsonl lines 2-3", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "4552",
   "claim_attacked": "every governing figure of ramp slope is a building ramp slope stated without condition",
   "method": "read the claim texts: 4552 is a movable platform-to-train boarding ramp; 1848 and 1849 hold only within 100 cm of height change and 1848 repeats 1847",
   "artefact": "data/guidebook.db specification_extraction_links specs 97, 99, 100", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "evidence_sources", "subject_key": "REF-01250",
   "claim_attacked": "REF-01250's stored bibliographic fields are those of the logged payload",
   "method": "diffed the stored row and evidence_source_authors against citation meta tags and the citation line of the payload: four authors and year match; journal, volume, issue, pages and pmcid are NULL though the payload states them; given name 'Jörg' is not as the payload's garbled 'J(x004E7)rg'",
   "artefact": "retrieval-log/session_2026-12-26-research-run-26-deaf-and-mobility/488eb340804cb57f.html lines 97-109 and 1357", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01250",
   "claim_attacked": "REF-01250 holds tier 1, clinical, high_control and REF-01251 holds grey, tier 3",
   "method": "read the methods of the full text: within-subject, order counterbalanced, 46 listeners of whom 28 with hearing loss; REF-01251 is a council occupational therapy service's guide, not a professional body's, stored with a corporate author",
   "artefact": "retrieval-log/session_2026-12-26-research-run-26-deaf-and-mobility/488eb340804cb57f-full-text.txt lines 101 and 176", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "specification_extraction_links", "subject_key": "29-39,90-100",
   "claim_attacked": "no figure held for the parameter is missing from a list, and the lens exclusions are true",
   "method": "for each of the 22 specifications compared the linked set with every source_value_extractions row of the parameter live at the specification's creation (0 missing, 0 foreign) and read the lens links of the four rows excluded from cell 94 on lens",
   "artefact": "data/guidebook.db specification_extraction_links", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "search_executions", "subject_key": "665-672",
   "claim_attacked": "R1 was kept: each admission's topic had English co1, sr_meta, standard_eb and co2 searches before the admission",
   "method": "compared created_at of the searches per slug and kind with created_at of search_admissions for REF-01250 and REF-01251; all four kinds precede 13:07; timestamps only, the search artefacts were not opened",
   "artefact": "data/guidebook.db search_executions and search_admissions", "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": "specifications", "subject_key": "90-100",
   "claim_attacked": "no shown value, mark or state differs between answers 79-89 and 90-100, and no same_case_as was owed for the 1200 mm entrance figure",
   "method": "compared value_min, value_max, unit, marker, state and notations pairwise in the database and read extraction 8111 against the 900 mm answer's source; harm_finding cells of this run's rows were not read",
   "artefact": "scratchpad/session_2026-12-26-research-run-26-deaf-and-mobility/work/answers_compared.txt", "verdict": "SURVIVED"},
  {"lens": "L7-recognition", "subject_table": "specifications", "subject_key": "94",
   "claim_attacked": "a wheelchair user would recognise 'door width: 900 mm, no wider' as what the sources say for them",
   "method": "not attacked separately; the factual half is finding 1 (the sources in the same list say wider is better and set no upper limit), and whether the rendered page shows the stored maximum as a ceiling was not checked because render code is out of scope",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "665-672",
   "claim_attacked": "the six zero-admission searches of this run are genuine absences and not query-shape failures",
   "method": "not reached in the time given; only the query texts, counts and notes of searches 665 to 672 were read, and no search was re-run because the brief rules out web search",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": null, "subject_key": null,
   "claim_attacked": "recorded mismatch notes of this run and of run 25's repairs are true against their payloads",
   "method": "not reached: part B (run 25's migrations, spot repairs and qc report) and the mismatch notes of this run's rows were not opened before the time ran out",
   "artefact": null, "verdict": "NOT-ATTACKED"}
]
```
