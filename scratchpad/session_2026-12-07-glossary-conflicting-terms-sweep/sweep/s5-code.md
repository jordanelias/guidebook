# s5-code: code help strings, docstrings, schema DDL and migration headers

Slice: help/description/epilog/choices/error/docstring strings of scripts/db.py, dbcore.py, assess/assess_cell.py,
research/retrieval_log.py, research/emit_batch_sql.py, emit_data_migration.py, migrate_db.py, run_checks.py,
preserve_transcripts.py (ast-extracted, read in full); every table and view `sql` in sqlite_master of
data/guidebook.db (user_version 169, read-only); leading comment blocks of scripts/migrations/*.sql (partial: see
"Not read"). Citations "sqlite_master: <object>" mean the stored DDL of that object; the object is the authority.

### TOKEN: lens   (variants: lenses, lens column, adversarial lens, L1-existence..S4-sequence)
- type: homonym
- senses:
  1. determination lens (identity / ICF / access need) | "THE THREE LENSES (owner 2026-08-28, the medical lens deleted 2026-11-16; CHECK relaxed to \"at least one\" by D-0182)" | scripts/dbcore.py:1456; scripts/assess/assess_cell.py:224 | authority: owner ruling 2026-08-28, D-0182, owner 2026-11-16; sqlite_master: extraction_lens_links | live
  2. adversarial-review angle | "Close a pass once every lens is covered" | scripts/db.py:2035 (values 'L1-existence'..'S4-sequence' in the CHECK) | authority: sqlite_master: adversarial_findings.lens; migration 118_adversarial_lens_sequence | live
  3. stale four-lens count, same sense 1 | "absence in a lens is fine, absence in all four is not" | scripts/db.py:12006; also "these four columns are held NULL" in sqlite_master: source_value_extractions, whose same DDL says "THE THREE LENSES"; "Not an FK set like specifications' four" in sqlite_master: determination_gates | authority: none (pre-138 text) | superseded by migration 138_drop_medical_lens
  4. pilot history | "four slots to pilot-6, three from pilot-7" | scripts/assess/assess_cell.py:1255 | authority: none | retired (historical)
- self-flagged: no
- confusion risk: high | `lens` is a column name in two unrelated tables (adversarial_findings vs the lens links), and one DDL states both three and four lenses.
- confidence: high | every quote read in place; the three-vs-four drift sits inside one stored object.

### TOKEN: cell   (variants: cells, cell_state, cell_status, "pending cell", "cell of the cube")
- type: homonym
- senses:
  1. determination cell, parameter x lens(es) | "A gap the assessment engine files for a pending cell" | scripts/db.py:335; "so its cell can be determined again" scripts/db.py:2191 | authority: owner 2026-08-26/2026-08-28 key, D-0182 | live
  2. cell_status reading tuple, parameter x lens x jurisdiction x language | "For a parameter, and optionally a lens, a jurisdiction and a language" | scripts/db.py:1318 | authority: none | live
  3. reading cell, source x parameter | "a deferral stands iff its cell is, now, owed" | scripts/migrations/142_deferred_acts_standing_by_cell.sql header l.19 | authority: sqlite_master: v_reading_owed, v_deferred_acts | live
  4. search cell | "deliberate no-search for this cell" | sqlite_master: search_executions (deferred_reason comment) | authority: none | live
  5. a table cell, one column value | "a reopening NULLs the four cells with the status" | scripts/db.py:440; "Ask for a translation of one cell (a pointer, never a copy)" scripts/db.py:3653 | authority: owner 2026-11-06 one value per cell | live
  6. identity x need x ICF triple | "A cell of the cube has three coordinates." | scripts/migrations/165_identity_need_icf.sql header l.12 | authority: owner 2026-11-20; sqlite_master: identity_need_icf | live
  7. view alias for a state column | "ecs.state AS cell_state" | sqlite_master: v_item_provenance, v_source_reach_all | authority: schema object | live
- self-flagged: no
- confusion risk: high | `cell` names at least six different keys, and the translations verbs use the plain table-cell sense right beside the determination-cell sense.
- confidence: high | all read in place.

### TOKEN: superseded   (variants: supersede, SUPERSEDED, superseded_by, superseded_by_ref_id, supersession)
- type: homonym
- senses:
  1. duplicate identity (one source entered twice) | "Mark an admitted source SUPERSEDED BY another (a mirror, a DOI-less re-entry)" | scripts/db.py:2166 | authority: sqlite_master: evidence_sources.superseded_by_ref_id | live
  2. newer, better evidence | "Record a per-anchor-source supersession outcome" | scripts/db.py:3562 (outcome 'superseded_by') | authority: sqlite_master: supersession_check | live
  3. processing block | processing_blocked_reason 'superseded' ("superseded by another source") | sqlite_master: evidence_sources | authority: schema CHECK | live
  4. record lifecycle status | status 'SUPERSEDED' on decisions, conflicts, research_code_leads | sqlite_master: those tables; scripts/migrations/060_restore_superseded_status.sql | authority: schema CHECK | live
  5. successor pointer on base and determinations | superseded_by_specification_id, superseded_by_translation_id, superseded_by_identity, superseded_by_need | sqlite_master: specifications, translations, base_taxonomy_identity | authority: schema | live
  6. no re-determination path | "revisiting a determined cell needs a supersede design first" | scripts/assess/assess_cell.py:2646, against "retire in place, never hard-delete" scripts/assess/assess_cell.py:2189 and superseded_by_specification_id (migration 083) | authority: owner 2026-09-16 | stale error text
- self-flagged: no
- confusion risk: high | sense 1 (same work) and sense 2 (better work) are opposite claims, and a reader of `superseded` on a source cannot tell which one is meant without the table.
- confidence: high | read in place.

### TOKEN: current session   (variants: current_session(), CURRENT, LATEST)
- type: key-collision
- senses:
  1. the session running now | "names the session running NOW" | scripts/run_checks.py:87 (scratchpad/CURRENT) | authority: CLAUDE.md section 7 | live
  2. the previous session's continuity pointer | "Kept for callers that mean 'where did work stop'" | scripts/run_checks.py:198, def current_session() at :197 reading DEFAULT_SESSION_POINTER = "LATEST" (:93) | authority: none | live
- self-flagged: yes ("Kept for callers that mean 'where did work stop'", scripts/run_checks.py:198)
- confusion risk: high | a function named current_session returns the previous session, which is the scope-to-zero failure CLAUDE.md section 7 describes.
- confidence: high | read in place.

### TOKEN: catalogue   (variants: catalogue_version, mode 'catalogue', PERMITTED catalogue, terms.catalogue)
- type: homonym
- senses:
  1. a permitted external vocabulary file | "The catalogue value IS the file path" | scripts/db.py:9417; "Mint a term from a PERMITTED catalogue" scripts/db.py:2578 | authority: sqlite_master: terms.catalogue CHECK; migration 104 | live
  2. the parameter list up to a version | "catalogue: every active parameter up to the computed" | scripts/db.py:2443; "\"catalogue version N\" means \"parameters 1..N, those active at the time\"" migration 103 header l.16 | authority: sqlite_master: source_scans.mode | live
- self-flagged: no
- confusion risk: high | `record-scan --mode catalogue` and `mint-term-from-catalogue` use one word for the parameter list and for an outside file of terms.
- confidence: high | read in place.

### TOKEN: ledger   (variants: ledgered, ledger entry, v_scan_ledger, data_migrations ledger, resolution_kind 'ledger')
- type: homonym
- senses:
  1. owner-rulings file references/project-standards.md | "exactly once in the ledger's SUBSTANTIVE prose" | scripts/db.py:5978; resolution_kind 'ledger' = "references/project-standards.md :: \"<verbatim quote>\"" migration 163 header l.8 | authority: sqlite_master: gaps.resolution_kind | live
  2. derived reading ledger | "The ledger decides which still holds" | scripts/db.py:9725 | authority: sqlite_master: v_scan_ledger | live
  3. append-to-notes verb | "any move is allowed and ledgered" | scripts/db.py:1889; "LEDGERED onto the row" scripts/db.py:2225 | authority: none | live
  4. applied-migrations table | "its `data_migrations` ledger row" | scripts/migrate_db.py:116 | authority: sqlite_master: data_migrations | live
- self-flagged: no
- confusion risk: medium | "the ledger" without a qualifier can mean the owner's rulings or the scan ledger, both cited as authority by refusals.
- confidence: high | read in place.

### TOKEN: tombstone   (variants: tombstones, RETIRED-tombstone)
- type: homonym
- senses:
  1. superseded source | "Refuse to file new work against a SUPERSEDED source (a tombstone)" | scripts/db.py:13512; "a tombstone is never read again" scripts/db.py:7018 | authority: sqlite_master: v_scan_ledger | live
  2. retired lead | "RETIRED leads are tombstones" | scripts/db.py:4824 | authority: sqlite_master: source_locators.status | live
  3. empty kept table or writer-retired column | "It survives as an EMPTY tombstone" | migration 062 header l.32; "in the schema as tombstones" migration 063 header l.45 | authority: none | retired objects
  4. retired identifier that is never reissued | "the tombstone meaning migration 076 built it for" | migration 082 header l.44 | authority: migration 076_never_reuse_identifiers | live
- self-flagged: no
- confusion risk: medium | a tombstone source (sense 1) is a duplicate, while a tombstone lead (sense 2) is dead, so "never read again" does not transfer.
- confidence: high | read in place.

### TOKEN: anchor   (variants: anchors, anchoring, NON-ANCHORING, anchor_tier, file_anchor)
- type: homonym
- senses:
  1. source being cited-mined | "Why this anchor was NOT mined" | scripts/db.py:1753 | authority: sqlite_master: citation_mining | live
  2. source checked for supersession | "per-anchor-source supersession outcome" | scripts/db.py:3562 | authority: sqlite_master: supersession_check.anchor_tier | live
  3. tier permission to ground a value | "never NON-ANCHORING/DISCOUNTED" | scripts/assess/assess_cell.py:1170 | authority: governance/tier-system.md section 1.7 | live
  4. lead anchor, a ref with no evidence row | "a lead anchor" | sqlite_master: v_deferred_acts | authority: schema object | live
  5. verbatim locator text | "verbatim anchor" (claim_text) | sqlite_master: source_value_extractions | authority: schema | live
- self-flagged: no
- confusion risk: medium | "anchor source" in mining means any confirmed T1-T2 source, while assess_cell's anchoring is a tier verdict.
- confidence: medium | the v_deferred_acts and claim_text phrasings were matched by substring only.

### TOKEN: base   (seed; new senses in slice)
- type: homonym
- senses:
  1. the base stage (vocabularies) | "base-vocabulary admission" | scripts/db.py:9979 | authority: governance/pipeline-contract.yaml stages | live
  2. derivation input role | "the starting figure the derived value is computed from" | sqlite_master: extraction_relations (input_role 'base') | authority: schema CHECK | live
  3. alias route | "the form a source uses, verbatim" (base route versus observation and seed routes) | scripts/db.py:2241 | authority: none | live
  4. git diff base | "a registered cmd may name `@BASE@`" | scripts/run_checks.py:36 | authority: none | live
  5. the whole database, owner's word | "the base has to record all the translation work" | scripts/db.py:14678 | authority: owner quote | live
- self-flagged: no
- confusion risk: medium | sense 2 and sense 3 are new against the seed; an alias "base route" is a judgment-side act, not a base-stage write.
- confidence: high | read in place.

### TOKEN: owed   (variants: owes, v_reading_owed, cell_status owed)
- type: homonym
- senses:
  1. language x jurisdiction research scope | "The ONE home of 'what is owed'" | sqlite_master: v_research_scope | authority: OR-8 | live
  2. source x parameter reading | "Record that a source's reading is owed" | scripts/db.py:2472 | authority: sqlite_master: v_reading_owed | live
  3. translation | "The cells owed an English translation" | scripts/db.py:14676 | authority: owner quote | live
- self-flagged: no
- confusion risk: medium | v_research_scope calls itself the ONE home of "owed" while a second view holds another "owed".
- confidence: high | read in place.

### TOKEN: scope   (variants: scope_status, text_scope, target_scope, out-of-scope, in scope, scope_note)
- type: homonym
- senses:
  1. study-design scope of a source | "Every other type takes 'intrinsic'" | scripts/db.py:3436 | authority: sqlite_master: evidence_sources.scope | live
  2. reading coverage | text_scope full/partial/fragment/abstract | sqlite_master: source_scans | authority: schema CHECK | live
  3. research scope (lang x jur) | scope_status | sqlite_master: lang_jur_map, v_research_scope | authority: OR-8 | live
  4. source not superseded | "source in scope" = superseded_by_ref_id IS NULL | sqlite_master: v_scan_ledger | authority: schema | live
  5. topical relevance | 'out-of-scope', OUT-OF-SCOPE | sqlite_master: evidence_sources.processing_blocked_reason, search_candidates | authority: schema CHECK | live
  6. a standard's scope clause | "(its scope, application or purpose clause)" | scripts/db.py:11841 | authority: none | live
- self-flagged: no
- confusion risk: high | `scope` on evidence_sources is a tier input, while "in scope" in the ledger means "not superseded"; neither is the research scope.
- confidence: high | read in place.

### TOKEN: stated   (variants: state 'stated', extraction_relations.stated, STATED-ABSENT)
- type: homonym
- senses:
  1. determination state | specifications.state 'stated' | sqlite_master: specifications | authority: CLAUDE.md section 6 cell states | live
  2. explicitness of a referent | "HOW EXPLICITLY THE SOURCE ITSELF NAMES THE REFERENT" | sqlite_master: extraction_relations.stated ('named','unnamed','inferred') | authority: schema | live
  3. owner-accepted triple | "Only the review verb ... sets `stated`" | migration 165 header l.19-20 | authority: sqlite_master: identity_need_icf | live
  4. ledger status | 'STATED-ABSENT' | sqlite_master: v_scan_ledger | authority: schema | live
- self-flagged: no
- confusion risk: medium | a column named `stated` whose values are not 'stated' sits in the same judgment stage as the cell state.
- confidence: high | read in place.

### TOKEN: attestation   (variants: attest, co1-attestation, attestations/<slug>.json)
- type: homonym
- senses:
  1. where an alias's form came from | term_aliases.attestation ('instrument','other_source','owner_supplied','model_seed','unrecorded') | sqlite_master: term_aliases; migration 130 | authority: schema | live
  2. Co-1 verification route | verification_method 'co1-attestation' | sqlite_master: evidence_sources | authority: DR 3.1 | live
  3. citing-document evidence of existence | "AUTHOR-TITLE-ONLY if only single-source" | scripts/db.py:3468 | authority: none | live
  4. the derivation sha | "EXACTLY the change that must move the attestation" | scripts/assess/assess_cell.py:1009; "THE ATTESTATION BLIND SPOT. `derivation_sha`" migration 075 header l.19 | authority: none | live
  5. synthesis-path JSON | attestations/<slug>.json | CLAUDE.md rule 2 | authority: schemas/attestation.schema.json | live
- self-flagged: no
- confusion risk: medium | sense 4 calls a hash an attestation, which collides with rule 2's attestation file.
- confidence: high | read in place.

### TOKEN: promote   (variants: PROMOTED, promoted_to_rdc_id)
- type: homonym
- senses:
  1. lead becomes evidence | source_locators 'PROMOTED' | sqlite_master: source_locators | authority: schema CHECK | live
  2. alias row upgraded | "PROMOTES that row in place" | scripts/db.py:9123 | authority: none | live
  3. term becomes parameter | "Promote an adjudicated term into base_parameters" | scripts/db.py:2297 | authority: none | live
  4. connection moved to synthesis | promoted_to_rdc_id | sqlite_master: connections | authority: schema | live
  5. rule moved from code to schema | "PROMOTED 2026-09-10 (register item Q4)" | scripts/assess/assess_cell.py:45 | authority: none | live
- self-flagged: no
- confusion risk: low | each sense is tied to a distinct verb or column.
- confidence: high.

### TOKEN: admit   (variants: admission, admitted, admission_ref)
- type: homonym
- senses:
  1. source admission | search_admissions, v_source_admission | sqlite_master | authority: R17 | live
  2. adding a code to base | "Admit a jurisdiction code" | scripts/db.py:2599; "base-vocabulary admission" scripts/db.py:9979 | authority: sqlite_master: base_jurisdictions.admission_ref | live
- self-flagged: no
- confusion risk: medium | admission_ref on base_jurisdictions is an owner-ruling pointer, not a search admission.
- confidence: high.

### TOKEN: pending   (seed; new evidence)
- type: homonym
- senses:
  1. cell state with nothing stated | "the pending-versus-never-read collision" | scripts/assess/assess_cell.py:807 | authority: CLAUDE.md section 6 | live
  2. proposed, not yet reviewed triple | "A session proposes a triple as `pending` (judged to apply)" | migration 165 header l.19 | authority: sqlite_master: identity_need_icf | live
- self-flagged: yes (scripts/assess/assess_cell.py:807)
- confusion risk: medium | new evidence for the seed: in identity_need_icf `pending` means "judged to apply, awaiting the owner", not "nothing states a value".
- confidence: high.

### TOKEN: linked   (variants: live_determinations_linked)
- type: scope-drift
- senses:
  1. an extraction of the parameter exists | "\"linked\" means \"an extraction of this parameter\", NOT \"read for this answer\"" | scripts/dbcore.py:1944 | authority: none | live
- self-flagged: yes (scripts/dbcore.py:1944)
- confusion risk: medium | the column name invites the reading the docstring forbids.
- confidence: high.

### TOKEN: gate   (variants: determination_gates, H4 gate, check gate)
- type: homonym
- senses:
  1. stored cap on a cell | "Raise an H4 gate" | scripts/db.py:2805 | authority: sqlite_master: determination_gates | live
  2. a registry check | "a gate that cannot examine does not pass" (run_checks) | scripts/run_checks.py | authority: governance/check-registry.yaml | live
- self-flagged: no
- confusion risk: low | context separates them.
- confidence: medium | run_checks phrasing not re-located by line.

### TOKEN: floor   (variants: code_floor_only, floored mean, no_floor, Opus floor)
- type: homonym
- senses:
  1. regulation-only determination | code_floor_only "iff T6-only" | sqlite_master: specifications | authority: schema | live
  2. integer floor of a mean | "the floor of the mean of its rows" | scripts/assess/assess_cell.py | authority: none | live
  3. lower bound of a value | "a floor: (v, None)" | scripts/assess/assess_cell.py (bound_on_scale) | authority: none | live
  4. minimum subject count of a check | min_items / no_floor | scripts/run_checks.py | authority: governance/check-registry.yaml | live
  5. model-class minimum | "Opus floor on best_practice_synthesis" | scripts/db.py | authority: DR-2026-06-10 | live
- self-flagged: no
- confusion risk: medium | "code floor" (a value from code) and "floor" (a bound) both describe values in specifications.
- confidence: medium | senses 2, 3, 5 cited by function, not line.

### TOKEN: derived   (variants: derive, derivation_sha, derivation_paths, figure_role 'derived')
- type: homonym
- senses:
  1. a figure computed from others | figure_role 'derived' | sqlite_master: source_value_extractions | authority: schema CHECK | live
  2. computed by the machine, not curated | rule 8 | CLAUDE.md rule 8 | authority: owner | live
  3. top-down/bottom-up handshake | derivation_paths 'dual','population_only','function_only' | migration 080 header l.23 | authority: sqlite_master: specifications | live
  4. retrieval-log derivation record | "a derived figure wearing a retrieved figure's clothes" | scripts/research/retrieval_log.py:318 | authority: none | live
- self-flagged: yes (scripts/research/retrieval_log.py:318)
- confusion risk: medium | derivation_paths is about evidence routes, not arithmetic derivation.
- confidence: high.

### TOKEN: backfill   (variants: back-fill, backfillable)
- type: homonym
- senses:
  1. search reconstructed after the fact | "1 = reconstructed after the fact" | scripts/db.py:3323 | authority: sqlite_master: search_executions.backfill | live
  2. a retrieval made now for an old source | "a retrieval made NOW" | scripts/research/retrieval_log.py:2396 | authority: none | live
  3. a targeted reading of an older source | "(a back-fill reading)" | sqlite_master: source_scans | authority: schema | live
  4. filling NULLs in a new column | "NO BACKFILL." | migration 162 header l.28 | authority: none | live
- self-flagged: no
- confusion risk: high | R8 forbids backfilling searches, while senses 2 and 3 are sanctioned acts under the same word.
- confidence: high.

### TOKEN: domain   (variants: terms.domain, conflicts.domain, alias_type 'DOMAIN')
- type: homonym
- senses:
  1. skill's prose label | "the skill's domain label for the parameter" | scripts/db.py:3517 | authority: sqlite_master: conflicts | live
  2. term class | NON_QUANTITY_DOMAINS "functional axes, populations, ..." | scripts/db.py:7896 | authority: dbcore | live
  3. alias usage type | alias_type 'DOMAIN' | sqlite_master: term_aliases | authority: schema CHECK | live
- self-flagged: no
- confusion risk: low | separate tables.
- confidence: high.

### TOKEN: jurisdiction code   (variants: GB, UK, ISO, INT, MULTI, es)
- type: key-collision
- senses:
  1. help example using GB | "e.g. GB, DE, ISO" | scripts/db.py:1857 | authority: none | live (stale against sense 2)
  2. UK as the project code, GB refused | "UK is the project's code" | scripts/db.py:2602 | authority: sqlite_master: base_jurisdictions CHECK NOT LIKE 'GB%' | live
  3. ISO vs INT meta-codes | "INT means the work spans jurisdictions without being one" | migration 129 header l.57-58 | authority: base_jurisdictions | live
  4. MULTI in economics | "ISO code or 'MULTI'" | sqlite_master: economics_entries | authority: none, no FK | live
  5. 'es' as Spain, also the Spanish language code | "names Spain" | scripts/dbcore.py:1745 | authority: none | live
- self-flagged: yes ("DISTINCT FROM ISO", migration 129 header l.57)
- confusion risk: high | a help string tells the operator to type a code the CHECK refuses, and MULTI/INT name one idea with two codes.
- confidence: high.

### TOKEN: language code case   (variants: EN, en)
- type: synonym-split
- senses:
  1. uppercase | "ISO 639-1, uppercase (EN, FR)" | scripts/db.py:3275 | authority: none | live
  2. lowercase in term_aliases | "observed_terms stores 'EN' and term_aliases stores 'en'" | scripts/db.py:8787 | authority: migration 132_language_fold | live
- self-flagged: yes ("stored values are mixed-case", scripts/db.py:14425)
- confusion risk: medium | a join without UPPER() silently misses rows.
- confidence: high.

### TOKEN: icf_code   (variants: ICF lens, d-code, b/d code)
- type: retired-live
- senses:
  1. stale: no ICF registry | "d-code registry to point at yet (080)" | scripts/db.py:2787 | authority: none | superseded by migration 081_icf_registry (base_icf)
  2. stale: no hierarchy | "holds no hierarchy" | scripts/db.py:11900 | authority: none | superseded by migration 167_icf_hierarchy
  3. help limits to b/d | "a real ICF b/d code" | scripts/db.py:1685 | authority: none | narrower than base_icf (b, d, e, s; migration 167 l.7)
- self-flagged: no
- confusion risk: medium | help text says something is impossible that the schema now does.
- confidence: high.

### TOKEN: population   (seed; new evidence)
- type: retired-live
- senses:
  1. argument name meaning identity_code | --population / --pop-a | scripts/db.py (population-ICF verbs acting on identity_icf_map) | authority: owner 2026-08-28 retiring population_code | live
  2. free-text study population | target_population "is NOT a carrier" | sqlite_master: evidence_population_match | authority: R13 | live
  3. old table name | "against `populations`" | scripts/db.py:12004 | authority: none | retired table
  4. derivation path | 'population_only' | sqlite_master: specifications.derivation_paths | authority: migration 080 | live
- self-flagged: no
- confusion risk: medium | the slice keeps the retired word on argument names for the identity lens.
- confidence: medium | argument names cited by verb, not line.

### TOKEN: PCS
- type: homonym
- senses:
  1. post-concussion syndrome | "its PCS is POST-CONCUSSION SYNDROME" | scripts/migrations/data_20260913060346_2026-09-13-derivation-handshake.sql:25 | authority: populations (057 baseline) | retired code
  2. post-COVID syndromes | "the auditor's PCS is POST-COVID SYNDROMES" | same file:26 | authority: functional-deficit-auditor | retired code (mapped to COM)
- self-flagged: yes ("'PCS' means two different conditions in two live documents", same file:33-34)
- confusion risk: high | filing by string would put long-COVID mappings under brain injury, a wrong population.
- confidence: high.

### TOKEN: confidence   (seed; new evidence)
- type: homonym
- senses:
  1. ratification of a mapping | access_need_icf.confidence ('confirmed','proposed') | migration 074 header l.49-50 | authority: schema | live
  2. predictive strength | "mapping_confidence IS NOT access_need_icf.confidence" | migration 074 header l.49 | authority: functional-taxonomy.md section 3.2 | retired with medical maps (138), still live on other maps
- self-flagged: yes (migration 074 header l.49-54)
- confusion risk: medium | adds a ratification sense to the seed.
- confidence: high.

### TOKEN: session column   (variants: created_by_session, session, executed_at)
- type: synonym-split
- senses:
  1. "The corpus spells that ONE role eight ways" | migration 085_column_vocabulary.sql header l.7 | authority: scripts/audit/column_vocabulary_audit.py | partly repaired; data_migrations.applied_by_session exempt (l.37-38)
- self-flagged: yes (same)
- confusion risk: low | repaired except the stated exemption.
- confidence: high.

### TOKEN: stage of observed_terms
- type: scope-drift
- senses:
  1. judgment | "141's header called observed_terms a judgment-stage table" | migration 142 header l.37 | authority: none | superseded
  2. evidence | "the stage map puts it in evidence" | migration 142 header l.38 | authority: governance/stage-map.yaml | live
- self-flagged: yes (migration 142 header l.37-38)
- confusion risk: low | corrected in place.
- confidence: high.

### TOKEN: WRITABLE_TABLES
- type: retired-live
- senses:
  1. "`dbcore.WRITABLE_TABLES` names it" | scripts/db.py:7887 | authority: CLAUDE.md rule 8 (replaced by dbcore.writable_tables(conn)) | retired, cited as live
- self-flagged: no
- confusion risk: low | docstring only.
- confidence: high.

### TOKEN: source_locators status vocabulary
- type: retired-live
- senses:
  1. docstring lists three values | "'REFERENCE-ONLY','PROMOTED','RETIRED'" | scripts/dbcore.py:1360 | authority: none | stale
  2. CHECK holds four, adding SCREENED-OUT | sqlite_master: source_locators; migration 082_locator_screened_out | authority: schema | live
- self-flagged: no
- confusion risk: low | the code reads the CHECK, so only prose is stale.
- confidence: high.

### TOKEN: tier "above"
- type: homonym
- senses:
  1. numerically higher, weaker evidence | "tier 4 or above" | scripts/db.py:1697 | authority: governance/tier-system.md | live
  2. the ladder metaphor where higher is stronger | "thereby INVERT THE LADDER." | scripts/db.py:10840 | authority: none | live
- self-flagged: no
- confusion risk: medium | "above" runs opposite to the ladder image used beside it.
- confidence: medium | inference from adjacent usage.

### TOKEN: crossing
- type: scope-drift
- senses:
  1. a stored map row between lenses | "never through a crossing map (D-0184)" | scripts/assess/assess_cell.py:270 | authority: D-0184 | live
  2. judgment's output linking terms to lenses | CLAUDE.md section 6 "The crossing is JUDGMENT's output" | authority: owner 2026-08-27 | live
- self-flagged: no
- confusion risk: medium | the engine refuses "crossing maps" while doctrine requires "the crossing".
- confidence: medium.

### TOKEN: ALL
- type: scope-drift
- senses:
  1. "`ALL` is not an identity (OD-31: 'ALL leaves the identity lens')" | scripts/db.py:11846 | authority: OD-31 | live
- self-flagged: yes (same)
- confusion risk: low.
- confidence: high.

### TOKEN: FDA
- type: homonym
- senses:
  1. functional-deficit-auditor (skill) | "an FDA UNLINKED on a structural absence" | scripts/db.py:10848 | authority: none | live
  2. "DB-vs-FDA dual definition" | scripts/migrations/057_baseline_2026-08-12.sql:5089 | authority: none | retired
- self-flagged: no
- confusion risk: low | expansion undefined in slice; collides only with the US agency outside the corpus.
- confidence: low | expansion inferred from the PCS header ("the auditor's").

## Examined, one stable meaning
exec_id, slug, ref_id, figure_role, comparator, quantity_kind, warrant, triple, disposition (per-table, distinct columns), proxy (match_grade PROXY vs rests_on_proxy_inference: same idea), conditioning, direction, grey, verified/reviewed (distinct but documented per column), band, marker, kind (new values only: v_deferred_acts kind, resolution_kind, translator_kind; context-bound), role (preserve_transcripts agent role, lang_jur_map role; context-bound), verdict (review-translation reviewed/rejected).

## Undefined in slice
FDA (expansion), OD-nn and T-nnn task ids, LED-nnn, RC3 normalisation, H4 (named, not defined), K01, pilot-6/pilot-7, OR-8 (cited, not stated), local_ref_id (per-slug label; batch 08 header shows it is not unique across passes).

## Not read
[SKIPPED: scripts/migrations/057-137 and 143-161 schema headers (/tmp scratch mig_schema_hdr.txt lines 1-3413, 3526-4011): read by signal-phrase grep and token grep with context only, not line by line; ~4,000 lines]
[SKIPPED: scripts/migrations/data_*.sql headers (207 files, boilerplate-stripped 1,775 lines): read by signal-phrase grep with context only]
[SKIPPED: implementation bodies of all nine scripts: out of slice unless a help string was unclear]
