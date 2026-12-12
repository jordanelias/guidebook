# merge-F1 — the owner's own words and the data-model nouns

Session `session_2026-12-07-glossary-conflicting-terms-sweep`, 2026-12-07. Family F1 of `GLOSSARY-SPEC.md`.
Merged tokens in Part 1 (re-run, do not trust a figure): `awk '/^# Part 1/{p=1} /^# Part 2/{p=0} p && /^### /' merge-F1.md | wc -l`
Glossary entries in Part 2: `awk '/^# Part 2/{p=1} /^## Owner decisions needed/{p=0} p && /^### /' merge-F1.md | wc -l`
OWNER DECISION NEEDED entries: `grep -c '^- \*\*Status:\*\* OWNER DECISION NEEDED' merge-F1.md`

Authority applied (spec, highest first): the twelve "Owner statement 2026-12-07" entries at the end of `references/project-standards.md` (first to twelfth; the tenth, eleventh and twelfth arrived during the merge and were read in full), then later-over-earlier owner rulings, then the live schema (`PRAGMA user_version` read 2026-12-07; re-derive), then `CLAUDE.md`. Every [OPEN] and [ASSUMPTION] in those entries is left open. Slice references are `slice:line-of-block` in the slice report; corpus references are `file:line`, re-verified with `grep -n -F` / `git grep -n -F` on 2026-12-07 unless marked `[UNVERIFIED]`. `PS` = `references/project-standards.md`.

Abbreviations for the owner entries of 2026-12-07: **O1** (first, worked example), **O2** (second, code scheme), **O3** (third, no old letters), **O4** (fourth, example is standing usage), **O5** (fifth, example supersedes all), **O6** (sixth, parameter quantitative, provision qualitative/spatial), **O7** (seventh, session), **O8** (eighth, cell), **O9** (ninth, tier), **O10** (tenth, parameter-by-lens), **O11** (eleventh, hyphenated relationship names), **O12** (twelfth, item number is a position).

---

# Part 1 — REGISTER

### item   (variants: items, `items` table, item code, item page, item layer, item level, per-item, evidence item, judgment item, `<stage>_items`, specification item, Item V, ITEM-NNNN, `v_item_provenance`)
- type: homonym + retired-live + scope-drift
- senses:
  1. owner's item: the thing a page is about, under a category (a ramp) | "ramps are an item that can be found under the circulation category" | PS:9504 (O1) | — | live
  2. item page = the specification | "An item page is the specification." | PS:4855 | s3b:238 | live (owner 2026-10-30; consistent with sense 1)
  3. item page says how to execute the item | "each item just needs to discuss how to execute the item" | PS:9582 (O6) | — | live
  4. retired Part-4 container / item layer | "THE ITEM LAYER IS GONE FROM THE DATABASE AND STILL LIVE ON THE READING SURFACE." | CLAUDE.md:447 | s1:208, s2a:555, s2b:345, s4a:106 | retired (owner 2026-09-01; `drop_item_layer_cluster`)
  5. `items` = render rollup derived from specifications | "`items` is a Part-4 render aggregate **derived from** specifications, not a key." | CLAUDE.md:393; PS:1317 | s1:208, s3a:9 | live as ruling; table dropped
  6. `<stage>-item` (evidence item = source; judgment item = extraction) | "just call them whatever their stage is and add -item" | PS:1495; DR-2026-08-27-evidence-is-the-source-judgment-is-the-extraction.md:1 | s3a:9, s3c:5, s4b:221 | live in D-0168/D-0169 and `scripts/db.py` ("Record ONE judgment item", s3c:5); collides with sense 1
  7. design provision about an element (`items` conflated element, parameter, determination) | "`items` conflates **three** things" | PS (s3a:9, :2075) ; DR-2026-08-27-base-building-three-levels-items-is-not-one.md:25-26 | s3a:9, s4b:221 | retired
  8. physical product/system instance | "cross-references between specifications and physical product/system instances" | architecture/schema-spec.md:651-656 | s4a:106 | historical
  9. still a unit of work in skills | "at item level" | .claude/skills/prose-style-checker/SKILL.md:6, :52; "--section [item_code or section_id]" .claude/skills/evidence-auditor/SKILL.md:115 | s1:208 | retired-live
  10. ordinary list entry (approval item, PR item, queue item, agenda Item V, discovered candidate, P2 gap item) | "one item per PR" PS:7578; "Stage each discovered item" .claude/skills/citation-miner/SKILL.md:94 | s1:208, s3a:9, s3c:5, s4a:106, s4b:221 | live, ordinary
  11. one source's figure in a tier (owner) | "tier 1 item convergence" | PS (s3c:5 cites PS:6648; `grep` finds the entry header at PS:6642) | s3c:5 | live, owner's ordinary use
  12. render "item" still instantiated per item in doctrine | "instantiated per item and situation" | governance/grounds.md:181 `[UNVERIFIED this pass]` | s2a:555 | retired-live
- governing: sense 1 (with 2, 3). Authority: O1, O4, O5, O6. An item is never a container findings are filed into (O2 reading 2, [ASSUMPTION]; OR-14/OR-14b; CLAUDE.md §7 stands for prior-version codes per O2).
- stale carriers: .claude/skills/prose-style-checker/SKILL.md:6; .claude/skills/evidence-auditor/SKILL.md:115; governance/conceptual-model.md:93; governance/owner-browser.yaml:335 ("the item's discussion" for a determination); architecture/page-templates.md:32; architecture/navigation-modes.md:64; governance/retired-vocabulary.yaml:976 ("a live `items.item_code`", false); `v_item_provenance` (view in `sqlite_master`, reads parameters, not items).

### category   (variants: categories, item-code category A–K, Category J, `items.category`, `gaps.category`, `decisions.category`, `base_taxonomy_identity.category`, `rooms.category`, domain, topic area)
- type: key-collision + homonym + synonym-split (with domain, topic)
- senses:
  1. owner's category: the group an item sits under (circulation) | "ramps are an item that can be found under the circulation category" | PS:9504 (O1) | — | live
  2. topic area of a parameter/concept | "od69 like the overall class of a parameter eg circulation" | PS:7739; OD-69 PS:7764 | s3c:257 | live (consistent with sense 1)
  3. categories = domains | "Domains should be automatically connected identities/ICF/needs." | PS:9095 | s3c:257 | live
  4. technique vs typology/room categories | "we have categories according to the kind of technique (acoustic, circulation, etc) as well as categories according to building typology and room" | PS:5072 | s3b:271 | live (owner 2026-11-06; scope wider than O1)
  5. prior-version item-code letter A–K | "11 categories (A–K)" | architecture/schema-reconciliation.md:50 | s3a:256, s4a:244, s4b:515 | retired (O3: no old letters)
  6. named cluster of parameters (ICCT) | "\"category\" is now a named cluster of parameters" | .claude/skills/connection-discovery/SKILL.md:49 | s1:535, s4b:515 | live, scope-drift
  7. category of a judgment item (value/process/figure/goal) | "determines category of judgment item" | PS (s3a:256, :1886) | s3a:256, s3c:257 | superseded
  8. schema columns named `category` with unrelated vocabularies (`gaps`, `decisions`, `base_taxonomy_identity`) | `category IN (...)` | schema CHECKs | s1:535, s3a:256, s3b:271, s3c:257, s4a:244 | live — F3 key-collision; pointer only
  9. Part II population category codes | "tag with declared Part II category codes" | .claude/skills/content-gap-analyzer/SKILL.md:21 `[UNVERIFIED this pass]` | s1:535 | retired-live
- governing: sense 1, read with OD-69's "topic area" (2). Authority: O1, O2, O4, O5; OD-69. Storage: no table holds an item's category (O1 reading 2 [ASSUMPTION]: `terms.domain`). A category carries a one-letter label in the code scheme (O2); which letter, and who assigns it, is [OPEN].
- stale carriers: .claude/skills/connection-discovery/SKILL.md:49; architecture/schema-reconciliation.md:50; decisions/DR-2026-07-20-intra-category-cross-test.md:40.

### specification / specifications   (variants: `specifications` table, specification stage, Specification entity ENT-01, Part-4 specification, item specification, spec, spec page, specification item, "specifications pass", schema-spec)
- type: homonym + scope-drift
- senses:
  1. owner's umbrella: the body holding categories and items | "the items and categories are under the umbrella of specifications" | PS:9504 (O1) | — | live (reading 3 [ASSUMPTION] that it names a book section)
  2. pipeline stage 6 | "SPINE: base -> research -> evidence -> judgment -> synthesis -> specification -> render" | CLAUDE.md §3; governance/pipeline-contract.yaml:18 `stages:` | s1:337, s3a:23, s4b:244 | live (D-0167)
  3. table `specifications`, one row per parameter-by-lens | "The determinations: for one parameter and one lens, the answer, its evidence marker and its state." | governance/owner-browser.yaml:89; schema `specifications` (`parameter_id NOT NULL`, COALESCE lens CHECK) | s2a:209, s2b:335, s4a:120 | live
  4. "not a stage; a table judgment writes" | "`specifications` is **not** a stage but a table that `judgment` writes" | decisions/DR-2026-08-24-scaffolding-is-phase-specific.md:235 | s3a:23, s4b:244 | superseded (D-0167)
  5. per-(item × population) record; roll-up into an item | "Many specifications roll up into one item." | governance/conceptual-model.md:93; DR-2026-08-12-specification-rename-and-replay-order.md:1 | s2a:209, s4b:244 | retired (migration 071)
  6. singular `specification` entity table with `spec_id`, `item_code` | "spec_id TEXT PRIMARY KEY" | architecture/schema-spec.md:215 | s4a:120 | historical (never shipped)
  7. an item page (owner) | "An item page is the specification." | PS:4855 | s3b:238 | live (= sense 1 rendered)
  8. Part-4 marked value / BPC numerical value | "Every Part-4 specification carries an evidence marker" | governance/mission-and-epistemics.md:136; governance/project-instructions-v10_14.md:122-124 (writes `items.pmp_*`) | s2a:209, s2b:335 | retired-live
  9. a document ("top-down specification", "SQL specification") | "the SQL specification for the SQLite storage form" | PS:4762 | s2a:209, s3b:260, s4a:120 | live, ordinary
  10. a draft test page | "Treat this ramp specification draft as provisional only" | PS:9483 | s3c:32 | live
  11. the parameter-by-lens unit (O8's provisional name) | O8 ACTION (2) "say \"specification\" provisionally" | PS:9615 (O8) | — | superseded by O10
  12. "the space of design values" | "Axes describe specifications, not persons." | governance/functional-taxonomy.md:71 | s2a:209 | retired-live
- governing: three live senses, each named where used: the umbrella (1, owner's word, O1/O4/O5), the stage (2, D-0167), the table (3, schema). O10 reading 2 confirms these three and closes sense 11.
- stale carriers: governance/conceptual-model.md:93; architecture/schema-spec.md:215; governance/mission-and-epistemics.md:136; governance/project-instructions-v10_14.md:124; governance/functional-taxonomy.md:71.

### determination   (variants: determine, the determination engine, best-practice determination, element-level determination, proxy determination, `determination_gates`, `v_determination_provenance`, `v_open_determination_gates`)
- type: scope-drift + synonym-split (with specification)
- senses:
  1. the computed answer for a parameter-by-lens (value, marker, state) | "a determination is computed, not written (owner, 2026-09-09)" | CLAUDE.md:380 | s1:337, s3a:35, s2a:222 | live
  2. the act: determine the ideal and grade its evidence | "determination means to determine the ideal within the context of all evidence factors" | PS:7212 | s3c:19 | live (owner 2026-11-14)
  3. stage output noun should be "specification" | "the noun for what the specification stage writes is \"specification\", not \"determination\"" | PS:7232 | s3c:19 | reading [ASSUMPTION]; not applied (three `determination*` objects in `sqlite_master`)
  4. a verdict to avoid ("showing data, not determining") | PS:6783 | s3c:19 | superseded by sense 2 (PS:7214)
  5. per-extraction soundness verdict at judgment | "a per-extraction determination of soundness and weight" | PS (s3a:35, :1579) | s3a:35 | agent prose; conflicts with 1
  6. element-level determination listing provisions | "an element-level determination lists the provisions an element should carry" | PS:6627 (OD-56) | s3c:19 | live; widened by O6 reading 5
  7. a model's synthesis act | "Opus-class or above (resolution synthesis + best-practice determination)" | .claude/skills/cross-population-conflict-mapper/SKILL.md:19 | s1:337 | live; conflicts with 1
  8. value encoded in a legacy item name | "42 of 93 distinct names carrying a determination" | (s3a:35) | s3a:35 | retired surface
- governing: sense 1 for the noun (CLAUDE.md §6, owner 2026-09-09) with sense 2 as the owner's account of what it does. O10 itself writes "the unit a determination is keyed on". Whether the noun yields to "specification" (sense 3) is not ruled: OWNER DECISION NEEDED.
- stale carriers: .claude/skills/cross-population-conflict-mapper/SKILL.md:19.

### parameter   (variants: canonical parameter, `base_parameters`, `parameter_id`, `parameter`/`parameter_canonical` columns, design/functional/environmental parameter, parameter layer, parameter slug)
- type: homonym + scope-drift + synonym-split (with term, quantity, concept)
- senses:
  1. a quantitative design variable (slope) | "you can reserve the term parameter for quantitative" | PS:9582 (O6) | — | live
  2. covers a quantity or a practice | "Parameters are not limited to quantities." | PS:9504 (O1 reading 6) | — | superseded by O6 reading 2
  3. one measured quantity with a kind (OD-24) | "OD-24 holds that a parameter is one measured quantity with a kind" | PS:6627 | s3c:232, s3b:283 | live (restored by O6)
  4. the judgment object / determination key | "The judgment object is the **canonical parameter**" | PS:1317 | s3a:47 | live (`specifications.parameter_id`)
  5. registry at base | "The parameter registry sits at `base`, not at `judgment`." | PS (s3a:47, :2631) | s3a:47 | live
  6. distinct from its element | "A parameter and its element are distinct terms" | PS:612 | s3a:47, s4b:525 | live
  7. a question, not a value | "Criterion 1: a parameter is a question, not a value." | PS (s3c:232 cites :6436; `grep` finds the OD text near :6436) | s3c:232 | live (OD-50 delegated)
  8. free-text column / slug string / sub-part of an item | "`parameter` column holds the slug" | architecture/schema-reconciliation.md:51; architecture/navigation-modes.md:64 | s4a:172, s4b:525 | historical
  9. OT's functional parameter; conflict domain ("environmental parameter") | (s3a:47, :172, :178) | s3a:47, s4a:172 | live doctrine, ordinary
  10. owner's slash-lists ("terms/parameters", "categories/topics/parameters") | "all of our terms/parameters" | PS (s3b:283, :4385) | s3b:283 | live, blurred
- governing: sense 1 with 3 and 4. Authority: O6 (supersedes O1 reading 6); schema `base_parameters` (each row points at a `terms` row through `term_id NOT NULL`; `quantity_kind` nullable). The second [OPEN] of O1 (whether `assess_cell` computes a determination for a parameter with no quantity) stays open in the form O6 reading 4 left it.
- stale carriers: architecture/schema-reconciliation.md:51; architecture/navigation-modes.md:64; PS:9504 reading 6 (withdrawn by O6, left in place as a record).

### provision   (variants: provision of presence, provision term, contrast provision, `element has provision`)
- type: homonym
- senses:
  1. qualitative or spatial counterpart of a parameter: how to place, locate or install, and whether present | "the term provision is being used for qualitative/spatial" | PS:9582 (O6) | — | live
  2. presence-only feature, not a parameter | "A provision whose question is whether it is present ... is **not a parameter**" | PS:6627 (OD-56) | s3c:221 | live, widened by O6
  3. a clause of an instrument | "a provision under a general disability heading" | PS (s3c:221, :6514) | s3c:221 | live, ordinary legal sense
  4. a separate term beside a named term | "the contrast provision is separate" | PS (s3c:221, :8002) | s3c:221 | live (OD-52)
  5. "tiers of provision" | "where multiple tiers of provision exist" | .claude/skills/prose-style-checker/SKILL.md:52 | s1 (tier block) | live, ordinary
- governing: sense 1 (includes 2). Authority: O6; schema `term_relations.kind` allows `element has provision`. Where a provision's content lives is [OPEN] (O6).
- stale carriers: none found claiming the narrow sense after O6; sense 3 is ordinary and must be qualified ("clause").

### practice   (variants: practice-value, practice-stream, `practice` (Co-3), practice model, professional practices; best practice → F2)
- type: homonym
- senses:
  1. a practice as a kind of parameter (how to install a loop) | "A parameter may therefore be a practice" | PS:9504 (O1 reading 6) | — | superseded by O6
  2. retired as a category noun | "The glossary retires \"practice\" as a category noun in favour of \"provision\" and \"qualitative claim\"." | PS:9582 (O6 ACTION 3) | — | live ruling
  3. as-built value (practice-value) | "Practice-value / possible-value / delta rendering" | governance/held-tensions.md:318 | s2a:365 | live
  4. firm/practitioner evidence stream, Co-3 | "Practitioner / firm practice-stream" | governance/tier-system.md:115 | s2a:365 | live (F2)
  5. OT practice model; a source type | "PEO/PEOP = practice model." | (s3a:529) | s3a:529 | live, ordinary
- governing: sense 2. Authority: O6.
- stale carriers: none found using "practice" as a category noun after O6 beyond O1 reading 6 itself.

### element   (variants: design/construction/building element, `base_elements`, element level, element-level determination, page/HTML element, render-contract elements E0–E16)
- type: homonym + synonym-split (with item)
- senses:
  1. building element whose page derives from its parameters (a ramp) | "a book page for an element (a ramp)" | PS:4699 (OR-14) | s3b:250 | live; collides with O1 (a ramp is an item)
  2. building component, second building level (door, handle) | "an element row, when a reader needs it, points at its term" | PS:6414 (OD-49) | s3c:209, s3a:60 | live; `base_elements` absent from `sqlite_master`
  3. vocabulary concept paired with a parameter | "A parameter and its element are distinct terms" | PS:612 | s3a:60, s4b:525 | live (`term_relations.kind` `element has parameter`)
  4. container for provisions | "lists the provisions an element should carry" | PS:6627 | s3c:209 | live
  5. declinable non-parameter term | "Decline only elements, lens terms and methods" | PS (s3c:209, :6463) | s3c:209 | live (OD-53)
  6. page/HTML element; render-contract element E0–E16 | "take its element-to-table mapping from the render contract" PS (s3b:250, :4866); .claude/skills/run-pipeline/SKILL.md:416 | s3b:250, s1:222 | live
  7. shared feature in a relation | "they share an identified element" | PS (s3b:250, :5662) | s3b:250 | live, ordinary
- governing: no single sense. O1 reading 1 [ASSUMPTION] reads O1's item as what OR-14 calls an element; unratified. OWNER DECISION NEEDED.
- stale carriers: none can be named until the item/element question is decided.

### cell   (variants: cells, cell state, cell_state, cell_status, value cell, matrix cell, coverage cell, base cell, evidence cell, CELL-{spec_id}-{population_code}, "cell of the cube", three-cell-state)
- type: homonym + scope-drift
- senses:
  1. a table cell: one column of one row | "cell is supposed to be the intersection of a column and a row in a table" | PS:9615 (O8); CLAUDE.md:113, :304 | s1:111, s3a:182, s3b:316, s3c:332, s5:20 | live, governing
  2. parameter-by-lens, key of a determination | "**A cell** is a parameter × the lens codes given" | .claude/skills/run-pipeline/SKILL.md:382; governance/mission-and-epistemics.md:111; governance/evidence-architecture.md:116; CLAUDE.md:371 ("Cell states:"); scripts/db.py:335 | s1:111, s2a:232, s3a:182, s3b:316, s3c:332, s5:20 | superseded (O8, O10: say parameter-by-lens)
  3. parameter × population | "T-04 evidence-state machine for (parameter × population) cells." | schemas/enums.py:135; governance/mission-PROVISIONAL.md:90 | s1:111, s2a:232, s4a:133 | retired
  4. (item × population) / (item × population × design_scale) | "supersedes the `(item × population)` cell grain" | (s3a:182, :1239); DR-2026-07-12-evidence-cell-state-schema-reconciliation.md:21; architecture/schema-spec.md:136 | s3a:182, s4a:133, s4b:233 | retired
  5. parameter × population × outcome | "parameter × population × outcome cells" | .claude/skills/supersession-audit/SKILL.md:163 | s1:111 | stale
  6. (slug, jurisdiction, language) / language × jurisdiction coverage | "A (slug, jurisdiction, language) cell is **required**" | decisions/DR-2026-07-24-lang-jur-map-roles.md:67; .claude/skills/multilingual-research/SKILL.md:60; governance/functional-taxonomy.md:400 | s1:111, s2a:232, s4b:233 | stale (O8)
  7. base cell (concept × language × jurisdiction × form) | "A base cell (a concept, a language, a jurisdiction, a form)" | PS:5191 | s3b:316 | stale (O8)
  8. reading cell (source × parameter) | "a deferral stands iff its cell is, now, owed" | scripts/migrations/142_deferred_acts_standing_by_cell.sql:19 | s5:20 | stale (O8)
  9. identity × need × ICF | "A cell of the cube has three coordinates." | scripts/migrations/165_identity_need_icf.sql:12 | s5:20 | stale (O8); table `identity_need_icf` keys rows by `triple_id`
  10. search cell; cross-product cell | "deliberate no-search for this cell" (`search_executions` DDL comment) | s5:20, s3a:182 | stale (O8)
  11. jurisdiction matrix cell, three colours; "three-cell-state" | "Enables the three-cell-state rendering" | architecture/d0139-amendment-1.md:163; architecture/page-templates.md:28-29 | s4a:133 | superseded in part; a rendered table cell is sense 1
  12. page content unit | "apply to the same content cell" | governance/audience-priority.md:108, :118 | s2a:232 | stale
  13. a JSON string element; a coverage-matrix entry | (.claude/skills/run-pipeline/SKILL.md:221; .claude/commands/batch-done.md:101) | s1:111 | stale
- governing: sense 1. Authority: O8; parameter-by-lens replaces sense 2 (O10).
- stale carriers: every file:line under senses 2–13 above. `CLAUDE.md:371` waits for the owner's glossary pointer (O10 ACTION 3; O8 ACTION 3).

### parameter-by-lens   (new name, O10)
- type: synonym-split (resolved)
- senses:
  1. a parameter crossed with at least one lens column; the unit a determination is keyed on; its states are `stated`/`provisional`/`pending`/`not_applicable` | "parameter-by-lens is fine by me" | PS:9641 (O10) | — | live
- governing: sense 1. Authority: O10 (closes O8's [OPEN]). Schema: `specifications` (`parameter_id NOT NULL`; `COALESCE(identity_code, icf_code, needs_code) IS NOT NULL`); `state` CHECK. O10 reading 3 (the four states are its states) is [ASSUMPTION].
- stale carriers: sense 2 of **cell**.

### row
- type: none found (one stable meaning: s3a "Examined"; s3c "Examined")
- senses: 1. a table row | "the intersection of a column and a row in a table" | PS:9615 (O8) | — | live
- governing: O8. Pointer only; low risk; included in Part 2 because the spec's section 2 lists it.

### value   (variants: values, figure, finding, value/process/figure/goal, `value_min`/`value_max`, `claimed_value`, practice-value, values-based)
- type: homonym
- senses:
  1. a number in a determination or extraction | `specifications.value_min`, `value_max`, `value_unit`; `source_value_extractions.claimed_value` | schema | s3a:279, s3b (examined) | live
  2. moral values | "Values-based conflicts between populations" | (s3a:279, :519) | s3a:279 | live, ordinary
  3. value/process/figure/goal (judgment output) | "derives value/process/figure/goal for it" | (s3a:279, :1887) | s3a:279 | superseded by `figure_role` (F3)
  4. finding vs value | "when its *finding* is T1 but its only *value* comes from a code" | (s3a:279, :3132) | s3a:279 | live
- governing: sense 1 (DERIVED, the columns). Medium risk. Kinds of extraction row are `figure_role` (F3 pointer).

### term   (variants: terms, `terms` row, TERM-NNN, observed term, `observed_terms`, `terms_used`, concept, canonical term, display term)
- type: homonym + synonym-split
- senses:
  1. canonical controlled-vocabulary concept, a `terms` row | "`terms` ... are the canonical concept layer" | (s3a:459, :2025) | s3a:459, s3c:244 | live (schema `terms`)
  2. a verbatim phrase observed in a source (`observed_terms.surface_form`) | "`observed_terms` (evidence stage; verbatim, unjudged, scriptable)" | (s3a:459, :2029) | s3a:459 | live
  3. a search term (`search_executions.terms_used`) | "terms we searched *with*" | (s3a:459, :2026) | s3a:459 | live
  4. concept = equivalence class of forms | "The unit of the register is an equivalence class." | PS:5165 | s3b:283 | live
  5. owner's undifferentiated "terms/aliases/parameters", "concepts/items/terms/techniques" | (s3b:283; s3c:244) | live, blurred
- governing: sense 1 (DERIVED, `terms`); senses 2 and 3 are named by their tables. Authority: schema.

### alias   (variants: `term_aliases.alias`, model-generated alias, base route alias)
- type: scope-drift
- senses:
  1. a written form of a term, a `term_aliases` row's `alias` value | schema `term_aliases` | s3b:306, s3c:244 | live
  2. attested only through an adjudicated observation | "`db.py add-alias` requires an adjudicated observation" | PS:5192 | s3b:306 | superseded for base vocabulary
  3. base self-grounds by URL/page/line | "Ground a base cell by its own source columns" | PS (s3b:306, :5197) | s3b:306 | live
  4. model-generated search aid, never vocabulary | "stay as flagged search aids, never vocabulary" | PS (s3b:306, :5052) | s3b:306 | live
- governing: sense 1 (DERIVED). Provenance distinguishes 3 from 4 (`term_aliases.attestation`, `observation_id`, `source_*`).

### form   (variants: surface form, notation, storage form)
- type: homonym
- senses:
  1. a `term_aliases` row (key `form_id`) | "one row of `term_aliases`" | PS:7826 ([ASSUMPTION] reading); schema `term_aliases.form_id` PK | s3c:244 | live
  2. surface form of a concept | "A concept has many surface forms per language and jurisdiction." | PS:5165 | s3b:296 | live (same referent as 1)
  3. notation of a quantity (ratio vs percent) | (s3b:296, PS:3659) | s3b:296 | live
  4. storage form (SQLite) | PS:4762 | s3b:296 | live, ordinary
- governing: senses 1/2 (DERIVED: `term_aliases.form_id`). Low risk.

### slug   (variants: slugs table, research slug, topic, `<artifact-slug>`, `<slug>.json`, branch slug, URL slug, BPC slug, parameter slug)
- type: homonym + synonym-split (with topic)
- senses:
  1. research topic, a `slugs` row | "slugs: \"The research topics that searches are organised under.\"" | governance/owner-browser.yaml:81 | s1:383, s2b:182, s4a:185 | live (DERIVED)
  2. guides search, not what is mined | "slugs guide searches, not what is mined from a source." | governance/research-contract.yaml:316 | s2b:182, s3b:542 | live (owner 2026-10-09)
  3. what is researched | "you research slugs" | CLAUDE.md §3 | s1:383 | live (consistent with 1–2)
  4. session-stem suffix / branch slug | "`session_YYYY-MM-DD-<slug>`" | CLAUDE.md:434 | s1:383 | live, ordinary
  5. attestation file stem (artefact name) | "needs `attestations/<slug>.json`" | CLAUDE.md:93 | s1:383, s2b:182 | live; reads as a research slug
  6. one population per slug; slugs serve axes | "Each slug covers exactly one population." | governance/population-taxonomy.md:136 | s2a:564, s3a:449 | superseded
  7. URL segment; a source's/connection's id; a parameter name | "`parameter` column holds the slug" | architecture/schema-reconciliation.md:51; architecture/schema-spec.md:69 | s4a:185 | historical
- governing: senses 1–3. Authority: schema `slugs`; owner 2026-10-09.
- stale carriers: governance/population-taxonomy.md:136 (annotated); governance/functional-taxonomy.md:336.
- pointer: "topic" belongs to F4; "topic area" is OD-69's word for a category (see **category**).

### claim   (variants: `figure_role = 'claim'`, `claim_type`, `claim_attacked`, claim row, best-practice claim, floor claim, qualitative claim)
- type: homonym + key-collision
- senses:
  1. an extraction whose `figure_role` is `claim` | "gathers `figure_role IN ('claim','derived')` only" | PS (s3b:198, :3605); schema CHECK | s1:322, s3b:198 | live
  2. `claim_type` value (three tables, three vocabularies) | schema `source_value_extractions.claim_type` | s3a:269, s3b:198, s4b:447 | live — F3 pointer
  3. the assertion an adversarial pass attacks (`adversarial_findings.claim_attacked`) | "You attack the claim." | .claude/agents/antagonist.md:13 `[UNVERIFIED line]` | s1:322 | live
  4. claim types Co-1/T1 anchor (preference, mechanism) | "T1 anchors claims that turn on mechanism" | governance/evidence-architecture.md:41 | s2a:584, s3a:269 | live (F2)
  5. "qualitative claim" as successor to "practice" | O6 ACTION 3 | PS:9582 | — | live, undefined
  6. render "every claim row" | ".claude/skills/run-pipeline/SKILL.md:432" | s1:322 | live, ambiguous
- governing: no ruling for bare "claim". Columns are DERIVED. OWNER DECISION NEEDED (narrow: what bare "claim" and O6's "qualitative claim" mean).

### extraction   (variants: `source_value_extractions` row, judgment item, extracted value, finding row)
- type: synonym-split + scope-drift
- senses:
  1. a `source_value_extractions` row: what one source asserts for one parameter, at judgment | "What each source asserts for each parameter (the extraction)" | CLAUDE.md:257 | s3a:224 | live
  2. evidence-stage extraction | (s3a:224, :1335) | s3a:224 | superseded
  3. "judgment item" | DR-2026-08-27-evidence-is-the-source-judgment-is-the-extraction.md:1 | s3a:224, s4b:221 | live in record; see **item** sense 6
- governing: sense 1. Authority: CLAUDE.md §3; schema (`parameter_id NOT NULL`).

### population   (variants: populations, population code, `population_code`, PopulationCode, Population Mode, `design_scale = 'population'`, target/study population, population lens, population umbrella)
- type: retired-live + homonym
- senses:
  1. retired word for the identity lens | "\"Population\" is retired vocabulary." | PS:2454; CLAUDE.md:387 | s1:195, s2a:100, s3a:110 | retired word (owner 2026-08-28)
  2. identity code | "Population codes are `base_taxonomy_identity.identity_code`" | .claude/skills/cross-population-conflict-mapper/SKILL.md:21; governance/population-taxonomy.md:154 | s1:195, s2a:100 | retired word, live referent
  3. owner still writes it for the identity approach | "a disability lens (population, ICF, access needs)" PS:4841; "disability identities/populations" PS (s3c:172, :8406) | s3b:30, s3c:172 | live owner usage
  4. design-scale value | `specifications.design_scale IN ('universal','population','person')` | schema | s2a:100, s3b:30, s3c:172 | live (F2 owns mode/scale)
  5. a study's participants / served group | "`evidence_population_match` and its `target_population` and `study_population` columns keep their names" | PS:4463 | s3a:110, s3b:30, s4b:375, s5:279 | live (DERIVED; F3)
  6. code sets v1, 23-code, 25-value enum, functional cluster, vector over axes | (s2a:100; s3a:110; s4b:375) | superseded
  7. still endorsed / search key | "Population codes (MOB, VIS, DEM, NDV, etc.) are acceptable throughout." | skills/voice-style_SKILL.md:201 | s1:195 | retired-live
  8. `--population` argument names; `populations` table name in prose | scripts/db.py (s5:279) | s5:279 | retired-live
- governing: sense 1: say "identity" for the approach; senses 4 and 5 are schema values (DERIVED) and stand. Authority: owner 2026-08-28 (PS:2454), CLAUDE.md §6.
- stale carriers: skills/voice-style_SKILL.md:201; .claude/skills/run-pipeline/SKILL.md:430 ("disability lens (population, ICF, access need)"); governance/population-taxonomy.md:154 (wording).

### identity   (variants: identity lens, `identity_code`, `base_taxonomy_identity`, disability identity, a source's identity, a concept's identity, tuple identity)
- type: homonym
- senses:
  1. disability identity, one of the three approaches; `identity_code` → `base_taxonomy_identity` | "there are different approaches for processing the information: access needs, disability identity, ICF/functional codes" | PS:9504 (O1) | s2a:123, s3a:439, s3c:291 | live
  2. a source's bibliographic identity | "What was admitted, its identity and its verification" | CLAUDE.md:256 | s3c:291 | live
  3. a concept's neutral id | "A concept's identity is its neutral id." | PS:5441 | s3b:401 | live
  4. tuple identity; derivations not identities | governance/evidence-architecture.md:184, :110 | s2a:123 | live, ordinary
  5. self-identified community vs diagnosis | governance/functional-taxonomy.md:244 | s2a:123 | live doctrine
- governing: sense 1. Authority: O1 (as an approach); owner 2026-08-28; schema.

### lens   (variants: lenses, lens columns, disability lens, audience lens, browsing lens, adversarial lens L1–L8/S1–S4, `adversarial_findings.lens`, medical lens, lens toggle, cultural lens, audit lens)
- type: homonym + scope-drift
- senses:
  1. a way of navigating a page by reader role (person with disability, advocate, architect) | "there are different lenses for navigating the page: person with disability, advocate, architect, etc." | PS:9504 (O1) | — | live (O4, O5)
  2. audience lens (four audiences) | "There is an audience lens (the four audiences) and a disability lens" | PS:4841 | s3b:7, s3c:159, s4a:84 | live (= sense 1)
  3. disability lens / lens columns (identity, ICF, access need) | "three lens columns (identity, ICF, access need), one CHECK, real FKs" | CLAUDE.md:386; scripts/dbcore.py:1456 | s1:173, s2a:114, s2b:148, s3a:133, s4a:84, s4b:209, s5:9 | live in schema and CLAUDE.md; O1 calls these "approaches"; O10 ("parameter-by-lens", "at least one lens column") uses "lens" in this sense
  4. four lens columns (medical included) | "a determination now reaches a group of disabled people through the four lens columns (LED-132)" | governance/retired-vocabulary.yaml:174-175; architecture/conformance-schema-findings.md:116; architecture/meta-scripts-spec.md:39; scripts/db.py:12006 | s2b:148, s4a:84, s5:9 | superseded (medical deleted 2026-11-16, migration 138)
  5. adversarial-review angle, `adversarial_findings.lens` | "**The lenses** (the list is the CHECK on `adversarial_findings.lens`" | .claude/agents/antagonist.md:53 | s1:173, s2b:148, s3a:133, s4b:209, s5:9 | live (DERIVED column)
  6. exactly-one lens CHECK; lens via crossing map | (s3a:133 :2490, :2888) | s3a:133 | superseded (D-0182, D-0184)
  7. disability ↔ function lens toggle | "The disability ↔ function lens toggle (population entry ↔ axis entry)" | governance/held-tensions.md:136 | s2a:114 | retired-live
  8. methodological/cultural/audit viewpoint (Kawa, advocacy ethics, schema-correctness lens) | (s3a:133; s3b:7) | live, ordinary
  9. "the browsing user chooses one" of three approaches | PS:8412 | s3c:159 | live (= sense 3 under O1's word "approach")
- governing: sense 1 for bare "lens" (O1, O4, O5). Sense 3 stands as the schema's column name (O11 reading 3 [ASSUMPTION]: no column is renamed) and in O10's "parameter-by-lens", where the lens is a lens column. The tension between O1 (the three frames are "approaches", lenses are reader roles) and O10 (the determination key is "parameter-by-lens") is not resolved: OWNER DECISION NEEDED.
- stale carriers: governance/retired-vocabulary.yaml:174-175; architecture/conformance-schema-findings.md:116; architecture/meta-scripts-spec.md:39; scripts/db.py:12006; governance/held-tensions.md:136; .claude/skills/run-pipeline/SKILL.md:430.

### approach   (variants: approaches, three approaches)
- type: homonym
- senses:
  1. a frame for processing the information: access needs, disability identity, ICF/functional codes | "there are different approaches for processing the information" | PS:9504 (O1) | — | live
  2. browsing approach | "our project filters specifications based on three approaches" | PS:8412 | s3c:467 | live (= sense 1)
  3. a design method shown like a value | "\"approach\" is held as a value-bearing item alongside a figure" | PS:6839 ([ASSUMPTION]) | s3c:467 | superseded by O1/O5 to the extent of conflict
- governing: sense 1. Authority: O1, O4, O5. Its schema form is the three lens columns (see **lens columns**).

### lens columns   (variants: `identity_code`, `icf_code`, `needs_code`, lens set, COALESCE CHECK)
- type: scope-drift (count) + synonym-split (with approach)
- senses: see **lens** senses 3, 4, 6. Schema: `specifications`, `source_value_extractions`, `extraction_lens_links`, `determination_gates`, `gaps` each carry `identity_code`, `icf_code`, `needs_code`; `specifications` has `CHECK (COALESCE(identity_code, icf_code, needs_code) IS NOT NULL)`.
- governing: DERIVED (schema); owner's prose word for what they hold is "approach" (O1).

### code   (variants: item code, `[A-Z]-NN`, C-04, E-08, A-03, lens code, regulatory code, `evidence_type = 'code'`, code floor, code stratum, jurisdiction code)
- type: homonym + key-collision + retired-live
- senses:
  1. owner's item code: category letter + item number | "a ramp can have a code like C-04 if C is for circulation category and it is the fourth item in the category" | PS:9525 (O2) | — | live (intent; no code stored)
  2. the number is the item's position in its category; not permanent until the website is live | "it is the item's position in its category, and it will not be permanent until website is finally live" | PS:9667 (O12) | — | live
  3. no prior-version letters | "we don't need to have the old letters" | O3 | — | live
  4. prior-version item code (E-08, A-03) | "**`E-08 Corridor Clear Width (≥1200 mm Minimum on All Primary Routes)`**" | CLAUDE.md:451 | s1:222, s3b:137, s4b:142, s4b:506 | retired-live (prior-version content; O2 not superseding CLAUDE.md §7)
  5. A–K prefix range | "Renders `[A-K]-NN` as a clickable link" | architecture/page-templates.md:32 | s4a:106 | retired; narrower than the live prefix set (derive: CLAUDE.md §7 command)
  6. lens code (`identity_code`, `icf_code`, `needs_code`) | ".claude/skills/run-pipeline/SKILL.md:382" | s1:564 | live (DERIVED)
  7. regulatory code / `evidence_type = 'code'` / code stratum / code floor | "\"code\" is T6, the statutory code" | PS (s3c:79, :6947) | s1:564, s3c:79 | live — F2 owns "code as a tier"; pointer
  8. jurisdiction code, language code | schema `base_jurisdictions.jurisdiction_code` | s5 | live — F3 pointer
  9. other `E-##`/`E-n` namespaces (entity ENT-##, B1 epistemic requirement, render-contract E0–E16, base-plan E1–E12, economics E-1, register E9) | DR-2026-07-21 rename; .claude/skills/run-pipeline/SKILL.md:416; PS:5049 | s1:222, s3b:137, s4b:142 | live — F4 id spaces; pointer
- governing: senses 1–3 for the owner's "code". Authority: O2, O3, O4, O12. Until the website is live a code is a position, not an identifier (O12 ACTION 1); do not store one (O12 ACTION 2; O2 ACTION 2). [OPEN]: what orders items within a category, who assigns a category's letter, what counts as "live" (O12).
- stale carriers: architecture/page-templates.md:32 (A–K range); skills/voice-style_SKILL.md:111 ("the evidence table for A-03") `[UNVERIFIED this pass]`; .claude/skills/evidence-auditor/SKILL.md:115.

### session   (variants: session stem, `.md` pointer form, `created_by_session`, CURRENT, LATEST, LATEST-RESEARCH, numbered `session_084.md`, research/tooling session, working sessions counter, B1 Session 8, recheck session, harness sid)
- type: homonym + key-collision
- senses:
  1. a Claude chat session | "session should be referring to a Claude chat session like this" | PS:9603 (O7) | — | live, governing
  2. DB stem, bare (`session_YYYY-MM-DD-<slug>`) | "**`CURRENT` holds the DB SESSION STEM**" | CLAUDE.md:433 | s1:271, s2b:159, s4b:438 | live (names a sense-1 session; O7 reading 2 [ASSUMPTION])
  3. pointer form with `.md` | "SESSION_ID_PATTERN = re.compile(r\"^session_\\d{4}-\\d{2}-\\d{2}-[a-z0-9-]+\\.md$\")" | schemas/temporal.py:47; CLAUDE.md:461 | s1:271, s2b:159 | live (form of 2)
  4. attestation form (optional letter, no `.md`) | schemas/attestation.schema.json (`session` property; s1:271 cites :12) | s1:271 | live (form of 2)
  5. numbered session file | "e.g. `session_083.md` → 83" | .claude/skills/session-consolidator/SKILL.md:148, :154 | s1:271 | stale (O7)
  6. a counted working session | "Every 25 working sessions (count from session files)" | .claude/skills/doctrine-recheck/SKILL.md:47 | s1:271 | stale (O7)
  7. a workplan sitting (B1 Session 8/9) | governance/repo-strategy-revision-co.md:28; architecture/schema-spec.md:987 | s2b:159, s4a:345 | stale (O7)
  8. a branch slug written as a session | decisions/DR-2026-09-26-recurring-defect-shapes-remediation.md:233 | s4b:438 | retired
  9. a recheck record (`RecheckSession`) | schemas/doctrine_recheck.py:112-113 | s1:271 | stale (O7)
  10. `created_by_session` holding a filename | architecture/sqlite-data-layer.md:109 | s4a:345 | historical
  11. `current_session()` returns the previous session | scripts/run_checks.py:198 | s5:47 | live — F3 pointer
- governing: sense 1 (O7); senses 2–4 are its identifier's forms (CLAUDE.md §7).
- stale carriers: .claude/skills/session-consolidator/SKILL.md:148; .claude/skills/doctrine-recheck/SKILL.md:47; governance/repo-strategy-revision-co.md:28; architecture/schema-spec.md:987; schemas/doctrine_recheck.py:112.

### layer   (variants: Layer 0–4, L0–L4, `layer-N`, item layer, taxonomy Layer 1/2, runtime layer, data layer, demand layer, parameter layer, conditioning layer, synthesis layer)
- type: homonym
- senses:
  1. owner's five project layers | "**Layer 0** is Claude.md and tools/scripts that ensure that Layer 1's architecture/shape/pipelines/schema etc are working" | CLAUDE.md §3 (owner 2026-09-09) | s1:311, s2a:87, s3a:85, s4a:14, s4b:50 | live, governing
  2. `layer-N` table bucketing of the retired pipeline map | "`layer-N` in a frozen record is the" | CLAUDE.md:239 | s1:311, s3a:85 | retired
  3. two-layer taxonomy: Layer 1 axes, Layer 2 profiles | "17 axes (Layer 1) × profiles (Layer 2)" | governance/functional-taxonomy.md:13, :125 | s2a:87, s3a:85, s4b:50 | retired-live (axes retired)
  4. three runtime layers (preferences, PI, skills) + data layer | "Three runtime layers govern Claude's behavior." | architecture/project-architecture-guidebook-v2.3.md:14, :24 | s2b:406, s4a:14 | stale (not reconciled with sense 1)
  5. item layer | CLAUDE.md:447; architecture/meta-scripts-spec.md:502 | s3b:590, s4a:14 | retired object
  6. demand layer, parameter layer, access-needs layer, directness conditioning layer, synthesis layer, theoretical stack | (s2a:87; s3b:590; s2b:406; schemas/directness.py:13) | live/superseded, ordinary
  7. enforcement "Level N" beside "Layer N" | (s1:311) | live — F4 ("level")
- governing: sense 1. Authority: owner 2026-09-09 (CLAUDE.md §3).
- stale carriers: governance/functional-taxonomy.md:13, :125; architecture/project-architecture-guidebook-v2.3.md:14.

### stage   (variants: pipeline stage, stage id, Stage 0/A/B/C, Stage 0.5, Stage 4.3, stage N (adherence log), design stage, `DesignStage`, `design_stage`, construction stage, `due_stage`, `requested_at_stage`, cross-stage, five/six/seven stages)
- type: homonym + scope-drift
- senses:
  1. one of the seven pipeline stages | "SPINE: base -> research -> evidence -> judgment -> synthesis -> specification -> render" | CLAUDE.md §3; governance/pipeline-contract.yaml:18 | s1:297, s2a:189, s2b:7, s3a:71, s4a:30, s4b:75 | live, governing (DERIVED from `stages:`)
  2. earlier spines (five with "collection", five with judgment, six) | decisions/DR-2026-07-13-pipeline-contract.md:24 | s3a:71, s4b:75 | superseded (D-0167)
  3. workplan/programme phase (Stage 0, A, B, C, 0.5, B2, 4.3) | "### 1.2 Stage transition (A→B, B→C)" | governance/doctrine-recheck.md:28; governance/migration-survival.md:16 | s1:297, s2a:189, s2b:7, s3a:71, s4a:30, s4b:75 | superseded, still in governance/
  4. building-project design stage (DD, RFO; two vocabularies) | "class DesignStage" | schemas/enums.py:264 | s1:297, s2a:189, s4a:30 | live (ordinary domain sense; qualify)
  5. adherence-log "stage N" | "Each stage boundary emits `[ADHERENCE-LOG — stage N: <name>]`" | governance/pipeline-contract.yaml:342 | s2b:7, s4b:75 | live, not a pipeline id
  6. "provisional is a stage" (a reading's status) | "Provisional is a stage; covered means read, extracted and verified." | PS:4854; .claude/skills/run-pipeline/SKILL.md:439 | s1:297, s3b:218 | live owner phrase; reads as a state
  7. "evidence stage" in owner text read as judgment | PS (s3b:218, :4999) (OD-06) | s3b:218 | live
  8. a unit of in-session work ("Do not start a new stage") | governance/project-instructions-v10_14.md:197 `[UNVERIFIED line]` | s2b:7 | stale
- governing: sense 1. Authority: D-0167; `governance/pipeline-contract.yaml` `stages:`; CLAUDE.md §3.
- stale carriers: governance/doctrine-recheck.md:28; governance/migration-survival.md:16; governance/pipeline-contract.yaml:342 (qualify as "adherence-log step").
- pointer: `observed_terms` stage placement (s5:316) → F3.

### base   (variants: base stage, `base_` prefix, base registries, base phase, base cell, `input_role = 'base'`, base route, `@BASE@`)
- type: scope-drift + key-collision
- senses:
  1. stage 1, the vocabularies and registries every other stage points into | "`base` is stage 1." | PS:2306; CLAUDE.md §3 | s3a:233, s4a:416, s5:99 | live
  2. the owner's request layer | "base is the substitute for me asking for a research topic directly" | PS:8127; CLAUDE.md:10 | s3c:424 | live
  3. self-grounding multilingual matrix | "the base grounds itself" | PS (s3c:424, :7779); PS:5191 | s3b:499, s3c:424 | live
  4. "base is not a stage" | "that `base` is not a stage — a view reading one stage plus base crosses nothing." | PS:2849 | s3a:233 | stale (contradicts sense 1)
  5. `extraction_relations.input_role = 'base'` | schema CHECK | s3c:424, s5:99 | live — F3 pointer
  6. alias "base route"; git diff base; the whole database (owner quote) | scripts/db.py:2241; scripts/run_checks.py:36; scripts/db.py:14678 | s5:99 | live, qualify
- governing: senses 1–3. Authority: D-0167 (PS:2306); owner 2026-11-20; CLAUDE.md §3.
- stale carriers: PS:2849 (the 2026-09-10 correction's convention).

### page   (variants: item page, spec page, website page, page template, `source_page`)
- type: none in slices beyond facets vs sections; owner-named
- senses:
  1. a website page on an item | "the website has a page on ramps" | PS:9504 (O1) | — | live
  2. item page is the specification, rendered from the database | PS:4855 | s3b:238 | live
  3. spec page as 13 sections vs 13 facets | architecture/navigation-modes.md:125; architecture/page-templates.md:98 `[UNVERIFIED this pass]` | s4a:434 | superseded in part — F4 pointer
  4. a page of a source (`term_aliases.source_page`, locators) | schema | — | live, ordinary
- governing: senses 1–2. Authority: O1; owner 2026-10-30.

### render   (variants: render stage, render kind, render battery, render table, render path class)
- type: scope-drift
- senses:
  1. stage 7: book surfaces read from the database when rendered; no committed file is one | CLAUDE.md:260 | s2b:98 | live
  2. registry path class of committed generated files | "Generated product surfaces — never hand-edited, always derived." | governance/check-registry.yaml:29 | s2b:98 | live; contradicts sense 1
  3. stage-map membership of a table | "weighting_profile: render" | governance/stage-map.yaml:159 | s2b:98 | live
  4. a stored or rebuilt render table (OD-12 question) | governance/owner-browser.yaml:958 `[UNVERIFIED line]` | s2b:98 | live question
- governing: sense 1. Authority: owner 2026-08-27 (CLAUDE.md §3).
- stale carriers: governance/check-registry.yaml:29-35.

### surface   (variants: reading surface, live surface, book surfaces, deployment surface, instructional surface, entry surface)
- type: homonym
- senses:
  1. the live reading surface (files a session reads) | "STILL LIVE ON THE READING SURFACE" | CLAUDE.md:447 | s4a:207 | live
  2. book surfaces (rendered output) | CLAUDE.md:260 | s2b:98 | live
  3. deployment surface (claude.ai chat) | "**Surface:** claude.ai chat with Code Interpreter." | architecture/project-architecture-guidebook-v2.3.md:9 `[UNVERIFIED line]` | s4a:207 | stale fact
  4. instructional surface; entry surface; cognitive surface | architecture/meta-scripts-spec.md:495; architecture/storage-derivation.md:46, :67 | s4a:207 | live/historical, ordinary
- governing: senses 1 and 2, each qualified. Authority: CLAUDE.md §3, §7.

### book / part / entity   (low risk; register only)
- book: "Book surfaces" (CLAUDE.md:260); no conflicting sense reported by any slice. One stable meaning.
- Part: book Part number vs file-name part vs audit-document Part (s3a:353) | low | prior-version book structure; F4 if needed.
- entity: A3 20-entity inventory vs website entity tables vs per-table `entity_type` vocabularies (s4a:197) | low | each document lists its own; historical.

### pointers to other families
- umbrella (s3c:300) → F4; note O1's "umbrella of specifications" is a fourth sense beside ICF umbrella, umbrella identity and CLAUDE.md:376's "population umbrellas".
- topic (s3b:542, s3c:544) → F4; see **slug** and **category**.
- `claim_type` (s4b:447), `current_session()` (s5:47), `observed_terms` stage (s5:316), session column (s5:308), `base_taxonomy_*` names (s3a:418) → F3.
- `E-##`, `E-n`, A-SIZE, rule and item identifiers (s3c:504), LPA/ID/COM/ALL codes (s2a:465) → F4 (id spaces); the owner's item code is entered here under **code**.
- design scale / Population Mode / mode (s2a:159, s3c:184, s4a:60) → F2.
- best practice → F2; code as a tier → F2.

---

# Part 2 — GLOSSARY ENTRIES (for `governance/glossary.md`)

## 1. The owner's example words

### page
- **Means:** A page of the website about one item ("the website has a page on ramps"); an item page is the specification for that item, rendered from the database.
- **Authority:** Owner statement 2026-12-07 (O1); PS:4855 (owner 2026-10-30).
- **Not:** a page of a source — `term_aliases.source_page`, locator columns — say "source page"; the spec page's "sections" or "facets" — `architecture/navigation-modes.md`, `architecture/page-templates.md` — say "page section".
- **Status:** RULED

### item
- **Means:** The thing a page is about and discusses how to execute, by a quantitative method, a spatial strategy or otherwise; a ramp is one. An item sits under a category and carries a code (see **code**). It is never a container that findings are filed into.
- **Authority:** Owner statements 2026-12-07 (O1, O4, O5, O6, O12); CLAUDE.md §6 (`items` is a render aggregate derived from specifications).
- **Not:** the prior-version Part-4 item and its layer — `CLAUDE.md` §7, `_archived/references/part04-item-index.md` — retired; `<stage>-item` (evidence item, judgment item) — D-0168, D-0169, `scripts/db.py` — say "source" (evidence) and "extraction" (judgment); an item code `[A-Z]-NN` met in the corpus — prior-version content, say "prior-version code"; a unit of work or report column in skills — `.claude/skills/prose-style-checker/SKILL.md:6`, `.claude/skills/evidence-auditor/SKILL.md:115` — say "parameter" or "page"; a physical product — `architecture/schema-spec.md:651` — historical; a list entry (approval item, PR item, gap item) — ordinary English, keep it out of data-model prose.
- **Status:** RULED (whether an item is the same thing as an **element**: OWNER DECISION NEEDED)

### category
- **Means:** The group an item sits under (circulation); the topic area of a parameter. In the code scheme a category carries a one-letter label; which letter, and who assigns it, is open.
- **Authority:** Owner statements 2026-12-07 (O1, O2, O3, O4, O5, O12); OD-69 (PS:7764); owner 2026-11-28 (categories are domains, PS:9095).
- **Not:** a prior-version item-code letter A–K — `architecture/schema-reconciliation.md:50`, `decisions/DR-2026-07-20-intra-category-cross-test.md:40` — retired, no old letters carry over (O3); a "named cluster of parameters" — `.claude/skills/connection-discovery/SKILL.md:49` — say "category" in the owner's sense or "cluster"; a column named `category` in `gaps`, `decisions` or `base_taxonomy_identity` — schema — say `<table>.category` (see F3); the category of a judgment item — superseded.
- **Status:** RULED (where a category is stored: no table holds it; `terms.domain` is an [ASSUMPTION] of O1 reading 2)

### specifications (the umbrella)
- **Means:** The owner's umbrella over categories and items: "the items and categories are under the umbrella of specifications".
- **Authority:** Owner statement 2026-12-07 (O1, O4, O5); O10 reading 2.
- **Not:** the stage `specification` or the table `specifications` — see **specification and determination**; say "the specification stage" or "`specifications`".
- **Status:** RULED (that it names a section or body of the book is an [ASSUMPTION] of O1 reading 3)

### lens
- **Means:** A way of navigating a page by who is reading: person with disability, advocate, architect and the like (the audience lens).
- **Authority:** Owner statement 2026-12-07 (O1, O4, O5); PS:4841 (owner 2026-10-30).
- **Not:** the three disability frames (identity, ICF, access need) — `CLAUDE.md` §6, schema lens columns — say "approach" in prose, "lens column" for the schema object (see **lens columns**); an adversarial-review angle — `adversarial_findings.lens`, `.claude/agents/antagonist.md:53` — say "adversarial lens" (qualified, always); four lens columns with medical — `governance/retired-vocabulary.yaml:174-175`, `architecture/conformance-schema-findings.md:116`, `architecture/meta-scripts-spec.md:39`, `scripts/db.py:12006` — superseded, three remain; the disability ↔ function toggle — `governance/held-tensions.md:136` — retired with axes; a methodological viewpoint (cultural, audit) — ordinary English, say "viewpoint".
- **Status:** OWNER DECISION NEEDED (O1 makes lenses reader roles; O10 keys determinations on "parameter-by-lens", where the lens is a lens column)

### approach
- **Means:** A frame for processing the information: access needs, disability identity, ICF/functional codes. The browsing reader chooses one.
- **Authority:** Owner statement 2026-12-07 (O1, O4, O5); PS:8412 (owner 2026-11-22). Schema form: the three lens columns.
- **Not:** a design method shown like a value — PS:6839 ([ASSUMPTION]) — superseded, say "provision" or "method".
- **Status:** RULED

### parameter
- **Means:** A quantitative design variable: one measured quantity with a kind (a ramp's slope). It is the subject a determination is keyed on, held in `base_parameters`, whose row points at its name in `terms`.
- **Authority:** Owner statement 2026-12-07 (sixth, O6, withdrawing O1 reading 6); OD-24; PS:1317 (owner 2026-08-26); schema `base_parameters`.
- **Not:** a practice, placement or spatial strategy — O1 reading 6 — superseded, say "provision"; a free-text or slug column, or a sub-part of an item — `architecture/schema-reconciliation.md:51`, `architecture/navigation-modes.md:64` — historical; a spelling variant ("grab bar" twice) — say "form" (see **form**); the owner's "terms/parameters" lists — say which: a `terms` row or a `base_parameters` row.
- **Status:** RULED

### provision
- **Means:** The qualitative or spatial counterpart of a parameter: how to place, locate or install something, or whether it is present (a hearing loop). Never a parameter, and never declined for lacking a quantity. Where a provision's content lives is open.
- **Authority:** Owner statement 2026-12-07 (O6); OD-56; schema `term_relations.kind` (`element has provision`).
- **Not:** a clause of an instrument — OD-31 usage — say "clause"; "tiers of provision" — `.claude/skills/prose-style-checker/SKILL.md:52` — ordinary English, say "levels".
- **Status:** RULED

### code (item code)
- **Means:** An item's label: its category's letter, a hyphen and the item's number, as in C-04. The number is the item's position in its category, so it moves when the category changes; until the website is live a code is a position, not a stable address, and is not stored or cited in a durable record. What orders the items, who assigns a letter, and what counts as live are open.
- **Authority:** Owner statements 2026-12-07 (O2, O3, O4, O12).
- **Not:** a prior-version code (E-08, A-03) — `CLAUDE.md` §7, `architecture/page-templates.md:32` — prior-version content, never a new code, no letter carries over (O3); a lens code (`identity_code`, `icf_code`, `needs_code`) — schema — say "lens code"; a building code or `evidence_type = 'code'` — see **code as a tier** (F2); a jurisdiction or language code — see F3; another `E-`, `C-` or `R-` id space — see section 5.
- **Status:** RULED

## 2. Pipeline and data-model words

### stage
- **Means:** One of the seven pipeline stages named in `governance/pipeline-contract.yaml` `stages:` and rendered as `CLAUDE.md` §3's SPINE line.
- **Authority:** D-0167 (`decisions/DR-2026-08-27-seven-stage-spine-base-is-first.md`); `governance/pipeline-contract.yaml:18`.
- **Not:** an earlier five- or six-stage list — `decisions/DR-2026-07-13-pipeline-contract.md:24`, `decisions/DR-2026-08-24-scaffolding-is-phase-specific.md:235` — superseded; a workplan phase (Stage 0, A, B, C, 0.5, 4.3) — `governance/doctrine-recheck.md:28`, `governance/migration-survival.md:16` — say "workplan phase"; a building-project design stage — `schemas/enums.py:264` (`DesignStage`) — say "design stage"; the adherence log's "stage N" — `governance/pipeline-contract.yaml:342` — say "adherence-log step"; "provisional is a stage" — PS:4854, `.claude/skills/run-pipeline/SKILL.md:439` — a reading's state, say "state".
- **Status:** DERIVED

### layer
- **Means:** One of the owner's five project layers, Layer 0 to Layer 4 (`CLAUDE.md` §3).
- **Authority:** Owner ruling 2026-09-09 (`CLAUDE.md` §3; `references/project-standards.md`, 2026-09-09).
- **Not:** `layer-N` table bucketing — `CLAUDE.md:239` — retired; taxonomy Layer 1 (axes) and Layer 2 (profiles) — `governance/functional-taxonomy.md:13`, `:125` — retired with axes; three runtime layers plus a data layer — `architecture/project-architecture-guidebook-v2.3.md:14`, `:24` — stale, say "runtime precedence" or "data store"; the item layer — retired; demand, parameter, access-needs, conditioning layers — ordinary English, name the table or concept.
- **Status:** RULED

### cell
- **Means:** A table cell: the intersection of one column and one row.
- **Authority:** Owner statement 2026-12-07 (eighth, O8); `CLAUDE.md` rule 5 (owner 2026-08-24) and §4 (owner 2026-11-06).
- **Not:** the unit a determination is keyed on — `CLAUDE.md:371`, `governance/mission-and-epistemics.md:111`, `governance/evidence-architecture.md:116`, `.claude/skills/run-pipeline/SKILL.md:382`, `scripts/db.py:335` — say "parameter-by-lens"; parameter × population, item × population, parameter × population × outcome — `schemas/enums.py:135`, `architecture/schema-spec.md:136`, `.claude/skills/supersession-audit/SKILL.md:163` — retired; slug × jurisdiction × language coverage — `decisions/DR-2026-07-24-lang-jur-map-roles.md:67`, `.claude/skills/multilingual-research/SKILL.md:60`, `governance/functional-taxonomy.md:400` — stale, no ruled name; a base matrix position — PS:5191 — stale, no ruled name; source × parameter reading — `scripts/migrations/142_deferred_acts_standing_by_cell.sql:19` — stale, no ruled name; identity × need × ICF — `scripts/migrations/165_identity_need_icf.sql:12` — stale, the row is a `identity_need_icf` triple; a page content unit — `governance/audience-priority.md:108` — say "content block".
- **Status:** RULED (names for the other crossings: OWNER DECISION NEEDED)

### parameter-by-lens
- **Means:** A parameter crossed with at least one lens column: the unit a determination is keyed on, and the key of a `specifications` row. Its states are those `CLAUDE.md` §6 lists.
- **Authority:** Owner statement 2026-12-07 (tenth, O10); schema `specifications` (`parameter_id NOT NULL`; `COALESCE(identity_code, icf_code, needs_code) IS NOT NULL`).
- **Not:** "cell" — `CLAUDE.md:371` and the carriers under **cell** — stale; "specification" for the unit — O8 — superseded.
- **Status:** RULED (that the four states are its states is an [ASSUMPTION] of O10 reading 3)

### specification and determination
- **Means:** *Specification* names the sixth stage, and `specifications` the table whose row records the determination for one parameter-by-lens (answer, marker, state); the owner also uses "specifications" for the umbrella (section 1). A *determination* is that computed answer: the ideal identified within all the evidence, with its quality graded; it is computed, not written.
- **Authority:** D-0167; schema `specifications`; `CLAUDE.md` §6 (owner 2026-09-09); PS:7212 (owner 2026-11-14); O10 reading 2.
- **Not:** "not a stage, a table judgment writes" — `decisions/DR-2026-08-24-scaffolding-is-phase-specific.md:235` — superseded; a per-(item × population) record rolling up into an item — `governance/conceptual-model.md:93` — retired; the singular `specification` entity table — `architecture/schema-spec.md:215` — never shipped; a Part-4 marked value or BPC numerical value — `governance/mission-and-epistemics.md:136`, `governance/project-instructions-v10_14.md:124` — retired, say "determination"; a model's act of determining — `.claude/skills/cross-population-conflict-mapper/SKILL.md:19` — say "synthesis"; a judgment-stage soundness verdict — say "judgment"; a design document — ordinary English, name the file; a draft test page — PS:9483 — say "draft page".
- **Status:** OWNER DECISION NEEDED (narrow: whether "determination" stays the noun or yields to "specification", PS:7232 [ASSUMPTION])

### claim
- **Means:** No single sense governs. In data-model prose, name the column: an extraction whose `figure_role` is `claim`; a `claim_type` value; the `claim_attacked` of an adversarial finding.
- **Authority:** Schema CHECKs on `source_value_extractions.figure_role`, `.claim_type`; `adversarial_findings.claim_attacked`.
- **Not:** Co-1 or T1 "claim types" (preference, mechanism) — `governance/evidence-architecture.md:41` — evidence doctrine, see F2; "qualitative claim" — O6 ACTION 3 — undefined; "every claim row" in the render — `.claude/skills/run-pipeline/SKILL.md:432` — ambiguous, say which rows.
- **Status:** OWNER DECISION NEEDED

### extraction
- **Means:** A `source_value_extractions` row: what one source asserts for one parameter, recorded at judgment.
- **Authority:** `CLAUDE.md` §3 (judgment row, line 257); schema `source_value_extractions`.
- **Not:** an evidence-stage row — superseded; "judgment item" — D-0168 — say "extraction".
- **Status:** DERIVED

### term
- **Means:** A `terms` row: a canonical concept in the controlled vocabulary.
- **Authority:** Schema `terms`.
- **Not:** a verbatim phrase from a source — `observed_terms` — say "observed term"; a search term — `search_executions.terms_used` — say "search term"; the owner's "terms/parameters" — say which table.
- **Status:** DERIVED

### alias
- **Means:** A written form of a term, held in `term_aliases.alias`; its provenance columns say whether it is attested vocabulary or a flagged search aid.
- **Authority:** Schema `term_aliases`; PS:5192–5197 (owner 2026-11-06, seventh).
- **Not:** a relation between concepts — PS:612 — a shared alias is a collision, never a link.
- **Status:** DERIVED

### form
- **Means:** One `term_aliases` row (`form_id`): one written form of a concept in a language and jurisdiction.
- **Authority:** Schema `term_aliases.form_id`; PS:5165 (owner 2026-11-06, sixth).
- **Not:** a quantity's notation (ratio, percent) — PS:3659 — say "notation"; a storage form — ordinary English.
- **Status:** DERIVED

### lens columns
- **Means:** `identity_code`, `icf_code` and `needs_code`, carried by every table that attaches a determination or extraction to a group of disabled people, with at least one stated; the schema form of the owner's three approaches.
- **Authority:** Owner ruling 2026-08-28, D-0182, owner 2026-11-16 (`CLAUDE.md` §6); schema CHECK on `specifications`.
- **Not:** four lens columns with `medical_code` — `governance/retired-vocabulary.yaml:174-175`, `architecture/schema-spec.md:121` — superseded (migration 138); `adversarial_findings.lens` — a different column, see **lens**.
- **Status:** DERIVED

### identity
- **Means:** Disability identity, one of the three approaches; the `identity_code` lens column, pointing at `base_taxonomy_identity`.
- **Authority:** Owner statement 2026-12-07 (O1); owner ruling 2026-08-28; schema.
- **Not:** a source's bibliographic identity — `CLAUDE.md:256` — say "source identity"; a concept's neutral id — PS:5441 — say "concept id"; "population" — retired word, see **population**.
- **Status:** RULED

### population
- **Means:** Retired as the name of the identity approach: say "identity".
- **Authority:** Owner ruling 2026-08-28 (PS:2454); `CLAUDE.md` §6.
- **Not:** the identity approach — `skills/voice-style_SKILL.md:201`, `.claude/skills/run-pipeline/SKILL.md:430`, `scripts/db.py` `--population` arguments — say "identity"; a design-scale value `population` — `specifications.design_scale` CHECK — stands, see F2; a study's participants or served group — `evidence_population_match.study_population`, `.target_population` — stands (PS:4463), see F3.
- **Status:** RULED

### element
- **Means:** No single sense governs. Live senses: a building component (door, handle) whose row points at its term (OD-49); the "element" of `term_relations` kinds `element has parameter` and `element has provision`; and OR-14's "element (a ramp)", which the owner's example calls an item.
- **Authority:** OD-49; OR-14, OR-14b; PS:612; schema `term_relations.kind`.
- **Not:** a page or HTML element, or a render-contract element E0–E16 — `.claude/skills/run-pipeline/SKILL.md:416` — say "page element"; a shared feature in a relation — ordinary English.
- **Status:** OWNER DECISION NEEDED

### row
- **Means:** A table row.
- **Authority:** Owner statement 2026-12-07 (O8).
- **Not:** no other live sense was found.
- **Status:** RULED

### value
- **Means:** A number recorded in a determination or extraction (`specifications.value_min`, `value_max`; `source_value_extractions.claimed_value`).
- **Authority:** Schema.
- **Not:** moral values — ordinary English; value/process/figure/goal — superseded by `figure_role` (F3); "value" versus "finding" — name the `figure_role`.
- **Status:** DERIVED

### practice
- **Means:** Retired as a category noun: say "provision" (or "qualitative claim").
- **Authority:** Owner statement 2026-12-07 (O6 ACTION 3).
- **Not:** practice as a kind of parameter — O1 reading 6 — superseded; practice-value — `governance/held-tensions.md:318` — stands in that document's sense; the practitioner practice-stream (Co-3) — `governance/tier-system.md:115` — see F2; best practice — see F2.
- **Status:** RULED

### session
- **Means:** One Claude chat session. Its identifier is the stem `session_YYYY-MM-DD-<slug>`: bare in the database, with `.md` in pointers and `emit_data_migration --session`.
- **Authority:** Owner statement 2026-12-07 (seventh, O7); `CLAUDE.md` §7.
- **Not:** a numbered session file — `.claude/skills/session-consolidator/SKILL.md:148` — stale; a counted "working session" — `.claude/skills/doctrine-recheck/SKILL.md:47` — stale; a workplan sitting — `governance/repo-strategy-revision-co.md:28`, `architecture/schema-spec.md:987` — say "workplan step"; a recheck record — `schemas/doctrine_recheck.py:112` — say "recheck"; a branch slug — say "branch"; a batch — say "batch" (F4).
- **Status:** RULED

### slug
- **Means:** A research topic, a `slugs` row. It guides searches, not what is mined from a source.
- **Authority:** Schema `slugs`; `governance/research-contract.yaml:316` (owner 2026-10-09).
- **Not:** the slug part of a session stem or branch name — `CLAUDE.md:434` — ordinary; an attestation file stem — `CLAUDE.md:93` — an artefact name; one population per slug — `governance/population-taxonomy.md:136` — superseded; a URL segment, entity id or parameter name — `architecture/schema-spec.md:69`, `architecture/schema-reconciliation.md:51` — historical; a category's "topic area" — see **category**.
- **Status:** DERIVED

### render
- **Means:** The seventh stage: book surfaces read from the database when rendered. No committed file is one.
- **Authority:** Owner 2026-08-27 (`CLAUDE.md` §3).
- **Not:** committed generated files — `governance/check-registry.yaml:29-35` — stale, contradicts the ruling.
- **Status:** RULED

### surface
- **Means:** Always qualified: the *reading surface* is the files a session reads (`CLAUDE.md` §7); *book surfaces* are rendered output (`CLAUDE.md` §3).
- **Authority:** `CLAUDE.md` §3, §7.
- **Not:** a deployment surface (claude.ai chat) — `architecture/project-architecture-guidebook-v2.3.md:9` — stale.
- **Status:** RULED

## 4. Keys and enum values (F1's share)

### base
- **Means:** The first stage: the vocabularies and registries every other stage points into, standing where the owner would otherwise ask for a topic directly; it grounds itself.
- **Authority:** D-0167 (PS:2306); `CLAUDE.md:10`; PS:8127 (owner 2026-11-20).
- **Not:** "base is not a stage" — PS:2849 — stale; `extraction_relations.input_role = 'base'` — schema CHECK — say "base input" (F3); an alias "base route", a git diff base (`@BASE@`) — qualify.
- **Status:** RULED

---

## Owner decisions needed (F1)

Recommendations follow O11: a hyphenated relationship term first, a new word only where no relationship is named. None of these answers an [OPEN] item.

1. **lens versus approach.** Competing: O1 (lenses are reader roles; identity/ICF/access need are "approaches") against O10, the later entry ("parameter-by-lens", "at least one lens column"), `CLAUDE.md` §6, the schema's lens columns and `scripts/dbcore.py:1456`. Carriers: `CLAUDE.md:386`; every file under **lens** sense 3. Recommendation: keep "parameter-by-lens" as the owner's latest word and read its "lens" as the schema's lens column. In prose, bare "lens" is a reader role and "approach" one of the three frames. If the owner wants the example carried through, the hyphenated alternative is "parameter-by-approach".
2. **item versus element.** Competing: O1 (a ramp is an item) against OR-14/OR-14b (a ramp is an element whose page derives from its parameters) and OD-49 (an element is a building component); `term_relations.kind` uses `element has parameter`/`element has provision`. O1 reading 1 equates them as an [ASSUMPTION]. Recommendation: item is the page subject; element is the building-component term. Name the link to its parameters "item-parameter" and to its provisions "item-provision" if an item is an element term, and keep `element has …` if it is not. Ask whether every item is an element term.
3. **names for the other crossings formerly called "cell".** Competing: no ruled name since O8. Carriers: `decisions/DR-2026-07-24-lang-jur-map-roles.md:67`, `.claude/skills/multilingual-research/SKILL.md:60`, `governance/functional-taxonomy.md:400`, PS:5191, `scripts/migrations/142_deferred_acts_standing_by_cell.sql:19`, `scripts/migrations/165_identity_need_icf.sql:12`, `search_executions` DDL comment. Recommendation (hyphenated, as O10): "slug-by-jurisdiction-by-language" (coverage), "concept-by-language-by-jurisdiction-by-form" (base matrix), "source-by-parameter" (reading), "identity-need-ICF" (already the table name `identity_need_icf`), "search-by-target" for a search's coverage. [UNVERIFIED: the search cell's coordinates are not stated in the DDL comment.]
4. **determination as a noun.** Competing: `CLAUDE.md` §6 (owner 2026-09-09, "a determination is computed"), O10's own wording, `determination_gates`, `v_determination_provenance`, `v_open_determination_gates` against PS:7232 (owner 2026-11-14: "stage tools should match the actual name of the stage"; the noun reading is an [ASSUMPTION]). Recommendation: keep "determination" for the computed answer (the content of a `specifications` row) and "specification" for the stage, the table and the umbrella. Rename stage tools only if the owner confirms PS:7232's reading. No relationship is named here, so no hyphenated term applies.
5. **claim (bare) and O6's "qualitative claim".** Competing: `figure_role = 'claim'`, `claim_type` (three tables), `adversarial_findings.claim_attacked`, Co-1/T1 claim types, O6's "qualitative claim". Recommendation: never write bare "claim" in data-model prose; name the column. Ask whether O6's "qualitative claim" means an extraction with `claim_type = 'qualitative'` or a provision's statement (which O6's [OPEN] on where provision content lives already leaves undecided).
6. **`<stage>-item` (evidence item, judgment item).** Competing: owner 2026-08-27 (PS:1495), D-0168, D-0169, `scripts/db.py` against O1/O5's item. Recommendation: say "source" for the evidence item and "extraction" for the judgment item, the nouns D-0168 itself equates them with. "<stage>-item" is hyphenated, but "item" is now the page subject, so it relates the wrong thing.

Open in the ledger, listed and not answered: what orders items within a category, who assigns a category's letter, what counts as the website being live (O12; O2; O3); where a provision's content lives (O6); whether `assess_cell` can compute a determination for a parameter with no quantity (O1, as O6 reading 4 left it); the design-mode "Tier 0/1/2" (O9, F2).
