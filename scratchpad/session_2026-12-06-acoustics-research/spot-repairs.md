# Spot repairs, session_2026-12-06-acoustics-research

Writer: Opus-class spot-repair subagent, 2026-12-07. Scratch copies `repair.db`, `repair2.db` in this folder. Every before value below was read from `data/guidebook.db` before the change; every after value was read after `migrate_db.py` (verb repairs) or is the statement's intended value (hand SQL, not applied). Bytes are under `retrieval-log/session_2026-12-06-acoustics-research/`.

Migrations applied: `scripts/migrations/data_20261207011903_2026-12-06-acoustics-research.sql` (SR-01 grey_reason, SR-05, SR-06, SR-08, SR-10 edge 65, SR-17 GAP-401) and `scripts/migrations/data_20261207012043_2026-12-06-acoustics-research.sql` (SR-17 correction). Hand SQL prepared: `scratchpad/session_2026-12-06-acoustics-research/repair-handsql.sql (prepared; NOT applied)`.

Gates after both migrations: `timeout 100 python3 scripts/tests/test_db_integrity.py` RESULTS: 57/57; `research_batch_dod.py --session session_2026-12-06-acoustics-research` COMPLIANT.

## SR-01 (HAND-SQL)

- **Defect as stated:** REF-01047 corporate author stored as 'RNID'; the issuer is Action on Hearing Loss, trading name of the Royal National Institute for Deaf People.
- **Checked in the bytes:** 854dc544f7bba1a5-full-text.txt line 214 (PDF p.7): 'Action on Hearing Loss is the trading name of The Royal National Institute for Deaf People.' 'RNID' occurs 0 times in the text (grep -c). Footnotes 2, 9, 12, 13 cite 'Action on Hearing Loss (2016) Speak Easy'. CONFIRMED.
- **Verb and arguments:** (a) `correct-source --field authors` refuses a DOI-less source ('no DOI, so no payload can be keyed to it'); REF-01047 has no DOI. Not run. (b) `amend-source --ref-id REF-01047 --field grey_reason --replacement "Named-organisation policy statement by Action on Hearing Loss, the trading name of The Royal National Institute for Deaf People (p.7); authorship by deaf people is not evidenced in the retrieved bytes, so not claimed as Co-1" --reason "SR-01: ..."` (applied). (c) author cell: HAND-SQL below.
- **Rows touched:** evidence_sources REF-01047 (grey_reason); evidence_source_authors id 314
- **Before / after:** grey_reason before: 'Named-organisation policy statement (RNID); authorship by deaf people is not evidenced in the retrieved bytes, so not claimed as Co-1'. After: as the replacement; the replaced text is in metadata_integrity_detail. Author cell before:
  - `SR-01 evidence_source_authors.id=314`: {"corporate_name": "RNID", "corporate_name_note": null}

**HAND-SQL, NOT APPLIED.** The owner's 2026-12-07 ruling (relayed by the orchestrator) allowed it; the harness's permission check refused `emit_data_migration.py --input repair-handsql.sql` followed by `migrate_db.py` from this writer (an agent relay is not the owner's own approval). After = the intended value in the statement; the database still holds the before value. To apply: the owner or orchestrator runs `python3 scripts/emit_data_migration.py --session session_2026-12-06-acoustics-research.md --input scratchpad/session_2026-12-06-acoustics-research/repair-handsql.sql` then `python3 scripts/migrate_db.py`. The statements embed whole note cells computed at 2026-12-07 01:19 UTC; regenerate them if any of these rows changes first.

```sql
UPDATE "evidence_source_authors" SET "corporate_name" = 'Action on Hearing Loss', "corporate_name_note" = 'SR-01 HAND-SQL 2026-12-07 by session_2026-12-06-acoustics-research: was ''RNID'', a name that does not occur in the retrieved text (854dc544f7bba1a5-full-text.txt). PDF p.7: ''Action on Hearing Loss is the trading name of The Royal National Institute for Deaf People.''' WHERE "id" = '314';
```

Tooling gap: correct-source cannot reach a DOI-less source (GAP-043 item 1).
- **Migration:** scripts/migrations/data_20261207011903_2026-12-06-acoustics-research.sql (grey_reason); author cell not applied

## SR-02 (HAND-SQL)

- **Defect as stated:** REF-01048 (BB93) corporate author 'Education Funding Agency' is a client body; the issuer is the Department for Education.
- **Checked in the bytes:** a33798ca4470a687-full-text.txt lines 233-237 (PDF p.6): 'The Department for Education (DfE) would like to thank...'; 'DfE and its advisers accept no liability...'; line 274 (p.8): 'Education Funding Agency (EFA) or other school client body'; p.2 version control: author and approver are EFA staff; p.43: Crown copyright, enquiries www.education.gov.uk. CONFIRMED: DfE is the issuing body; EFA is named as client body and as its staff's employer.
- **Verb and arguments:** correct-source refused for the same reason as SR-01 (no DOI). HAND-SQL below.
- **Rows touched:** evidence_source_authors id 315
- **Before / after:** Before:
  - `SR-02 evidence_source_authors.id=315`: {"corporate_name": "Education Funding Agency", "corporate_name_note": null}

**HAND-SQL, NOT APPLIED.** The owner's 2026-12-07 ruling (relayed by the orchestrator) allowed it; the harness's permission check refused `emit_data_migration.py --input repair-handsql.sql` followed by `migrate_db.py` from this writer (an agent relay is not the owner's own approval). After = the intended value in the statement; the database still holds the before value. To apply: the owner or orchestrator runs `python3 scripts/emit_data_migration.py --session session_2026-12-06-acoustics-research.md --input scratchpad/session_2026-12-06-acoustics-research/repair-handsql.sql` then `python3 scripts/migrate_db.py`. The statements embed whole note cells computed at 2026-12-07 01:19 UTC; regenerate them if any of these rows changes first.

```sql
UPDATE "evidence_source_authors" SET "corporate_name" = 'Department for Education', "corporate_name_note" = 'SR-02 HAND-SQL 2026-12-07 by session_2026-12-06-acoustics-research: was ''Education Funding Agency''. a33798ca4470a687-full-text.txt: the Acknowledgements and Disclaimer (PDF p.6) speak as ''The Department for Education (DfE)''; PDF p.43 carries Crown copyright and DfE contact and download addresses; p.8 names the EFA as a ''school client body''. The EFA appears on p.2 only as the employer of the version-control author and approver (Technical Manager, EFA; Head of Design and Specification, EFA).' WHERE "id" = '315';
```

Tooling gap: correct-source cannot reach a DOI-less source (GAP-043).
- **Migration:** not applied

## SR-03 (HAND-SQL)

- **Defect as stated:** REF-01047 population-match note says 'no participants or measurement'.
- **Checked in the bytes:** 854dc544f7bba1a5-full-text.txt lines 40-56 (p.2): 'Results from our Speak Easy survey show that: ... (79%) ... (81%) ... (79%) have left a restaurant'; 'Decibel readings we took in 2017 ... 90 decibels'; line 134 footnote 13: 'Action on Hearing Loss Survey of the general public n. 1200, 2016'. CONFIRMED false. The Speak Easy sample size is not stated in the bytes. Grade kept PARTIAL.
- **Verb and arguments:** `amend-population-match --match-id session_2026-12-06-acous-REF-01047-DEAF --match-grade PARTIAL --reason ... --dry-run` returned `changed: false`: at an unchanged grade the verb writes nothing (code: returns before appending). HAND-SQL below; study_population also named 'the RNID' and is corrected in the same statement.
- **Rows touched:** evidence_population_match session_2026-12-06-acous-REF-01047-DEAF
- **Before / after:** Before:
  - `SR-03 evidence_population_match.match_id=session_2026-12-06-acous-REF-01047-DEAF`: {"study_population": "Deaf and hard-of-hearing people as represented by the RNID (advocacy position)", "mismatch_note": "Policy statement by a charity; no participants or measurement; not evidenced as co-produced by Deaf people in the retrieved bytes."}

**HAND-SQL, NOT APPLIED.** The owner's 2026-12-07 ruling (relayed by the orchestrator) allowed it; the harness's permission check refused `emit_data_migration.py --input repair-handsql.sql` followed by `migrate_db.py` from this writer (an agent relay is not the owner's own approval). After = the intended value in the statement; the database still holds the before value. To apply: the owner or orchestrator runs `python3 scripts/emit_data_migration.py --session session_2026-12-06-acoustics-research.md --input scratchpad/session_2026-12-06-acoustics-research/repair-handsql.sql` then `python3 scripts/migrate_db.py`. The statements embed whole note cells computed at 2026-12-07 01:19 UTC; regenerate them if any of these rows changes first.

```sql
UPDATE "evidence_population_match" SET "study_population" = 'People with hearing loss (Speak Easy survey respondents; sample size not stated in the bytes) and the general public (survey n. 1200, 2016), as reported in a policy statement by Action on Hearing Loss', "mismatch_note" = 'Policy statement by a charity; no participants or measurement; not evidenced as co-produced by Deaf people in the retrieved bytes. || CORRECTED 2026-12-07 by session_2026-12-06-acoustics-research: SR-03 HAND-SQL (amend-population-match is a no-op at an unchanged grade). ''no participants or measurement'' is false: PDF p.2 reports the issuer''s Speak Easy survey of people with hearing loss (79% had difficulty holding a conversation because of background music, 81% because of environmental noise, 79% had left a venue early), footnote 13 cites ''Action on Hearing Loss Survey of the general public n. 1200, 2016'', and p.2 reports ''Decibel readings we took in 2017'' (up to 90 decibels at busiest). Grade stays PARTIAL: the respondents are people with hearing loss, but no acoustic figure is tied to them. study_population was ''Deaf and hard-of-hearing people as represented by the RNID (advocacy position)''.' WHERE "match_id" = 'session_2026-12-06-acous-REF-01047-DEAF';
```

Tooling gaps: amend-population-match cannot append a note at an unchanged grade (GAP-400); study_population has no amender (GAP-401).
- **Migration:** not applied

## SR-04

- **Defect as stated:** Extraction 257's claim_text carries a footnote marker ('needs2').
- **Checked in the bytes:** a33798ca4470a687-full-text.txt lines 768-777 (PDF p.19): 'Teaching space intended / specifically for students with / special hearing and / communication needs2 / Average / Low / 30 / 35'. The '2' is BB93's own footnote marker (Notes 2, p.21: 'APSs are commonly required for these rooms ... See section 0.4.'); 'Average Low' are the table's airborne-insulation classes. The stored text is the source's bytes joined across lines.
- **Verb and arguments:** None. NOT A DEFECT of fidelity: removing the marker would make claim_text non-verbatim. Neither a second row nor retire-and-re-add would improve it; the footnote's content is now recorded on the row's notes (SR-06). Observed: loc_note 'p.19-20' names two pages for a row on PDF p.19 only; no verb amends loc_note (GAP-400); left.
- **Rows touched:** none
- **Before / after:** unchanged
- **Migration:** none

## SR-05

- **Defect as stated:** Extractions 255 and 257 carry only the DEAF lens; BB93 section 0.4 defines special hearing or communication needs more widely.
- **Checked in the bytes:** a33798ca4470a687-full-text.txt lines 504-514 (PDF p.13): 'children with special hearing or communication needs may include, but are not limited to, children with permanent hearing impairment; or with severe or complex needs including: speech, language and communication difficulties / visual impairments / fluctuating hearing impairments caused by conductive hearing loss / attention deficit hyperactivity disorders (ADHD) / an auditory processing disorder or difficulty / being on the autistic spectrum'. Both rows' headings read '(See Section 0.4)' (Table 6 line 1560; Table 1 via footnote 2). CONFIRMED. Judgment (Opus): the figure is stated for BB93's defined group, so each listed group with an identity code is linked; basis `context` (tier 6 source) with the defining words as basis_text. Speech, language and communication difficulties and auditory processing disorder have no identity code; mapping them to ICF codes would be a crossing this writer does not make from a list entry, so they are not linked (named in SR-06's note).
- **Verb and arguments:** `add-lens-link --extraction-id {255,257} --identity AUT --basis context --basis-text "being on the autistic spectrum" --basis-reason "SR-05: ..."`; same with `--identity ADHD --basis-text "attention deficit hyperactivity disorders (ADHD)"` and `--identity BLIND --basis-text "visual impairments"` (6 calls, applied).
- **Rows touched:** extraction_lens_links 264-269
- **Before / after:** Before: 255 -> DEAF (link 244) only; 257 -> DEAF (link 246) only. After: 264 255 AUT, 265 255 ADHD, 266 255 BLIND, 267 257 AUT, 268 257 ADHD, 269 257 BLIND, all basis `context`.
- **Migration:** scripts/migrations/data_20261207011903_2026-12-06-acoustics-research.sql

## SR-06

- **Defect as stated:** BB93 section 0.4.1 says the figures are a starting point; footnote 2 of Tables 1 and 6 exists.
- **Checked in the bytes:** Line 571-574 (PDF p.15): 'The figures for rooms intended specifically for pupils with special hearing or communication needs in mainstream accommodation given in the tables in section 1 are a starting point and may not be suitable for the particular needs of the children in some types of accommodation.' Footnote 2 at line 962 and line 1625. CONFIRMED.
- **Verb and arguments:** `amend-extraction --extraction-id {255,257} --field extraction_status --value preliminary --reason "SR-06: ..."` (same value: the verb appends a CONFIRMED line with the reason to notes; applied).
- **Rows touched:** source_value_extractions 255, 257 (notes)
- **Before / after:** Before: notes NULL on both. After: notes begin ' || 2026-12-07 extraction_status CONFIRMED preliminary (SR-06: two qualifications BB93 places on this figure ...'.
- **Migration:** scripts/migrations/data_20261207011903_2026-12-06-acoustics-research.sql

## SR-07 (HAND-SQL)

- **Defect as stated:** Extraction 261 (REF-01046 Masiero): source_section 'Literature review', loc_note 'page not located'; the sentence is on PDF p.6 in section 2.5 and the claim is cut at both ends.
- **Checked in the bytes:** 80f83841c3f05486-full-text.txt: '[PDF page 6 of 14]' at line 552; section heading '2.5. How do acoustic aspects...' at line 505; sentence lines 565-568: 'In this view, high reverberation times (RT), low speech clarity (C50), and inadequate definition (D50) are consistently identified as factors that negatively impact autistic individuals in indoor environments, as well as other people with auditory differences.'; '2.6.' heading at line 599. 'Literature review' is not a heading of the paper. CONFIRMED. The full sentence passes `retrieval_log.quote_in_artefacts(..., ref_id='REF-01046')` (found, scoped). The sentence cites nothing; root_type 'untraced' stands.
- **Verb and arguments:** No verb amends claim_text, source_section or loc_note. Retire-and-re-add was considered and rejected once the hand-SQL ruling arrived (it would mint a second id for the same figure). HAND-SQL below; notes append keeps the old values.
- **Rows touched:** source_value_extractions 261
- **Before / after:** Before:
  - `SR-07 source_value_extractions.extraction_id=261`: {"claim_text": "high reverberation times (RT), low speech clarity (C50), and inadequate definition (D50) are consistently identified as factors that negatively impact autistic individuals in indoor environments", "source_section": "Literature review", "loc_section": null, "loc_note": "narrative review; page not located", "notes": null, "updated_at": "2026-12-06 23:16", "updated_by_session": "session_2026-12-06-acoustics-research"}

**HAND-SQL, NOT APPLIED.** The owner's 2026-12-07 ruling (relayed by the orchestrator) allowed it; the harness's permission check refused `emit_data_migration.py --input repair-handsql.sql` followed by `migrate_db.py` from this writer (an agent relay is not the owner's own approval). After = the intended value in the statement; the database still holds the before value. To apply: the owner or orchestrator runs `python3 scripts/emit_data_migration.py --session session_2026-12-06-acoustics-research.md --input scratchpad/session_2026-12-06-acoustics-research/repair-handsql.sql` then `python3 scripts/migrate_db.py`. The statements embed whole note cells computed at 2026-12-07 01:19 UTC; regenerate them if any of these rows changes first.

```sql
UPDATE "source_value_extractions" SET "claim_text" = 'In this view, high reverberation times (RT), low speech clarity (C50), and inadequate definition (D50) are consistently identified as factors that negatively impact autistic individuals in indoor environments, as well as other people with auditory differences.', "source_section" = '2.5. How do acoustic aspects of the built environment impact the experience of autistic people?', "loc_section" = '2.5', "loc_note" = 'PDF p.6 of 14 (printed p.6), section 2.5, the paragraph after Sarrett [115] on quiet spaces; the sentence carries no citation', "notes" = ' || 2026-12-07 SR-07 HAND-SQL by session_2026-12-06-acoustics-research: claim_text was ''high reverberation times (RT), low speech clarity (C50), and inadequate definition (D50) are consistently identified as factors that negatively impact autistic individuals in indoor environments'' (cut at both ends: ''In this view,'' and '', as well as other people with auditory differences.'' dropped); source_section was ''Literature review'' (no such heading in the paper); loc_section was NULL; loc_note was ''narrative review; page not located''. Read from 80f83841c3f05486-full-text.txt lines 565-568.', "updated_at" = '2026-12-07 01:19', "updated_by_session" = 'session_2026-12-06-acoustics-research' WHERE "extraction_id" = '261';
```

Tooling gap: no verb amends claim_text, source_section, loc_section or loc_note of an extraction (GAP-400; GAP-087 for loc_*).
- **Migration:** not applied

## SR-08

- **Defect as stated:** Harm findings did not reach rows for 261 (REF-01046) and 262 (REF-01044).
- **Checked in the bytes:** Masiero p.6 section 2.5 states no reverberation figure and ends 'ongoing research should be more coordinated in identifying specific thresholds'. Neuman is held at abstract scope (079b6dfd6d61873e.xml); the abstract gives no reverberation time for the reverberant condition. No row in the database is a figure either source tested. Decision (Opus): an `insufficient` edge to BB93's 0.4 s (255) or any row would be false. The research-stage route would put harm_finding on exec 253/254 (synthetic fetch rows, GAP-395) or exec 230 (result list not persisted), which cannot be shown to have surfaced the source. harm_finding left 0. NOT REPAIRABLE truthfully.
- **Verb and arguments:** `amend-gap --gap-id GAP-396 --append-note "SR-08 (Opus-class spot repair, 2026-12-07): no true insufficient edge exists ..."` (applied).
- **Rows touched:** gaps GAP-396
- **Before / after:** Before: description ended '...or an insufficient edge to the BB93 figures.' After: the SR-08 analysis appended after ' || CORRECTED 2026-12-07:'.
- **Migration:** scripts/migrations/data_20261207011903_2026-12-06-acoustics-research.sql

## SR-09

- **Defect as stated:** Extractions 256 and 262 were amended to skim; check nothing else claims full-read on an abstract.
- **Checked in the bytes:** Query: live extractions of this session joined to source_scans.text_scope. full-read rows: 255, 257, 261 (scope full), 264, 265 (full), 268, 269 (full), 271-273 (full), 274 (partial). skim rows: 256, 262, 266, 267, 270 (abstract). 274's sentence sits in the abstract of a full-text XML held (c48fdba5e8e8fa3c.xml, Europe PMC fullTextXML); its scans are 'partial' because the XML has no pages, as section 10 of the session record says. NOT A DEFECT; no abstract-only source carries full-read.
- **Verb and arguments:** none
- **Rows touched:** none
- **Before / after:** unchanged
- **Migration:** none

## SR-10 (HAND-SQL)

- **Defect as stated:** Extraction 272 (REF-01055) has an insufficient edge to extraction 271 with the weak quote 'des entrevues avec les'.
- **Checked in the bytes:** 0c1239350d1e01db-full-text.txt lines 1132-1137: the specification was 0.6 s; 'La mesure du temps de réverbération dans les salles achevées est d’environ 1 seconde. Des entrevues avec les utilisateur(trice)s ont d’ailleurs révélé que la communication dans les salles était difficile'. Worse than a weak quote (Opus judgment): `insufficient` asserts the referent's value is not enough (migration 075), so edge 64 tells the engine the specified 0.6 s was found inadequate. The rooms never reached 0.6 s; the inadequate condition is the as-built ~1 s. Both quotes pass quote_in_artefacts (scoped to REF-01055).
- **Verb and arguments:** (a) relate-extraction cannot replace a quote or retarget a row edge (--repoint only turns a label edge into a row edge); no verb retires an edge. (b) `relate-extraction --from 272 --relation audited_against --to-extraction 271 --stated named --quote "réverbération dans les salles achevées est d’environ 1 seconde" --notes "SR-10: ..."` (applied: relation 65). (c) Edge 64 retargeted to an own_sample label with the better quote: HAND-SQL below.
- **Rows touched:** extraction_relations 65 (new), 64
- **Before / after:** Relation 65 after: (272, audited_against, 271, stated named). Its notes say 'the retargeted insufficient edge 64': TRUE ONLY ONCE THE HAND SQL IS APPLIED. Edge 64 before:
  - `SR-10 extraction_relations.relation_id=64`: {"to_extraction_id": 271, "to_label": null, "to_kind": null, "stated": "named", "quote": "des entrevues avec les", "notes": null}

**HAND-SQL, NOT APPLIED.** The owner's 2026-12-07 ruling (relayed by the orchestrator) allowed it; the harness's permission check refused `emit_data_migration.py --input repair-handsql.sql` followed by `migrate_db.py` from this writer (an agent relay is not the owner's own approval). After = the intended value in the statement; the database still holds the before value. To apply: the owner or orchestrator runs `python3 scripts/emit_data_migration.py --session session_2026-12-06-acoustics-research.md --input scratchpad/session_2026-12-06-acoustics-research/repair-handsql.sql` then `python3 scripts/migrate_db.py`. The statements embed whole note cells computed at 2026-12-07 01:19 UTC; regenerate them if any of these rows changes first.

```sql
UPDATE "extraction_relations" SET "to_extraction_id" = NULL, "to_label" = 'the completed meeting rooms as built, reverberation time about 1 s', "to_kind" = 'own_sample', "stated" = 'named', "quote" = 'la communication dans les salles était difficile', "notes" = ' || 2026-12-07 SR-10 HAND-SQL by session_2026-12-06-acoustics-research: was to_extraction_id 271 (the specified 0.6 s) with quote ''des entrevues avec les''. The report does not find 0.6 s inadequate; the rooms never reached it. Users found communication difficult in the rooms as built (about 1 s; 0c1239350d1e01db-full-text.txt lines 1135-1136), so the inadequate baseline is the case''s own sample. The tie to 271 is now an audited_against edge written by relate-extraction.' WHERE "relation_id" = '64';
```

Tooling gap: no verb retires, retargets or re-quotes an extraction_relations edge that points at a row (GAP-401 item 1).
- **Migration:** scripts/migrations/data_20261207011903_2026-12-06-acoustics-research.sql (edge 65); edge 64 not applied

## SR-11 (HAND-SQL)

- **Defect as stated:** REF-01049 (DMA/Cerema) publisher cell holds two bodies.
- **Checked in the bytes:** ae017c14034d0ae8-full-text.txt PDF p.24 (lines 872-886): 'La Délégation ministérielle à l’accessibilité', the two ministries, the Délégation's address; p.23 lines 846-853: 'réalisé sous la coordination de Eric ALEXANDRE (Délégation ministérielle à l’Accessibiltié) et Laurent SABY (Cerema Territoire et ville)'; 'Document réalisé par' five Cerema staff. CONFIRMED: the issuing body is the Délégation; Cerema produced it.
- **Verb and arguments:** correct-source refused (no DOI); amend-source refuses `publisher` as bibliographic. HAND-SQL below; Cerema's role goes to publisher_note (a note holding a fact is what the 2026-11-06 schema-shape ruling disfavours; no producer column exists).
- **Rows touched:** evidence_sources REF-01049
- **Before / after:** Before:
  - `SR-11 evidence_sources.ref_id=REF-01049`: {"publisher": "Délégation ministérielle à l'accessibilité; Cerema", "publisher_note": null, "updated_at": "2026-12-06 23:09", "updated_by_session": "session_2026-12-06-acoustics-research"}

**HAND-SQL, NOT APPLIED.** The owner's 2026-12-07 ruling (relayed by the orchestrator) allowed it; the harness's permission check refused `emit_data_migration.py --input repair-handsql.sql` followed by `migrate_db.py` from this writer (an agent relay is not the owner's own approval). After = the intended value in the statement; the database still holds the before value. To apply: the owner or orchestrator runs `python3 scripts/emit_data_migration.py --session session_2026-12-06-acoustics-research.md --input scratchpad/session_2026-12-06-acoustics-research/repair-handsql.sql` then `python3 scripts/migrate_db.py`. The statements embed whole note cells computed at 2026-12-07 01:19 UTC; regenerate them if any of these rows changes first.

```sql
UPDATE "evidence_sources" SET "publisher" = 'Délégation ministérielle à l’accessibilité', "publisher_note" = 'SR-11 HAND-SQL 2026-12-07 by session_2026-12-06-acoustics-research: was ''Délégation ministérielle à l''accessibilité; Cerema'' (two bodies in one cell). Back cover (PDF p.24) names the Délégation ministérielle à l’accessibilité with the Ministère de la Transition écologique et solidaire and the Ministère de la Cohésion des Territoires and gives the Délégation''s address. Cerema is the producing body (PDF p.23: ''Document réalisé par'' five Cerema staff, under the coordination of Eric ALEXANDRE (DMA) and Laurent SABY (Cerema)).', "updated_at" = '2026-12-07 01:19', "updated_by_session" = 'session_2026-12-06-acoustics-research' WHERE "ref_id" = 'REF-01049';
```

Tooling gaps: publisher of a DOI-less source is unreachable (GAP-043); no column for a producing body distinct from the publisher.
- **Migration:** not applied

## SR-12

- **Defect as stated:** REF-01049 metadata_quality COMPLETE-STATUTORY for a non-statutory guide.
- **Checked in the bytes:** governance/project-instructions-v10_14.md line 146: COMPLETE-STATUTORY 'certifies that a statutory document (standard, guideline) carries the metadata fields appropriate to its source type'. Guidelines are inside the ratified definition; three national_fw rows carry it (query). NOT A DEFECT under the operative definition (the value's name is misleading; that is a doctrine question, not a row error). metadata_quality is in neither _AMENDABLE nor _CORRECTABLE in any case.
- **Verb and arguments:** none
- **Rows touched:** none
- **Before / after:** unchanged
- **Migration:** none

## SR-13

- **Defect as stated:** REF-01049 coordinator Eric Alexandre (p.23) not stored.
- **Checked in the bytes:** p.23 line 846 as quoted in SR-11. CONFIRMED absent: evidence_source_authors for REF-01049 holds Cimala, Matthieu, Nauleau, Olny, Saby (ids 316-320).
- **Verb and arguments:** No verb adds an author or contributor row to a DOI-less source, and the hand-SQL ruling as relayed covers UPDATE of named rows only, so no INSERT was written. NOT REPAIRABLE now.
- **Rows touched:** none
- **Before / after:** unchanged. Tooling gap: no verb adds a contributor row (coordinator, editor) to evidence_source_authors (GAP-401 item 3).
- **Migration:** none

## SR-14

- **Defect as stated:** Extraction 265 (REF-01051 Gaudiot and Martins): the figure is attributed to ABNT NBR 10152:2017; confirm the wording and whether the standard's interval is retrievable.
- **Checked in the bytes:** 292e71778d1b98a7-full-text.txt lines 736-741 (PDF p.23, chapter p.50): 'Segundo a ABNT NBR 10152:2017 (https://www.normas.com.br/...) , que rege a acústica em ambientes internos e edificações, é importante a mensuração dos níveis de pressão sonora para o conforto ambiental. A norma estabelece o intervalo de 40 a 50 dB como confortáveis.' CONFIRMED: the chapter attributes the range to the standard and names no room type or weighting for it; the stored setting already says 'not checked against the standard'. Retrieval of the standard: the catalogue page the chapter cites returned HTTP 403 ('ERRO CF-403', 3956 bytes); the Wayback Machine lists a 2026-08-11 snapshot, and both the `if_` and plain forms returned a connection reset through the egress proxy (curl exit 35, 000). That catalogue page would not carry the classroom table in any case; the standard itself is sold by ABNT. NOT RETRIEVABLE in this environment. Masiero (REF-01046, PDF p.7, section 2.6) states 'NBR 10152 specifying a limit of 40 dBA ambient noise in classrooms' (GAP-399 lists it); the two secondary statements differ and neither was checked against the standard. These failed fetches were not persisted to the retrieval log (no payload).
- **Verb and arguments:** none
- **Rows touched:** none
- **Before / after:** unchanged
- **Migration:** none

## SR-15 (HAND-SQL)

- **Defect as stated:** REF-01044 population match: mismatch_note should now read children.
- **Checked in the bytes:** Database: mismatch_note carries the 2026-12-06 REGRADED correction (children; PROXY), but study_population still reads 'Adult cochlear implant users', and the note's first sentence still says 'Adult CI users only'. 079b6dfd6d61873e.xml abstract: '7 children with CIs in quiet and in noise, and of 18 children with normal hearing in the quiet condition'. DEFECT CONFIRMED in study_population.
- **Verb and arguments:** No verb amends study_population. HAND-SQL below.
- **Rows touched:** evidence_population_match session_2026-12-06-acous-REF-01044-DEAF
- **Before / after:** Before:
  - `SR-15 evidence_population_match.match_id=session_2026-12-06-acous-REF-01044-DEAF`: {"study_population": "Adult cochlear implant users", "mismatch_note": "Adult CI users only; lab speech-recognition in reverberation, not a built room; hearing-aid users and Deaf signers not studied. || REGRADED 2026-12-06 by session_2026-12-06-acoustics-research: PARTIAL -> PROXY. CORRECTION: study_population above says adult; the abstract states 7 children with cochlear implants and 18 children with normal hearing, and the title says children. Adults not studied; grade moved to PROXY (children for DEAF people generally)."}

**HAND-SQL, NOT APPLIED.** The owner's 2026-12-07 ruling (relayed by the orchestrator) allowed it; the harness's permission check refused `emit_data_migration.py --input repair-handsql.sql` followed by `migrate_db.py` from this writer (an agent relay is not the owner's own approval). After = the intended value in the statement; the database still holds the before value. To apply: the owner or orchestrator runs `python3 scripts/emit_data_migration.py --session session_2026-12-06-acoustics-research.md --input scratchpad/session_2026-12-06-acoustics-research/repair-handsql.sql` then `python3 scripts/migrate_db.py`. The statements embed whole note cells computed at 2026-12-07 01:19 UTC; regenerate them if any of these rows changes first.

```sql
UPDATE "evidence_population_match" SET "study_population" = '7 children with cochlear implants and 18 children with normal hearing (normal-hearing children tested in quiet only)', "mismatch_note" = 'Adult CI users only; lab speech-recognition in reverberation, not a built room; hearing-aid users and Deaf signers not studied. || REGRADED 2026-12-06 by session_2026-12-06-acoustics-research: PARTIAL -> PROXY. CORRECTION: study_population above says adult; the abstract states 7 children with cochlear implants and 18 children with normal hearing, and the title says children. Adults not studied; grade moved to PROXY (children for DEAF people generally). || CORRECTED 2026-12-07 by session_2026-12-06-acoustics-research: SR-15 HAND-SQL: study_population was ''Adult cochlear implant users'', contradicted by the abstract (079b6dfd6d61873e.xml: ''speech recognition of 7 children with CIs in quiet and in noise, and of 18 children with normal hearing in the quiet condition''); rewritten. The first sentence of this note (''Adult CI users only'') is wrong for the same reason.' WHERE "match_id" = 'session_2026-12-06-acous-REF-01044-DEAF';
```

Tooling gap: study_population has no amender (GAP-401 item 2).
- **Migration:** not applied

## SR-16

- **Defect as stated:** REF-01045 population match note corrected?
- **Checked in the bytes:** Database: the mismatch_note carries the 2026-12-06 REGRADED PROXY -> PARTIAL correction, which states the 'Inclusive learning environment' column and the Belgian hearing-impaired figure. CONFIRMED corrected. Residual: study_population still says '(general pupil population)'; the note's correction answers it; left (minor, and the figures are GAP-397).
- **Verb and arguments:** none
- **Rows touched:** none
- **Before / after:** unchanged
- **Migration:** none

## SR-17

- **Defect as stated:** Tooling gaps for the corrections no verb makes.
- **Checked in the bytes:** Open gaps searched first: GAP-043 (DOI-less bibliographic fields), GAP-087 (locator, setting, lens), GAP-393, GAP-396, GAP-400 (loc_note, source_section, same-grade population note) already name most. Not named by any open gap: retiring or retargeting a row edge in extraction_relations; amending study_population; adding a contributor row.
- **Verb and arguments:** `add-gap --category AUDT --priority P2 --skill spot-repair --description "Tooling gap (rule 10, for a tooling PR). Three corrections no db.py verb can make ..."` then `amend-gap --gap-id GAP-401` twice (precision on item 3; then the correction that the hand SQL was refused and is not applied).
- **Rows touched:** gaps GAP-401
- **Before / after:** Before: no row. After: GAP-401 OPEN with two appended corrections.
- **Migration:** scripts/migrations/data_20261207011903_2026-12-06-acoustics-research.sql, scripts/migrations/data_20261207012043_2026-12-06-acoustics-research.sql

## SR-18

- **Defect as stated:** Other defects found while verifying (item 11).
- **Checked in the bytes:** (a) Extraction 255's claim_text ends 'in this range.' where the source reads 'in this range.2' (line 1566): the footnote marker is dropped; immaterial to the figure, footnote recorded by SR-06. (b) Extraction 257's loc_note 'p.19-20' (row on p.19 only; SR-04). (c) Relation 65's notes anticipate the hand SQL of SR-10 (see SR-10). (d) REF-01048 jurisdiction 'UK' for an England-only bulletin: 'UK' is the only British code in use and no England code exists; not a defect of this row. (e) Translations 235-237 of 271-273 are by a model below the Opus floor and unreviewed; review was outside this brief.
- **Verb and arguments:** none
- **Rows touched:** none
- **Before / after:** unchanged
- **Migration:** none

## Tooling gaps found

| Gap | Repairs that hit it | Open gap that names it |
|---|---|---|
| correct-source cannot correct any bibliographic field (authors, publisher) of a DOI-less source | SR-01, SR-02, SR-11 | GAP-043 item 1 |
| amend-population-match writes nothing when the grade is unchanged, so a note cannot be corrected | SR-03 | GAP-400 |
| no verb amends evidence_population_match.study_population | SR-03, SR-15 | GAP-401 item 2 |
| no verb amends an extraction's claim_text, source_section, loc_section or loc_note | SR-07, SR-04 | GAP-400; GAP-087 |
| no verb retires, retargets or re-quotes an extraction_relations edge that points at a row | SR-10 | GAP-401 item 1 |
| no verb adds a contributor row (coordinator, editor) to evidence_source_authors | SR-13 | GAP-401 item 3 |
| no column for a producing body distinct from the publisher | SR-11 | none (raise with the tooling PR if wanted) |
| the hand-SQL path the owner allowed cannot be run by a subagent under the harness permission check; the owner or orchestrator must apply repair-handsql.sql | SR-01, 02, 03, 07, 10, 11, 15 | none (process, not tooling) |
