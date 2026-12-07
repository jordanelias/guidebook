# merge-F3: keys, columns, tables and enum values

Family F3 of the merge in `GLOSSARY-SPEC.md`. Session `session_2026-12-07-glossary-conflicting-terms-sweep`, 2026-12-07.
Distinct F3 tokens in Part 1 (re-run, do not trust a figure): `awk '/^## Part 1/{p=1} /^## Part 2/{p=0} p&&/^### /' merge-F3.md | wc -l`
Glossary entries in Part 2: `awk '/^## Part 2/{p=1} /^## Owner decisions needed/{p=0} p&&/^### /' merge-F3.md | wc -l`

Authority applied: the eleven "Owner statement 2026-12-07" entries at the end of `references/project-standards.md` (the tenth names the determination's key a **parameter-by-lens** and makes "cell" for that unit stale; the eleventh asks that a relationship be named by its two parts hyphenated, which every recommendation below follows); later owner rulings over earlier; the live schema (`data/guidebook.db`, read only, `PRAGMA user_version` at the time of reading: re-derive); `CLAUDE.md`.

How a vocabulary is cited: "CHECK in `sqlite_master` DDL of `<table>`" means the CHECK clause in that table's stored `sql`; read it with `python3 -c "import sqlite3,sys;sys.path.insert(0,'scripts');import dbcore;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);print(sorted(dbcore.check_values(c,'<table>','<column>')))"` (`scripts/dbcore.py` `def check_values`). Values are not listed here (rule 5, rule 7a). The tables holding a column name: `python3 -c "import sqlite3;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);print([t for (t,) in c.execute(\"select name from sqlite_master where type='table'\") if '<column>' in [r[1] for r in c.execute(f'pragma table_info(\"{t}\")')]])"`.

Re-verification: a `(v)` after a `file:line` means I re-read that line with `sed -n`/`git grep -n -F` in this merge. Slice ids: s1 s2a s2b s3a s3b s3c s4a s4b s5; `seed` = `seed-db-mechanical.md`. PS = `references/project-standards.md`.

---

## Part 1. REGISTER

### status
- type: key-collision (+ retired-live, + uncontrolled document Status lines)
- senses:
  - column, per-table vocabulary | seed §1 "`status` — 14 tables" | `sqlite_master` (tables: run the column command above with `status`) | seed | live
  - decisions and conflicts share one CHECK | "conflicts.status and decisions.status both read ACTIVE…UNRESOLVED" | DB | s1 | live
  - gaps.status has a pattern CHECK, not a list | `CHECK(status LIKE 'OPEN%' OR status LIKE 'CLOSED%')` | `sqlite_master` DDL of `gaps` (v) | merge | live. s1 says "gaps.status has no CHECK" (s1:483 block): wrong, there is a pattern CHECK; the seed shows `vocab=-` because the harvest reads only `IN` lists.
  - economics_entries.status, case_studies.status: no CHECK, default only | DDL (v) | merge | live
  - skill-taught gap closures the DB never holds | "status field is CLOSED / CLOSED-RESOLVED / CLOSED-DELETED / CLOSED-NOTED." | .claude/skills/session-consolidator/SKILL.md:41 (v) | s1 | retired-live
  - more gap closures | "Sync-only closures (CLOSED-SYNC)" | skills/adversarial-research_SKILL.md:25 (v) | s1 | retired-live
  - PI closure and verification values | `CLOSED-DELETED` | governance/project-instructions-v10_14.md:146 (v), :100 (v) | s2b | retired (verification_status CHECK no longer admits it)
  - bare CLOSED in the contract | "before status CLOSED." | governance/pipeline-contract.yaml:112 (v) | s2b | live (matches the pattern CHECK)
  - retired decision/conflict words | "WITHDRAWN->RETIRED, PROVISIONAL->PROPOSED," | governance/retired-vocabulary.yaml:823 (v) | s2b | retired
  - same words live in other vocabularies | "Each word ... is load-bearing elsewhere" | governance/retired-vocabulary.yaml:835 (v) | s2b | self-flag
  - SUPERSEDED restored | "the status value itself was restored" | governance/retired-vocabulary.yaml:851 (v) | s2b | live (D-0163, migration 060)
  - case split for "retired" | "`base_parameters.status = 'retired'`, `source_locators.status = 'RETIRED'`" | PS:3545 (v) | s3b | live; base_taxonomy_identity takes `deprecated` (PS:5753 (v), inside a long paragraph) | live
  - historical spec lifecycle | "status TEXT CHECK (status IN ('draft','provisional','active','superseded'))" | architecture/schema-spec.md:222 (v) | s4a | historical
  - document Status lines (no vocabulary) | "**Status:** SUPERSEDED (population code set)" | governance/population-taxonomy.md:2 (v) vs "CANONICAL" at :171 | s2a | live, uncontrolled
  - DR Status lines | "RATIFIED ON CONTACT" / "OPERATIVE" / "ADOPTED, REVIEW PENDING" | decisions/DR-2026-08-27-*.md:3 etc. | s4b | live, uncontrolled
  - older register status set | "status ∈ {ACTIVE, SUPERSEDED, RETIRED}" | DR-2026-07-24-lang-jur-map-roles.md:10-11 | s4b | superseded (D-0161/D-0163)
  - a coded value generally ("state") | "A **state** is a coded value: `pending`, `deferred`, `no-full-text`." | governance/pipeline-operations.md:102 (v) | s2b | live (prose)
  - source_locators docstring lists fewer values than the CHECK | "declares CHECK(status IN ('REFERENCE-ONLY','PROMOTED','RETIRED'))" | scripts/dbcore.py:1360 (v) | s5 | stale (migration 082 added a value)
- governing: each table's own CHECK (schema, authority 3); where none exists (economics_entries, case_studies) the column is uncontrolled. Document Status lines have no governing vocabulary.
- stale carriers: .claude/skills/session-consolidator/SKILL.md:41; skills/adversarial-research_SKILL.md:25; governance/project-instructions-v10_14.md:100,146; scripts/dbcore.py:1360; architecture/schema-spec.md:222; governance/population-taxonomy.md:2 vs :171.

### state (column)
- type: key-collision
- senses:
  - parameter-by-lens state | `specifications.state` CHECK | `sqlite_master` DDL of `specifications` (v) | s1, s2a, s2b, s4a, s5 | live. "Cell states" in CLAUDE.md:371 (v) is now stale wording (tenth entry).
  - identity-need-ICF review state | `identity_need_icf.state`, same CHECK values, but "A session proposes a triple as `pending` (judged to apply)" | migration 165 header l.19 | s5 | live; DDL ties `pending` to `reviewed_at IS NULL` (v)
  - a gloss must not state a state | governance/owner-browser.yaml:15 | s2b | live (ordinary)
  - render "State:" as coverage | "**State:** "covered" means read, extracted and verified" | .claude/skills/run-pipeline/SKILL.md:437 (v) | s1 | live
  - collaborator, launch, rubric states | governance/co1-operational.md:74; governance/time-model.md:137; governance/doctrine-recheck.md:59 | s2a | low
- governing: schema per table; the four values' evidential meaning on `specifications` is F2's (`pending-as-state`, `stated`, `provisional`); the unit is a parameter-by-lens (tenth entry).
- stale carriers: CLAUDE.md:371 ("Cell states"); governance/owner-browser.yaml:89 ("for one parameter and one lens ... its state" is fine; it predates the name).

### kind
- type: key-collision
- senses:
  - registry path class | "kinds:\n  schema:" | governance/check-registry.yaml:2-3 (v) | s2b | live
  - check-level kinds outside that list | "kinds: ['governance', 'docs']" | governance/check-registry.yaml:508 (v) | s2b | live
  - no_floor reason class | "THE ONE HOME OF THE no_floor VOCABULARY." | governance/check-registry.yaml:45 (v) | s2b | live
  - contract criterion class | "kind: integrity" | governance/pipeline-contract.yaml:27 (v) | s2b | live
  - columns `base_jurisdictions.kind`, `term_relations.kind` | seed §1 | `sqlite_master` | seed, s2b | live
  - other `*_kind` columns (resolution_kind, translator_kind, to_kind, v_deferred_acts kind) | s5 "Examined" | s5 | live, context-bound
- governing: the registry's `kinds:` for check selection; each column's CHECK for the columns.
- stale carriers: none proven; governance/check-registry.yaml:508 declares a kind outside its own `kinds:` list (s2b).

### role
- type: key-collision
- senses:
  - reader role (owner) | "Advocate is a reader role" | PS:9487 (v) | s3c | live; stored in no `role` column
  - language role `lang_jur_map.role`; convergence role; specification link roles; author role | seed §1 | `sqlite_master` | seed, s3c | live; `evidence_source_authors.role` has a default and no CHECK (v)
  - `figure_role`, `input_role` | `sqlite_master` DDL of `source_value_extractions`, `extraction_relations` (v) | s3c, s5 | live
  - historical population applicability role | "role TEXT NOT NULL CHECK (role IN ('primary','secondary','all'))" | architecture/d0139-amendment-1.md:205 (v) | s4a | historical
  - specialist profession, endpoint role, parser pipeline role, ARIA role | architecture/d0139-amendment-2.md:141; schema-spec.md:273; schema-reconciliation.md:263; page-templates.md:50 | s4a | historical/ordinary
  - transcript agent role | s5 "Examined" | s5 | live
- governing: per-column CHECK; the owner's "reader role" (first entry reading 4, ledger 2026-12-04) is F1's `lens` entry.
- stale carriers: architecture/d0139-amendment-1.md:205 (historical design).

### outcome
- type: key-collision + homonym
- senses:
  - column per table (`gap_mining`, `supersession_check`, `term_adjudications` with CHECKs; `decisions.outcome` free text, NOT NULL, no CHECK (v)) | seed §1 | s4b, seed | live
  - outcome measure in a research key | "parameter × population × outcome" | DR-2026-05-24-best-practice-supersession-protocol.md:33 | s4b | live
  - DR section heading | "## Outcome" | DR-2026-08-27-*.md:15 | s4b | live
- governing: per-column CHECK; the research-key sense is ordinary English.
- stale carriers: none.

### verdict
- type: key-collision
- senses:
  - adversarial finding | `adversarial_findings.verdict` CHECK | .claude/agents/antagonist.md:93-100 | s1, seed | live
  - determination gate | `determination_gates.verdict` CHECK | .claude/skills/run-pipeline/SKILL.md:408 | s1, seed | live
  - attestation file | `"verdict": { "enum": [...] }` | schemas/attestation.schema.json:52 (v) | s1 | live
  - untyped pair judgment in words | .claude/skills/connection-discovery/SKILL.md:51-52 | s1 | live
  - translation review verb | s5 "Examined" | s5 | live
  - tier verdict (thought document) | ON:89 | s3c | superseded (OD-70)
  - a design claim | "a passage saying a design must or should is still a verdict" | PS:7218 | s3c | live (owner 2026-11-14)
  - meta-script output tokens vs run_checks NOTHING-IN-SCOPE | architecture/meta-scripts-spec.md:167 | s4a | live (spec)
- governing: per object (column CHECK, JSON schema enum).
- stale carriers: none.

### category (column)
- type: key-collision. **F1 writes `category`** (the owner's sense, first and second entries); this block is the column evidence for F1's Not line.
- senses:
  - `base_taxonomy_identity.category`, `decisions.category`, `gaps.category` (CHECKs), `rooms.category` (no CHECK) | seed §1; DDL (v) | seed, s3a, s3b, s3c, s4a, s4b | live
  - retired item-code letter | "`items.category` holds bare letters" | PS (s3a :2083) ; architecture/schema-reconciliation.md:50 | s3a, s4a, s4b | retired (table dropped)
  - historical gap category list, physical-item category | architecture/schema-spec.md:490-491, :656 | s4a | historical
  - the owner's category is in no `category` column | "the category is the item term's `terms.domain` value; no table or column holds a category of an item" | PS first 2026-12-07 entry reading 2 [ASSUMPTION] | merge | open assumption
- governing: per-column CHECK; owner's word: F1.
- stale carriers: architecture/schema-spec.md:490-491 (historical).

### confidence (column)
- type: key-collision. **F2 writes `confidence`** (evidential strength); this block is the column sense.
- senses:
  - `access_need_icf.confidence` (ratification of a mapping) | migration 074 header l.49-50 | s5 | live
  - `connections.confidence` | ".claude/skills/connection-discovery/SKILL.md:88" (v) | s1 | live
  - `economics_entries.confidence` HAS a CHECK | `CHECK (confidence IS NULL OR confidence IN (...))` | DDL (v) | merge | live. The seed reports `vocab=-` for it: the harvest missed this CHECK.
  - FDR skill free-text confidence admitting a value one column refuses | ".claude/skills/functional-deficit-researcher/SKILL.md:164" (v) | s1 | live, uncontrolled
  - `mapping_confidence IS NOT access_need_icf.confidence` | migration 074 header l.49 | s5 | self-flag; retired with medical maps (138)
  - confidence_interval on a gap closure | skills/adversarial-research_SKILL.md:73; governance/pipeline-contract.yaml:112 (v) | s1 | live
- governing: per-column CHECK.
- stale carriers: .claude/skills/functional-deficit-researcher/SKILL.md:164 (writes a vocabulary no column holds).

### code (column)
- type: key-collision. **F1 writes `code`** (owner's item-code scheme) and F2 `code as a tier`.
- senses:
  - `access_duration.code`, `access_stakes.code`, `life_stage_modifiers.code` | seed §1 | seed | live
  - stakes values shared with `access_needs.typical_stakes` | seed §2 | seed | live
  - `*_code` key columns (`identity_code`, `icf_code`, `needs_code`, `jurisdiction_code`, `parent_code`) | DDL | seed, s3a | live
  - lens code | "**A cell** is a parameter × the lens codes given" | .claude/skills/run-pipeline/SKILL.md:382 | s1 | live (and "cell" is now stale: tenth entry)
- governing: schema per table.
- stale carriers: .claude/skills/run-pipeline/SKILL.md:382 (says "cell" for the parameter-by-lens).

### pending (enum value)
- type: key-collision. **F2 writes `pending` as a parameter-by-lens state.**
- senses:
  - parameter-by-lens state | `specifications.state` | schemas/enums.py:143 (v) | s1, s2a, s3c | live (F2)
  - identity-need-ICF triple awaiting the owner | migration 165 header l.19 | s5 | live
  - supersession_check terminal outcome | "that source's supersession check is marked `pending`" | .claude/skills/supersession-audit/SKILL.md:33 (v) | s1 | live
  - citation_mining_status, data_capture_status default | `sqlite_master` DDL of `evidence_sources` (v) | seed | live
  - connections.status PENDING | .claude/skills/connection-discovery/SKILL.md:66 | s1, s4a | live
  - convergence `pending_assessment` | governance/evidence-methodology.md:248 | s2a, s3a, s3c | live
  - search-log disposition | "`PENDING` — if sources were found but BPC Key sources table has not yet been updated" | .claude/skills/multilingual-research/SKILL.md:330 (v) | s1 | retired-live
  - ratification status text, check not yet run, `[UNVERIFIED-PENDING]` | PS (s3a :582), PS:8633, governance/evidence-methodology.md:206 | s2a, s3a, s3c | live (prose)
  - stored pending rows no longer written | "No determination row is stored for a cell without a figure." | PS:5509 | s3b | live (OD-08); CHECK still admits it
- governing: per column. Parameter-by-lens sense: F2.
- stale carriers: .claude/skills/multilingual-research/SKILL.md:330.

### deferred
- type: key-collision
- senses:
  - deliberately not searched | "deferred_reason means DELIBERATELY NOT SEARCHED." | governance/research-contract.yaml:155 (v) (R6) | s1, s3b, s4b | live
  - jurisdiction marked deliberately not searched | PS:4346 | s3b | live
  - citation mining not run / data capture not run | `evidence_sources.citation_mining_status`, `data_capture_status` | DDL (v); PS:3746 | s3b, seed | live
  - reading owed and deliberately not done | "Record that a source's reading is owed and deliberately not done yet (reading_deferrals)." | scripts/db.py:2472 (v) | s5 | live
  - adjudication answer | `term_adjudications.outcome` CHECK | .claude/skills/run-pipeline/SKILL.md:299 | s1, seed | live
  - decision/conflict status "deliberately not addressed this pass" | DR-2026-08-14-status-vocabulary-ratification.md:40; .claude/skills/cross-population-conflict-mapper/SKILL.md:96 (v) | s1, s4b | live (D-0161)
  - gap_mining blocked by connector | .claude/skills/gap-driven-mining/SKILL.md:222 (v) | s1 | live in skill; not in `gap_mining.outcome` CHECK per seed (re-derive)
  - connection status DEFERRED | ".claude/skills/session-consolidator/SKILL.md:60" (v) | s1 | retired-live: `connections.status` CHECK holds `CONSUMED-DEFERRED`, not `DEFERRED` (seed)
  - search-log disposition | .claude/skills/multilingual-research/SKILL.md:331 (v) | s1 | retired-live
  - retired-vocabulary `deferred:` section; `DEFERRED BY THE OWNER`; DEFERRED-V2-AUTOMATED | DR-2026-08-14…:180; PS:5905; DR-2026-05-19 | s3b, s4b | live in record
- governing: per column CHECK; for `deferred_reason`, R6.
- stale carriers: .claude/skills/session-consolidator/SKILL.md:60; .claude/skills/multilingual-research/SKILL.md:331; .claude/skills/gap-driven-mining/SKILL.md:222 [UNVERIFIED: whether `gap_mining.outcome` admits it; the seed shows one value].

### reviewed
- type: key-collision
- senses:
  - `source_value_extractions.extraction_status` value | seed §2 | seed | live
  - `translations.status` value | seed §2; `db.py translations --show` (CLAUDE.md §0 item 2) | seed | live
  - `identity_need_icf.reviewed_at` (owner review of a triple) | DDL (v) | merge | live
  - historical review_status | architecture/schema-spec.md:326-327 | s4a | historical
- governing: per column.
- stale carriers: none.

### superseded
- type: homonym (the two live source senses are opposite claims)
- senses:
  - same work entered twice | "Mark an admitted source SUPERSEDED BY another (a mirror, a DOI-less" | scripts/db.py:2166 (v); `evidence_sources.superseded_by_ref_id` | s5 | live
  - better, newer evidence | "Record a per-anchor-source supersession outcome" | scripts/db.py:3562 (v); `supersession_check.outcome` | s5, s4b | live
  - processing block value | `evidence_sources.processing_blocked_reason` CHECK ("superseded by another source") | DDL (v) | s5 | live
  - record lifecycle status | decisions, conflicts, research_code_leads CHECKs; restored by migration 060 | s4b, s5, s2b | live (D-0163)
  - successor pointers `superseded_by_*` | DDL of specifications, translations, base_taxonomy_identity | s5 | live
  - SUPERSEDES / SUPERSEDED IN PART ledger conventions | DR-2026-05-24…:14 | s4b | live
  - lead status SUPERSEDED-TWIN | DR-2026-08-19…:479 | s4b | live if built (not in live CHECK, seed)
  - stale error text | "revisiting a determined cell needs a supersede design first." | scripts/assess/assess_cell.py:2646 (v) | s5 | stale (migration 083 built `superseded_by_specification_id`)
  - briefly retired | DR-2026-08-14…:94 | s4b | superseded by D-0163
- governing: per column; record-lifecycle sense D-0163.
- stale carriers: scripts/assess/assess_cell.py:2646.

### scope
- type: key-collision
- senses:
  - study-design control, a tier input | `evidence_sources.scope` CHECK | DDL (v); schemas/tier_derivation.py:10-11; PS (s3a :3081) | s1, s2b, s3a, s3c, s4a, s5 | live
  - reading extent | `source_scans.text_scope` | s1, s2b, s5 | live
  - research scope (language by jurisdiction) | `lang_jur_map.scope_status`, view `v_research_scope` | .claude/skills/run-pipeline/SKILL.md:50 | s1, s3c, s5 | live (OD-04, OD-112)
  - search target | `search_executions.target_scope` | s1 | live
  - "source in scope" = not superseded | `v_scan_ledger` | s5 | live
  - topical relevance | `processing_blocked_reason` 'out-of-scope'; search_candidates | DDL (v) | s5 | live
  - ALL as "scope marker" | governance/owner-browser.yaml:150 | s1, s2b | live (F2 owns ALL)
  - what a check examines (changeset-scoped) | governance/check-registry.yaml:80-81 | s2b | live
  - tier band a rule obliges | governance/research-contract.yaml:85-86 | s2b | live
  - a standard's scope clause; source's claimed scope; scope_note; guidebook subject scope; "scope of a determination" (design scale) | scripts/db.py:11841; PS (s3a :600, :612); PS:8328; PS:9103-9104 | s3a, s3c, s5 | live
  - historical specialist scope | architecture/d0139-amendment-2.md:175 | s4a | historical
- governing: per column; "research scope" is `v_research_scope`.
- stale carriers: none; risk is unqualified prose "in scope" / "out of scope".

### catalogue
- type: homonym
- senses:
  - permitted external vocabulary file | "The catalogue value IS the file path (terms.catalogue's CHECK)" | scripts/db.py:9417 (v); "Mint a term from a PERMITTED catalogue" scripts/db.py:2578 (v) | s5 | live
  - the parameter list up to a version | "catalogue: every active parameter up to the computed" | scripts/db.py:2443 (v); `source_scans.mode` CHECK, `source_scans.catalogue_version` | s1, s5 | live
  - base stage's registries | .claude/skills/run-pipeline/SKILL.md:62 | s1 | live (prose)
  - misuse-vector catalogue | schemas/adversarial_use.py:6 | s1 | live
- governing: none picks; two schema-held senses. OWNER DECISION NEEDED (prose word only).
- stale carriers: n/a.

### coverage
- type: scope-drift. (`covered` is F2.)
- senses:
  - views `v_coverage_*` (branch, jurisdiction, language, lens, parameter_via_admission, priority) | seed §3 | seed | live
  - frozen grid table `search_coverage` | PS:4341 | s3b | retired; the table is now absent from the schema (v)
  - derived from logged searches | "The live mechanism is `search_executions.jurisdiction` plus `v_coverage_jurisdiction`" | PS:4344 | s3b | live
  - base register as the list research coverage derives from | PS:5090 | s3b | live (reading)
  - disability-lens coverage (delegation criterion) | PS:5386 | s3b | live
- governing: the `v_coverage_*` views (schema).
- stale carriers: any text naming `search_coverage` as live.

### jurisdiction code (and jurisdiction columns)
- type: key-collision
- senses:
  - `base_jurisdictions.jurisdiction_code` with a CHECK refusing GB-prefixed codes | "upper case; not GB-prefixed (UK is the project's code)" | scripts/db.py:2602 (v) | s5 | live; "UK, never GB" PS:3698 (v)
  - help example that types a refused code | "e.g. GB, DE, ISO." | scripts/db.py:1857 (v) | s5 | stale
  - ISO vs INT meta-codes | "`ISO` means an ISO-published standard; `INT` means a work spanning jurisdictions" | PS:3706-3707 (v) | s3b, s5 | live (owner 2026-09-18)
  - `MULTI` in economics, no FK | "-- ISO code or 'MULTI'" | DDL of `economics_entries` (v) | s5 | live, uncontrolled
  - 'es' as Spain and as a language | scripts/dbcore.py:1745 (v) | s5 | live
  - register label in `term_aliases.jurisdiction` | "`colloquial` ... which is not a jurisdiction at all" | PS:3719-3720 (v) "LEFT FOR A RULING" PS:3718 (v) | s3b | live, owed decision
  - historical ISO-3166 / free-label designs | architecture/d0139-amendment-1.md:147; schema-spec.md:552 | s4a | historical
  - jurisdiction set ("in scope") 46 / 24 / 17 / live | .claude/skills/multilingual-research/SKILL.md:37; schemas/enums.py:10; .claude/skills/jurisdiction-tracker/SKILL.md:30; governance/legal-regulatory.md:83 | s1, s2a | retired-live; governing: `v_research_scope` over `lang_jur_map.scope_status` (governance/jurisdiction-philosophy.md:13). Membership belongs to F4; the code is F3.
- governing: `base_jurisdictions` CHECK and FKs; owner rulings at PS:3698 and PS:3706.
- stale carriers: scripts/db.py:1857; `economics_entries.jurisdiction` comment; schemas/enums.py:10; governance/legal-regulatory.md:83; governance/audience-priority.md:86.

### language code case
- type: synonym-split
- senses: "ISO 639-1, uppercase (EN, FR)" scripts/db.py:3275 (v) | "observed_terms stores 'EN' and term_aliases stores 'en'" scripts/db.py:8787 (v) | s5 | live (migration 132_language_fold)
- governing: schema per column; no single case.
- stale carriers: none; risk is a case-sensitive join.

### backfill
- type: homonym
- senses:
  - search reconstructed after the fact | "1 = reconstructed after the fact, not logged as it happened" | scripts/db.py:3323 (v); `search_executions.backfill` CHECK | s5 | live
  - forbidden act | "KEEP EMPTIES ... Never delete or backfill them." | governance/research-contract.yaml:189 (v) (R8) | merge | live
  - a retrieval made now for an old source | scripts/research/retrieval_log.py:2396 (v) | s5 | live
  - targeted reading of an older source | `source_scans` DDL "(a back-fill reading)" | s5 | live
  - filling NULLs in a new column | migration 162 header l.28 | s5 | live
- governing: the column (schema) and R8.
- stale carriers: none; the risk is R8's prohibition read onto the sanctioned senses.

### current_session
- type: key-collision (self-flagged)
- senses:
  - the running session | "scratchpad/CURRENT moves at OPEN ... names the session running" | scripts/run_checks.py:87 (v); CLAUDE.md §7 | s5, s2b | live
  - continuity pointer, previous session | "def current_session(): ... Kept for callers that mean 'where did work stop'." | scripts/run_checks.py:197-198 (v), reading `DEFAULT_SESSION_POINTER = "LATEST"` :93 (v) | s5 | live
  - registry session_pointer LATEST-RESEARCH vs CURRENT | governance/check-registry.yaml:418, :938 (v) | s2b | live
- governing: CLAUDE.md §7 ("Anything needing 'the session running now' reads `CURRENT`"); "session" = a Claude chat session (seventh entry).
- stale carriers: scripts/run_checks.py:197 (function name).

### session column (created_by_session and kin)
- pointer: F1 writes `session`. Column evidence: `created_by_session` holds the bare stem (CLAUDE.md:461 (v)); historical "-- session filename" architecture/sqlite-data-layer.md:109 (v) (s4a) is stale; "The corpus spells that ONE role eight ways" migration 085 header l.7, `data_migrations.applied_by_session` exempt (s5); `attestation.schema.json` field "session" :6 (v).

### ref_id (and global_ref_id, local_ref_id, label)
- type: synonym-split + key-collision
- senses:
  - global source id, computed | "Never compute a ref_id by hand" CLAUDE.md §4; `dbcore.next_ref_id` (scripts/dbcore.py `def next_ref_id`) | s1, s2b, s3a | live
  - same value under another name | `citation_mining.global_ref_id` | governance/citation-mining-protocol-memo-2026-05-11.md:33 | s2b | live
  - per-slug label | "`--local-ref-id` is the **per-slug label**" | .claude/skills/citation-miner/SKILL.md:299 (v); `local_ref_id` on citation_mining, source_slug_links, supersession_check | s1, s2b, s5 | live
  - Co1-NN pattern the mint never produces | `^(REF-\d{5}|Co1-\d{2,3})$` | schemas/evidence_source.py:89 (v) | s1 | retired-live
  - slug-prefixed local id | schemas/evidence_source.py:62 | s1 | retired-live
  - positional endnote REF-ID | PS (s3a :145, :1622) | s3a | retired
  - term label, FDR scenario label, citation short-key | .claude/skills/run-pipeline/SKILL.md:75; functional-deficit-researcher/SKILL.md:187; citation-verifier/SKILL.md:93 | s1 | live/retired-live
- governing: `dbcore.next_ref_id(conn)` and CLAUDE.md §4.
- stale carriers: schemas/evidence_source.py:62, :89.

### icf_code
- type: key-collision (historic) + retired-live
- senses:
  - FK into `base_icf` on every table carrying it | DDL (v: column present on several tables; run the column command) | s3a, s3b | live (migration 081)
  - pre-081 AX-* values | PS:3431 | s3b | retired
  - stale help: no registry | "d-code registry to point at yet (080)" scripts/db.py:2787 (v) | s5 | stale
  - stale help: no hierarchy | "`base_icf` holds no hierarchy" scripts/db.py:11900 (v) | s5 | stale (migration 167)
  - help limits to b/d | "a real ICF b/d code" scripts/db.py:1685 (v) | s5 | narrower than `base_icf.component` CHECK
  - ruled names never built (`base_taxonomy_icf`, `access_need_icf_codes`) | PS (s3a :2092, :2362) | s3a | ruled, not live
- governing: `base_icf` (schema).
- stale carriers: scripts/db.py:1685, :2787, :11900.

### base_taxonomy_* names
- type: synonym-split. Live tables: `base_icf`, `access_needs`, `access_need_icf`, `base_taxonomy_identity` (DDL). Ruled names `base_taxonomy_icf/needs/medical`, `icf_demands`, `access_need_icf_codes` are absent (s3a :1105, :2092, :2362). Medical lens deleted 2026-11-16 (CLAUDE.md §6). Low risk; register only; `taxonomy` (s3a:428) → F4.

### tier_weights
- type: key-collision (self-flagged)
- sense: "`weighting_profile.tier_weights` holds audience foregrounding" PS:3198 (v) | s3a, s3b | live column; weights are band ordinals (PS:3327, owner 2026-09-13).
- governing: the column's content (schema); the name misleads.
- stale carriers: the column name itself (not editable here).

### claim_type
- type: key-collision
- senses: `reasoning_doc_citations.claim_type`, `source_value_extractions.claim_type` CHECKs (seed §1) | s4b, s3a | live; `spec_value_probes.claim_type` (DR-2026-05-10:46) | s4b | retired (table absent (v)). Not the ruled "category of judgment item" (PS, s3a :1914).
- governing: per column. Medium-low; register and a short entry.

### source_locators / locator
- type: homonym + synonym-split
- senses:
  - owner's locator = page and line | "a locator is the page number and, where needed, the line" | PS:5134 area (s3b) | live (owner 2026-11-06, fifth)
  - table of leads (clue store) | `source_locators`; PS:5855 | s3a, s3b | live
  - status vocabulary docstring stale | scripts/dbcore.py:1360 (v) | s5 | stale
- governing: owner 2026-11-06 (fifth) for the word; the table keeps its name (eleventh entry reading 3 [ASSUMPTION]: no column or table renamed by it).
- stale carriers: none to edit; a reader must not call a lead a locator.

### sources (base_sources / evidence_sources)
- type: homonym (self-flagged at ratification). `base_sources` "is where to look, evidence_sources is what we found" DR-2026-08-27-base-sources-is-a-target-registry.md:41 | s4b. `base_sources` is absent from the live schema (v): the target-registry sense has no live table. Low; register only. `source` as a word → F2.

### superseded-adjacent: tombstone
- type: homonym
- senses: superseded source "Refuse to file new work against a SUPERSEDED source (a tombstone)." scripts/db.py:13512 (v) | retired lead "RETIRED leads are tombstones" scripts/db.py:4824 (v) | empty kept table, migrations 062/063 headers | never-reissued identifier, migration 082 header l.44 (076_never_reuse_identifiers) | s5 | live, no authority
- governing: none. OWNER DECISION NEEDED.

### ledger
- type: homonym
- senses:
  - the owner-rulings file | "the ledger reads the small-payload carve-out as unratified" CLAUDE.md:357 (v); "ledger entry of that date" CLAUDE.md:388 (v); `gaps.resolution_kind` 'ledger' (migration 163 header l.8); scripts/db.py:5978 (v) | s3c, s5 | live
  - derived reading ledger `v_scan_ledger` | "The ledger decides which still holds" scripts/db.py:9725 (v) | s3c, s5 | live
  - append-to-notes verb | "any move is allowed and ledgered" scripts/db.py:1889 (v) | s5 | live
  - applied migrations | "its `data_migrations` ledger row" scripts/migrate_db.py:116 (v) | s5 | live
  - search record, tool-call ledger, rules ledger | s1:416, s3c:414 | s1, s3c | live
- governing: CLAUDE.md §5, §6 use "the ledger" for `references/project-standards.md`.
- stale carriers: none; others must be qualified.

### owed
- type: homonym
- senses: language-by-jurisdiction research scope "The ONE home of 'what is owed'" (`v_research_scope` DDL comment (v)) | source-by-parameter reading `v_reading_owed`, scripts/db.py:2472 (v) | translation "The cells owed an English translation" scripts/db.py:14676 (v) (and "cells" is a table-cell use, correct under the eighth entry) | s5 | live
- governing: each view (schema). The "ONE home" comment is contradicted by a second view.

### attestation
- type: key-collision
- senses: `term_aliases.attestation` CHECK (provenance of a form) | `evidence_sources.verification_method` 'co1-attestation' | the derivation hash called an attestation (scripts/assess/assess_cell.py:1009; migration 075 header l.19) | synthesis-path JSON `attestations/<slug>.json` (CLAUDE.md rule 2) | s3c, s5 | live
- governing: CLAUDE.md rule 2 for the file; schema for the columns.

### admit / admission
- type: homonym. Source admission (`search_admissions`, `v_source_admission`, R17) vs "Admit a jurisdiction code to base_jurisdictions" scripts/db.py:2599 (v) / "base-vocabulary admission" :9979 (v); `base_jurisdictions.admission_ref` points at an owner ruling | s5 | live. Medium.

### promote
- type: homonym, low. `source_locators` 'PROMOTED'; alias row promoted (db.py:9123); term into `base_parameters` (db.py:2297); `connections.promoted_to_rdc_id`; rule moved to schema (assess_cell.py:45) | s5. Register only.

### derived
- type: homonym
- senses: `figure_role` value (schema) | computed, not curated (CLAUDE.md rule 8) | `specifications.derivation_paths` (migration 080, evidence routes) | retrieval-log "derived figure" (retrieval_log.py:318) | s5 | live
- governing: rule 8 for the verb; schema for the columns.

### linked
- type: scope-drift, one sense, self-flagged: "\"linked\" means \"an extraction of this parameter\", NOT \"read for this answer\"" scripts/dbcore.py:1944 (v) | s5. Register only.

### crossing
- type: scope-drift
- senses: "never through a crossing map (D-0184)" scripts/assess/assess_cell.py:270 | judgment's output linking terms to lenses, CLAUDE.md §6 ("The crossing is JUDGMENT's output", owner 2026-08-27) | s5 | live
- governing: CLAUDE.md §6 for "the crossing"; D-0184 rejects a stored traversal map.

### match grades: EXACT, PARTIAL, PROXY, NOT-FOUND, PAYWALL
- type: key-collision
- senses: `evidence_population_match.match_grade` vs `reasoning_doc_citations.value_match`/`claim_match` share values (seed §2); "population-directness (EXACT/PARTIAL/PROXY/MISMATCH), value-directness (EXACT/..." governance/evidence-architecture.md:86 | s2a, s3c | live. PROXY grade vs `specifications.rests_on_proxy_inference` (s2a:419) and "whether every PROXY grade makes a value thin" governance/tier-system.md:80, open → F2. `grade` = showcased value's marker (PS:7320) vs match grade (PS:9051) | s3c.
- governing: per column CHECK.

### insufficient
- type: homonym (self-flagged)
- sense: `extraction_relations.relation` value: the source asserts the referent's value is not enough (DDL comment (v)); "In the 075 vocabulary `insufficient` is a RELATION, not a quality grade" PS:3230 (v) | s3b | live. Ordinary "weak finding" reading rejected.
- governing: schema.

### stated (column)
- pointer: F2 writes `stated`. Column evidence for its Not line: `extraction_relations.stated` CHECK, "HOW EXPLICITLY THE SOURCE ITSELF NAMES THE REFERENT" (DDL (v)); `identity_need_icf` 'stated' set only by the review verb (migration 165 header l.19-20); `v_scan_ledger` 'STATED-ABSENT' | s5, s3c.

### domain
- type: homonym
- senses: `terms.domain` topic area (owner's category: first 2026-12-07 entry reading 2 [ASSUMPTION]; OD-69) and concept kinds refused as parameters (`dbcore.NON_QUANTITY_DOMAINS`, scripts/db.py:7896 (v)), mixed in one column (PS:7746, s3c) | `conflicts.domain`, "the skill's domain label for the parameter" scripts/db.py:3517 (v) | `term_aliases.alias_type` value | historical conflict-domain keys architecture/page-templates.md:251 | s3c, s4a, s5 | live; `terms.domain` and `conflicts.domain` carry no CHECK (v).
- governing: schema per column; the meaning of `terms.domain` as category is held open (first entry [ASSUMPTION]; T-135 held per PS:7764 (v)).

### cross-stage / cross_stage
- type: key-collision (self-flagged)
- senses: stage-map marker "`cross-stage` is not a stage" governance/stage-map.yaml:28-29 (v) (OD-11) | contract block `cross_stage:` governance/pipeline-contract.yaml:340 (v), registry basis prefix | view joining two stages (CLAUDE.md §3) | CO-0007 thread (governance/migration-survival.md:274, superseded) | s2b
- governing: stage-map for the hyphenated value; contract for the underscored block; CLAUDE.md §3 for a cross-stage view.

### basis
- type: key-collision
- senses: registry `basis:` (`<stage>/<criterion>` or sentinels; selftest C7) | `extraction_lens_links.basis` CHECK (warrant of a lens link) | document header | s2b | live
- governing: registry and schema respectively.

### enforcer, subject, summary, version, re_entry, closure, target, exhausted, doctrine_sha, WRITABLE_TABLES, stage of observed_terms, connection, FDR/FDA, PCS
Low-risk or single-referent blocks, register only unless noted:
- `enforcer` (s2b:456): path at file level, rule id at rule level (governance/research-contract.yaml:66 (v), :157 (v)). low.
- `subject` (s4a:265): check subject vs `v_gap_subject` (exists (v)). low.
- `summary / evidence_summary` (s4a:387): historical designs; `decisions.summary` live; `evidence_summary` absent. low.
- `version` (s1:596): schema `user_version`, release tag, contract version, closure definition, `source_scans.catalogue_version`. low.
- `re_entry` (s2b:428): one carrier re-entering two stages, governance/pipeline-contract.yaml:177-182, :267-272. low.
- `closure` / `closure_reason` (s4b:535): slug closure, gap closure, verification closure; `closure_reason` absent from live schema (v). low.
- `target` (s2b:465): `search_executions.target_*` = what a search sought (governance/research-contract.yaml:136) vs "target population" (PI v10.14:41). low.
- `exhausted` (s3b:349): `search_candidates.disposition` value (PS:3990 (v), migration 096) vs bucket sense (superseded). low.
- `doctrine_sha` (s1:526, s4b:554): attestation schema field (schemas/attestation.schema.json:6 (v)) vs abolished `[DOCTRINE: sha]` token (OD-10). low; no live column.
- `WRITABLE_TABLES` (s5): "`dbcore.WRITABLE_TABLES` names it" scripts/db.py:7887 (v): retired constant cited as live; CLAUDE.md rule 8 (`dbcore.writable_tables(conn)`). low.
- `stage of observed_terms` (s5): corrected in place, migration 142 header l.37-38; governance/stage-map.yaml governs. low.
- `connection` (s4a:365): `connections` table vs historical entity vs DB connection; `connections.target` still says "item code or section ref" (architecture/sqlite-data-layer.md:161). low.
- `FDR` / `FDA` (s4a:396, s4b:467, s5): Functional Deficit Research (`references/fdr/`) vs Failure-Demand-Recovery (`schemas/fdr_specialist.py`); renamed per DR-2026-07-13 H6 (architecture/schema-spec.md:733-734, s4a); FDA = functional-deficit-auditor skill (scripts/db.py:10848, s5, expansion inferred). medium → entry, but it is an id/acronym: hand to F4 section (5) if F4 owns acronyms.
- `PCS` (s5): "'PCS' means two different conditions in two live documents" scripts/migrations/data_20260913060346_2026-09-13-derivation-handshake.sql:33-34 (v); post-concussion (:25 (v)) vs post-COVID (:26 (v)); both retired codes, crosswalked to COM (:81 (v)). High risk if a retired code is re-read; entry for F4 section (5).

### Pointers to other families (one line each)
- `lens` (incl. `adversarial_findings.lens` CHECK, s5, s2b, s4b): F1.
- `cell` (all senses; s5 lists seven; tenth entry: parameter-by-lens): F1.
- `base` (incl. `extraction_relations.input_role` 'base', alias base route, `@BASE@`): F1. Column evidence: `input_role` CHECK in DDL of `extraction_relations` (v).
- `population` (incl. `--population` arguments meaning identity_code, `target_population`, `derivation_paths` 'population_only'): F1.
- `session`: F1 (column note above).
- `anchor` (incl. `supersession_check.anchor_tier`), `floor` (incl. `code_floor_only`), `ALL`, `verified`/`UNVERIFIED-1`, `grey`, `source`, `root`, `provisional`, `convergence_assessment.status`, `tier "above"` (scripts/db.py:1697, :10840): F2.
- `gate` (incl. `determination_gates`), `level`, `check`, `mining`, every id space (`T-`, `D-`, `OD-`, `R-`, `C-`, `E-##`, `P1`), `jurisdiction set` membership, `taxonomy`, `matrix`, `grain`: F4.
- terms-layer alias homonyms (seed §4: one alias onto two terms; an alias equal to another term's canonical): Layer 3 data, not vocabulary; F1 `alias`.
- seed §3 name tokens (`source`, `base`, `term`, `coverage`, `links`, `search`, `evidence`, `access`, `extraction`, `icf`, `lens`, `identity`, `convergence`, `sources`, `determination`): table-name prefixes; each word's sense is its family's entry; `coverage` above; `links`, `search`, `access` one stable meaning each.
- seed §1 `check_method`, `merged_into` (TEXT FK on slugs, INTEGER FK on base_parameters), `parent_code` (self-FK per table), `pub_year` (INTEGER vs TEXT): per-table, low, register only.
- seed §2 `b/d/e/s` (`base_icf.component` vs `access_need_icf.icf_type`), `full-read` (`extraction_method` vs `source_scans.method`), stakes values: same referent under two column names, low.

---

## Part 2. GLOSSARY ENTRIES (section (4) unless marked; paste in this order)

### status
- **Means:** a column holding a row's lifecycle value. Its vocabulary is the CHECK of that table's `status` column, and differs by table, in case as well as in words.
- **Authority:** the CHECK in `sqlite_master` DDL of each table carrying `status`; `dbcore.check_values(conn, table, 'status')`. `gaps.status` is a pattern CHECK (`LIKE 'OPEN%'`/`'CLOSED%'`), which `check_values` cannot list. Decisions and conflicts share one vocabulary (D-0161, D-0163).
- **Not:** gap closure values no CHECK admits — .claude/skills/session-consolidator/SKILL.md:41, skills/adversarial-research_SKILL.md:25, governance/project-instructions-v10_14.md:100,146 — say what `gaps` holds; a retired decision word (WITHDRAWN, OPEN, PROVISIONAL as a status) — governance/retired-vocabulary.yaml:823 — say its successor; a three-value `source_locators` list — scripts/dbcore.py:1360 — read the CHECK; a document's or DR's **Status:** line — governance/, decisions/ — no vocabulary governs it, so say "in force" only with the ruling that makes it so; lower-case "retired" for every table — PS:3545 — `base_taxonomy_identity` says `deprecated`, `source_locators` upper case.
- **Status:** DERIVED

### state
- **Means:** a column holding a row's evidential or review state. On `specifications` it is the state of a parameter-by-lens; on `identity_need_icf` it is the owner's review state of an identity-need-ICF triple, using the same four words.
- **Authority:** the CHECKs in `sqlite_master` DDL of `specifications` and `identity_need_icf`; Owner statement 2026-12-07 (tenth) for "parameter-by-lens"; migration 165 header for the triple.
- **Not:** "cell state" — CLAUDE.md:371, governance/mission-and-epistemics.md — say "parameter-by-lens state"; `pending` on a triple read as "nothing states a value" — say "proposed, awaiting the owner's review"; "State:" meaning covered — .claude/skills/run-pipeline/SKILL.md:437 — say "covered" (F2); any coded status value — governance/pipeline-operations.md:102 — say "status value".
- **Status:** DERIVED

### kind
- **Means:** in the check registry, the path class that selects checks for a diff; in a table, a typed sort of row whose vocabulary is that column's CHECK.
- **Authority:** `kinds:` in governance/check-registry.yaml (the `no_floor` vocabulary is its own block in the same file); `kind:` in governance/pipeline-contract.yaml; CHECKs on `base_jurisdictions.kind`, `term_relations.kind` and the `*_kind` columns.
- **Not:** a registry kind used as a column value, or the reverse — say which file or table; a check-level kind absent from `kinds:` — governance/check-registry.yaml:508 — it selects nothing.
- **Status:** DERIVED

### role
- **Means:** a column naming the part a row plays in a link (a language's role for a jurisdiction, a source's role in a specification or a convergence, an author's role). Vocabulary: that column's CHECK; `evidence_source_authors.role` has none.
- **Authority:** CHECKs in `sqlite_master` DDL of `lang_jur_map`, `specification_source_links`, `specification_extraction_links`, `convergence_sources`; `figure_role`, `input_role` are separate columns.
- **Not:** the reader role (designer, disabled reader, advocate, therapist, policymaker) — Owner statement 2026-12-07 reading 4; PS:9487 — that is a lens (see `lens`), stored in no `role` column; population applicability — architecture/d0139-amendment-1.md:205 — retired design.
- **Status:** DERIVED

### outcome
- **Means:** a column holding the result of one act (a supersession check, a gap-mining pass, a term adjudication, a decision).
- **Authority:** CHECKs on `supersession_check.outcome`, `gap_mining.outcome`, `term_adjudications.outcome`; `decisions.outcome` is free text with no CHECK.
- **Not:** an outcome measure in "parameter × population × outcome" — DR-2026-05-24 — say "outcome measure".
- **Status:** DERIVED

### verdict
- **Means:** the judgment an object records, in that object's own vocabulary: an adversarial finding, a determination gate, an attestation.
- **Authority:** CHECKs on `adversarial_findings.verdict`, `determination_gates.verdict`; the `verdict` enum in schemas/attestation.schema.json.
- **Not:** a tier verdict on an evidence item — superseded (OD-70) — say "derived tier"; a design claim — PS:7218 — say "claim"; a meta-script's zero-subject token — architecture/meta-scripts-spec.md:167 — say NOTHING-IN-SCOPE.
- **Status:** DERIVED

### category (column)
- **Means:** four unrelated columns named `category`, each with its own vocabulary; none holds the owner's category of an item.
- **Authority:** CHECKs in `sqlite_master` DDL of `base_taxonomy_identity`, `decisions`, `gaps`; `rooms.category` has none. The owner's sense: see `category` (section 1).
- **Not:** the owner's category (circulation) — Owner statement 2026-12-07 — see section 1; the retired item-code letter — architecture/schema-reconciliation.md:50, decisions/DR-2026-07-20 — retired with the item layer.
- **Status:** DERIVED

### confidence (column)
- **Means:** three columns named `confidence`: ratification of an access-need-ICF mapping, strength of a connection, strength of an economics entry; each has its own CHECK.
- **Authority:** CHECKs in `sqlite_master` DDL of `access_need_icf`, `connections`, `economics_entries` (the last is missed by `seed-db-mechanical.md`).
- **Not:** evidential confidence — see `confidence` (section 3, F2); a free-text confidence — .claude/skills/functional-deficit-researcher/SKILL.md:164 — write the column's CHECK value; `mapping_confidence` — retired with the medical maps (migration 138).
- **Status:** DERIVED

### code (column)
- **Means:** the key column of a small base registry (`access_duration`, `access_stakes`, `life_stage_modifiers`), and by extension each `*_code` key (`identity_code`, `icf_code`, `needs_code`, `jurisdiction_code`).
- **Authority:** the tables' DDL and CHECKs.
- **Not:** the owner's item code (C-04 shape) — section 1; a regulatory code or `evidence_type` value — section 3 (`code as a tier`); "the lens codes" of a cell — .claude/skills/run-pipeline/SKILL.md:382 — say "the lens columns of a parameter-by-lens".
- **Status:** DERIVED

### pending
- **Means:** depends on the column. On `specifications.state`, the parameter-by-lens state (section 3). Elsewhere: a triple proposed and awaiting the owner (`identity_need_icf.state`); work not yet run (`evidence_sources.citation_mining_status`, `data_capture_status`); a supersession check that could not finish (`supersession_check.outcome`); an unapplied connection (`connections.status`).
- **Authority:** each column's CHECK; .claude/skills/supersession-audit/SKILL.md:33 for "terminal".
- **Not:** a search-log disposition — .claude/skills/multilingual-research/SKILL.md:330 — retired; a stored pending determination row — PS:5509 (OD-08) — not written although the CHECK admits it; ratification "PENDING" in prose — say "awaiting ratification"; `pending_assessment` — a convergence status, not this.
- **Status:** DERIVED

### deferred
- **Means:** depends on the column: a search deliberately not run (`search_executions.deferred_reason`, R6); a reading owed and not yet done (`reading_deferrals`); a mining or capture pass not run (`evidence_sources` status columns); a decision or conflict deliberately not addressed this pass (status CHECK, D-0161); an adjudication answer (`term_adjudications.outcome`).
- **Authority:** each column's CHECK; R6 in governance/research-contract.yaml.
- **Not:** a findings channel — R6 — findings go in `findings_note`; connection status DEFERRED — .claude/skills/session-consolidator/SKILL.md:60 — the CHECK has `CONSUMED-DEFERRED`; search-log disposition — .claude/skills/multilingual-research/SKILL.md:331 — retired.
- **Status:** DERIVED

### reviewed
- **Means:** a value meaning a person checked the row: on `source_value_extractions.extraction_status`, an extraction; on `translations.status`, an English rendering (with reviewer and date, CLAUDE.md item 2); on `identity_need_icf`, `reviewed_at` set by the owner's review.
- **Authority:** the CHECKs and DDL of those tables.
- **Not:** `verified` — section 3 (F2); a historical `review_status` — architecture/schema-spec.md:326 — retired design.
- **Status:** DERIVED

### superseded
- **Means:** depends on the column, and two senses are opposite: on `evidence_sources.superseded_by_ref_id`, the same work entered twice (a mirror or re-entry); in `supersession_check.outcome`, replaced by better or newer evidence. On decisions, conflicts and research leads, a lifecycle status with a named successor (D-0163). `superseded_by_*` columns point at a successor row.
- **Authority:** DDL of `evidence_sources`, `supersession_check`, `decisions`, `conflicts`, `research_code_leads`, `specifications`, `translations`, `base_taxonomy_identity`; D-0163.
- **Not:** "no supersede design" for determinations — scripts/assess/assess_cell.py:2646 — stale since migration 083; for a duplicate source say "duplicate of <ref_id>", for better evidence say "superseded by" with the check row.
- **Status:** DERIVED

### scope
- **Means:** depends on the column: `evidence_sources.scope` is the study-design control value that, with the evidence type, derives the tier; `source_scans.text_scope` is how much of a source a reading covered; `lang_jur_map.scope_status` and `v_research_scope` hold the research scope (which language-jurisdiction pairs are owed); `search_executions.target_scope` is what a search sought.
- **Authority:** the CHECKs in those tables' DDL; schemas/tier_derivation.py; OD-04, OD-112 for research scope.
- **Not:** "in scope" meaning not superseded — `v_scan_ledger` — say "not superseded"; "out-of-scope" as a processing block — say "outside the corpus"; a source's claimed coverage written into `evidence_sources.scope` — breaks tier derivation; ALL as a "scope marker" — section 3 (`ALL`); unqualified "in scope" — say "research scope", "text scope" or "design-control scope".
- **Status:** DERIVED

### catalogue
- **Means:** two schema-held senses, no ruling between them: a permitted external vocabulary file a term may be minted from (`terms.catalogue`, whose value is the file path), and the list of active parameters up to a version that a reading is made against (`source_scans.mode`, `catalogue_version`).
- **Authority:** CHECKs in DDL of `terms` and `source_scans`; scripts/db.py:9417, :2443.
- **Not:** the base stage's registries in general — .claude/skills/run-pipeline/SKILL.md:62 — say "base vocabularies"; the misuse-vector list — schemas/adversarial_use.py:6.
- **Status:** OWNER DECISION NEEDED

### coverage
- **Means:** what the logged searches reach, derived by the `v_coverage_*` views (by branch, jurisdiction, language, lens, parameter, priority).
- **Authority:** the `v_coverage_*` views in `sqlite_master`; PS:4344 (correction 2026-09-28).
- **Not:** the frozen grid table `search_coverage` — PS:4341 — absent from the schema; a source being covered (read, extracted, verified) — section 3 (`covered`, F2).
- **Status:** DERIVED

### jurisdiction code
- **Means:** a code in `base_jurisdictions`, the FK target of jurisdiction columns; upper case, UK not GB; `ISO` is an ISO-published standard and `INT` a work spanning jurisdictions without being one.
- **Authority:** CHECK and FKs in DDL of `base_jurisdictions`; ledger PS:3698 ("UK, never GB") and PS:3706-3707 (owner 2026-09-18).
- **Not:** GB as an example — scripts/db.py:1857 — the CHECK refuses it; `MULTI` — `economics_entries.jurisdiction` comment, no FK — say `INT`; a register label in `term_aliases.jurisdiction` — PS:3718-3720 — left for a ruling; the jurisdiction set as a fixed number — schemas/enums.py:10, governance/legal-regulatory.md:83 — derive it from `v_research_scope`.
- **Status:** RULED (codes); DERIVED (columns)

### language code
- **Means:** an ISO 639-1 code; stored case differs by table.
- **Authority:** DDL of `observed_terms`, `term_aliases`, `lang_jur_map`; migration 132_language_fold; scripts/db.py:8787.
- **Not:** "always upper case" — scripts/db.py:3275 — true of that argument only; compare case-folded.
- **Status:** DERIVED

### backfill
- **Means:** on `search_executions.backfill`, a flag that a search row was reconstructed after the fact rather than logged as it happened.
- **Authority:** CHECK in DDL of `search_executions`; R8 in governance/research-contract.yaml ("Never delete or backfill them").
- **Not:** a retrieval made now for an old source — scripts/research/retrieval_log.py:2396 — say "late retrieval"; a back-fill reading — `source_scans` — say "targeted reading"; filling NULLs in a new column — migration headers — say "populate". None of these is the act R8 forbids.
- **Status:** DERIVED

### current_session
- **Means:** the Claude chat session running now, named by `scratchpad/CURRENT` as a DB session stem.
- **Authority:** CLAUDE.md §7; Owner statement 2026-12-07 (seventh).
- **Not:** the function `current_session()` — scripts/run_checks.py:197 — returns the `LATEST` continuity pointer (the previous session); `session_pointer: LATEST-RESEARCH` — governance/check-registry.yaml:418 — the previous research session.
- **Status:** RULED

### ref_id
- **Means:** the global source identifier, minted by `dbcore.next_ref_id(conn)` over the union of every table holding one.
- **Authority:** CLAUDE.md §4; scripts/dbcore.py `def next_ref_id`.
- **Not:** `global_ref_id` — `citation_mining` — the same value under another name; `local_ref_id` — the per-slug label — .claude/skills/citation-miner/SKILL.md:299; a `Co1-NN` id — schemas/evidence_source.py:89 — never minted; a positional `[REF:{slug}:{NN}]` endnote — retired.
- **Status:** DERIVED

### icf_code
- **Means:** a column holding a real ICF code, FK into `base_icf` on every table that carries it.
- **Authority:** DDL FKs to `base_icf(icf_code)`; migration 081; hierarchy migration 167.
- **Not:** an `AX-*` demand code — pre-081 records — retired; "no registry", "no hierarchy", "b/d only" — scripts/db.py:2787, :11900, :1685 — stale help text.
- **Status:** DERIVED

### tier_weights
- **Means:** a column of `weighting_profile` that holds audience foregrounding, not tier weights.
- **Authority:** the column's content; PS:3198; weighting is by band ordinals (PS:3327, owner 2026-09-13).
- **Not:** numeric weights by tier — the name — never compute from it.
- **Status:** DERIVED

### claim_type
- **Means:** two columns of that name with different vocabularies: the kind of figure an extraction holds, and the kind of claim a reasoning-document citation makes.
- **Authority:** CHECKs in DDL of `source_value_extractions`, `reasoning_doc_citations`.
- **Not:** the ruled "category of judgment item" — PS (2026-08-27) — adjacent, not the same; `spec_value_probes.claim_type` — DR-2026-05-10 — table absent.
- **Status:** DERIVED

### locator
- **Means:** the page number and, where needed, the line, at which a source says something.
- **Authority:** owner statement 2026-11-06 (fifth), PS near :5134.
- **Not:** a row of `source_locators` — the clue store — say "lead"; the table keeps its name (Owner statement 2026-12-07 (eleventh) reading 3 [ASSUMPTION]).
- **Status:** RULED

### ledger
- **Means:** unqualified, the owner-rulings file `references/project-standards.md`.
- **Authority:** CLAUDE.md §5 and §6 usage; `gaps.resolution_kind` 'ledger' points there (migration 163).
- **Not:** `v_scan_ledger` — say "scan ledger"; `data_migrations` — say "migration ledger"; "ledgered" onto a row — scripts/db.py:1889 — say "appended to the row's notes".
- **Status:** RULED

### owed
- **Means:** depends on the view: a language-jurisdiction pair the research scope requires (`v_research_scope`), or a source-parameter reading not yet done (`v_reading_owed`).
- **Authority:** both views in `sqlite_master`; OR-8 for research scope.
- **Not:** `v_research_scope` as "the ONE home" of owed — its own comment — a second view holds the source-parameter sense; say "pair owed" or "reading owed".
- **Status:** DERIVED

### attestation
- **Means:** the JSON record `attestations/<slug>.json` that touching a synthesis path requires.
- **Authority:** CLAUDE.md rule 2; schemas/attestation.schema.json.
- **Not:** `term_aliases.attestation` — where an alias's form came from (CHECK) — say "form provenance"; `co1-attestation` — an `evidence_sources.verification_method` value; the derivation hash — scripts/assess/assess_cell.py:1009, migration 075 — say `derivation_sha`.
- **Status:** RULED

### admission
- **Means:** a source admitted to evidence (`search_admissions`, `v_source_admission`, R17).
- **Authority:** schema; governance/research-contract.yaml R17.
- **Not:** admitting a code to a base registry — scripts/db.py:2599, :9979; `base_jurisdictions.admission_ref` — say "base admission", which points at an owner ruling, not a search.
- **Status:** DERIVED

### derived
- **Means:** computed by the machine from what is stored, never curated.
- **Authority:** CLAUDE.md rule 8.
- **Not:** `figure_role` 'derived' — a figure a source computed from others (schema); `specifications.derivation_paths` — which evidence routes reached a determination (migration 080) — say "derivation path".
- **Status:** RULED

### crossing
- **Means:** judgment's output linking harvested terms to the lens columns.
- **Authority:** CLAUDE.md §6 (owner 2026-08-27).
- **Not:** a stored crossing map between lenses — scripts/assess/assess_cell.py:270, D-0184 — measured and rejected.
- **Status:** RULED

### match_grade and value_match values
- **Means:** grades of how directly a source matches: `evidence_population_match.match_grade` for population, `reasoning_doc_citations.value_match` and `claim_match` for value and claim. Shared words (such as EXACT, PARTIAL) mean different scales.
- **Authority:** CHECKs in those tables' DDL; governance/evidence-architecture.md:86.
- **Not:** a PROXY match grade read as a proxy inference — `specifications.rests_on_proxy_inference`; whether a PROXY grade makes a value thin is open (governance/tier-system.md:80; F2); "grade" for a showcased value's marker — PS:7320 — say "marker".
- **Status:** DERIVED

### insufficient
- **Means:** an `extraction_relations.relation` value: the source asserts the referent's value is not enough.
- **Authority:** DDL comment of `extraction_relations`; PS:3230.
- **Not:** a weak finding — rejected reading — say "weak".
- **Status:** DERIVED

### domain
- **Means:** a column: on `terms`, a class a term is filed under; on `conflicts`, a skill's prose label for the parameter; `DOMAIN` as an `alias_type`. Neither `terms.domain` nor `conflicts.domain` has a CHECK.
- **Authority:** DDL of `terms`, `conflicts`, `term_aliases`; `dbcore.NON_QUANTITY_DOMAINS`.
- **Not:** a topic area that is the owner's category — Owner statement 2026-12-07 reading 2 [ASSUMPTION], OD-69 — unratified, see section 1 `category`.
- **Status:** OWNER DECISION NEEDED (held: reading 2 [ASSUMPTION] and T-135; not answered here)

### cross-stage
- **Means:** in governance/stage-map.yaml, the marker of a table written by several stages with no single home; it is not a stage.
- **Authority:** governance/stage-map.yaml:28-29 (OD-11, 2026-11-12).
- **Not:** `cross_stage:` — the contract block of criteria at every boundary, used as a registry basis prefix — governance/pipeline-contract.yaml:340; a cross-stage view — CLAUDE.md §3 — a view joining two stages on the shared reference ID.
- **Status:** RULED

### basis
- **Means:** in the check registry, the contract criterion (`<stage>/<criterion>`) or sentinel a check enforces.
- **Authority:** governance/check-registry.yaml; `run_checks.py --selftest` C7.
- **Not:** `extraction_lens_links.basis` — the warrant for a lens link (CHECK) — say "link basis".
- **Status:** DERIVED

### FDR (section 5)
- **Means:** Functional Deficit Research (`references/fdr/`).
- **Authority:** DR-2026-07-13 H6 rename (architecture/schema-spec.md:733-734).
- **Not:** Failure-Demand-Recovery — schemas/fdr_specialist.py, `fdr_scenario` — say it in full; FDA — the functional-deficit-auditor skill (scripts/db.py:10848) — say the skill's name.
- **Status:** RULED

### PCS (section 5)
- **Means:** nothing live: a retired population code with two expansions.
- **Authority:** scripts/migrations/data_20260913060346_2026-09-13-derivation-handshake.sql:25-34, :81 (crosswalked to COM).
- **Not:** post-concussion syndrome (BRAIN's text) or post-COVID syndromes (the auditor's) — never file by the string.
- **Status:** RULED (retired)

---

## Owner decisions needed (F3)

1. **catalogue.** Competing senses: a permitted external vocabulary file (`terms.catalogue`; scripts/db.py:9417, :2578) and the active parameter list a reading is made against (`source_scans.mode`, `catalogue_version`; scripts/db.py:2443; migration 103). Carriers: scripts/db.py help strings, .claude/skills/run-pipeline/SKILL.md:62, :209. Recommendation: in prose say "parameter-list" for the reading sense (a reading made against the parameter list) and keep "catalogue" for the external vocabulary file; no column or value renamed (eleventh entry reading 3 [ASSUMPTION]).
2. **tombstone.** Competing senses: a duplicate source (scripts/db.py:13512), a retired lead (scripts/db.py:4824), an empty kept table (migrations 062, 063), a never-reissued identifier (migration 082, from 076). No authority. Recommendation: no relationship is named, so no hyphenated term; retire the metaphor in favour of the existing words "superseded source", "retired lead", "retired identifier".
3. **`colloquial` in `term_aliases.jurisdiction`.** A register label stored in a jurisdiction column; the ledger left it for a ruling (PS:3718-3720). Recommendation: the label gets its own column (one value per cell, owner 2026-11-06), named by the relationship "alias-register"; the jurisdiction column holds only `base_jurisdictions` codes.
4. **domain / category (held, not answered).** `terms.domain` holds both topic areas and concept kinds refused as parameters (PS:7746; `dbcore.NON_QUANTITY_DOMAINS`); the first 2026-12-07 entry reads the owner's category as `terms.domain` only as an [ASSUMPTION], and T-135 is held (PS:7764). Recommendation: ask the owner to confirm or refuse reading 2 together with T-135; until then the glossary says "domain" for the column and "category" only in the owner's sense.

Not owner decisions, flagged for a tooling session (code, no owner gate under CLAUDE.md §8): `current_session()` returns `LATEST` (scripts/run_checks.py:197); stale help strings scripts/db.py:1685, :1857, :2787, :11900, scripts/dbcore.py:1360, scripts/assess/assess_cell.py:2646; `tier_weights` column name; `economics_entries.jurisdiction` 'MULTI' with no FK.
