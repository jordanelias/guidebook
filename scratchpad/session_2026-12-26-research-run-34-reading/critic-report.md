Adversarial pass on research run 34 at HEAD bcc082f. The database was opened read-only; nothing was written or fetched. Part A was done first and took most of the time, so part B is thin and most of the "start here" cells were not reached. They are listed at the end as not examined, not as clean.

Paths:
- D33 = /home/user/guidebook/scratchpad/session_2026-12-26-research-run-33-denmark-da
- R33 = /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-33-denmark-da
- R = /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-34-reading
- M33 = /home/user/guidebook/scripts/migrations/data_20261226215442_2026-12-26-research-run-33-denmark-da.sql

## Findings, worst first

**1. MEDIUM. A, row 10317: it is not "awaiting a reader"; it cannot be marked, and live questions lean on it.**
- Claim: D33/qc-report.md says of 10317 "A next reader may mark it"; the run 34 brief says only "still preliminary".
- What happened: D33/work/r1_out.json has `{"id": 10317, "ok": true}`. The verb then refused (D33/refusals.jsonl line 33): "extraction_status='verified' requires a full-scope reading of REF-01039 that covers parameter 34 … the strongest covering reading is scan 293 at text_scope='fragment', method='pre-screen'."
- Failure: no reader can mark this row until a full-scope reading of the decree is recorded. Neither the qc-report nor the brief says so.
- What rests on it: live gates 52 to 55 say "The Italian decree of 1989 on buildings has the same figure as the most that is allowed". Row 10007 takes its `<=` and its `root_ref_id` (REF-01039) from the decree. Both lean on a row the write path refuses to verify and a source read as a fragment.
- The row's content holds: line 1148 of /home/user/guidebook/retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/3ad61c8f3686ff66-full-text.txt reads "La pendenza trasversale massima ammissibile è dell'1%." letter for letter. The value, the `<=` and the clause 8.2.1 are right.
- Show: `sed -n 33p D33/refusals.jsonl`; `select extraction_status from source_value_extractions where extraction_id=10317`.

**2. MEDIUM. A, finding 1254 "REPAIRED": the reading that verified the sole row behind a ● answer left no trace of what it read.**
- D33/work/r1_out.json is ten lines of `"ok": true` and `"missing": []`. No word of any source is quoted back.
- On that file alone, M33 line 209 marks 10686 verified (the only row stating 200 mm for quantity 78). Lines 203 to 208 re-verify 10231, 10329, 10339, 10369, 10517 and 10672. Lines 31, 33 and 34 mark three translations reviewed.
- Failure: a reading and a rubber stamp produce the same file.
- The rows I re-read held: 10686 at R33/tibs-full-text.txt line 1415, 10369 at line 1203, 10317 as above. I did not re-read 10329, 10339, 10517 or 10672 against the payload, only their stored sentences, each of which contains "ca.".

**3. MEDIUM. B, REF-01268: the grade note describes the writer in words the payload does not use, and her stated organisation is not stored.**
- Stored `study_population` (all three grade rows): "An access adviser wrote the text and two members of the branches edited it."
- Payload, R/e1df6b51cc65193c-full-text.txt lines 39 to 46: "Denne publikation er udarbejdet af DH-Vestegnen / Tekst: Ulla Kramer / Fotos: God Adgang / Redaktion: Claus Sørensen, DH Vallensbæk og Erna Christensen, DH Høje-Taastrup / Grafisk layout: Sandgaard Studio". Line 64: "Ulla Kramer, God Adgang".
- Failure: the document never calls Kramer an access adviser. It places her at God Adgang, an access-labelling scheme, not a disabled people's organisation. "Members" is likewise the session's word; the page gives branch names only.
- Not stored: God Adgang (photos, and the text author's organisation) and Sandgaard Studio.
- Bearing on tier: the source is filed tier 2 as disabled people's organisations' guidance, while its one text author is credited to a non-DPO body. That fact is in no cell.
- The four stored names and DH-Vestegnen are on the page; nobody is invented.

**4. MEDIUM. B, turning space for A-SIZE: the conditions the brief asks about decide nothing; the grey filing does.**
- `specification_extraction_links` for specification 376 (quantity 5, A-SIZE):
  - 10730 and 10733 are `excluded`: "figure_role='claim', but REF-01269 is not in the governing set (tier, verification or supersession)".
  - 10743, 10744 and 10749 are `excluded`: "figure_role='finding' asserts no value".
- Effect: the A-SIZE answer is 1850 mm ◐. Gate 63 itself says this comes from a German study "which did not measure it". The only source held that tried very heavy people gives 175 by 175 cm alone and 225 to 325 cm square with helpers (R/c0c043b0b5fec5b5-full-text.txt lines 700 to 770, table 5.01 to 5.10).
- So "the conditions keep a figure out" is the wrong question for this cell: the figures are out whether or not relations 1493 to 1495 exist. Whether a body-size answer should show 1850 mm beside a test that needed 2500 is in the WITHHELD row.
- I checked this for specification 376 only, not for quantities 9 and 3.

**5. LOW-MEDIUM. B, REF-01269 credits: five makers the colophon names are not stored.**
- Payload lines 16 to 23: "Redaktion: Signe Skovgaard Schmidt / Foto/illustration: Lone Sigbrand, Michael Lund, Klaus Lasvill-Mortensen, Matilde Sofie Mustall / Layout: Michael Lund".
- Stored: the five authors only. Their names and order match line 17, and the electronic ISBN matches line 15.
- This is the shape of finding 1262, which run 33 accepted and repaired an hour earlier for REF-01266.

**6. LOW-MEDIUM. A, finding 1252/1253: relation 1478 is recorded as `stated='named'`, but its consequence is the adjudicator's.**
- Note on 1478: "it is no height for things that stand out into a way".
- Source, R33/tibs-full-text.txt lines 1203 to 1204: "Udstillingsmontrer skal anbringes uden for de naturlige gangarealer, og er de designet som åbne stativer, skal de forsynes med en fast markering i 20 cm's højde, som kan mærkes med en stok. Se illustration: Gågademøbel med stokkeværn".
- Failure: these are two demands joined by "og". The source does not say the mark is not for things in the way, and its own caption calls it a cane guard on pedestrian-street furniture, the same "stokkeværn" as the five bars set apart.
- Consequence: the 200 mm ● now rests on row 10686 alone. The shown value is 200 either way.
- Links 36293 to 36295 on the new row 10687 carry `basis_text` "blinde og svagsynede". Those words are not in lines 1197 to 1206. Their reason, "finds the way, the thing or the danger by it", is boilerplate that does not fit a rule keeping stands out of the way.

**7. LOW. A, finding 1255 "REPAIRED": relation 1476 is still live by every column.**
- `withdrawn_reason` is NULL. The withdrawal exists only as a prose prefix in `notes`: "FOUND WRONG and not to be used: …" (M33 line 244; D33/spot-repairs.jsonl line 1).
- Failure: any reader that selects live `condition_on` relations by column gets it. Only the retirement of its from-row 10396 keeps it out of an answer.
- The other hand-written cell, `withdrawn_reason` on 1332, is in the migration (line 243) and in `gap_handfixes` 953 and 954, so the hand writes replay.

**8. LOW. A, finding 1259 "REPAIRED": the new reason is true to the page but slanted.**
- Links 35261 to 35264 now open "Our judgment: the sentence names no group", which mends the fault.
- They go on: "just before, the page names people with a movement disability". Page 54 names them in a complaint: "interventi … limitati a problematiche legate quasi sempre solo ai disabili motori, senza tenere in considerazione anche i disabili visivi" (/home/user/guidebook/retrieval-log/session_2026-12-26-research-run-32-circulation-and-stairs-it/23f5cbe1243ee104-full-text.txt lines 1639 to 1642). The reason offers this as support without saying it is a complaint.
- The heading "Il prodromo della sicurezza pedonale per tutti" is as the reason says.
- "The review found that a wheelchair … takes more force": REF-01239 is a 2022 systematic review of manual wheelchair biomechanics. I did not open its payload.

**9. LOW. A, the adjudicator's own "ca." repair: a known untruth was left in two verified rows.**
- Rows 9433 and 9466 (REF-01041) hold `comparator '='` beside "i en højde på ca. 0,8 m" and "ca. 0,80 m". D33/qc-report.md says they "have the same fault and were left". I did not look for a gap that files them.
- "No live answer exists on these four quantities" holds: `select count(*) from specifications where parameter_id in (39,32,17,117)` returns 0.

**10. LOW. A, finding 1258 "REPAIRED": GAP-1316 still opens with the false sentence.**
- The description reads "The figure shown, 1000 mm, is a Swedish agency's preference", followed by two "|| CORRECTED" tails, the second of which contradicts it. A reader of the first sentence gets the old value.

**11. LOW. A, finding 1262 "REPAIRED": the two added credits are not as the page gives them.**
- The page says "CSU Slagelse afd. For lys"; stored is "CSU Slagelse".
- Signe Find Larsen is credited on the page for photos only; she is stored as `contributor`, like the people who gave content.
- "Rie Ollendorff Architects" (photos and drawings, a firm) is not stored; the person Rie Ollendorff is.
- All fourteen stored names are on R33/320c52fd418334c7.html.

## Attacked and held

- **Finding 1256, relation 1332.** governance/tier-system.md section 8 does say "the same element, setting and measurement", so the new ground is one the text names. I did not find the Belgian words "Deurklink op minimum 50 cm van een inspringende hoek" in a payload; row 8814's sentence does not contain them, and its setting says they are "in the box beside the text".
- **Finding 1261, links 35266 to 35269.** "persona su sedia a ruote" is in the sentence on widenings for turning (decree lines 1127 to 1129), as the new reason says.
- **Finding 1263.** "an architect, an eye doctor, light experts and others" matches the page: one "arkitekt", one "overlæge", "Laboratoriet Lys og Syn", the CSU light department, and "etc.".
- **Gate 59, the new question on quantity 78.** "så stokken kan opfange dem, så man ikke snubler og falder ind under stilladset" is at line 1405. The figures 250, 300, 680, 150, about 100, 100, 51 and 40 mm each match a verified row (5387, 8762, 1143 and 1144, 6660 and 4598, 9795, 9267, 7835, 1413). "No source held asks for 200 mm on things fixed to a wall" holds over all rows of quantity 78.
- **Containment of the adjudicator's changes.** D33/work/answers_compared_4.txt covers quantity 78 only. The other value-bearing changes were four comparators on quantities with no specification row, so no other answer could move.
- **Twin rows 10396 and 10686.** 10396 is retired, so the 20 cm is counted once.
- **The seven condition relations I read** (1487, 1488, 1489, 1492, 1498, 1499 `named`; 1490 `inferred`). The six quote the conditioned sentence itself. For 1490, payload lines 1429 to 1432 stand under figure 5.19 and go on to "en fri åbning på mindst 150 cm", so reading the 110 cm leaf with the 150 cm door is fair.
- **Gates 63, 64 and 65, the sentences on very heavy people only.** 2500 mm with two helpers and 1750 mm alone match table rows 5.04 and 5.05 and rows 10730 and 10743. 1000, 1100 and 1500 mm match rows 10689, 10691, 10696 and 10703. The rest of those three texts was not checked.
- **REF-01269 grey reason.** The five publishers are at lines 26 to 27, the fund at line 28, and "Hjælpemiddelinstituttet (nu Socialstyrelsen)" at line 151. A search for review, fagfælle, følgegruppe and tak til found no outside review. A "styregruppe" is named at line 3278; I did not read who sat on it. OD-172 itself I did not look up.
- **REF-00980 amendment.** Each sentence is true to the logged payloads: publisher 403 (the page is a "Just a moment..." bot challenge, not a paywall page), OpenAlex `is_oa: False, oa_status: closed`, Semantic Scholar `CLOSED`, and the Archive index 429 twice. The amendment admits the Archive "was not asked successfully". So `paywalled` rests on the two indexes, and absence from the Archive is unproven.

## Not examined

- `[NULL: REF-01266 fourteen author rows, REF-01269 five, REF-01268 four, against their payloads for invented names — examined, nothing found]`
- `[NULL: specifications on quantities 39, 32, 17, 117 — examined, zero rows, nothing to move]`
- **Run 32's repair migrations.** For 205747 I read every non-bulk statement truncated to about 330 characters; the bulk inserts (extractions, lens links, specification links, convergence rows, findings) were counted, not read. 205820 was not read beyond its statement count. Gates 48 to 51, inserted and superseded in the same file, and hand-fix 952 on CONF-0013 were not checked against a source.
- **Gates 61 and 62**, written at 21:54 after the adjudicator. "four … had it the other way round" and "with 50 mm five had trouble and two of them could not get through" were not recomputed from table C-4.
- **Part B, not reached:** `term_aliases` and `term_adjudications` (including alias 519), TERM-609 to TERM-613, GAP-1341 to GAP-1345 and the closing of GAP-1124, the context-link reasons and the four naming REF-01005, `source_scans` and mining notes, the `*_out.json` readers and D/reader-faults.md, D/work/answers_compared.txt, the 226 translations, harm marks, and the BAR-partial and MOB-proxy grade notes against the payload (including "the inclusion rule leaves out people over 250 kg").

```json adversarial-findings
[
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "10317",
   "claim_attacked": "row 10317 is only waiting for a next reader, and the questions beside the answers on slope to the side may state the decree's 1 percent as the most allowed",
   "method": "read the last reader's output, which says ok for 10317, and the refusal logged for the verb that followed: no full-scope reading of REF-01039 exists, only scan 293 as a fragment; gates 52 to 55 and row 10007's comparator and root rest on that row",
   "artefact": "scratchpad/session_2026-12-26-research-run-33-denmark-da/refusals.jsonl line 33", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "source_value_extractions", "subject_key": "10686",
   "claim_attacked": "finding 1254 is repaired: the row that alone states the 200 mm was read against the source by an instance that had not written it",
   "method": "read the reader's output named as the warrant; it is ten bare ok flags with no words of any source, so a reading cannot be told from a stamp; the migration marks seven rows and three translations on it",
   "artefact": "scratchpad/session_2026-12-26-research-run-33-denmark-da/work/r1_out.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01268-MOB",
   "claim_attacked": "an access adviser wrote the text and two members of the branches edited it",
   "method": "read the colophon and page 3 of the payload; the writer is given as Ulla Kramer, God Adgang, and is nowhere called an adviser; the editors are given with branch names only",
   "artefact": "retrieval-log/session_2026-12-26-research-run-34-reading/e1df6b51cc65193c-full-text.txt lines 39 to 46 and 64", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01268",
   "claim_attacked": "the guide is tier 2 as disabled people's organisations' guidance and its credits are complete enough to show that",
   "method": "compared stored credits with the colophon; the text author's stated organisation God Adgang, which also supplied the photos, and the layout studio are not stored, so no cell shows that the one text author is credited to a body that is not a disabled people's organisation",
   "artefact": "retrieval-log/session_2026-12-26-research-run-34-reading/e1df6b51cc65193c-full-text.txt lines 39 to 46 and 64", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L5-population", "subject_table": "specifications", "subject_key": "376",
   "claim_attacked": "the conditions recorded on the new turning figures are what holds them beside the A-SIZE answer rather than in it",
   "method": "read the roles of rows 10730, 10733, 10743, 10744 and 10749 under specification 376; all are excluded, the claims because REF-01269 is not in the governing set and the findings because a finding asserts no value, so the conditions decide nothing and the only test with very heavy people cannot reach the answer for body size",
   "artefact": "scripts/migrations/data_20261226215442_2026-12-26-research-run-33-denmark-da.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "specifications", "subject_key": "376",
   "claim_attacked": "1850 mm, from a study that did not measure it, is the turning space shown for body size while a full-size test with men of 205 to 300 kg needed 2250 to 3250 mm with helpers and is held out as grey",
   "method": "whether a grey test with the very population should stay out of the answer for that population is a question of doctrine under OD-172 and the tier rules, not of fact",
   "artefact": null, "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01269",
   "claim_attacked": "all who made the guide are credited",
   "method": "diffed stored rows against the colophon; the five authors match in name and order, while the editor Signe Skovgaard Schmidt, the photo and illustration credits Michael Lund, Klaus Lasvill-Mortensen and Matilde Sofie Mustall, and the layout credit are not stored",
   "artefact": "retrieval-log/session_2026-12-26-research-run-34-reading/c0c043b0b5fec5b5-full-text.txt lines 16 to 23", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "1478",
   "claim_attacked": "the guide names the condition that its 20 cm mark on display stands is no height for things that stand out into a way",
   "method": "read the sentence and its caption; two demands are joined by og, the source does not say the mark is not for things in the way, and it calls the device a stokkeværn on pedestrian-street furniture; the relation is stored as named; links 36293 to 36295 on row 10687 rest on words not in lines 1197 to 1206",
   "artefact": "retrieval-log/session_2026-12-26-research-run-33-denmark-da/tibs-full-text.txt lines 1203 to 1204", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "extraction_relations", "subject_key": "1476",
   "claim_attacked": "finding 1255 is repaired: the wrong condition on scaffolding no longer stands",
   "method": "read the row after the hand repair; withdrawn_reason is NULL and the withdrawal is a prose prefix in notes, so the relation is live by every column and only the retirement of its from-row keeps it out of an answer",
   "artefact": "scratchpad/session_2026-12-26-research-run-33-denmark-da/spot-repairs.jsonl line 1", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "extraction_lens_links", "subject_key": "35261, 35262, 35263, 35264",
   "claim_attacked": "finding 1259 is repaired and the new reason is true to page 54",
   "method": "read page 54; the reason now calls the link a judgment and the heading is as stated, but it offers the page's naming of people with a movement disability as support where the page names them in a complaint that works serve only them",
   "artefact": "retrieval-log/session_2026-12-26-research-run-32-circulation-and-stairs-it/23f5cbe1243ee104-full-text.txt lines 1639 to 1650", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "9433, 9466",
   "claim_attacked": "the adjudicator's repair of figures the guides give as ca. left no row stating exactly what its source states as about",
   "method": "read the two rows the adjudication report names as left; both are verified with comparator = beside sentences that say ca.; no answer exists on their quantity",
   "artefact": "scratchpad/session_2026-12-26-research-run-33-denmark-da/qc-report.md", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "gaps", "subject_key": "GAP-1316",
   "claim_attacked": "finding 1258 is repaired: the open gap agrees with the shown answer",
   "method": "read the description; it still opens with the figure shown, 1000 mm, and is contradicted only by a tail appended to the same cell",
   "artefact": "scripts/migrations/data_20261226215442_2026-12-26-research-run-33-denmark-da.sql line 141", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01266",
   "claim_attacked": "finding 1262 is repaired: the two added makers are stored as the page gives them",
   "method": "read the makers page; the page has CSU Slagelse afd. For lys and stored is CSU Slagelse, Signe Find Larsen is credited for photos and stored as contributor, and the firm Rie Ollendorff Architects is not stored; all fourteen stored names are on the page",
   "artefact": "retrieval-log/session_2026-12-26-research-run-33-denmark-da/320c52fd418334c7.html", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "determination_gates", "subject_key": "59",
   "claim_attacked": "the rewritten question beside the 200 mm states the guide's reason and the other sources' figures truly",
   "method": "read the scaffolding passage for the reason and compared eight named figures with the verified rows of quantity 78, and the sentence that no source asks 200 mm on things fixed to a wall with every row of the quantity",
   "artefact": "retrieval-log/session_2026-12-26-research-run-33-denmark-da/tibs-full-text.txt lines 1404 to 1418", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "1332",
   "claim_attacked": "section 8 lets two figures be judged the same case only where they share the measurement, the ground now stored for the withdrawal",
   "method": "read the paragraph, which asks for the same element, setting and measurement; the Belgian quote in the reason was not found in row 8814's sentence and was not traced to a payload",
   "artefact": "governance/tier-system.md section 8", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "extraction_lens_links", "subject_key": "35266, 35267, 35268, 35269",
   "claim_attacked": "the words of the links on row 10317 are from the sentence on widenings for turning in the same clause, and the row's sentence is the decree's own",
   "method": "read clause 8.2.1 whole and compared the stored sentence letter for letter",
   "artefact": "retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/3ad61c8f3686ff66-full-text.txt lines 1126 to 1148", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "specifications", "subject_key": "373, 374, 375",
   "claim_attacked": "the adjudicator's changes moved no answer but the three on quantity 78",
   "method": "listed every value-bearing change in the apply script and the migration; the four comparator changes are on quantities with no specification row at all, and the comparison file shows only the count of conditioned claims differing on 78",
   "artefact": "scratchpad/session_2026-12-26-research-run-33-denmark-da/work/answers_compared_4.txt", "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "10396, 10686",
   "claim_attacked": "the scaffolding figure written twice is counted once",
   "method": "read both rows; 10396 is retired with a reason and 10686 alone is live",
   "artefact": "scripts/migrations/data_20261226215442_2026-12-26-research-run-33-denmark-da.sql line 209", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "1487, 1488, 1489, 1490, 1492, 1498, 1499",
   "claim_attacked": "the conditions on the new door and kerb figures are the sources' own",
   "method": "compared each quote with the conditioned sentence and read the lines around the double-door sentence, which stand under the 150 cm door; relations 1493 to 1495 were read in the database only",
   "artefact": "retrieval-log/session_2026-12-26-research-run-34-reading/c0c043b0b5fec5b5-full-text.txt lines 1429 to 1432", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "determination_gates", "subject_key": "63, 64, 65",
   "claim_attacked": "the sentences added on very heavy people state the Danish guide's figures truly",
   "method": "compared 2500 and 1750 mm with table rows 5.04 and 5.05 and 1000, 1100 and 1500 mm with rows 10689, 10691, 10696 and 10703; the rest of the three texts was not checked",
   "artefact": "retrieval-log/session_2026-12-26-research-run-34-reading/c0c043b0b5fec5b5-full-text.txt lines 700 to 770", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "evidence_sources", "subject_key": "REF-00980",
   "claim_attacked": "what the amendment says of the refusals is true, and the source is paywalled",
   "method": "read the logged payloads: the publisher's 403 is a bot challenge page, OpenAlex and Semantic Scholar say closed, and both Archive lookups answered 429, which is neither an absence nor a wrong query; the amendment says the Archive was not asked successfully, so its words hold and absence from the Archive is unproven",
   "artefact": "retrieval-log/session_2026-12-26-research-run-34-reading/manifest.jsonl", "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": null, "subject_key": null,
   "claim_attacked": "harm findings of the two Danish sources reached their rows",
   "method": "Not reached: part A took the time allowed, and no harm mark of this run was read against its payload.",
   "artefact": null, "verdict": "NOT-ATTACKED"}
]
```