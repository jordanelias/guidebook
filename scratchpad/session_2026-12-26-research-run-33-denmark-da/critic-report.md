Adversarial pass on research run 33 (HEAD e28a6a0, matches `work/subject_commit`), database opened read-only, nothing written, nothing fetched. A was done before B. I ran out of time before several of the "start here" cells; those are listed at the end as not examined, not as clean.

Paths: D = /home/user/guidebook/scratchpad/session_2026-12-26-research-run-33-denmark-da, R = /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-33-denmark-da, D32 = /home/user/guidebook/scratchpad/session_2026-12-26-research-run-32-circulation-and-stairs-it.

## Findings, worst first

**1. HIGH. Quantity 78: the question beside the answer says the opposite of the source about display stands (gate 58, row 10369).**
- Claim: gate 58 says the 200 mm "is for two kinds of thing that stand open in the way: display stands in the street made as frames, and scaffolding on a pavement".
- Source, R/tibs-full-text.txt line 1203: "Udstillingsmontrer skal anbringes uden for de naturlige gangarealer, og er de designet som åbne stativer, skal de forsynes med en fast markering i 20 cm's højde, som kan mærkes med en stok."
- Failure: the guide puts the stands outside the natural walking areas. Row 10369's setting ("display stands in the street made as open frames") drops that condition. The only verified row holding the headline is therefore a thing the source says must not be in the way.
- Show: `grep -n "Udstillingsmontrer" R/tibs-full-text.txt`; `select setting from source_value_extractions where extraction_id=10369`; `select detail from determination_gates where gate_id=58`.

**2. MEDIUM. Quantity 78: the parting of the bars has no ground in the source's words.**
- Claim: five bars (10321, 10328, 10344, 10377, 10390) are "no height for things that stand out into a way" (relations 1471 to 1475, all `stated='inferred'`), while 10369 and 10686 are the headline.
- Failure: the display-stand row is the same device as the five set apart, a fixed element at 20 cm "som kan mærkes med en stok", and the guide calls the others "stokkeværn". TERM-243's own definition is "lowest edge or bar of an object that stands out into a route, low enough for a cane to meet it", which fits a cane bar under a guard as well as a mark on a frame.
- The split is the author's sorting of objects, written as five inferred relations, and it decides which rows are headline and which are branches. The shown value is 200 either way; the claim that this is the figure for "everything that stands out into a way" is what rests on it.
- Show: `select relation_id,notes,stated from extraction_relations where relation_id between 1471 and 1476`.

**3. MEDIUM. Quantity 78: an unread row governs a ● answer, and a live relation on its retired twin contradicts it.**
- Row 10686 (scaffolding, 20 cm) is `extraction_status='preliminary'` and `governing` in specifications 370, 371 and 372. It was written at 21:39 to replace 10396 after the third reader, and nobody has read it since. It is this session's only preliminary row.
- Relation 1476 (10396 → 10395) still stands with no `withdrawn_reason`: "The mark is on scaffolding round building works; it is no height for things that stand out into a way". 10396's retirement reason says that condition "does not hold, and no verb withdraws such a relation".
- The database therefore holds both statements about scaffolding, and the brief's "No cell was changed by hand" was kept by leaving the false one in place.
- Show: `select extraction_status from source_value_extractions where extraction_id=10686`; `select withdrawn_reason from extraction_relations where relation_id=1476`.

**4. MEDIUM. Quantity 30: relation 1332 was withdrawn on a rule the cited text does not state, against the reading run 32's adjudicator recorded an hour earlier.**
- Claim (`withdrawn_reason`): "The two figures must serve the same groups (tier-system.md section 8)".
- The text, /home/user/guidebook/governance/tier-system.md line 109: "the two figures are about the same element, setting and measurement, for every group they are recorded for". It asks for sameness of element, setting and measurement per group, not identical group sets. The paragraph is itself marked "coordinating session's reading … unratified".
- D32/qc-report.md, finding 1243: "true, no effect: 1000 mm is shown only where both figures are recorded".
- Effect: both figures are recorded for MOB, d465 and A-REACH, yet on a `higher_is_better` quantity the wheelchair answer fell from 1000 mm ○ to at least 500 mm ●.
- After the "repair" the sets still differ: 8814 carries d450 and 2600 does not. D/work/links_brief.md told the reader in advance that a failed link means "then the judgment is withdrawn", so the reader tested the link, not the rule.
- A ground the rule does name, different measurement (handle versus door edge), sits in GAP-1150, which says the relation was "withdrawn for another reason".
- Whether "same groups" means identical sets is the owner's; see the WITHHELD row.

**5. MEDIUM. GAP-1316 (OPEN) now states a shown value that is no longer shown.**
- Its text: "The figure shown, 1000 mm, is a Swedish agency's preference." Run 32 corrected its count (finding 1245, REPAIRED). Run 33 changed the shown answer to 500 mm and amended GAP-1150, but not GAP-1316.
- This is a prose caller of a checked value, which no gate sweeps.
- Show: `select description from gaps where gap_id='GAP-1316'`.

**6. MEDIUM. A, row 10007: the repair's four wheelchair links rest on words that name nobody, and the cell does not say so.**
- Links 35261 to 35264 (MOB, d465, A-REACH, A-EFFORT) have `basis_text` "indispensabile alla sicurezza e alla mobilità in autonomia". Their `basis_reason` opens "The handbook asks for this strip for the safety of all, blind people and people with a movement disability".
- Page 54 (/home/user/guidebook/retrieval-log/session_2026-12-26-research-run-32-circulation-and-stairs-it/23f5cbe1243ee104-full-text.txt lines 1639 to 1650) names "disabili motori" only in the preceding complaint, the passage the retired links were faulted for. The demand sentence names no group.
- D32/qc-report.md admits it: "That these words reach wheelchair users is my judgment: the page names nobody in that sentence." That admission is not in the link.
- These links moved A-REACH and d450 from 2 % ● to 1 % ○.
- Finding 1240 is mended as to the connection source (REF-01161 → REF-01239) but not as to the words.

**7. LOW. A, row 10007: the comparator is taken from another source.**
- The handbook says "il mantenimento della pendenza trasversale all'1%". `<=` comes from the decree's "massima ammissibile" (REF-01039, line 1148 of its full text).
- The row's note says so, and the handbook "names no law here" by its own setting. The row therefore carries one source's bound on another's words.
- `root_ref_id` is still REF-01039. Finding 1241 attacked exactly that and is marked REPAIRED, while the qc-report says "accepted in part … the decree stays the named origin".

**8. LOW. A, row 10317: the link words are from a different sentence of 8.2.1.**
- "persona su sedia a ruote" stands in the sentence on widenings for turning round ("per consentire l'inversione di marcia da parte di persona su sedia a ruote", lines 1127 to 1129), not the cross-slope sentence.
- The `basis_reason` "The clause on paths sizes them for a person in a wheelchair" overstates it.
- The row is preliminary and excluded from every answer ("REF-01039 is not in the governing set"). Its `claim_text` is letter-exact and its setting agrees with the decree's title and article 1.

**9. LOW. REF-01266 credits: two makers the page names are not stored; one stored description is wider than the page.**
- R/320c52fd418334c7.html: "TIBS er udarbejdet med bidrag fra: … CSU Slagelse afd. For lys, Jacob Deichmann, Søren Ginnerup, Mogens Møller etc." and "Fotos: Rie Ollendorff Architects, Signe Find Larsen og Tina Adele Hoff".
- Stored: Dansk Blindesamfund as corporate author plus twelve contributors. All twelve are on the page, nobody is invented, and `author_count_is_complete=0` matches "etc.".
- Missing: CSU Slagelse's light department (an organisation named as contributor) and Signe Find Larsen (photos).
- `evidence_population_match.study_population` says "architects, an eye doctor and light experts gave help". The page calls one person an architect.
- Scan 294 has `pages_read` and `pages_total` NULL while its note says 48 pages.

## Attacked and held

- **Pass 61 repairs 1238, 1239, 1245.** Gates 38, 43, 44 and 45 are resolved, and live gates 52 to 55 speak of the 1 %. The decree line is exact. GAP-1316's "four people, not two" holds against table C-4 (the columns 180 to 90 are corridor widths standing for 50 down to 5 cm): rows D, F, G and one J score worse at the 50 or 45 cm columns than at smaller ones.
- **Rows 10231 and 10317** are still preliminary, as the brief says. 10231's sentence is letter-exact on PDF page 19 (the brief says page 17, the row says p. 19). Its link words "problemi di orientamento o mobilità" are from line 156 of the text, a general statement, not from the ramp page.
- **The reader on row 2600 and the rollator figures** (D/work/links_out.json): all seven J rows score 1 at 50 cm; at 25 cm one scores 3 and two score 2; at 5 cm two score 4. Exactly as written.
- **Gate 56's account of the one powered-chair user** matches row D5 (3 at 50; 1, 2, 2 at 45 to 35; 4 at 30). It names one person where the table shows four doing worse at 45 or 50 cm.
- **REF-01266 at tier 2, not Co-1.** This matches the recorded reading under OD-176 (/home/user/guidebook/references/project-standards.md line 10572: an organisation's own work is tier 2 and "does not make any of them co-produced evidence") and the sibling RNIB and CAWaB rows (`standard_eb`, tier 2). REF-01264 is Co-1 on words of its own ("noi cittadini ciechi e ipovedenti") that the Danish page lacks.
- **REF-01267**: sole author Ahosseini, 2016, pp. 296 to 298 and the DOI all match the payload's cover sheet.
- **REF-00589**: OpenAlex `is_oa: False`, `any_repository_has_fulltext: False`; Europe PMC "Subscription required"; both Wayback lookups returned empty `archived_snapshots`; publisher 403. One caveat: OpenAlex lists a "UWA Profiles and Research Repository" location (flagged not open) that no retrieval tried.
- **R1**: searches 714 to 721 are stamped 21:16 to 21:18 and both admissions 21:20. Each has a saved list whose length equals `results_found`. The lists for 715, 716, 719 and 720 bear out their notes (blind.dk page present in 715, SHTI229_0296 in 720, no organisation page in 716 or 719).
- **Row 10570** (`>= 30`): the guide says "minimum 30 i forskel lysrefleksionsværdi LRV" at line 501 and "mindst 30" at line 533.

## Not examined

- `[NULL: REF-01266 and REF-01267 author rows for invented names — examined, nothing found]`
- `[NULL: R1 write order, searches 714–721 against admissions — examined, nothing found]`
- Not reached, and not to be read as clean: the 40 aliases and 48 adjudications, TERM-603 to TERM-608, the 12 pending candidates' notes, GAP-1329 and searches 665 to 667, GAP-1330 to 1333 against the text, REF-01267's reckoned sizes, the harm marks, the 360 translations, the p/q/t reader outputs and D/reader-faults.md, and the migration SQL of 205747/205820 line by line (I read their effect in the database, not the files).
- Also not checked: whether specification 353 (d450, quantity 34) was worked out again after link 35265 was replaced by 35270 at 20:56. Its extraction links are stamped 20:53.

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "determination_gates", "subject_key": "58",
   "claim_attacked": "the 200 mm is for display stands that stand open in the way",
   "method": "read the guide's sentence for row 10369 against the gate text and the row's setting; the guide places the stands outside the natural walking areas and the setting omits it",
   "artefact": "retrieval-log/session_2026-12-26-research-run-33-denmark-da/tibs-full-text.txt line 1203", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L7-recognition", "subject_table": "extraction_relations", "subject_key": "1471, 1472, 1473, 1474, 1475",
   "claim_attacked": "five cane bars of the Danish guide are no height for things that stand out into a way, while the mark on a display stand is",
   "method": "compared the wording of the five conditioned rows with row 10369 and with the definition of TERM-243; all are a fixed element at about 20 cm for the cane, and the relations are inferred",
   "artefact": "retrieval-log/session_2026-12-26-research-run-33-denmark-da/tibs-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "10686",
   "claim_attacked": "the rows that state the answer on quantity 78 were read by a second reader before the answer was worked out",
   "method": "read extraction_status of the governing rows of specifications 370 to 372; 10686 is preliminary, written at 21:39 in place of 10396 and governing",
   "artefact": "scripts/migrations/data_20261226214026_2026-12-26-research-run-33-denmark-da.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "extraction_relations", "subject_key": "1476",
   "claim_attacked": "the condition on the scaffolding row was taken back when the row was written again",
   "method": "read relation 1476 on the retired row 10396; it stands without a withdrawn_reason and says scaffolding is no height for things that stand out, against gate 58 and row 10686",
   "artefact": "scripts/migrations/data_20261226214026_2026-12-26-research-run-33-denmark-da.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "1332",
   "claim_attacked": "tier-system.md section 8 requires that two figures judged the same case serve the same groups",
   "method": "read the cited paragraph, which asks for the same element, setting and measurement for every group they are recorded for, and the run 32 adjudicator's disposition of finding 1243, which read it the other way; the group sets still differ after the change",
   "artefact": "governance/tier-system.md line 109", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "1332",
   "claim_attacked": "a same-case judgment must be withdrawn when one figure is recorded for a group the other is not, even for the groups both are recorded for",
   "method": "this is a reading of an unratified paragraph that lowered the answer for wheelchair users from 1000 mm to 500 mm; which reading holds is the owner's to say",
   "artefact": null, "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "S3-containment", "subject_table": "gaps", "subject_key": "GAP-1316",
   "claim_attacked": "the open gaps that name the shown value for room beside a door agree with the answer after run 33",
   "method": "read GAP-1316, which still says the figure shown is 1000 mm; run 33 amended GAP-1150 only",
   "artefact": "scripts/migrations/data_20261226214026_2026-12-26-research-run-33-denmark-da.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L5-population", "subject_table": "extraction_lens_links", "subject_key": "35261, 35262, 35263, 35264",
   "claim_attacked": "the words of the demand on page 54 link the 1 percent to wheelchair users",
   "method": "read page 54 of the handbook; the demand sentence names no group, disabili motori stands only in the complaint before it, and the adjudicator's report calls the link his judgment while the link's reason does not",
   "artefact": "retrieval-log/session_2026-12-26-research-run-32-circulation-and-stairs-it/23f5cbe1243ee104-full-text.txt lines 1639 to 1650", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "10007",
   "claim_attacked": "the handbook's 1 percent is a most value and its origin is stated truly",
   "method": "compared the handbook's words (mantenimento all'1%) with the decree's; the comparator is the decree's, and root_ref_id still names the decree though finding 1241 is marked REPAIRED",
   "artefact": "scratchpad/session_2026-12-26-research-run-32-circulation-and-stairs-it/qc-report.md", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "extraction_lens_links", "subject_key": "35266, 35267, 35268, 35269",
   "claim_attacked": "clause 8.2.1 sizes paths for a person in a wheelchair, in the words given for row 10317",
   "method": "read 8.2.1 whole; the words are from the sentence on widenings for turning round, not the one on slope to the side",
   "artefact": "retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/3ad61c8f3686ff66-full-text.txt lines 1126 to 1148", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01266",
   "claim_attacked": "all who made the guide are credited, and nobody else",
   "method": "diffed the stored rows against the page on who made it; the twelve people and the association are on the page, CSU Slagelse's light department and the photographer Signe Find Larsen are not stored",
   "artefact": "retrieval-log/session_2026-12-26-research-run-33-denmark-da/320c52fd418334c7.html", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01266-BLIND",
   "claim_attacked": "architects, an eye doctor and light experts gave help; the guide does not say which of its makers are blind",
   "method": "read the makers page; one person is called an architect, not several; the rest of the note holds",
   "artefact": "retrieval-log/session_2026-12-26-research-run-33-denmark-da/320c52fd418334c7.html", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01266",
   "claim_attacked": "the guide of the Danish association of the blind is tier 2 guidance of an organisation and not Co-1",
   "method": "read D-0178, OD-51 and the recorded reading under OD-176, and compared the stored tiers of RNIB, CAWaB and the Italian union's handbook; the Danish page has no words speaking as blind people",
   "artefact": "references/project-standards.md lines 10563 to 10574", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "gaps", "subject_key": "GAP-1316",
   "claim_attacked": "table C-4 shows more trouble at 450 or 500 mm for four people, and the second reader's figures for the seven with a rollator are right",
   "method": "parsed table C-4 from the text layer, mapped its ten corridor-width columns to 50 down to 5 cm, and read rows D, F, G and J",
   "artefact": "retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt lines 7013 to 7551", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "10317, 10231, 10570",
   "claim_attacked": "the stored sentences are the sources' own and the comparators hold",
   "method": "compared claim_text letter for letter with the decree line 1148, the Swiss page 19 and the Danish lines 501, 533 and 971",
   "artefact": "retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/3ad61c8f3686ff66-full-text.txt and the two other payloads named in the report", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01267",
   "claim_attacked": "the conference paper has the one author stored, the year, pages and DOI stored",
   "method": "compared the stored fields with the cover sheet and byline of the payload",
   "artefact": "retrieval-log/session_2026-12-26-research-run-33-denmark-da/630a0ce5415bf152-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "evidence_sources", "subject_key": "REF-00589",
   "claim_attacked": "no full text can be had: publisher 403, no open copy in OpenAlex, nothing in the Internet Archive",
   "method": "read the logged OpenAlex, Europe PMC, Semantic Scholar and Wayback payloads and the manifest; all say closed or empty, though OpenAlex names a university repository location flagged not open that no retrieval tried",
   "artefact": "retrieval-log/session_2026-12-26-research-run-33-denmark-da/6c14a6d6f96ed94a.json", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "714-721",
   "claim_attacked": "the eight Danish searches came before the admissions and their saved lists bear out the notes",
   "method": "compared created_at of searches and admissions, counted each saved list against results_found, and read the lists of 715, 716, 719 and 720 against their notes; whether other query shapes would have found an occupational therapy body was not tried, since no search was allowed",
   "artefact": "retrieval-log/session_2026-12-26-research-run-33-denmark-da/802eba2a284a9015.json and the three other lists named", "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": null, "subject_key": null,
   "claim_attacked": "the two rows behind the 200 mm, both from one guide, are not counted as two sources",
   "method": "Time ran out before the engine's count of sources behind specifications 370 to 372 was read; the value note names one tier basis (T2) only.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S1-harm-reached-row", "subject_table": null, "subject_key": null,
   "claim_attacked": "the harm findings of the two Danish sources reached the rows and answers they bear on",
   "method": "Time ran out before the harm marks of this run's rows were read against the text; only row 10395 (people walk into scaffolding and are hurt) was seen in passing.",
   "artefact": null, "verdict": "NOT-ATTACKED"}
]
```
