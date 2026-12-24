Adversarial pass on commit 12e44b96 (research run 12, `session_2026-12-24-research-run-12-eu-de`) and on run 11's repairs. Read-only; nothing was written. The database was opened `mode=ro`. Paths are under `/home/user/guidebook`. Findings are ranked worst first; instances of one fault are joined.

## SUBJECT A: run 12

### 1. HIGH. A boarding ramp's test range is the European Union's only "ramp gradient" figure
- **Row:** extraction 3974 (REF-01192, 5.3.1.2 (1)), parameter 3 "ramp gradient", jurisdiction EU, `<= 18 %`, `claim`, verified.
- **Source:** "Rampen sind für einen Einsatzbereich auszulegen und zu bewerten, der durch den vertikalen Spalt bestimmt ist, der bei maximaler Neigung von 18 % überbrückt werden kann." This is the range for which a movable platform-to-train ramp is assessed.
- **Failure:** parameter 3 is "slope of an accessible ramp" with direction `lower_is_better`, and 3974 is the only EU row under it. A cell for EU ramp gradient has nothing to show but 18 %.
- **Contradiction:** GAP-933, same migration, says "The European Union sets no slope for a ramp in a station".
- **Same fault, smaller:** 3975 and 3981 (760 mm, ramp and bridging plate) sit under "corridor width" for EU, beside the 160 cm of the station ways.
- **Command:** `select extraction_id,jurisdiction,comparator,claimed_value,claimed_unit,setting from source_value_extractions where ref_id='REF-01192' and parameter_id in (3,4)`.

### 2. HIGH. The direction of parameter 77 says more than the Code, and a coat hook now sits under it
- **Stored rationale:** "The Code says so itself (Figure 18, note, p. 34) … The less it stands out, the better."
- **Source (PDF p. 34):** an overhang "cannot be detected … if the protrusion is more than 100 mm from the wall and its leading edge is 580 mm or more from the floor level". That is a threshold for cane detection. Clause 4.2.3.3 on the page before lets low objects "protrude more than 100 mm".
- **Failure:** "less is better" is the run's extrapolation, written as the Code's words.
- **Consequence:** extraction 3893 (coat hooks in a toilet room, `<= 40 mm`, 5.2.2(g)) is filed under parameter 77, "protrusion of an object into a route". With the new direction, 40 mm is Singapore's most accommodating value there.
- **Command:** `select extraction_id,claimed_value,setting from source_value_extractions where parameter_id=77 and ref_id='REF-00139'`; `sed` of PDF pages 33 and 34 in `retrieval-log/session_2026-10-30-ramp-spec-pages-rebuild/846c3044c1745df7-full-text.txt`.

### 3. MEDIUM. GAP-934 ("nothing found, three documents at dead addresses") rests on addresses the Internet Archive holds and on a listed document nobody opened
- **Claim:** "six searches listed no document of the European Disability Forum …"; "Three documents that would serve are listed at addresses that no longer answer"; candidate 687: "the Internet Archive could not be reached".
- **Archive:** the availability service lists snapshots for four of the six candidates marked DEAD:
  - 687, BeActive guide: snapshot 20250525051821.
  - 693 and 695, autismus.de guides: snapshots 20260614033517 and 20260614042132.
  - 694, uni-bamberg.de guide: snapshot 20240712103430.
  - 691 has none; 688 timed out twice.
- **What the run tried:** the manifest shows one archive attempt in the whole run, to `web.archive.org/web/2024if_/…` (not a timestamp), exit 35. No availability query was made.
- **Limit of my check:** my own fetch of the 687 snapshot was reset by the proxy (exit 35), so the content stays unread. The existence of the snapshots is what breaks "DEAD".
- **Unopened document:** search 531's saved list holds "a06b2 draft edf position on the european commission draft standardisation request for eaa v2" (bdf.belgium.be). It has no candidate row and no word in the search note, which ends "No comment of a disability organisation on EN 17210 itself".
- **Unverifiable note:** search 525's note names "a statement of the Austrian association of occupational therapists of 2026". The saved list holds title and address only (`www.wien.gv.at`, a law-gazette draft), and no candidate was staged.
- **Command:** `curl -sS "http://archive.org/wayback/available?url=www.wko.at/bgld/tourismus-freizeitwirtschaft/beactive/-beactiveday-2024-accessibility-guide.pdf"`; `grep 'web.archive' retrieval-log/session_2026-12-24-research-run-12-eu-de/manifest.jsonl`; read `299c10946ca4b773.json` in that folder.

### 4. MEDIUM. Texts about REF-01193 state what the paper does not
Checked against `retrieval-log/session_2026-12-24-research-run-12-eu-de/4c717b94ef9de69b-full-text.txt` (5 pages).
- **"Cookers and washing machines":** GAP-936 and the topic link to `residential-kitchen-and-task-surfaces` both say this. The paper names neither; its examples are smartphones, televisions, coffee machines and a PC keyboard.
- **"No measure is given":** source notes and scan 219 say so. Page 2 gives "rund 80 Millionen … mehr als 15 %" and "20% … älter als 65". No row and no gap holds them.
- **DEAF grade:** the mismatch note says "Deaf people are named by the sense only". They are not named at all; hearing appears as one of three senses an appliance should address.
- **ID grade:** "Named among those affected". The paper says "kognitive Einschränkungen". Extraction 4006 links ID as `named_in_text` on that phrase, and LMB on "motorische Einschränkungen".
- **Unrecorded demands:** two of the three demands on p. 5 have no row (freedom of choice and understandable instructions; accessibility as a design aim and test criterion). The second reader listed both as missing.
- **Loose filing:** 4008 (appliances cannot be adapted later) is under TERM-071, defined for buildings adaptable "without structural rework".
- **Command:** `select gap_id,description from gaps where gap_id='GAP-936'`; `select mismatch_note from evidence_population_match where ref_id='REF-01193'`.

### 5. MEDIUM. Duties and limits for disabled people that no row and no gap holds, under scans marked read whole
- **REF-00139, 5.1.3:** a larger accessible washroom on every level of nine building kinds (shopping centres, stations, hospitals and others). Rows 3672 and 3673 hold its size only.
- **REF-00139, 5.1.9:** the relaxation for shower clusters.
- **REF-00139, 4.10.3.1:** a wheelchair stairlift only "up to one storey". Rows 3662 and 3663 say "existing building" only.
- **REF-00139, 4.6.8.1(d):** cross-fall of a curved ramp towards the centre.
- **REF-00139, 4.4.5.4:** the 100 mm aggregate band.
- **REF-01192, 4.4.1:** "Informationen zur Wegeleitung dürfen nicht mit Werbung kombiniert werden", and spoken information on demand where there is no loudspeaker.
- **REF-01192, 5.3.1.3 (16):** contrast marks on the lift. The ramp's twin clause has row 3998.
- **REF-01192, 4.2.1.12 note 1:** two small obstacles closer than 2.4 m count as one large one. It is in GAP-932, but row 3958 (80 cm) carries no word of it in its setting.
- **Second reader:** all of these stand under `missing` in `scratchpad/session_2026-12-24-research-run-12-eu-de/work/review_part_{1..5}_out.json`.
- **Command:** `select count(*) from source_value_extractions where ref_id='REF-00139' and source_section like '%5.1.3%'` returns 0.

### 6. MEDIUM. Eleven new measures are named with fragments of a sentence, and several split what held terms already measure
- **Names (parameters 132 to 143):** "TGSI", "from the shower floor", "away from the vehicular way", "from the ramp or landing surface", "centreline of the fixture", "centreline of the water closet", "from the front edge of the water closet seat", "above the bathtub rim", "rim height" (a urinal's), "height-adjustable bench or bed" (a length), "illumination timers".
- **Effect:** a cell would read "TGSI: 300 mm".
- **Cause:** the term writer wants the name inside the observed phrase. The phrase observed was the run's choice.
- **Same-quantity splits:**
  - Urinal rails (3699, 3700) are filed under "toilet support rail height above the floor", while the shower rail gets a new parameter (140).
  - TERM-504 "TGSI" stands beside TERM-414, TERM-176 and TERM-438, which already measure tactile fields.
  - TERM-465, TERM-466 and TERM-513 add three contrast provisions beside TERM-378 and TERM-450.
  - TERM-478 ("audible signal for each call") sits beside TERM-453.
- **Mixed filing of one object:** access aisle 3498 is under "accessibility zone" (defined for parking bays), and its length 3499 under "movement space".
- **Command:** `select p.parameter_id,t.canonical_en,t.definition from base_parameters p join terms t using(term_id) where p.created_by_session='session_2026-12-24-research-run-12-eu-de'`.

### 7. MEDIUM. Groups are attached on the run's inference, and two linked groups have no grade
- **Intellectual disability (ID):** linked by `context` to station signs and displays (3944, 3950, 3951, 3952, 3991), to the pictogram of a folding rail in a wheelchair toilet (3992) and to "Design for All" (4007). The reason given is "much or changing information at once is hard to take in"; neither text names the group there. PROXY grades for ID on REF-01192 and REF-00139 rest on these.
- **Short stature (LPA):** linked to double handrails (3916), which the regulation does not explain.
- **Deaf people:** linked to vision panels in doors (3581, 3582) with "people who do not hear somebody coming"; the Code gives no reason.
- **Ungraded:** REF-00139 has live links to LPA (3824, 3897) and DEM (3822, 3846) and no `evidence_population_match` row for either.
- **Command:** the linked-against-graded query over `extraction_lens_links` and `evidence_population_match` for the three sources.

### 8. MEDIUM. Twenty-two hand-set cells are in the database with no hand-fix rows and no gap
- **Log:** `scratchpad/session_2026-12-24-research-run-12-eu-de/spot-repairs.jsonl` lists 22 `UPDATE … SET setting` statements (rows 119 to 157).
- **Migration:** it carries them (lines 866 to 887).
- **Missing:** `select count(*) from gap_handfixes where created_by_session='session_2026-12-24-research-run-12-eu-de'` returns 0. Run 11 has 40. No gap in the failed-write form was filed, and the migration header says nothing of hand fixes.
- **Rule:** the glossary entry on hand fixes (`governance/glossary.md` line 231) asks for all three.
- **What held:** all 22 logged "after" values equal the cells, and no other hand UPDATE is in the migration.

### 9. MEDIUM. CON-0055 states a relation its own figures contradict
- **Stored:** "between 145 and 165 cm … in the European Union, between 120 and 150 cm at toilets in Singapore … The European band begins where the Singaporean ends."
- **Failure:** 145 is below 150; the bands overlap by 5 cm.
- **Also:** the two are different objects. The EU one is short information on a handrail or wall, in braille or prismatic letters. The Singaporean one is a sign measured to its centreline.
- **Command:** `select description from connections where con_id='CON-0055'`.

### 10. LOW. The Code's one statement of failure is stored as a plain claim
- **Row:** 3536 ("cannot be detected by a person with visual impairment using a white cane"), `figure_role=claim`, `harm_finding=0`.
- **Failure:** it is the warrant for finding 2's direction, yet no harm flag reached a row. REF-00139 has none at all.
- **Precedent:** pass 33 sustained the same shape for advice notes.

### 11. LOW. REF-01193's tier rests on a scope cell that contradicts its jurisdiction
- **Stored:** jurisdiction INT, scope `national`, `standard_eb`, tier 2; `grey_flag=0` with `metadata_quality=GREY`.
- **Failure:** `derive_tier('standard_eb','international')` is 4. Tier 2 is reached only by calling a paper of three national associations "national".
- **Ruling:** the OD-176 answer ("Move all four to tier 2") named four sources. Applying it to a fifth, co-signed by a university, is the run's reading. The grade itself is not attacked here.

### 12. LOW. Aliases bind general words to narrow terms, some with the wrong relation
- **General words:** "clear width" to dropped kerb width, "Mindestbreite" to stair flight width, "clear space" to movement space, "Spalt" to the platform gap.
- **Typed SYNONYM though broader:** "beleuchtet" (TERM-469), "Barrieren" (TERM-502).
- **Typed BROADER though a different kind of thing:** "coat hooks" to reach height.
- **Command:** `select alias,alias_type,term_id from term_aliases where created_by_session='session_2026-12-24-research-run-12-eu-de' and alias in (…)`.

### 13. LOW. Figures left in words, and an example stored as a value
- **In words, in preliminary rows:** 3954 (STI-PA at least 0,45), 3945 (160 cm), 3951 and 3952 (two seconds), 3950 (five pictograms), 3669 (one in four cubicles). GAP-932 names some, not all.
- **Example as value:** 3953 stores `= 40 mm` for character height. The rule is reading distance divided by 250, and 40 mm is the regulation's example for 10 m. Only the setting says so.
- **Unnamed standards:** 3917, 3954 and 3987 take their content from EN 81-70, EN 60268-16 and EN 115-1 (Annex A). The quotes say "Anlage A", but no setting or root field names the standard. The rows stay the regulation's own claims, which holds under the reading you gave for OD-180.

### 14. LOW. The "clause inventories" are page dumps and nothing points at them
- **Stored:** `source_clauses` holds 116, 86 and 5 rows for the three scans, one per PDF page (`locator_scheme='page'`).
- **Missing page:** p. 73 of the regulation ("Anlage C (nicht verwendet)").
- **Pointers:** `clause_id` is NULL on all 543 new extractions.
- **Context:** same shape in runs 8 to 11. Any check that asks whether a scan has clause rows is answered by page count.

## SUBJECT B: run 11's repairs

### 15. HIGH. The repair of the cut-quote finding wrote new cut quotes whose duty stands only in English
- **3455** (answer to finding 743, item 20.나.(1)): quote ends "…접이식 좌석을 사용". The verb of duty is absent; the setting says "the sentence ends on the next page: shall be provided".
- **Translation 2703** for that fragment is `reviewed`.
- **3452:** quote "비상경보등을 함께 설치하고,". "Flashing" and "for people with hearing disabilities" are in the English setting only; the DEAF link is `context`.
- **3450 and 3451** (answer to 742): the words between them, "시각장애인 등이 감지할 수 있도록", are in neither quote. 3451's BLIND link is `named_in_text` on "점자", which names a script, not a group.
- **GAP-090** stays CLOSED-FIXED.
- **Precedent:** this is the defect pass 35 rated HIGH on row 3427.
- **Command:** `select extraction_id,claim_text,setting from source_value_extractions where extraction_id between 3450 and 3455`.

### 16. WITHHELD-FOR-OWNER, with a factual part: REF-01185 was regraded on the question the critic had withheld
- **Change:** migration `scripts/migrations/data_20261224211155_2026-12-24-research-run-11-topics-en.sql` line 23 sets tier 2 to 5, `standard_eb` to `national_fw`, scope `national` to `intrinsic`.
- **Record:** finding 757 is WITHHELD-FOR-OWNER and its row has no disposition; the change is recorded in the source's own cells and in the session record ("Held at tier 5 until OD-181").
- **Facts:** the mark beside three figures moved before the owner answered. The type now calls a professional association's statement a national framework.
- **Not attacked:** which tier is right is OD-181, and you ruled that the grade stays.

### 17. LOW. Six "insufficient" relations still hang on the retired legroom rows
- **Rows:** relations 446 to 448 and 470 to 472 point from retired rows 3114 to 3116 and 3139 to 3141. `extraction_relations` has no retirement column.
- **Replacements:** 3457 and 3458 carry the same relation once each.
- **Context:** 37 such relations exist in the corpus, so this is a standing shape.

### What held in Subject B
- **742 to 746 and 750 to 753:** the stated changes are in the rows. That covers the retirements, the re-linked `named_in_text` links on 3090, 3092 and 3093, the "very front of the shelves" settings, CON-0047's three conditions and the LPA note.
- **747 and 749:** the seven and five listed works are candidates 668 to 679, each pointing at its saved list.
- **748:** `transcripts/harness_c9d53366/main.jsonl` holds the cited figures (1.11 s, 0.39 s, 107 cm, 32 to 50 mm, "co-researchers").
- **Hand fixes:** 38 of 40 logged values equal the cells. The other two (notes of 207 and 225) differ only by the later appended status line. `gap_handfixes` has 40 rows.
- **Second reading:** repair rows 3459 and 3460 are in `review_part_5.json`.
- **Containment:** no UPDATE in either repair migration touches a row outside run 11's sources, searches and candidates, apart from GAP-090.

## NULL: examined, nothing found
- **[NULL: all 575 quotes of the run against the three logged texts]** Every `claim_text` is verbatim, whitespace aside. Every numeric value stands in its own quote (283 new numeric rows, 0 misses).
- **[NULL: Figure 4 of REF-00139, rows 3474 to 3481]** All eight widths match the page image `retrieval-log/session_2026-12-24-research-run-12-eu-de/846c3044c1745df7.p0013.png`.
- **[NULL: "verified" against the second readings]** All 315 verified rows had quote, value, unit and comparator shown to a reader, matched by content (ids in parts 2 to 5 are offset by a reload). Seven settings were reworded afterwards (3620, 3638, 3690, 3727, 3737, 3738, 3746).
- **[NULL: section 4.2.1 of REF-01192, PDF pp. 19 to 26, against rows 3906 to 3972]** Values, units, comparators and permitted relaxations hold; relaxations are marked `condition` with relations 510 to 515.
- **[NULL: the 105 English translations of extraction quotes]** The 97 regulation and 8 position-paper pairs were read; nothing lost or added. The reviewer is another instance of the same model. The two title translations are unreviewed and marked so.
- **[NULL: authors and titles of REF-01192 and REF-01193]** They match the documents: "DER KOMMISSION" (the consolidated text prints no fuller name) and the four signatories in the paper's order. PDF sha256 values match the manifest.
- **[NULL: advisory against required in REF-00139]** Every row whose quote says "should" or "recommended" carries "recommended, not required" in its setting. No "must" row carries it.
- **[NULL: search counts and candidate quotes]** `results_found` equals the saved list length for searches 521 to 532; every `surfaced_quote` stands in its artefact.
- **[NULL: GAP-933]** Table 3 of the regulation (PDF p. 18) does put ramps, parking and toilets under "nur funktionale Anforderung".
- **[NULL: the same figure held twice in REF-00139]** None among 470 live rows.
- **[NULL: bound grades]** REF-01140, 01147, 01155, 01156, 01162, 01172, 01173 and 01185 are untouched by run 12's migration.

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "3974",
   "claim_attacked": "row 3974 is a slope the European Union sets for an accessible ramp, fit to stand under ramp gradient for EU",
   "method": "read 5.3.1.2 (1) in the German text, listed every REF-01192 row under parameters 3 and 4, and compared with GAP-933 of the same migration",
   "artefact": "retrieval-log/session_2026-12-24-research-run-12-eu-de/a4b8d4839e003479-full-text.txt PDF page 49",
   "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "base_parameters", "subject_key": "77",
   "claim_attacked": "the Singapore Code itself says that the less an object protrudes the better, and the rows under parameter 77 are protrusions into a route",
   "method": "read clauses 4.2.3.2 to 4.2.3.5 and the note to Figure 18, then listed the Singapore rows under parameter 77, which include coat hooks in a toilet room at 40 mm",
   "artefact": "retrieval-log/session_2026-10-30-ramp-spec-pages-rebuild/846c3044c1745df7-full-text.txt PDF pages 33, 34 and 63",
   "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "source_scans", "subject_key": "217",
   "claim_attacked": "REF-00139 and REF-01192 were read whole and what they ask for disabled people is in a row or a gap",
   "method": "searched rows by clause number and quote for the items the second readers listed as missing; 5.1.3, 5.1.9, the one-storey limit of 4.10.3.1 and the advertising ban of 4.4.1 are in neither",
   "artefact": "scratchpad/session_2026-12-24-research-run-12-eu-de/work/review_part_3_out.json and parts 1, 2, 4, 5",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "connections", "subject_key": "CON-0055",
   "claim_attacked": "the European band for braille begins where the Singaporean ends",
   "method": "compared the figures the connection itself quotes (145 to 165 cm against 120 to 150 cm) and the rows it targets",
   "artefact": "scripts/migrations/data_20261224220443_2026-12-24-research-run-12-eu-de.sql connections block",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "3455",
   "claim_attacked": "run 11's repair of findings 742 and 743 left no quote that is cut before its duty",
   "method": "read rows 3450 to 3455 with their settings, links and translations",
   "artefact": "scripts/migrations/data_20261224211155_2026-12-24-research-run-11-topics-en.sql source_value_extractions inserts",
   "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "REF-00139",
   "claim_attacked": "quotes, values, units and comparators of the run's 575 rows are what the three texts print",
   "method": "matched every quote against the logged text with whitespace removed, every value against its quote, read section 4.2.1 of the regulation line by line and Figure 4 on the page image",
   "artefact": "retrieval-log/session_2026-12-24-research-run-12-eu-de/846c3044c1745df7.p0013.png and the two full-text files",
   "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "gap_handfixes", "subject_key": "session_2026-12-24-research-run-12-eu-de",
   "claim_attacked": "the 22 hand-set settings of rows 119 to 157 are recorded where hand fixes are recorded",
   "method": "counted gap_handfixes rows and gaps of the session and read the migration header; the log file alone holds them",
   "artefact": "scratchpad/session_2026-12-24-research-run-12-eu-de/spot-repairs.jsonl",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01193",
   "claim_attacked": "authors, titles and years of REF-01192 and REF-01193 are what the documents print",
   "method": "compared the stored author rows and titles with the title page of the regulation and the signatures of the position paper, and the file hashes with the manifest",
   "artefact": "retrieval-log/session_2026-12-24-research-run-12-eu-de/4c717b94ef9de69b-full-text.txt and a4b8d4839e003479-full-text.txt",
   "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "REF-00139",
   "claim_attacked": "no figure of the Singapore Code is held twice among the old rows and the 438 new ones",
   "method": "grouped the 470 live rows by parameter, value, unit, comparator and quote; the six groups found are distinct dimensions of one sentence",
   "artefact": "scripts/migrations/data_20261224220443_2026-12-24-research-run-12-eu-de.sql",
   "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01193",
   "claim_attacked": "REF-01193 is tier 2 as a national evidence-based standard",
   "method": "ran derive_tier for the stored type with both scopes and compared scope with jurisdiction; tier 2 depends on scope national for a paper of three countries, and the OD-176 answer named four other sources",
   "artefact": "sessions/session_2026-12-24-od-176-organisations.md",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01185",
   "claim_attacked": "a professional body's position statement that cites no study is tier 5 national framework until OD-181 is answered",
   "method": "read line 23 of run 11's repair migration and finding 757; the grade was moved after the critic withheld the question and you ruled it stays",
   "artefact": "scripts/migrations/data_20261224211155_2026-12-24-research-run-11-topics-en.sql line 23",
   "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-24-resea-REF-01193-ID",
   "claim_attacked": "the groups graded and linked for the three sources are groups the texts concern",
   "method": "read every ID, DEM, LMB, DEAF and LPA link with its basis and compared linked groups with graded groups per source",
   "artefact": "retrieval-log/session_2026-12-24-research-run-12-eu-de/4c717b94ef9de69b-full-text.txt page 2",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-934",
   "claim_attacked": "six searches listed no document of the European Disability Forum and no comment of a disability organisation on the European standard",
   "method": "read the saved result lists; search 531 lists a draft position of the Forum on the standardisation request, with no candidate and no word in the note",
   "artefact": "retrieval-log/session_2026-12-24-research-run-12-eu-de/299c10946ca4b773.json",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "base_parameters", "subject_key": "138",
   "claim_attacked": "the new terms and parameters name what they measure and do not double held ones",
   "method": "read the 52 new terms and 14 new parameters with their definitions against the held vocabulary by keyword",
   "artefact": "scripts/migrations/data_20261224220443_2026-12-24-research-run-12-eu-de.sql terms and base_parameters blocks",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L8-query-shape", "subject_table": "search_candidates", "subject_key": "687",
   "claim_attacked": "the documents of candidates 687, 693, 694 and 695 are at dead addresses and the Internet Archive could not be reached",
   "method": "asked the archive's availability service for each address (four have snapshots) and read the manifest, which shows one malformed archive request in the run",
   "artefact": "retrieval-log/session_2026-12-24-research-run-12-eu-de/manifest.jsonl",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "3536",
   "claim_attacked": "a failure the Singapore Code states for blind people reached a row flagged as harm",
   "method": "searched the Code for statements of failure and read the row that quotes the note to Figure 18",
   "artefact": "retrieval-log/session_2026-10-30-ramp-spec-pages-rebuild/846c3044c1745df7-full-text.txt PDF page 34",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-24-resea-REF-01193-DEAF",
   "claim_attacked": "the mismatch notes, source notes, gap and topic link of REF-01193 say what the paper says",
   "method": "read the five pages against each text; deaf people are not named, no cooker or washing machine is named, and the paper gives three population figures",
   "artefact": "retrieval-log/session_2026-12-24-research-run-12-eu-de/4c717b94ef9de69b-full-text.txt",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "119",
   "claim_attacked": "the hand fixes of runs 11 and 12 are what their logs say and nothing else was changed by hand",
   "method": "compared every logged after-value with the cell (62 lines over both runs) and listed every UPDATE in the three migrations",
   "artefact": "scratchpad/session_2026-12-24-research-run-11-topics-en/spot-repairs.jsonl and the run 12 file of the same name",
   "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "REF-00139",
   "claim_attacked": "every row marked verified was shown to a second reader in the content it now has",
   "method": "matched the 315 verified rows by quote, value, unit and comparator against the seven review inputs; all match, seven settings were reworded later",
   "artefact": "scratchpad/session_2026-12-24-research-run-12-eu-de/work/review_part_1.json and parts 2 to 7",
   "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "search_candidates", "subject_key": "663",
   "claim_attacked": "run 11's repaired candidate notes name a committed file that holds their figures",
   "method": "counted the cited figures in the named transcript",
   "artefact": "transcripts/harness_c9d53366/main.jsonl",
   "verdict": "SURVIVED"}
]
```
