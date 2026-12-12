# Slice s4a-architecture — architecture/ (12 files)

Reader: subagent, 2026-12-07. All 12 files read in full: conformance-schema-findings.md (119), consolidation-remediation-roadmap-2026-07-12.md (77), d0139-amendment-1.md (311), d0139-amendment-2.md (353), meta-scripts-spec.md (753), navigation-modes.md (333), page-templates.md (545), project-architecture-guidebook-v2.3.md (138), schema-reconciliation.md (356), schema-spec.md (1041), sqlite-data-layer.md (1170), storage-derivation.md (333).

Document status, used below as the default for each sense drawn from a file:
- **live**: conformance-schema-findings.md (2026-09-10), meta-scripts-spec.md (2026-09-10), project-architecture-guidebook-v2.3.md (no superseded banner; amended 2026-08-15; carries rule-0 clauses).
- **superseded in part** (banner 2026-11-15, T-001): navigation-modes.md, page-templates.md, both of which keep `Status: ACTIVE` below the banner.
- **historical**: schema-spec.md (`Governs schema work: NO`), sqlite-data-layer.md (DDL banner: "the 2026-05-05 DESIGN, not the live schema"; §10 retired), storage-derivation.md (PROVISIONAL 2026-05-02, never adopted as written).
- **unresolved**: schema-reconciliation.md (`Governs schema work: [OWNER-TO-DETERMINE]`, line 3).
- **unmarked**: d0139-amendment-1.md and d0139-amendment-2.md say `Status: ACTIVE` (line 6 each) and carry no currency header, yet amend schema-spec.md, which is `NO — historical record`. consolidation-remediation-roadmap is a proposal (line 5).

---

### TOKEN: layer   (variants: Layer 0–4, L0–L4, runtime layer, data layer, storage layer, rendering layer, query/index layer, Pydantic layer, item layer)
- type: homonym + scope-drift
- senses:
  1. runtime governance layer (three: preferences, PI, skills/hooks/CI) | "Three runtime layers govern Claude's behavior. Outer wins by default; layers override only with explicit named clauses." | architecture/project-architecture-guidebook-v2.3.md:14 | authority: none (v2.3 architecture) | live (no banner; not reconciled with the 2026-09-09 ruling)
  2. cross-cutting data layer beneath the three | "A cross-cutting **data layer** sits beneath all three: `data/guidebook.db` (canonical SQLite), schemas in `schemas/`, migrations" | architecture/project-architecture-guidebook-v2.3.md:24 | authority: none | live
  3. owner's five-layer recursion (L0 ensures L1, …) | "Layer 0 ensures Layer 1 works. Layer 1 ensures Layer 2 works. Layer 2 is the project's real stage work. Layer 3 is what that work produces." | architecture/conformance-schema-findings.md:15-16 | authority: owner 2026-09-09/2026-09-10 | live
  4. same, with L4 | "L0 ensures L1 works. L1 ensures L2 works. L2 is the project's real stage work. L3 is what that work produces. L4 is supplementary." | architecture/meta-scripts-spec.md:97-98 | authority: owner 2026-09-10 | live
  5. code-module section of db.py | "`# --- Storage layer (CRUD) ---`: `insert_*`, `update_*`, `get_by_id`, `delete_*` — no business logic" | architecture/sqlite-data-layer.md:507 | authority: none | historical
  6. rendering layer = workplan step B5 | "sentence-level marker enforcement is a B5 problem (rendering layer), not a B1 storage-form problem" | architecture/schema-spec.md:249 | authority: none | historical
  7. query code above the store | "The doctrine is satisfied by *a layer above the storage form*, not by the storage form." | architecture/storage-derivation.md:178 | authority: none | historical
  8. the Pydantic validator | "### 1.2 Pydantic layer … The Pydantic model is the programmatic interface to R1 — not a separate representation." | architecture/schema-reconciliation.md:37-39 | authority: none | unresolved
  9. item layer (deleted entity layer) | "the item layer was deleted on 2026-09-01 and a container that announces its answer biases every finding filed into it" | architecture/meta-scripts-spec.md:502-504 | authority: owner (CLAUDE.md §7) | live (retired object)
- self-flagged: no (the slice never notes that v2.3's "Layer" and the owner's "Layer N" differ; CLAUDE.md §3 flags only the retired pipeline-map "layer-N")
- confusion risk: high | v2.3 places CLAUDE.md-type rules (PI) as a "layer" in a three-tier stack while the owner's Layer 0 is CLAUDE.md and tools; reading "Layer 1" in v2.3 terms yields "user preferences", in owner terms "schema/architecture".
- confidence: high | both senses defined explicitly in live documents.

### TOKEN: stage   (variants: pipeline stage, design stage, design_stage, Stage B/C, Stage B2, C-stage, Stage-A, cross-stage, cross_stage, construction_stage, specialist_stage_scope.stage)
- type: homonym + key-collision
- senses:
  1. pipeline stage (seven-stage spine) | "The spine is `base -> research -> evidence -> judgment -> synthesis -> specification -> render`" | architecture/meta-scripts-spec.md:453 | authority: governance/pipeline-contract.yaml `stages:`; DR-2026-08-27 | live
  2. architectural design stage, vocabulary SD/DD/CD/RFO | "stage            TEXT NOT NULL,               -- SD, DD, CD, RFO" | architecture/d0139-amendment-2.md:174 | authority: D-SCHEMA-021 | historical/unmarked
  3. design stage, a different six-value vocabulary | "design_stage     TEXT NOT NULL                        -- 'pre-design','schematic','DD','CD','RFO','post-occupancy'" | architecture/schema-spec.md:236 | authority: D-0139 | historical
  4. workplan programme stage (B1–B5, C0–C1) | "versioning operations are concentrated in Stage C and at edition transitions" | architecture/storage-derivation.md:200 | authority: workplan v3 | historical
  5. workplan sub-stage | "the database build step in CI are produced in **Stage B2** (workplan v3 §B2)" | architecture/storage-derivation.md:301 | authority: workplan v3 | historical
  6. launch phase id | "phase_id             TEXT PRIMARY KEY                 -- e.g. \"Stage-A\", \"Pre-launch\"" | architecture/schema-spec.md:588 | authority: A9 | historical
  7. "cross-stage" = across workplan stages | "— workplan v3 §Cross-stage requirements (S-01)" | architecture/storage-derivation.md:61 | authority: workplan v3 | historical
  8. `cross_stage` = contract criteria spanning pipeline stages | "all 5 cross_stage criteria do declare one … `cross_stage/attestation-doctrine-binding` declares a check yet is claimed by none" | architecture/meta-scripts-spec.md:310 | authority: governance/pipeline-contract.yaml | live
  9. construction stage (room DAR provision) | "construction_stage TEXT," | architecture/d0139-amendment-2.md:110 | authority: D-SCHEMA-020 | historical
- self-flagged: no
- confusion risk: high | a render page grouped "by stage" (navigation-modes.md:176 "Design stage sequence (SD → DD → CD → RFO)") and `--stage` (meta-scripts-spec.md:148) share the bare word; the two design-stage vocabularies also disagree with each other.
- confidence: high | all quoted verbatim; `design_stage` appears in 47 tracked files (git grep).

### TOKEN: mode   (variants: navigation mode, spec mode, question mode, design mode, design_mode, Person Mode, Mode S, Mode P, reading mode, query mode, teaching mode, audience-priority navigation modes)
- type: homonym + scope-drift + retired-live
- senses:
  1. navigation/rendering mode, two values spec | question | "The guidebook renders the same specification data in two modes. Mode affects section ordering and heading language on specification pages only." | architecture/navigation-modes.md:29 | authority: D-NAV-002 | superseded in part
  2. design mode, three values universal | population_based | person_specific | "design_mode      TEXT NOT NULL CHECK (design_mode IN ('universal','population_based','person_specific'))" | architecture/d0139-amendment-1.md:104 | authority: D-0139 Amendment 1 | unmarked
  3. design mode named "Person Mode" | "**Person Mode is an expansion, not a fallback.** Language frames Person Mode as \"resolves to the person's own needs\"" | architecture/navigation-modes.md:304 | authority: D-NAV-012 | superseded in part
  4. retired spelling "Mode S" still rendered as a page section and a column | "| 8 | Mode S trigger | `c.mode_s_trigger`, `c.mitigation` | Trigger + mitigation prose |  [RETIRED-VOCAB-OK]" | architecture/page-templates.md:265 | authority: governance/retired-vocabulary.yaml (token `Mode S`, replacement "Person Mode") | retired, live on surface under exemption
  5. "navigation modes" = four audience-priority query modes (not spec/question) | "Indexes are specified above on columns used in WHERE clauses for the audience-priority navigation modes" (information-finding, decision-frame, representation-checking, questions-led) | architecture/schema-spec.md:800-804 | authority: B1 criteria C-7.1–C-7.4 | historical
  6. "reading modes" beside audience lenses | "Reading modes and audience lenses change which facets are *expanded by default* and the framing headline — **never** the facet set" | architecture/page-templates.md:98-100 | authority: D-TMPL-015 | superseded in part
  7. query/teaching mode | "Question entity for the questions-led teaching mode (DC-6)" | architecture/schema-spec.md:701 | authority: none | historical
- self-flagged: partly — `[RETIRED-VOCAB-OK]` marks the Mode S rows (navigation-modes.md:187,323; page-templates.md:265)
- confusion risk: high | "question mode" (a page view) and "Person Mode" (a design scale) are both "modes" on the same page; schema-spec's "navigation modes" names four modes that navigation-modes.md does not have.
- confidence: high

### TOKEN: design mode / design scale   (variants: tier_0/tier_1/tier_2, "tier values (universal/population/person)", universal/population/person, Universal Mode)
- type: synonym-split + retired-live
- senses:
  1. renamed from tier_N | "Reflect DesignMode rename (universal/population/person instead of tier_0/tier_1/tier_2)" | architecture/schema-reconciliation.md:339 | authority: none | unresolved
  2. still called "tier values" in the same file | "| D-SCHEMA-005 | tier values (universal/population/person) | New `measurement` table + `person_specific_note` column |" | architecture/schema-reconciliation.md:96 | authority: D-SCHEMA-005 | unresolved
  3. column values population_based / person_specific (not population/person) | "CASE m.design_mode WHEN 'universal' THEN 1 WHEN 'population_based' THEN 2 WHEN 'person_specific' THEN 3" | architecture/page-templates.md:79-82 | authority: D-TMPL-002 | superseded in part
  4. corpus outside slice (for dedup): "the design scale (universal, population, individual)" | references/project-standards.md:9487 | authority: [ASSUMPTION] in ledger | live-unratified
- self-flagged: yes (rename noted, schema-reconciliation.md:339)
- confusion risk: medium | "tier" here collides with evidence tiers T1–T6 (see TOKEN tier); "person" vs "individual" vs "person_specific" are three spellings of one value.
- confidence: medium | the ledger line is from outside the slice, read only to deduplicate.

### TOKEN: tier   (variants: T1–T6, Tier 6, evidence_tier, tier_0–tier_2, parser tier T1–T5, model tier, weight tiers, tier5_attempted)
- type: homonym
- senses:
  1. evidence tier 1–6 | "tier             INTEGER NOT NULL CHECK (tier BETWEEN 1 AND 6)  -- T-03 orthogonal" | architecture/schema-spec.md:73 | authority: governance/tier-system.md | live sense (historical DDL)
  2. design-mode tier (see design mode) | "instead of tier_0/tier_1/tier_2" | architecture/schema-reconciliation.md:339 | authority: none | retired
  3. parser tier T1–T5 (build order of website parsers) | "| **T1 (reference)** | | | |" … "| **T5 (join tables)** | | | |" | architecture/schema-reconciliation.md:275, 303 | authority: workplan/website-preparation.md | historical
  4. model tier in routing string | "-- Pattern: {tier}/{effort}/{modifier} per A12 §4.4" | architecture/schema-spec.md:322 | authority: A12 | historical
  5. weighting tier 3/2/1 | "The B1 framework's tiered weighting (3/2/1) operationalized the priority structure" | architecture/storage-derivation.md:72 | authority: D-0110 | historical
  6. code-minimum mapped to Tier 6 | "is_code_minimum  INTEGER DEFAULT 1,      -- 1 = code minimum (Tier 6); 0 = beyond-code standard" | architecture/d0139-amendment-1.md:153 | authority: D-0139 Am.1 | unmarked
- self-flagged: no
- confusion risk: high | "T1" means primary controlled research in the tier system and "reference parsers" in schema-reconciliation; a reader of "T2 (core)" may read a synthesis-tier claim.
- confidence: high

### TOKEN: lens   (variants: audience lens, disability lens, lens columns, four/three lens columns, browsing lens)
- type: homonym + scope-drift
- senses:
  1. audience lens (reader role: Designer / Clinician-OT / Lived-experience / Policymaker) | "Masthead \"Reading as…\" menu (`role=\"menuitemradio\"`) — Designer / Clinician-OT / Lived-experience / Policymaker. Sets which facets are expanded" | architecture/page-templates.md:50-51 | authority: D-TMPL-015; owner 2026-10-30 (project-standards.md:4856, outside slice) | superseded in part (page-templates) / live (ledger)
  2. disability lens = attachment key columns | "A table attaching a determination to a group of disabled people takes three lens columns and a COALESCE CHECK" | architecture/meta-scripts-spec.md:304 | authority: owner 2026-08-28; D-0182; medical lens deleted 2026-11-16 | live
  3. same, stated as FOUR in live documents | "Post-base population attachment takes four lens columns + COALESCE CHECK" | architecture/conformance-schema-findings.md:116 | authority: owner 2026-08-28 | superseded (count) by 2026-11-16
  4. same, four, naming medical_code | "The live grain is `parameter_id` × at least one of `identity_code` / `icf_code` / `needs_code` / `medical_code`." | architecture/schema-spec.md:121 | authority: banner note (2026-08-12+) | superseded by 2026-11-16 deletion
  5. medical lens as usable lens | "`specifications.medical_code → base_taxonomy_medical` means that lens cannot be used even though the row can be written" | architecture/meta-scripts-spec.md:305 | authority: none | superseded
- self-flagged: no (meta-scripts-spec.md:39 says "four lens columns" two screens above its own "three", line 304)
- confusion risk: high | "lens" in render work can mean who is reading (audience) or which disability frame keys the value; confusing them could make an audience choice alter keyed values, which page-templates.md:52 forbids ("never forks the record").
- confidence: high

### TOKEN: audience   (variants: door, audience lens, reader role, Design professional, Clinician/OT, Lived experience, Policymaker/procurer)
- type: scope-drift
- senses:
  1. four homepage doors | "| 1 | **Design professional** |" … "| 2 | **Disabled person / advocate** |" … "| 3 | **OT / allied health** |" … "| 4 | **Policymaker / procurer** |" | architecture/navigation-modes.md:18-21 | authority: D-NAV-001 | superseded in part
  2. four audience lenses with different labels | "| **Designer / architect** (default) |" … "| **Clinician / OT** |" … "| **Lived experience** |" … "| **Policymaker / code official** |" | architecture/page-templates.md:126-129 | authority: D-TMPL-015 | superseded in part
  3. corpus outside slice (dedup only): advocate split out as a fifth role | "the roles are designer or architect, disabled reader, advocate, therapist and policymaker" | references/project-standards.md:9487 | authority: [ASSUMPTION] | live-unratified
- self-flagged: no
- confusion risk: medium | membership (advocate inside "disabled person" vs separate; "procurer" vs "code official") differs, so a lens built from one list misses a role in another.
- confidence: medium

### TOKEN: item   (variants: item_code, [A-K]-NN, ITEM-NNNN, prototype ITEMS, items table, room_item, term_item_links, "register items")
- type: homonym + retired-live
- senses:
  1. physical product/system instance | "A3 §1.7 Items — cross-references between specifications and physical product/system instances." (`item_id … "ITEM-NNNN"`, `category … 'fixture','furniture','assembly'`) | architecture/schema-spec.md:651-656 | authority: A3; D-0139 | historical
  2. guidebook item code = topic container | "item_code                    TEXT,           -- e.g. 'E-08' (from spec-db JSON)" | architecture/d0139-amendment-1.md:54 | authority: D-0139 Am.1 | retired (item layer deleted)
  3. item code range [A-K] with 11 categories | "Renders `[A-K]-NN` as a clickable link to `/specs/[item_code]`." | architecture/page-templates.md:32 | authority: D-TMPL-014 | retired, live on surface
  4. prototype ITEMS = content-atom records | "-- Content atoms from prototype ITEMS (read whole, not queried by sub-field)" | architecture/d0139-amendment-1.md:77 | authority: none | historical
  5. Phase-2 items table (code, title, category, DAR flag) | "items           -- item code, title, category, DAR flag" | architecture/sqlite-data-layer.md:1137 | authority: none | retired
  6. item as a register row (ordinary) | "Engineering coordination register items for this trade" | architecture/navigation-modes.md:225 | authority: none | ordinary
  7. prefix set wider than A–K on the live surface | "**17 distinct prefixes** (A E F G H D B I C K T V M J S O L)" | architecture/meta-scripts-spec.md:82 | authority: measured 2026-09-10 | live
- self-flagged: yes, for sense 2 only: "a container that announces its answer biases every finding filed into it" (meta-scripts-spec.md:503-504)
- confusion risk: high | schema-spec's "Item" is a product and is a different entity from the E-08 container; the A–K range (page-templates.md:32, schema-reconciliation.md:50) is narrower than the 17 prefixes, so an A–K filter under-reads prior-version codes.
- confidence: high

### TOKEN: specification   (variants: specification table, specifications, spec, spec_id, spec page, Specification Explorer, prose specification, "this specification")
- type: homonym + scope-drift
- senses:
  1. entity table, one row per design parameter (spec_id, slug, parameter) | "spec_id          TEXT PRIMARY KEY                       -- \"SPEC-NNNN\" or stable slug" | architecture/schema-spec.md:215 | authority: D-0139 | historical
  2. live `specifications` = renamed cell table, determination keyed on parameter × lens | "The concept below was built as **`specifications`** (migration 024, reshaped by 026/027, renamed from `evidence_cell_state` at schema version 055)" | architecture/schema-spec.md:115-116 | authority: migrations 024/055/071 | live
  3. Phase-2 plan: one row per item+mode+population | "specifications  -- one row per item+mode+population combination" | architecture/sqlite-data-layer.md:1138 | authority: none | historical
  4. the prose text in Parts | "body_md          TEXT                                    -- the prose specification (markdown, retained)" | architecture/schema-spec.md:220 | authority: none | historical
  5. pipeline stage `specification` | "`specification/derivation-handshake`" (a stage criterion) | architecture/meta-scripts-spec.md:310 | authority: pipeline-contract.yaml | live
  6. a design document ("Per-layer META-SCRIPTS — specification") | "# Per-layer META-SCRIPTS — specification" | architecture/meta-scripts-spec.md:1 | authority: none | ordinary
- self-flagged: yes, partly: "**WHAT SHIPPED IS NOT THIS. Do not read the DDL below as a description of the database.**" (schema-spec.md:112)
- confusion risk: high | `specification` (singular, per parameter, with item_code) and `specifications` (live, per parameter × lens) differ by one letter and grain; the template queries read the singular table that never shipped.
- confidence: high

### TOKEN: cell   (variants: cell table, CELL-{spec_id}-{population_code}, evidence cell state, jurisdiction cell, three-cell-state, "its cell")
- type: homonym + scope-drift
- senses:
  1. per-(specification × population) state record | "-- cell table — per (specification × population) state record per A6 §2" | architecture/schema-spec.md:136 | authority: A6; D-0139 | historical (built as `specifications`)
  2. cell-state vocabulary stated/provisional/silent/contested vs shipped stated/provisional/pending/not_applicable | "Four states `stated / provisional / **pending** / **not_applicable**` — a different vocabulary, not a renaming" | architecture/schema-spec.md:123 | authority: live CHECK | live (shipped vocabulary); silent/contested retired
  3. jurisdiction matrix cell, three colours | "### C-03: Jurisdiction Cell  Three states: green (value present) · red (no requirement) · grey (not searched)." | architecture/page-templates.md:28-29 | authority: D-NAV-010 | superseded in part
  4. "three-cell-state rendering" = the jurisdiction states, not cell states | "Enables the three-cell-state rendering: value present (green), no requirement (red), not searched (grey)." | architecture/d0139-amendment-1.md:163 | authority: D-0139 Am.1 | unmarked
  5. engine-made gap's cell (undefined) | "answers from the gap's own columns or, for an engine-made gap, from its cell." | architecture/sqlite-data-layer.md:193 | authority: none | live (comment), undefined in slice
  6. per-(parameter × population) cell as doctrine | "Per-(parameter × population) cell-level state is the operationalization." | architecture/storage-derivation.md:35 | authority: DC-1 | historical
- self-flagged: no
- confusion risk: high | "cell state" in CLAUDE.md (§6, four values) and "three-cell-state" in amendment-1 are different vocabularies over different objects.
- confidence: high

### TOKEN: evidence marker glyphs ● ◐ ○ (and ◌)   (variants: evidence_marker, C-01 Evidence Marker Badge, marker)
- type: scope-drift + homonym
- senses:
  1. marker = cell state | "● = stated evidence, ◐ = provisional evidence, ○ = pending review. No \"strong/weak\" language." | architecture/navigation-modes.md:301 | authority: D-NAV-009 | superseded (banner)
  2. same, computed from state | "● = stated, ◐ = provisional, ○ = pending. No storage needed." | architecture/schema-reconciliation.md:56 | authority: D-SCHEMA-006 | unresolved (no banner)
  3. the banner's replacement reading | "`●` is *confirmed*, `◐` policy/standards only, `○` grey, thin or unverified (`CLAUDE.md` §6)" | architecture/navigation-modes.md:3 (identical at page-templates.md:3) | authority: banner 2026-11-15 citing CLAUDE.md §6 | conflicts with live CLAUDE.md §6 (owner 2026-11-14: ● T1/T2/Co-1/Co-2, ◐ T3/T4, ○ T5/T6, ⚠ for grey/unverified/thin)
  4. glyphs reused for jurisdiction presence | "neutral states (● present · ○ no requirement · ◌ not searched); absent ≠ inferior." | architecture/page-templates.md:145 | authority: D-TMPL-015 | superseded in part
  5. tier-band reading | "a value whose only basis is the regulatory stratum (T4–6) renders ◐/○ … never takes best-practice (●) framing" | architecture/page-templates.md:138-139 | authority: tier-system §2.7 | superseded in part
- self-flagged: yes (banner): "not the stated / provisional / pending readings given below" (navigation-modes.md:3)
- confusion risk: high | the banner that corrects the old reading gives a third reading that disagrees with CLAUDE.md §6 (it puts "grey, thin or unverified" on ○, where CLAUDE.md puts ⚠); and ● on a jurisdiction row means "a code value exists", not evidence strength.
- confidence: high | CLAUDE.md §6 read in this session's instructions.

### TOKEN: provisional / pending / ACTIVE (status words)   (variants: PROVISIONAL, PENDING, ACTIVE, status, curation_status, review_status)
- type: key-collision
- senses:
  1. cell state `provisional` / `pending` | "Four states `stated / provisional / **pending** / **not_applicable**`" | architecture/schema-spec.md:123 | authority: live CHECK | live
  2. specification lifecycle `provisional` | "status           TEXT CHECK (status IN ('draft','provisional','active','superseded'))" | architecture/schema-spec.md:222 | authority: D-0139 | historical
  3. document status PROVISIONAL = awaiting owner adoption | "**Status:** PROVISIONAL — pending D-0138 (storage form selection) project-owner adoption" | architecture/schema-spec.md:12 | authority: A12 | historical
  4. connection status `PENDING` = unapplied connection | "WHERE c.status = 'PENDING'" | architecture/sqlite-data-layer.md:177 | authority: connections CHECK | live table
  5. review_status `PENDING` | "review_status    TEXT NOT NULL CHECK (review_status IN ('NA','PENDING','REVIEWED','REVIEWED-AMENDED'))" | architecture/schema-spec.md:326-327 | authority: A12 | historical
  6. document `Status: ACTIVE` on a superseded-in-part file | "**Status:** ACTIVE" (under a banner saying "The status line below is out of date") | architecture/navigation-modes.md:7; page-templates.md:8 | authority: none | stale
  7. curation_status distinct from status | "Is curation_status a separate column? | Yes — distinct from `status` (lifecycle)" | architecture/schema-reconciliation.md:354 | authority: D-SCHEMA-017 | unresolved
- self-flagged: yes for 6 (banner) and 7 (distinctness stated)
- confusion risk: medium | "provisional" means "unconfirmed reading" (cell), "not yet active" (spec lifecycle) and "awaiting owner adoption" (documents); amendment files say ACTIVE while amending a historical document.
- confidence: high

### TOKEN: parameter   (variants: specification.parameter, parameter_class, parameter_label, parameter_id, base_parameters, "project parameters", "environmental parameter")
- type: homonym + scope-drift
- senses:
  1. specification column holding a slug | "`parameter` column holds the slug; display label computed by replacing hyphens with spaces + title case." | architecture/schema-reconciliation.md:51 | authority: D-SCHEMA-003 | unresolved
  2. same, example | "parameter        TEXT NOT NULL                          -- e.g. 'task-light-illuminance'" | architecture/schema-spec.md:218 | authority: D-0139 | historical
  3. a parameter within an item (URL anchor) | "| `/specs/[item_code]/[parameter]` | Spec Page (anchored) | Same | Deep-link to specific parameter within item |" | architecture/navigation-modes.md:64 | authority: D-NAV-004 | superseded
  4. live canonical parameter (base_parameters.parameter_id) | "migration 071 re-keyed `specifications` on `parameter_id NOT NULL REFERENCES base_parameters`" | architecture/schema-spec.md:121 | authority: owner 2026-08-26; migration 071 | live
  5. conflict domain as "environmental parameter" | "conflict_domains-- the 12 environmental parameter conflict domains" | architecture/sqlite-data-layer.md:1143 | authority: none | historical
  6. owner's "project parameters" (ordinary sense) | "*\"layer 1 is ensuring that layer 2 works properly when project parameters\"*" | architecture/conformance-schema-findings.md:11-12 | authority: owner quote | live, ordinary
- self-flagged: no
- confusion risk: high | the historical design made a parameter a slug-string column and a sub-part of an item; the live model makes it the keyed subject of a determination, so reading old queries teaches the wrong key.
- confidence: high

### TOKEN: slug   (variants: slug, slugs table, bpc_slug, URL slug, parameter slug, spec slug, evidence_source.slug)
- type: homonym
- senses:
  1. topic slug (research unit, BPC/search-log directory) | "slug                TEXT PRIMARY KEY, topic_directory     TEXT NOT NULL, sl_path … bpc_path" | architecture/sqlite-data-layer.md:207-210 | authority: slugs table | live table
  2. a source's own "stable identifier" | "slug             TEXT NOT NULL                          -- the project's stable identifier" | architecture/schema-spec.md:69 | authority: D-0139 | historical
  3. URL path segment | "slug             TEXT NOT NULL UNIQUE,        -- URL slug" | architecture/d0139-amendment-2.md:21 | authority: D-SCHEMA-019 | unmarked
  4. the parameter name as slug | "D-SCHEMA-003 | parameter_label | Render-time computed from parameter slug" | architecture/schema-reconciliation.md:94 | authority: D-SCHEMA-003 | unresolved
  5. connection slug | "connection_id    TEXT PRIMARY KEY  -- \"CON-NNNN\"  slug  TEXT NOT NULL UNIQUE" | architecture/schema-spec.md:256-257 | authority: D-0139 | historical
- self-flagged: no
- confusion risk: medium | CLAUDE.md's "you research slugs" means sense 1; a reader of schema-spec takes "slug" as any entity's identifier, and of schema-reconciliation as a parameter name.
- confidence: high

### TOKEN: entity   (variants: entity table, entity type, entity_type, 20-entity target inventory, website entity tables, entity routes)
- type: scope-drift
- senses:
  1. A3 inventory of 20 entity types (14 schemed + 5 missing) | "the 5 entity types currently un-schemed that must be added to reach the 20-entity target inventory" | architecture/schema-spec.md:25 | authority: b1-derivation-framework §4 | historical
  2. website entity tables added later (doctrine, room, specialist, economics, case study, throughline) | "This amendment adds three new entity tables (doctrine, room, specialist) and their join tables." | architecture/d0139-amendment-2.md:12 | authority: D-SCHEMA-019–024 | unmarked
  3. polymorphic discriminator vocabulary, different per table | "entity_type      TEXT NOT NULL CHECK (entity_type IN ('specification','population','source','bpc','decision','gap','question'))" vs gap_blocks without 'gap' | architecture/schema-spec.md:270-271, 509-510 | authority: D-0139 | historical
- self-flagged: no
- confusion risk: low | entity membership differs by document, but each document lists its own.
- confidence: medium

### TOKEN: surface   (variants: deployment surface, reading surface, live surface, instructional surface, entry surface, cognitive surface)
- type: homonym
- senses:
  1. deployment product surface | "**Surface:** claude.ai chat with Code Interpreter." | architecture/project-architecture-guidebook-v2.3.md:9 | authority: none | live document, stale fact (work now runs in Claude Code)
  2. live reading surface (files a session may read and believe) | "Every `[A-Z]-NN` code on the live reading surface is labelled prior-version" | architecture/meta-scripts-spec.md:634 | authority: CLAUDE.md §7 | live
  3. instructional surface (where verbs are documented) | "instructional surface = `grep -rhoE 'db\\.py [a-z0-9-]+'` over `skills/ governance/ …`" | architecture/meta-scripts-spec.md:495 | authority: none | live
  4. a navigation entry point | "Navigation modes include a questions-led entry surface." | architecture/storage-derivation.md:46 | authority: mission DC-6 (quoted) | historical
  5. cognitive load | "Operational binding D-03 demands minimum cognitive surface area for solo maintenance." | architecture/storage-derivation.md:67 | authority: none | ordinary
- self-flagged: no
- confusion risk: medium | v2.3's surface (claude.ai) and its scope assumption "single deployment surface (claude.ai chat)" (line 137) are not the reading surface CLAUDE.md warns about.
- confidence: high

### TOKEN: register   (variants: gap register, connection register, decision register, DAR Priority Register, engineering coordination register, conflict register, exemption register)
- type: homonym (corpus-level; the slice holds one sense family only)
- senses:
  1. a ledger/list document or table | "a register (gap register, connection register, decision register) has exactly one live path" | architecture/consolidation-remediation-roadmap-2026-07-12.md:25 | authority: proposal | historical
  2. page section listing conflicts | "| 5 | Conflict register | `room_conflict` rows with resolution |" | architecture/page-templates.md:236 | authority: none | superseded in part
  3. outside slice (dedup only): prose register (tone) — prose-style-checker skill "project prose register"; ledger "a role sets section order, which sections open, and register" (references/project-standards.md:9487) | authority: skill / [ASSUMPTION] | live
- self-flagged: no
- confusion risk: low | slice usage is consistent; the collision is with the prose-register sense elsewhere.
- confidence: medium

### TOKEN: navigation mode vs question mode vs DC-6 questions-led
- (folded into TOKEN mode, senses 1, 5, 7)

### TOKEN: role   (variants: specification_population.role, specialist.role, connection_endpoint.role, pipeline role, party_role, answer_role, synthesis_role)
- type: key-collision (seed term; slice evidence)
- senses:
  1. population applicability | "role             TEXT NOT NULL CHECK (role IN ('primary','secondary','all'))" | architecture/d0139-amendment-1.md:205 | authority: D-SCHEMA-008 | unmarked
  2. specialist profession (also the URL key) | "role             TEXT NOT NULL UNIQUE,        -- OT, dementia-design, etc." | architecture/d0139-amendment-2.md:141 | authority: D-SCHEMA-021 | unmarked
  3. connection endpoint role | "role             TEXT                                   -- e.g. 'subject', 'object', 'context'" | architecture/schema-spec.md:273 | authority: D-0139 | historical
  4. parser "pipeline role" | "each parser maps to one of three pipeline roles" (Migration script / Rendering query / Redundant) | architecture/schema-reconciliation.md:263 | authority: D-0138 | unresolved
  5. ARIA role (UI) | "(`role=\"menuitemradio\"`)" | architecture/page-templates.md:50 | authority: WAI-ARIA | ordinary
- self-flagged: no
- confusion risk: medium | `/specialists/[role]` routes on sense 2 while the same template family filters specs by sense 1.
- confidence: high

### TOKEN: category   (variants: item category A–K, category_name, decision category, gap category, item(product) category, throughline.category, doctrine_group)
- type: key-collision (seed term; slice evidence)
- senses:
  1. item-code letter A–K | "11 categories (A–K); lookup table or code constant. Not worth a column." | architecture/schema-reconciliation.md:50 | authority: D-SCHEMA-002 | retired
  2. decision category | "category         TEXT NOT NULL CHECK (category IN ('D-DOCT','D-METH','D-SCHEMA','D-OP','D-PRES'))" | architecture/schema-spec.md:308-309 | authority: A12 | live table
  3. gap category (eight values here; the live CHECK has twelve per seed) | "category             TEXT NOT NULL CHECK (category IN ('RP','SW','CR','ST','MX','CD','EC','EG'))" | architecture/schema-spec.md:490-491 | authority: D-0139 | historical
  4. physical-item category | "category             TEXT NOT NULL                    -- 'fixture','furniture','assembly',..." | architecture/schema-spec.md:656 | authority: A3 | historical
- self-flagged: no
- confusion risk: low | each is table-qualified; the A–K sense is retired.
- confidence: high

### TOKEN: scope   (variants: evidence_sources.scope, target_scope, specialist_stage_scope, "Scope:" header, check scope)
- type: key-collision
- senses:
  1. evidence_sources.scope, five-value vocabulary feeding derive_tier | "5 values declared by the column's own CHECK  high_control lower_control national international intrinsic" | architecture/meta-scripts-spec.md:246-248 | authority: live CHECK; schemas/tier_derivation.py | live
  2. specialist scope of services by design stage | "scope_text       TEXT NOT NULL," | architecture/d0139-amendment-2.md:175 | authority: D-SCHEMA-021 | unmarked
  3. document scope line / data-migration phase scope | "| Phase | Scope | Delivers |" | architecture/sqlite-data-layer.md:50 | authority: none | ordinary
- self-flagged: no
- confusion risk: medium | `scope` the evidence column is load-bearing for tiering; the bare word is otherwise ordinary.
- confidence: medium

### TOKEN: subject   (variants: check subject, `--subject`, `subject:` registry field, gap subject, endpoint role 'subject')
- type: key-collision
- senses:
  1. what a check or meta-script examines | "`<SUBJECT>` is layer-shaped … `evidence_sources.scope` (L1 column), `evidence_sources` (L1/L2/L3 table), a check id (L0)" | architecture/meta-scripts-spec.md:154-156 | authority: none | live
  2. what a gap is about (parameter, lens, jurisdiction, language) | "A gap's subject (parameter, lens, jurisdiction, language) is read from the view `v_gap_subject`" | architecture/sqlite-data-layer.md:192 | authority: view v_gap_subject | live
  3. connection endpoint role | "e.g. 'subject', 'object', 'context'" | architecture/schema-spec.md:273 | authority: D-0139 | historical
- self-flagged: no
- confusion risk: low | different domains, but `subject:` is proposed as a new registry key (meta-scripts-spec.md:704) beside a live view named for gap subjects.
- confidence: medium

### TOKEN: criterion   (variants: contract criterion, stage/criterion, B1 framework criterion C-N.N, performance_criterion, values_criteria_assessment)
- type: homonym
- senses:
  1. pipeline-contract criterion | "the registry's `basis: <stage>/<criterion>` gives check→stage for **28 of 67** checks" | architecture/meta-scripts-spec.md:675-676 | authority: pipeline-contract.yaml | live
  2. storage-form evaluation criterion | "criterion **C-1.3 (within-population variability as first-class data)** at weight 3 (critical-binding)" | architecture/storage-derivation.md:35 | authority: D-0110 | historical
  3. performance criterion of a specification | "metric           TEXT NOT NULL,           -- e.g. \"minimum clear width\"" (table performance_criterion) | architecture/d0139-amendment-1.md:182 | authority: D-0139 Am.1 | unmarked
- self-flagged: no
- confusion risk: low
- confidence: high

### TOKEN: C-codes   (variants: C-01–C-10 components, C1–C9 validate_db checks, selftest C1–C9, C-1.3/C-9.1 criteria, C-3.1, item codes C-NN)
- type: homonym
- senses:
  1. UI component | "### C-01: Evidence Marker Badge" | architecture/page-templates.md:22 | authority: D-TMPL-014 | superseded in part
  2. retired validate_db check | "C5  evidence_sources carrying NO stable identifier … → WARNING" | architecture/sqlite-data-layer.md:1085 | authority: none | retired
  3. live run_checks selftest step | "selftest C3/C5 already" | architecture/conformance-schema-findings.md:94 | authority: scripts/run_checks.py | live
  4. B1 criterion | "C-9.1 CI tractability; C-9.2 solo-author operability" | architecture/storage-derivation.md:56 | authority: D-0110 | historical
  5. prior-version item prefix C | "**17 distinct prefixes** (A E F G H D B I C K …)" | architecture/meta-scripts-spec.md:82 | authority: none | retired-live
- self-flagged: no
- confusion risk: medium | "came to die at C5" (sqlite-data-layer.md:26) and "selftest C5" (meta-scripts-spec.md:401) name different checks; "C-04" could be a component or a prior-version item.
- confidence: high

### TOKEN: T-codes   (variants: T1–T6, T-01 throughline, T-NN, T-001 / T-144 task ids, T-02 / T-03 audit/framework ids)
- type: homonym
- senses:
  1. evidence tier | "T4–T6 the regulatory stratum" (CLAUDE.md); in slice "the regulatory stratum (T4–6)" | architecture/page-templates.md:138 | authority: tier-system.md | live
  2. throughline id | "throughline_id   TEXT PRIMARY KEY,           -- T-NN" | architecture/d0139-amendment-2.md:311 | authority: D-SCHEMA-024 | unmarked
  3. task/work-item id | "**SUPERSEDED IN PART (marked 2026-11-15, T-001).**" | architecture/navigation-modes.md:3 | authority: ledger "Supersession record 2026-11-15 … (T-001)" | live
  4. another task id | "(migrations 162 and 163, T-144)" | architecture/sqlite-data-layer.md:663 | authority: none | live
  5. audit/framework item | "cell-level state machine, T-03 tier+evidence_type" | architecture/schema-spec.md:51 | authority: A6 | historical
  6. noted as "tier and version notation" polluting the item-code count | "`T-01`, `V-12` and similar appear in tier and version notation." | architecture/meta-scripts-spec.md:640-641 | authority: none | live
- self-flagged: yes, partly (meta-scripts-spec.md:640: "`[A-Z]-NN` also matches live identifiers")
- confusion risk: medium | T-001 (task) and T-01 (throughline) differ only by padding; T-NN also matches the prior-version item-code regex.
- confidence: high

### TOKEN: R-codes   (variants: R1–R5 representations, RULINGS R5, R-NNNN project_rule, R-ENT room ids, R10)
- type: homonym
- senses:
  1. schema representation R1–R5 | "| R1 | SQL DDL | `architecture/schema-spec.md` §2.3 | **CANONICAL** — storage form." | architecture/schema-reconciliation.md:29 | authority: B2.1 | unresolved
  2. a ruling number | "Pydantic modules in `schemas/` exist only where code imports them (RULINGS R5)." | architecture/project-architecture-guidebook-v2.3.md:86 | authority: RULINGS R5 | live
  3. project_rule id | "rule_id              TEXT PRIMARY KEY                 -- \"R-NNNN\"" | architecture/schema-spec.md:562 | authority: A9 | historical
  4. room id | "room_id          TEXT PRIMARY KEY,           -- R-ENT, R-BA, etc." | architecture/d0139-amendment-2.md:56 | authority: D-SCHEMA-020 | unmarked
- self-flagged: no
- confusion risk: medium | "R5" is both the conflicts.json migration source and a ruling in live v2.3.
- confidence: high

### TOKEN: D-codes / decision vs Decision Record   (variants: D-NNNN, DR-YYYY-MM-DD-slug, D-NAV-NNN, D-TMPL-NNN, D-SCHEMA-NNN, D-03, DC-1, owner ledger)
- type: synonym-split + homonym
- senses:
  1. decision register entry D-NNNN | "`data/decisions/decision_register.yaml` (D-NNNN) and `decisions/DR-YYYY-MM-DD-slug.md` are legitimately different things at different granularities" | architecture/consolidation-remediation-roadmap-2026-07-12.md:31 | authority: DR-2026-07-12-decision-tracking-naming (proposed) | historical
  2. Decision Record file, plus a third home for rulings | "`decisions/DR-YYYY-MM-DD-slug.md` are standalone Decision Records, analogous to ADRs, and the owner ledger (`references/project-standards.md`) is the single home of rulings." | architecture/project-architecture-guidebook-v2.3.md:43 | authority: v2.3 | live
  3. local decision series inside design documents (not in the register) | "| D-NAV-001 | Four-door homepage entry model | D-NAV | DG-REVIEW |" | architecture/navigation-modes.md:312 | authority: none | superseded in part
  4. D-SCHEMA as both a category value and an id series | "| D-SCHEMA-001 | item_title | Map to existing `title` column | D-PRES | DG-AUTO |" (category column says D-PRES for a D-SCHEMA id) | architecture/schema-reconciliation.md:92 | authority: A12 | unresolved
  5. D-03 = mission "operational reality" clause, not a decision | "### 2.4 D-03 — Pre-launch solo-author operational reality" | architecture/storage-derivation.md:51 | authority: mission-and-epistemics.md | historical
- self-flagged: yes: "**4. Disambiguate \"Decisions\" from \"Decision Records.\"** … nothing currently states that plainly in one place." (consolidation-remediation-roadmap-2026-07-12.md:30-31)
- confusion risk: medium | D-SCHEMA-005 reads as a decision of category D-SCHEMA; D-03 reads as decision 3.
- confidence: high

### TOKEN: phase   (variants: B1 Phase 1, migration phase 1–13, Phase 1/2/3, Phase 1-A–1-E, launch phase, Phase 0.1, "base phase")
- type: homonym
- senses:
  1. workplan phase | "**B1 Phase 1 status** | **9 of 6–9 sessions consumed**" | architecture/schema-spec.md:994 | authority: workplan v3 | historical
  2. ordered migration script step (13 phases) | "| 1 | Slug migration | `references/slug-set.md` | `slug` |" (§5.1 Phase order) | architecture/schema-spec.md:857-859 | authority: D-0139 §5.1 | historical
  3. three-phase data migration (registers / entity data / derived views) | "This is not a register migration. It is Phase 1 of a full structured-data migration across three phases" | architecture/sqlite-data-layer.md:48 | authority: none | historical
  4. launch phase record | "launch_phase_record (phase_id … \"Stage-A\", \"Pre-launch\")" | architecture/schema-spec.md:587-588 | authority: A9 | historical
  5. the base pipeline stage called a "phase" | "the ruling scopes to \"after the base phase\"" | architecture/meta-scripts-spec.md:304 | authority: owner 2026-08-28 | live
- self-flagged: no
- confusion risk: low | all but sense 5 are historical; sense 5 calls the `base` stage a phase.
- confidence: high

### TOKEN: session (as stored value)   (variants: created_by_session, session filename, session stem, B1 Session 9)
- type: key-collision
- senses:
  1. audit column holds a session FILENAME | "created_by_session  TEXT NOT NULL    -- session filename" | architecture/sqlite-data-layer.md:109 | authority: design 2026-05-05 | historical
  2. CLAUDE.md (outside slice, dedup): "Session ids: bare stem in the DB, `.md` in pointers" | CLAUDE.md §7 | authority: CLAUDE.md | live
  3. workplan session counter | "B1 Session 9 | COMPLETE" | architecture/schema-spec.md:987 | authority: workplan | historical
- self-flagged: no
- confusion risk: medium | following the §4.0 comment writes `session_….md`, which CLAUDE.md says scopes a gate to nothing and passes green.
- confidence: high

### TOKEN: check / meta-script / verdict tokens   (variants: check, gate, meta-script, OK/MISS/STALE/VACUOUS/N/A, NOTHING-IN-SCOPE, UNFALSIFIABLE)
- type: synonym-split
- senses:
  1. a meta-script is explicitly not a check | "**These are NOT checks.** They are never registered in `governance/check-registry.yaml`, never gate a PR, and exit 0 unless `--strict` is passed." | architecture/meta-scripts-spec.md:15-16 | authority: owner 2026-09-10 | live (spec; scripts not verified as built)
  2. VACUOUS (meta-script) beside NOTHING-IN-SCOPE (run_checks) for the same condition | "VACUOUS the edge resolves but has no subject — 0 rows, 0 files, 0 statements" | architecture/meta-scripts-spec.md:167 | authority: none | live
  3. run_checks term | "**VACUOUS is not PASS** — `run_checks.py` already makes that distinction and escalates blocking-and-vacuous checks" | architecture/meta-scripts-spec.md:737-738 | authority: run_checks.py | live
- self-flagged: yes (sense 1)
- confusion risk: low | two output grammars name one zero-subject state differently.
- confidence: medium

### TOKEN: connection   (variants: connections table, connection entity, connection_endpoint, connection_targets, DB connection)
- type: homonym + scope-drift
- senses:
  1. evidence connection (typed relationship) | "connection_type … CHECK(connection_type IN ('CROSS-POPULATION','CROSS-PARAMETER','COMPOUND-INTERACTION','METHODOLOGY'))" | architecture/sqlite-data-layer.md:141-145 | authority: connections CHECK | live table
  2. connection entity with slug/title and polymorphic endpoints | "connection_id    TEXT PRIMARY KEY  -- \"CON-NNNN\" … slug … title" | architecture/schema-spec.md:256-258 | authority: D-0139 | historical
  3. connection target = item code or section ref | "target              TEXT NOT NULL,   -- item code or section ref" | architecture/sqlite-data-layer.md:161 | authority: none | live column, retired referent (item code)
  4. database connection | "**Context-managed connections:** Every connection is opened and closed in a `with connect() as conn:` block" | architecture/sqlite-data-layer.md:502 | authority: none | ordinary
- self-flagged: partly — the word "connection" is listed among naive-regex false positives (meta-scripts-spec.md:206)
- confusion risk: low | a connection target still points at an item code, a retired container.
- confidence: high

### TOKEN: conflict / domain   (variants: conflict, conflict domain, conflict_id, conflict_domains, room_conflict, terms.domain, alias_type DOMAIN, "Domain queries")
- type: key-collision + homonym
- senses:
  1. conflict domain id used as the conflict's primary key | "SELECT c.* FROM conflict c WHERE c.conflict_id = :domain;" | architecture/page-templates.md:251 | authority: D-TMPL | superseded in part
  2. conflict entity with its own id series | "conflict_id          TEXT PRIMARY KEY                 -- \"CONF-NNNN\"" | architecture/schema-spec.md:678 | authority: D-0139 | historical
  3. term domain (discipline register) | "domain              TEXT,               -- 'architectural','clinical','legal','colloquial'" | architecture/sqlite-data-layer.md:425 | authority: none | historical
  4. business-logic queries | "`# --- Domain queries ---`: `get_open_gaps`, …" | architecture/sqlite-data-layer.md:508 | authority: none | ordinary
- self-flagged: no
- confusion risk: medium | the template keys conflicts by domain (ACOUSTIC-LVL) while the entity keys by CONF-NNNN.
- confidence: high

### TOKEN: summary / evidence_summary
- type: key-collision
- senses:
  1. two separate columns | "summary   TEXT,  -- spec-mode one-sentence summary (card view)" / "evidence_summary  TEXT,  -- short citation string for card view" | architecture/d0139-amendment-1.md:26-27 | authority: D-0139 Am.1 | unmarked
  2. one consolidated column | "| `summary` | Card view one-sentence summary | Maps to `evidence_summary` in R2 (consolidate to one column) |" | architecture/schema-reconciliation.md:121 | authority: B2.1 | unresolved
- self-flagged: no
- confusion risk: low | historical documents only.
- confidence: high

### TOKEN: FDR   (variants: Failure-Demand-Recovery, Functional Deficit Research, fdr_scenario, references/fdr/)
- type: homonym
- senses:
  1. Failure-Demand-Recovery scenarios | "A3 §1.9 FDR Scenarios — Failure-Demand-Recovery scenarios for resilience analysis." | architecture/schema-spec.md:736 | authority: A3 | historical
  2. Functional Deficit Research | "to end the collision with Functional Deficit Research in `references/fdr/`" | architecture/schema-spec.md:734 | authority: DR-2026-07-13 H6 | live
- self-flagged: yes: "renamed 2026-08-15 per DR-2026-07-13 H6, to end the collision with Functional Deficit Research" (schema-spec.md:733-734); table names `fdr_scenario` still carry the acronym (schema-reconciliation.md:69, 293)
- confusion risk: low | the module was renamed; the table and field names were not.
- confidence: high

### TOKEN: CO / Co-   (variants: Co-1, Co-2, CO-0009, Change Order, -co.md, workplan-co0007)
- type: homonym
- senses:
  1. evidence tier Co-1 (co-primary lived experience) | "### 2.2 DC-3 — Co-1 evidence is co-primary with Tier 1" | architecture/storage-derivation.md:37 | authority: tier-system.md | live
  2. Change Order | "committed by Session 9 as `governance/repo-strategy-revision-co.md` (a Change Order proposal-of-record)" | architecture/schema-spec.md:979 | authority: none | historical
  3. change-order id | "File CO-0009: remove threshold rules in `project-standards.md` for migrated files" | architecture/sqlite-data-layer.md:1067 | authority: none | historical
  4. ref_id prefix for Co-1 sources | "ref_id              TEXT PRIMARY KEY,   -- REF-NNNNN or Co1-NN" | architecture/sqlite-data-layer.md:247 | authority: design | historical
- self-flagged: no
- confusion risk: low | `workplan-co0007` and `-co.md` read like Co-1 artefacts to a grep for "co".
- confidence: medium

### TOKEN: base   (variants: base stage, base registries, basis: base/…, schemas/base.py, "base exclusion")
- type: homonym (seed term; slice evidence)
- senses:
  1. pipeline stage / vocabulary layer | "Exclude the base registries by name — `populations` and `population_axis_map` are the identity lens and a crossing map" | architecture/meta-scripts-spec.md:304 | authority: DR-2026-08-27 | live
  2. Pydantic base module | "`schemas/base.py` · `schemas/enums.py` · all 14 schema modules in `schemas/`" | architecture/schema-spec.md:49 | authority: none | historical
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: jurisdiction (value vocabulary)
- type: key-collision
- senses:
  1. ISO 3166-1 alpha-2 | "jurisdiction     TEXT NOT NULL,           -- ISO 3166-1 alpha-2 (AU, CA, DE, etc.)" | architecture/d0139-amendment-1.md:147 | authority: D-0139 Am.1 | unmarked
  2. free labels including sub-national and supranational | "jurisdiction         TEXT NOT NULL                    -- e.g. \"US-federal\", \"EU\"" | architecture/schema-spec.md:552 | authority: A9 | historical
- self-flagged: no
- confusion risk: low | historical designs; live base_jurisdictions has a `kind` (per seed).
- confidence: medium

### TOKEN: facet vs section (spec page)
- type: synonym-split
- senses:
  1. 13 numbered "sections" of the spec page | "**Spec mode sections (order):** 1. Title + parameter label + evidence marker …" | architecture/navigation-modes.md:125-126 | authority: D-NAV-005 | superseded in part
  2. the same page as 13 "facets" (0–12) | "The record is **one canonical set of facets in a fixed order**." | architecture/page-templates.md:98 | authority: D-TMPL-015 | superseded in part
- self-flagged: no
- confusion risk: low
- confidence: medium

---

## Examined, one stable meaning
render, page, page template, module, Part (book Part 1–9 of the prior version), edge, tenancy, apparatus, kind (registry `kinds`), volume, door, exemplar, value block, measurement, throughline, specialist, doctrine (table), economics pillar, DAR, migration, user_version, canonical (ordinary), verdict (meta-script sense), section (ordinary), Candidate A–D, Cluster I–X, outcome (each table-qualified), confidence (each table-qualified)

## Undefined in slice
cell (engine-made gap's "its cell", sqlite-data-layer.md:193); S1/S3 ("per S1/S3", page-templates.md:147); A3/A5/A6/A7/A9/A12/A13 (governance document ids, used as authorities throughout schema-spec.md and storage-derivation.md, never expanded except by file path in schema-spec.md:48-55); DC-6 "questions-led teaching mode"; DAR (never expanded); BPC (never expanded); scale (only "team-scale"; no design-scale sense in slice); determination (used, meta-scripts-spec.md:304, never defined); lens (the three-column sense is used, never defined in slice); "convergence is not evidence" line (page-templates.md:139); RC5 (sqlite-data-layer.md:311); W4.7 (sqlite-data-layer.md:127); H6 (schema-spec.md:734); RV-008 / RV-017 (retired-vocabulary ids, schema-spec.md:975, sqlite-data-layer.md:127); G2/G3/G6 (conformance-schema-findings.md:55); book, volume, chapter (book/chapter absent; volume only as data volume)

## Not read
None. Every assigned file was read in full. Outside the slice, I read only enough of references/project-standards.md (lines 4841-4895, 7618-7701, 8920-8922, 9487, 1932, 2117, 2391) and governance/retired-vocabulary.yaml (lines 720-789, via git grep) to settle the authority of lens, audience, T-001 and Mode S. [SKIPPED: references/project-standards.md and governance/retired-vocabulary.yaml beyond those grep hits: outside slice]
