# Critic of research run 27 (HEAD e592597), report as handed back

Database `/home/user/guidebook/data/guidebook.db` opened read-only; nothing was written. Order followed: A, then C. **Part B (run 26's two repair migrations) was not reached at all.**

## What I read whole, sampled, and did not reach

**Read whole**
- The brief; the last critic's report (`scratchpad/session_2026-12-26-value-session-2/critic-report.md`).
- Value session 2's `work/b1.py` to `b4.py`, `read_E_out.json`, `reader-faults.md`, `spot-repairs.jsonl`.
- Every `same_case_as` row, and every `determination_gates` row on parameters 3, 5, 9 and 24.
- All live answers on those parameters, and the full link list of specification 154.
- This run's gaps, searches 673 to 680 with every address in their eight logged payloads, the twelve candidates, the retrieval manifest, the 25 relations, the 4 condition rows and the 41 aliases.
- `answers_compared.txt`, `recompute.py`, the run's `spot-repairs.jsonl` and `reader-faults.md`.
- The colophon and foreword of REF-01252 and the head of REF-01253.

**Sampled**
- REF-00468's saved text: the door passage, the width table and the door-width conclusion.
- The German rule's annex A2.3.
- Nine of this run's 283 live figures against the Brussels text.
- Context-link reasons, grouped, with 19 rows opened.
- Second-reader output files: counts, first faults, and eight rows checked for whether the fault was applied.
- Adjudications: only the seven that are not NAMES-EXISTING.

**Not reached**
- Part B entirely.
- The two value-session-2 migration files as SQL (I read the scripts that produced them and the live rows).
- `report_rest.txt` and the claim that the derived text loses the report from article 19 on.
- Any page image.
- The 297 translations.
- The `named_in_text` links.
- The 41 NAMES-EXISTING adjudications.
- The CAWaB guide's content.
- `clauses_*.json`.
- The rendered pages.

---

## Findings, worst first

**1. HIGH: the blocking check K02 is red at HEAD on ten live answers, and the run's own comparison says nothing differs.**
- Claim (brief, and `recompute.py` docstring): the answers new figures reach were worked out again "so that they account for every figure held (check K02)".
- K02 (`scripts/tests/test_db_integrity.py`, about line 1152) asks every live answer to link every live figure of its parameter. `recompute.py`'s `WHICH` took only parameter 3 and the MOB, d465 and A-REACH cells of 5, 9 and 24.
- Left behind:
  - 116, 117, 118 and 135 (door width; BLIND, A-NOSIGHT, b210, d450): 11 unlinked figures each.
  - 126 (turning circle, A-SIZE): 20 unlinked.
  - 139 to 143 (threshold; d450, A-STABLE, BLIND, A-NOSIGHT, b210): 4 each (8570, 8623, 8648, 8702).
- `work/answers_compared.txt` ends "the same in every cell" thirteen times and never names these ten.
- Command: `python3 scripts/tests/test_db_integrity.py | grep -A2 "K02"` prints `[✗] K02 ... (25 examined)` and `10: spec 116 (param 9): 11 extraction(s) unaccounted ...`.

**2. HIGH: the blocking check C04 is red on both newly admitted sources.**
- REF-01252 and REF-01253 are stored `metadata_quality='COMPLETE'` with no DOI, no `doi_resolution_outcome` and no `verified_by_tool`. They are the only two rows the predicate returns.
- REF-00996, which the brief gives as the model for REF-01253, carries `NO-MATCH`.
- Command: same test run, `[✗] C04 ... 2 COMPLETE rows lack doi with no acceptable explanation`.

**3. MEDIUM: one connection source and one sentence stand on 408 context links across 26 quantities, and the source cannot carry many of them.**
- Reason on all 408: "It decides whether a wheelchair can pass, stand, turn or come close", `connection_ref_id` REF-00468.
- Rows it sits on include:
  - 8469, edge protection 5 cm on the open side of a ramp;
  - 8465, 8491, 8498, 8526, 8622, floor slope of 2 percent, two of them for shower drainage;
  - 8495, a parking place "zo dicht mogelijk bij de toegankelijke ingang";
  - 8442 and 8448, 10 m between turning spaces;
  - 8500, desk height 80 cm.
- REF-00468's saved text has no occurrence of "cross slope", "edge protection", "curb" or "parking" (`grep -c -i` on `retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt`: 0 each).
- Why it matters: `.claude/skills/run-pipeline/SKILL.md` line 320 says a context link without a connection source is thin and its value takes ⚠. Naming a study that does not treat the subject removes that mark without warrant.
- Command: `select basis_reason,count(*),count(distinct x.parameter_id) from extraction_lens_links k join source_value_extractions x using(extraction_id) where k.created_by_session='session_2026-12-26-research-run-27-bel-nl' and connection_ref_id='REF-00468' group by 1`.
- The REF-01161 reason for slopes (15 links, 3 figures) fits a study of wheelchair and rollator use on slopes; I did not open its text.

**4. MEDIUM (part A): finding 1114 of pass 54 is disposed REPAIRED, and the thing it named is unchanged.**
- The finding: 900 mm is a toilet-door figure shown for every door, and unconditioned.
- Today: extraction 7509 is still unconditioned, with setting "door of a toilet in a building for the public or a workplace". Specifications 144 to 146 still show 900 with `value_min` = `value_max` = 900, an exact value, while open gate 16 says "the 900 mm is not a most value".
- Only the question's wording changed (`b2.py`, q9).
- Run 27 extends the same uneven treatment: it wrote condition rows 8718 to 8720 to mark the 95 cm doors as entrance doors, and left the governing toilet door bare.

**5. MEDIUM: `has_unverified_sources` was emptied by hand on 147 and 149; on 147 the stated reason is narrower than the column.**
- `spot-repairs.jsonl` reason: "no source that governs the value is unverified". True of the governing sources (REF-01025, REF-01029, REF-01147, REF-01161, all VERIFIED).
- But 147 has `conditioning` links from REF-01002 and REF-01019, both UNVERIFIED. REF-01002 is the source of open gate 2 on this same cell.
- The update is in no migration as its own statement: `grep -c 'has_unverified_sources" = 0'` on the run's migration gives 0, so the value rides inside the INSERT. The log is the only trace.
- 149 has unverified sources only among excluded links.

**6. MEDIUM: R1 is said more favourably than the record supports.**
- Brief: no page of a disabled people's organisation "that could be fetched and holds measures, except the CAWaB guide".
- (a) Search 680's payload lists two files of the Belgian Disability Forum on article 9. Both answered 404 (manifest). Only the Fevlado file became a candidate; the forum's 2023 working document on accessibility is in no candidate row, and no archive attempt for it is in the manifest.
- (b) Candidate 935, the UZ Leuven occupational-therapy sheet, was "fetched and read" (3 pages) and "not admitted: the run had its three sources". That is a quota reason, not an evidence one, and two tier-5 sources from the `code` search were admitted instead.
- (c) All four "first kind" searches are scoping searches on one engine, WebSearch. 678 (NOOZO) returned mostly Dutch, not Flemish, pages by its own note. That is a query-shape failure recorded as a result; no second shape was tried.
- What holds: the notes of 673, 674, 676, 677 and 679 match their payloads, address by address.

**7. LOW: REF-01002's new `processing_blocked_reason='no-full-text'` rests on a request that examined nothing.**
- The December attempt was to the TRID record page, not to a full-text route. It was a `curl exit 35` with 0 bytes and no status (`issues.jsonl` line 9; manifest sha `e3b0c442…`, the hash of empty input).
- The recorded sentence ("asked again ... gave no answer") is honest.
- The block is defensible only on September's seven routes and the owner's ruling of 2026-09-25 quoted in `verification_note`. No archive attempt was logged this run.

**8. LOW (part A): the setting of 988 attaches the 20-person limit to the wrong clause.**
- Stored: "for escape routes that serve up to 20 people and where people do not meet others coming the other way: the route itself is to be 1.00 m wide".
- Source (ASR V3a.2, A2.3 (2), saved text lines 996 to 1004): 1.00 m is required whenever there is no meeting; "bis 20 Personen für Türen" limits only the reduction to 0.90 m. The limb "bis 5 Personen für Einbauten, Einrichtungen oder Türen" is dropped.
- Gate 17 (q9w) says it correctly.

**9. LOW (part A): gate 18 (q24) quotes the starker half of the American result.**
- "44 percent ... against 6 percent at a door with none" is right for pushing (lines 4189 to 4190).
- The next sentence gives pulling: 18 percent at door 3 against 14 and 11.
- The gate names the confounds, a closer and a narrower door, so this is omission rather than error.

**10. LOW: REF-00995's stored title and pages still describe one article.**
- `pub_title` ends "(artikel 19, versie in werking vanaf 31/03/2011)" and `pages` is "Artikel 19 §1 (1°–4°)", while scan 275 says `text_scope` full and 140 figures come from the whole rule and its report.

**11. LOW: three alias types point the wrong way or are too wide.**
- "verlaagd gedeelte" is BROADER than "reception counter"; the lowered part is a part of the counter.
- "contactgevoelige rand" is SYNONYM of "reopening device"; it is one kind of such device.
- "werkgewicht van de deur" is SYNONYM of "operating force", defined as force to operate hardware.

**12. LOW: relation 1111 names one of two rules the quote names.**
- Quote: "In de verordening van het Brussels Hoofdstedelijk Gewest en de provinciale verordening van West-Vlaanderen ...". `to_label` holds Brussels only.

---

## What held

- **Judgments 1088 and 1089 (13 mm for thresholds).**
  - ADA 13 mm "if provided" and Nova Scotia 13 mm bevelled, against RNIB's 15 mm "where it cannot be avoided", is the like-for-like clause match the last critic asked for.
  - The 19 mm in 2379's setting is for existing or altered thresholds only, as the reason says.
  - 1085 is withdrawn with the reason the critic gave.
  - The 5 mm (2758) is now excluded and named in the note of 154 as "held beside it".
  - The answer is a tier-6 figure shown under ○ in place of a tier-2 one; the note says so.
- **Gate 16 (q9) figures.** 860 mm, 1008 mm (width table, power chairs), 1041 mm "did not increase the difficulty", and "could pose some problems" are all in the source. 950 mm (267) and 1000 mm (175) match their rows.
- **Gate 17 (q9w).** Matches the German clause; 800, 850 and 750 mm match governing rows 3691, 6321 and 7220.
- **Gate 11 (q5).** 2100, 2500 and 1525 mm match 4084, 4083 and 4082; 2500 mm "to accommodate our entire study sample" is at line 3159.
- **Gates 18 to 20.** Now state the Australian rule as an "or" list with 15 mm as the fallback, as reader E asked. The 4180 harm mark and its `insufficient` relation are live.
- **Bibliography of REF-01252.** "Opgesteld door: Julie Martin en Stéphanie Herman van AccessAndGo-ABP vzw", the four members of the "Gebruikersgroep PBM" stored as contributors, "© Brussel Huisvesting", "Brussel, december 2025". All match. Atingo and Plain-pied ("Nagelezen door") are not stored.
- **Bibliography of REF-01253.** "Private Stichting Toegankelijk Vlaanderen", "Versie – augustus 2025" match.
- **Tier 5 for REF-01252.**
  - The payload does not support Co-1: the user group's part is nowhere described.
  - It does not support tier 2: the foreword calls the writers "verenigingen die gespecialiseerd zijn in toegankelijkheid", not an organisation of disabled people.
  - The region publishes it as its own standard.
  - Whether OD-175's rule for accessibility institutes (as REF-01161's notes apply it) reaches AccessAndGo-ABP is a question for the owner, not a fact I can settle.
- **Tier 5 for REF-01253.** Same publisher and kind as REF-00996.
- **"No new `same_case_as`".** Of the new figures only 8623 (1 cm) and 8561, 8589, 8646 (95 cm) are more accommodating than an answer. Turning has 150 and 180 cm against 1800 mm; ramps have 10, 8.3 and 6.25 percent against 5; thresholds otherwise have 2 and 5 cm. REF-01252 is outside the governing set anyway.
- **Second readers.** All 283 live figures of the run were in some reader's packet. The eight faults I traced were applied or the row retired.
- [NULL: the seven adjudications that are not NAMES-EXISTING — examined, nothing found]
- [NULL: `stated` and `to_kind` on relations 1091 to 1115 against their quotes — examined, nothing found beyond finding 12]
- [NULL: nine sampled figures (8459, 8461, 8488, 8557, 8570, 8623, 8648, 8660, 8702) against the saved text — examined, nothing found]

```json adversarial-findings
[
  {"lens": "S4-sequence", "subject_table": "specifications", "subject_key": "116,117,118,126,135,139,140,141,142,143", "claim_attacked": "the answers that new figures reach were worked out again so that every live answer accounts for every figure held (K02)", "method": "ran scripts/tests/test_db_integrity.py and compared each live answer's links with the live figures of its parameter: ten live answers lack this run's figures, K02 is red, and answers_compared.txt never names them", "artefact": "scratchpad/session_2026-12-26-research-run-27-bel-nl/work/recompute.py", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L1-existence", "subject_table": "evidence_sources", "subject_key": "REF-01252, REF-01253", "claim_attacked": "the two new sources are complete records", "method": "ran the C04 predicate: both are COMPLETE with no DOI and no NO-MATCH on record, and they are the only two rows it returns, so the blocking check C04 is red", "artefact": "scripts/tests/test_db_integrity.py", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L3-independence", "subject_table": "extraction_lens_links", "subject_key": "408 context links of this run with connection_ref_id REF-00468 and the reason 'It decides whether a wheelchair can pass, stand, turn or come close'", "claim_attacked": "REF-00468 establishes the connection between wheelchair users and each of these figures", "method": "grouped the links by reason and quantity and searched the saved text of REF-00468: one study and one sentence carry 26 quantities, among them edge protection, floor slope for drainage and distance of a parking place, none of which the text mentions", "artefact": "retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "adversarial_findings", "subject_key": "1114", "claim_attacked": "finding 1114 (900 mm of a toilet door shown for every door, unconditioned) was repaired", "method": "read extraction 7509, specifications 144 to 146 and gate 16: the figure is still unconditioned and shown as exactly 900 mm, only the question's wording changed, and run 27 conditioned the 95 cm entrance doors while leaving it bare", "artefact": "scratchpad/session_2026-12-26-value-session-2/work/b2.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "specifications", "subject_key": "147", "claim_attacked": "no unverified source bears on the ramp answer, so has_unverified_sources may be emptied by hand", "method": "listed the sources behind every link of 147: the governing ones are verified, but conditioning links come from REF-01002 and REF-01019, both UNVERIFIED, and REF-01002 is the source of open gate 2 on the same cell", "artefact": "scratchpad/session_2026-12-26-research-run-27-bel-nl/spot-repairs.jsonl", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "search_executions", "subject_key": "673-680", "claim_attacked": "no page of an organisation of disabled people could be fetched that holds measures, except the CAWaB guide", "method": "read every address in the eight logged payloads against candidates and manifest: the Belgian Disability Forum's 2023 working document on accessibility answered 404, is no candidate and has no archive attempt; candidate 935 was read and passed over because the run had its three sources", "artefact": "retrieval-log/session_2026-12-26-research-run-27-bel-nl/manifest.jsonl", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "678", "claim_attacked": "the search for an opinion of NOOZO found none", "method": "read the payload: most results are from the Netherlands, as the note itself says; one engine, one query shape, no second attempt, so the zero is a query-shape failure rather than an absence", "artefact": "retrieval-log/session_2026-12-26-research-run-27-bel-nl/dd2895f25045a956.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L6-contrary", "subject_table": "evidence_sources", "subject_key": "REF-01002", "claim_attacked": "the record supports that its text cannot be had", "method": "read the manifest and issues log: the one new attempt was to the index record page and ended in curl exit 35 with 0 bytes; the block stands only on September's seven routes and the owner's ruling of 2026-09-25", "artefact": "scratchpad/session_2026-12-26-research-run-27-bel-nl/issues.jsonl", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "988", "claim_attacked": "the corrected setting of 988 states the German clause", "method": "read ASR V3a.2 A2.3 (2) in the saved text: 1.00 m holds whenever nobody comes the other way and the 20-person limit bounds only the reduction to 0.90 m at doors; the setting ties the limit to the 1.00 m and drops the 5-person limb", "artefact": "scratchpad/session_2026-12-26-value-session-2/work/b1.py", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "determination_gates", "subject_key": "18", "claim_attacked": "the question on thresholds tells the American door result fairly", "method": "read section 3.3.16 of REF-00468: 44 against 6 percent is the pushing result; pulling was 18 against 14 and 11 percent and is left out", "artefact": "retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt lines 4189-4194", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "evidence_sources", "subject_key": "REF-00995", "claim_attacked": "the source row describes what was read", "method": "compared pub_title and pages with scan 275: the title still says article 19 and pages says Artikel 19 §1, while the scan says the whole rule and its report were read", "artefact": "scripts/migrations/data_20261226150304_2026-12-26-research-run-27-bel-nl.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "term_aliases", "subject_key": "3747, 3755, 3752", "claim_attacked": "alias types of the new Dutch terms are right", "method": "read each alias beside its term's definition and the source's sentence: a lowered part of a counter is filed as broader than the counter, a contact-sensitive edge as a synonym of any reopening device, a door's opening weight as a synonym of hardware operating force", "artefact": "scripts/migrations/data_20261226150304_2026-12-26-research-run-27-bel-nl.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "1111", "claim_attacked": "the relation names what the quote names", "method": "read the quote: it names the Brussels rule and the provincial rule of West Flanders; to_label holds the first only", "artefact": "retrieval-log/session_2026-12-26-research-run-27-bel-nl/d1c5bac99a304245.html", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "1088, 1089", "claim_attacked": "the American and Nova Scotian 13 mm are the same case as the British 15 mm", "method": "compared clause to clause as the last critic did for 1085: each is the most a threshold may be where there is one; the 19 mm in 2379's setting is for existing thresholds only; 1085 is withdrawn and the 5 mm stands excluded and named in the note of 154", "artefact": "scratchpad/session_2026-12-26-value-session-2/work/b1.py", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "determination_gates", "subject_key": "11, 16, 17, 19, 20", "claim_attacked": "every figure the open questions on parameters 5, 9 and 24 name is in its row and source", "method": "checked 860, 1008 and 1041 mm and 'could pose some problems' in REF-00468, 2500 mm at line 3159, the German 0.90, 1.00 and 1.50 m, and the governing rows 3691, 6321, 7220, 267, 175, 4082 to 4084", "artefact": "retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01252, REF-01253", "claim_attacked": "authors, contributors, publisher and year are the payload's own", "method": "read the colophon on PDF page 87 and the head of the sheet: two named writers of AccessAndGo-ABP, four named wheelchair users as user group, Brussel Huisvesting, December 2025; Toegankelijk Vlaanderen, version of August 2025", "artefact": "retrieval-log/session_2026-12-26-research-run-27-bel-nl/58932d61036b1786-full-text.txt lines 4290-4314, and 577baa38f49dd79a-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01253", "claim_attacked": "tier 5, national_fw, as the agency's handbook REF-00996", "method": "compared publisher, kind and stored tier with REF-00996 and read the sheet's own words: advice of the agency, binding nobody, naming no study and no user", "artefact": "retrieval-log/session_2026-12-26-research-run-27-bel-nl/577baa38f49dd79a-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01252", "claim_attacked": "tier 5 rather than disabled people's own work or a disability organisation's guidance", "method": "The payload supports neither Co-1 (the user group's part is not described) nor a self-description as an organisation of disabled people (the foreword says associations specialised in accessibility); whether OD-175's rule for accessibility institutes reaches the writers' association is the owner's to say.", "artefact": null, "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L5-population", "subject_table": "source_value_extractions", "subject_key": "8623, 8561, 8589, 8646", "claim_attacked": "the only new figures more accommodating than an answer are the 1 cm shower rim and the 95 cm doors, and both are rightly kept apart", "method": "listed every new figure on parameters 3, 5, 9 and 24 against the live answers and read condition rows 8718 to 8721 against the source sentences", "artefact": "scratchpad/session_2026-12-26-research-run-27-bel-nl/work/answers_compared.txt", "verdict": "SURVIVED"},
  {"lens": "L7-recognition", "subject_table": "evidence_source_authors", "subject_key": "REF-01252 contributors 653-656", "claim_attacked": "the four wheelchair users stay credited and nothing is claimed of them that the source does not say", "method": "compared the four contributor rows and gap GAP-1248 ('what the four wheelchair users named ... said' is owed) with the colophon, which lists them as user group and says nothing of what they did", "artefact": "retrieval-log/session_2026-12-26-research-run-27-bel-nl/58932d61036b1786-full-text.txt lines 4299-4303", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": null, "subject_key": null, "claim_attacked": "recorded mismatch notes are true against the payload", "method": "This run's census shows no population-match rows written, and I did not reach run 26's grades, which are part B.", "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S3-containment", "subject_table": null, "subject_key": null, "claim_attacked": "run 26's two repair migrations changed only what their findings named", "method": "Part B was not reached in the time given; neither migration, qc-report.md, qc_apply.py nor answers_compared_2.txt was opened.", "artefact": null, "verdict": "NOT-ATTACKED"}
]
```