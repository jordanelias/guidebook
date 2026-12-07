# Slice s2b-pipeline-ops — conflicting terms

Reader: slice `s2b-pipeline-ops`, 2026-12-07. All paths are relative to the repository root; all slice files are under `governance/`. Quotes are verbatim and 30 words or fewer. DB vocabularies were read through `sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True)`. Corpus-wide checks used `git grep`.

---

### TOKEN: stage   (variants: Stage 0 / Stage A / Stage C, C-stage, stage N, stage boundary, requested_at_stage, due_stage)
- type: homonym
- senses:
  1. pipeline stage, one of seven ids | "spine: base -> research -> evidence -> judgment -> synthesis -> specification -> render" | governance/pipeline-contract.yaml:17 | authority: owner 2026-08-27; contract `stages:` | live
  2. CO-0007 workplan phase (Stage 0, 0.8, A, B, C) | "No single canonical register named what crosses Stage C as-is, what re-derives, what retires." | governance/migration-survival.md:16 | authority: workplan v3 (superseded) | superseded (frozen, but sits in governance/ as CANONICAL)
  3. same, numbered sub-stage | "**Stage:** 0.9 (Workplan adoption — Stage 0 closing gate)" | governance/workplan-adoption.md:3 | authority: owner 2026-04-26 | superseded
  4. numbered adherence-log stage (an `<audit_trail>` boundary, not a pipeline id) | "Each stage boundary emits `[ADHERENCE-LOG — stage N: <name>]` with per-rule FIRED/NOT-FIRED/SKIPPED" | governance/pipeline-contract.yaml:342 | authority: PI rule #11; userPreferences v6.2 | live (criterion `adherence-log`, registry basis `cross_stage/adherence-log`)
  5. a unit of in-session work | "Trigger at ~85% context or natural conclusion. Do not start a new stage." | governance/project-instructions-v10_14.md:197 | authority: PI v10.14 | live (deployed PI)
  6. translation due point, free text taking a pipeline id | "translation:\n  default_stage: judgment" | governance/pipeline-contract.yaml:381-382 | authority: owner 2026-11-20; `translations.due_stage` CHECK is only `length(trim(...)) > 0` | live
- self-flagged: no
- confusion risk: high | "stage N" in the adherence log and "Stage C" in the CANONICAL migration register read as pipeline stages; a reader can file a criterion or a translation against a non-existent stage, and `translations.requested_at_stage` accepts any non-blank text.
- confidence: high | every sense quoted from a live governance file.

### TOKEN: cross-stage   (variants: cross_stage, cross-stage view, cross-stage thread)
- type: key-collision
- senses:
  1. stage-map pseudo-stage for a table with no single home | "`cross-stage` is not a stage. It marks a table written by several stages and pointed at by several" | governance/stage-map.yaml:28 | authority: delegated resolution OD-11 (2026-11-12) | live (`gaps`, `translations`)
  2. contract block of criteria that apply to every stage boundary, used as a registry basis prefix | "basis: cross_stage/reproducibility-invariant" | governance/check-registry.yaml:259 | authority: contract `cross_stage:` (pipeline-contract.yaml:340) | live
  3. a view joining two stages on the shared ID | "A cross-stage view IS the pointer, and is therefore the most protected object in the schema." | CLAUDE.md:266 | authority: CLAUDE.md §3 | live
  4. a CO-0007 workplan thread across workplan stages | "This document creates a new continuous cross-stage thread" | governance/migration-survival.md:274 | authority: CO-0007 | superseded
- self-flagged: yes | "`cross-stage` is not a stage." governance/stage-map.yaml:28
- confusion risk: medium | hyphen and underscore spellings name different objects; a tool or reader taking `cross_stage/<id>` as the stage-map value `cross-stage` misattributes a table.
- confidence: high | all four quoted.

### TOKEN: infrastructure   (variants: none)
- type: scope-drift
- senses:
  1. stage-map pseudo-stage for tables recording the repository's own operation | "`infrastructure` is not a stage. It marks tables recording the repository's own operation" | governance/stage-map.yaml:31 | authority: stage-map judged_by session_2026-09-17 | live
  2. a CO-0008 rebuild workstream | "10 skills retire as part of infrastructure rebuild." | governance/migration-survival.md:102 | authority: CO-0008 | superseded
- self-flagged: yes (sense 1)
- confusion risk: low | sense 1 sits beside real stage ids in the same column, so a mechanical reader can treat it as an eighth stage.
- confidence: medium | sense 2 is ordinary English; reported for sense 1's placement among stage ids.

### TOKEN: level   (variants: blocking, advisory, informational; Level 2, Level 4, Level 5, enforcement_level)
- type: key-collision
- senses:
  1. registry check level, three values | "level: informational" | governance/check-registry.yaml:428 | authority: `scripts/run_checks.py` LEVELS = ("blocking", "advisory", "informational") | live
  2. numbered enforcement-spectrum level 1–5 | "**Live enforcement (level 4, blocking on push/PR):**" | governance/project-instructions-v10_14.md:77 | authority: architecture v2.3 `<enforcement_spectrum>` | live (deployed PI)
  3. same, as a contract header field | "enforcement_level: 2" | governance/pipeline-contract.yaml:10 | authority: DR-2026-07-13 | live
  4. same, inside a registry note on a check that has a sense-1 level | "Level-2 shakedown per audit.yml's original comment; flip to blocking once the Day-7 gate is met." | governance/check-registry.yaml:797 | authority: none | live
- self-flagged: no
- confusion risk: high | "Level 2" (an audit script run manually) and `level: advisory` are different scales in the same file; CLAUDE.md names only blocking/advisory, so `informational` (never blocking, by design) can be misread as advisory.
- confidence: high | run_checks.py:96 read.

### TOKEN: check   (variants: check id, `check:` field, C03/C07/C08, C5/C7/C9, CHECK 8, CHECK constraint, supersession_check)
- type: homonym
- senses:
  1. registry entry run by run_checks.py | "Adding a check means editing `governance/check-registry.yaml` — never a workflow." | CLAUDE.md:534 (§8) | authority: CLAUDE.md §8 | live
  2. contract criterion field holding a script path, shared by several criteria | "check: scripts/audit/adherence_log_audit.py" | governance/pipeline-contract.yaml:345 and :351 | authority: contract | live
  3. numbered sub-check inside test_db_integrity | "Check `C07` now forbids the pattern." | governance/pipeline-operations.md:116 | authority: scripts/tests/test_db_integrity.py | live
  4. numbered selftest step of run_checks | "`run_checks.py --selftest` C7 for registry basis refs." | CLAUDE.md:110 | authority: scripts/run_checks.py | live
  5. SQL CHECK constraint (a vocabulary home) | "Every base vocabulary validates against its declared schema and its own CHECK constraints." | governance/pipeline-contract.yaml:28 | authority: schema | live
  6. a DB row about an anchor source | "supersession_check: \"A check that an anchor source is still the best current evidence.\"" | governance/owner-browser.yaml:90 | authority: schema table `supersession_check` | live
- self-flagged: no
- confusion risk: high | "C7" (run_checks selftest, basis refs) and "C07" (test_db_integrity, state-as-prose ban) differ by one zero; likewise "C5" in retired-vocabulary.yaml:196 (test_db_integrity) against run_checks selftest C5 (levels).
- confidence: high | quoted from both files.

### TOKEN: battery   (variants: batteries:, Mode-3 mechanical battery)
- type: homonym
- senses:
  1. registry grouping of checks with shared deps | "batteries:\n  syntax:\n    deps: []" | governance/check-registry.yaml:98-100 | authority: registry (one home of the dependency list) | live
  2. integrity-protocol Mode-3 battery | "No ratification request / 'done' / ready-for-review PR while the integrity-protocol Mode-3 mechanical battery is unrun" | governance/pipeline-contract.yaml:353-354 | authority: DR-2026-07-13 A7 | live (criterion `definition-of-done`)
- self-flagged: no
- confusion risk: medium | "the battery is unrun" cannot be checked against the registry, where no battery is named Mode-3.
- confidence: medium | Mode-3's membership is not defined in slice.

### TOKEN: kind   (variants: kinds:, no_floor_kinds, kind: integrity|completeness, always, docs, code)
- type: key-collision
- senses:
  1. registry path class selecting checks by diff | "kinds:\n  schema:\n    description: Schema definitions and the migrations that move them." | governance/check-registry.yaml:2-4 | authority: registry | live
  2. check-level `kinds:` values outside sense 1's list (`docs`, `code`; `always` is special-cased) | "kinds: ['governance', 'docs']" | governance/check-registry.yaml:508 | authority: none (run_checks.py:543 treats anything not in `kinds:` except `always` as unknown) | live
  3. no_floor reason class | "THE ONE HOME OF THE no_floor VOCABULARY. Every `no_floor:` reason must OPEN with one of these tokens" | governance/check-registry.yaml:45-46 | authority: registry | live
  4. contract criterion class | "kind: integrity" / "kind: completeness" | governance/pipeline-contract.yaml:27, :45 | authority: contract | live
  5. DB columns (base_jurisdictions.kind, term_relations.kind, translator_kind, resolution_kind, to_kind) | "How one concept relates to another, by a typed kind" | governance/owner-browser.yaml:94 | authority: schema CHECKs | live
- self-flagged: no
- confusion risk: medium | a check declaring `docs` or `code` is selected by no path class; sense 4 is undefined anywhere in the slice.
- confidence: high | seed `kind` covers only sense 5; senses 1–4 are new.

### TOKEN: synthesis   (variants: synthesis kind, synthesis paths, synthesis layer, best_practice_synthesis)
- type: scope-drift
- senses:
  1. pipeline stage (weighs judgments together) | "synthesis weighs judgments together (convergence, computed inside the engine, OD-07) and the **specification** stage produces the determination" | governance/pipeline-operations.md:118 | authority: owner 2026-08-27; ledger 2026-11-19 | live
  2. operation that produces `specifications` | "| 5 | **Synthesis** | ... | `specifications` + `convergence_assessment` |" | governance/pipeline-operations.md:28 | authority: PROPOSED doc 2026-08-02 | superseded (by the note at :118, which says row 5 is unedited)
  3. registry path class: reasoning docs, BPC corpus, sessions | "Reasoning docs and the BPC corpus — the synthesis paths that carry the doctrine token and the attestation requirement." | governance/check-registry.yaml:18-19 | authority: registry | live
  4. attestation paths per CLAUDE.md (includes decisions/, excludes references/bpc/) | "Touching `references/connection-reasoning/`, `decisions/` or `sessions/` needs `attestations/<slug>.json`" | CLAUDE.md:92-93 | authority: CLAUDE.md rule 2 | live
  5. attestation paths per deployed PI (adds bpc-reasoning) | "Commits modifying `references/bpc-reasoning/`, `references/connection-reasoning/`, `decisions/`, or synthesis-bearing files under `sessions/` MUST:" | governance/project-instructions-v10_14.md:162 | authority: PI rule #11 | live (deployed)
  6. the retired BPC prose layer | "Content's underlying data survives but the synthesis layer is retired." | governance/migration-survival.md:61 | authority: CO-0007 Block 33 | superseded
- self-flagged: yes | "Row 5's 'Synthesis … `specifications` + `convergence_assessment`' is read through this note" governance/pipeline-operations.md:118
- confusion risk: high | three different path sets claim to be "the synthesis paths"; `attestation_presence` (blocking) examines the registry's set, so a decisions/ edit CLAUDE.md says needs an attestation is not in the registry's `synthesis` class, and the doctrine token the registry cites was abolished (pipeline-contract.yaml:347-348).
- confidence: high | all three path lists quoted.

### TOKEN: render   (variants: render kind, render battery, render stage, render table)
- type: scope-drift
- senses:
  1. pipeline stage: surfaces read from the DB when rendered | "Book surfaces, read from the database when rendered (owner, 2026-08-27); no committed file is one" | CLAUDE.md:260 | authority: owner 2026-08-27 | live
  2. registry path class of committed generated files | "Generated product surfaces — never hand-edited, always derived." paths parts/**, site/**, specs/**, index.html | governance/check-registry.yaml:29-35 | authority: registry | live
  3. stage-map membership: one table | "weighting_profile: render" | governance/stage-map.yaml:159 | authority: stage-map | live
  4. a proposed stored or rebuilt table | "Is the render table stored and rewritten when a specification or its sources change, or rebuilt in full each time" | governance/owner-browser.yaml:958 | authority: OD-12 delegated resolution | live (question)
- self-flagged: yes | "That departs from the script's rule ... and from the pointer-list shape the stage map's header describes." governance/owner-browser.yaml:912
- confusion risk: medium | sense 2 classifies committed files as render surfaces, which the owner's ruling says do not exist.
- confidence: high

### TOKEN: gate   (variants: blocking gate, determination_gates, gates: true, existence gate, closing gate)
- type: homonym
- senses:
  1. a registered check, especially blocking | "BLOCKING, deliberately. ... An advisory gate does not implement that sentence, it annotates it." | governance/check-registry.yaml:885-886 | authority: registry | live
  2. a DB row flagging a determination | "A flag raised against a determination when new evidence may overturn it, or a question a reader or you asked about a published value" | governance/owner-browser.yaml:55 | authority: table `determination_gates` | live
  3. owner-decision field: the answer blocks work | "id: OR-1\n    gates: true" | governance/owner-browser.yaml:120-121 | authority: none (field undefined in slice) | live
  4. verification predicate on sources | "Both values clear the existence gate" | governance/project-instructions-v10_14.md:146 | authority: DR-2026-05-13, DR-2026-05-18 | live (deployed PI)
  5. admission between discovery and extraction | "it is the gate between 1–3 and 4, recorded on the source itself" | governance/pipeline-operations.md:35 | authority: none | live
  6. a workplan milestone | "| Original gate | Mission sit-with ≥2026-04-27 03:22 UTC |" | governance/workplan-adoption.md:160 | authority: CO-0007 | superseded
- self-flagged: no
- confusion risk: high | owner-browser's queue `open_gates` (sense 2) sits in the same file as `gates: true` (sense 3); "an open gate" can mean an unresolved determination flag, an unanswered blocking decision, or a red check.
- confidence: high

### TOKEN: floor   (variants: min_items, no_floor, floor_basis, identifier floor, capability floor, Opus floor, anchoring floor, floor claim, code_floor_only, detection floor)
- type: homonym
- senses:
  1. minimum EXAMINED count for a check | "floor_basis: RATCHETED 2026-09-16 ... Floor is 1, never the count" | governance/check-registry.yaml:1060-1061 | authority: registry; rule 7a | live
  2. spent-identifier high-water mark | "The floor is derived from the committed migrations rather than from a table" | governance/pipeline-contract.yaml:71 | authority: criterion base-identifier-never-reissued | live
  3. minimum model capability for synthesis text | "authored at the ratified capability floor (Opus-class or above, Fable included)" | governance/pipeline-contract.yaml:281 | authority: DR-2026-06-10 | live
  4. a minimum bound a source states | "Do anchoring floors that differ but can all be met count as divergent?" | governance/owner-browser.yaml:356 | authority: OR-6b | live
  5. a regulation's minimum as a determination type | "What kind of determination is a floor claim that a study confirms" | governance/owner-browser.yaml:779 | authority: OR-22 | live
  6. a cell flag | "A cell flagged code_floor_only or regulatory_stratum_only is never `stated`" | governance/pipeline-contract.yaml:302 | authority: migration 027 | live
  7. the weakest a gate guarantees | "this gate is its detection floor, not its full extent" | governance/migration-based-writes-adopted-2026-05-11.md:89 | authority: none | live
  8. a required ratio, removed | "FLOOR REMOVED 2026-10-02 ... The enforcer asserted one registered candidate per 25 screened results." | governance/research-contract.yaml:170-171 | authority: WP12 I3 | retired
  9. a pre-registered yield threshold | "A pre-registered floor calibrated on the wider screen was then scored on the narrower one." | governance/mining-screens.yaml:10-11 | authority: none | live
- self-flagged: no
- confusion risk: medium | "the floor" in a determination discussion (a minimum value) and in the registry (a minimum count) look alike; sense 6's `code_floor_only` reads as a check exemption.
- confidence: high

### TOKEN: basis   (variants: basis:, floor_basis, Doctrinal basis, Audit basis, extraction_lens_links.basis)
- type: key-collision
- senses:
  1. registry: the contract criterion a check enforces, or `hygiene`/`unattributed`, or free text | "basis: DR-2026-08-19 §7 adversarial pass, lens L1 (2026-08-19)" | governance/check-registry.yaml:639 | authority: registry; selftest C7 | live
  2. warrant of a lens link (named_in_text, heading, study_participants, context, carried) | "and a basis other than heading on some live link" | governance/pipeline-contract.yaml:258 | authority: CHECK on `extraction_lens_links.basis` | live
  3. document header naming authorities | "**Doctrinal basis:** workplan/_superseded/workplan-co0007-v3.md §Salvage matrix" | governance/migration-survival.md:4 | authority: none | superseded
- self-flagged: no
- confusion risk: medium | sense 1's free-text value at :639 is neither a `<stage>/<criterion>` ref nor one of the two sentinels, so a reader cannot tell whether that check claims a contract criterion.
- confidence: high

### TOKEN: lens   (variants: lens columns, adversarial lens L1–L8, S1–S…)
- type: key-collision
- senses:
  1. lens of a determination (identity, ICF, access need) | "Who or what an answer is for: an identity group (for example wheelchair users), an ICF function code or an access need." | governance/owner-browser.yaml:105 | authority: owner 2026-08-28; D-0182 | live
  2. adversarial-review angle, column `adversarial_findings.lens` (L1-existence … S1-harm-reached-row) | "SELECT finding_id AS id, lens || ' · ' || subject_table" | governance/owner-browser.yaml:1056 | authority: CHECK on `adversarial_findings.lens` | live
  3. same, inside a registry basis | "basis: DR-2026-08-19 §7 adversarial pass, lens L1 (2026-08-19)" | governance/check-registry.yaml:639 | authority: DR-2026-08-19 §7 | live
  4. lens count stated as four | "a determination now reaches a group of disabled people through the four lens columns (LED-132)" | governance/retired-vocabulary.yaml:174-175 | authority: LED-132 | superseded (medical lens deleted 2026-11-16, migration 138; three remain)
- self-flagged: no
- confusion risk: high | owner-browser shows adversarial `lens` values on the same page that defines "lens" as a group of people; retired-vocabulary's live `replacement:` text still says four lens columns.
- confidence: high | seed `lens` covers sense 1; senses 2–4 are this slice's evidence.

### TOKEN: session   (variants: session stem, `.md` pointer form, session_pointer, LATEST-RESEARCH, CURRENT, Session 8, harness session id)
- type: homonym
- senses:
  1. DB session stem, bare | "**`CURRENT` holds the DB SESSION STEM** (`session_YYYY-MM-DD-<slug>`)" | CLAUDE.md:433 | authority: CLAUDE.md §7 | live
  2. pointer form with `.md` | "--session \"session_2026-05-11h-my-work.md\"" | governance/migration-based-writes-adopted-2026-05-11.md:51 | authority: emit_data_migration convention | live
  3. the session a session-scoped check gates, named by a pointer that lags | "session_pointer: LATEST-RESEARCH" | governance/check-registry.yaml:418 | authority: registry | live
  4. same, the running session | "session_pointer: CURRENT" | governance/check-registry.yaml:938 | authority: registry | live
  5. a counted workplan sitting | "B1 Session 8 selected Candidate B (SQLite) as the operative storage form" | governance/repo-strategy-revision-co.md:28 | authority: D-0138 | superseded
- self-flagged: yes | "THE '.md' TRAP ... pointer files carry '.md' while the DB stores the bare stem." governance/check-registry.yaml:896-897
- confusion risk: high | "this session" in `research_dod_session` (blocking) means the previous closed session, while in `adversarial_pass_recorded` it means the running one; a green blocking gate can be about a different session than the PR.
- confidence: high

### TOKEN: batch   (variants: research batch, per-BATCH, BATCH mode, scan batch, Tier C mechanical batch)
- type: synonym-split
- senses:
  1. a research batch, gated through its session id | "The contract the owner ratified is per-BATCH — the session-start hook says ... \"research_batch_dod.py --session <id>\"" | governance/check-registry.yaml:881-882 | authority: DR-2026-07-25 | live
  2. a scan work unit, by source | "D-3 batches by source." | governance/owner-browser.yaml:899 | authority: OR-25 (2026-11-13) | live
  3. a mining mode (INLINE vs BATCH) | "queued for batch pass" | governance/citation-mining-protocol-memo-2026-05-11.md:78 | authority: citation-miner skill | live
  4. a review tranche of decision placeholders | "Tier C mechanical batch handled 2026-05-02 by D-0121" | governance/migration-survival.md:134 | authority: A12 | superseded
- self-flagged: no
- confusion risk: medium | batch and session are used for one unit (sense 1) without a stated mapping; a batch spanning two sessions has no id the gate can scope to.
- confidence: medium | the batch-to-session mapping is not defined in slice.

### TOKEN: slug   (variants: research slug, `<artifact-slug>`, `<slug>.json`, [REF:slug:NN], branch slug)
- type: homonym
- senses:
  1. research topic | "slugs: \"The research topics that searches are organised under.\"" | governance/owner-browser.yaml:81 | authority: table `slugs` | live
  2. attestation file stem naming an artefact | "Add or update `attestations/<artifact-slug>.json` validating against `schemas/attestation.schema.json`." | governance/project-instructions-v10_14.md:164 | authority: PI rule #11 | live
  3. a guide for search only, not for extraction | "slugs guide searches, not what is mined from a source." | governance/research-contract.yaml:316 | authority: owner 2026-10-09 | live
  4. the namespace of a local source id | "citation_mining's primary key is `(slug, local_ref_id)` — one source is mined *for a given slug*" | governance/pipeline-operations.md:49-50 | authority: schema | live
- self-flagged: no
- confusion risk: medium | CLAUDE.md rule 2 writes `attestations/<slug>.json`, which reads as a research slug; it is an artefact name.
- confidence: medium

### TOKEN: ref_id   (variants: REF-NNNNN, global_ref_id, local_ref_id, mined_ref_id, direction_ref_id, admitted-ref-id)
- type: synonym-split
- senses:
  1. global source identifier | "ref_id is computed as MAX+1 over the live tables (dbcore.ref_id_high_water)" | governance/pipeline-contract.yaml:65 | authority: dbcore.next_ref_id | live
  2. the same value under another column name | "verify a matching row exists in `citation_mining` with `global_ref_id = ref_id`" | governance/citation-mining-protocol-memo-2026-05-11.md:33 | authority: `citation_mining.global_ref_id` (live column) | live
  3. a per-slug local id, not a ref_id | "`school-environment-autism` has SEA-01 mapping to 4 different ref_ids" | governance/citation-mining-protocol-memo-2026-05-11.md:21 | authority: `local_ref_id` columns | live
- self-flagged: no
- confusion risk: medium | `global_ref_id` and `ref_id` are one referent under two names, and the first `citation_mining_status` backfill resolved by `global_ref_id` alone, "NULL in 146 of 183 rows" (governance/pipeline-operations.md:86).
- confidence: high | columns confirmed by PRAGMA table_info.

### TOKEN: state   (variants: status, cell state)
- type: synonym-split
- senses:
  1. a coded value in a status column | "A **state** is a coded value: `pending`, `deferred`, `no-full-text`." | governance/pipeline-operations.md:102 | authority: PROPOSED doc 2026-08-02 | live
  2. cell state of a determination (stated/provisional/pending/not_applicable) | "for one parameter and one lens, the answer, its evidence marker and its state." | governance/owner-browser.yaml:89 | authority: CHECK on `specifications.state` | live
  3. things a gloss must not state | "A gloss states what a row IS, never a count, a state or a date" | governance/owner-browser.yaml:15 | authority: none | live
- self-flagged: no
- confusion risk: medium | sense 1's examples are `citation_mining_status` values, so "state" names both the status family and the four-value cell state; `pending` is in both.
- confidence: high

### TOKEN: scope   (variants: evidence_sources.scope, target_scope, text_scope, full-scope, scope marker, changeset-scoped, session-scoped, Scope:)
- type: key-collision
- senses:
  1. evidence-source control scope (high_control … intrinsic) | undefined in slice (CHECK `evidence_sources.scope IN ('high_control','lower_control','national','international','intrinsic')`) | data/guidebook.db schema | authority: schema | live
  2. how much of a source a reading covered | "rests on a recorded FULL-scope source_scans reading that covers its parameter" | governance/pipeline-contract.yaml:244 | authority: OR-11a; `source_scans.text_scope` | live
  3. identity code ALL | "It is a scope marker: the source speaks to everyone, not to a particular group." | governance/owner-browser.yaml:150 | authority: OR-1b | live
  4. what a check examines | "changeset-scoped:\n    asserts_empty: false" | governance/check-registry.yaml:80-81 | authority: registry | live
  5. a tier band a rule obliges | "(a) SCOPE: the hook said \"T1-T3\". The operative RULE says \"every confirmed Tier 1-2 source\"." | governance/research-contract.yaml:85-86 | authority: ledger RULE 2026-04 | live
  6. a jurisdiction-comparison column | "Jurisdiction comparison table (every surveyed jurisdiction's value at worst-case point; `scope` column)" | governance/project-instructions-v10_14.md:134 | authority: PI rule #9 | live (deployed PI)
- self-flagged: no
- confusion risk: medium | "full-scope" (sense 2) and the `scope` column (sense 1) are unrelated, and "scope marker ALL" is a lens value.
- confidence: high

### TOKEN: mining   (variants: citation mining, gap-driven mining, mined, mine)
- type: homonym
- senses:
  1. citation mining: reading a source's bibliography | "Citation mining reads a source's _bibliography_. Data extraction reads its _content_." | governance/pipeline-operations.md:42 | authority: PROPOSED doc; migration 040 | live
  2. gap-driven mining: searching for a gap | "| 3 | **Gap-driven mining** *(gap-driven discovery)* | one open row in `gaps` |" | governance/pipeline-operations.md:26 | authority: same | live
  3. extraction of figures from a source | "slugs guide searches, not what is mined from a source." | governance/research-contract.yaml:316 | authority: owner 2026-10-09 ("what we derive and mine from sources") | live (injected into every session by the hook)
  4. `mined` means executed, not flagged | "Owner ruling of that date: *executed is `mined`*." | governance/citation-mining-protocol-memo-2026-05-11.md:36 | authority: owner 2026-09-18 | live
- self-flagged: yes | "**No column, check, or skill may use \"mining\" unqualified.** Name the operation." governance/pipeline-operations.md:12
- confusion risk: high | R16's hook text uses bare "mined" for extraction, which the operations rule says citation mining is not; a session can read R16 as obliging citation mining against every parameter.
- confidence: high

### TOKEN: verified   (variants: VERIFIED, extraction_status 'verified', VERIFIED-QUANT, verified reading)
- type: homonym
- senses:
  1. source existence standing | "**`VERIFIED` confirms source existence, not content.**" | governance/project-instructions-v10_14.md:148 | authority: D-0157; CHECK `verification_status IN ('VERIFIED','UNVERIFIED')` | live
  2. extraction graded after a full-scope reading | "Does an extraction marked 'verified' require a recorded full-scope reading of the source that covers the figure's parameter?" | governance/owner-browser.yaml:477 | authority: OR-11a | live
  3. a marker meaning | "● confirmed. ◐ policy or standards only. ○ grey, thin, or unverified" | governance/owner-browser.yaml:111 | authority: none | see `marker`
- self-flagged: yes | "It gives the word 'verified' a meaning the database can check." governance/owner-browser.yaml:478
- confusion risk: high | a VERIFIED source with an unverified extraction, and a verified extraction (sense 2) that requires a VERIFIED source, are easy to conflate in one sentence.
- confidence: high

### TOKEN: marker   (variants: ●, ◐, ○, ⚠, two-marker scheme, three-marker scheme)
- type: scope-drift
- senses:
  1. CLAUDE.md four-glyph scheme | "**●** T1, T2, Co-1, Co-2 · **◐** T3, T4 · **○** T5, T6 · **⚠** ... for a grey, unverified or thin basis." | CLAUDE.md:370 | authority: owner 2026-11-14; tier-system.md §5 | live
  2. owner-browser gloss: ○ means grey/unverified | "● confirmed. ◐ policy or standards only. ○ grey, thin, or unverified because the source could not be retrieved." | governance/owner-browser.yaml:111 | authority: drafted 2026-10-28, not ratified | superseded (by sense 1), still live on the owner page
  3. same, in a decision prompt | "A regulation-only determination reads ○ (grey, thin or unverified) and migration 116 holds it there." | governance/owner-browser.yaml:807 | authority: migration 116 | superseded wording
  4. two- vs three-marker drift | "The drift between mission-and-epistemics.md's two-marker scheme and tier-system.md's operative three-marker scheme is real" | governance/retired-vocabulary.yaml:994-996 | authority: none | superseded (now four glyphs)
- self-flagged: yes (retired-vocabulary.yaml:994)
- confusion risk: high | the owner's own glossary page tells the owner ○ means unverified, while the operative rule gives ○ to T5/T6 and ⚠ to unverified; an owner ruling made from the page rules on the wrong glyph.
- confidence: high

### TOKEN: Tier 1 / Tier 2 / T2   (variants: T1–T6, Co-1, Tier A/B/C, target_tier)
- type: homonym
- senses:
  1. evidence ladder | "T1 is primary controlled research. Co-1 is lived-experience ... T2 is syntheses." | governance/owner-browser.yaml:107 | authority: tier-system.md | live
  2. T2 redefined inside R1 | "Tier 2 in this pass means disability-led NGO/advocacy publication" | governance/research-contract.yaml:69-71 | authority: multilingual-research skill Step 1 | live (injected into every session)
  3. former names of the design modes | "defined the design modes AS \"Tier 1\" and \"Tier 2\" two paragraphs from sentences using \"Tier 1\" in its evidence-ladder sense" | governance/retired-vocabulary.yaml:768-770 | authority: Item V, ratified 2026-07-13 | retired (swept 2026-08-15)
  4. placeholder-review tiers | "Tier C executed 2026-05-02; Tier A/B pending" | governance/migration-survival.md:134 | authority: A12 | superseded
  5. Co-1 counted as Tier 1 | "Tier 1 Co-1 entries (verification complete)" | governance/migration-survival.md:174 | authority: none | superseded (Co-1 is co-primary, not T1)
  6. tier labels 4 and 5 named by scale | "Tier 4 international / Tier 5 national-recommended excluded at this step" | governance/project-instructions-v10_14.md:136 | authority: PI rule #9 | live (deployed)
- self-flagged: yes (sense 2 in R1's `resolution:`; sense 3 in RV-025's note)
- confusion risk: high | R1's "T2 pass" fetches advocacy publications while T2 elsewhere means syntheses; a session obeying the hook files an NGO page as T2.
- confidence: high

### TOKEN: T-n / D-n / R-n / OD-n / OR-n   (variants: T-1…T-8, T-049, T-126, T-03, "tooling T1", T011; D-1…D-8, D-0184, D-03, D8; R1…R17, RULINGS R1…R49, render rules R17…R32; OD-10, OD-17; OR-1…OR-25)
- type: homonym
- senses:
  1. T-n tasks of the 2026-10-23 workplan | "T-n changes tooling (the engine, the writers, the renderer). D-n writes research data." | governance/owner-browser.yaml:117 | authority: 2026-10-23 workplan | live
  2. T-NNN tasks of the bidirectional plan | "Renamed 2026-11-20 ... their identity links are carried, not judged, until T-127" | governance/check-registry.yaml:1399-1400 | authority: workplan/2026-11-12-bidirectional-pipeline | live
  3. T-0n pre-Stage-A doctrinal decisions | "`governance/pre-stage-a-decisions.md` — T-03, T-04, D-03 resolved." | governance/workplan-adoption.md:78 | authority: CO-0007 | superseded
  4. a tooling batch | "2026-10-09, tooling T1 (scan contract and vocabulary lifecycle, migrations 103-105)" | governance/stage-map.yaml:71 | authority: none | live
  5. D-NNNN decisions | "Decision D-0184 says yes and is adopted with review pending" | governance/owner-browser.yaml:125 | authority: table `decisions` | live
  6. research-contract rule R17 | "id: R17 ... title: \"Every admission has a logged search behind it\"" | governance/research-contract.yaml:337-339 | authority: research-contract.yaml | live
  7. a different R17: a deferral ruling | "A cross-parameter synthesis table was deferred by a ruling (R17) until a second parameter holds an extraction." | governance/owner-browser.yaml:600 | authority: RULINGS register | live
  8. RULINGS R-n | "deleted with the render apparatus (plan step 1.1; render is dynamic, RULINGS R1)" | governance/retired-vocabulary.yaml:297 | authority: RULINGS 2026-10-14 | live
  9. OD-10 of 2026-08-19 | "The [DOCTRINE:<7-sha>] token half was abolished 2026-08-19 by OD-10 item 4." | governance/pipeline-contract.yaml:347-348 | authority: DR-2026-08-19 §10 | live
  10. OD-10 of 2026-11-12 | "OD-10 (answered 2026-11-12): a re-read owed is a reading's own status" | governance/pipeline-contract.yaml:179 | authority: 2026-11-12 OD series | live
  11. OD-17 pending | "Ratifying the corrected contract is owner decision OD-17." | governance/pipeline-contract.yaml:7 | authority: DR-2026-07-13 | live
  12. OD-17 done | "OD-17 ratified the contract before it was made." | governance/pipeline-contract.yaml:396-397 | authority: unclear | live
- self-flagged: no
- confusion risk: high | the owner page defines T-1…T-8 as tasks one line under T1–T6 as tiers; R17 and OD-10 each name two unrelated things in live files, and OD-17 is both pending and done in one file (with `ratified: false` at :3).
- confidence: medium | the R17 and OD-10 collisions are confirmed (project-standards.md:6190 for R17; DR-2026-08-19:593 for the first OD-10); that OD-17 is a separate numbering is inferred.

### TOKEN: phase   (variants: phases:, Phase A–G, Phase 0/1/2, Phase 2B, Hook P1.6)
- type: homonym
- senses:
  1. research-contract hook section | "Phases order the hook payload. They are presentational" | governance/research-contract.yaml:49-50 | authority: research-contract.yaml | live
  2. BPC rewrite workplan phase | "All work maps to its seven phases A–G." | governance/project-instructions-v10_14.md:110 | authority: PI rule #6 | live (deployed; plan superseded per DR-2026-08-19)
  3. rollout phase of a proposal | "**Phase 0 (immediate, 1–2 days):** Adopt Option A." | governance/concurrent-write-architecture-proposal-2026-05-11.md:111 | authority: none | superseded
  4. phase number embedded in a hook id, colliding with gap priority P1 | "#### Hook P1.6 — `citation-mining-row-on-source-add`" | governance/citation-mining-protocol-memo-2026-05-11.md:29 | authority: none | superseded
- self-flagged: no
- confusion risk: low | "P1" means phase 1 in a hook id and priority 1 in "GAP-290 (P1, AUDT)" (governance/migration-based-writes-adopted-2026-05-11.md:4).
- confidence: high

### TOKEN: pass   (variants: adversarial pass, mining pass, Co-1/T2/Co-2 pass, specifications pass, follow-up pass, open pass)
- type: homonym
- senses:
  1. adversarial review of a session | "adversarial_passes: \"One adversarial review of a work session\"" | governance/owner-browser.yaml:42 | authority: table `adversarial_passes` | live
  2. a search phase run first | "Co-1 / T2 / Co-2 pass FIRST - no exceptions" | governance/research-contract.yaml:64 | authority: R1 | live
  3. a citation-mining run, incl. deferred | "`log-mining` raises the direction flag on a DEFERRED pass too" | governance/citation-mining-protocol-memo-2026-05-11.md:37 | authority: owner 2026-09-18 | live
  4. the engine run at specification | "Should the specifications pass itself write an element-level determination" | governance/owner-browser.yaml:593 | authority: OR-14b | live
  5. a re-reading of a figure | "A note that a figure read from a source needs another pass, with the reason." | governance/owner-browser.yaml:61 | authority: table `extraction_follow_ups` | live
- self-flagged: no
- confusion risk: medium | `search_executions.origin = 'adversarial-pass'` and "a DEFERRED pass" are different events; "the pass" in a ruling cannot be told apart without context.
- confidence: high

### TOKEN: mode   (variants: source_scans.mode catalogue/targeted, Population/Person Mode, Mode P/S, INLINE/BATCH, --mode surfaced/attribution, Mode-3)
- type: homonym
- senses:
  1. reading mode | "record the reading (db.py record-scan --mode catalogue)" | governance/research-contract.yaml:315-316 | authority: CHECK `source_scans.mode IN ('catalogue','targeted')` | live
  2. design scale | "replacement: \"Population Mode (and 'Population-Mode range' / 'Population-Mode default')\"" | governance/retired-vocabulary.yaml:755 | authority: Item V (2026-07-13) | live
  3. retired spelling still in a column name | "the DB column `mode_s_trigger` still carries the retired word in its NAME" | governance/retired-vocabulary.yaml:790-791 | authority: RV-026 | retired-live
  4. check script mode | "--mode\n  - surfaced" | governance/check-registry.yaml:463-464 | authority: provenance_artefact_audit | live
  5. integrity-protocol mode | "integrity-protocol Mode-3 mechanical battery" | governance/pipeline-contract.yaml:353 | authority: DR-2026-07-13 A7 | live
- self-flagged: yes (RV-025, RV-026)
- confusion risk: medium | "Mode S" survives in `mode_s_trigger` while "Person Mode" replaces it in prose; "catalogue mode" is unrelated to design modes.
- confidence: high

### TOKEN: synthesis approach / divergent   — not reported (single sense in slice)

### TOKEN: migration   (variants: schema migration, data migration, migration-survival, parameter migration)
- type: homonym
- senses:
  1. a numbered or timestamped SQL file in scripts/migrations | "Data writes to `data/guidebook.db` now flow through versioned, immutable migration files" | governance/migration-based-writes-adopted-2026-05-11.md:9 | authority: GAP-290 resolution; CLAUDE.md rule 3 | live
  2. moving the pre-pivot corpus into a new form | "A canonical register of every artifact category in the pre-pivot corpus, classified by survival disposition" | governance/migration-survival.md:32 | authority: CO-0007 | superseded (still CANONICAL by its own header)
  3. same, per parameter | "when the first parameter migration cohort completes in C3" | governance/workplan-adoption.md:56 | authority: CO-0007 | superseded
- self-flagged: no
- confusion risk: medium | "Migration Survival Register" is read as a DB-migration document; its "SURVIVES_AS_IS" refers to corpus content.
- confidence: high

### TOKEN: specification   (variants: specifications, Part 4 item specifications, spec-db, spec_value_probes)
- type: retired-live
- senses:
  1. the determination row | "specifications: \"The determinations: for one parameter and one lens, the answer, its evidence marker and its state.\"" | governance/owner-browser.yaml:89 | authority: owner 2026-08-26; migration 071 | live
  2. markdown item specs of the pre-pivot book | "| Part 4 item specifications (~92 items) | SUPERSEDED |" | governance/migration-survival.md:91 | authority: CO-0007 | superseded
  3. BPC numerical specification value | "Any BPC item asserting a numerical specification value ... must run the PMP walk" | governance/project-instructions-v10_14.md:122 | authority: PI rule #8 | live (deployed PI; writes `items.pmp_*`, a dropped table, at :124)
- self-flagged: no
- confusion risk: medium | the deployed PI instructs writes to `items.pmp_*` columns of a table that no longer exists.
- confidence: high | seed `specification` exists; this slice adds senses 2–3.

### TOKEN: item   (variants: BPC item, item codes, Item V, items, item's discussion)
- type: retired-live
- senses:
  1. deleted render container | "The old item layer used to provide containers for that, and was deleted" | governance/owner-browser.yaml:575 | authority: owner 2026-09-01 | retired
  2. still used for a determination's discussion | "the T1 figure stated and the T2 dispute noted in the item's discussion" | governance/owner-browser.yaml:332 | authority: OR-6c | live
  3. a ratification-package section | "Item V of RATIFICATION-PACKAGE-2026-07-12 normalized \"Mode P/S\"" | governance/retired-vocabulary.yaml:719-720 | authority: ratification 2026-07-13 | live (as a reference)
  4. entity-type code vs item code | "`E-08` is simultaneously the Item ENTITY TYPE (retired spelling) and Corridor Clear Width, a live `items.item_code`" | governance/retired-vocabulary.yaml:975-977 | authority: DR-2026-07-21 §4 | superseded (items dropped; "live" is false)
- self-flagged: yes (retired-vocabulary.yaml:975)
- confusion risk: medium | owner-browser's prompts still say "the item" for a parameter's determination, which the owner deleted as a container.
- confidence: high | seed `item` exists; this slice adds senses 2–4.

### TOKEN: UNVERIFIED-1   (variants: VERIFIED-1, UNVERIFIED-2, VERIFIED-2)
- type: retired-live
- senses:
  1. retired verification value | "token: UNVERIFIED-1 ... retired_by: \"DR-2026-08-04 (D-0157), executed by migration data_20260804164915\"" | governance/retired-vocabulary.yaml:389-392 | authority: D-0157 | retired
  2. still an admission predicate in the deployed PI | "`verification_status ∈ {VERIFIED, UNVERIFIED-1}`" | governance/project-instructions-v10_14.md:112 and :146 | authority: PI v10.14 | live (deployed)
- self-flagged: yes | RV-003 note says the PI is "deliberately NOT exempted and deliberately NOT edited" (governance/retired-vocabulary.yaml:257); but the PI is absent from RV-012's exempt list, so this check fires on it too.
- confusion risk: high | a predicate on a value the CHECK no longer admits matches nothing, so a gate written from the PI passes no source.
- confidence: high

### TOKEN: CLOSED-DELETED / CLOSED-* gap statuses
- type: scope-drift
- senses:
  1. a verification_status value | "Sources with `verification_status ∈ {UNVERIFIED-CLOSED, CLOSED-DELETED}` excluded." | governance/project-instructions-v10_14.md:146 | authority: PI v10.14 | retired (CHECK admits VERIFIED/UNVERIFIED only)
  2. gap closure values named in PI | "before status changes to CLOSED-FIXED or CLOSED-RESOLVED" | governance/project-instructions-v10_14.md:116 | authority: PI rule #7 | live (live gaps hold CLOSED-DECIDED, CLOSED-DUPLICATE, CLOSED-FIXED, OPEN; no CLOSED-RESOLVED)
  3. bare CLOSED in the contract | "before status CLOSED" | governance/pipeline-contract.yaml:112 | authority: contract | live (CHECK is `status LIKE 'CLOSED%'`)
- self-flagged: no
- confusion risk: medium | the three texts name three different closure vocabularies for one column.
- confidence: high | live distinct values read from `gaps`.

### TOKEN: PROVISIONAL / OPEN / SUPERSEDED / WITHDRAWN   (status words in several vocabularies)
- type: key-collision
- senses:
  1. retired decision/conflict status | "WITHDRAWN->RETIRED, PROVISIONAL->PROPOSED, OPEN->ACTIVE." | governance/retired-vocabulary.yaml:823-824 | authority: owner 2026-08-14; migration 058 | retired
  2. other live vocabularies using the same words | "OPEN verification_disposition is literally OPEN|CLOSED (D-0157)" | governance/retired-vocabulary.yaml:846 | authority: schema CHECKs | live
  3. document status | "**Issued (PROVISIONAL):** 2026-05-01 04:30" | governance/migration-survival.md:6 | authority: none | superseded
  4. disposition category | "| **OPEN** | Disposition cannot be determined yet" | governance/migration-survival.md:64 | authority: CO-0007 | superseded
  5. SUPERSEDED restored, not retired | "the status value itself was restored on 2026-08-15, so the word is not retired in ANY sense." | governance/retired-vocabulary.yaml:851-852 | authority: owner; migration 060 | live
  6. cell state lower-case `provisional`, and slugs.status PROVISIONAL | "such cells stay `provisional`" | governance/pipeline-contract.yaml:303 | authority: CHECK `specifications.state`; CHECK `slugs.status` | live
- self-flagged: yes | "Each word is load-bearing elsewhere in this repo under a DIFFERENT vocabulary that nobody retired" governance/retired-vocabulary.yaml:835-837
- confusion risk: medium | upper/lower-case `PROVISIONAL`/`provisional` are different vocabularies (slugs vs determinations).
- confidence: high

### TOKEN: cross-population
- type: retired-live
- senses:
  1. retired term | "the token is retired by CO-0003 (\"use co-occurring disability or multi-population\")" | governance/retired-vocabulary.yaml:984-985 | authority: CO-0003 | retired
  2. live use in the deployed PI | "Per-population worst-case user (no inline cross-population arbitration)" | governance/project-instructions-v10_14.md:133 | authority: PI rule #9 | live
- self-flagged: yes | "The rule is contradicted by its own authority." governance/retired-vocabulary.yaml:988-989
- confusion risk: medium | a live skill is named `cross-population-conflict-mapper`, so the retired token is also a skill id.
- confidence: high

### TOKEN: audit.yml   (variants: research-contract.yml)
- type: retired-live
- senses:
  1. retired workflow | "retired_by: \"2026-08-01 workflow consolidation (8 workflows -> 4)\"" | governance/retired-vocabulary.yaml:220 | authority: 2026-08-01 consolidation | retired
  2. live in the deployed PI as a blocking job | "`.github/workflows/audit.yml` — 3 blocking checks" | governance/project-instructions-v10_14.md:79 | authority: PI v10.14 | live (deployed)
- self-flagged: yes | "governance/project-instructions-v10_14.md names the retired workflow five times." governance/retired-vocabulary.yaml:252-253
- confusion risk: medium | a claude.ai session is pointed at a file that does not exist.
- confidence: high

### TOKEN: layer   (variants: Layer 0–4, layer-N, item layer, synthesis layer, file layer, PI layer)
- type: homonym
- senses (slice evidence only; seed exists):
  1. the two layers that spelled one state differently (file vs DB) | "the two layers spelled the same state differently, which is the divergence the ruling closed." | governance/retired-vocabulary.yaml:744-746 | authority: RV-024 | live
  2. BPC synthesis prose layer | "the synthesis layer is retired" | governance/migration-survival.md:61 | authority: CO-0007 | superseded
  3. where a fix belongs (hook, skill, PI) | "The fix belongs at the hook + skill-update layer, not at the PI layer." | governance/citation-mining-protocol-memo-2026-05-11.md:74 | authority: none | superseded
  4. layer ownership in architecture v2.3 | "Architecture wins on architectural rules (layer ownership, enforcement spectrum, where things belong)" | architecture/project-architecture-guidebook-v2.3.md:113 | authority: architecture v2.3 | live
- self-flagged: no
- confusion risk: low | none of these is the owner's Layer 0–4.
- confidence: medium

### TOKEN: entry   (variants: entry:, entries:, ledger entry, Entry format)
- type: homonym
- senses:
  1. stage entry condition | "entry:\n  - an OPEN gap or a parameter lacking sufficient evidence" | governance/pipeline-contract.yaml:106-107 | authority: contract | live
  2. retired-vocabulary register item | "entries:\n\n  - id: RV-001" | governance/retired-vocabulary.yaml:164-166 | authority: registry | live
  3. a dated ledger record | "is not a ruling until the ledger entry that quotes it is written" | governance/owner-browser.yaml:28 | authority: CLAUDE.md rule 0 | live
  4. an adherence-log block | "**Entry format (≤10 lines per entry):**" | governance/userPreferences-v6.2-deltas.md:31 | authority: userPreferences v6.2 | live
- self-flagged: no
- confusion risk: low | context separates them.
- confidence: high

### TOKEN: re_entry   (variants: carrier_table, carrier_column, carrier_value, from_stage)
- type: scope-drift
- senses:
  1. backward edge into an earlier stage, carried by a cell | "re_entry:\n  - id: base-from-research-attested-form\n    from_stage: research" | governance/pipeline-contract.yaml:97-99 | authority: TD §3; OD-18 | live
  2. one carrier listed as re-entering two different stages with identical text | "id: evidence-from-specification-skim ... carrier_value: skim" and "id: judgment-from-specification-skim ... carrier_value: skim" | governance/pipeline-contract.yaml:177-182 and :267-272 | authority: REQ-037/038 | live
- self-flagged: no
- confusion risk: low | a skimmed extraction re-enters both evidence and judgment with the same `when:` text; which stage owes the re-read is not stated.
- confidence: medium

### TOKEN: criterion   (variants: criteria:, basis <stage>/<criterion>, done criteria, acceptance criteria)
- type: homonym
- senses:
  1. contract criterion (id + text) | "criteria:\n  - id: base-schema-validates\n    kind: integrity\n    criterion: Every base vocabulary validates" | governance/pipeline-contract.yaml:25-28 | authority: contract | live
  2. registry ref to sense 1 | "The registry encodes stage-qualified `basis: <stage>/<criterion>` refs" | CLAUDE.md:76-77 | authority: selftest C7 | live
  3. workplan done-criteria | "## Stage 0 done criteria — final" | governance/workplan-adoption.md:86 | authority: CO-0007 | superseded
- self-flagged: no
- confusion risk: low | `cross_stage:` entries carry `criterion:` with no `kind:`, so "a criterion" has two shapes in one file.
- confidence: high

### TOKEN: selftest   (variants: --selftest, no_floor kind selftest)
- type: homonym
- senses:
  1. no_floor kind: the subject is the check's own fixtures | "selftest:\n    asserts_empty: false\n    description: The subject is the check's own fixtures." | governance/check-registry.yaml:89-91 | authority: registry | live
  2. run_checks.py's registry self-check (C1…C9) | "`run_checks.py --selftest` C7 for registry basis refs." | CLAUDE.md:110 | authority: run_checks.py | live
- self-flagged: yes | "A corpus check mislabelled `selftest` escapes the falsification test" governance/check-registry.yaml:65-66
- confusion risk: low | "the selftest" before a PR (CLAUDE.md §1) is sense 2, not the many `*_selftest` checks.
- confidence: high

### TOKEN: enforcer   (variants: enforcer:)
- type: key-collision
- senses:
  1. the script enforcing the contract | "enforcer: scripts/audit/research_batch_dod.py" | governance/research-contract.yaml:47 | authority: DR-2026-08-01 | live
  2. a predicate id inside that script | "enforcer: R1" | governance/research-contract.yaml:66 | authority: same | live
- self-flagged: no
- confusion risk: low | the same key holds a path at file level and a rule id at rule level.
- confidence: high

### TOKEN: target   (variants: target_tier, target_scope, target_evidence_type, target_parameter_id, target population)
- type: homonym
- senses:
  1. what a search sought | "A target is what a search sought, not how a source was filed" | governance/research-contract.yaml:136 | authority: R5 resolution (WP12 I4) | live
  2. a parameter's served population | "the most-constrained user in the parameter's target population" | governance/project-instructions-v10_14.md:41 | authority: PI terminology | live (deployed)
- self-flagged: yes (sense 1)
- confusion risk: low | a search's `target_*` is not a claim about the source.
- confidence: high

### TOKEN: synonym pair grey / T3
- not reported: single usage in slice.

---

## Examined, one stable meaning
carrier, carrier_table, carrier_column, carrier_value, quarantine, no_floor, min_items, floor_basis, cost, compares, record-artefact, requires_session, session_pointer, exempt_paths, match (identifier/literal/phrase), severity (broken/stale-pointer/doctrine), admission test, mention vs use, screen, yield, hook (SessionStart payload), footer, resolution (research-contract field), anchor (contract field), spine, judged_by, disputed, glossary (owner-browser), words, queue, why_yours, blocks, answered, resolved_under_delegation, verb, ledger, determination, parameter (as used in slice), observation, adjudication (term), catalogue (source_scans mode / terms.catalogue), bucket, disposition (search_candidates), origin, deferred_reason, findings_note, RC1–RC6, Change Order, proposal-of-record, outcome banner, BPC, PMP, 9-step rule, attestation, adherence log, verdict (adherence: CLEAN/DEVIATION-LOGGED/NON-COMPLIANT), DG-REVIEW/DG-NON, D-OP

## Undefined in slice
- `gates:` (owner-browser decision field) — used, never defined
- contract criterion `kind:` values `integrity` and `completeness` — used, never defined
- registry `kinds:` values `docs` and `code` — used on checks, absent from `kinds:`
- "Mode-3 mechanical battery" — used, membership never defined
- `hygiene` and `unattributed` as registry basis values — used, never defined
- "the registry's `broken` status" (retired-vocabulary.yaml:207) — no `status` field exists on registry checks
- `evidence_sources.scope` values (high_control … intrinsic) — DB only
- TD, B7–B13, REQ-NNN, OD-18 (contract re_entry references)
- "Day-7 gate" (check-registry.yaml:797)
- LED-NNN (ledger entry ids)
- RULINGS R-n register

## Not read
- [SKIPPED: governance/context-map.yaml: generated; excluded by assignment]
- [SKIPPED: governance/project-instructions-v10_7.md through v10_13.md: superseded PI snapshots; excluded by assignment]
- [SKIPPED: governance/armature_*.md: excluded by assignment]
- All 20 assigned files were read in full. Outside the slice, only these lines were read for corroboration: CLAUDE.md (in context), architecture/project-architecture-guidebook-v2.3.md:58-74, scripts/run_checks.py (grep for LEVELS and kinds), the seed file's section headings and §2, and `git grep` hits for OD-10, OD-17, R17, RULINGS and cross_stage.
