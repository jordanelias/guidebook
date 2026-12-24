# Adversarial pass: run 9 (commit 8e475497) and the unread repairs of run 8 / repair session

## What I checked, and how

- **REF-00987 (ADA):** all 266 new rows mechanically against the full text. Every quote is found, the value's digits are in the quote, and the clause number stands within 3,000 characters of it (0 misses). I then read all 266 in a compact listing (parameter, comparator, value, setting, quote, nearest heading) and re-read about 30 clauses in the text. I probed 45 figure strings for rows that are absent.
- **REF-01176:** 57 of 57 rows against the text; page renders p0002, p0003 and p0005 viewed, p0004 not.
- **REF-01175:** 53 of 53 rows against the text.
- **Translations:** sha256 of 112 of 112 matches the stored original (0 mismatches); 56 read beside the Swedish.
- **Searches and candidates:** 9 of 9 result counts equal the logged artefact; 22 of 22 candidate URLs stand in the artefact named.
- **Run-8 spot repairs:** 63 of 64 compared with the live database by query (0 differences), the 64th (author 499) by eye.
- **Commit 7480d12:** three test scripts run directly; two probes on a scratch copy of the database.
- **Read-only:** canonical DB opened `mode=ro`; `git status --porcelain` was identical before and after the tests. One scratch copy of the DB lives in my scratchpad. The harness hook logs my Bash calls to the session's `commands.jsonl`; I wrote nothing else.

## Subject A, worst first

**A1. HIGH. The ADA's "assistive listening system" is filed as a hearing loop.**
- Rows: `source_value_extractions` 2531 (219.2) and 2533 (706.3), under provision TERM-006 `hearing loop`, defined "Audio frequency induction loop system for hearing aid users".
- Source: the ADA's own definition is "by means of induction loop, radio frequency, infrared, or direct-wired equipment"; Advisory 706.1 lists loop, infrared and FM as alternatives.
- A reader gets "the ADA requires a hearing loop in every assembly area", which is false.
- Row 2640 (REF-01175, "teleslinga eller FM-system") has the same fit problem.

**A2. HIGH. `verified` on the ADA rows had no second reader.**
- `second_reader_report.json` and `review_part_1..3.json` hold keys with prefix `h` (58) and `m` (53) and none with `a`, against 324 `a` keys in `row_ids.json`.
- `work/load_rows.py:63` reads `if par: a += ["--extraction-status", "verified"]`: every row with a parameter is written `verified` by the loader that wrote it. That is 208 of the 266 ADA rows; the other 58 are provision rows left `preliminary`.
- The 20 older rows were moved by `post.py:16` with one templated reason ("value, unit, comparator and clause are right") by the same writer.
- Glossary line 685 lets `verified` mean "checked against a recorded full-scope reading", so it is defensible on paper. The second-reader evidence cited for this run examined 0 ADA rows.

**A3. MEDIUM. Parameter 107 `signal-to-noise ratio` holds two different quantities.**
- Its definition is "how far speech or another wanted sound lies above the noise around it".
- Row 2532 (ADA 706.5, ≥ 18 dB) is the noise a listening system generates internally, as its own setting says. It is also the parameter's `quantity_kind_quote`.
- It now sits beside 2635, 2636, 2637 and 2682 (room speech-to-noise needs of children, REF-01175). An engine will weigh 18 dB against 15, 20 and 30 dB.
- The ADA figure that does fit the definition, "10 dB minimum above ambient" (407.2.2.3, 407.4.8.2.2), has no row. It stands only in the settings of 2408 and 2431, which carry the 80 dB cap under parameter 106.

**A4. MEDIUM. Figures passed over although a parameter holds the quantity; GAP-882's "no parameter holds the quantity" is false for these.**
- 606.2 exception 4, "31 inches (785 mm) maximum" rim: no row (parameter 98 exists). It is also the condition of row 2501, whose setting drops it; 610 mm knee clearance for children reads as unconditional.
- 404.2.4.3, obstruction projecting "more than 8 inches (205 mm)": no row (parameter 44 `door reveal depth`).
- 605.2, urinal rim 430 mm and depth 345 mm: no row, not named in GAP-882.
- 802.1.2, two adjacent wheelchair spaces "33 inches (840 mm)" each: no row (parameter 48).
- Advisory 505.4, 9 inches (230 mm) between upper and lower handrails: no row.
- 18 of the run's 98 provision rows carry a digit in `claimed_value`; about 14 are real measures held in words, for example 2387 (1090 mm vision panel), 2530 (610 mm warning strip), 2535 (1015 mm), 2480 (grab bar 1065/305/1370 mm), 2549 (180 degrees, dropped entirely).
- TERM-149's declination reason, "An element; no size is stated", is contradicted by row 2387 and was not revoked.
- The lux rows (2425, 2664, 2666, 2667, 2686) are blocked on GAP-447, a known state. Consequence: REF-01175's own demand of ≥ 500 lux on faces (2664) reaches no reader as a figure.

**A5. MEDIUM. Harms passed over: 1 harm row in 266 (2313).**
- Advisory 706.3: earbuds "may require removal of hearing aids… can be uncomfortable for people wearing hearing aids". Row 2533 is unflagged.
- Advisory 604.6: flush valves behind the seat "can cause injury or imbalance". No row.
- Advisory 505.4: "to help prevent entrapment". No row.
- Advisory 704: a telephone with a TTY beneath "cannot also be a wheelchair accessible telephone". A stated conflict between two groups, with no row and no conflict record.
- 804.6.x, "shall not require reaching across burners": no row.

**A6. MEDIUM. GAP-884 and the lens on row 2520 state a purpose the clause does not.**
- 702.1 caps the alarm at 110 dB; Advisory 105.2.5 says this is "rather than the maximum 120 dBA permitted by NFPA 72".
- GAP-884 says the Standards "let a fire alarm reach 110 dB… for people who hear badly". Nothing in 702.1 says so.
- Row 2520's links (DEAF, b230, A-NOSOUND) give the reason "a sound made louder" for a ceiling. The same template is on the 80 dB caps 2408 and 2431.

**A7. MEDIUM. Lens links assigned by template.**
- 2486 (grab bar load 250 lb / 1112 N) is linked to BAR and A-SIZE as "concerns people with larger bodies". The clause is a structural load and names nobody.
- 2566 (golf car passage, 1006.3.1) is linked to MOB as "lets a wheelchair pass".
- `named_in_text` (110 links) is set by regex in `load_rows.py` (`warrant()`). It fires on objects, not groups: "assistive listening system", "cane", "ledstråk", "wheelchair space", "Braille".
- For REF-01176, one sentence about door width is the `context` warrant of 169 links, including 2594 (pinching a hand on a sliding door).

**A8. MEDIUM. Row 2637 (30 dB) is a `finding`, but the report asks for it.**
- Source, p. 3: "det totala S/N måste vara upp till 30 dB… Ett krav…" ("must be… a requirement").
- The row's own setting calls it "the report's own sum". By the ruling handed to me, a figure a source asks for is its claim. The 15 and 20 dB rows (Gustafsson) are rightly findings.
- p. 13 splits the need into 5 dB for any child plus 10 dB for hearing loss. The second reader flagged this as missing; no row carries either figure.

**A9. LOW-MEDIUM. Parameter fit and distinctness.**
- Parameter 105 was minted to keep a grab bar's wall gap apart from parameter 69 (handrail). Yet 2484 files grab bar diameter under 51 `handrail diameter`. One of the two is wrong.
- 2318 (ADA 304.2, "slope in any direction") and 2595 (Handisam, 1:50 at a door) sit under 66 `path slope along its length`.
- 2316, 2317 (floor level changes) and 2424 (lift levelling) sit under 49 `kerb or raised edge height`, whose direction is `contested` on kerb grounds.
- 2450 and 2451 (loading zone) sit under 96 "parking bay for disabled people".
- Parameter 103 cites `Figure 608.2.1` as its clause. Scan 204 says the figures "were not looked at", and the quote is clause text.
- 11 parameters were minted (99 to 109), not 12.

**A10. LOW. REF-01176 details.**
- 12 rows (2583 to 2594) carry section "Manöverutrymme för person i rullstol"; in the text they stand before that heading, under "Dörrbredd och entreér".
- "Dörren måste kunna öppnas minst 90 grader" is held only in the setting of 2628. That row sits under `door swing clear of the room's use`, whose definition does not hold it.
- 3 rows store the OCR error "manöverdan" as verbatim Swedish. The page reads "manöverdon"; the second reader reported it (`h.o70`) and it was not corrected.
- The 1.3 m of Bild 6 and the 0.7 × 1.3 m wheelchair have no row.

**A11. LOW. REF-01175 details.**
- CON-0043 says the clinic "measured 80 to 95 dB(A) from ordinary furniture". The untreated figures are 85 to 95; 80 is the acoustic-top table (2650).
- `citation_mining` says "fourteen works"; the list on p. 14 has 13.
- 2684 is `instrumented_physical_measurement`, though the report gives no level and does not say it measured.

**A12. LOW. The committed record trails the session.**
- `refusals.jsonl` gained 174 uncommitted lines at 17:54:40, after the commit at 17:53:59.

`[NULL: bibliographic fields of REF-01175 and REF-01176 against page 1 of each payload — authors, title, 2012, corporate author, empty year: examined, nothing found]`
`[NULL: reported figures 2579, 2585, 2586, 2587, 2612, 2622, 2666, 2671, 2678 — all finding, echo_of named, root empty; 2588 claim with ALM 1 named: examined, nothing found]`
`[NULL: directions on the 11 new parameters (0 set) and economics rows (0): examined, nothing found]`
`[NULL: Bild 5, 6 and 8 values against the page renders: examined, nothing found]`

Not verified: candidate notes that cite "the search tool's written answer (in the session's transcript)", for example the 35 and 25 dB(A) of candidate 605. I did not open a transcript.

## Subject B

**B1. MEDIUM. The repair reached two of four rows with the same presumed origin.**
- The repair QC (item 6) returned 2238 and 2248 to `untraced` because "that it is a rule's figure is presumed, not read".
- Rows 2240 and 2241 are in the same paragraph (REF-01173 p. 19: "Om en kombimaskin ska få plats krävs ett utrymme på 1700 x 3000 mm"), which credits nobody. Critic finding 655 made the same presumption for them. They still read `root_type='committee_assertion'`, `echo_of='SS 91 42 21…'`.
- `_no_rule_repeat` (`echo_of IS NOT NULL AND root_type IS 'committee_assertion'`) therefore drops them from direction as a rule's repeat that nobody read.

**B2. LOW-MEDIUM. A presumed provenance is stored as fact.**
- On 2238, 2240, 2241 and 2248, `echo_of` names SS 91 42 21. "Presumed" lives only in the notes.
- 2238 and 2248 are at once `untraced` and named.

**B3. LOW. Pass 32 is not closed.**
- `adversarial_passes` row 32 (repair session) has `closed_at` NULL in the committed database.

**B4. LOW. A figure in the added rows' own sentence has no row.**
- Rows 2309 and 2310 (REF-01058 conclusion) are faithful. The "+15 dB" SNR in the same sentence has no row; parameter 107 exists since run 9.

**Commit 7480d12: SURVIVED.**
- Tests: `test_issue_register` 34/34; `test_run_pipeline_refusals` "all 637 cases", 4 of them SKIPPED-NO-FIXTURE (V06, T034, T054-02, T067-11); `test_assess_cell_pilot` pass.
- Harm flag: on a scratch copy, `correct_cell(… {"harm_finding": v})` was refused for `'0'`, `' 0'`, `'00'` and `'0.0'`.
- French lengths: 12 held rows match the old or the new pattern; 0 lose a reading. `1 m 30` and `3 m 10 places` are no longer read. `1M30` still is, a little wider than the message's "only 1m30 and 1 M 05".
- `ci.yml` keeps no `--battery render` call.
- The new confirmation test asserts only `marker != WEAK`.

`[NULL: run-8 spot repairs against the live DB, 64 entries; Petterson against the byline; pages of 2193 and 2195 (text on pp. 8 and 15): examined, nothing found]`

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "2531", "claim_attacked": "rows 2531 and 2533 file what ADA 219.2 and 706.3 require under a provision whose definition holds it", "method": "read TERM-006's definition (induction loop) against the ADA's own definition of an assistive listening system and Advisory 706.1, which name radio, infrared and direct-wired systems as well", "artefact": "retrieval-log/session_2026-12-06-visual-aids-wayfinding/7925d75c58cde555-full-text.txt", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "REF-00987", "claim_attacked": "the 208 ADA rows marked verified were checked by a second reader before they were written", "method": "counted key prefixes in second_reader_report.json and review_part_1..3.json (h 58, m 53, a 0) and read load_rows.py line 63, which stamps verified on every parameter row at insertion", "artefact": "scratchpad/session_2026-12-24-research-run-9-topics-sv/work/load_rows.py line 63; work/second_reader_report.json", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L3-independence", "subject_table": "base_parameters", "subject_key": "107", "claim_attacked": "parameter 107 holds one quantity", "method": "compared its definition with row 2532 (noise a listening system generates itself, ADA 706.5) and rows 2635-2637 and 2682 (room speech-to-noise needs); checked that the 10 dB above ambient of 407.2.2.3 and 407.4.8.2.2 has no row", "artefact": "retrieval-log/session_2026-12-06-visual-aids-wayfinding/7925d75c58cde555-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "gaps", "subject_key": "GAP-882", "claim_attacked": "every ADA figure without a row lacks a parameter and is named in GAP-882", "method": "probed 45 figure strings of the text against every live REF-00987 row: 785 mm (606.2, also the dropped condition of row 2501), 205 mm (404.2.4.3), urinal 430/345 mm (605.2), 840 mm (802.1.2), 230 mm (Advisory 505.4) have no row though parameters 98, 44 and 48 exist; 18 of 98 provision rows carry digits in words", "artefact": "retrieval-log/session_2026-12-06-visual-aids-wayfinding/7925d75c58cde555-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "REF-00987", "claim_attacked": "the harms the ADA text states reached rows", "method": "scanned the text for harm wording and matched sentences against all rows: 1 harm row in 266; Advisory 706.3, 604.6 and 505.4 and the TTY and wheelchair telephone conflict of Advisory 704 have none", "artefact": "retrieval-log/session_2026-12-06-visual-aids-wayfinding/7925d75c58cde555-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-884", "claim_attacked": "702.1 lets a fire alarm reach 110 dB for people who hear badly", "method": "read 702.1 and Advisory 105.2.5: the clause lowers NFPA 72's 120 dBA to 110 and names no group; row 2520's lens reason says 'a sound made louder' of a ceiling", "artefact": "retrieval-log/session_2026-12-06-visual-aids-wayfinding/7925d75c58cde555-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "extraction_lens_links", "subject_key": "2486", "claim_attacked": "the lens links of the ADA rows name groups the clause concerns", "method": "read the links of 20 sampled rows and the warrant() function: 2486 (250 lb structural load) is linked to BAR and A-SIZE, 2566 (golf car passage) to MOB as 'lets a wheelchair pass', and named_in_text is a regex hit on objects in 110 links", "artefact": "scratchpad/session_2026-12-24-research-run-9-topics-sv/work/load_rows.py warrant()", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "source_value_extractions", "subject_key": "2637", "claim_attacked": "the 30 dB of REF-01175 is a finding the report only reports", "method": "read p. 3: the report computes the sum itself and calls it a requirement ('måste vara', 'Ett krav'); by the ruling a figure the source asks for is its claim", "artefact": "retrieval-log/session_2026-12-24-research-run-9-topics-sv/e4cf2c2b4bcb825e-full-text.txt PDF p. 3 and p. 13", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "2484", "claim_attacked": "each ADA figure sits under a parameter whose definition holds it", "method": "read all 266 rows against the parameter definitions: grab bar diameter under handrail diameter while parameter 105 was minted to keep grab bars apart; 2318 and 2595 under path slope along its length; 2316, 2317, 2424 under kerb height; 2450, 2451 under parking bay", "artefact": "retrieval-log/session_2026-12-06-visual-aids-wayfinding/7925d75c58cde555-full-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "2583", "claim_attacked": "the rows of REF-01176 carry the section, wording and figures of the sheet", "method": "read 57 of 57 rows against the text and three page renders: 12 rows (2583-2594) name a heading that follows them; 90 degrees is held only in a setting; 3 rows store the OCR error 'manöverdan' the second reader reported", "artefact": "retrieval-log/session_2026-12-24-research-run-9-topics-sv/3fd7bef476415ceb-full-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "connections", "subject_key": "CON-0043", "claim_attacked": "the clinic measured 80 to 95 dB(A) from ordinary furniture; its reference list has fourteen works", "method": "read the four tables and the list: untreated objects gave 85 to 95, 80 is the acoustic table; the list has 13 entries", "artefact": "retrieval-log/session_2026-12-24-research-run-9-topics-sv/e4cf2c2b4bcb825e-full-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "2240", "claim_attacked": "the repair session returned every row with a presumed standard origin to untraced", "method": "read REF-01173 p. 19 and the notes of 2238, 2240, 2241, 2248: 2240 and 2241 keep committee_assertion with the presumed echo SS 91 42 21, so _no_rule_repeat drops them as a rule's repeat nobody read", "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/9dbbb4b9a6c78141-full-text.txt PDF p. 19; scripts/assess/assess_cell.py _no_rule_repeat", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S4-sequence", "subject_table": "adversarial_passes", "subject_key": "32", "claim_attacked": "the pass on the repair session was closed before its rows merged", "method": "read adversarial_passes: pass 32 has closed_at NULL", "artefact": "data/guidebook.db", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-24-resea-REF-01175-DEAF", "claim_attacked": "the five population matches and their mismatch notes are true of the payloads", "method": "read each study_population and mismatch_note against the three texts (three rooms, two special educators and a hearing engineer; a wheelchair of 0.7 by 1.3 m; ADA section 102)", "artefact": "retrieval-log/session_2026-12-24-research-run-9-topics-sv/e4cf2c2b4bcb825e-full-text.txt PDF p. 4", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "evidence_sources", "subject_key": "REF-01175", "claim_attacked": "authors, title and year of REF-01175 and REF-01176 are what the payloads print, and REF-01176 prints no year", "method": "compared stored fields and author rows with page 1 of each text; searched the Handisam text for a year", "artefact": "retrieval-log/session_2026-12-24-research-run-9-topics-sv/e4cf2c2b4bcb825e-full-text.txt and 3fd7bef476415ceb-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "492-500", "claim_attacked": "the nine searches ran as recorded and the 22 candidates were listed by them", "method": "compared results_found with the result count of each logged artefact (9 of 9 equal) and looked for each candidate's URL in the artefact it names (22 of 22 present); exec 500 states it had no plan", "artefact": "retrieval-log/session_2026-12-24-research-run-9-topics-sv/93e7a91134fb1052.json and the other eight search artefacts", "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "source_value_extractions", "subject_key": "2579", "claim_attacked": "figures REF-01176 and REF-01175 only report are findings with the reported work named, and 2588 stays a claim with ALM 1 named", "method": "read figure_role, root_ref_id and echo_of of 2579, 2585, 2586, 2587, 2612, 2622, 2666, 2671, 2678 and 2588 against the sentences", "artefact": "retrieval-log/session_2026-12-24-research-run-9-topics-sv/3fd7bef476415ceb-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "run-8 spot repairs", "claim_attacked": "the 64 logged hand repairs of run 8 are what the database holds, and commit 7480d12 does what its message says without breaking anything", "method": "compared 63 logged after-values with the live rows by query (0 differences) and one by eye; ran the three test scripts (34/34, 637 cases with 4 skipped for want of a fixture, pilot pass); probed the harm-flag refusal and the French length pattern on a scratch copy (0 of 12 held rows lose a reading)", "artefact": "scratchpad/session_2026-12-24-research-run-8-sweden/spot-repairs.jsonl; scripts/tests/test_issue_register.py", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "translations", "subject_key": "session_2026-12-24-research-run-9-topics-sv", "claim_attacked": "the English renderings of the Swedish quotes are faithful and bound to their originals", "method": "recomputed sha256 of 112 originals (0 mismatches) and read 56 renderings beside the Swedish", "artefact": "retrieval-log/session_2026-12-24-research-run-9-topics-sv/3fd7bef476415ceb-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01140", "claim_attacked": "the grades of REF-01140, REF-01147, REF-01155, REF-01156, REF-01162, REF-01172 and REF-01173", "method": "These grades are before the owner under OD-177 to OD-180 and the brief forbids arguing them, so they were not attacked.", "artefact": null, "verdict": "WITHHELD-FOR-OWNER"}
]
```

Files:
- /home/user/guidebook/scratchpad/session_2026-12-24-research-run-9-topics-sv/work/load_rows.py
- /home/user/guidebook/scratchpad/session_2026-12-24-research-run-9-topics-sv/work/second_reader_report.json
- /home/user/guidebook/retrieval-log/session_2026-12-06-visual-aids-wayfinding/7925d75c58cde555-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-24-research-run-9-topics-sv/3fd7bef476415ceb-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-24-research-run-9-topics-sv/e4cf2c2b4bcb825e-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-24-research-run-8-sweden/9dbbb4b9a6c78141-full-text.txt
- /home/user/guidebook/scratchpad/session_2026-12-24-research-run-8-sweden/spot-repairs.jsonl
- /home/user/guidebook/scratchpad/session_2026-12-24-repair-run-4-to-8/qc-report.md
- /home/user/guidebook/scripts/assess/assess_cell.py
- /tmp/claude-0/s/651190746445/scratchpad/ada_compact.txt (my listing of the 266 rows)
- /tmp/claude-0/s/651190746445/scratchpad/probe.db (scratch copy of the database used for the two probes)