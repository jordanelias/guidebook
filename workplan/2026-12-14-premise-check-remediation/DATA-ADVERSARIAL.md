# Adversarial findings on the data diff (2026-12-15)

**Verdict: the diff is reproducible and contained, but it is not clean.** Two HIGH defects are in the refiled extractions:
- The harm signal on three rows did not reach the live rows.
- Eight live rows lost their reviewed English translations.

Neither is caught by a gate. Every changed row maps to a log entry, nothing was deleted, and the rebuild reproduces the database. Below that are two MEDIUM defects (one is the KR record) and several LOW ones.

I read the DB read-only. `before.db` is HEAD's copy; the rebuild went to `/tmp/claude-0/s/131274634337/scratchpad/rebuilt.db`. The canonical sha256 was e21277fe… before and after my run. My diff script is `/tmp/claude-0/s/131274634337/scratchpad/diff.py`; `coldiff.py` and `pairs.py` sit beside it.

---

**1. HIGH: S1-harm-reached-row. The live rows 447, 448 and 449 carry `harm_finding=0`, and the note recording the harm is gone from them.**
- **Rows:** `source_value_extractions` 447 (REF-01025, the 2007 Swedish consultation response calling 1:12 a "säkerhetsrisk"), 448 (REF-01029) and 449 (REF-01030).
- **Evidence:** the retired rows' notes state "R7 HARM / INADEQUACY FINDING … harm_finding=1" for 93 and 102, and "harm_finding=1" for 104. `before.db` stores 0 for all three.
- **What the session did:** `add-extraction` has `--harm-finding` (`scripts/db.py`, the p_ax parser). The session wrote new rows anyway, carried the 0 "as stored", and replaced the notes with a generic REFILED line.
- **Result:** the live record now holds neither the flag nor the sentence asserting it. The discrepancy lives only in `scratchpad/.../spot-repairs.jsonl` SR-092, SR-093 and SR-094; no gap was filed (only GAP-429 and GAP-430 were added).
- **Shows it:** `python3 /tmp/claude-0/s/131274634337/scratchpad/pairs.py` (the notes diff), plus `select extraction_id,harm_finding from source_value_extractions where extraction_id in (93,102,104,447,448,449)`.

**2. HIGH: L2-fidelity and rule 5. Eight live rows went from reviewed English (OD-30) to unreviewed English.**
- **Rows:** for 447, 449, 450, 454, 455, 456, 457 and 458, `claim_text` is byte-identical to the retired predecessor (`coldiff.py` shows a `claim_text` change only on 102 and 112).
- **Before:** each predecessor had a reviewed `claim_text` translation by an independent Opus instance: 205, 135, 137, 160, 172, 189, 191 and 192.
- **After:** the session wrote fresh unreviewed copies of the same text (377, 381, 383, 391, 393, 395, 397, 399; all `status='translated'`, reviewer NULL) instead of pointing at the reviewed ones.
- **Effect:** under OD-30 no reader may see these. That includes the Co-1 lived-experience rows 454 and 455, which REF-00989 holds as Co-1 evidence.
- **Divergence:** there are now two English readings of identical bytes. For example, reviewed 160 says "used to riding", while new 391 says "used to their chair".
- **Shows it:** `select translation_id,source_row_key,status from translations where source_row_key in ('20','21','27','31','32','93','104','106','447','449','450','454','455','456','457','458')`.

**3. MEDIUM: S3-containment and L2. The claim "Every other field is carried from N unchanged" is false, and the guarding notes left the live rows.**
- **Slug:** `slug` went from 'accessible-circulation-geometry' to NULL on 10 rows (20→454 … 112→451). `add-extraction` has no `--slug`. I checked coverage: `cell-status` still finds that slug through 88 other live parameter-3 rows (187 searches before and after), so nothing is lost today.
- **Caveats:** the scope warnings on the old rows now sit only on retired rows. Examples:
  - 27: "does NOT discuss ramp gradient … Anyone later citing this row for a gradient claim is over-reading it". The live row 456 is still parameter 3.
  - 21: "a BOUNDARY … must not be read as asserting that one-in-eight is acceptable".
  - 31: "RULED BY A GOVERNMENT AGENCY … still not Co-1".
- **Link:** old and new rows are tied only by prose in `notes` and `retirement_reason`; there is no typed pointer.

**4. MEDIUM: S2-mismatch-note-vs-payload. The KR record contradicts itself.**
- **The log:** SR-019 says "not changed; REFUSED; GAP-429", pointing at migration 032907. SR-072 says KR was UPDATEd by hand SQL in `data_20261215033018…sql`.
- **The gap:** GAP-429 (OPEN) still says "The data repair was not made (no hand SQL against a table the CLI reaches)". That is false in the DB it ships in.
- **Incomplete entry:** SR-072 lacks the log's `rows_affected`, `outcome` and `migration` fields.
- **No trace in the DB:** `base_jurisdictions` has no updated stamp, so nothing in the DB records the old name or when it changed.
- **Doctrine, withheld for the owner:** whether a hand UPDATE is legitimate here is the owner's call. Against it: CLAUDE.md §4, rule 10 ("never patched with hand SQL … inside the batch's data migration"), the `name_jurisdiction` docstring and DATA-IMPLEMENTER.md step 2. For it: the owner's 2026-12-07 spot-repair amendment.

**5. LOW: L7-recognition. Ms Naliika's spelling is an unresolved 50/50 that the DB does not flag.**
- The publisher page `47cd6a84…html` (sha matches the manifest) prints "Aisha Naliika" in the Acknowledgements and "Aisha Nalikka" in the identical sentence elsewhere.
- Row `evidence_source_authors` 393 stores 'Naliika' with no flag. The variant is recorded only in SR-075.

**6. LOW: L5-population. REF-01009's `co1_provenance` still credits "Eight Ugandan youth researchers".**
- The four credited are "the remaining members" after the DAC facilitators; the source says six of the eight facilitated. 6 + 4 ≠ 8, so the source is internally inconsistent.
- The six facilitators are named nowhere in the bytes. The warrant was not reconciled with the credited rows (D-0178, resolution clause 2).

**7. LOW: L2-fidelity. The newly written value of row 449 is not the source's bytes.**
- It reads "demander de l'aide" with a straight apostrophe; the payload `46aa46c118ba1973-full-text.txt`, line 1005, has "l’aide".
- It matches only after normalisation. The `claim_text` was carried from 104 with the same flaw.

**8. LOW: rule 7a. The migration summary lines carry typed counts.**
- `data_20261215032907`: "17 … 8 NULL rows". `data_20261215034302`: "twelve … eight readings".
- The `Totals:` lines are generator-computed and correct. I recomputed: 18/52/0; 5/4/0; 61 = 24 + 8 + 12 + 14 + 3, with 12 updates.

**9. LOW: S2. SR-093 overstates the extension of row 448.**
- It says `claim_text` was "extended to the whole bullet", but the bullet continues "Indicar el recorrido accesible más cercano." The row's own note correctly says "whole sentence".

**10. Withheld for the owner: L7-recognition. The name form of TZ.**
- SR-001 settled "United Republic of Tanzania" by the owner's later KR instruction ("match the UN list").
- Ledger reading 3 of the sixth answer named the CSA/ISO naming priority (2026-11-18) as the basis.
- No second-instance check of this delegated adjudication is recorded.

---

**Survived (attacked and held):**
- **Jurisdictions:**
  - Exactly the 17 ledger codes (AR, AT, CL, CO, CR, CY, EC, ET, GH, GT, MA, MX, PE, PH, TH, TZ, UY) were admitted, kind `country`, with nothing extra.
  - Each name matches its M49 row in `b9048114f6e7f2ab.html` beside its alpha-2 code. KR "Republic of Korea" is against 410/KR.
  - `admission_ref` is the owner heading; `add_jurisdiction` checks `_owner_approval` and `ledger_entry_names`.
  - `lang_jur_map` is not in the diff, so scope is unchanged.
- **Language fills (all 8 checked):** the quoted strings are present in the logged bytes. Two are present only across a line break or markup: 3a51db…json and e6042db…txt line 1634. The Crossref `"language":"en"` is present for the four journal articles. All are English, and none of the 44 folds changes more than letter case. No NULL or lower-case `lang_detected` remains.
- **REF-01026 → REF-01032:** same title and year; the notes were appended, not replaced (old text is a prefix of the new). Extractions 95, 96 and 97 were retired in place; relation 41 is mirrored by 42.
- **No deletions:** no DELETE anywhere. Every changed row in every table maps to an SR entry.
- **Specifications:** the 27 links to retired rows are all `excluded`, and their specifications were already retired, so no adjudicated figure moved.
- **Extraction values:** `claimed_value` ⊂ `claim_text` for all 12. The extended claim_texts of 448 and 451 match the payload after whitespace normalisation. Lens links and relations are carried, and every `basis_text` was found in its payload.
- **Translations:** I read all 24 beside their originals and they are accurate.
- **Rebuild:** `migrate_db.py --rebuild` reproduces 64 of 65 tables row for row. `data_migrations` differs only in `applied_at` and `notes`, and the 4 `content_sha` values match the files.

**Not checked:**
- Whether scans 148–150 ("full-read") reflect a real whole-text reading; the writer checks only that the file covers every page.
- The claim that Anexo 2.5.1 and 2.5.2 read the same in both REF-01026 and REF-01032 payloads.
- I did not re-fetch any URL.

```json adversarial-findings
[
 {"lens":"S1-harm-reached-row","subject_table":"source_value_extractions","subject_key":"447","claim_attacked":"refiled rows 447/448/449 carry the harm finding of 93/102/104 faithfully","method":"compared stored harm_finding with the retired rows' notes ('harm_finding=1') and checked add-extraction offers --harm-finding","artefact":"scripts/migrations/data_20261215034302_2026-12-15-data-repairs-after-premise-check.sql","verdict":"SUSTAINED","severity":"HIGH"},
 {"lens":"L2-fidelity","subject_table":"translations","subject_key":"391","claim_attacked":"English readings of the refiled rows are reviewed before a reader sees them (OD-30)","method":"listed translations by source_row_key; 8 live rows with byte-identical claim_text lost reviewed translations 160/172/189/191/192/205/135/137 to new unreviewed copies","artefact":"scripts/migrations/data_20261215034302_2026-12-15-data-repairs-after-premise-check.sql","verdict":"SUSTAINED","severity":"HIGH"},
 {"lens":"S3-containment","subject_table":"source_value_extractions","subject_key":"456","claim_attacked":"every other field is carried from the retired row unchanged","method":"column diff old vs new: slug NULLed on 10 rows; scope caveats left only on retired rows, linked by prose","artefact":"scripts/migrations/data_20261215034302_2026-12-15-data-repairs-after-premise-check.sql","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"S2-mismatch-note-vs-payload","subject_table":"gaps","subject_key":"GAP-429","claim_attacked":"GAP-429 and SR-019 record that the KR name was not changed","method":"compared GAP-429 text and SR-019 with migration 033018 and the live KR row","artefact":"scripts/migrations/data_20261215033018_2026-12-15-data-repairs-after-premise-check.sql","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"S3-containment","subject_table":"base_jurisdictions","subject_key":"KR","claim_attacked":"a hand-SQL UPDATE of a CLI-reachable table is a legitimate spot repair","method":"weighed CLAUDE.md section 4, rule 10, the name_jurisdiction docstring and DATA-IMPLEMENTER.md against the owner's 2026-12-07 spot-repair amendment","artefact":"references/project-standards.md","verdict":"WITHHELD-FOR-OWNER"},
 {"lens":"L7-recognition","subject_table":"evidence_source_authors","subject_key":"393","claim_attacked":"contributor Aisha Naliika is credited as the source spells her","method":"searched the logged publisher page: both 'Naliika' and 'Nalikka' occur in the same sentence in two sections; the DB row is unflagged","artefact":"retrieval-log/session_2026-12-15-data-repairs-after-premise-check/47cd6a84fc738989.html","verdict":"SUSTAINED","severity":"LOW"},
 {"lens":"L5-population","subject_table":"evidence_sources","subject_key":"REF-01009","claim_attacked":"co1_provenance warrant matches the credited contributor rows","method":"compared co1_provenance ('eight') with the acknowledgement's four 'remaining members' and the six unnamed facilitators","artefact":"retrieval-log/session_2026-12-15-data-repairs-after-premise-check/47cd6a84fc738989.html","verdict":"SUSTAINED","severity":"LOW"},
 {"lens":"L2-fidelity","subject_table":"source_value_extractions","subject_key":"449","claim_attacked":"claimed_value is the source's own words","method":"raw and whitespace-normalised substring test against the payload; straight apostrophe where the source has a curly one","artefact":"retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/46aa46c118ba1973-full-text.txt","verdict":"SUSTAINED","severity":"LOW"},
 {"lens":"S2-mismatch-note-vs-payload","subject_table":null,"subject_key":"SR-093","claim_attacked":"claim_text of 448 was extended to the whole bullet","method":"read payload lines 823-827; the bullet continues past the stored sentence","artefact":"retrieval-log/session_2026-12-02-ramp-render-pilot/76d6a5953998c402-full-text.txt","verdict":"SUSTAINED","severity":"LOW"},
 {"lens":"L2-fidelity","subject_table":null,"subject_key":"data_20261215032907","claim_attacked":"migration headers carry no hand-typed counts (rule 7a)","method":"read Summary lines; recomputed Totals from statements","artefact":"scripts/migrations/data_20261215032907_2026-12-15-data-repairs-after-premise-check.sql","verdict":"SUSTAINED","severity":"LOW"},
 {"lens":"L7-recognition","subject_table":"base_jurisdictions","subject_key":"TZ","claim_attacked":"TZ name form settled as the ledger's reading 3 directed","method":"compared SR-001's basis (KR instruction) with reading 3's CSA/ISO naming priority","artefact":"references/project-standards.md","verdict":"WITHHELD-FOR-OWNER"},
 {"lens":"L1-existence","subject_table":"base_jurisdictions","subject_key":"AR","claim_attacked":"each of the 17 admitted names and codes exists in the UN M49 payload and the owner's entry","method":"matched every name against its M49 table row and ISO2 code; matched code set to the ledger heading's list","artefact":"retrieval-log/session_2026-12-14-lang-jur-map-codes/b9048114f6e7f2ab.html","verdict":"SURVIVED"},
 {"lens":"L2-fidelity","subject_table":"evidence_sources","subject_key":"REF-00983","claim_attacked":"the 8 NULL lang_detected fills are English per the logged bytes","method":"grepped every cited payload for the quoted text and the Crossref language field","artefact":"retrieval-log/session_2026-09-16-research-batch-08-ramp-gradient/20515281a437ca18.json","verdict":"SURVIVED"},
 {"lens":"L3-independence","subject_table":"evidence_sources","subject_key":"REF-01026","claim_attacked":"REF-01026 and REF-01032 are one work counted twice, now resolved without deletion","method":"compared titles, years, notes prefix; confirmed 95-97 retired in place and relation 41 mirrored by 42","artefact":"scripts/migrations/data_20261215033430_2026-12-15-data-repairs-after-premise-check.sql","verdict":"SURVIVED"},
 {"lens":"S3-containment","subject_table":null,"subject_key":null,"claim_attacked":"no row changed outside the logged repairs and no history deleted","method":"diffed every table of HEAD's DB against the live DB and matched each changed row to an SR entry; checked append-only notes","artefact":"scripts/migrations/data_20261215034302_2026-12-15-data-repairs-after-premise-check.sql","verdict":"SURVIVED"},
 {"lens":"S4-sequence","subject_table":"source_scans","subject_key":"148","claim_attacked":"readings were recorded before the verified rows that rely on them, and no adjudicated figure was consumed","method":"compared created_at of scans vs extractions; checked spec links to retired rows are all 'excluded' and the specs already retired","artefact":"scripts/migrations/data_20261215034302_2026-12-15-data-repairs-after-premise-check.sql","verdict":"SURVIVED"},
 {"lens":"L6-contrary","subject_table":null,"subject_key":null,"claim_attacked":"rebuild from migrations reproduces every table","method":"ran migrate_db.py --rebuild to scratch and compared all 65 tables row for row; checked content_sha of the 4 new migrations","artefact":"scripts/migrate_db.py","verdict":"SURVIVED"},
 {"lens":"L4-tier","subject_table":"evidence_sources","subject_key":"REF-01009","claim_attacked":"no tier or evidence_type changed in the diff","method":"column-level diff of evidence_sources shows no evidence_type change","artefact":"scripts/migrations/data_20261215033430_2026-12-15-data-repairs-after-premise-check.sql","verdict":"SURVIVED"},
 {"lens":"L8-query-shape","subject_table":null,"subject_key":null,"claim_attacked":"no zero-yield search is relied on","method":"The diff contains no search executions or zero-yield searches, so there was nothing for this lens to attack.","artefact":null,"verdict":"NOT-ATTACKED"}
]
```