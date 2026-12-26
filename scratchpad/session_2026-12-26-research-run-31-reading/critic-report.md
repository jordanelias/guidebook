# Critic of research run 31 (subject a3cda5c9, = HEAD): report

Database opened read-only (`mode=ro`); nothing written, no suite run. Order followed: A, then B. I ran well past the fifteen minutes; what was not reached is listed before the closing block.

D = `/home/user/guidebook/scratchpad/session_2026-12-26-research-run-31-reading/`, R = `/home/user/guidebook/retrieval-log/session_2026-12-26-research-run-31-reading/`, P29 = `/home/user/guidebook/scratchpad/session_2026-12-26-research-run-29-circulation-and-stairs-bel-nl/`, M29 = `/home/user/guidebook/scripts/migrations/data_20261226173425_2026-12-26-research-run-29-circulation-and-stairs-bel-nl.sql`.

## Part A item 1: how many lines I read

M29 has 173 newline-terminated lines and a 174th with no trailing newline (the `extraction_relations` UPDATE), which `wc -l` does not count. I read all 174, with two limits:

- **Lines 126-152** (27 `gap_occurrences` rows for HTTP 404/503/403 and curl failures): read to 420 characters each, which is the whole payload; the cut tails are the dedupe key, stamp and session.
- **Lines 32-45** (the 14 findings): read to 900 characters each, then checked by script. Every `claim_attacked`, `method` and `artefact` equals `P29/critic-report.md`'s closing block (14 findings, 0 mismatches). I read their verdict cells in the live table, not in the file.

The header totals hold: 99 inserts and 20 updates, counted per table.

## Findings, worst first

**1. MEDIUM (A1, pass 57): findings are disposed REPAIRED for repairs M29 did not make.**
- Finding 1171 named three faults in the author rows of REF-01255: order altered, "Studiebureau" dropped, the mobility commission uncredited.
- M29 line 51 adds one row (670, `Regionale Commissie van Mobiliteit`, position 6) and line 23 writes a note. No position is changed.
- Live contributor order: BCBS 1, Blindenzorg Licht en Liefde 2, NVHPH 3, Espace Mobilité 4, MIVB 5.
- Payload `retrieval-log/session_2026-12-26-research-run-29-circulation-and-stairs-bel-nl/c2d5988837e413df-full-text.txt` lines 4354-4368: "BCBS … Blindenzorg Licht en Liefde … Espace Mobilité – Studiebureau … MIVB … NVHPH vzw … alsmede aan alle leden van de Regionale Commissie van Mobiliteit en in het bijzonder aan de subcommissie " personen met beperkte mobiliteit "".
- The subcommittee, the body thanked "in het bijzonder", has no row; it stands in the note only.
- Finding 1169 ("marked as such on its rows") is also REPAIRED. `harm_finding` is still 0 on 9391, 9393, 9398 and 9423, and `P29/qc-report.md` itself says "Accepted in part … No harm mark".
- 1174 is REPAIRED while the same report says the order fault "cannot be repaired".
- Command: `select finding_id,verdict,disposition from adversarial_findings where pass_id=57`; `select position,corporate_name from evidence_source_authors where ref_id='REF-01255' order by position`.

**2. MEDIUM (B, REF-01263, R1 and admission): the admitted document is in no saved search list, and two of R1's first kinds were never searched for it.**
- `search_executions` 619 now reads "ADMISSION LINKED … REF-01263 (candidate 829): This earlier search listed it as a lead".
- The list `retrieval-log/session_2026-12-26-research-run-20-gbr-en/95535ac283c7a0cf.json` holds the 2022 HTML pages only; `grep -l april-2026` over run 20's lists returns nothing.
- The April 2026 PDF was reached in this run by navigation: `R/manifest.jsonl` shows the 2022 pages, then `/collections/building-standards/`, then the publication page, then the file.
- Candidates 829 (2022, clause 4.1) and 830 (2022, clause 4.2) are both ADMITTED and resolved to one source that is another edition and the whole of section 4. The candidate notes say "not the 2022 page of the lead"; the note on 619 does not.
- R1's `strata_order` is `[co1, sr_meta, standard_eb, co2]` (`governance/research-contract.yaml` line 110). Under this slug with jurisdiction GBR the only executions are 616-621: co1, co1, co2, code, national_fw, code. No `sr_meta` and no `standard_eb` search exists for GBR.
- For CHE-IT all four kinds exist (run 30), and the petition's address is in exec 703's list `471f84dd7ce60010.json`; that half holds.
- Caveat: if R1's unit is slug by language, not by jurisdiction, EN searches under other jurisdictions may cover the two kinds. I did not check that.

**3. MEDIUM (A1, M29 line 77, S3): the repair of finding 1170 answered "two live adjudications contradict each other" by adding more.**
- Line 77 writes adjudication 1789 for observation 1758 ("verzorgingskussens"): NOT-OURS, "no provision is held for it".
- Nine minutes later 1792 names TERM-597 for the same observation, and run 30 added 1834.
- `term_adjudications` has no withdrawal column, so four live rows stand for one observation: 1781 (TERM-289, "the term is the bench"), 1789 (not ours), 1792 and 1834 (TERM-597).
- Run 30's 1834 says "in place of the two earlier decisions"; three exist.
- Observation 1761 likewise carries 1784 (TERM-360) and 1788 (TERM-595, line 76). Observation 94 carries 85 (DEFERRED, "the owner's to rule") and 1790 (NOT-OURS, line 78).
- I did not establish whether readers take the latest row; if none does, the first row wins by accident.
- Command: `select * from term_adjudications where observation_id in (1758,1761,94)`.

**4. MEDIUM-LOW (B, context links): the wheelchair-space reason and source are stamped on rows about neither passing nor turning.**
- All 114 links citing REF-00468 (Anthropometry of Wheeled Mobility) carry one sentence: "It decides whether a person who uses a wheelchair gets through or can turn there".
- Row 9615 is a crossfall: "with a crossfall of not more than 1 in 50, if required to prevent standing water" (quantity 111, slope of a level floor area). Links 32877-32879.
- Row 9683 is a lift door sensor: "fitted with sensors that will prevent injury from contact with closing doors". Links 33084-33086.
- Neither decides whether a wheelchair gets through or turns, and an anthropometry report is not a source on crossfall or door sensors.
- The other 108 sit on movement space, door width, corridor width, platform and lift car sizes, passing places and a projection that narrows a corridor (9647); those fit.
- The 30 links on REF-01161 sit on ramp gradient, path slope and cross slope; the 6 on REF-01186 on thresholds. Those fit.

**5. MEDIUM-LOW (B, aliases): three words are filed under terms their own adjudications say they do not name.**
- Alias 3942, "strobe lighting", BROADER of TERM-013 (visual fire alarm, "Strobe/flashing light fire alarm for deaf/HoH users"). Source: "targeted lighting interventions, such as strobe lighting, might help people with HI by providing nonverbal directional signals". Adjudication rationale: "Flashing light for any purpose; the term is the fire alarm". The row itself (9886) is under TERM-028 wayfinding.
- Alias 3933, "rampe estraibili", NARROWER of TERM-089 (ramp, "built as a discrete element … on a route"). Source: "Tutti i convogli devono disporre di sistemi di accesso sicuri per sedie a rotelle pesanti (rampe estraibili)". Rationale: "Ramps that slide out of a vehicle". Row 9833 is filed under TERM-089.
- Alias 3932, "catena della mobilità", BROADER of TERM-048 (circulation route). Rationale: "The whole journey, vehicle and ticket included; the term is a way through a building".
- This is the shape of run 29's finding 1170.

**6. LOW-MEDIUM (B, answers on contrast, L3): the review is named as support for an answer whose governing source it restates.**
- `D/work/answers_compared.txt`: 23 of 25 answers are "the same in every cell"; the two on quantity 8 (b210 205 to 257, BLIND 206 to 258) DIFFER. Their convergence rationale gains "supporting (non-governing) T3: REF-00522".
- All four REF-00522 rows on quantity 8 are `excluded` in `specification_extraction_links` for 257.
- The only one with a figure, 9888 ("around 65%"), has `echo_of` 'Manandhar and others 2022' and `root_ref_id` REF-00530, which is a governing source of 257.
- So the sentence names a second voice that is the first voice repeated. The shown value (70 points, stated) did not move.
- Any statement that all 25 are unchanged is wrong by two; I found no such sentence in `D/README.md`.

**7. LOW (B, REF-00522): one row cites the goggle study and does not say so.**
- Payload line 127: "three that involved healthy adults with simulated visual impairment ( Belir, 2018 ; Belir, 2021 ; Rousek & Hallbeck, 2011b )".
- Twelve live rows cite Belir 2021 or Rousek & Hallbeck 2011b in their text. Eleven say so in `setting`, in words Table 1 supports ("blindfolded, and observer"; "healthy adults wearing simulation goggles").
- Row 9884 (low lighting, four studies cited, 2011b among them) says only "no level is given".
- Rows resting on Table 2 without an inline citation were not mapped.

**8. LOW (A1, M29 wording).**
- Line 23 quotes the page foot between quote marks with hyphens throughout; the payload prints en dashes in two patterns (lines 66, 167). It is not verbatim.
- Lines 168-171 put one sentence in the notes of four rows: "advice that takes control away from the person". On 9391 the source says the stairlift is "voor mensen die bang zijn om de trap te nemen of dat niet alleen kunnen". A belt on a stairlift for a person afraid of the stairs is not self-evidently loss of control; the other three (locked windows, switches outside, carer-run entry) are.
- Line 48 leaves `base_parameters.notes` beginning with " || CORRECTED" and holding both whole rationales.

**9. LOW (B): one live row was read by nobody but its writer.**
- Row 9958 (door or window that opens across a route, TERM-237), written 19:04 after the readers finished, is `preliminary`. `D/reader-faults.md` says so. It is in the committed state unread.

**10. LOW (B, REF-01262): the Co-1 proof is not in the repository.**
- `R/302342a62a08b2b2.html` (145,061 bytes) is on disk and in the manifest, but not in `git ls-files`; the petition PDF and the session page are committed.
- A fresh clone cannot repeat the D-0178 check without fetching the page again.

## What held

- **M29 line 29, translation 5302** ("sits up or stands up"): the passage is "tijdens rusten of slapen … als iemand gaat zitten of staan … als iemand opstaat om naar het toilet te gaan" (`85c5a2ead7c3d47d-full-text.txt` lines 625-630). The stored sha256 equals the sha256 of row 9424's `claim_text`.
- **Line 48, rationale of quantity 34**: every clause traces to a live row (7402, 7403, 7470, 5362, 7389). "Many rules allow a slight slope only to let water run off" is borne by rows 687, 906, 3523 and 8758.
- **Line 54, GAP-1272**: camera day and night (lines 613-616), device worn on the body (1034), strap (1017). I did not check the page numbers.
- **Line 68, "Sixteen numbered files"**: lines 124-139 are 16 occurrences of 404.
- **Line 73, scan 282**: "~40% lower … in healthy adults, yet lower by only ~30% in pwMS" and the treadmill caveat are at lines 289-291 of `8d9b7673bf7cd511-full-text.txt`.
- **Lines 160-163**: appended through `amend-search --append-note` (`P29/work/qc_apply.py` line 41), not by hand. `P29/spot-repairs.jsonl` holds 21 lines, all on `term_aliases`.
- **Line 174**: relation 1228 was changed and put back; live `stated` and `to_kind` are both 'unnamed'.
- **Verbatim, run 31**: 380 of 380 live rows (289, 28, 63) have their `claim_text` in the payload, whitespace-normalised. No row carries an exemption.
- **REF-01262 authors**: "Autrici/tori: Bea Stadler, Djamel Bourbala, Cyrill Scheuber" (payload page 1) equals the three author rows.
- **REF-01262 warrant**: in the members list on disk, Bourbala (GE) and Scheuber (NW) stand under "Disabilità fisiche" and Stadler (LU) under no kind, as the MOB note says. The committed session page reads "riuniti in quattro commissioni, hanno elaborato rivendicazioni politiche concrete e redatto sedici petizioni".
- **Grades**: EXACT for MOB rests on two authors under physical disabilities and says wheelchair use is not told. PARTIAL for BLIND, DEAF and ID says no author is of the group; the list holds members under visual, hearing and cognitive kinds.
- **Tier 6, code**: `governance/tier-system.md` line 22 names Approved Document M at T6, and the database holds it and the Irish guidance document M at tier 6 `code`. The Scottish handbook is the same kind.
- **Edition**: committed `R/222d11371187f3ad.html`: "This handbook applies to a building warrant submitted on or after 6 April 2026".
- **Row 9888**: the Australian 30% and AS 1428.1:2021 are in the payload (lines 388, 439); 13 and 15 people in Table 1.
- **Direction**: a pattern search over the 393 rows of the run found 11 direction-shaped sentences. None is on a quantity without a direction: 9602 and 9603 are on quantity 148, 9745 on quantity 12, both already set.

## NULL statements

- [NULL: bibliographic fields of REF-01262 and REF-01263 against the logged payloads — examined, nothing found]
- [NULL: 380 live claim texts against three payloads — examined, nothing found]
- [NULL: direction stated for a quantity that has none, 393 rows by pattern — examined, nothing found]
- [NULL: `D/spot-repairs.jsonl` — the file does not exist; I did not diff the migration for hand SQL]

## Not reached

- **A2**: of run 30's first repair migration (194 lines) I read lines 19-33, 61-85 and 119-123. I did not read its 24 findings, 31 occurrences, 43 extraction statements, 23 lens-link statements or line 194, nor the second migration (35 lines), `P30/critic-report.md`, `P30/qc-report.md` or `P30/work/qc_apply.py`. Nothing is claimed of them.
- **A1**: the page numbers in GAP-1272, the figures in GAP-1285, the image behind row 8707's new setting, and "used no walking aid" in scan 282.
- **B**: the figures of REF-01263 against their clauses beyond the verbatim check (no value, unit or comparator was read against its sentence; my numeric check printed no count and may have had no subject); the eight page images; the 30 translations; the readers' `*_out.json` files; the three counts in `D/reader-faults.md` (70 of 337, 9 of 113, 1 of 11); the 759 context links without a source; the 26 and 36 harm marks one by one; the 80 unnamed `insufficient` relations beyond 12; whether a `same_case_as` was owed; standing subject 4 beyond what GAP-1299 and GAP-1300 declare; `D/issues.jsonl`; the composed title of REF-01263 against the handbook's title page.

```json adversarial-findings
[
  {"lens": "S1-harm-reached-row", "subject_table": "adversarial_findings", "subject_key": "1169, 1171, 1174 (pass 57)", "claim_attacked": "run 29's second migration repaired the findings it is named as the repair of", "method": "read the migration's 174 lines against each finding: for 1171 it adds author row 670 and a note and moves no position, so the contributor order still differs from the thanks page and the specially thanked subcommittee has no row; for 1169 harm_finding stays 0 on 9391, 9393, 9398, 9423 while the adjudicator's report says accepted in part; all three are disposed REPAIRED", "artefact": "retrieval-log/session_2026-12-26-research-run-29-circulation-and-stairs-bel-nl/c2d5988837e413df-full-text.txt lines 4354-4368", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S4-sequence", "subject_table": "search_admissions", "subject_key": "619/REF-01263", "claim_attacked": "REF-01263 was admitted through the search that listed it, after every kind of search R1 puts first", "method": "searched run 20's saved lists for the April 2026 address (absent; only 2022 pages are listed), read the manifest for how the file was reached (navigation in this run), and listed the executions under the slug with jurisdiction GBR: co1, co1, co2, code, national_fw, code, with no sr_meta and no standard_eb; not checked whether R1's unit is the language rather than the jurisdiction", "artefact": "retrieval-log/session_2026-12-26-research-run-20-gbr-en/95535ac283c7a0cf.json and governance/research-contract.yaml line 110", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "term_adjudications", "subject_key": "1789 (observation 1758); 1788 (1761); 1790 (94)", "claim_attacked": "the repair of finding 1170 left one standing adjudication per observation", "method": "listed every adjudication of observations 1758, 1761 and 94: line 77 of the migration writes NOT-OURS 'no provision is held for it', overturned nine minutes later by 1792 (TERM-597); four live contradictory rows stand for 1758, two for 1761, two for 94; the table has no withdrawal column and run 30's 1834 counts two earlier decisions where three exist", "artefact": "scripts/migrations/data_20261226173425_2026-12-26-research-run-29-circulation-and-stairs-bel-nl.sql lines 76-78", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "extraction_lens_links", "subject_key": "32877-32879 (row 9615), 33084-33086 (row 9683)", "claim_attacked": "REF-00468 and its reason are named only where room to pass or turn is meant", "method": "grouped the 114 links citing REF-00468 by quantity and provision and read the rows of the three smallest groups: 9615 is a crossfall against standing water and 9683 a lift door sensor against injury, both carrying 'It decides whether a person who uses a wheelchair gets through or can turn there'", "artefact": "retrieval-log/session_2026-12-26-research-run-31-reading/7897b543773c822c-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "term_aliases", "subject_key": "3942, 3933, 3932", "claim_attacked": "the alias types and adjudications of the run fit their terms", "method": "read all 40 aliases beside term definitions and adjudication rationales: strobe lighting for directional signals is filed under the visual fire alarm while its row is under wayfinding; a ramp that slides out of a train is filed under the built ramp; the mobility chain, vehicle and ticket included, under a way through a building; each rationale concedes the misfit", "artefact": "retrieval-log/session_2026-12-26-research-run-31-reading/80d22fee15ebc056-full-text.txt page 2, and retrieval-log/session_2026-12-06-visual-aids-wayfinding/d819eebdb5637c99-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L3-independence", "subject_table": "convergence_assessment", "subject_key": "answers 257 and 258 (quantity 8)", "claim_attacked": "the 25 recomputed answers say the same as before and REF-00522 adds an independent voice on contrast", "method": "read answers_compared.txt (23 the same, 2 differ in convergence rationale), then the links of answer 257: all four REF-00522 rows are excluded and the only one with a figure, 9888, has root_ref_id REF-00530, a governing source of the same answer", "artefact": "scratchpad/session_2026-12-26-research-run-31-reading/work/answers_compared.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L5-population", "subject_table": "source_value_extractions", "subject_key": "9884 (REF-00522)", "claim_attacked": "every row resting on a study of blindfolded or goggled sighted people says so", "method": "found the review's sentence naming the three simulated studies and Table 1's descriptions, then listed the twelve live rows whose text cites Belir 2021 or Rousek and Hallbeck 2011b: eleven say so in the setting, 9884 does not; rows resting on Table 2 without an inline citation were not mapped", "artefact": "retrieval-log/session_2026-12-06-visual-aids-wayfinding/d819eebdb5637c99-full-text.txt lines 127, 159-160, 249-250, 350", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01262, REF-01263", "claim_attacked": "the authors, title and edition of the two new sources are those of the payload and not written from memory", "method": "compared the three author rows and the title with page 1 of the petition, and the edition date with the publication page: 'Autrici/tori: Bea Stadler, Djamel Bourbala, Cyrill Scheuber'; 'applies to a building warrant submitted on or after 6 April 2026'; the composed title of REF-01263 was not checked against the handbook's title page", "artefact": "retrieval-log/session_2026-12-26-research-run-31-reading/80d22fee15ebc056-full-text.txt page 1", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "the 380 live rows of REF-01263, REF-01262 and REF-00522 written by run 31", "claim_attacked": "each recorded sentence stands in the payload it is attributed to", "method": "normalised whitespace and searched every live claim_text in its payload: 289, 28 and 63 rows, none missing, none exempt; values, units and comparators were not read against their sentences, and standing subject 4 was not sampled beyond GAP-1299 and GAP-1300", "artefact": "retrieval-log/session_2026-12-26-research-run-31-reading/7897b543773c822c-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01263; REF-01262", "claim_attacked": "tier 6 code is right for guidance under a binding standard, and Co-1 for the petition is proven", "method": "read the tier table (Approved Document M is named at T6) and the tiers held for Approved Document M and the Irish guidance document M; for Co-1, found all three authors in the organiser's list of the 44 elected members on disk and the organiser's sentence that the members wrote the sixteen petitions; the list itself is not committed", "artefact": "governance/tier-system.md line 22, and retrieval-log/session_2026-12-26-research-run-31-reading/f8536cc2bf5f7761.html", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01262-MOB", "claim_attacked": "two of the three authors stand under physical disabilities in the organiser's list and for the third the list names no kind", "method": "stripped the saved members page to text and read the entry of each author: Bourbala (GE) and Scheuber (NW) carry 'Disabilità fisiche', Stadler (LU) carries a party and no kind; the page is on disk and in the manifest but not committed", "artefact": "retrieval-log/session_2026-12-26-research-run-31-reading/manifest.jsonl (entry 302342a62a08b2b2.html, on disk only)", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "base_parameters", "subject_key": "the 29 quantities without a direction that run 31 wrote rows on", "claim_attacked": "no sentence recorded by this run states a direction for a quantity that has none", "method": "searched the 393 live rows for comparative and minimise/maximise wording: 11 hits, of which those on a quantity (9602, 9603 on 148; 9745 on 12) are on quantities whose direction is already set; a pattern search, so a direction put in other words would be missed", "artefact": "retrieval-log/session_2026-12-26-research-run-31-reading/7897b543773c822c-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": null, "claim_attacked": "a zero-yield search of this run was a real absence", "method": "Not attacked because this is a reading run that made no search; the searches it admitted through are attacked under S4-sequence.", "artefact": null, "verdict": "NOT-ATTACKED"}
]
```
