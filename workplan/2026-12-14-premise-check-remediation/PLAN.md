# Premise-check remediation plan, 2026-12-14

Inputs: the premise-check reports in `scratchpad/123452ba-c155-51b1-a02e-50b204295f90/`, `governance/owner-rulings-guide.md`
(GUIDE), ledger "Owner answers 2026-12-14 (fourth)" and "(fifth)". Every count is a command; re-run it (rule 7a). `Q(sql)` means `sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True).execute(sql)`.
Fixtures the agents wrote on scratch copies (REF-01086/87/89, CON-0001/0003, d4651) are not in the committed database.

Classes: **T** tooling · **D** data repair by migration · **P** prose · **B** blocked on an owner or delegated question ·
**X** refuted, overstated, fixed, or settled as "build nothing".

## 1. Finding register

| Id | Stage | What is wrong for the book | Verified how → result | Governing ruling | Class |
|---|---|---|---|---|---|
| F01 | specification | A cell with no direction of benefit is written `stated`/`provisional` with a marker and no value, and no gap | `assess_cell._compose_headline` returns no value when `direction is None`; `determine` keeps the state. `Q("select sum(accessibility_direction is null) from base_parameters")` → most | run-pipeline §6 ("stays `pending` and names `set-parameter-direction`"); GUIDE §4 OD-144 (no ●, a gap; applied reading) | T |
| F02 | specification | A thin link owes research and leaves no gap row | `thin_extractions` result goes to the report only (`"thin_extractions": sorted(thin)`) | 2026-12-14 PS:9910, PS:9919 ("a call for targeted research"); 2026-11-20 "file all in gap table" (PS:8088) | T |
| F03 | specification | A single code value is withheld as pending | `regulatory_richness` needs ≥2 T4–5 or ≥3 T6 distinct jurisdictions | GUIDE §4 OD-153 ("never hidden until two agree"); answer 5, PS:9776; OM-11:738 | T |
| F04 | specification | Whether a code-only answer reads `provisional` or `stated` | engine writes provisional; no ruling | OD-96, OD-97 (glossary §7 items 47, 48) | B |
| F05 | specification | sha unchanged when a direction is recorded | `stale_determinations` recomputes the stored value | deliberate | X |
| F06 | pipeline | Ramp gradient × mobility refused | engine raises `OpenQuestion` naming OD-92/99/100 | GUIDE §2b, §4: delegated, leaning (a); not the owner's | B |
| F07 | specification | `v_best_practice` passes value-less rows | cause is F01; OR-2's empty headline stays | OR-2 | X |
| F08 | specification | `--trigger-tier` asserts a strength | `raise_determination_gate`: only without a source; caps, never raises | deliberate | X |
| F09 | **FIXED by PR #266 (merged 2026-12-14; `scripts/audit/translation_pointer_audit.py` now PASSES, every current translation resolves).** Class X. Original finding: | evidence/render | Current `translated` rows carry the English of another extraction (offset ≈117, renumbering merge 7c1bdeea, a missed rule-4 sweep) | `db.translation_sha256(dbcore.read_cell(...)[0])` vs `source_sha256` per current row → every mismatch `translated`, none `reviewed`; `translation_pointer_audit.py` already FAILs them (advisory, red on main) | `CLAUDE.md` three things (2); OD-30 (GUIDE §2d); rule 4 | D |
| F10 | judgment | A non-English figure governs before any English exists | `grep -c translation scripts/assess/assess_cell.py` → 0; live non-English figures without a current translation: join `source_value_extractions`→`evidence_sources.lang_detected`→`translations` (hash-matched) | 2026-11-20 PS:8139; 2026-12-14 PS:9983; ledger "(fourth)" second correction and ACTION (3) | T |
| F11 | judgment | A non-English source's qualitative `claimed_value` is English the passage does not contain | `Q("…claim_type='qualitative' and claimed_value is not null and instr(claim_text, claimed_value)=0")`, restricted to non-English `lang_detected` → confirmed (ja, nl, sv, es, fr) | `CLAUDE.md` three things (2): "never English into `claimed_value`" | T |
| F12 | judgment | English sources' rows hold paraphrases | same query | run-pipeline §7 Voice quotes the source's sentence | X |
| F13 | judgment | One `amend-source` call moves a statutory code to T1 or Co-1 | `_retype_source` never reads `source_type`; `Q("select source_type, tier, count(*) from evidence_sources group by 1,2")` → every `code` row T6 (no live case) | tier-system §§5, 8 (regulatory stratum walled off); report: "maintainer can settle" | T |
| F14 | judgment/evidence | Co-1 rests on a free-text warrant ("x" accepted); no co-producer role exists | `Q("select role, count(*) from evidence_source_authors group by 1")` → `author` only, column has no CHECK | "Co-researchers as per academia" (OD-146, OM-12:1123); OD-51 (proof of authorship, PS:7999); T8 typed columns | T |
| F15 | judgment | Whether a credited row is a condition of Co-1 standing | OD-146 status "in part" | GUIDE §4 OD-146: delegated adjudicator | B |
| F16 | evidence | REF-01084 is Co-1 at T1 while its own warrant says the bytes do not show co-production by blind people | `Q("select tier, evidence_type, co1_provenance from evidence_sources where ref_id='REF-01084'")` | D-0178, OD-51; GUIDE §4 OD-146 | D |
| F17 | evidence | REF-01009's eight disabled co-researchers exist only in prose | its `co1_provenance` | OD-146 | D |
| F18 | judgment | Population-match grade optional | engine flags it | OD-137 | X |
| F19 | judgment | No stale state | — | GUIDE §4 OD-156 | X |
| F20 | judgment | Model floor not enforced | names only | §6 process rule | X |
| F21 | evidence | An invented author is written and flagged only later by an advisory check | `author_fidelity` is advisory; add-source runs no diff. `retrieval_log.py --verify-authors --all-sessions` → no person absent; four titles ✗ | `CLAUDE.md` three things (1), §5(c); report: "maintainer can settle" | T |
| F22 | evidence | Titles of REF-01041, REF-01044, REF-01084, REF-01085 not found in their retrieved bytes | same run, ✗ lines | `CLAUDE.md` three things (1) | D |
| F23 | evidence | Dropped co-producer undetectable on HTML/PDF | presence mode says so | OD-32; F14 narrows it | X |
| F24 | evidence | One work admitted several times | committed: `Q("select lower(pub_title), group_concat(ref_id) from evidence_sources group by 1 having count(*)>1")` → REF-01026/REF-01032, one decree, two URLs | 2026-08-23 "we need to deduplicate" (GUIDE P13) | T |
| F25 | evidence | The duplicate REF-01026/REF-01032 | same | same | D |
| F26 | evidence | A figure marked `contradicted` still governs | `extraction_status` CHECK admits it; `determine` never reads it; `Q("select extraction_status, count(*) …")` → none today | report: "maintainer can settle" | T |
| F27 | evidence/base | `claimed_unit` holds conditions, English prose and a Swedish word; degrees have no unit | `Q("select count(*) from source_value_extractions where retired_at is null and claimed_unit is not null and claimed_unit not in (select unit from base_units)")`; `Q("select unit from base_units")` | §4 schema shape (2026-11-06); three things (2); T-030 | T |
| F28 | evidence | The live rows of F27 | same query | same | D |
| F29 | evidence | No blind second reading | — | OD-32; PS:8272 | X |
| F30 | evidence | Passages live at judgment | — | GUIDE §5b(1) | X |
| F31 | evidence | Identical translation accepted | none held | OD-30 review | X |
| F32 | base | An ICF code or title not in the fetched WHO file is accepted | `insert_icf_code` accepts a non-payload `--title-source` ("weaker") and never checks the imported tree; live titles are payload-sourced (`Q` on `base_icf.title_source`) | three things (1) | T |
| F33 | base | Reviewer is the translating session; name plus suffix | `Q` over current `reviewed` rows → reviewer names a separate Opus instance; none `person` | OVERSTATED: OD-30 asks a separate instance, not session (GUIDE §4 OD-149) | X |
| F34 | base | `reviewed_by_kind = 'person'` accepted with a model name | none today | answer 2 ("note in database column if human reviewed") | P |
| F35 | base | `set-pair-scope` keeps no warrant | `set_pair_scope` checks the heading and stores nothing | GUIDE §4 OD-155 ("Record the reason"); OM-11:8 | T |
| F36 | base | `lens-crosswalk` is silent on an unknown identity | `lens_crosswalk` | three-lens rule; a typo reads as "no needs mapped" | T |
| F37 | base | P1/P2/P3 order not held | — | GUIDE §4 OD-155 | X |
| F38 | base | Spelt-out numbers unchecked | — | OD-30 review | X |
| F39 | base | Contract `base.re_entry` lists one carrier | `governance/pipeline-contract.yaml` | `add-term --from-observation` is a second | P |
| F40 | base | `terms.domain` has no CHECK; `functional_axis` held | `Q` on `terms.domain` | `domain_key` normalises; T010-01; token never shown | X |
| F41 | research | `cell-status` reports searches that found results as "examined, empty" | `cell_status`: `examined_empty` = `results_admitted = 0`; `Q("… where deferred_reason is null and results_found>0 and coalesce(results_admitted,0)=0")` → most found-searches | 2026-12-14 clarification (PS:9989); OD-138 (4) | T |
| F42 | research | A `query_shape_failure` search counts as searched | same function; `v_coverage_priority` reads no `absence_class` | OD-138 (4) | T |
| F43 | research | Search order not refused | — | GUIDE §4 OD-150 | X |
| F44 | research | Prior written with results | `backfill` marks post-hoc | R8 | X |
| F45 | research | Exclusion reason optional | `insert_search_candidate`; `Q("select disposition, sum(why_not_admitted is null or trim(why_not_admitted)='') from search_candidates group by 1")` | OM-11:8 ("explicitly record all issues") | T |
| F46 | research | One work, several candidates | counting happens at admission (F24) | — | X |
| F47 | research | "Done" not computed | — | GUIDE §4 OD-151 | X |
| F48 | synthesis | Engine reads no conflicts or connections | `Q("select count(*) from conflicts")`, connections → both empty | OD-147 answered; marker stays by tier (GUIDE §4) | P |
| F49 | synthesis | Independence not by author group | — | GUIDE §4 OD-148 | X |
| F50 | synthesis | Conflicts found only by an agent | — | PS:8272 | X |
| F51 | synthesis | `connections.opus_reviewed` hard-coded 0 | `grep -n opus_reviewed scripts/db.py` | a column only ever 0 attests nothing (§8: delete the cause) | T |
| F52 | synthesis | METHODOLOGY with one member; member of an unadmitted source | arity deliberate (run-pipeline §5); members are figures on VERIFIED sources | "admission" open, glossary §7 item 17 | X |
| F53 | synthesis | `conflicts` keyed `pop_a`/`pop_b` (identity only) | `PRAGMA table_info(conflicts)` | three lenses, 2026-08-28; "we don't use the word population" (PS:2457) | T |
| F54 | synthesis | `convergence_assessment` holds JSON arrays beside `convergence_sources` | `assess_cell.py` writes `clinical_sources` … `discounted_sources` and the junction | rule 5; "we do NOT want to have data joined in cells" (PS:4963) | T |
| F55 | synthesis | `lang_detected` mixed case; `evidence_sources.language` empty | `Q("select lang_detected, count(*) …")`; `Q("select count(*) … where language is not null")` → 0 | rule 5; schema shape | T |
| F56 | synthesis | The live rows of F55 (case; some NULL) | same | same | D |
| F57 | render | No renderer or vetting page | `ls scripts/generate/` | the render build, not remediation | X |
| F58 | render | Headline value not pointed at its figure | `stating_ids` not stored | render build names its reader | X |
| F59 | render | `--show` reviewed only | — | REFUTED: OD-30 (GUIDE §4) | X |
| F60 | render | Search scope, dissent, empties on page | — | GUIDE §4 OD-152, 154 | X |
| F61 | base | 17 language-map countries absent from the jurisdiction list | `Q("select count(distinct jurisdiction) from lang_jur_map where jurisdiction not in (select jurisdiction_code from base_jurisdictions)")` | OD-143: an owner entry naming the codes | B |
| F62 | base | `jurisdiction_db_vocabulary.py` exempts `lang_jur_map` as "candidates" | its `CANDIDATE_TABLES` comment | OD-46 admits them as scoped-out | P |
| F63 | base | Held jurisdiction names written without a retrieval | UN M49 payload is committed under `retrieval-log/session_2026-12-14-lang-jur-map-codes/` | three things (1); "actual country name" (2026-12-02) | D |
| F64 | pipeline | run-pipeline §5 says engine reading synthesis is "open owner question 12" | its text | OD-147 answered | P |
| F65 | pipeline | stage map puts `extraction_relations` at judgment; run-pipeline files edges at synthesis | `governance/stage-map.yaml` R32 note | R32; §3 re-entrancy | P |
| F66 | pipeline | Stale "OW-1b", "scope_status", "17 codes open" | `grep -rn` → gone (harmony pass) | — | X |
| F67 | glossary | Missing entries; four words open | glossary §7 | nothing wrong reaches the book | X |

## 2. The T items: smallest change

By §8's order. "Book": what reaches the book without it.

- **F01** (reuse). In `assess_cell.determine`, when `_direction is None` and the composed value is empty for a reason
  other than OR-2's all-conditioned case, set `state='pending'` and let the existing pending path write its gap, its
  text naming `set-parameter-direction`. Book: ● beside no number. Test: `scripts/tests/test_assess_cell_pilot.py` (a direction-less fixture must come out pending with that gap).
- **F02** (reuse). `gap_account` already files pending gaps; extend it to file one gap per cell whose
  `thin_extractions` is non-empty, naming the figures. Book: a thin ⚠ no work list chases. Test: `test_assess_cell_pilot.py`.
- **F03** (delete the cause). Remove `regulatory_richness`'s distinct-jurisdiction thresholds so one code source yields
  its value at its tier's marker; the state is `stated` (OD-96 answered 2026-12-14 (seventh)). Book: a value the owner ruled shown is
  hidden. Test: `test_assess_cell_pilot.py` (one T6 source → value at ○). Sweep §2.3 prose in `governance/evidence-methodology.md`.
- **F10** (reuse). In `determine`, exclude from governing a figure whose source `lang_detected` is not English and whose
  `claim_text` has no current `translated` or `reviewed` translation with a matching hash (`dbcore.read_cell`,
  `db.translation_sha256`; machine translation counts, answer 2); a NULL language excludes too ("language not
  recorded"). The exclusion is a `specification_extraction_links` row `role='excluded'` with its reason. In `db.py
  cell_status`, judgment `owed` lists the due translations by calling `translations_due('judgment')`. Book: a page resting on a sentence nobody rendered. Tests: `test_assess_cell_pilot.py`,
  `test_translations.py`.
- **F11** (reuse). `insert_extraction` and `amend_extraction` refuse a qualitative
  `claimed_value` that does not occur in `claim_text` when the source's `lang_detected` is not English. Book: English no source wrote. Test: `test_run_pipeline_refusals.py`.
- **F13** (one refusal). In `_retype_source` and the add-source insert path, refuse `source_type='code'` with an
  `evidence_type` whose `derive_tier` is below 4, or `co1`; the set read from `schemas.tier_derivation`.
  Book: a statute shown at ●. Test: `test_db_amend_writers.py`.
- **F14** (column vocabulary, then reuse `correct-source`). Schema migration: CHECK on
  `evidence_source_authors.role IN ('author','contributor')`. `correct-source` gains a repeatable `--contributor`
  whose name must be present in the logged payload (the presence core of F21), written `role='contributor'`. If the
  delegated resolution of F15 makes a credited row a condition, `_retype_source` to `co1` and add-source with
  `evidence_type co1` refuse a source with no `author`/`contributor` row found in its payload. Book: co-producers
  erased while the tier is claimed. Tests: `test_author_presence.py`, `test_db_amend_writers.py`.
- **F21** (reuse). Make `retrieval_log._verify_presence`'s comparison a pure function (people, title, bodies → absent
  fields); add-source calls it for a VERIFIED source and refuses what is absent; `author_fidelity` uses the same core. Book: an invented co-author. Test:
  `test_author_presence.py`.
- **F24** (one refusal). add-source refuses a DOI, a normalised URL, or a casefolded title with the same `pub_year`
  that a live (not superseded) source holds, naming it and `supersede-source`. Book: one study counted as several.
  Test: `test_db_amend_writers.py`.
- **F26** (reuse). Add `extraction_status <> 'contradicted'` beside `_live_figure` in the gather clauses, reported as
  excluded. Book: a figure a second reader rejected still sets the page. Test: `test_assess_cell_pilot.py`.
- **F27** (rule, then data). `insert_extraction` refuses a `claimed_unit` that is not a `base_units.unit`; the schema migration adds the `base_units` rows the live figures already use
  (N, s, K, dB, degree; degree under its own kind, never compared with a gradient; a gap records the conversion).
  Book: one unit read as "different units"; conditions hidden in a unit cell. Test: `test_run_pipeline_refusals.py`.
- **F32** (delete the weaker branch). `insert_icf_code` refuses a title not checked against a payload, and, once a WHO
  tree is imported, a code absent from it. Book: an ICF name from memory. Test: `test_icf_hierarchy.py`.
- **F35** (one column). Migration adds `lang_jur_map.scope_approval_ref`; `set_pair_scope` writes the heading it already
  verifies. Book: an unsearched pair read as "no
  literature". Test: `test_db_amend_writers.py`.
- **F36** (one refusal). `lens_crosswalk` refuses a code not in the identity table. Test: `test_identity_need_icf.py`.
- **F41, F42** (fix the reading). `cell_status`: `examined_empty` = `results_found = 0` and `absence_class` not
  `query_shape_failure`/`wrong_index` (those go to `owed`); a search with results and no admission is `held` as
  screened. Migration recreates `v_coverage_priority` reading `absence_class`. Book: "searched, empty" where papers were found. Test: `test_search_log_completeness.py`.
- **F45** (one refusal). `insert_search_candidate` refuses a blank `why_not_admitted` for `OUT-OF-SCOPE` and
  `EXHAUSTED`. No vocabulary is added. Test: `test_db_amend_writers.py`.
- **F51** (delete). Drop `connections.opus_reviewed` and its hard-coded write (grep `scripts/migrations/data_*` first,
  rule 5; the table is empty). Fix the two tests that pass it.
- **F53** (re-key an empty table). Migration replaces `pop_a`/`pop_b` with the three lens columns per side under the
  at-least-one CHECK; `insert_conflict` takes `--identity-a/--icf-a/--needs-a` and `-b`. Test:
  `test_db_amend_writers.py`.
- **F54** (delete the copy). The engine stops writing the JSON array columns; `validate_evidence_state.py` and the
  pydantic model read `convergence_sources`; a schema migration ordered after every data migration that inserts them
  (`-- AFTER_DATA:`) drops them. Tests:
  `test_evidence_cell_state_2_3.py`, `test_validate_evidence_state_2_4.py`.
- **F55** (delete and normalise). add-source and `correct-source` store `lang_detected` in the case
  `lang_jur_map.language` holds (read, not typed); drop the empty `evidence_sources.language` if its rule-4 sweep (views included) finds no reader. Test: `test_db_amend_writers.py`.

Not built: F57, F58 (render build); F48 (nothing to read; the page joins by `parameter_id`).

## 3. Batches

Rule 10: PR-1 (tooling) merges first. `scripts/db.py` is touched by A, B1, B2 only, in that order; each migration takes the
next number at its turn. `--selftest` after a rename (B2, F); the diff-scoped gate once, at PR-1's end.

**PR-1 (tooling).**

| Batch | Items | Files owned | After |
|---|---|---|---|
| 0 | Delegated resolution of OD-146's remainder (F15: is a credited `author`/`contributor` row on retrieved proof a condition of Co-1; record leans yes by OD-51) | `references/project-standards.md` (one "Delegated resolution" entry) | — |
| A | F13, F14, F21, F24, F32, F55 | `scripts/db.py` (source and ICF writers), `scripts/research/retrieval_log.py`, migration *n*, `schemas/evidence_source.py` if needed, tests named above | 0 |
| B1 | F10 (cell-status half), F35, F36, F41, F42, F45 | `scripts/db.py` (research verbs), migration *n+1*, `test_search_log_completeness.py`, `test_identity_need_icf.py` | A |
| B2 | F11, F27, F51, F53 | `scripts/db.py` (extraction, connection, conflict writers), migration *n+2*, `test_run_pipeline_refusals.py` | B1 |
| E | F01, F02, F03, F10 (engine half), F26 | `scripts/assess/assess_cell.py`, `test_assess_cell_pilot.py`, `governance/evidence-methodology.md` §2.3 prose | none (may run beside A–B2) |
| F | F54 | `scripts/assess/assess_cell.py`, `scripts/validate_evidence_state.py`, `schemas/`, migration *n+3*, the two state tests | E, B2 |
| P | F34, F39, F48, F62, F64, F65, and run-pipeline text for every new refusal | `.claude/skills/run-pipeline/SKILL.md`, `governance/pipeline-contract.yaml` (then `research_contract_sync`), `scripts/audit/jurisdiction_db_vocabulary.py` comment, `governance/conceptual-model.md` (opus_reviewed) | all above |

**PR-2 (data, after PR-1 merges).** Scratch copy → `db.py` verbs → `emit_batch_sql.py` → `emit_data_migration.py`.

| Batch | Items | How |
|---|---|---|
| D1 | F09 | **Done by PR #266; not built here.** Re-derived after #266 merged: the pointer audit passes. |
| D2 | F16, F17, F22, F25, F56, F63 | Under batch 0's resolution: REF-01084 by `amend-source --field evidence_type` with the adjudication recorded; REF-01009 contributors by `correct-source --contributor` from its payload; the four titles by `correct-source --field` from their payloads (or a recorded reason where the bytes name it otherwise); `supersede-source` REF-01026 → REF-01032 (the official gazette) after reading both payloads; `lang_detected` normalised and the NULL rows set from their bytes; jurisdiction names checked against the M49 payload |
| D3 | F11's live rows | `amend-extraction --field claimed_value` to the passage's own words, or NULL with reason, for the non-English qualitative rows the F11 query lists |

**PR-3 (tooling, one line each).** Promote `translation_pointer_audit` to `level: blocking` (green since #266 merged)
(F09: it was the check that could have gone red). After OD-143 is answered, delete `CANDIDATE_TABLES` from
`jurisdiction_db_vocabulary.py`.

**PR-4 (data, its own plan).** F28: each live `claimed_unit` outside `base_units` split into its unit, a
`condition_on` row and `--setting`, through `amend-extraction` and `relate-extraction`. It is judgment work on many
rows and is sized and adversarially checked as a research batch.

## 4. Questions that remain

All other questions are applied from the record (GUIDE §4). No OD is minted (next free: 157).

- **OD-143.** Name the 17 countries (AR, AT, CL, CO, CR, CY, EC, ET, GH, GT, MA, MX, PE, PH, TH, TZ, UY) in an owner
  entry as admitted and scoped out, with the name forms Opus proposes. In the book: a study from those countries can
  carry its country; nothing about them is owed or shown.
- **OD-97 only (OD-96 is answered: code-only is `stated`).** Is an answer resting only on grey sources "provisional" or "stated" at its
  marker? In the book: the word printed beside every code-only answer, including the ones F03 makes visible.
- **Delegated, not the owner's:** OD-92, OD-99, OD-100 (they unblock the ramp-gradient page; the record leans (a)) and
  OD-146's remainder (batch 0). OD-144's second half and OD-152's display half are applied for his vetting on the first
  rendered page.


## Currency (2026-12-15)

PR #266 merged. Where this plan and #266 differ, #266 stands (owner, 2026-12-15: the ecosystem clarifications supersede this session). F09/D1 are closed by it. Re-check every other item against main before building.


## Added 2026-12-15 (owner)

Data PR, batch D2 / F63: `base_jurisdictions.name_en` for KR becomes "Republic of Korea" (owner: "change South Korea to match the UN list"; ledger "Owner instruction 2026-12-15 (second)"). Not built in PR-1 (rule 10).
