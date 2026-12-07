# Slice s3a-standards-1 — `references/project-standards.md` lines 1–3219

Read in full, in chunks, lines 1–3219 (the 2026-09-13 weighted-average entry straddling line 3200 ends at 3217; separator at 3219).
Live-schema checks were made read-only against `data/guidebook.db` (`PRAGMA table_info`, `foreign_key_list`, `sqlite_master`) to say whether a ruled name is live; those results are marked "schema check".
All file:line refs are `references/project-standards.md` unless stated. Later rulings (lines 3220+) are outside this slice, so "live" below means "not superseded within this slice, and/or present in the live schema".

---

### TOKEN: item   (variants: items, `items` table, item code `[A-Z]-NN`, item specification, `<stage>_items`, research-item, evidence-item, judgment-item, synthesis-item, specification-item, render-item, judgment item, `term_item_links`, `item_population_links`, `room_items`)
- type: homonym + scope-drift + retired-live
- senses:
  1. Part-4 design element entry with a bare category-prefix code | "Item codes use bare category prefix only (A-01, B-06, etc.). No volume-part prefix" | :61 | authority: pre-session RULE | retired (item layer dropped; CLAUDE.md §7)
  2. "item specification" — the Part 4 prose deliverable per item | "Every item specification, every BPC synthesis, every piece of guidebook prose must be evaluated against this standard" | :8 | authority: Core Doctrine 2026-04-24 | superseded in substance
  3. candidate judgment object (owner parenthesis) | "keying from a judgment item (if we use the word item)" | :1235-1236 | authority: owner ruling 2026-08-25 | superseded by sense 4
  4. `items` = Part-4 render rollup, not a key | "`items` is the render rollup the entity model already calls it" | :1317 | authority: owner ruling 2026-08-26 | superseded (table dropped)
  5. `<stage>_items` = each stage's hand-off object | "just call them whatever their stage is and add -item … evidence-items get judged in judgment. these judgments are judgment-item" | :1495-1497 | authority: owner ruling 2026-08-27 | live as ruling; no `*_items` tables exist (schema check)
  6. `items` holds design provisions, conflating element, parameter and determination | "`items` conflates **three** things — the element (*door*), the parameter (*STC*), and the determination (*≥35*)" | :2075-2076 | authority: owner ruling 2026-08-27 (diagnosis) | historical
  7. ordinary "list entry" (queue items, note items, register items) | "Fable 5.1 to adjudicate and resolve all items that are presented to me" | :2862 | authority: D-0188 | live, ordinary
- self-flagged: yes — "`items` is retired as a table name outright — the word was the ambiguity." :1590-1591; also :1986
- confusion risk: high | Reading `evidence_items`/`judgment_items` or a "judgment item" as the retired Part-4 item reintroduces the container whose name states its answer.
- confidence: high | Each sense is quoted with its own ruling date.

### TOKEN: specification   (variants: specifications, `specifications` table, specification stage, `specification`/`Specifications` stage id, item specification, specification-items, spec)
- type: scope-drift + homonym
- senses:
  1. a guidebook prose/value statement in Part 4, governed by Design Modes | "Design Modes governs all specifications. Universal Mode = Universal Design / Code Compliance (population-agnostic, fixed values)" | :14 | authority: pre-session RULE | live as doctrine
  2. a table, explicitly not a stage | "**Not a stage.** `specifications` is a table that `judgment` writes" | :1025 | authority: owner ruling 2026-08-25 | superseded
  3. a pipeline stage after synthesis | "The pipeline is SIX stages, and `specification` is one of them — after synthesis, not inside judgment." | :1451-1452 | authority: owner ruling 2026-08-27 | live (CLAUDE.md spine)
  4. stage id spelled plural by owner, singular by selection | "The stage id is SINGULAR: `specification`. Owner selection, against their own earlier wording." | :2375-2376 | authority: owner selection 2026-08-27 | live
  5. the "deliverable table", keyed first (item × population), then canonical parameter | "**This is the deliverable table.**" | :780 | authority: measurement 2026-08-23 | key since changed (schema check: `parameter_id` + lens columns)
- self-flagged: yes — :2336-2337 flags the plural/singular id.
- confusion risk: high | "specification" can mean a book sentence, a table row, or a stage, and the 2026-08-25 "not a stage" ruling is still quotable.
- confidence: high

### TOKEN: determination   (variants: determination engine, the determination, determined)
- type: homonym + scope-drift
- senses:
  1. a `specifications` row | "`specifications` — the determination" | :1512 | authority: measurement table 2026-08-27 | live
  2. judgment's per-extraction soundness verdict | "there is no table today holding a per-extraction determination of soundness and weight" | :1579-1580 | authority: agent text under ruling 2026-08-27 | conflicts with sense 1
  3. owned by judgment, not synthesis | "**`judgment`** | Restored as its own stage. Determination is not folded into synthesis" | :1024 | authority: owner ruling 2026-08-25 | superseded by six/seven-stage spine (specification after synthesis)
  4. the value encoded in a legacy item name | "42 of 93 distinct names carrying a determination" | :1615 | authority: DR-2026-08-19:127 | retired surface
  5. computed state, not hand-assigned | "the determination is COMPUTED, not hand-assigned" | :2684 | authority: owner ruling 2026-09-09 | live
- self-flagged: no
- confusion risk: high | A "determination" of a source's soundness (judgment) can be mistaken for the specification-stage determination and written to the wrong stage.
- confidence: medium | Sense 2 is agent prose, not owner wording.

### TOKEN: parameter   (variants: `parameter`, `parameter_canonical`, canonical parameter, design parameter, dimensional parameter, functional parameter, ambient parameter, environmental parameter, parameter registry, `base_parameters`, `base-parameter-vocabulary`)
- type: homonym + scope-drift
- senses:
  1. the OT's functional parameter that resolves a range | "OT assessment determines position within [range] based on [functional parameter]" | :172 | authority: RULE 2026-04-26 | live doctrine
  2. a conflict domain (environmental parameter) | "Cross-population conflicts searched by CONFLICT DOMAIN (12 environmental parameter conflicts), not by population pair." | :178 | authority: RULE 2026-03-28 | live?
  3. a controlled-vocabulary term counterpart of an element | "A parameter and its element are distinct terms" | :612 | authority: DR-2026-07-25 controlled vocabulary | live
  4. the judgment object/determination key | "The judgment object is the **canonical parameter**" | :1317 | authority: owner ruling 2026-08-26 | live (schema: `specifications.parameter_id`)
  5. two columns on extractions: `parameter` (NOT NULL identity) vs `parameter_canonical` (nullable, unvocabularied) | "`parameter_canonical` has **no CHECK, no registry table, and no writer**" | :1350 | authority: measurement 2026-08-26 | superseded by `base_parameters` (schema check)
  6. registry staged at base, not judgment | "The parameter registry sits at `base`, not at `judgment`." | :2631 | authority: owner ruling 2026-09-09 | live
- self-flagged: yes — :612 (parameter ≠ element); :1352-1353 ("corridor clear width" vs "clear corridor width" become two determinations)
- confusion risk: high | Keying on `parameter` vs `parameter_canonical` vs `base_parameters.parameter_id` gives three different joins for one concept.
- confidence: high

### TOKEN: element   (variants: design element, construction element, `base_elements`, "elements" in owner aporia, `term_relations.kind` 'element has parameter')
- type: homonym + scope-drift
- senses:
  1. the design thing a reader thinks about | "does it help the reader ask better questions about this design element?" | :8 | authority: Core Doctrine 2026-04-24 | live, informal
  2. vocabulary concept paired with a parameter | "TERM-002 (corridor width) ↔ TERM-048 (circulation route)" | :612 | authority: DR-2026-07-25 | live (term layer)
  3. third level of `base_building` | "construction elements (eg door, door handle, window, floor) are what I wanted for that table" | :2056-2057 | authority: owner ruling 2026-08-27 | ruled; `base_elements` absent (schema check)
  4. owner's list of things not to presuppose | "we do not want to presuppose categories/concepts/approaches/elements/techniques/practices" | :2010 | authority: owner 2026-08-27 | ordinary
- self-flagged: no
- confusion risk: medium | An "element" term in `terms` and an element row in an (unbuilt) `base_elements` table would be two homes for "door".
- confidence: medium

### TOKEN: stage   (variants: Stage 0, Stage A/B/C, A3–A13, stage id, `stage_id[:3]` prefix, STAGE_TRANSITION, five/six/seven stages, `evidence-collection`, `collection`)
- type: homonym + scope-drift
- senses:
  1. project-governance phase (Stage 0, Stage A phases A3–A13) | "Every Stage A governance phase that defines an entity type, taxonomy, or state machine co-produces" | :492 | authority: CO-0008 2026-04-26 | retired
  2. five pipeline stages (owner, 08-24) | "research to evidence to synthesis to specifications to render" | :1017 | authority: DR-2026-08-24 §2.2 | superseded
  3. five stages with judgment, no specification | "research → evidence collection → judgment → synthesis → render" | :1010 | authority: owner ruling 2026-08-25 | superseded
  4. six stages | "you research slugs, evidence research, judge evidence, synthesize judgments, specify syntheses, and render specifications." | :1454-1455 | authority: owner 2026-08-27 | superseded same day
  5. seven stages, base first | "**`Base · Research · Evidence · Judgment · Synthesis · Specifications · Render`**" | :2300 | authority: owner 2026-08-27 | live
  6. machine stage id `collection` vs ruled "evidence collection" | "stage 2 is **evidence collection**, not bare *collection*" | :1036-1037 | authority: 2026-08-25 | superseded (CLAUDE.md spine: `evidence`)
  7. "stages are table buckets, not phases" | "the stages are table buckets, not phases… a walk re-enters them" | :1047-1048 | authority: pipeline-map antagonist 2026-08-21 | live as re-entrancy
- self-flagged: yes — "A table is never a stage." :2311; "Substrate is not a stage" :1039
- confusion risk: high | Counts and table assignments derived under one spine (e.g. "43/37") get quoted under another; :2324-2325 records exactly that.
- confidence: high

### TOKEN: layer   (variants: Layer 0–4, two-layer taxonomy Layer 1/Layer 2, `layer-N`, profile layer, base layer, building layer, demand layer, taxonomy layer, LAYERS)
- type: homonym
- senses:
  1. taxonomy layers: axes = Layer 1, profiles = Layer 2 | "FROM the functional axes (Layer 1 of the two-layer taxonomy, `governance/functional-taxonomy.md`)" | :561 | authority: DR-2026-07-22 | superseded terminology
  2. pipeline-map stages as layers | "these are LAYERS a walk re-enters, not phases it passes through." | :2020 | authority: pipeline-map.yaml:78 (2026-08-21) | retired (map archived)
  3. `layer-N` table bucketing | "where it means that file's old table-to-stage bucketing. It is **not** this five-layer model." | :2607-2609 | authority: owner ruling 2026-09-09 | retired
  4. five project layers | "**Layer 0** is Claude.md and tools/scripts that ensure that Layer 1's architecture/shape/pipelines/schema etc are working" | :2594 | authority: owner ruling 2026-09-09 | live
  5. base as "the layer every stage points into" | "the vocabulary is the layer every stage points into" | :2634-2635 | authority: 2026-09-09 | live, conflicts with sense 4 (base data would be Layer 3)
  6. a taxonomy family vs a lens | "**"taxonomy" names the layer and `identity` names the lens**" | :2472 | authority: 2026-08-28 | live?
- self-flagged: yes — "A name collision to know about. `layer-N` appears in frozen records" :2606
- confusion risk: high | "Layer 1" means functional axes in 2026-07 records and code architecture after 2026-09-09.
- confidence: high

### TOKEN: axis   (variants: axes, `axes` table, `axis_code`, AX-*, Axis-2, "work from axes", temporal axes, coverage axes)
- type: retired-live + homonym
- senses:
  1. functional demand dimension (ICF-anchored) | "A population is a mapping-confidence-weighted vector over axes, not a bucket." | :561 | authority: DR-2026-07-22 | superseded terminology
  2. population code scheme name | "the flat, community-organized Access-Taxonomy Axis-2 set (23 codes" | :573 | authority: DR-2026-07-23 | superseded
  3. ordinary descriptive word | "Language and jurisdiction coverage are distinct axes" | :123; "five temporal axes" :539 | authority: none | live (ordinary)
  4. ruling: never a domain identifier | ""Axis" is descriptive vocabulary, not a domain identifier." | :800 | authority: owner 2026-08-24 (§R8) | live
  5. still used as domain term after the ruling | "all 17 axes already declare ICF b-anchors, so the route is: ICD-11 block → the ICF b-code it impairs → our axis" | :2923-2924 | authority: 2026-09-11 entry | retired-live
- self-flagged: yes — :800-803; "AX-AMB … and AX-WHM … are not orthogonal" :1127-1128
- confusion risk: high | Bare `AX-*` codes hide co-spanned needs (:807-808) and the word asserts orthogonality the data lacks.
- confidence: high

### TOKEN: population   (variants: populations, population code, `population_code`, population mode, Population Mode, `populations` table, multi-population, profile)
- type: retired-live + scope-drift + homonym
- senses:
  1. population code scheme v1 (VIS/DEAF/DBL, IntD proxied, BAR excluded) | "VIS, DEAF, DBL are three distinct independent population codes." | :38 | authority: pre-session RULE | superseded
  2. flat 23-code scheme | "(23 codes: BLIND, DEAF, DEAFBLIND, MOB, LMB, SCI, MOVE, NDV, AUT, ADHD, ID, DEM, BRAIN, COM" | :573 | authority: DR-2026-07-23 | superseded in part (MOB)
  3. Design Mode name | "Population Mode = Population-Informed Inclusive Design (ranges; median as default)." | :14 | authority: pre-session RULE | live doctrine
  4. retired word, replaced by `identity` lens | ""Population" is retired vocabulary. The four lenses are `identity` · `icf` · `needs` · `medical`." | :2454-2455 | authority: owner 2026-08-28 | live as ruling; schema still `evidence_population_match` (schema check)
  5. study participants (not our taxonomy) | "`evidence_population_match.study_population` and `.target_population` grade **the paper's own participants**" | :2475-2476 | authority: 2026-08-28 | ruled rename to `study_group`/`served_group`
  6. profile vs population split | "The profile layer (Layer 2) is populated only with specific self-identified communities" | :561 | authority: DR-2026-07-22 | superseded
- self-flagged: yes — :2460 ("I had preserved the retired word in nine proposed table names")
- confusion risk: high | The word survives in table names, verbs (`add-population-match`) and Design Mode names while ruled retired.
- confidence: high

### TOKEN: MOB   (variants: AMB, WHEEL, mobility)
- type: retired-live
- senses:
  1. umbrella mobility code | "`MOB` — *"disabled people with mobility needs; wheelchair users"*" | :1194 | authority: DR-2026-07-23 | superseded
  2. split into AMB/WHEEL | "The mobility split is ratified as `AMB` / `WHEEL`, and the 31 links fan out to both." | :1291 | authority: owner 2026-08-25 | ruled
  3. still listed as identity-first umbrella | "BAR, LPA, TALL, NDV, MOB, COM and ALL are identity-first or umbrellas taking no anchor" | :3033-3034 | authority: 2026-09-11 correction | contradicts sense 2
- self-flagged: no
- confusion risk: medium | Schema check: `base_taxonomy_identity` holds `MOB` status `active` and no `AMB`/`WHEEL`, so the ruled split is not live in the slice's terms.
- confidence: medium | Later slices may record a reversal.

### TOKEN: lens   (variants: lenses, browsing lens, identity/icf/needs/medical lens, audit lens, adversarial lenses, lens column)
- type: homonym + scope-drift
- senses:
  1. adversarial-review perspective | "The antagonist attacks that recorded case through named lenses — existence, fidelity, independence, tier, population" | :642 | authority: RULE 2026-08-19 | live
  2. audit perspective | "adversarial audit (Fable 5), schema-correctness lens" | :1771 | authority: none | live, informal
  3. cultural framework | "Kawa = cultural lens." | :394 | authority: RULE 2026-04-09 | live doctrine
  4. user-selectable taxonomy (four, medical included) | "The four disability taxonomies are user-selectable BROWSING LENSES, and the medical model is included." | :1932-1933 | authority: owner 2026-08-27 (D-0170) | lens count superseded later (CLAUDE.md: medical deleted 2026-11-16)
  5. lens column, exactly one per row | "four typed columns, one per lens, with a CHECK that a row states exactly one" | :2490-2491 | authority: owner 2026-08-28 | superseded
  6. at least one | "Apply "at least one" (`COALESCE ... IS NOT NULL`), never "exactly one"." | :2584 | authority: D-0182 2026-09-01 | live
  7. switching mechanism: crossing maps → column | "D-0184 measured that traversal manufactures inference and made the lens a **column**" | :2888-2889 | authority: D-0184 | live
- self-flagged: yes — :2891-2892 ("A session reading D-0170 alone would have built the wrong thing")
- confusion risk: medium | An "audit lens" and a "taxonomy lens" share prose; the CHECK and switching mechanism changed twice.
- confidence: high

### TOKEN: mode   (variants: Universal Mode, Population Mode, Person Mode, Design Modes, "three modes", matcher modes `identifier`/`literal`/`phrase`, PROVISIONAL mode)
- type: homonym + synonym-split
- senses:
  1. Design Modes | "Universal Mode = Universal Design / Code Compliance … Person Mode = Person-Specific Co-Design" | :14 | authority: pre-session RULE | live doctrine
  2. the three cross-reference families (populations, access needs, ICF) | "cross-referencing itself against disability populations, access needs and ICF, ie all three modes." | :1236-1237 | authority: owner 2026-08-25 | superseded by "lens"
  3. retired-vocabulary matcher mode | "All three modes (`identifier`, `literal`, `phrase`) require a non-`[\w-]` character after the token" | :1410-1411 | authority: retired_vocabulary_audit.py | live
  4. citation-verifier default | "citation-verifier defaults to PROVISIONAL mode." | :68 | authority: pre-session | live?
- self-flagged: no
- confusion risk: high | "All three modes" (lenses) read against Design Modes produces Universal/Population/Person cross-references.
- confidence: high

### TOKEN: tier   (variants: Tier 1–6, T1–T6, Co-1, Co-2, T3-clinical, T3-grey, `tier` column, model-routing `{tier}/{effort}/{modifier}`, "Tier 2: OT assessment", "Universal Mode or Tier 1")
- type: homonym + scope-drift
- senses:
  1. evidence tier ladder | "Tier 2 = synthesis — (a) systematic reviews / meta-analyses AND (b) named-organisation evidence-based standards" | :17 | authority: tier-system.md, DR-2026-05-29 | live
  2. standards at T4–5, codes T6 (standards also in T2b) | "jurisdiction-evidence tier relationship (codes=Tier 6, standards=Tier 4-5)" | :536 | authority: A8 2026-04-29 | live; "standards" spans two tiers
  3. model-routing class | "standardised model-routing notation `{tier}/{effort}/{modifier}`" | :549; "`fable` added as a synthesis-capable tier" :606 | authority: A12; DR-2026-07-25 | live
  4. a step in the Person Mode handoff | "Population Mode default: [median]. Tier 2: OT assessment resolves position within range" | :204 | authority: RULE 2026-03-30 | live?
  5. tier as judgment output on an evidence row | "the **tier verdict is a judgment output**, but `tier` is a column on `evidence_sources`" | :1909-1910 | authority: owner 2026-08-27 | live (move queued)
- self-flagged: no
- confusion risk: high | "Tier 2" in a handoff flag or a routing string reads as the evidence tier and grades a cell.
- confidence: high

### TOKEN: marker   (variants: ●/◐/○, evidence marker, band, strength band, `○ Weak`, empty circle, half circle)
- type: scope-drift + synonym-split
- senses:
  1. three-marker membership mapping | "● = confirmed evidence base (T1, T2 both streams, T3-clinical, Co-1, Co-2). ◐ = … (T4, T5). ○ = grey … (T3-grey, … T6)." | :26 | authority: tier-system.md §5, 2026-07-13 | superseded (CLAUDE.md 2026-11-14: ◐ T3,T4; ○ T5,T6; ⚠)
  2. ○ conditional: unbacked code only | "It is when a code/regulatory input does not have research backing that it gets the empty circle." | :3129 | authority: owner 2026-09-13 | live?
  3. derived figure by weighted average | "If something has like two T1 and a single T4...it's probably a half circle." | :3180-3181 | authority: owner 2026-09-13 | live
  4. "band" as synonym for marker level | "§8 assigns bands by MEMBERSHIP, not by magnitude: T1/Co-1/T2/Co-2/T3-clinical → `●`; T4/T5 → `◐`; T3-grey/T6 → `○`." | :3195-3196 | authority: tier-system §8 | live
  5. older two-marker scheme | "the prior two-marker rule graded T4–6-only as ●" | :27 | authority: pre-2026-07-13 | retired
- self-flagged: no
- confusion risk: high | The ◐/○ membership in this slice disagrees with CLAUDE.md's 2026-11-14 mapping; a renderer following this ledger mis-marks T3/T5.
- confidence: high

### TOKEN: cell   (variants: specification cell, (item × population) cell, cell state, table cell, cross-product cell, corridor-width cell)
- type: homonym + scope-drift
- senses:
  1. a determination with a maturity state | "Whether a cell's state — `stated` / `provisional` / `pending` / `not_applicable` — is derived by a script" | :2697-2698 | authority: owner 2026-09-09 | live
  2. (item × population) grain | "supersedes the `(item × population)` cell grain" | :1239 | authority: owner 2026-08-25 | superseded
  3. a database table cell (pointer ruling) | "It is better to have a table cell point to another table cell than to rewrite." | :875-876 | authority: owner 2026-08-24 | live
  4. a cell of the research cross-product | "a search cannot today declare which cell of the cross-product it covered" | :970 | authority: 2026-08-24 | live?
- self-flagged: no
- confusion risk: medium | "One value per cell" (schema) and "cell state" (determination) collide in rules about cells.
- confidence: high

### TOKEN: source   (variants: sources, `base.sources`, `base_sources`, `evidence_sources`, `source_locators`, `source_ref`, source type)
- type: homonym + key-collision
- senses:
  1. research target (where to look) | "**none of these are evidence, and none of these are research. they are all prompts for research to target**" | :1967-1968 | authority: owner 2026-08-27 | ruled; table absent (schema check)
  2. an admitted document (evidence item) | "**the source** — one row per document, carrying the reference ID and identifiers" | :1891 | authority: owner 2026-08-27 | live (`evidence_sources`)
  3. clue/identifier index | "`source_locators` — it *is* the identifier home" | :789 | authority: 2026-08-23 | live
  4. duplicate column of ref_id | "`evidence_population_match` carries **both `source_ref` and `ref_id`, identical in all 25 rows**" | :1801 | authority: measurement 2026-08-27 | live defect?
- self-flagged: yes — "NOMENCLATURE HAZARD … "Sources" is doing two jobs" :1984-1987; "Settle the `sources` name collision before the table is created." :1993-1994
- confusion risk: high | Target-registry rows read as evidence would be cited.
- confidence: high

### TOKEN: source_locators   (variants: clue store, clues table, `base.clues`, lead, research item, research_items, identifier index, identifier home)
- type: synonym-split
- senses:
  1. identifier index | "`source_locators.doi` | 441 | the identifier index" | :734 | authority: measurement 2026-08-23 | live
  2. clue store / clues table | "The clue store exists to be copied out of." | :919; "The clues table is a historical artifact." :921 | authority: owner 2026-08-24 | live
  3. research stage hand-off "lead" | "`source_locators` — the lead" | :1510; "`research_items` (`source_locators`)" :1576-1577 | authority: 2026-08-27 | live?
  4. base-layer clues (move refused) | "`base.clues` is not moved to substrate" | :1918 | authority: owner 2026-08-27 | live
- self-flagged: yes — "this key would make it the root of every citation walk" against the DR-2026-08-06 demotion :1758-1759
- confusion risk: medium | Whether a clue is a research-stage lead or base vocabulary decides whether a determination may cite it.
- confidence: medium

### TOKEN: evidence item   (variants: evidence-items, `evidence_items`, `evi_items`, evidence)
- type: scope-drift
- senses:
  1. the extracted claim (`source_value_extractions`) | "`evidence-collection` | research-items | **evidence-items** — "the paper says 1200 mm"" | :1467; "`evidence_items` (`source_value_extractions`)" :1576-1577 | authority: owner 2026-08-27 (morning) | superseded
  2. the source document | "**The evidence item is the SOURCE; the judgment item is the extracted, tiered, categorised value.**" | :1880-1881 | authority: owner 2026-08-27 | live
- self-flagged: yes — "`source_value_extractions` is a JUDGMENT table, not an evidence-collection table." :1894
- confusion risk: high | Placing extractions at evidence or judgment changes every cross-stage count and the hand-off key.
- confidence: high

### TOKEN: extraction   (variants: `source_value_extractions`, judgment item, evidence item (old), extracted value, finding row)
- type: synonym-split
- senses:
  1. evidence-stage extraction | "`source_value_extractions` (evidence collection) | `parameter` **NOT NULL**" | :1335 | authority: measurement 2026-08-26 | superseded
  2. judgment item | "| judgment | **the extracted, tiered, categorised value** — one row per clause or parameter | `source_value_extractions`" | :1892 | authority: owner 2026-08-27 | live
- self-flagged: no
- confusion risk: medium | Same table named for two stages on consecutive days.
- confidence: high

### TOKEN: base   (variants: `base`, `base_` prefix, `base.` dotted namespace, base phase, Base heading, base layer)
- type: scope-drift + synonym-split
- senses:
  1. replacement for "substrate", still not a stage | "`base` is still not a stage" | :2139-2140 | authority: owner 2026-08-27 | superseded same day
  2. status open | "**Whether `base` is a stage is therefore OPEN and is the owner's**" | :2286-2287 | authority: 2026-08-27 | superseded
  3. stage 1 | "This ends the "not a stage" convention entirely. … `base` is stage 1." | :2306-2308 | authority: owner 2026-08-27 | live
  4. "base phase" (base registries keep separate shapes) | "grouped into same tables after the base phase" | :2493-2494 | authority: owner 2026-08-28 | live
  5. convention reverted in a later correction | "apply the stated convention that `base` is not a stage — a view reading one stage plus base crosses nothing" | :2848-2849 | authority: 2026-09-10 correction | contradicts sense 3
- self-flagged: yes — :2291-2293
- confusion risk: high | The 2026-09-10 entry re-asserts the dead "not a stage" convention for view counts.
- confidence: high

### TOKEN: substrate
- type: homonym + retired-live
- senses:
  1. pipeline layer (agent-coined) | "**"Substrate" never named a stage. It was agent-coined**" | :2240 | authority: Fable audit 2026-08-24 | retired 2026-08-27
  2. construction material (reserved) | ""Substrate" is RESERVED, not retired. It belongs to construction elements." | :2206-2207 | authority: owner 2026-08-27 | live
  3. storage/data-store | "*"Storage substrate"*" | :2217 | authority: none | reword on touch
  4. used after retirement | "the registry is base substrate; the adjudication that puts a row in it is judgment's" | :2636-2637 | authority: 2026-09-09 entry | retired-live
- self-flagged: yes — "The word has at least two other senses in this repository" :2146
- confusion risk: medium | A blind sweep deletes accessibility content (:2145); git grep finds the word in 20 live files under CLAUDE.md/governance/.claude/scripts/schemas/skills (e.g. `governance/pipeline-contract.yaml:201`).
- confidence: high

### TOKEN: category   (variants: Category J, `items.category` A–K, decision categories D-DOCT…, "category of judgment item", Category-A `exempt_paths`, `claim_type`)
- type: key-collision
- senses:
  1. item-code prefix letter | "Category J (J-01–J-05) is struck from Volume II Part 4." | :29 | authority: pre-session | retired
  2. bare letters with no name | "`items.category` holds bare letters `A`–`K` with no name column anywhere" | :2083-2084 | authority: 2026-08-27 | retired (table dropped)
  3. decision category | "5 decision categories (D-DOCT doctrinal, D-METH methodological, D-SCHEMA schema, D-OP operational, D-PRES presentation)" | :549 | authority: A12 | live (schema: `decisions.category`)
  4. judgment item category | "determines category of judgment item, **derives value/process/figure/goal for it**" | :1886-1887 | authority: owner 2026-08-27 | live?
  5. not the same as `claim_type` | "`claim_type` … is adjacent to but not the same as the ruled *"category of judgment item"*" | :1914-1915 | authority: 2026-08-27 | live
  6. retired-vocabulary exemption class | "Category-A `exempt_paths` for the documents that record the retirement" | :1443 | authority: retired-vocabulary.yaml | live
- self-flagged: yes — :1914-1915
- confusion risk: medium | `category` holds four unrelated vocabularies (seed confirms four tables).
- confidence: high

### TOKEN: claim   (variants: claim types, `claim_type`, best-practice claim, UNVERIFIED-QUANT claims)
- type: key-collision
- senses:
  1. Co-1 claim types | "co-primary with Tier 1 on the claim types it anchors (preference, dignity, autonomy, self-determined accommodation)" | :35 | authority: reconciled 2026-07-13 | live doctrine
  2. `claim_type` column vocabulary | "`claim_type` (`numerical`/`range`/`qualitative`/`framework`/`absent`)" | :1914 | authority: schema | live
  3. best-practice statement graded by band | "is a weak-band (○) best-practice claim" | :20 | authority: 2026-07-21 | live
- self-flagged: no
- confusion risk: medium | Co-1's anchoring scope is stated in a vocabulary no `claim_type` column carries.
- confidence: medium

### TOKEN: value   (variants: values-based, value/process/figure/goal, figure, derived figure, `figure_role`, Guidebook values, code figure)
- type: homonym
- senses:
  1. a number | "four coexisting "Guidebook values"" | :1623-1624 | authority: record | live
  2. moral values | "Values-based conflicts between populations at Population Mode are resolved by the broadest-benefit assessment mechanism" | :519 | authority: A6 2026-04-29 | live
  3. broader judgment output (value/process/figure/goal) | "derives value/process/figure/goal for it" | :1887 | authority: owner 2026-08-27 | live
  4. finding vs value split | "what strength a cell carries when its *finding* is T1 but its only *value* comes from a code" | :3132-3133 | authority: 2026-09-13 | live
  5. "figure" as composite | "Derived figures are a weighted average of their figures." | :3180 | authority: owner 2026-09-13 | live
- self-flagged: no
- confusion risk: medium | "value" vs "figure" vs "finding" name overlapping row kinds in the judgment design.
- confidence: medium

### TOKEN: ref_id   (variants: REF-ID, REF#, `[REF:{slug}:{NN}]`, REF-00031, reference ID, `global_ref_id`, `source_ref`)
- type: key-collision
- senses:
  1. per-BPC positional endnote ID | "Every cited source → in-text [REF:{slug}:{NN}] marker" | :145; "assign REF-ID positions only after BPC Key sources updated" :148 | authority: 2026-03-27/28 | retired?
  2. global source identifier | "`REF-00031`, `10.1097/AUD.0b013e3181d3d514` (Neuman 2010)" | :709 | authority: source_locators | live
  3. collision of the two | "REF-IDs colliding with unrelated canonical rows" | :1622 | authority: RATIFICATION-PACKAGE 2026-07-12 | historical
- self-flagged: yes — :1622
- confusion risk: medium | A positional REF-ID read as a global ref_id cites the wrong source.
- confidence: medium

### TOKEN: scope   (variants: `evidence_sources.scope`, source scope, `scope_note`, SCOPE: field)
- type: key-collision
- senses:
  1. study-design control value | "`scope` discriminates on study DESIGN control, and a device bench measurement with no instrumented human protocol is observational." | :3081-3082 | authority: owner rulings 2026-09-12 | live
  2. what a source claims to cover | "When restating a source, restate the scope the SOURCE claims." | :600 | authority: DR-2026-07-25 | live
  3. term scope note | "each `scope_note` names its counterpart" | :612 | authority: DR-2026-07-25 | live
- self-flagged: no
- confusion risk: medium | Setting `scope` to a coverage description instead of a design-control value breaks tier derivation.
- confidence: high

### TOKEN: anchor   (variants: anchoring, non-anchoring, anchor sweep, anchoring strata, `icf_b_anchors`, b-anchors, "anchor on the block")
- type: homonym
- senses:
  1. evidence that grounds a claim | "Tiers 4–6 = the regulatory stratum … walled off from best-practice anchoring" | :17 | authority: tier-system | live
  2. ICF code attached to a demand | "The layer currently called `axes` carries `icf_b_anchors` and `icf_d_anchors`" | :805 | authority: schema (axes) | retired table
  3. ICD-11 block chosen for a lens row | "**The rule is: anchor on the block whose title states the presentation, wherever it sits.**" | :3043-3044 | authority: 2026-09-11 correction | live
- self-flagged: no
- confusion risk: low | Context usually disambiguates, but "anchor" on a medical-lens row could be read as evidential anchoring.
- confidence: medium

### TOKEN: grain   (variants: cell grain, Co-1 grain, `standard_eb` grain, block grain, re-grain, source_grain)
- type: homonym
- senses:
  1. key granularity | "supersedes the `(item × population)` cell grain" | :1239 | authority: 2026-08-25 | live concept
  2. directness classification of a source | "G3 (Co-1 grain follows `co1_source_type`), G6 (`standard_eb` grain follows type × tier)" | :2717-2718 | authority: RATIFICATION-PACKAGE 2026-07-12 | live
  3. re-grain out of non-anchoring | "**G1** re-grains a T4/T5 source out of NON-ANCHORING on exactly one trigger" | :3136-3137 | authority: evidence-architecture.md | live
  4. ICD-11 hierarchy level | "The grain is the BLOCK, not the entity." | :2914 | authority: owner 2026-09-11 | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: crossing   (variants: crossing maps, crossing row, "the crossing")
- type: homonym
- senses:
  1. a link row between two tables | "A crossing row only takes its reference ID." | :878 | authority: owner 2026-08-24 | live
  2. base translation maps between lenses | "Lens-switching is only possible through the crossing maps — `population_axis_map` (53 rows), `access_need_axis_map` (21), `access_need_icf` (43)." | :1949-1950 | authority: D-0170 | superseded as render path (D-0184)
  3. diagnosis → functional demand gap | "a reader arriving with "paraplegia" faces a real crossing that the evidence base does not make for them" | :2991-2992 | authority: 2026-09-11 | live
- self-flagged: no
- confusion risk: medium | CLAUDE.md's "the crossing is judgment's output" reads as the crossing maps.
- confidence: medium

### TOKEN: phase   (variants: Phase A/B, Phase 1-A, Phase 2B, base phase, judgment phase, R4 phase, launch phase)
- type: homonym
- senses:
  1. workflow era | "GitHub branch protection ruleset stays DISABLED during Phase A." | :478 | authority: 2026-04-19 | retired
  2. a pipeline stage (owner usage) | "then judgment phase will actually do the deep read on it" | :2006-2007 | authority: owner 2026-08-27 | live, informal
  3. explicitly not a stage | "these are LAYERS a walk re-enters, not phases it passes through." | :2020 | authority: pipeline-map 2026-08-21 | retired
  4. contract criterion | "`research_batch_dod`'s R4 phase must be re-declared or it measures the wrong stage." | :2043 | authority: 2026-08-27 | live?
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: Part   (variants: Part 4, Part 5, part05-*, part08, "Part E/J/K/F.2" of nomenclature audit)
- type: homonym
- senses:
  1. book Part number | "Part 4 holds sole specification authority for all performance targets." | :198 | authority: 2026-03-30 | live?
  2. file name not matching Part | "part08=Part 9 Engineering; part03=Part 3 Multiple Categories; part04=Part 4 Synthesis Matrices; part05-a through k=Item Specifications" | :291 | authority: 2026-04-02 | retired?
  3. section of an audit document | "**Parts E and J of that document are incompatible and both shipped.**" | :1698 | authority: 2026-08-27 | historical
  4. Part 4 vs Part 5 ownership drift | "Items → Part 4." | :101 | authority: 2026-03-29 | conflicts with sense 2
- self-flagged: yes — "Always verify document heading (## Part N:) before assuming file-part correspondence." :291
- confusion risk: low
- confidence: medium

### TOKEN: universal   (variants: Universal Mode, universal design, universally)
- type: homonym
- senses:
  1. code-compliance floor | "Universal design is co-extensive with code compliance — the floor, not an aspiration." | :23 | authority: pre-session RULE | live doctrine
  2. CLAUDE.md §9 sense (inclusion of disabled people) | ""Inclusive / accessible / universal" here always means *inclusion of persons with disabilities*." | CLAUDE.md §9 | authority: CLAUDE.md | live
  3. transfers across cultures | "ISO wayfinding specifications (23599, 21542) are physically determined and transfer universally" | :378 | authority: 2026-04-07 | ordinary
- self-flagged: no
- confusion risk: medium | "Universal" as floor vs as inclusion aspiration inverts the status of a provision.
- confidence: high

### TOKEN: cross-population   (variants: CROSS-POPULATION, cross-population-conflict-mapper, multi-population, co-occurring)
- type: retired-live
- senses:
  1. retired | ""Cross-population" retired per CO-0003. Use "co-occurring disability" (intra-individual) or "multi-population" (inter-group)." | :98 | authority: CO-0003 2026-03-28 | retired
  2. still used in later rules | "Cross-population conflicts searched by CONFLICT DOMAIN" | :178; "connection_type field: CROSS-POPULATION, CROSS-ITEM, COMPOUND-INTERACTION, or METHODOLOGY" :413 | authority: 2026-03-28, 2026-04-09 | retired-live
- self-flagged: yes — :98
- confusion risk: low | git grep: 16 live files (incl. a skill name) still use it.
- confidence: high

### TOKEN: check and rule ids R*/C*/T*/G*/D*   (variants: R1–R15, R8, R9a/R9b, R1–R5 render, R1/R2 audits, §R8, R6; C1–C4, C1–C8, C7, C9, C1–C3; T-01–T-12, T-04, T1; G1, G1b, G2–G6; D-03, D-04, D-E, D-0165, D-DOCT)
- type: key-collision
- senses:
  1. research rules | "R1-R15 already compel the authoring session to file its complete affirmative case as rows" | :642 | authority: research contract | live
  2. render-audit checks | "R1 print, R2 no-JS, R3 reflow at 320/768/1280" | :588 | authority: render_audit.js | live?
  3. DR section | "the governing DR section … is **§R8**" | :1149 | authority: DR-2026-08-24 | live
  4. audit names | "Raised by the R2 ruling-precedence audit" | :2171; "the R1 audit's 66-table assignment" :2315 | authority: none | historical
  5. rendered-doc checks C1–C4 vs decision_capture C1–C9 | "C1 citation fidelity … C4 grade preconditions" | :588; "C7 *"every CANONICAL RULE in project-standards has at least one Decision"*" :2396-2397 | authority: two scripts | live
  6. temporal checks vs older T-04 | "validate_temporal.py (12 checks T-01–T-12)" | :539; "evidence-state machine (T-04 operationalized)" :529 | authority: A9, A6 | live?
  7. D-ids: pre-stage-A letters vs register numbers | "supersedes the original D-03 resolution in `governance/pre-stage-a-decisions.md`" | :489; "D-0165 (population-taxonomy pass)" :961 | authority: two registers | live
- self-flagged: no
- confusion risk: medium | "R1" or "C7" cited without a namespace points at four different checks.
- confidence: high

### TOKEN: CLAUDE.md rule and section numbers   (variants: rule 4b, §2(b), §7, §1, §0.4, rule 5)
- type: scope-drift
- senses:
  1. §2(b) = no hand-written counts | "CLAUDE.md §2(b) forbids hand-written counts in derived documents" | :829 | authority: CLAUDE.md at 2026-08-24 | retired numbering (now rule 7)
  2. rule 4b = never report absent from a blind search | "Rule 4b says never report something absent from a search that could not have seen it." | :1630-1631 | authority: CLAUDE.md at 2026-08-27 | retired numbering (now §7 trap)
  3. §7 = GUIDEBOOK_DB_PATH contract | "`CLAUDE.md` §7 stated "Every DB-aware script honours `GUIDEBOOK_DB_PATH`"" | :630 | authority: CLAUDE.md 2026-07-25 | retired numbering (now §7 = Traps)
  4. §1 = burden of proof | "§1 requires naming *what wrong thing reaches the guidebook*" | :1817 | authority: CLAUDE.md 2026-08-27 | retired numbering (now §8)
- self-flagged: no
- confusion risk: medium | A reader following "§1" or "rule 4b" to the current CLAUDE.md lands on unrelated text.
- confidence: high

### TOKEN: icf_code   (variants: `axis_code` → `icf_code`, `base_taxonomy_icf(code)`, `base_icf.icf_code`, `access_need_icf.icf_code`)
- type: key-collision
- senses:
  1. renamed demand-layer code (values AX-*) | "`axis_code` → | `icf_code`" | :2356 | authority: owner selection 2026-08-27 | ruled
  2. lens column FK to ICF taxonomy | "icf_code      TEXT REFERENCES base_taxonomy_icf(code)," | :2509 | authority: owner 2026-08-28 | live as column; FK target is `base_icf` holding real ICF codes such as `b114` (schema check)
  3. environment-side ICF e-codes | "`access_need_icf` maps `need_code` → ICF **e**-codes (environment); the axes table holds **b**/**d** codes" | :2364-2365 | authority: 2026-08-27 | live
- self-flagged: yes — "two names one letter apart — the `items` ambiguity recreated deliberately" :2366-2367
- confusion risk: high | An `icf_code` holding `AX-AMB` and one holding `b730` share a column name and fail each other's FK.
- confidence: medium

### TOKEN: base_taxonomy_* names   (variants: `base_taxonomy_icf`, `base_taxonomy_needs`, `base_taxonomy_medical`, `base_taxonomy_identity`, `icf_demands`, `access_need_icf_codes`, `base_icf`, `access_needs`)
- type: synonym-split + scope-drift
- senses:
  1. `axes` → `icf_demands` | "The layer presently called `axes` is renamed **`icf_demands`**" | :1105 | authority: owner 2026-08-25 | superseded
  2. four parallel `base_taxonomy_*` names | "we have multiple taxonomies. respect that. base_taxonomy_icf, base_taxonomy_medical etc" | :2092 | authority: owner 2026-08-27 | ruled
  3. collision rename | "**`access_need_icf` (43 rows) →** | **`access_need_icf_codes`**" | :2362 | authority: owner selection 2026-08-27 | ruled
- self-flagged: yes — :1109-1111 ("that name was already taken by a different table")
- confusion risk: medium | Schema check: live tables are `base_icf`, `access_needs`, `access_need_icf`, `base_taxonomy_identity`; `base_taxonomy_icf/needs/medical` and `access_need_icf_codes` do not exist, so ruled names and live names diverge (later slices may record why).
- confidence: medium

### TOKEN: taxonomy   (variants: population taxonomy, two-layer taxonomy, four taxonomies, `base_taxonomy`)
- type: scope-drift
- senses:
  1. DG-NON doctrine topic | "population taxonomy; evidence-tier definitions; jurisdiction inclusion" | :549 | authority: A12 | live (CLAUDE.md §8)
  2. two-layer functional taxonomy | "Layer 1 of the two-layer taxonomy, `governance/functional-taxonomy.md`" | :561 | authority: DR-2026-07-22 | superseded?
  3. four parallel lenses | "**four views of one substrate**, not four competing vocabularies to reconcile" | :1939 | authority: owner 2026-08-27 | lens count later changed
  4. names the layer, not the lens | "**"taxonomy" names the layer and `identity` names the lens**" | :2472 | authority: 2026-08-28 | live?
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: identity   (variants: identity lens, `identity_code`, social identity, identity-first)
- type: synonym-split
- senses:
  1. lens replacing "population" | "The replacement is `identity`, not `taxonomy`" | :2469 | authority: 2026-08-28 (confirmation pending :2484-2485) | live (schema: `identity_code`)
  2. social-identity taxonomy = `populations` | "| social identity | `populations` (23) | `base_taxonomy_identity` |" | :2097 | authority: 2026-08-27 | live
  3. key identity vs cross-reference | "population is demoted from *identity* to *cross-reference*" | :1242-1243 | authority: 2026-08-25 | live (ordinary key sense)
- self-flagged: no
- confusion risk: medium | "identity" as a primary-key role and "identity" as a lens appear in the same rulings.
- confidence: medium

### TOKEN: slug
- type: scope-drift
- senses:
  1. research topic covering exactly one population | "Each slug covers exactly one population. Combined slugs not permitted." | :120 | authority: 2026-03-18 | superseded by full cross-product (:962)
  2. frozen path identifier | "Slug names are frozen path identifiers — never renamed by CO-0003." | :110 | authority: CO-0003 | live?
  3. base-layer topic list, not a stage | "`slugs` is base-layer content — the topic list" | :2311-2312 | authority: owner 2026-08-27 | live
- self-flagged: no
- confusion risk: medium | The one-population rule contradicts "every slug is searched against every population" (:962).
- confidence: high

### TOKEN: term   (variants: terms, `term_aliases`, alias, `observed_terms`, `terms_used`, TERM-NNN, concept, add-term)
- type: homonym + synonym-split
- senses:
  1. canonical controlled-vocabulary concept | "`terms` (88) + `term_aliases` (2,382) + `term_item_links` (147) are the canonical concept layer" | :2025-2026 | authority: 2026-08-27 | live
  2. verbatim phrase observed in a source | "`observed_terms` (evidence stage; verbatim, unjudged, scriptable)" | :2029 | authority: owner 2026-08-27 | live
  3. terms searched with (opposite direction) | "`search_executions.terms_used` is the opposite direction — terms we searched *with*" | :2026-2027 | authority: 2026-08-27 | live
  4. alias = equivalent wording, never a relation | "**Two concepts sharing an alias is not a link; it is a collision**" | :612 | authority: DR-2026-07-25 | live
  5. naming route for parameters | "Mint parameter names with `db.py add-term --from-observation`" | :2675 | authority: owner 2026-09-09 | live (amended 2026-10-09)
- self-flagged: yes — :612; :2026-2027
- confusion risk: medium | An observed term or search term treated as a canonical term mints vocabulary without warrant.
- confidence: high

### TOKEN: tier_weights
- type: key-collision
- senses:
  1. column named for numeric tier weights, holding audience foregrounding | "`weighting_profile.tier_weights` holds audience foregrounding" | :3198 | authority: schema | live
- self-flagged: yes — "A future implementer looking for the weights will find that column and be misled." :3200-3201
- confusion risk: medium | Used as weights, it would silently compute bands from display preferences.
- confidence: high

### TOKEN: provisional / pending   (variants: PROVISIONAL, PENDING, `pending_assessment`, PROPOSED/PENDING, `disposition: PENDING`, CONSUMED-DEFERRED)
- type: homonym
- senses:
  1. cell maturity state | "It does not convert an evidence-maturity `provisional`/`pending` cell or BPC to `stated`" | :582 | authority: RULE 2026-07-24 | live
  2. BPC completeness flag | "BPC entry PROVISIONAL until all 24 recorded + co1_pass ≥9 languages." | :123 | authority: 2026-03-19 | retired?
  3. ratification status text | "flip stale PROPOSED/PENDING status text on the merged artifacts to ratified-by-merge" | :582 | authority: 2026-07-24 | live
  4. convergence state | "a determination whose own record reads `pending_assessment`" | :588 | authority: schema | live
  5. human-classification placeholder | "outputs sampling manifest with disposition: PENDING placeholders for human classification" | :552 | authority: A13 | live?
- self-flagged: yes — :582 separates evidence-maturity state from ratification status.
- confusion risk: medium | A "pending" ratification read as a `pending` cell state, or vice versa.
- confidence: high

### TOKEN: level   (variants: enforcement level 1–4, Layer N, `base_building` level, `--level`)
- type: homonym
- senses:
  1. enforcement strength | "Enforcement is level 3 (preflight)" | :588; "Enforcement level 4 (`scripts/audit/alias_provenance_audit.py`, blocking" :624 | authority: DR-2026-07-25 | live?
  2. building hierarchy level | "`base_building` is THREE levels — building type · room type · construction element" | :2053 | authority: owner 2026-08-27 | live
- self-flagged: no
- confusion risk: low | "level 1" (enforcement) beside "Layer 1" (architecture) invites conflation.
- confidence: medium

### TOKEN: matrix   (variants: research.matrix, matrix view `v_coverage_priority`, synthesis matrices, room matrices, conflict matrix)
- type: homonym
- senses:
  1. research cross-product | "**That is the matrix view** … the only live object that expresses `research.matrix`'s own cross-product" | :2331-2334 | authority: 2026-08-27 | live
  2. Part 4/6/7 book tables | "Parts 6/7 matrices include inline conflict notes." | :104 | authority: 2026-03-29 | retired?
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: model   (variants: model class, medical model, social model, pipeline models, entity model)
- type: homonym
- senses:
  1. LLM class | "All model-routing text … names a model class (`opus`, `fable`, `sonnet`, `haiku`, `human`)" | :606 | authority: DR-2026-07-25 | live
  2. disability model / lens | "yes we include the medical model too" | :1935 | authority: owner 2026-08-27 | lens later deleted
  3. pipeline model | "eighteen pipeline models exist in this repository and that the two live ones disagreed" | :1013-1014 | authority: none | historical
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: best practice synthesis   (variants: `best_practice_synthesis`, BPC best_practice_synthesis, "best-practice synthesis", synthesis stage)
- type: homonym
- senses:
  1. BPC field | "Evidence Priority: BPC best_practice_synthesis governs as primary evidence basis." | :142 | authority: 2026-03-27 | live?
  2. deprecated ad hoc model-routing label | "(deprecates "Opus session", "best-practice synthesis", and other ad hoc forms)" | :549 | authority: A12 | retired
  3. routing floor on writing the field | "`fable` and `opus` satisfy the `best_practice_synthesis` floor; `sonnet` and `haiku` do not." | :606 | authority: DR-2026-06-10 | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: practice   (variants: best practice, practice model, professional practices)
- type: homonym
- senses:
  1. best practice (most accommodating condition) | "Best practice means the most accommodating, thoughtful, respectful, dignified, and usable condition achievable for the disabled person." | :20 | authority: 2026-04-24 | live
  2. OT practice model | "PEO/PEOP = practice model." | :394 | authority: 2026-04-09 | live
  3. a source type | "type of source (academic, code, professional practices, etc)" | :1884 | authority: owner 2026-08-27 | live?
- self-flagged: no
- confusion risk: low
- confidence: medium

---

## Examined, one stable meaning
row, form, governing (role), convergence, jurisdiction, attestation, ledger, DG-NON, Co-1, Co-2, harm asymmetry, applicability, hand-off, junction, provision, frame, cross-product, saturation, register (decision register), retired-vocabulary register, fan-out/fan-in

## Undefined in slice
BPC (expanded nowhere in lines 1–3219); DAR (:14); SL (:155); OD-5, OD-E, OD-10 (:711, :3118, :651); PD-0/PD-2/PD-3/PD-5 (:845, :856); A5 items (:2716); B5a/B5(b) (:3095, :3107); "the instrument" (used for DR-2026-08-19, :1613); the `stage_id[:3]` "collision hazard" (:2127-2128, the collision itself is not described); `lower_control` vocabulary (:3076); `confirms`/`tested_at`/`insufficient` edges (:3160-3164); `figure_role` (:3210); `mapping_confidence` (:2931); "design_scale" (schema only)

## Not read
None. Lines 1–3219 read in full; the slice boundary entry (2026-09-13 weighted average, :3178-3217) read to its end.
