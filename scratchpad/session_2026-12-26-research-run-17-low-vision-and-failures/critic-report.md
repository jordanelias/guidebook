ADVERSARIAL PASS — research run 17, commit 98a36b59d28bb813115330d7250599a2bc41888f
Database read-only throughout. No web search was made. No suite was run. Scratch scripts: /tmp/critic17/.

## Findings, worst first

### 1. `extraction_relations.stated` is 'unnamed' on all 64 new relations, and is false on at least six (L2, HIGH)
- Artefact: `extraction_relations` 682–745, all `relation='insufficient'`, `to_kind='unnamed'`, `stated='unnamed'`, `to_extraction_id` NULL.
- Claim: the source "gestures at a referent without naming which one" (the column's own definition in the table DDL).
- Where it breaks:
  - **715** (from 5518), label "lift car of 1.4 by 1.1 m". Source p. 82: "The minimum internal dimensions should be 1.4m deep by 1.1m wide. ... **This size** does not allow for larger wheelchairs". The referent is the source's own stated figure, which this run holds as rows 5516 and 5517. It is named, and it is a row.
  - **699** (from 5440), label "buildings lit below the lighting code". Source p. 48: "even the basic **CIBSE recommendations** are seldom implemented". A named standard.
  - **720, 727, 741, 744** (from 5554, 5577, 5642, 5646). Each row's own setting says "the Australian draft of 2009"; 5577's quote is "the current **Draft Standards** do not provide equal, independent and dignified access". A named standard.
- A cell that takes one value on 64 of 64 rows was filled, not judged.
- Command: `select relation,to_kind,stated,count(*) from extraction_relations where created_by_session='session_2026-12-26-research-run-17-low-vision-and-failures' group by 1,2,3`.

### 2. Rows 5581, 5582, 5652, 5653 (REF-01083): the third reader's words went in verbatim, the setting is still not what § 1-2 says, and nobody has read the rows as they stand (L2 + S4, MEDIUM)
- Verbatim application holds: the live `setting` equals `again_3_out.json`'s `correct` string on all four.
- Not re-read: `work/again_4.json` holds the four rows as a packet and there is no `again_4_out.json`. All four are `extraction_status='preliminary'`.
- What the setting still gets wrong, against `retrieval-log/session_2026-12-07-visual-aids-wayfinding-3/2837906ff0b1b8c1-full-text.txt` lines 264–311:
  - § 1-2 (4): "Forskriften gjelder for permanente og midlertidige konstruksjoner og anlegg, med unntak av kapittel 8, **12**, 13 og 14 som gjelder **så langt de passer**." § 1-2 (5) says the same of temporary buildings. § 12-6 (1)–(4) therefore bind constructions, installations and temporary buildings only "as far as they fit". The setting carries no such condition and cites "(§ 1-2 (2) and (3))" only.
  - "farm buildings and those for animals included" rests on § 1-2 (1) d, which the citation omits.
  - "up to 30 m2": the source says "inntil 30 m² **BRA**". The area measure is dropped.
  - "in buildings": § 12-6 (1)–(4) names no building; the regulation's subject is "byggverk: bygning, konstruksjon eller anlegg" (§ 1-3 b).
- The third reader wrote "The rest of the row is right" and missed (4) and (5).
- Quotes, `claimed_value` (Norwegian kept) and section numbers of the four rows match lines 1059–1062. No figure of another paragraph sits under § 12-6: rows 420–425 and 5585–5600 each match lines 1063–1083.

### 3. Figures the handbook takes from the British tactile-paving guidance are stored as its own with no origin named (L3, MEDIUM)
- Artefact: 5374 (64 mm), 5375 (66.8 mm), 5654 (5 mm stud), 5378 (5 mm bar), 5602 (400 mm), 5603 (800 mm): `root_type='committee_assertion'`, `root_ref_id='REF-01223'`, `echo_of` NULL.
- The handbook points to "Tactile Paving Surfaces for further ..." at line 1100 of `e299effc1aad41d6-full-text.txt`. The run's own citation-mining note says "the British guidance on tactile paving (held, REF-01070)". Run 16's CON-0069 already holds 400 mm and 800 mm from REF-01070.
- OD-180 lets the figure stay the handbook's claim "with the rule named". The rule is not named. Of 68 numerical or range rows for REF-01223, one has `echo_of`.
- Failure case: the same 400/800 mm read as two origins at synthesis.
- Not verified by me: that each of the six figures appears in REF-01070; I rest on the handbook's pointer and CON-0069.

### 4. Alias types and attestations (L2 / L4, MEDIUM)
- **Form 158, 'luminance contrast' → TERM-011 'LRV contrast', SYNONYM.** Was a 2026-05 seed (`attestation='unrecorded'`, jurisdiction NULL). This run attested it from REF-01224 and stamped `jurisdiction='AUS'`. The run's own row 420 says of luminance contrast "it is neither LRV points nor stated Michelson". The run attested a SYNONYM that its own extraction denies, and narrowed a general alias to Australia.
- **Form 3492, 'glazed surfaces' → TERM-296 'extent of glass walls and windows', BROADER.** The quote is "all frameless glazed surfaces should be marked in accordance with AS1428.1". It is about marking; TERM-253 'contrasting mark on glass' exists and is where row 5562 for the same sentence is filed.
- **Form 3496, 'ledelinje' → TERM-010 'tactile walking surface indicator', BROADER.** The rationale itself says "may be seen or felt; the clause does not say which". TERM-216 'contrasting line on the floor as a guide' exists. Row 5599 files the clause under TERM-010 as well.
- **Form 3488, 'pull cord' → TERM-417 'help call in a toilet room'.** Row 5544's setting for the same passage says "toilet, bathroom or kitchen"; TERM-515 'emergency call button' exists.
- **All five aliases observed in REF-01083 (tier 6) carry `attestation='other_source'`.** Across the table, 344 of 374 aliases observed in tier-6 sources carry `instrument`. `usage_type` is NULL on all five. Not verified: whether the verb derives this cell or the operator chose it.
- Command: `select a.attestation,s.tier,count(*) from term_aliases a join observed_terms o using(observation_id) join evidence_sources s on s.ref_id=o.ref_id where s.tier>=4 group by 1,2`.

### 5. Candidates settled for reasons the log does not support (L2, MEDIUM)
- **768 EXHAUSTED, "The page no longer exists at its address."** `manifest.jsonl` logs that URL at status 200, 163,318 bytes (`22ff243a…html`). `commands.jsonl` contains one `archive.org` mention in the whole session, and it is for another candidate. Not verified: I did not open the payload, so a soft-404 is possible; the stated reason is still unshown.
- **633 EXHAUSTED, "Cannot be read without payment. By its title it is about a device".** Settled on a title. One Wayback availability query was logged (95 bytes back); no second form was tried.
- **774 EXHAUSTED, "about a code long since replaced and sets no measure of its own".** Under a slug about design that fails, a rights commission's submission on a code's shortcomings is the subject sought; age of the code is not a reason. `tier_guess` 5 for a submission, where the run's own submission (REF-01224) is tier 2.
- **617 ADMITTED with `locator_status='UNVERIFIED'`** while it resolves to REF-01224; 643 is RESOLVED.

### 6. CON-0073 states a cause the source does not (L2, LOW)
- "A car of 1.4 by 1.1 m does not let a wheelchair turn, **so** the controls stand at least 400 mm from the front corner".
- Source p. 83 gives the 400 mm its own reason: "This improves access for people in wheelchairs. Control panels set close to the corner of a lift can be inaccessible." It ties nothing to car size.

### 7. Translations 3637 and 3638 (live rows 5652, 5653) are `status='translated'` with no reviewer (S4, LOW)
- The reviewed translations 3619/3620 belong to the retired rows 5583/5584. The replacements were made after reader D ran.
- Every translation 3617–3636 was translated by `claude-opus-5-6` and reviewed by `claude-opus-5-6 (second reading instance)`: the same model on both sides.
- The English itself is right on all 27; I read each against lines 1059–1083.

### 8. Citation mining marks forward mining done while saying it was not (S4, LOW)
- Both rows: `forward=1` with `deferred_reason` "no citation index was asked for what cites it".
- REF-01224's note names the draft AS 1428.1 and a 2004 research report on wayfinding and says "neither was looked for". No candidate or lead was staged for either.
- Not verified: whether `forward=1` means "attempted" in this schema.

### 9. § 12-6 (3) "tydelig merket" has no row of its own (L2, LOW)
- Row 5652 files the clause under TERM-511 (lighting) and puts "they are to be marked as well as lit" in `setting`. The marking half is a second provision.

### 10. One figure in no row and no gap (L2, LOW)
- REF-01223 p. 6: "32 per cent in citizens 85 and older". The neighbouring 27 per cent is in a gap; this one is not.

## Run 16's repairs (migrations data_20261225043219 and data_20261225043221): they hold
- REF-01217 `pub_year` NULL and note rewritten, as the two lines of `spot-repairs.jsonl` say.
- 5278 `untraced`; 5053 `echo_of` NULL; 5205 retired and 5329 ends "—Participant 3"; 5333 carries the 2400 mm depth; REF-01070 `citation_mining_status='mined'`; pass 41 closed 04:32; eight findings REPAIRED, 862 REJECTED.
- Left as the QC report disputed it: 5279 is still `measurement_primary` with `root_ref_id` NULL for a study reported at second hand.

## Nulls
- [NULL: REF-01223 authors, title, year against PDF pp. 1, 3, 95 — examined, nothing found. Five names in cover order; "Updated in 2023".]
- [NULL: numerical rows of REF-01223 on pp. 42, 60, 82–83 (5429–5433, 5465–5469, 5516–5527, 5602, 5603) — examined, nothing found.]
- [NULL: figures in both payloads with no row — examined by substring match of every number with a unit; only finding 10. The match is loose: it shows a number is present somewhere in the source's rows, not that it has a value cell.]
- [NULL: parameter 94 direction `higher_is_better` — examined, nothing found. "so a larger lift size is better", p. 82.]
- [NULL: the two new terms and their declinations — examined against terms on gratings, guards, headroom and protruding objects; nothing found.]
- [NULL: population grades — examined. REF-01224's note matches lines 30–32; REF-01223's notes match its link counts (DEAF 2, DEAFBLIND 2, LPA 1, LMB 11, MOB 45).]
- [NULL: `results_found` of searches 589–596 against the eight committed result lists — examined, all eight agree.]
- [NULL: tier 2 / `standard_eb` for both new sources against `governance/tier-system.md` line 17 and the three existing `letter` rows — examined, nothing found.]
- Not examined: the 1006 lens links, CONF-0002's cited rows 5500/5507, CON-0072 beyond its figures, the findings notes' wording against the result lists, GAP-1019 to GAP-1024 beyond their first lines, the `.p0028.png` and `.p0041.png` page images.

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "682-745",
   "claim_attacked": "the 64 new relations are rightly stated='unnamed' with to_kind='unnamed'",
   "method": "grouped the session's relations by relation, to_kind and stated (one value on 64 of 64), then read the passages behind 715, 699, 720, 727, 741 and 744: 715's referent is the source's own 1.4 by 1.1 m held as rows 5516 and 5517, 699 names the CIBSE recommendations, the other four name the Draft Standards",
   "artefact": "retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/e299effc1aad41d6-full-text.txt PDF pages 48 and 82, and 0a3f639e8fa8b085-full-text.txt",
   "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "5581",
   "claim_attacked": "the settings of rows 5581, 5582, 5652 and 5653 state the scope of paragraph 12-6 (1) to (4) as paragraph 1-2 gives it",
   "method": "read paragraph 1-2 whole: subsections (4) and (5) apply chapter 12 to constructions, installations and temporary buildings only 'så langt de passer', the farm-building clause is (1) d and is not cited, 'BRA' is dropped from the 30 m2, and the clause's subject is byggverk, not buildings",
   "artefact": "retrieval-log/session_2026-12-07-visual-aids-wayfinding-3/2837906ff0b1b8c1-full-text.txt lines 264-311 and 1058-1062",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "5581, 5582, 5652, 5653",
   "claim_attacked": "a cell changed after it was read was read again as it stands",
   "method": "confirmed the live setting equals the third reader's 'correct' string on all four, then looked for a report on the packet work/again_4.json: none exists, all four rows are preliminary, and translations 3637 and 3638 for 5652 and 5653 are status 'translated' with no reviewer",
   "artefact": "scratchpad/session_2026-12-26-research-run-17-low-vision-and-failures/work/again_4.json (no again_4_out.json beside it)",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "5374, 5375, 5378, 5602, 5603, 5654",
   "claim_attacked": "the tactile-paving figures of RNIB's handbook are its own claims with their origin named",
   "method": "read root_type, root_ref_id and echo_of on the six rows (root REF-01223, echo_of NULL) beside the handbook's pointer to the guidance on tactile paving surfaces and the run's citation-mining note that REF-01070 is held; one of 68 numerical or range rows of the source names an origin. I did not check each figure in REF-01070 itself.",
   "artefact": "retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/e299effc1aad41d6-full-text.txt line 1100",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "term_aliases", "subject_key": "158, 3488, 3492, 3496",
   "claim_attacked": "each new or newly attested alias is typed against the right term",
   "method": "read each alias's quote and rationale against the term list: 'luminance contrast' is attested as SYNONYM of LRV contrast though row 420 says it is neither LRV points; 'glazed surfaces' is filed under extent of glass though the quote is about marking (TERM-253); 'ledelinje' under tactile indicators though the rationale says seen or felt (TERM-216); 'pull cord' under a toilet-room term though the passage covers bathroom and kitchen (TERM-515)",
   "artefact": "scripts/migrations/data_20261226011629_2026-12-26-research-run-17-low-vision-and-failures.sql line 169 and the term_aliases inserts",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "term_aliases", "subject_key": "3493-3497",
   "claim_attacked": "the five aliases observed in the Norwegian regulation are attested 'other_source'",
   "method": "counted attestation by source tier over every observed alias: 344 of 374 aliases from tier-6 sources carry 'instrument', and these five words are the regulation's own; usage_type is NULL on all five. I did not establish whether the verb or the operator sets the cell.",
   "artefact": "scripts/migrations/data_20261226011629_2026-12-26-research-run-17-low-vision-and-failures.sql",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "search_candidates", "subject_key": "768",
   "claim_attacked": "candidates 768, 633 and 774 are settled EXHAUSTED for true reasons, and 617 is settled consistently",
   "method": "compared each why_not_admitted with the manifest and command log: 768's URL is logged at status 200 with 163318 bytes and no archive attempt, 633 is judged by its title after one Wayback availability query, 774 is dismissed for the age of the code it criticises, and admitted 617 has locator_status UNVERIFIED. I did not open 768's payload.",
   "artefact": "retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/manifest.jsonl",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "connections", "subject_key": "CON-0073",
   "claim_attacked": "the lift connection says what the handbook says",
   "method": "read PDF pages 82 and 83: the 400 mm from the front wall is given its own reason ('improves access for people in wheelchairs') and is not tied to the car size, so the description's 'so' is not the source's",
   "artefact": "retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/e299effc1aad41d6-full-text.txt PDF pages 82-83",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S4-sequence", "subject_table": "citation_mining", "subject_key": "REF-01223, REF-01224",
   "claim_attacked": "forward mining was done for both sources and the works they name were followed",
   "method": "read both rows: forward=1 beside a deferred_reason saying no citation index was asked, and REF-01224's note says of the two works it names that neither was looked for, with no candidate staged. I did not confirm what forward=1 means in the schema.",
   "artefact": "scripts/migrations/data_20261226011629_2026-12-26-research-run-17-low-vision-and-failures.sql",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "term_aliases", "subject_key": "158",
   "claim_attacked": "the run's writes left earlier rows as they were",
   "method": "extracted the database of the parent commit and compared forms 158 and 365 before and after: two seed aliases of May gained an observation, an attestation and a jurisdiction, so a general alias 'luminance contrast' now reads as Australian",
   "artefact": "scripts/migrations/data_20261226011629_2026-12-26-research-run-17-low-vision-and-failures.sql lines 169-170",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "source_locators", "subject_key": "REF-01217",
   "claim_attacked": "run 16's repairs in migrations data_20261225043219 and data_20261225043221 hold in the database",
   "method": "read back REF-01217, rows 5053, 5205, 5278, 5282, 5329 and 5333, REF-01070's mining status, pass 41's closing time and the nine dispositions; each matches the migrations and the two lines of spot-repairs.jsonl",
   "artefact": "scripts/migrations/data_20261225043219_2026-12-25-research-run-16-can-en.sql and data_20261225043221 beside it",
   "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01223",
   "claim_attacked": "the five stored authors, their order, the title and the year of Building Sight are those of the document",
   "method": "read PDF pages 1, 3 and 95 of the logged text: Barker, Barrick, Wilson, Thomas, Lewis in that order on the cover, 'Updated in 2023 by Caroline Lewis and Carol Thomas', and Vision Australia as sole corporate author of REF-01224",
   "artefact": "retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/e299effc1aad41d6-full-text.txt lines 1-22 and 3640-3680",
   "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "5429-5433, 5465-5469, 5516-5527, 5602, 5603",
   "claim_attacked": "the figures of the handbook's pages 42, 60 and 82-83 are stored as written, and every figure of both payloads stands in some row or gap",
   "method": "read the three pages against value, unit, comparator and setting; then matched every number with a unit in both full texts against the sources' rows and the run's gaps (loose substring match), which left only '32 per cent' on page 6",
   "artefact": "retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/e299effc1aad41d6-full-text.txt and 0a3f639e8fa8b085-full-text.txt",
   "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01223, REF-01224",
   "claim_attacked": "both new sources are rightly tier 2, standard_eb, and not Co-1",
   "method": "read the ladder's T2 and Co-1 rows (an organisation's restatement of a norm is T2; Co-1 only on retrieved proof of co-production) and the three existing rows of source_type 'letter', all tier 2 standard_eb",
   "artefact": "governance/tier-system.md lines 16-17",
   "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01223-DEAFBLIND",
   "claim_attacked": "the seven PROXY grades say honestly how much each source says of each group",
   "method": "counted live lens links per identity for each source and set them beside the notes: DEAFBLIND 2 ('two short passages'), LPA 1 ('one remark'), DEAF 2, LMB 11, MOB 45, BLIND 209; neither source reports a study population",
   "artefact": "scripts/migrations/data_20261226011629_2026-12-26-research-run-17-low-vision-and-failures.sql",
   "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01224-BLIND",
   "claim_attacked": "the note that Vision Australia rests on its work with clients and on the blind people in its own ranks, and counts nobody",
   "method": "read the submission's account of itself: 'interaction with clients and their families, and also by the involvement of people who are blind or have low vision at all levels of the Organisation'",
   "artefact": "retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/0a3f639e8fa8b085-full-text.txt lines 30-35",
   "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "589-596",
   "claim_attacked": "the eight web searches' counts are those of the saved result lists",
   "method": "recounted the result list in each of the eight committed JSON artefacts against results_found; all eight agree (ten, and nineteen for 593). The queries were not re-run under another shape.",
   "artefact": "retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/fb06a4324882b407.json and the other seven saved lists",
   "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "search_executions", "subject_key": "590",
   "claim_attacked": "'Nothing British' among occupational therapists on low vision is a real absence",
   "method": "Not reached in the time allowed: I made no web search and re-ran no query, so whether GAP-1019's 'thin' is absence or query shape is untested.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L7-recognition", "subject_table": "extraction_lens_links", "subject_key": "session rows",
   "claim_attacked": "blind and low-vision people would recognise the rows and their group links as faithful",
   "method": "Not attacked: I did not read the 1006 lens links or their basis texts, which is where recognition would fail; I saw only the per-identity counts.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S1-harm-reached-row", "subject_table": "conflicts", "subject_key": "CONF-0002",
   "claim_attacked": "the harm findings of the run reached relation and conflict rows, and CONF-0002's addition cites live rows",
   "method": "Not attacked: I saw harm_finding 1 on the sampled rows 5440, 5518, 5553 and 5554 and read CONF-0002's added sentence, but did not resolve extractions 5500 and 5507 or check every harm row for a relation.",
   "artefact": null, "verdict": "NOT-ATTACKED"}
]
```