# FABLE-AUDIT: handshake audit of the repository against the owner's frame

Auditor: Fable, 2026-12-06, branch `claude/awesome-carson-357pna` (PR #258), HEAD `8b4f526e`, schema `PRAGMA user_version` = 169.
Read-only: no tracked file was changed and `data/guidebook.db` did not move (`sha256sum data/guidebook.db` before and after: `d0f1e803…`).
Every figure below is a measurement taken today. Re-run the command beside it rather than trust it (rule 7a).

Working files, all under `/tmp/claude-0/-home-user-guidebook/f7d99421-62df-54a8-97e7-8cdccb378a74/scratchpad/fable/`:
`hops.py` and `hops.out` (per-hop orphan counts), `walks.py` and `walks.out` (six concrete walks), `gate.txt` (the one gate run),
`selftest.txt`, `schema.txt`, `joined.out`, `walkability.out`, `verbs.txt`, `scratch.db` (a disposable copy).

---

## 0. Verdict

1. **Research can run today. Nothing mechanical stops it.** The research, record and verify path ran end to end on 2026-12-02/04
   (seven admissions; `python3 scripts/audit/research_batch_dod.py --session session_2026-12-02-ccr-ca753641-j4c63c` prints COMPLIANT).
   The dry path works on a scratch copy: `db.py coverage --slug accessible-circulation-geometry`, `db.py cell-status --parameter-id 4 --jurisdiction DK --language DA`,
   and `db.py log-search … --dry-run` (it refuses a missing prior and a zero-yield search with no `--absence-class`, which is correct).
   The gate is clean: `RESULT: PASS — 73 check(s) green, 4 nothing-in-scope, 11 advisory failure(s)`, no blocking red; selftest PASS, 67 cases.

2. **The record is walkable backward from a figure to its search, and it is not walkable from the render end, because there is no render end.**
   No renderer exists, no check reads rendered output, and there is no live determination: all 8 `specifications` rows are retired
   (`select count(*) from specifications where retired_at is null` gives 0). The engine refuses the one cell that has evidence
   (parameter 3 × MOB) on three open owner questions (OD-92, OD-99, OD-100). So the owner's statement (2), "trace every rendered item back to our research",
   holds today for figures and sources, and is untested for determinations and pages.

3. **Four writer gaps are the only remediation that the research record itself needs.** The last batch met them and logged them:
   known-wrong locators, quotations and bibliographic fields that no verb can correct, a verification method that no verb can set,
   a hand `UPDATE` on `base_parameters`, and the refusal of a figure with no lens that the owner called mission critical on 2026-11-28.
   Everything else in the 63 open tasks of `REMEDIATION-PLAN.md` is either research work (do it as research) or apparatus (defer).

4. **The machinery is larger than the frame needs, but culling more of it now is tidiness, not necessity.** One blocking check cannot fail
   (`doctrine_recheck`). Three advisory checks are red by construction. Five base tables have no code reader. Two live rule 5 dual homes are consistent at rest.
   None of these puts a wrong thing into the research record. I recommend four one-line edits and otherwise nothing.

5. **Prior audits: their open findings are mostly done.** Of F1 to F19 in `UNIFIED-PLAN.md`, 12 are done, 4 are confirmed still open, 3 are owner-gated (section 7).

---

## 1. What "handshake" means here

An obligation has a handshake when a counterpart meets it in each direction:

- **Top-down:** an owner ruling or contract criterion has a table that holds it, a verb that writes it, a check that can go red on it, and a skill that drives it.
- **Bottom-up:** a table, verb, check, skill or document serves a stage obligation, and through it the provenance or thoroughness of the research record.
- **Sideways:** two documents that state the same rule agree, and each mechanism a rule names exists.
- **Sequencing:** the order of stages, of writes (FK graph, replay order, re-entry) and of remediation is stated once and followed.

A cell is marked **MISSING** (no counterpart), **GHOST** (a rule names a mechanism that does not exist, or a mechanism no rule names),
**DUAL** (the same fact in two homes, rule 5), or **VACUOUS** (a gate with no subject or no way to fail).

---

## 2. Handshake matrix (stage × table, writer, gate, skill, doctrine)

Row counts: the census query in section 4 of CLAUDE.md, or `python3 …/fable/hops.py`. Stage of a table: `governance/stage-map.yaml`.
Check levels: `python3 scripts/run_checks.py --list` (88 checks: 30 blocking, 56 advisory, 2 informational).

| Stage | Tables (rows today) | Writer verbs | Gates (B blocking, A advisory) | Driving skill | Doctrine | Broken cells |
|---|---|---|---|---|---|---|
| **base** | `terms` 95, `term_aliases` 2383, `base_parameters` 11, `base_jurisdictions` 37, `lang_jur_map` 60, `slugs` 106, lens tables (`base_taxonomy_identity` 23, `base_icf` 136, `access_needs` 17), maps (`identity_icf_map` 61, `identity_need_icf` 65, `access_need_icf` 43), `base_quantity_kinds` 6, `base_units` 7, `parameter_declinations` 1, `term_relations` 0, `term_label_picks` 0, `access_duration` 3, `access_stakes` 3, `life_stage_modifiers` 2, `rooms` 17 | `add-term`, `add-alias`, `add-parameter`, `decline-parameter`, `add-jurisdiction`, `name-jurisdiction`, `add-lang-jur-pair`, `set-pair-scope`, `remove-lang-jur-pair`, `add-identity`, `add-icf-code`, `import-icf-tree`, `add-quantity-kind`, `set-parameter-kind`, `set-parameter-direction` and others | B: `column_vocabulary_audit`, `jurisdiction_db_vocabulary`, `validate_jurisdiction`, `alias_provenance_audit`, `identifier_floor_audit`, `derived_not_curated_audit`, `schema_reference_audit`. A: `validate_parameters` | `run-pipeline` §1 | `functional-taxonomy.md`, `population-taxonomy.md`, `jurisdiction-philosophy.md` | **GHOST:** 5 tables no code reads (section 5). **MISSING:** `base-direction-from-source` has `check: null`; 3 of 4 directions carry no source (`select parameter_id from base_parameters where accessibility_direction is not null and direction_ref_id is null`). **MISSING (writer):** no verb corrects `direction_rationale` (GAP-389, hand `UPDATE` H15, H17). **Label:** 10 base objects serve later stages, not research (section 5). |
| **research** | `search_executions` 227, `search_admissions` 68, `search_candidates` 164, `search_execution_artefacts` 118, `search_execution_forms` 0, `citation_mining` 38, `gap_mining` 0, `research_code_leads` 96, `source_locators` 893; `gaps` 402 (cross-stage) | `log-search`, `amend-search`, `add-candidate`, `resolve-candidate`, `reattribute-candidate`, `link-admission`, `unlink-admission`, `log-mining`, `add-code-lead`, `add-locator`, `add-gap`, `close-gap`, `add-gap-mining`; readers `coverage`, `cell-status`, `unmined`, `is-mined` | B: `research_dod_session` (EXAMINED 7 admissions), `research_contract_baseline_ratchet`, `provenance_artefact_audit` (51 candidates), `research_contract_sync`. A: `research_dod` (red), `research_protocol_audit` (red), `search_log_completeness` (nothing in scope), `citation_mining_session` (nothing in scope) | `run-pipeline` §2, `citation-miner`, `gap-driven-mining`, `adversarial-research`, `economics-researcher` | `research-contract.yaml` R1 to R17, DR-2026-05-09 | **MISSING:** R8 "prior before the search" cannot be recorded in the database (GAP-384); the witness is `priors.md` committed first. **GHOST:** R4 "cross slug × every lens": all 227 searches carry no lens (`hops.out` H5b); the enforcer counts population-match rows instead. **VACUOUS:** the contract's only research criterion (`adversarial-fields-complete`) is read by an advisory check that is red. **DUAL (frozen):** `admitted_ref_ids`, `terms_used`, `citation_mining.connections_produced`. |
| **evidence** | `evidence_sources` 66, `evidence_source_authors` 149, `source_slug_links` 71, `source_scans` 62, `observed_terms` 108, `source_clauses` 0, `reading_deferrals` 0, `case_studies` 0, `economics_entries` 1, `external_root_registry` 0 | `add-source`, `correct-source`, `amend-source`, `supersede-source`, `link-source-slug`, `record-scan`, `defer-reading`, `observe-term`, `add-case-study`, `add-economics-entry`, `register-root` | B: `validate_verification_consistency`, `source_slug_links_duplicates`, `test_db_integrity` (E07 runs `PRAGMA foreign_key_check`). A: `author_fidelity` (red), `metadata_integrity_audit` (red), `scan_debt` (red), `observation_verbatim_audit` | `run-pipeline` §3, `citation-verifier`, `bibliography-compiler` | `tier-system.md`, `evidence-methodology.md`, `co1-operational.md` | **MISSING (writer):** `correct-source` cannot correct a source with no DOI (GAP-393 item 1: REF-01041 title, REF-01037 and REF-01038 author lists). `amend-source` cannot set `verification_method` (GAP-383), so four sources cannot become VERIFIED. **Gate level:** non-negotiable 1's only at-rest check, `author_fidelity`, is advisory and red. The contract's `evidence-verification-gate` is read by `metadata_integrity_audit`, advisory and red on 34 CORRECTED rows awaiting an owner review that has no procedure. |
| **judgment** | `source_value_extractions` 241, `extraction_relations` 57, `extraction_lens_links` 243, `term_adjudications` 102, `evidence_population_match` 68, `extraction_follow_ups` 0; `translations` 232 (cross-stage) | `add-extraction`, `amend-extraction`, `relate-extraction`, `derive-extraction`, `retire-extraction`, `add-lens-link`, `retire-lens-link`, `adjudicate-term`, `add-population-match`, `raise-follow-up`, `request-translation`, `record-translation`, `review-translation` | B: `judgment_handoff_shape`, `extraction_relations_integrity`, `adjudication_integrity`. A: `verified_scan_integrity` (red), `translation_pointer_audit` (PASS, 113), `code_value_identity_audit`, `extraction_follow_up_audit` (nothing in scope) | `run-pipeline` §4, `evidence-auditor` | `evidence-architecture.md`, the 2026-08-27 DRs | **Rule 0 unmet:** `add-extraction` still refuses a figure with no lens (`grep -n 'at least one lens' scripts/db.py`), against the owner's 2026-11-28 "mission critical" statement (GAP-388). **MISSING (writer):** no verb corrects a locator, `claim_text` or the `contested` flag (GAP-087, GAP-393). **MISSING (gate):** nothing checks non-negotiable 2 at rest; 11 rows hold English in `claimed_value` (section 3.3). **DUAL:** `evidence_population_match.source_ref` = `ref_id`. |
| **synthesis** | `convergence_assessment` 5, `convergence_sources` 69, `connections` 0, `connection_targets` 0, `conflicts` 0, `supersession_check` 0, `reasoning_doc_citations` 0 | `add-connection`, `update-connection`, `delete-connection`, `add-conflict`, `update-conflict`, `add-supersession-check`; convergence rows are written by `scripts/assess/assess_cell.py` | none of its own (`opus-routing` and `convergence-independence` have `check: null`) | `run-pipeline` §5, `connection-discovery`, `cross-population-conflict-mapper`, `supersession-audit` | `evidence-architecture.md` §5, DR-2026-06-10 | **GHOST:** `reasoning_doc_citations` has no writer verb and 0 rows, yet two foreign keys point at it. No code reads `connections`, `connection_targets` or `conflicts` (the skill says so). **DUAL (live):** `assess_cell.py:2239` writes the source lists as JSON into `convergence_assessment` and as rows into `convergence_sources`. Five of seven tables are empty, so three skills have never produced a row. |
| **specification** | `specifications` 8 (0 live), `specification_extraction_links` 151, `specification_source_links` 38, `determination_gates` 1 (open) | `assess_cell.py` (the engine), `retire-specification`, `raise-determination-gate`, `resolve-determination-gate` | B: `validate_evidence_state` (EXAMINED 13), `test_db_integrity` K-checks. A: `derivation_handshake_integrity` | `run-pipeline` §6 | `tier-system.md` §5 and §8, the 2026-08-26 and 2026-08-28 rulings | **VACUOUS on live rows:** every check here reads history, because no determination is live. **Blocked:** the engine refuses 3 × MOB on OD-92, OD-99, OD-100. Parameters 4 to 11 have no direction (GAP-097), so no cell can be composed. **DUAL (frozen):** `specifications.governing_refs`. |
| **render** | `weighting_profile` 5 | none | none (`register-invariants` has `check: null`); A: `matrix_consistency` | `run-pipeline` §7 (by hand), `bibliography-compiler`, `prose-style-checker`, `voice-style` | `evidence-architecture.md` §6; the render contract is a DRAFT | **MISSING, whole row:** no renderer (`ls scripts/generate/`), no check, no reader of `weighting_profile`, and no foreign-key path to any other stage (`walkability.out`: every `…<->render` pair reads NO PATH). |
| **cross-stage, infrastructure** | `gaps` 402, `translations` 232, `adversarial_passes` 13, `adversarial_findings` 258, `decisions` 188, `data_migrations` 519 | `add-gap`, `amend-gap`, `close-gap`, `record-adversarial-pass`, `dispose-adversarial-finding`, `close-adversarial-pass`; `migrate` | B: `migration_reproducibility`, `attestation_presence`, `attestation_schema`, `audit_adversarial_use`. A: `adversarial_pass_recorded`, `claims_docket` | `/adversarial`, `/batch-done`, `integrity-protocol` | DR-2026-08-19 §7 | **GHOST:** `decisions` has no writer verb and its newest row is 2026-09-11 (`select max(decision_date) from decisions`); the ledger in `references/project-standards.md` is the live record. **Use drift:** 340 of 402 `gaps` rows are tooling, audit or decision items (`select category,count(*) from gaps group by 1`); only 5 rows carry a `parameter_id`. |

---

## 3. Walkability

### 3.1 Backward, hop by hop (render end to base)

Orphan counts: `python3 …/fable/hops.py`. "FK" means a declared foreign key; every FK hop is proven at rest by the blocking `test_db_integrity` E07 (`PRAGMA foreign_key_check`), which returned no violation today.

| # | Hop | Key | Carrier | Enforced | Proven at rest | State today |
|---|---|---|---|---|---|---|
| 1 | page → determination | none | nothing | no | no | **BREAK.** No renderer, no committed page, no check. |
| 2 | determination → figures | `specification_id`, `extraction_id` | `specification_extraction_links` (FK both ends, NOT NULL), view `v_determination_provenance` | FK | E07; K02 (junction accounts for every figure) | Walks for retired rows (0 dangling). The view returns 0 rows because it filters live rows. |
| 3 | determination → sources | `specification_id`, `ref_id` | `specification_source_links` (FK), view `v_item_provenance` | FK | E07; `validate_evidence_state` | Consistent with hop 2 for all 8 rows (0 mismatches). `governing_refs` JSON is a frozen second home; it agrees. |
| 4 | determination → convergence | `convergence_id` | FK; `convergence_sources` junction (FK) | FK | E07 | Walks. JSON source lists in `convergence_assessment` duplicate the junction (DUAL, live writer); they agree. |
| 5 | figure → source | `ref_id` NOT NULL | FK | FK | E07, `judgment_handoff_shape` | 0 orphans of 241. |
| 6 | figure → place in the source | `source_section`, `loc_*`, `clause_id`, `file_anchor` | text columns | writer only | none at rest | Every live figure has some locator. `file_anchor` is NULL on 221 of 239. `source_section` is free text. Extraction 240's locator is known wrong and cannot be corrected (GAP-393). |
| 7 | figure → reading that covers it | `(ref_id, parameter_id)` | `source_scans`, view `v_scan_ledger` | FK on `ref_id`; coverage by view | `verified_scan_integrity` (advisory, red: 144 pairs across 237 figures) | 53 (source, parameter) pairs have a figure and no covering reading. 32 of 66 sources have no reading row at all. |
| 8 | figure → groups | `extraction_id` | `extraction_lens_links` (FK) | FK | E07 | Every live figure has a link, but 216 of 243 links have basis `carried` (a placeholder copied forward), 27 `context`. |
| 9 | figure → translation | `(source_table, source_column, source_row_key)` | `translations`, a polymorphic pointer | none (SQLite cannot key it) | `translation_pointer_audit` (advisory, PASS, 113) | 0 dangling. 11 of 98 figures from non-English sources have no current translation. |
| 10 | source → authors | `ref_id` | `evidence_source_authors` (FK), view `v_evidence_authors` | FK | E07; truth by `author_fidelity` (advisory, red) | Every source has an author row. Truth: 20 diffed against a byline, 42 presence only, 3 with a name or title absent from the bytes. |
| 11 | source → retrieved bytes | `ref_id` in `retrieval-log/*/manifest.jsonl` | a file, not a table | none | `author_fidelity` | 65 of 66 have a manifest line. **REF-00993 (Co-1) has none.** REF-00997 (UNVERIFIED) has none by the check's count. |
| 12 | source → search that admitted it | `(exec_id, ref_id)` | `search_admissions` (FK both), view `v_source_admission` | FK | R17 in `research_dod_session` (blocking, session scope); baseline ratchet (corpus) | **2 sources have no edge: REF-00987, REF-01010** (R17 baseline 2). REF-00987 governs every retired determination. |
| 13 | search → what it returned | `exec_id` | `search_execution_artefacts` (FK), files on disk | FK; file by convention | `provenance_artefact_audit` (blocking, 51 candidates) | All 118 named files exist. 156 of 227 searches have no payload row (they predate the junction). |
| 14 | search → base | `slug` (FK), `parameter_id` (FK, nullable), `jurisdiction`, `language` (text) | columns | FK for slug and parameter; writer for the pair | `jurisdiction_db_vocabulary` (blocking) for the code | **ONE-WAY by key.** 196 of 227 searches name no parameter; they reach one only through admission and extraction (`v_coverage_parameter_via_admission`). 19 searches sit on a (language, jurisdiction) pair `lang_jur_map` does not hold; 21 store the language in lower case. |
| 15 | term → parameter → figure | `term_id`, `parameter_id` | FK | FK | E07, `adjudication_integrity` | Walks. 8 observed terms are unadjudicated (R16 baseline 8). |
| 16 | mining pass → anchor | `mined_ref_id` (FK); `citation_mining.global_ref_id` (text) | mixed | FK on one, none on the other | none for the text key | 10 `citation_mining` rows name ref_ids the cleared corpus no longer holds (history). 7 tier 1 sources with status `deferred` have no mining search. |
| 17 | adversarial finding → what it attacked | `subject_table`, `subject_key` | text | none | none | Untyped by design. 43 findings name no table. 120 findings have no disposition. |

**Carried in JSON, a delimited cell or prose instead of a key** (`python3 scripts/audit/joined_cells_census.py`: 68 candidate columns of 537): the ones on the walk are
`convergence_assessment.*_sources`, `specifications.governing_refs`, `specifications.functional_basis`, `search_executions.terms_used`, `citation_mining.connections_produced`,
`source_value_extractions.source_section` and `loc_note`, and corrections appended to `gaps.description` (66 rows) and `search_executions.findings_note` (103 rows).
The first five are duplicated by a keyed home and are frozen or agree. The appended corrections are the amendment record T-139 proposes to type; they are legible and I recommend leaving them.

### 3.2 Forward (base to determination, and what is owed)

- **Owed cells exist as a view, in two units.** `v_coverage_parameter_via_admission` gives 506 parameter × pair cells; 242 have no search in the pair, and 22 of the 46 in-scope pairs have never been searched
  (`select count(*), sum(searches_ran_in_pair=0) from v_coverage_parameter_via_admission`). `v_coverage_priority` gives 4715 slug × pair cells, because 103 slugs are owed and only 2 have ever been searched.
  The ruled unit is the parameter and the pair (OR-8). The slug unit is the older one; `db.py coverage --slug` still reports it.
- **Parameter → searches works by key for parameters 12 and 13 only** (10 cells with `searches_naming_parameter > 0`). For the rest the route is derived: search → admission → source → figure → parameter. Only 8 of 241 figures sit on a source whose admitting search named the same parameter.
- **Search → admitted → figures → determination:** FK all the way to the junction; it ends at the retired determinations.
- **Owed-but-unread:** `v_reading_owed` 589 pairs; `scan_debt` 514 pairs. Owed-but-unextracted: about 90 figures in GAP-394. These are honest queues, and they are research work.

### 3.3 Six concrete walks (`python3 …/fable/walks.py`)

| Case | Start | Where it gets to | Where it stops |
|---|---|---|---|
| 1. Determination | `specifications` 8 (parameter 3, MOB, provisional, ≤ 5 %, retired 2026-09-18) | 8 governing figures → 8 sources (7 VERIFIED codes and standards) → convergence 8 (5 clinical, 2 Co-1, 8 discounted) → admissions → searches on slug `accessible-circulation-geometry` | Forward: retired, and the engine refuses to recompute (OD-92, OD-99, OD-100). Backward: REF-00987 has **no admitting search**; the other searches name a slug, not parameter 3. |
| 2. Source with figures | REF-00992 (UK Approved Document M) | 28 figures, 4 reading rows, 4 manifest lines (PDF and derived text), 1 admission, 3 observed terms adjudicated, linked to 5 retired determinations | No population-match row (tier 6; R13 covers tiers 1 to 3 only). Lens links are `carried`. |
| 3. Fragment-only | REF-01043 (Besluit bouwwerken leefomgeving) | Search 227 (origin `incidental`, parameter 13, backfilled prior) → admission → 2 readings (targeted fragment; catalogue fragment) → figure 254 with a translation | `v_scan_ledger`: EXTRACTED 1, READ-PARTIAL 10. Not linked to any slug. Parameter 3 and 4 figures in article 4.30 are seen and not filed. The catalogue reading satisfies R16-scan at fragment scope; the debt stays visible. This is honest. |
| 4a. Co-1 | REF-01006 (participatory audits, India) | Six named authors in `evidence_source_authors`, matching the Crossref payload; `co1_provenance` quotes the methods section; population match present; mined once | No reading row; ledger shows it unread for 10 of 11 parameters. **Co-producers credited: PASS.** |
| 4b. Co-1 | REF-00993 (DPI-Japan) | Corporate author kept in Japanese with an English gloss; 1 figure with the Japanese original and 2 translations | **No retrieval manifest line names it**, though `verified_by_tool` says `retrieval-log`. Its admitting search has no payload row. Its figure's `claimed_value` is an English paraphrase. |
| 5. Translated figure | REF-00990, figures 22 and 23 (Japanese cabinet order) | Original in `claim_text`; translation rows with translator `claude-opus-5-5`, a different reviewer, a review date; `db.py translations --show` prints them side by side | Walks fully. **Original beside translation, who and when: PASS** for the 214 reviewed rows. Both parties are models; GAP-222 notes a review may sit in the translator's own session. |
| 6. No search behind it | REF-00987 (2010 ADA Standards) | 9 figures, 3 readings, linked to 5 determinations | No `search_admissions` row: the walk to research stops at the source. `db.py link-admission` exists for exactly this. |

### 3.4 The three non-negotiables as walk tests

| Rule | Held at write | Tested at rest | Result |
|---|---|---|---|
| 1. Fetch before writing a bibliographic field | `correct-source` takes no value flag; the value comes from the payload | `author_fidelity`, advisory | **Partly.** 3 sources have a stored name or title absent from their bytes (REF-01041 named in the output). REF-01037 and REF-01038 author lists are known wrong (GAP-393). No verb can correct a source without a DOI. |
| 2. Original beside every translated figure; who translated, who reviewed, when; never English in `claimed_value` or `claimed_unit` | `record-translation`, `review-translation` | `translation_pointer_audit`, advisory, PASS on 113 | **Partly.** The pointer and the names hold. But 11 live figures from non-English sources hold English words in `claimed_value` (10 qualitative paraphrases: extractions 20, 21, 27, 31, 32, 93, 102, 104, 106, 112; and 80, a Finnish cardinal with an English gloss in the unit). No check reads this. The original is beside each in `claim_text`, so nothing is lost; the cell is the wrong one. |
| 3. Co-1 co-producers stay credited | `add-source` author rows; `co1_provenance` | `author_fidelity` (presence) | **PASS** for the four Co-1 sources (REF-00989, REF-00993, REF-01006, REF-01009), with the REF-00993 retrieval gap above. |

### 3.5 Is walkability tested or assumed?

- **Tested, blocking, with a subject:** every FK hop (E07, inside `test_db_integrity`, 4563 inspections); a live determination accounts for every figure (K02, vacuous today); admission has a search (R17, 7 admissions); a candidate was in its search's bytes (51 candidates).
- **Tested, advisory:** the translation pointer; verified figure has a full reading (red); authors against bytes (red).
- **Not tested at all:** a figure's locator against the source; the (language, jurisdiction) pair of a search against the map; English in a value cell; `citation_mining.global_ref_id`; anything about a page.
- **`workplan/pipeline-state-graph/walkability.py`** measures the schema's FK topology (64 tables, 114 foreign keys, reachability per stage pair). It proves that a path can exist, not that rows walk it. It is not a registered check. Its useful result today: render has no path to anything, and `base_jurisdictions` and `lang_jur_map` are FK-isolated (searches point at them by text).
- I do **not** recommend a new walk check. The FK hops are already proven; the unproven hops are few and are better closed by a writer refusal (the pair, the locator) than by another audit. `hops.py` is a query list a session can re-run; it need not be registered.

---

## 4. Sequencing

- **Stage order:** the SPINE line of CLAUDE.md §3; `governance/pipeline-contract.yaml` `stages:` is its home (`claude_md_spine`, blocking, PASS).
- **What gates a transition:** nothing mechanical gates one stage from the next. The writers refuse out-of-order writes instead: `add-extraction` refuses an unverified source or an uncovered (source, parameter); `assess_cell` refuses a cell with no direction or with an open owner question; `close-adversarial-pass` refuses a missing lens. That is the right shape for a simple project.
- **Re-entry edges (contract `re_entry:` lists):** research ← evidence (`search_executions.mined_ref_id`, 11 rows), research ← judgment (`extraction_follow_ups`, 0 rows), research ← specification (`gaps.parameter_id`, 5 rows), evidence and judgment ← specification (`extraction_method = 'skim'`, 109 live rows), base ← research (`term_aliases.source_url`). FK edges that point forward: `search_admissions.ref_id`, `search_candidates.resolved_ref_id`, `search_executions.mined_ref_id`, `base_parameters.direction_ref_id` (`walkability.out`).
- **Write order:** scratch copy → `db.py` → `emit_batch_sql.py` → `emit_data_migration.py` → `migrate_db.py`; 313 migration files, 200 of them data (`ls scripts/migrations | wc -l`). `migration_reproducibility` (blocking) PASS, 65 examined.
- **One sequencing statement is stale.** The contract's `judgment` anchor still places the determination machine and convergence at judgment; its own trailing comment says the owner's spine moved them and that no task makes the edit. This is prose; it misleads no writer. Leave it for the doctrine pass.
- **Remediation order as ruled:** the owner's 2026-12-05 answer 3 makes `REMEDIATION-PLAN.md` the order of work (63 open tasks, 8 batches). The owner's 2026-11-28 statements say research starts and tool failures are fixed by hand and recorded. Under the 2026-12-06 frame these two pull apart: the plan is far more machinery than the frame calls for. Section 8, question 8.

---

## 5. Base: what research actually reads

Derived from the functions of `scripts/db.py` that touch each object and from `sqlite_master` (the script is in the session log; re-derive with `git grep -n -w <table> -- scripts skills .claude governance`).
The owner's statement (3): "Our base is just used to set up our research phase."

| Base object | Read by the research stage | Read by later stages only | Disposition | Why |
|---|---|---|---|---|
| `slugs` | yes: `log-search --slug`, `coverage`, `v_coverage_priority` | | **KEEP** | Topic list that frames searches. Its `sl_path` and `bpc_path` NOT NULL columns are prior-version; dropping them is tidy only. |
| `lang_jur_map` (+ `scope_status`), `v_research_scope` | yes: the one home of what is owed | | **KEEP** | The bound of the research phase. |
| `base_jurisdictions` | yes: refusal of an undeclared code; parent roll-up in coverage | | **KEEP** | |
| `base_parameters` (`parameter_id`, `term_id`, `status`), `terms` | yes: `log-search --parameter`, `cell-status`, coverage per parameter | | **KEEP** | |
| `term_aliases` | yes in design (`log-search --form-id`), no in practice (`search_execution_forms` has 0 rows) | judgment (`add-alias` from observations) | **KEEP** | 2382 of 2383 rows are `model_seed` or `unrecorded`; they are search hints, not evidence. |
| `base_taxonomy_identity`, `base_icf`, `access_needs` | in design (`log-search --identity/--icf/--needs`); 0 of 227 searches use them | judgment (lens links), specification (cell key) | **MOVE-ITS-LABEL** | They key judgment's crossing and the determination. Say so in the stage table of CLAUDE.md §3; no schema change. |
| `identity_icf_map`, `identity_need_icf`, `access_need_icf`, `v_lens_crosswalk` | no | judgment (proposals), specification (`functional_basis`) | **MOVE-ITS-LABEL** | |
| `base_quantity_kinds`, `base_units`, `base_parameters.quantity_kind*` | no | judgment (`add-extraction` unit rules), specification | **MOVE-ITS-LABEL** | |
| `base_parameters.accessibility_direction`, `direction_ref_id`, `direction_rationale` | no | specification (the engine) | **MOVE-ITS-LABEL** | Written from an admitted source, so it is a re-entry edge, not set-up. |
| `parameter_declinations` | no | judgment → base re-entry (R16) | **KEEP** | 1 row; read by `add-parameter`. |
| `term_relations`, `term_label_picks` | no | specification and render, in design | **KEEP, empty** | 0 rows each; writers exist. Unproven, not clean (rule 4). |
| `access_duration`, `access_stakes`, `life_stage_modifiers`, `rooms` | no | nothing in code (`owner-browser.yaml` and the stage map only) | **CULL candidate, not necessary** | They hold no research record. Dropping needs a schema migration and, for the taxonomy ones, owner sign-off. Leave them. |
| `weighting_profile` | no | nothing in code; labelled render | **Leave** | Same reasoning. |
| `external_root_registry` | no | synthesis (independence), 0 rows | **KEEP, empty** | Labelled evidence in the stage map; fine. |

The cheapest honest correction is one sentence in CLAUDE.md §3's base row ("the vocabularies research is bounded by; the lens, unit and direction vocabularies are read by judgment and specification").
I do not recommend any base schema change.

---

## 6. Machinery against the frame

### 6.1 Blocking checks (30): what each protects, and whether it had a subject

EXAMINED values were captured by running each blocking check once (`python3 scripts/run_checks.py --changed-from origin/main --explain` hides them for a pass).

| Check | Research-record property | Could it go red on that defect? | EXAMINED |
|---|---|---|---|
| `test_db_integrity` | every keyed pointer resolves; a determination accounts for its figures | yes | 4563 inspections, 47 of 57 checks instrumented |
| `migration_reproducibility` | the database is what the migrations say | yes for row counts; an UPDATE is invisible (the deep form is advisory) | 65 |
| `provenance_artefact_audit` | a candidate was in the bytes its search returned | yes | 51 |
| `research_dod_session` | R1 to R17 on the newest admitting session | yes, for a session that admits a source; a batch that admits none is examined only by the corpus ratchet | 7 admissions |
| `research_contract_baseline_ratchet` | corpus debt never grows | yes | 12 |
| `research_dod_selftest`, `research_contract_sync` | the gate and the injected contract are what they claim | yes | 23; 78 |
| `validate_evidence_state` | a stated determination has governing sources and an honest tier basis | yes in design; **every subject today is a retired row** | 13 |
| `validate_verification_consistency` | a VERIFIED source has a method and an outcome | yes | 5 |
| `judgment_handoff_shape`, `extraction_relations_integrity`, `adjudication_integrity` | one source, many figures; relative figures carry their relation; tiers are derived | yes | 3; 298; 66 |
| `identifier_floor_audit` | a ref_id is never reissued | yes | 3 floors, 313 migrations |
| `alias_provenance_audit`, `source_slug_links_duplicates` | alias attestation; no duplicate filing | yes | 2396; 71 |
| `jurisdiction_db_vocabulary`, `validate_jurisdiction`, `column_vocabulary_audit` | codes resolve to the declared vocabulary | yes | 161; 88; 969 columns |
| `schema_reference_audit`, `derived_not_curated_audit`, `db_path_env_audit`, `claude_md_spine` | tooling integrity (rules 4, 8; the scratch path; the spine) | yes | 2272 refs; see output; 40; 7 |
| `attestation_presence`, `attestation_schema` | rule 2 | yes | 2; 2 |
| `audit_adversarial_use` | adversarial-use catalogue | not assessed [UNVERIFIED] | 9 |
| `check_utf8_md`, `check_json`, `check_yaml`, `validate_cross_refs` | files parse; references resolve | yes | 1653; 743; 47; 197 |
| **`doctrine_recheck`** | cross-references between doctrine files resolve | **No.** `scripts/doctrine_recheck.py:301` returns 0 in `--cross-ref` mode whatever it finds; today it prints 5 warnings, all false positives of its own inventory rule, and passes. | 9 |

Recommendation: change `doctrine_recheck` to `level: advisory` (one line in `governance/check-registry.yaml`). A blocking check that cannot fail teaches the reader that green means nothing. Deleting it, its skill and its protocol document is section 8, question 7.

### 6.2 Advisory checks that are red (11)

| Check | Why red | What it tells the research record | Recommendation |
|---|---|---|---|
| `verified_scan_integrity` | 144 (row, class) pairs across 237 figures | real: figures marked verified, or sitting on a source or pair no full reading covers | research work (plan R2, R3). Keep. |
| `scan_debt` | 514 unread (source, parameter) pairs | real: the owed-reading queue | it is a queue, not a gate. Keep advisory. |
| `author_fidelity` | REF-01041 title absent from its bytes; 3 in the class | real: non-negotiable 1 | fix the rows (plan R1), then make the "absent from the bytes" class blocking by changing its level. No new code. |
| `metadata_integrity_audit` | 34 rows in status CORRECTED, an "owner-review queue" with no procedure | none: the rows were corrected from payloads | owner question 5. |
| `research_dod` (`--all`) | R12: `findings_note LIKE '%cost%'` on 2 searches against 1 `economics_entries` row | none: a keyword stands in for a judgment. The Stop hook prints NON-COMPLIANT at every stop because of it. | delete the keyword test or file the two entries (plan T2). |
| `research_protocol_audit` | 25 issues; CHECK 8 reads `evidence_sources.search_queries_used`, a column with no writer (0 non-null rows) | CHECK 8 duplicates R17 through a dead column | delete CHECK 8 (plan T2). |
| `validate_schema_cross_check` | compares a frozen archive of code leads with the live `research_code_leads` | none: the two are meant to differ | delete the comparison. Tidy; defer. |
| `test_scan_contract` | `owner_browser_build`: 3 base tables have no gloss | none | owner question 9. |
| `skill_vocabulary_audit` | 49 tokens in 13 files; several are false positives (`CURRENT`, `assess_cell`) | weak | defer. |
| `retired_vocabulary` | 310 occurrences, mostly doctrine prose | none | defer to the doctrine pass (owner). |
| `research_tooling_separation` | this branch mixes tooling and two data migrations | real, and waived in the PR body | goes green after merge. |

Four checks ran with nothing in scope (`extraction_follow_up_audit`, `citation_mining_session`, `adversarial_pass_recorded`, `search_log_completeness`): correct for a cleanup session; they prove nothing about it and say so.

### 6.3 Skills (18: `ls skills/*_SKILL.md | wc -l`), commands, agents, hooks

| Skill | Stage served | State | Frame verdict |
|---|---|---|---|
| `run-pipeline` | all | the live route; names the verbs that exist | **KEEP.** Two small disagreements: it says `--stamp <ISO instant>` and the engine refuses that shape; it tells the session to write `sessions/<STEM>.md` although the 2026-12-05 answer 2 made that optional. |
| `citation-miner`, `gap-driven-mining` | research | verbs exist; `gap_mining` has 0 rows | KEEP. |
| `adversarial-research` | research, evidence | live; drives the standing subjects | KEEP. |
| `citation-verifier`, `bibliography-compiler` | evidence, render | read `evidence_sources` | KEEP. |
| `connection-discovery`, `cross-population-conflict-mapper`, `supersession-audit` | synthesis | their tables hold 0 rows; no code reads the output | KEEP, unproven. Not needed before research; cull only if a first synthesis pass shows them wrong. |
| `evidence-auditor`, `content-gap-analyzer`, `jurisdiction-tracker`, `economics-researcher` | judgment, research | prior-version procedures partly repointed | defer. |
| `prose-style-checker`, `voice-style` | render | prose only | defer; harmless. |
| `integrity-protocol` | cross-stage | live for synthesis paths | KEEP. |
| `doctrine-recheck` | governance | drives a check that cannot fail | question 7. |
| **`session-consolidator`** | none | `run-pipeline` says it "is a prior-version procedure and is not run"; its own description says "ALWAYS use this skill at session end" | **Two live skills contradict each other.** Question 6. |

Commands (`/orient`, `/session-open`, `/adversarial`, `/batch-done`) and agents (`antagonist`, `db-census`, `repo-sweep`) each serve a stage boundary and name verbs that exist. Hooks: `record-command.py` routes by `scratchpad/CURRENT` and no longer guesses (verified by reading lines 125 to 160); `ensure-deps.sh`; SessionStart injects the contract (`research_contract_sync` PASS, 78 lines); Stop runs the corpus gate (see R12 above); SubagentStop preserves transcripts.

**Research contract R1 to R17:** every rule has an enforcer id in `research_batch_dod.py`. Three enforce a proxy and say so in their own PASS line: R8 (cannot test that the prior preceded the search), R13 (presence of a match row, not its grade), R4 (counts population linkages; no search carries a lens). R12 is the keyword test above.

### 6.4 `db.py` verbs (100: `python3 scripts/db.py --help`)

Stage of each verb is in the matrix. By a regex over `skills/`, `.claude/`, `governance/` and CLAUDE.md [approximate: common words such as `gaps` over-match]:

- **Named by no skill, command, agent or governance file (28):** `add-economics-entry`, `add-case-study`, `update-code-lead`, `amend-gap`, `reattribute-candidate`, `amend-population-match`, `amend-term`, `add-quantity-kind`, `propose-identity-need-icf`, `review-identity-need-icf`, `lens-crosswalk`, `retire-parameter`, `revoke-declination`, `annotate-parameter`, `mint-term-from-catalogue`, `name-jurisdiction`, `remove-lang-jur-pair`, `add-identity`, `amend-identity`, `register-root`, `retire-population-icf-link`, `resolve-follow-up`, `add-icf-code`, `set-icf-title`, `icf-glossary`, `add-population-icf-link`, `resolve-determination-gate`, `delete-connection`.
- Each has a test except `add-case-study` and (by this regex) four others. They are correction and base-maintenance verbs; `db.py <verb> --help` is their documented home, and `run-pipeline` says so. This is acceptable. **R12 names `case_studies` and `economics_entries` as homes while `run-pipeline` names neither writer**: add the two verb names to `run-pipeline` §3 (one line).
- **Verbs the record needs and lacks:** section 0, item 3; plan T1.

### 6.5 Documents

`decisions/` (89 files), `attestations/` (154), `sessions/` (328), `audits/`, `_archived/` (831), `versions/` are frozen records hidden by `.ignore`. They cost nothing per turn and are the provenance of past rulings. Leave them.
`governance/` (45 files) mixes doctrine with dated memos and tool data (prior finding F16). Moving them is tidy only; defer.
`workplan/pipeline-state-graph/` (39 files) is an unregistered instrument whose own `--check` fails on deleted sources (prior report, section B). Only `walkability.py` and the two test files are still called. Cull candidate; tidy only.

---

## 7. Verification log of prior findings

Sources: `UNIFIED-PLAN.md` F1 to F19, `RESOLUTION-REPORT.md`, `EXEC-REPORT.md`, `workplan/2026-12-02-governance-audit/AUDIT.md`. Commits: `git log --oneline 313169f..HEAD`.

| Prior finding | Status | Evidence |
|---|---|---|
| F1 `CURRENT` tracked, command log misfiled | **DONE** `7bcec752` | `git ls-files scratchpad/CURRENT` prints nothing; `.gitignore:62`; the guess is deleted from `record-command.py`. |
| F2 false text in the injected contract (R2, R10, footer) | **DONE** `9fa011a4`, `f2414001` | `research_contract_sync` PASS. R4's wording was kept; see 6.3. |
| F3 ghost and unloadable skills | **DONE** `9dca04f0`, `6a979dc7`, `6291980d`, `9dae3826` | `python3 scripts/sync_claude_skills.py --check`: IN SYNC, skipped 0. |
| F4 figures not verified against readings | **CONFIRMED, open** | `verified_scan_integrity`: 144 pairs across 237 figures (prior: 145 over 213). Research work. |
| F5 session pointers stopped; blocking gate vacuous | **DONE** `c26167d9`, `25e4be79` | The gate prints EXAMINED 7. Note: it orders by `ref_id`, and a batch that admits no source is covered only by the ratchet. Acceptable. |
| F6 `doctrine_recheck` blocking and cannot fail | **CONFIRMED, open** | section 6.1. `context_map_fresh`: DONE, deleted `6725fcf6`. `retired_vocabulary` red: confirmed, 310. |
| F7 deny list denies nothing; stop-hook patch | **CONFIRMED (deny), DONE here (patch)** | `.claude/settings.json` denies `mcp__Claude_Code_Remote__…`; the tools in this harness are `mcp__claude-code-remote__…`. `grep -c stophook.ignorePath ~/.claude/stop-hook-git-check.sh` gives 3. |
| F8 stale "what to do now" pointers | **DONE** `f2414001`, `ab8fd54f` | CLAUDE.md §9 row; generator at `scripts/generate/build_batches.py`. |
| F9 rule 10 mix | **CONFIRMED, waiver asked** | `research_tooling_separation` FAIL, EXAMINED 320; the PR body asks the owner to accept at merge. |
| F10 context map | **DONE** `6725fcf6` | |
| F11 hand-typed figures | **PARTLY DONE** `b003fb44`, `ab8fd54f` | `min_items` thresholds untouched; they are floors, and harmless. |
| F12 CLAUDE.md sentences | **PARTLY DONE** | Still open: rule 2 names `references/connection-reasoning/`, which no longer exists (`ls references/connection-reasoning`); §7's hidden list omits `references/audits/` (it is in `.ignore`). |
| F13 dependency instructions | **DONE** `6725fcf6` | `ci.yml` still installs from `requirements.txt` on GitHub's runners, by design. |
| F14 scratchpad README | **DONE** `f2414001` | |
| F15 dead code | **DONE** `9623af9e` | `validate_schema_cross_check` still red (6.2). |
| F16 non-doctrine files in `governance/`; owner-browser gloss | **CONFIRMED, open** | `test_scan_contract` red on three glosses. Tidy; question 9. |
| F17 doctrine against the 2026-11-14 rulings (T-120) | **OPEN, owner** | not verified here. |
| F18 prior-version material that looks current | **DONE** `d0e72717`, `38aa09c5`, `ff281b09`, `0ed14945`, `7b175935`, `b8391c33` | |
| F19 CODEOWNERS | **DONE** `f2414001` | whether review is enforced on GitHub: [UNVERIFIED]. |
| Resolution A: REF-01043 fragment catalogue reading | **CONFIRMED** `3a930b19` | `select status,count(*) from v_scan_ledger where ref_id='REF-01043' group by 1`: EXTRACTED 1, READ-PARTIAL 10. |
| Resolution F1: 12 deleted files named in `decisions.decision_artifacts` | **SUPERSEDED** by the owner's 2026-12-06 answer 7 (records, not callers). | |
| Resolution F2: state graph `--check` 43 failures | not re-run; unregistered. | [UNVERIFIED] |
| Exec E1, E2, E3 (two `legal-regulatory.md` lines; the quarterly review section) | **DONE** `8b4f526e` | commit subject. |
| Snapshot tag at `313169f` | **NOT PUSHED** | `git ls-remote --tags origin` lists `2026-12-04` (at `fa2ab70e`) and `phase-a-complete-20260419` only. `313169f` is an ancestor of `origin/main` (`git merge-base --is-ancestor 313169f origin/main`), so every `git show 313169f:<path>` pointer resolves without a tag. |
| "the 11 known advisory reds" | **CONFIRMED** | the same 11 in `gate.txt`. |
| `.ignore` lines 78 and 79 un-ignore deleted files | **CONFIRMED** | `!sessions/LATEST`, `!sessions/LATEST-RESEARCH`. Harmless; owner-gated file. |

New here, not in any prior report:

1. No live determination exists, and the engine is blocked on three owner questions (section 0, item 2).
2. REF-00993, a Co-1 source, has no retrieval manifest line.
3. Eleven figures hold English in `claimed_value` (section 3.4).
4. `assess_cell.py` is a live writer of a dual home (convergence JSON and junction).
5. `session-consolidator` and `run-pipeline` contradict each other.
6. The Stop hook reports NON-COMPLIANT at every stop on a keyword test.
7. `decisions` has no writer and stopped on 2026-09-11.
8. `run-pipeline` documents a `--stamp` shape the engine refuses.

---

## 8. Owner decisions (closed questions; recommended answer first)

| # | Question | Recommendation | Why it matters |
|---|---|---|---|
| 1 | OD-92: when several sources state the shown value and their markers differ, which marker does the value carry? (a) the strongest among verified, non-grey sources; (b) the weakest; (c) leave open. | **(a)** | Blocks every determination on parameter 3 × MOB. |
| 2 | OD-99: a source that was retrieved but is stored UNVERIFIED states the shown value. Does the value carry ⚠ or the tier's circle? And is "could not be retrieved" read as "no logged retrieval, or method `corroborated-not-retrieved`"? | **⚠; yes** | Same block. |
| 3 | OD-100: may a source that could not be retrieved, and has no route, govern a value (marked ⚠)? | **No: shown and listed, does not govern** | Same block (REF-00997). |
| 4 | GAP-388: may `add-extraction` accept a figure with no lens now, with judgment adding the groups later, before the domain-to-group mapping is written? | **Yes** | Your 2026-11-28 statement, not yet in code. The mapping itself is doctrine and can follow. |
| 5 | Is a source row marked CORRECTED (its fields rewritten from a retrieved payload) accepted without a separate owner review? | **Yes** | 34 rows keep `metadata_integrity_audit` red with no way to clear it. |
| 6 | Retire `skills/session-consolidator_SKILL.md` outright? (On 2026-12-06 you chose to strip its stale steps and keep the rest; `run-pipeline` says it is not run.) | **Yes, retire** | Two live skills disagree about the end of a session. |
| 7 | Delete the `doctrine_recheck` check, its skill and `governance/doctrine-recheck.md` (OD-107), rather than only demote the check? | **Demote now; delete: yes** | It cannot fail, and only one of its passes still runs. |
| 8 | Adopt the short list in `FABLE-PLAN.md` as the order of work, and treat `REMEDIATION-PLAN.md`'s 63 open tasks as a backlog opened only when a research batch meets the gap? (This supersedes your 2026-12-05 answer 3 as to order.) | **Yes** | The frame: as little machinery as possible. |
| 9 | Is the owner browser (`scripts/generate/owner_browser_build.py`, `governance/owner-browser.yaml`) still used? If yes, supply glosses for `base_jurisdictions`, `base_quantity_kinds`, `base_units`; if no, it and its test assertions are deleted. | **Say which** | Keeps `test_scan_contract` red. |
| 10 | Accept the rule 10 waiver and merge PR #258 as it stands? | **Yes** | Splitting would rewrite committed, immutable data migrations. |
| 11 | Reading 6 of the 2026-12-04 pilot entry: does choosing one reading to show in a jurisdiction's table cell count as computing? | **Defer until a renderer is built** | Not needed for research. |

Owner actions no agent can take:

- Add to `permissions.deny` in `.claude/settings.json`: `mcp__claude-code-remote__subscribe_pr_activity`, `mcp__claude-code-remote__send_later`, `mcp__claude-code-remote__create_trigger`.
- Approve `scripts/fix_stop_hook_loop.sh` for containers where SessionStart cannot apply it (it is applied in this one).
- Optionally push a tag at `313169f`; not needed, since it is an ancestor of `origin/main`.

---

## 9. What this audit did not verify

- The state of PR #258 on GitHub and whether CODEOWNERS review is enforced. [UNVERIFIED]
- The truth of any stored figure against its source. I tested pointers and presence, not content.
- The composition of `validate_evidence_state`'s 13 subjects. [UNVERIFIED]
- Notes A to E of the governance audit line by line; I verified its headline V1 and the items the unified plan carried forward.
- `run_checks.py --all` was not run, as instructed. The blocking checks were each run once more to capture EXAMINED lines.
- The verb-to-caller map is a regex and over-matches common words.
