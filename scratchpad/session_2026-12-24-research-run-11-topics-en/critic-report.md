Adversarial pass on research run 11 (commit af7e9fb, session `session_2026-12-24-research-run-11-topics-en`) and on run 10's repairs. Read-only; nothing was written. Findings are ranked worst first, each reported once.

Paths below are relative to `/home/user/guidebook`. `S` = `session_2026-12-24-research-run-11-topics-en`. Queries ran against `data/guidebook.db` opened `mode=ro`.

## SUBJECT ONE: run 11

### 1. HIGH. A required braille provision is stored as a quote cut mid-word, in the run that closed the gap about cut quotes
- **Row:** extraction 3427 (REF-01031, item 9.다.(3)), preliminary, linked BLIND / b210 / A-NOSIGHT as `named_in_text`.
- **Stored:** `claim_text` = `조작설비의 형태는 버튼식으로 하되, 시각장애인 등이 감지할 수 있도`; `claimed_value` = `조작설비의 형태는 버튼식으로 하되`.
- **Source** (`retrieval-log/session_2026-10-01-research-batch-23/b71c64f1a9b3125f-text.txt`, lines 236 to 239): `…감지할 수 있도록 층수 등을 점자로 표시하여야 한다.`
- **Failure:** the duty itself (floor numbers in braille, "shall") is in neither quote nor value. It survives only as an English paraphrase in `setting` ("the sentence runs on over the page: the floor and so on in braille").
- **Contradiction:** the same migration sets GAP-090 to CLOSED-FIXED with "The check never needed a cut quote" and retires rows 209, 215, 389, 399 and 400 for exactly this defect.
- **Marked reviewed:** translation 2673 for this cut quote has `status=reviewed`.
- **Second reader:** part 1 `missed` said of this item "No row for this item"; the row written in answer is the cut one.
- **Command:** `select claim_text, claimed_value, setting from source_value_extractions where extraction_id=3427`, and `sed -n 236,239p` on the text.

### 2. MEDIUM. Provisions the second readers named as missed are still in no row, under a scan that says "read whole"
Scan 214 has `open_pass_done=1`. Each item below was listed under `missed` in `scratchpad/S/work/review_part_{1,2,3}_out.json` and has zero keyword hits in the claim text, setting, notes or value of any REF-01031 row:
- **4.가.(3):** `바닥재의 색상만을 다르게 할 수 있다` (colour alone in an existing underground car park).
- **16.나.(3):** `부착식으로 설치할 수 있다` (stuck-on tactile blocks).
- **18:** `시각 및 청각 장애인 경보ㆍ피난 설비는 「소방시설 설치 및 관리에 관한 법률」에 따른다`.
- **20.나.(1):** `휠체어사용자를 위한 관람석은 이동식 좌석 또는 접이식 좌석을 사용하여 마련하여야 한다` (required).
- **27.나.(1):** nursing place with changing table and washbasin (required).
- **27.나.(3):** folding changing table.
- **10.나.(2):** `바닥판은 얇게 할 수 있다`.

Measures the second reader took from the drawings also have no row:
- Toilet rail 0.3 m from the back wall and 0.6 m long.
- Urinal rail 0.3 m.
- Shower tap at 1 m and rail 0.35 m from the corner.
- GAP-916 covers these only as "measures drawn and not written at toilets and showers"; of them it names only the 0.8 m door.

The scan note says "The drawings it refers to are not in the text", yet the second reader read them from the PDF.

REF-01186 and REF-01185, same defect:
- **Summary self-report, REF-01186** (figures 1 to 3, checked by me on the images): wheelchair users 8 severe and 2 impossible; rollator users 1 no problem, 6 minor, 3 severe; no aid 3 no problem, 7 minor. No row holds it.
- **REF-01186, PDF p. 13:** "we cannot take for granted the widespread reasoning that if environments are accessible to those using a wheelchair they will also be so to others" is in CON-0049 only, not in a row.
- **REF-01185, appendix:** the Traffic Light audit tool has no row.

### 3. MEDIUM. One observation is stored as three separate harms on three dimensions
- **Rows:** 3114, 3115, 3116 (wheelchair users) and 3139, 3140, 3141 (rollator users), all REF-01186.
- **Source:** the paper has one bar, "Legroom beneath kitchen counter", for "60 cm depth, 80 cm width, 72cm height".
- **Stored:** the same counts (for example "4 no problem, 3 minor, 3 severe") are written under knee and toe clearance depth, width and height, each `harm_finding=1`, each with its own `insufficient` relation (446 to 448, 470 to 472, `stated=inferred`) to "60 cm deep", "80 cm wide", "72 cm high".
- **Failure:** the only words the paper gives on which dimension failed are "bumped into the sides of the legroom" (Table V), which is width. Depth and height are recorded as observed-insufficient on nothing, and the six rows are not tied to each other.
- **Command:** `select * from extraction_relations where from_extraction_id in (3114,3115,3116,3139,3140,3141)`.

### 4. MEDIUM. The British position statement's figures are linked to deaf people as "context" only, which the schema reads as thin
- **Rows:** 3090 (35 dB), 3092 and 3093 (0.4 s), REF-01185. Their DEAF / b230 / A-NOSOUND links are `basis=context` with `connection_ref_id` NULL. Only 3094 is `named_in_text`.
- **Rule:** `governance/tier-system.md` line 73 defines thin as "a contextual lens link with no `extraction_lens_links.connection_ref_id`".
- **Source, p. 1:** "The document sets out the acoustic standards … intended to support inclusive education for deaf CYP" and "In this document the term 'deaf' denotes all levels and types of deafness."
- **Failure:** the document names its group for every standard in it; the rows say it does not.

### 5. MEDIUM. Reach rows drop the test condition that made the result a best case
- **Source** (`retrieval-log/S/56452fb0e3a3e91e-full-text.txt`, PDF p. 7): "Objects placed in the wall cupboards and base units were positioned at the very front of the shelves."
- **Rows:** 3117 to 3126, 3137, 3138. Settings say only "30 cm deep".
- **Failure:** six of ten wheelchair users could not reach 165 cm even with the object at the front edge. A reader of the row cannot know that.
- **Second readers:** not raised.

### 6. MEDIUM. "Nothing found" is asserted on titles the run never opened
- **Claims:** exec 510 "No work by disabled people on stairs"; exec 516 "none on stairs or thresholds"; GAP-918 "four searches listed no work on stairs made by disabled people".
- **Artefacts:** `f3ead46831259801.json` and `c524bebbd339ecef.json` hold title and URL only.
- **Left unstaged, no candidate row, no reason:**
  - pearl.plymouth.ac.uk "The shops were only made for…"
  - Sustrans "Disabled Citizens' Inquiry"
  - Newcastle thesis (Rodger)
  - Lancaster (Bonehill, von Benzon, Shaw 2020)
  - King's College London "Co-producing research with SARRE"
  - HSE "high-rise-residents-disabilities.pdf"
  - openspace "Changes in level of footways and footpaths"
- **Stored counts:** `results_screened` equals `results_found` on both; `absence_class` is NULL.
- **Hedge:** GAP-918 ends "Thin, not proven absent"; the two search notes do not hedge.

### 7. MEDIUM. Candidate notes carry figures whose named artefact does not exist in the commit
- **Rows:** candidates 652, 656, 659, 660, 661, 663. Each cites "the search tool's written answer (in the session's transcript, not in the saved list)".
- **Figures and claims carried:** 32 to 50 mm; 13 and 14 adults, 107 cm; 11, 16 and 27 mm; 1.11 s to 0.39 s; "co-researchers in every phase" with `tier_guess=1`.
- **Failure:** `git grep -l -E '1\.11 ?s|0\.39 ?s' -- transcripts scratchpad/S` returns only `commands.jsonl` and `work/sources.py`, the writer's own script. No transcript holds it.
- **Precedent:** same shape as pass 34 finding 725.

### 8. LOW. Citing works were set aside under a description that does not fit them
- **Claim (exec 520):** "The rest are on the Housing Enabler as an instrument, on moving house, on assistive technology or on daily activities."
- **Payload** (`retrieval-log/S/050c568b95f1acf5.json`), among those set aside:
  - "Home Modification Assessments for Accessibility and Aesthetics: A Rapid Review"
  - "A Social-Ecological Approach to Identify Facilitators and Barriers of Home Modifications"
  - "Successful Transition to Home Following a Spinal Cord Injury: A Resource Guide for Home Modifications"
  - "Powered mobility device use: participation and accessibility"
  - "Housing accessibility and participation among older adults with long-standing spinal cord injury"
  - "Rethinking the minimum space standard in Indonesia"
  - "Assessing housing accessibility issues for older adults in Japan"
- **Precedent:** same shape as pass 34 finding 717.
- **What held:** "None by its title tests a threshold" (see NULL list). Exec 520 has `slug` NULL.

### 9. LOW. CON-0047 drops a condition and adds a figure the annex does not state
- **Stored:** "The steeper 1:8 is allowed only up to 1 m of height and only with staff always at hand."
- **Source, item 12.나.(2):** three conditions, the first being `(가) 신축이 아닌 기존시설에 설치되는 경사로일 것` (existing buildings only, not new ones). It is dropped.
- **Also:** "which is every 9 m of length" is the project's own arithmetic. The relaxation of the approach path to 1:12 (`지형상 곤란한 경우에는 12분의 1까지`) is left out.

### 10. LOW. A harm for rollator users sits in another group's setting cell
- **Source, figure 2:** kitchen counter height for rollator users, observed 6 no problem and 4 minor; self-reported 5 and 5.
- **Stored:** no row. It appears only inside the `setting` of 3111, a row about people with no aid.
- **Also:** 3134 holds two opposite harms in one row ("Elevated shoulders" and "Slightly bending to reach down"); only the first is in the value.

### 11. LOW. BATOD settings narrow the document's scope
- **Rows:** 3090, 3093, 3094 say "classroom".
- **Source:** Section A names no room; the Context says "acoustic environments in educational contexts" for "nurseries, schools and college". "Classroom" comes from the appendix.

### 12. LOW. Two translations are marked reviewed without a reviewed pair
- **Rows:** translations 2691 (extraction 3445) and 2695 (extraction 3449).
- **Stored reason:** "Compared with the Korean in full by an instance that had not written it".
- **Failure:** neither Korean and English pair is in any `review_part_*.json`. The rows were trimmed or split after the reading (part 4 corrections on ids 3446 and 3425).

### 13. LOW. LPA is attached on the project's own inference
- **Rows:** links on 3205 and 3206 ("A second, lower rail serves people of short stature, and children; the annex gives no reason for it"), plus a PROXY population match `…REF-01031-LPA`.
- **Failure:** the annex names no such group. The link is honest about it, but it is thin by line 73 of the tier system, and a population grade now rests on it.

### 14. LOW. A topic link cites an item that does not hold what it says
- **Row:** `source_slug_links` REF-01031 to `visual-alerting-and-wayfinding-light`: "Flashing alarms and door lights for deaf people (items 18, 19)".
- **Source:** item 18 is one sentence deferring to the fire-facilities Act and has no row. The flashing alarm light is in item 13 (`비상벨설비 주변에는 점멸형태의 비상경보등`).

### 15. LOW. An older alias outside the run's subject was moved
- **Row:** `term_aliases` form 2035, "rollator", language en, created 2026-07-25.
- **Change:** migration line 600 sets `jurisdiction='DNK'` because REF-01186 uses the word.
- **Failure:** a general English word is now tagged Danish. The earlier value is not shown by the migration.

### WITHHELD-FOR-OWNER. Tier of REF-01185
- **Stored:** tier 2, `standard_eb`, national. The run's own note says "it cites no study".
- **Conflict:** `governance/tier-system.md` line 17 puts "professional-body standards" in tier 2 stream (b) as "evidence-based"; line 37 (DR-2026-07-21) puts "professional-body design guides" at tier 5.
- **Question:** which one governs a position statement resting on consultation and judgement? This is doctrinal.

### NULL: examined, nothing found
- **[NULL: the 82 bar-pairs of figures 1 to 3 against the notes of rows 3099 to 3126 and 3136 to 3141]** Every count matches the images `56452fb0e3a3e91e.p0026.png` to `p0028.png`.
- **[NULL: "verified" against the second readings]** 224 verified rows were compared by content with the four review files. All were in a `checked` list with the same value, unit, comparator, subject, harm and setting. Two exceptions, both explained by the reviewer's own part 4 corrections: 208 (setting) and 3150 (quote).
- **[NULL: translations]** 297 of 299 English texts are identical to what a reviewer was shown.
- **[NULL: recommended against required]** No row marked "recommended" lacks `할 수 있다`. No live row with `할 수 있다` lacks a recommended, exception or relaxation marker (209 is retired).
- **[NULL: in-force claim]** `e57295a5b39c5f79.html`, fetched 2026-12-24 at the law's own address, shows `[시행 2026. 7. 2.] [보건복지부령 제1166호, 2026. 4. 1.]`. `2a33f840c8e765a6.html` lists file 162950009 under that version; the manifest gives it sha256 `b71c64f1…`, the same as the stored file.
- **[NULL: REF-01186 bibliography]** Authors, title, volume, issue and pages match `d4e20bec505e1da7.json` (Crossref).
- **[NULL: candidate notes 644, 648, 650; exec 520 "none by its title tests a threshold"]** They match the payloads.
- **[NULL: three hand cells]** `spot-repairs.jsonl` matches the rows.
- **[NULL: harm flags of REF-01186 and REF-01185]** None wrong. REF-01031 has none, as a rule would.
- **[NULL: conflicts]** Run 11 wrote none.

## SUBJECT TWO: run 10's repairs (pass 34)

### 16. LOW. The second reading behind 26 "verified" marks cannot show what it read
- **Artefact:** `scratchpad/session_2026-12-24-research-run-10-australia/work/second_reader_report.json`. In full: `{"translations_read": 21, "translation_corrections": {}, "rows_read": 51, "row_errors": {}}`. No ids.
- **Effect:** on it, 26 rows (3039 to 3089) went preliminary to verified at 20:01, after `qc-report.md` had said "nobody else has read them".
- **My re-reading:** all 51 quotes are verbatim in the three texts. I read the 28 rows of REF-01178 and REF-01179 (3060 to 3089); values, clauses and settings hold against the texts.
- **Two blemishes:**
  - 3086's quote carries a stray list marker from text extraction: "fall away from the (c) building not greater than 1:40".
  - 3085's quote carries "(ii)" and the next sub-clause.

### NULL: examined, nothing found
- **[NULL: finding 726]** The population text matches lines 246 to 247 and 257 to 299 of `a6c0daf8c1fdb9c7-full-text.txt` ("committed to helping to recruit six wheelchair users each"; 8 manual and 4 powered; seven female and five male; seven with a catheter).
- **[NULL: finding 730]** The year note of REF-01179 matches `ce8c9d31f8971375.json` (online 2024-07-19, print 2025-12-02, 14(6), 1729-1751, four authors as stored).
- **[NULL: findings 721 and 728, by sample]** Harm rows 3060 to 3076 are verbatim with page references; 3081 to 3085 match clauses 3.1 to 3.3 of the standard.
- **[NULL: the eight hand cells]** All eight are in `data_20261224200123_…sql`. The other two migrations hold only dispositions and one gap.
- **[NULL: the two pages with private contact details named in `qc-report.md`]** Neither file is tracked or present; only their manifest lines exist.

## Not reached
- The 81 observed terms, adjudications and aliases of run 11, one by one.
- The five new parameters beyond their defining quotes.
- Run 10 findings 717, 719, 720, 723, 725, 732 and 733 against the texts.
- The REF-01028 rows of run 10 beyond the verbatim test.

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "3427",
   "claim_attacked": "row 3427 holds what item 9.다.(3) of the Korean annex asks of lift controls, and GAP-090 on cut quotes is closed",
   "method": "compared claim_text and claimed_value with lines 236 to 239 of the annex text; the quote stops mid-word at the page break and the braille duty is in neither cell; translation 2673 for it is marked reviewed",
   "artefact": "retrieval-log/session_2026-10-01-research-batch-23/b71c64f1a9b3125f-text.txt lines 236-239", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "source_scans", "subject_key": "214",
   "claim_attacked": "REF-01031, REF-01185 and REF-01186 were read whole and what they state is in rows or in a gap",
   "method": "searched the rows of each source for every item the second readers listed as missed; seven Korean provisions, the drawn toilet and shower measures, the summary self-report of figures 1 to 3 and the audit tool have no row",
   "artefact": "scratchpad/session_2026-12-24-research-run-11-topics-en/work/review_part_2_out.json and review_part_1_out.json, review_part_3_out.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "3114",
   "claim_attacked": "rows 3114 to 3116 and 3139 to 3141 are separate findings on legroom depth, width and height",
   "method": "compared the six rows and relations 446 to 448 and 470 to 472 with the single legroom bar of figures 2 and 3 and with Table V, which speaks only of the sides",
   "artefact": "retrieval-log/session_2026-12-24-research-run-11-topics-en/56452fb0e3a3e91e.p0028.png and p0027.png", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "extraction_lens_links", "subject_key": "3090",
   "claim_attacked": "the 35 dB and 0.4 s of REF-01185 concern deaf people only by context",
   "method": "read the links of rows 3090, 3092 and 3093 (context, no connection_ref_id) against page 1 of the statement, which names deaf children and young people for all its standards",
   "artefact": "retrieval-log/session_2026-12-24-research-run-11-topics-en/f8eefdfef9ed9d5c-full-text.txt page 1", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "3117",
   "claim_attacked": "the settings of the reach rows of REF-01186 give the conditions of the test",
   "method": "compared the settings of rows 3117 to 3126, 3137 and 3138 with the Setting section, PDF p. 7: objects stood at the very front of the shelves, which no setting says",
   "artefact": "retrieval-log/session_2026-12-24-research-run-11-topics-en/56452fb0e3a3e91e-full-text.txt PDF page 7", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "search_executions", "subject_key": "516",
   "claim_attacked": "execs 510 and 516 found no work by or with disabled people on stairs or thresholds, as GAP-918 repeats",
   "method": "read the saved result lists; seven listed works on disabled people's experience of access were neither opened nor staged, and the lists hold titles and addresses only",
   "artefact": "retrieval-log/session_2026-12-24-research-run-11-topics-en/c524bebbd339ecef.json and f3ead46831259801.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L1-existence", "subject_table": "search_candidates", "subject_key": "663",
   "claim_attacked": "the figures in the notes of candidates 652, 656, 659, 660, 661 and 663 stand in the session's transcript",
   "method": "git grep for the figures across transcripts and the run's scratchpad; they occur only in commands.jsonl and work/sources.py, not in a transcript",
   "artefact": "scratchpad/session_2026-12-24-research-run-11-topics-en/work/sources.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "520",
   "claim_attacked": "of 29 citing works four were taken and the rest are on the Housing Enabler as an instrument, moving house, assistive technology or daily activities",
   "method": "listed the 29 titles of the saved answer; at least seven set aside are on home modification, spinal cord injury and housing, powered mobility and access, or space standards",
   "artefact": "retrieval-log/session_2026-12-24-research-run-11-topics-en/050c568b95f1acf5.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "connections", "subject_key": "CON-0047",
   "claim_attacked": "CON-0047 gives the Korean conditions for a 1:8 ramp and for the approach path",
   "method": "compared with item 12.나.(2) and item 1.나.(1): the condition that the building is not new is dropped, 9 m is not in the annex, and the 1:12 relaxation of the path is left out",
   "artefact": "retrieval-log/session_2026-10-01-research-batch-23/b71c64f1a9b3125f-text.txt lines 13-14 and 320-327", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "3111",
   "claim_attacked": "every harm REF-01186 shows reached a row of its own flagged as harm",
   "method": "checked figure 2 against the rows: the rollator users' counter height result has no row and sits in the setting of row 3111; the whole-kitchen self-report has none; row 3134 holds two opposite harms. All other bars reached flagged rows.",
   "artefact": "retrieval-log/session_2026-12-24-research-run-11-topics-en/56452fb0e3a3e91e.p0027.png", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S4-sequence", "subject_table": "translations", "subject_key": "2691",
   "claim_attacked": "every English text marked reviewed was compared with its Korean by an instance that had not written it",
   "method": "matched each of the 299 translations to the quote and English shown in the four review files; 2691 and 2695 belong to rows trimmed or split after the reading and no file shows their pair",
   "artefact": "scratchpad/session_2026-12-24-research-run-11-topics-en/work/review_part_4.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-24-resea-REF-01031-LPA",
   "claim_attacked": "the groups graded for REF-01031 are groups the annex concerns",
   "method": "read the basis of the LPA links on rows 3205 and 3206: the project's own inference, which the link itself says the annex does not state; BLIND, DEAF, LMB and MOB stand on named words",
   "artefact": "retrieval-log/session_2026-10-01-research-batch-23/b71c64f1a9b3125f-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "term_aliases", "subject_key": "2035",
   "claim_attacked": "run 11's migration moved nothing outside its sources, searches and candidates",
   "method": "listed every UPDATE of the migration: 15 extraction rows all of REF-01031, 8 candidates, GAP-090, and two older aliases; alias 2035 'rollator' (English, 2026-07-25) is now tagged DNK",
   "artefact": "scripts/migrations/data_20261224205111_2026-12-24-research-run-11-topics-en.sql line 600", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_slug_links", "subject_key": "REF-01031|visual-alerting-and-wayfinding-light",
   "claim_attacked": "items 18 and 19 of the annex hold the flashing alarms for deaf people",
   "method": "read item 18: one sentence deferring to the fire-facilities Act, with no row; the flashing light is in item 13",
   "artefact": "retrieval-log/session_2026-10-01-research-batch-23/b71c64f1a9b3125f-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "3039",
   "claim_attacked": "the 26 rows run 10's quality control added were read by a second instance before being marked verified",
   "method": "read the second reader's report: four counts, no ids, no corrections. Re-read rows 3060 to 3089 against both texts and tested all 51 quotes verbatim: values hold; 3086 and 3085 carry stray list markers in their quotes",
   "artefact": "scratchpad/session_2026-12-24-research-run-10-australia/work/second_reader_report.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01185",
   "claim_attacked": "a professional body's position statement that cites no study is tier 2 standard_eb",
   "method": "read governance/tier-system.md line 17 (professional-body standards in T2 stream b, 'evidence-based') against line 37 (professional-body design guides at T5); the two readings give different tiers and the choice is doctrinal",
   "artefact": "governance/tier-system.md lines 17 and 37", "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01186",
   "claim_attacked": "REF-01186 is tier 3, clinical, lower control",
   "method": "read the methods and limitations: purposive and snowball sample of thirty, cross-sectional, one contrived kitchen, the authors' own caution; fits T3 of the tier system",
   "artefact": "retrieval-log/session_2026-12-24-research-run-11-topics-en/56452fb0e3a3e91e-full-text.txt PDF pages 7 and 14", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "3099",
   "claim_attacked": "the counts in the notes of rows 3099 to 3126 and 3136 to 3141 are what figures 1 to 3 show",
   "method": "looked at the three images and read every bar, observed and self-reported, for all three groups against the notes; all match",
   "artefact": "retrieval-log/session_2026-12-24-research-run-11-topics-en/56452fb0e3a3e91e.p0028.png and p0026.png, p0027.png", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "REF-01031",
   "claim_attacked": "every row run 11 marked verified was checked by a second reader in the content it now has",
   "method": "matched 224 verified rows by quote, value, unit, comparator, subject, harm and setting to the review files and their checked lists; only 208 and 3150 differ, each by the reviewer's own correction",
   "artefact": "scratchpad/session_2026-12-24-research-run-11-topics-en/work/review_part_1_out.json and parts 2 to 4", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01186",
   "claim_attacked": "authors, title, journal, volume, issue, pages and year of REF-01186 are what the registry record prints",
   "method": "compared the stored fields with the logged Crossref record: Helle, Iwarsson, Brandt; 33(7), 848-869; print October 2014, online 23 September 2013",
   "artefact": "retrieval-log/session_2026-12-24-research-run-11-topics-en/d4e20bec505e1da7.json", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "evidence_sources", "subject_key": "REF-01031",
   "claim_attacked": "the stored annex is the one in force in December 2026",
   "method": "read the two law-service pages fetched on 2026-12-24 (untracked): the rule in force since 2 July 2026 lists file 162950009, whose manifest sha256 equals that of the stored file",
   "artefact": "retrieval-log/session_2026-12-24-research-run-11-topics-en/manifest.jsonl lines for flSeq=162950009 and lsiSeq=285263", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-24-resea-REF-01179-MOB",
   "claim_attacked": "run 10's repaired description of who took part in REF-01179, and its mismatch note, are what the paper says",
   "method": "compared with lines 246 to 247 and 257 to 299 of the paper: two organisations committed to helping to recruit six each, 8 manual and 4 powered, seven female, five male, seven with a catheter",
   "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/a6c0daf8c1fdb9c7-full-text.txt lines 246-299", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-24-resea-REF-01185-DEAF",
   "claim_attacked": "none was tested and deaf people are not named among those consulted",
   "method": "read the Context paragraph: teachers, educational audiologists, acousticians, specialist practitioners and other professionals; no deaf person or organisation is named",
   "artefact": "retrieval-log/session_2026-12-24-research-run-11-topics-en/f8eefdfef9ed9d5c-full-text.txt page 1", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "REF-01179",
   "claim_attacked": "run 10's eight hand repairs are what its migrations hold and nothing else was changed by hand",
   "method": "found each of the eight logged statements in the first migration and listed the statements of the other two (dispositions, six gaps, one pass, one new gap)",
   "artefact": "scripts/migrations/data_20261224200123_2026-12-24-research-run-10-australia.sql lines 23-25, 96, 121, 153, 286, 312", "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "3060",
   "claim_attacked": "the harm rows run 10 added for REF-01179 (finding 721) quote the paper and are flagged",
   "method": "tested rows 3060 to 3077 verbatim against the paper and read their flags: 16 flagged, 2 rightly not (a preference and a count)",
   "artefact": "retrieval-log/session_2026-12-24-research-run-10-australia/a6c0daf8c1fdb9c7-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "513",
   "claim_attacked": "execs 513 and 519 found no occupational therapy body's guidance and say so as thin, not absent",
   "method": "read both saved lists: hospital handouts, council tools and studies, no professional body's guideline; the notes and GAP-919 hedge accordingly",
   "artefact": "retrieval-log/session_2026-12-24-research-run-11-topics-en/6571e08a49068f02.json and 8de098b3a6f2d56d.json", "verdict": "SURVIVED"}
]
```