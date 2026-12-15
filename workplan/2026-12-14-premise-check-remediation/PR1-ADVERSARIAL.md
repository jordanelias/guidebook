# Adversarial findings on the PR-1 diff (2026-12-15)

## Verdict

The diff should not ship as it stands. The four migrations replay cleanly. Most of the named tests pass in a clean copy of the repository, and the new refusals can fail when they should. But several of the new refusals can be got around through another verb, one with nothing more than a typed value. One required test now fails because of the diff. A ledger entry has been marked confirmed while it carries a false statement about a Co-1 source. The engine writes gap text that names the wrong cause and the wrong fix.

Every probe that writes ran on scratch copies. The canonical `data/guidebook.db` sha256 did not change across this whole pass: `fb860263f86740718801bca37c66b36921c4a14dfdf0f662589044c7c10da3b4`.

**One side effect of mine needs your action.** My first test run (pytest, inside the real tree) ran `test_run_pipeline_refusals.py` as a script. That script writes fixtures into the real log folder, `/home/user/guidebook/retrieval-log/session_fixture/`, which is untracked, and does not remove them. I did not delete it, because I was told to edit nothing. **Delete it before anything else runs.** While it stays (finding 9):
- the same test fails on the next run (`Refusal: observe-term REF-00983 ... session_fixture/...`);
- `bytes_check` reads fixture text as the logged bytes of live sources (REF-00983, REF-00986, REF-01009) and of ids not yet minted (REF-01086, the next id, and REF-01091 to REF-01094).

---

## Findings, worst first

**1. HIGH: one typed value switches off the translation rule (F10) and the "never English into claimed_value" rule (F11) for any source.** `scripts/db.py`, `_AMENDABLE` gains `"lang_detected"`; `amend_source` only folds the case through `_check_language` and checks nothing against the source's bytes.
- Reproduced: `GUIDEBOOK_DB_PATH=<scratch> db.py amend-source --ref-id REF-01044 --field lang_detected --replacement EN --reason probe --session s` was accepted. REF-01044 is a French Brussels regulation ("Règlement régional d'urbanisme…"); its stored language became EN.
- After that, `unusable_figures` treats its figures as English and lets them govern untranslated. `_refuse_gloss_as_value` returns early for `en`. `_translations_owed` stops listing its title and claim texts.
- The F11 refusal message itself tells the operator to run `amend-source --field lang_detected --replacement EN`.
- The plan's F55 said `add-source` and `correct-source`, which read from the payload. It did not say a free-typed amend.

**2. HIGH: the refusal of a statute at a research tier (F13) can be got around by changing the scope.** `_refuse_code_below_regulatory` is called on add-source, on a change of `evidence_type`, and on a change of `source_type`. It is not called on the `field == "scope"` path in `amend_source`, which moves the tier.
- Reproduced on scratch: `amend-source REF-01014 --field source_type --replacement code` was allowed, because standard_eb international is tier 4.
- Then `amend-source REF-01014 --field scope --replacement national` gave `('REF-01014','code','standard_eb','national',2)`: a code at tier 2.
- The Python API also skips the check whenever `tier` is None. Only the CLI derives the tier before the call.
- Test PCA-13a/b/c does not exercise the scope path.

**3. HIGH: the check that a VERIFIED source's authors and title occur in its logged bytes (F21) runs only at add-source.** `insert_evidence_source` runs `_bytes_check`. `verification_status` is in `_AMENDABLE`, and that path has no such check.
- Reproduced: `amend-source --ref-id REF-00994 --field verification_status --replacement VERIFIED` was accepted.
- Yet `bytes_check` reports REF-00994's title "IPC Accessibility Guide, 4th edition" as absent from its bytes. That is the exact state the add-source refusal exists to stop.

**4. HIGH: a ledger entry was changed and self-confirmed while it states something false about a Co-1 source.**
- The diff of `references/project-standards.md` (the OD-146 remainder entry) sets `OD-146 CHECK: confirmed with corrections applied`. It rewrites resolution (1), and its ACTION (3) now says "REF-00993 is re-retrieved or re-typed (no logged bytes were found for it)".
- That is false. REF-00993 has a logged 152,087-byte HTML page (`21d853bd858f33f6.html`) containing `dpi日本会議`.
- The real reason it fails is the matching rule. `retrieval_log._credited_in` requires the whole stored `corporate_name`, `'DPI日本会議（DPI-Japan, Japan National Assembly of Disabled Peoples International）'`. It normalises to `dpi日本会議dpijapan…international`, which is not in the bytes; the short name `dpi日本会議` is. Shown with `normalise_quote(...) in flat`: False for the full name, True for the short one.
- So the entry directs the data PR to re-type (demote) a disabled people's organisation's Co-1 publication because of an English gloss in the name cell.
- The refusal message does not mention `corporate_name_en`. It points to "file the source at the tier its bytes support".
- Live Co-1 sources run through `bytes_check`: REF-00993 shows 1 person, 0 credited.

**5. MEDIUM: a caller was left behind for the dropped `evidence_sources.language`, and a required test now fails.** `scripts/tests/test_db_integrity.py:860` still lists `"language"` among the required columns.
- Run in a clean copy, the test exits 1: `[✗] E01: evidence_sources has all required columns (21 checked) missing: {'language'}`, 56/57 passed.
- Output: `/tmp/claude-0/s/131274634337/scratchpad/out/test_db_integrity.out`.

**6. MEDIUM: the engine writes a false cause and remedy when every figure is excluded as untranslated.** `gap_account` has no branch for `unusable_figures`.
- Scratch run, cell 3×d465. All 36 figures are numeric `claim` rows from DA, DE, FR, IT, SV and ZH sources, and all were excluded as not translated.
- GAP-469 nonetheless reads "none supplies a value or a direction: each that is gathered is a condition, an ungraded row, or a skimmed value", with the remedy "read the parameter for a stated value: `db.py add-extraction`".
- The real cause is translation, and the real remedy is `request-translation` / `record-translation`.
- Each of those 36 figures also gets its own "thin" gap telling the reader to run targeted searches.
- Reproduce: `assess_cell.py --db <scratch> --parameter-id 3 --icf d465 --slug accessible-circulation-geometry ...`, then read `gaps`.

**7. MEDIUM: figures excluded because their source records no language appear nowhere in `cell-status`'s list of owed work.** `unusable_figures` excludes a source with no `lang_detected`. `cell_status`'s `translations_due` comes from `_translations_owed`, which skips such sources ("a source recording none is not listed").
- Measured live: parameter 3×MOB has 13 such figures (e.g. 11–18, 78, 79, 81, 126, 127) excluded by the engine and absent from `owed`. For 12×MOB the count is 4, for 4×MOB it is 2.
- 40 live figures sit on sources with no recorded language: `select count(*) ... where lang_detected is null`.

**8. MEDIUM: the VERIFIED bytes refusal rejects real bibliographic titles, and passes silently when it could read nothing.**
- `_presence_missing` needs the whole title to appear unbroken in the bytes. Four of the eight live VERIFIED sources that fail are correct composite titles of codes and standards: REF-01041, REF-01044, REF-01084 and REF-01085. For example, REF-01085's page reads `nationalconstructioncode2022ncc2022volumeone…`, not the stored phrase. The refusal's advice ("use the wording the bytes carry") would cut edition and volume out of the citation.
- When the bytes cannot be read (`_missing is None`, e.g. a PDF with no text extraction), add-source admits a VERIFIED source with no message at all: a gate that examined nothing and said so to no one.

**9. MEDIUM: "bytes logged in any session" picks up bytes that belong to other works.** `_presence_artefacts` joins manifest lines to a source by their `ref_id` tag across every session.
- REF-01051, "Ten questions concerning autism and auditory accessibility in buildings" (VERIFIED), is matched only against a Portuguese Blucher PDF and its Crossref record (`session_2026-12-06-acoustics-research`).
- REF-01049 is matched only against a French ministry PDF's text.
- Fixture lines also enter (see the warning at the top). REF-00983's haystacks now include `REF-00983-text.txt` from `session_fixture`.
- So credit for a Co-1 co-producer and the VERIFIED check can both be decided by another work's bytes.

**10. MEDIUM: contributors are recorded but nothing displays them.**
- Migration 172's view `v_evidence_authors` filters `role = 'author'`. No script, view or skill reads `role='contributor'` for display (grep of `scripts/`, `skills/`, `.claude/skills/`).
- The bibliography-compiler skill says a contributor "is credited, not printed" but names no surface that credits them.
- REF-01009's four co-researchers, the ones the data PR is meant to credit, would be stored and then shown on no page. CLAUDE.md three things (3): co-producers "stay credited".

**11. LOW-MEDIUM: the rule that a set-aside candidate must give its reason (F45) can be got around.** Only `insert_search_candidate` enforces it.
- Reproduced: `resolve-candidate --candidate-id 1 --disposition EXHAUSTED --redescription probe` gave `('EXHAUSTED', None)` for `why_not_admitted`.

**12. LOW: the other coverage views still count failed searches as searches (F42 only half swept).** `v_coverage_language`, `v_coverage_lens`, `v_coverage_jurisdiction` and `v_coverage_branch` filter only on `deferred_reason`. `v_coverage_priority` now also excludes `query_shape_failure` and `wrong_index`, so the two families disagree. There are 8 live `query_shape_failure` rows. No Python reader of the stale views was found.

**13. LOW: prose left stale, and one hand-typed count.**
- `governance/evidence-methodology.md` §3.2, lines ~233–235, still specifies `clinical_sources`, `co1_sources` and `co2_sources` as fields (dropped by migration 175).
- `scripts/assess/assess_cell.py:174` still says "§2.3 richness checks T6 jurisdiction distinctness".
- `workplan/pipeline-state-graph/build_graph.py:409` keys conflicts on `pop_a`/`pop_b`.
- `IMPLEMENTER.md`'s addendum types "the 17 countries" (rule 7a).

**14. LOW: the unit refusal (F27) sends the operator nowhere.**
- `dbcore.figure_refusal`'s new text says to write a ratio "under the unit of base_units for that ratio's scale". No such row exists (e.g. luminance contrast), and the new refusal says no verb writes `base_units`.
- So a lux or contrast figure found mid-batch can only be filed as a gap until a tooling PR lands (rule 10).
- `points` was added; the plan listed N, s, K, dB and degree (the deviation is explained in the migration).

**15. LOW: gap flood from thin figures.** Five scratch cells filed 100 gaps (`select count(*) from gaps where created_by_session='session_probe'`). Thin gaps are filed even for figures already excluded as skimmed or untranslated.

### What held
- **Rebuild:** `migrate_db.py --rebuild` on a scratch path matches the migrated canonical file in schema, every table's rows (data_migrations excepted), `sqlite_sequence` and user_version (175 = 175).
- **Views:** every view compiles. No foreign key points into `conflicts`.
- **Migration ordering:** the AFTER_DATA markers (172; 175's earlier cutoff is a harmless no-op) replay without error.
- **Tests, in a clean copy:** test_run_pipeline_refusals 619/619, assess_cell_pilot, db_amend_writers 400/400 (needs a git checkout), search_log_completeness, author_presence, icf_hierarchy, translations, identity_need_icf, 2_3, 2_4 all pass. `run_checks.py --selftest` passes.
- **Tests can fail:** disabling `_refuse_gloss_as_value` turned F11-01 and F11-03 red. Disabling the language branch of `unusable_figures` turned four F10 tests red.
- **Writers:** no writer outside db.py inserts into the refused tables (`scripts/research` and `scripts/audit` only in selftests). amend-extraction cannot change a qualitative `claimed_value` (`_refuse_unless_reformat`) or `claim_text` (`_NOT_AMENDABLE_SVE`).
- **Engine on live cells:** no crash on six cells. Code-only 12×MOB came out `stated` at ○, 6000 mm; 4×MOB and 16×BLIND came out pending for want of a direction, with the `set-parameter-direction` remedy.

### Not checked
- Whether the "different Opus-class instance" named in the OD-146 check line exists.
- A `sessions/` grep for "Code-only answer" / OD-96 found nothing; the ruling exists only in the ledger.
- The diffs of `governance/context-map.yaml` and `skills/run-pipeline_SKILL.md` (not read line by line).
- Whether CI's own environment passes the transcripts tracked-file requirement.

Scratch artefacts: `/tmp/claude-0/s/131274634337/scratchpad/rebuilt.db`, `/tmp/claude-0/s/131274634337/scratchpad/work.db` (probe writes), `/tmp/claude-0/s/131274634337/scratchpad/eng.db` (engine runs), `/tmp/claude-0/s/131274634337/scratchpad/out/`.

```json adversarial-findings
[
  {"lens": "L6-contrary", "subject_table": "evidence_sources", "subject_key": "REF-01044", "claim_attacked": "F10/F11: a non-English source's figures are excluded until translated and its qualitative values must be the passage's words", "method": "amend-source --field lang_detected --replacement EN on a French regulation in a scratch DB; accepted with no byte check, after which unusable_figures, _refuse_gloss_as_value and _translations_owed all treat it as English", "artefact": "scripts/db.py _AMENDABLE lang_detected; amend_source", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01014", "claim_attacked": "F13: a statute (source_type code) is never filed at a research tier", "method": "scratch: amend-source source_type code on a tier-4 standard_eb row, then amend-source --field scope national; result code at tier 2", "artefact": "scripts/db.py amend_source scope branch (no _refuse_code_below_regulatory)", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L1-existence", "subject_table": "evidence_sources", "subject_key": "REF-00994", "claim_attacked": "F21: a VERIFIED source's title and authors occur in its logged bytes", "method": "scratch: amend-source --field verification_status VERIFIED on a row whose title bytes_check reports absent; accepted", "artefact": "scripts/db.py insert_evidence_source vs amend_source", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_sources", "subject_key": "REF-00993", "claim_attacked": "ledger OD-146 ACTION (3): 'no logged bytes were found' for REF-00993, CHECK confirmed", "method": "_row_haystacks on REF-00993: 152087-byte HTML logged and containing dpi日本会議; failure is _credited_in needing the full glossed corporate_name", "artefact": "references/project-standards.md OD-146 remainder entry; scripts/research/retrieval_log.py _credited_in", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L7-recognition", "subject_table": "evidence_source_authors", "subject_key": "REF-00993", "claim_attacked": "an organisation of disabled people credited on its own publication meets Co-1's credit condition", "method": "normalise_quote of stored corporate_name vs bytes: full glossed name absent, the short DPO name present; the refusal advises re-tiering", "artefact": "scripts/research/retrieval_log.py _credited_in", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S3-containment", "subject_table": null, "subject_key": "test_db_integrity E01", "claim_attacked": "migration 172's rule-4 sweep found every reader of evidence_sources.language", "method": "ran scripts/tests/test_db_integrity.py in a clean copy; E01 red: missing {'language'} (line 860 required list)", "artefact": "scripts/tests/test_db_integrity.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "gaps", "subject_key": "GAP-469 (scratch)", "claim_attacked": "a pending cell's gap names its cause and remedy", "method": "engine on 3xd465 in scratch: 36 numeric claims excluded as untranslated; gap says conditions/ungraded/skimmed and remedies add-extraction", "artefact": "scripts/assess/assess_cell.py gap_account", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "parameter 3 x MOB", "claim_attacked": "cell-status judgment owed lists what keeps the cell's figures from use", "method": "compared assess_cell.unusable_figures with cell_status translations_due: 13 'language not recorded' exclusions are in neither owed list", "artefact": "scripts/db.py cell_status and _translations_owed", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "evidence_sources", "subject_key": "REF-01085", "claim_attacked": "the VERIFIED bytes refusal refuses only invented fields", "method": "bytes_check over live VERIFIED rows: 4 of 8 failures are correct composite code titles not contiguous in the page (REF-01041, 01044, 01084, 01085); unreadable bytes pass silently", "artefact": "scripts/research/retrieval_log.py _presence_missing", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L3-independence", "subject_table": "evidence_sources", "subject_key": "REF-01051", "claim_attacked": "bytes_check reads the bytes logged for this source", "method": "_row_haystacks: REF-01051 (autism acoustics paper) matched only to a Portuguese Blucher PDF; REF-01049 to a French ministry PDF; session_fixture lines tagged with live ids REF-00983/00986/01009 read as their bytes", "artefact": "scripts/research/retrieval_log.py _presence_artefacts", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L5-population", "subject_table": "evidence_source_authors", "subject_key": "role=contributor", "claim_attacked": "a co-researcher credited as contributor stays credited on the page", "method": "grep of scripts/skills for readers of role='contributor'; v_evidence_authors filters role='author'; no surface shows contributors", "artefact": "scripts/migrations/172_author_role_contributor_and_language_drop.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L8-query-shape", "subject_table": "search_candidates", "subject_key": "1", "claim_attacked": "F45: a set-aside candidate always records why_not_admitted", "method": "scratch: resolve-candidate --disposition EXHAUSTED on a blank-reason candidate; stored why_not_admitted NULL", "artefact": "scripts/db.py resolve_candidate", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L6-contrary", "subject_table": null, "subject_key": "v_coverage_language", "claim_attacked": "F42: a failed query no longer reads as a search", "method": "read sqlite_master: v_coverage_language/lens/jurisdiction/branch filter only deferred_reason", "artefact": "scripts/migrations/173_pair_scope_warrant_and_failed_search.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": null, "subject_key": "evidence-methodology 3.2", "claim_attacked": "prose callers of the dropped convergence arrays and richness were swept", "method": "grep -r governance scripts workplan for clinical_sources, richness, pop_a", "artefact": "governance/evidence-methodology.md", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": null, "subject_key": null, "claim_attacked": "migrations 172-175 are reproducible from history", "method": "migrate_db.py --rebuild to scratch; diffed schema, all table rows, sqlite_sequence and user_version against the migrated canonical DB: identical", "artefact": "scripts/migrations/175_convergence_source_arrays_drop.sql", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": null, "subject_key": null, "claim_attacked": "AFTER_DATA ordering places the drops after every data migration that names the columns", "method": "read build_plan; rebuild applied 119 schema and 211 data migrations without error", "artefact": "scripts/migrate_db.py", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": null, "subject_key": null, "claim_attacked": "the F10 and F11 tests can go red", "method": "in a scratch copy, disabled _refuse_gloss_as_value and the language branch of unusable_figures; F11-01, F11-03 and four F10 tests failed", "artefact": "scripts/tests/test_assess_cell_pilot.py and scripts/tests/test_run_pipeline_refusals.py", "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "specifications", "subject_key": "12 x MOB (scratch)", "claim_attacked": "a code-only cell is stated at its tier's marker, never at the full marker", "method": "engine on 12xMOB in scratch: stated, marker ○, value 6000 mm; specifications marker CHECK keeps regulatory_stratum_only off ●", "artefact": "references/project-standards.md (Owner answer 2026-12-14 seventh, OD-96)", "verdict": "SURVIVED"},
  {"lens": "L7-recognition", "subject_table": null, "subject_key": null, "claim_attacked": "whether a code-only stated answer at ○ would read to disabled readers as weaker than an evidence-anchored one", "method": "a doctrinal rendering question; the owner ruled the state, the page wording is the owner's to vet", "artefact": null, "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L5-population", "subject_table": null, "subject_key": null, "claim_attacked": "study population vs served population of any admitted source", "method": "not attacked: this is a tooling diff that admits no research source, so there is no study population to grade", "artefact": null, "verdict": "NOT-ATTACKED"}
]
```