Critic's report on research run 32, HEAD 398c570, with value session 3's repairs (part A) first. Database opened read-only; no file written; nothing fetched. I ran out of the fifteen minutes before part B was finished: what I did not reach is listed at the end and is NOT clean, only unread.

Lines of each part-A migration actually read:
- `scripts/migrations/data_20261226200544_*`: all 32.
- `scripts/migrations/data_20261226200541_*`: statement tally by table for all 969 lines; the text of the statements themselves only in a truncated preview (first and last statement). I read instead the scripts that made them, whole: `V3/work/r1.py` to `r5.py`, `c5.py` to `c8.py`, and checked their results in the live rows.
- `scripts/migrations/data_20261226200743_*`: statement tally only (242 lines); its three answers (326 to 328) read in the database.
- The 651 + 198 `specification_extraction_links` and the 103 + 6 `convergence_sources` inserts of part A were not read row by row.

# Findings, worst first

**1 (HIGH). The questions printed beside the changed answer still describe the old one. Parameter 34, gates 43, 44, 45.**
- Answers 341, 343, 344, 346, 347, 348 now show 1 % ○ from REF-01264.
- The live, unresolved questions on the same cells were raised by value session 3 at 20:04 and were not touched by run 32 (no gate raised after 20:10 by any session).
- Gate 45 (BLIND, b210, A-NOSIGHT): "The 2 percent (1:50) is from the handbook of the British organisation RNIB ... A guide by five Belgian associations gives the same."
- Gates 43 and 44 (MOB, d465, A-REACH; A-EFFORT): "the guide by five Belgian associations behind this figure allows 2 percent only where it is really needed".
- Neither names the Italian union, the 1 %, the 140 cm, or why the mark fell from ● to ○. A reader sees "1 % ○" and a paragraph explaining "the 2 percent".
- Command: `select gate_id, raised_at, resolved_at, detail from determination_gates where parameter_id=34`.

**2 (HIGH). Row 10007 says "= 1 %"; the law it names as its origin says "at most 1 %". The answer now shuts out a level footway.**
- Row 10007: `comparator '='`, `root_ref_id REF-01039`. Answers 341 to 348 (six cells) carry `value_min = value_max = 1.0`; the answers they replace had `value_min NULL, value_max 2.0`.
- The held text of REF-01039, `retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/3ad61c8f3686ff66-full-text.txt` line 1148: "La pendenza trasversale massima ammissibile è dell'1%."
- The handbook (page 54, lines 1645 to 1650 of `23f5cbe1243ee104-full-text.txt`): "un elementare principio richiamato dalla normativa: il mantenimento della pendenza trasversale all'1% per almeno 140 cm."
- The parameter is `lower_is_better`, and gates 43/44 open with "No slope to the side is better still". An exact 1 % contradicts that on the same page.
- No row of REF-01039 exists on parameter 34 (`select ... where parameter_id=34 and ref_id='REF-01039'` returns nothing), so the decree's own sentence, which is in a held payload, is carried by no extraction (standing subject 4).

**3 (HIGH). The warrant that moved the wheelchair answers does not exist in the source it names. Row 10007, links MOB, d465, A-EFFORT.**
- Each link: basis `context`, reason "A slope to the side costs a person who uses a wheelchair effort and turns the chair aside", `connection_ref_id REF-01161`.
- REF-01161 is the Norwegian test of ramps, doors and turning. Its payload names cross slope three times only, as the column heading "Tverrfall" in appendix tables E-2 and E-3 and in one footnote on a regulation (lines 11432, 11693, 11708). It holds no row on parameter 34. It reports nothing about effort or steering on a cross slope.
- The warranting words, "disabili motori", come from a complaint, not from the rule: "questi interventi sono ancora limitati a problematiche legate quasi sempre solo ai disabili motori, senza tenere in considerazione anche i disabili visivi." The handbook does not say the 1 % is for wheelchair users.
- These three links are the only reason answers 341 (MOB), 343 (d465) and 344 (A-EFFORT) left "at most 2 % ●". This is the same fault value session 3's reader corrected on row 7389 ("the source named says nothing of a slope to the side").
- The split is also unexplained: A-REACH and d450 keep 2 % ● while MOB, of which they are aspects on this page, shows 1 % ○.
- Related, not checked against payloads: 15 more links of this run name REF-01161 for ramp slope (rows 10227 to 10230, 10310), four of them warranted by the words "problemi di orientamento o mobilità".

**4 (MEDIUM). The origin of row 10007 is stated twice and the two statements disagree.**
- `root_ref_id = REF-01039` (DM 236/89) and `echo_of = "DM 236/89 and DPR 503/96: the handbook says only 'the law'"`.
- The handbook says "normativa" and names no decree. Which decree is the session's reading, not the source's. `work/fix1.py` lines 15 to 16 cleared `root_ref_id` on other rows for exactly this reason ("the text of the decree held as REF-01039 has no such words") but left it on 10007.
- "per almeno 140 cm" is not in the decree's sentence at line 1148; the setting presents the whole phrase as "a basic principle recalled by the law".
- Setting: the decree's 1 % stands in its clause on paths belonging to buildings; the row's setting is "streets and squares, Italy; footways and pedestrian areas". The 2 % it displaces for BLIND (rows 5361, 8758) is for ways to and around a building. The settings differ and nothing on the page says so.

**5 (MEDIUM). Co-1 credit reaches wheelchair cells on a passage no wheelchair user wrote.**
- Answers 341, 343, 344 (parameter 34) and 333 to 335 (parameter 9, door width) moved `tier_basis` from T2 to CO1+T2.
- The MOB grade is PARTIAL, and its own note says: "Whether the author of the chapter uses a wheelchair is not said; nobody else of the group is named." The chapter is on toilets, by one member of an association of people with a stoma.
- Page 54 is by the union's working group, speaking of "disabili motori" in the third person. Co-1's warrant is co-production by the people concerned; here it is blind authors speaking about wheelchair users.
- The mark is still ○ on 34 because of the norm rule, but on parameter 9 the mark is ● with CO1 in its basis.

**6 (MEDIUM). Part A: pass 60's finding 1223 is called REPAIRED and the rule it cited is still broken. Relation 1332.**
- Rule (`.claude/skills/run-pipeline/SKILL.md` line 426): "Judge only where the two figures are about the same element, setting and measurement, for every group they are recorded for."
- 8814 carries d450; 2600 does not. 2600 carries d445; 8814 does not. The repair wrote the d450 difference into the reason and kept the judgment. The d445 difference is not mentioned at all.
- Saying the asymmetry is not the same as the rule being met. This is a dispute recorded as a repair.

**7 (MEDIUM, doctrinal half withheld). Part A: finding 1220 is called REPAIRED; the judgment the finding said should not exist was recorded again.**
- Rule (line 428): "First look for a recorded finding of worse results at the more accommodating value ... Where there is one, record no judgment."
- Row 9966 now records, as a harm finding, that one person did worse at 50 cm than at 45, 40 and 35 cm. Relation 1332 judges 1000 mm the same case as 500 mm regardless.
- Factually the new reason holds against the report: table C-4 row "D 3 1 2 2 4 4 4 4 4 4"; "Fra 140 cm snubredde og smalere kunne ikke testpersonen åpne døren, fordi testpersonen ikke klarer å nå dørhåndtaket"; "Jo lenger unna veggen dørhåndtaket er, jo lettere er det å nå det" (line 2717).
- Whether a finding of more trouble at 500 than at 450, with nothing tried above 500, bars a judgment in favour of 1000 is for the owner. The disposition should not read REPAIRED until that is answered.

**8 (LOW). Part A: GAP-1316 miscounts.** "two of its people in powered wheelchairs had somewhat more trouble at 450 or 500 mm than at some smaller distances". Table C-4 shows three wheelchair rows with that pattern: D "3 1 2 2 ...", F "1 2 1 1 ..." and G "2 2 1 1 1 ...". G is "Allround rullestol med hjelpemotor", a manual chair with a motor. One rollator row (J "1 2 1 1 1 ...") shows it too.

**9 (LOW). Part A: the untrue note survives the recompute, and its disposition contradicts itself.**
- Answers 316 to 318, worked out again at 20:04, still store "the figure is taken from a building rule or standard" for a government agency's preference, and still `value_min = value_max = 1000` for "minst 70 centimeter, men helst 1 meter".
- Finding 1228 is disposed `PROVISIONAL-DISPUTED` with the text "Accepted, not disputed".

**10 (LOW). Part A: finding 1226's repair is words in a setting; the cell that states the fact is unchanged.** 36 live rows of REF-01261 still carry `echo_of = 'Norma SIA 500'`, beside settings that now say the summary "does not say of each measure that it comes from there". 7 rows carry the hedged form. `select echo_of, count(*) from source_value_extractions where ref_id='REF-01261' and retired_at is null group by 1`.

**11 (LOW). Part A: the BLIND links added to 8757 and 8758 are typed `context` through another source (REF-01139, REF-01223) though the guide's own "VOOR WIE" box names the group.** The box belongs to the criterion "Zonder treden noch drempels en vlak"; q66b says truly that the danger named for them is an unmarked step.

# What held

- **REF-01264 contributors.** All 16 stored names are in the payload. Page 2 gives the coordinator and twelve members, thirteen in all, in the stored order; Manfrino and Chissotti (page 184 region, line 5821) are credited. The union is the author row. "noi cittadini ciechi e ipovedenti" is at line 5774. BLIND EXACT is warranted.
- **REF-01265 author.** "Beatrix Jeannottat, consulente Casa e prodotti, UPI" and the suggested citation "Jeannottat B. Scale: ..." are in the colophon (lines 1983, 2003).
- **CONF-0013 after the hand change.** The evidence cell no longer says a higher seat helps; the direction reason on parameter 54 says "it lets the seat be raised". I did not read pages 148 to 152 myself.
- **Row 9966 and relation 1331** (part A) agree with the report and table C-4.
- **Answers 326 to 328** exist, 600 mm ○, created 20:07 after row 9965.

[NULL: REF-01264 and REF-01265 author rows against their payloads — examined, nothing found]
[NULL: Norwegian report lines 2265 to 2296, 2708 to 2719 and table C-4 against relation 1332's reason and row 9966 — examined, nothing found beyond findings 6 to 8]

# Not reached (unread, not clean)

- REF-01265's four-column tables and whether each figure sits under its column.
- The ten Italian searches (exec 704 to 713), their notes against the saved result lists, and the twelve candidates.
- `term_aliases`, `term_adjudications`, TERM-602, GAP-1317 to GAP-1320, `source_scans` notes, relations' `stated` and `to_kind`.
- CONF-0012 and pages 133, 148 to 152 of the handbook.
- REF-00578 beyond its source row (which says HTTP 403, abstract only, `no-full-text`).
- The second readers' `*_out.json` files.
- The 353 translations of this run.

```json adversarial-findings
[
  {"lens": "L7-recognition", "subject_table": "determination_gates", "subject_key": "43, 44, 45", "claim_attacked": "the question printed beside slope to the side describes the answer now shown", "method": "listed every gate on parameter 34 with its raise time: the live ones were raised at 20:04 by value session 3 and still say 'The 2 percent (1:50) is from RNIB' and 'behind this figure allows 2 percent', while answers 341 to 348 show 1 % from the Italian handbook", "artefact": "scratchpad/session_2026-12-26-research-run-32-circulation-and-stairs-it/work/answers_compared.txt", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "10007", "claim_attacked": "the figure is 1 % with comparator '=', taken from DM 236/89", "method": "read the decree's held text, line 1148: 'La pendenza trasversale massima ammissibile è dell'1%'; the row stores '=' and six answers store value_min = value_max = 1.0 on a lower-is-better measure; no row of REF-01039 carries the sentence", "artefact": "retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/3ad61c8f3686ff66-full-text.txt line 1148", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L1-existence", "subject_table": "extraction_lens_links", "subject_key": "10007 MOB, d465, A-EFFORT", "claim_attacked": "REF-01161 shows that a slope to the side costs a wheelchair user effort and turns the chair aside", "method": "searched the Norwegian payload for every word for cross slope: three hits, all the column heading Tverrfall or a regulation footnote in appendix E; no row of REF-01161 is on parameter 34; the warranting words 'disabili motori' come from a complaint about other works, not from the rule", "artefact": "retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt lines 11432, 11693, 11708", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "source_value_extractions", "subject_key": "10007", "claim_attacked": "root_ref_id REF-01039 and the setting 'a basic principle recalled by the law' state the origin truly", "method": "compared root_ref_id with echo_of on the same row ('the handbook says only the law') and with page 54, which says 'normativa' and names no decree; the 140 cm is not in the decree's sentence; fix1.py cleared root_ref_id on other rows for the same reason", "artefact": "retrieval-log/session_2026-12-26-research-run-32-circulation-and-stairs-it/23f5cbe1243ee104-full-text.txt lines 1645 to 1650", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "specifications", "subject_key": "341, 343, 344, 333, 334, 335", "claim_attacked": "CO1 belongs in the tier basis of the wheelchair cells", "method": "read the MOB grade's own note ('Whether the author of the chapter uses a wheelchair is not said') against page 54, where blind authors speak of 'disabili motori' in the third person; the one MOB contributor wrote the toilet chapter only", "artefact": "retrieval-log/session_2026-12-26-research-run-32-circulation-and-stairs-it/23f5cbe1243ee104-full-text.txt page 54", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "adversarial_findings", "subject_key": "1223", "claim_attacked": "pass 60's finding that the same-case judgment breaks 'for every group they are recorded for' is repaired", "method": "listed live group links: 8814 has d450 and 2600 has not, 2600 has d445 and 8814 has not; relation 1332's reason names the first difference and keeps the judgment, and does not name the second", "artefact": "scratchpad/session_2026-12-26-value-session-3/work/r1.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "extraction_relations", "subject_key": "1332", "claim_attacked": "a finding of more trouble at 500 mm than at 450 mm, with nothing tried above 500, does not bar judging 1000 mm the same case as 500 mm", "method": "read the rule at SKILL.md line 428 against row 9966 and the report; the reason's facts hold against table C-4 and lines 2278 to 2296, so what is left is how the rule reads, which is the owner's", "artefact": "retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt", "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L2-fidelity", "subject_table": "gaps", "subject_key": "GAP-1316", "claim_attacked": "two people in powered wheelchairs had somewhat more trouble at 450 or 500 mm than at smaller distances", "method": "parsed table C-4: rows D (3 1 2 2), F (1 2 1 1) and G (2 2 1 1 1) all show it, and G is a manual chair with a motor", "artefact": "retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt table C-4", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "specifications", "subject_key": "316, 317, 318", "claim_attacked": "the answers worked out again after the critic no longer call an agency's preference a building rule", "method": "read value_note, value_min and value_max of the live answers: the sentence and the bare 1000 stand; finding 1228 is disposed PROVISIONAL-DISPUTED with the text 'Accepted, not disputed'", "artefact": "scripts/migrations/data_20261226200544_2026-12-26-value-session-3.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "REF-01261, 36 rows", "claim_attacked": "pass 60's finding that the rows state as fact which norm each measure comes from reached the cell that states it", "method": "grouped echo_of over the source's live rows: 36 still say 'Norma SIA 500' beside settings that now say the summary does not say so", "artefact": "scratchpad/session_2026-12-26-value-session-3/work/r1.py", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L3-independence", "subject_table": "extraction_lens_links", "subject_key": "8757, 8758 BLIND, b210, A-NOSIGHT", "claim_attacked": "the links added for people who see little are typed for what warrants them", "method": "read page 35 of the Belgian guide: its own for-whom box names them, yet the links are typed context through REF-01139 and REF-01223", "artefact": "retrieval-log/session_2026-12-26-research-run-28-reading/4d6b11cb3f952fa1-full-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L5-population", "subject_table": "evidence_source_authors", "subject_key": "REF-01264, REF-01265", "claim_attacked": "the stored contributors are the people the documents name, and the blind co-producers are all credited", "method": "searched each stored name in the source's own saved text: thirteen working-group members on page 2 in stored order, Manfrino and Chissotti credited, Jeannottat in the Swiss colophon; 'noi cittadini ciechi e ipovedenti' at line 5774", "artefact": "retrieval-log/session_2026-12-26-research-run-32-circulation-and-stairs-it/23f5cbe1243ee104-full-text.txt and 50bcbacbee2578b1-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "specifications", "subject_key": "326, 327, 328", "claim_attacked": "room beside a door for blind people was worked out after the finding added to the measure", "method": "compared created_at of answers 326 to 328 (20:07) with the retirement of 291 to 293 and with r5.py", "artefact": "scratchpad/session_2026-12-26-value-session-3/work/r5.py", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "704-713", "claim_attacked": "the ten Italian searches found no lived-experience page and no occupational therapy body", "method": "Not attacked because the time allowed ran out before the saved result lists were opened; the notes on the searches and the twelve candidates are unread.", "artefact": null, "verdict": "NOT-ATTACKED"}
]
```

Files this report rests on:
- /home/user/guidebook/scratchpad/session_2026-12-26-value-session-3/work/r1.py (also r2.py to r5.py, c5.py to c8.py)
- /home/user/guidebook/scripts/migrations/data_20261226200544_2026-12-26-value-session-3.sql
- /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-32-circulation-and-stairs-it/23f5cbe1243ee104-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/3ad61c8f3686ff66-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-32-circulation-and-stairs-it/work/answers_compared.txt