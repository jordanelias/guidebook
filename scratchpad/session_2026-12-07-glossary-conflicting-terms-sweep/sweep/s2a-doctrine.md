# Slice s2a-doctrine — governance doctrine files

Reader: s2a-doctrine. Slice: 21 files under `governance/` (list in the brief). All read in full.
Corpus checks: `git grep` (sees through `.ignore`) and read-only queries on `data/guidebook.db`.
Seed tokens are marked `[seed]` where the slice adds evidence about them.

---

### TOKEN: Tier   (variants: Tier N, T1–T6, tier, `tier`, Tier 0, three-tier, `model_tier`, priority tiers, obligation tiers)
- type: homonym
- senses:
  1. evidence ladder rank, defined by claim kind | "**Tier number reflects what kind of claim a source can anchor, not how good the source is.**" | governance/tier-system.md:11 | authority: owner directive 2026-05-25; tier-system §1 | live
  2. evidence ladder rank, defined as clinical position | "**`tier`** (integer, 1–6): the clinical-evidence position." | governance/evidence-methodology.md:49 (same wording governance/pre-stage-a-decisions.md:42) | authority: T-03 | live (definition differs from sense 1)
  3. design mode (Tier 0/1/2 = Universal/Population/Person) | "| Tier 1 | Population-Informed Inclusive Design | Ranges; median as default |" | governance/mission-PROVISIONAL.md:104 | authority: superseded by evidence-architecture §7 (G-vocabulary normalization) | retired, still live in: governance/population-taxonomy.md:143 ("At **Tier 1**: insight-providing"), governance/legal-regulatory.md:53 ("Universal Mode = code; Tier 1 = evidence; Tier 2 = OT-assessed"), governance/evidence-methodology.md:406 ("Explain the Universal Mode / Tier 1 distinction"), governance/adversarial-use-framework.md:30, governance/pre-decision-multimodal-access-armature.md:26, and DB `decisions` D-0003 (status ACTIVE): "Tier 0 = Universal Design / Code Compliance ... Tier 2 = Person-Specific Co-Design (OT assessment resolves position within Tier 1 range)"
  4. old ladder numbering (T2 = NGO/DPO guidelines, T3 = SR) | "| Tier 3 | Systematic reviews and meta-analyses | Cochrane, JBI, narrative SRs |" | governance/mission-PROVISIONAL.md:59 | authority: superseded by owner 2026-05-25 "t2>t3" | retired, still live in CANONICAL governance/time-model.md:118–120 ("| 2 | NGO/DPO guidelines |", "| 3 | SR/meta-analyses | 5 years |")
  5. legacy auditor numbering (Tier 4 = SR) | "The previous guidebook-auditor SKILL §4.1 had `[Tier 4]` = systematic review / meta-analysis. That mapping is **superseded**." | governance/tier-system.md:85 | authority: tier-system §6 | superseded
  6. Co-1 attribution obligation level | "**Tier 1 obligation — All cited Co-1 sources.**" | governance/co1-operational.md:210 (also "(A5 §3.4 Tier 2 obligation)", governance/evidence-methodology.md:65) | authority: A5 | live
  7. model class | "**A tier names a class, never a version.**" | governance/decision-protocol.md:144 | authority: owner 2026-07-25 | live
  8. jurisdiction priority band | "The priority tiers the ruling refers to (P1, P2, P3) are in `workplan/2026-10-30-ramp-spec-pages/HANDOFF.md` §3." | governance/jurisdiction-philosophy.md:19 | authority: OD-04 | live
  9. delegation category | "Five categories, three delegation tiers, capture protocol" | governance/decision-protocol.md:187 | authority: none | live
- self-flagged: yes — "Three vocabularies currently name the design modes, and one of them collides catastrophically with the evidence tiers" (governance/evidence-architecture.md:192); ""Tier 2" simultaneously meant *systematic reviews*, *person-specific co-design*, and *OT CPGs*" (governance/evidence-architecture.md:200)
- confusion risk: high | "Tier 2" in a CANONICAL file can mean an SR, an OT CPG, a DPO guideline, person-specific co-design or a Co-1 attribution duty, so a source is graded or a value is attributed to the wrong authority.
- confidence: high | every sense quoted; D-0003 ACTIVE confirmed by DB query.

### TOKEN: Co-1   (variants: Co-1, `co1`, Co-1 tier, Co-1 pass, Co-1 Collaborator, Co-1-A…D, co-primary)
- type: scope-drift
- senses:
  1. an evidence tier | "Co-1 is the evidence tier that the Evidence Hierarchy designates as **co-primary with Tier 1 OT-intervention clinical research**" | governance/co1-operational.md:29 | authority: A5 | live
  2. an evidence_type carried at tier 1 (not a tier) | "Co-1 is *co-primary with* Tier 1, not *identical to* Tier 1." | governance/evidence-methodology.md:52 | authority: T-03 | live
  3. membership = methodological grounding | "Co-1 requires methodological grounding: peer review, organizational accountability, or scholarly authorship." | governance/co1-operational.md:52 | authority: A5 | live
  4. membership = disability-led publication | "Disability-led lived-experience publications — DPOs, named-org Deaf / blind / wheelchair-user / mental-health / autism-organisation outputs" | governance/tier-system.md:16 | authority: tier-system §1 | live
  5. membership = named co-production | "It names the co-production (D-0178 ...), because where a source was published is not a warrant." | governance/co1-operational.md:138 | authority: D-0178 (DB: "'published_corpus' is not a co-production warrant") | live; contrasts with the corpus framing "Co-1 *evidence* is engaged through the published corpus only" (governance/mission-and-epistemics.md:159)
  6. people (collaborators) | "| ENT-15 | **Co-1 Collaborator** | Deferred | Post-launch |" | governance/conceptual-model.md:43 | authority: A3 | live (deferred)
  7. a research pass | "A BPC entry is PROVISIONAL until the Co-1 pass covers ≥9 languages." | governance/jurisdiction-philosophy.md:63 | authority: superseded by OD-13 | superseded
- self-flagged: yes — "Co-1 (evidence tier) and audience-priority "disabled people" (audience class) are related but distinct. They must not be conflated." (governance/co1-operational.md:184)
- confusion risk: high | A source admitted at Co-1 under sense 3 or 4 (venue/organisation) fails sense 5 (named co-production), the exact failure CLAUDE.md names as worst.
- confidence: high | definitions quoted from four files.

### TOKEN: co-primary   (variants: co-primary, parallel to Tier 2)
- type: scope-drift
- senses:
  1. Co-2 is co-primary with T2 | "**Co-2** — OT professional-body CPGs, co-primary with T2." | governance/evidence-architecture.md:42 | authority: unification DR | live
  2. Co-2 is "parallel", co-primacy reserved for Co-1 | "| **Co-2** | **OT professional body CPGs** — parallel to Tier 2 |" | governance/mission-and-epistemics.md:93 | authority: mission CANONICAL | live
  3. co2 as an occupant of T2 itself | "`sr_meta`, `standard_eb`, occasionally `co2` for community-of-professional synthesis" | governance/tier-system.md:17 | authority: tier-system §1 | live
- self-flagged: no
- confusion risk: medium | Whether Co-2 is a separate parallel track or a T2 member changes how T2-anchored cells are counted.
- confidence: medium | wording differences may be loose, but sense 3 conflicts with the separate Co-2 row.

### TOKEN: co-production   (variants: co-producers, co-design)
- type: homonym
- senses:
  1. disabled people produced the evidence (Co-1 warrant) | "It names the co-production (D-0178 ...)" | governance/co1-operational.md:138 | authority: D-0178 | live
  2. disabled people producing the guidebook's synthesis | "Disabled people involved as co-producers of synthesis, as decision-makers about the project's content" | governance/co1-operational.md:91 | authority: A5 | live (declared inoperative)
  3. a governance document shipped with its code | "**Co-production:** governance document + 6 schemas + 6 converters + 1 validator + CI integration (per CO-0008)" | governance/conceptual-model.md:7 | authority: CO-0008 | superseded (historical header)
  4. OT/person co-design | "Person-Mode OT co-design resolves this at the individual scale" | governance/evidence-methodology.md:312 | authority: mission #4 | live
- self-flagged: no
- confusion risk: medium | A reader searching for the Co-1 warrant meets sense 3, or reads sense 2's absence as a lack of Co-1 evidence.
- confidence: high

### TOKEN: convergence   (variants: convergent, converge, convergence-not-evidence, convergence_status)
- type: homonym
- senses:
  1. independent clinical and Co-1 dimensions agreeing = evidence | "the convergence is documented as strengthening the claim — neither dimension subsumes the other." | governance/mission-and-epistemics.md:130 | authority: mission #3 | live
  2. codes agreeing = not evidence | "Convergence is NOT best-practice evidence — the jurisdictions could all be wrong together" | governance/tier-system.md:43 | authority: owner 2026-05-25 | live
  3. enum status of the synthesis | "| `convergence_status` | enum | `convergent`, `divergent`, `single_axis`, `pending_assessment` |" | governance/evidence-methodology.md:236 | authority: schema `convergence_assessment.status` CHECK | live. Internal conflict: Tier 4–6-only is `single_axis` (:247) yet its voice line reads "[N] jurisdictions' standards converge on [value]" (:289)
  4. dual derivation paths agreeing | "Dual-path convergence is recorded as itself evidence — doctrine #3, convergence across independent axes, extended from evidence axes to derivation paths." | governance/evidence-architecture.md:137 | authority: DR-2026-07-13 H2 | live
  5. a route to `stated` via ≥2 evidence axes | "Tier 3 contributes to `stated` only through convergence (≥2 evidence axes, one of which may be T3-clinical)" | governance/evidence-methodology.md:134 | authority: tier3-stated-threshold DR | live; but `clinical_sources` lumps "REF-IDs of Tier 1–3 sources" (:237) into one dimension, so T1+T3 is one axis there
  6. documents re-deriving the same design | "that convergence is evidence for the architecture" | governance/functional-taxonomy.md:17 | authority: none | live
- self-flagged: partly — the "convergence-not-evidence trap" (governance/tier-system.md:43) names senses 1 vs 2
- confusion risk: high | Sense 2 agreement counted as sense 1 evidence launders code consensus into a ● claim.
- confidence: high

### TOKEN: axis   (variants: axes, AX-*, Axis 1, Axis-2, single_axis, evidence axes, axes of coverage, cross-cutting axes, impairment axes)
- type: homonym (plus retired-live)
- senses:
  1. functional axis, AX-* register | "An **axis** is an architect-actionable person-environment interaction dimension: an environmental demand that bodies meet variably" | governance/functional-taxonomy.md:139 | authority: retired — "axes" a bad coined term, owner 2026-08-18 (CLAUDE.md:83); renamed `icf_demands` (references/project-standards.md:1105); "'AX-' for ICF should never ever exist anywhere", owner 2026-09-13 (references/project-standards.md:3399) | retired-live: file header still "Doctrine OPERATIVE"; DB `terms.scope_note` holds 17 `AX-` values
  2. evidence dimension (clinical / Co-1 / Co-2 / T4–6) | "(≥2 evidence axes, one of which may be T3-clinical)" | governance/evidence-methodology.md:134 | authority: schema CHECK `convergence_assessment.status IN (... 'single_axis' ...)` | live
  3. orthogonal axes of coverage (evidence tier × design scale) | "Evidence is located on two orthogonal axes of *coverage*, both always consulted" | governance/mission-and-epistemics.md:103 | authority: D-D | live
  4. cross-cutting filter attribute | "Implemented as optional list attributes on Specification (A3 S7). Not separate entities — they are filter dimensions." | governance/conceptual-model.md:49 | authority: A3 | superseded
  5. Access-Taxonomy axes | "Access needs (Axis 1) are the tagging axis" | governance/population-taxonomy.md:23 (and "Access-Taxonomy Axis-2 population set", :9) | authority: DR-2026-07-23 | live
  6. impairment axis (12, armature) | "#### Impairment Axes (draft — drives specification selection)" | governance/pre-decision-multimodal-access-armature.md:42 (and "functional-axes taxonomy (per A7 expanded scope: ambulatory capacity, vision, hearing, cognition, sensory processing)", governance/adversarial-use-framework.md:51) | authority: none (pre-decision) | superseded
  7. temporal facet | "The model has five axes, each addressed separately below" | governance/time-model.md:13 | authority: A9 | live
- self-flagged: yes in corpus — workplan/pipeline-state-graph/AMBIGUITIES.tsv:117: ""Axis 1" and "Axis-2" here refer to the Access-Taxonomy axes, a different usage from the AX-* functional axes." Also skills/multilingual-research_SKILL.md:34 "Axis 1 — Language (19)".
- confusion risk: high | "Axis" names at least seven structures, one retired by name with "do not relitigate", so a search or framing on "axis" lands in the wrong layer (CLAUDE.md rule 0 proof).
- confidence: high

### TOKEN: Layer   (variants: Layer 1, Layer 2, layer)   [seed]
- type: homonym
- senses:
  1. owner's five project layers | "Layer 1 is code architecture and data shape and pipeline orchestration" | CLAUDE.md §3 | authority: owner 2026-09-09 | live
  2. taxonomy layers (axes / population identity) | "("Layer 1 — Functional axes … Layer 2 — Population identity … Neither reduces to the other." | governance/functional-taxonomy.md:13 (also "## §3 Layer 2 — Profiles", :207) | authority: armature v4 §4.2; RATIFIED 2026-07-21 | retired-live (axes retired; text still OPERATIVE)
  3. theoretical stack | "**Lived experience** is the ground truth the other layers answer to." | governance/grounds.md:95 | authority: grounds RATIFIED | live
  4. directness as conditioning | "**Directness is a conditioning layer over a single population-anchored ladder**" | governance/mission-and-epistemics.md:105 | authority: D-D | live
  5. access-needs table group | "see the access-needs layer (migration 031)" | governance/population-taxonomy.md:23 | authority: migration 031 | live
  6. data / presentation tiers | "The impairment axis model lives in the data layer" | governance/pre-decision-multimodal-access-armature.md:91 | authority: none | superseded
- self-flagged: no (CLAUDE.md §3 warns only that `layer-N` in frozen records is pipeline-map bucketing)
- confusion risk: high | "Layer 1" in functional-taxonomy means functional axes; to the owner it means code architecture, so a "Layer 1 change" is routed to the wrong PR class (rule 10).
- confidence: high

### TOKEN: population   (variants: population code, Population Mode, population-grain, target_population, populations)   [seed]
- type: retired-live
- senses:
  1. retired word | ""Population" is retired vocabulary. The four lenses are `identity` · `icf` · `needs` · `medical`." | references/project-standards.md:2454 | authority: owner 2026-08-28 | live ruling
  2. identity-lens code | "The `base_taxonomy_identity` table (`identity_code`) is the single source of truth for valid population codes" | governance/population-taxonomy.md:154 | authority: DR-2026-07-23 | retired word, live referent
  3. functional cluster (11-code set) | "Each code represents a cluster of functional impairments that share design implications" | governance/population-taxonomy.md:31 | authority: A7 | superseded (banner :9–25)
  4. design-scale value | "| **Population Mode** | Population-informed inclusive design | Ranges; median as default |" | governance/evidence-architecture.md:55 | authority: schema `specifications.design_scale` CHECK 'population' | live
  5. grain of evidence | "Co-1, population-grain: `dpo_position_statement` (aggregate†)" | governance/evidence-architecture.md:72 | authority: schemas/directness.py | live
  6. vector over axes | "A population is a mapping-confidence-weighted **vector over axes** (§3.2), not a bucket." | governance/functional-taxonomy.md:262 | authority: DR-2026-07-22 | retired-live
  7. membership boundary for MOVE/VES | "`MOVE` and `VES` are access needs, not populations" | governance/population-taxonomy.md:16 | authority: T-054/OD-37 | live, yet both rows are still `status='active'` in `base_taxonomy_identity` (DB query)
- self-flagged: yes (population-taxonomy.md:2 "SUPERSEDED (population code set)")
- confusion risk: high | "Population" now covers a retired code set, the identity lens, a design scale and an evidence grain, so a "population" filter or column cannot be read without knowing which.
- confidence: high

### TOKEN: lens   (variants: lens toggle, three/four lenses)   [seed]
- type: homonym
- senses:
  1. determination key column (identity / ICF / needs) | "Each (`parameter_id` × at least one of `identity_code`, `icf_code`, `needs_code`) cell holds one of four states" | governance/evidence-architecture.md:116 | authority: owner 2026-08-28, D-0182, medical deleted 2026-11-16 | live
  2. reader UI toggle between entry paths | "**Instrument.** The disability ↔ function lens toggle (population entry ↔ axis entry)" | governance/held-tensions.md:136 | authority: held-tensions RATIFIED 2026-07-21 | retired-live (axis entry retired)
- self-flagged: no
- confusion risk: medium | The toggle's "function" side is the retired axis layer, not the ICF lens, so a UI built on it reintroduces AX-.
- confidence: high

### TOKEN: identity   (variants: identity_code, identity-level, Identity profiles, tuple identity)
- type: homonym
- senses:
  1. the identity lens / table | (DB) `base_taxonomy_identity` holds MS, EPI, SCI, DEM | authority: owner 2026-08-28 | live
  2. self-identified cultural community, contrasted with diagnosis | "Identity profiles (Deaf community; identity-model neurodivergence) carry **no** ICD anchor by design." | governance/functional-taxonomy.md:244; MS classed "PROFILE (diagnostic; **low-predictive** per armature)", :298 | authority: functional-taxonomy | live doctrine
  3. sameness of a rendered tuple | "**I1 — Tuple identity.** Every rendering of a cell, in every register, carries the identical determination tuple." | governance/evidence-architecture.md:184 | authority: unification DR | live
  4. equivalence of figures | "recorded as **derivations, never identities**" | governance/evidence-architecture.md:110 | authority: H1 | live
- self-flagged: no
- confusion risk: medium | The "identity" lens holds diagnoses that sense 2 says are not identities, so a reader assumes identity-first community framing that the rows do not carry.
- confidence: medium | sense 1 vs 2 is an inference from table content against doctrine

### TOKEN: profile   (variants: Layer 2 profile, impairment profile, Person Profile, weighting_profile, evidence profile, functional profile)
- type: homonym
- senses:
  1. group evidence is about (Layer 2) | "A **profile** is who evidence is about: population codes (canonical Layer 2 identifiers), diagnosis-level, identity-level" | governance/functional-taxonomy.md:209 | authority: functional-taxonomy | retired-live
  2. one person's axis values | "Both modes arrive at the same impairment profile — a set of axis values that drive specification selection." | governance/pre-decision-multimodal-access-armature.md:40 | authority: none | superseded
  3. audience emphasis table | "Emphasis re-ranking (the `weighting_profile` mechanism ...) chooses **which cells and columns are foregrounded** per audience" | governance/evidence-architecture.md:180 | authority: schema `weighting_profile` | live
  4. a cell's evidence make-up | "it is a structured declaration of the cell's evidence profile." | governance/evidence-methodology.md:158 | authority: A6 | live
  5. a condition's functional character | "mental health conditions have distinct functional profiles" | governance/population-taxonomy.md:110 | authority: A7 | superseded
- self-flagged: no
- confusion risk: medium | Sense 1 (a group) and sense 2 (one person) are opposites under T9; mixing them reads a population as a portrait.
- confidence: high

### TOKEN: Mode   (variants: Design Modes, Mode P/S, Mode A/B, reading/navigation/audience/use-mode)
- type: homonym
- senses:
  1. design mode | "| Universal Mode | Universal Design / Code Compliance | Population-agnostic; fixed values |" | governance/mission-and-epistemics.md:60 | authority: mission #4 | live
  2. Mode P / Mode S | "| "Mode P" / "Mode S" | `evidence-methodology.md` §4; `armature_v4.md` §4.6 ("Mode S handoff") |" | governance/evidence-architecture.md:197 | authority: retired by §7 | retired (19 live files still carry "Mode S", git grep)
  3. entry path | "**Mode A — Diagnosis entry:** User selects a condition" | governance/pre-decision-multimodal-access-armature.md:36 | authority: none | superseded
  4. reading / use-pattern mode | "These are different reading modes engaging the same underlying data." | governance/audience-priority.md:45 (also "four core audience modes", :93; "clinical-collaboration and specialist-handoff modes", governance/mission-PROVISIONAL.md:35) | authority: audience-priority | live
  5. navigation surface | "Navigation modes include a questions-led entry surface" | governance/mission-and-epistemics.md:72 | authority: mission #6 | live
  6. assistance level | "Every axis carries independent / assisted / collective use-mode values" | governance/functional-taxonomy.md:349 | authority: functional-taxonomy | retired-live
- self-flagged: partly (evidence-architecture §7 for sense 2 only)
- confusion risk: medium | "Mode" chips on values (grounds §R) can be read as reading mode or entry mode rather than design scale.
- confidence: high

### TOKEN: design scale   (variants: Design Mode, Design Hierarchy, Three-Tier Design Hierarchy, `design_scale`, scale)
- type: synonym-split
- senses:
  1. design scale = Mode names | "**Universal Mode / Population Mode / Person Mode** become the sole canonical names for the design scales" | governance/evidence-architecture.md:200 | authority: schema `specifications.design_scale`; unification DR | live
  2. Design Hierarchy | "**Design Hierarchy** locates the *kind of design decision* and its *scale*" | governance/evidence-methodology.md:73 | authority: A6 | live
  3. Three-Tier Design Hierarchy | "Three-tier design hierarchy: Universal Mode is *universal design / code compliance*, never *best practice*." | governance/adversarial-use-framework.md:31 (also "Q4 (Co-1 ↔ Three-Tier interaction)", governance/co1-operational.md:464) | authority: DB D-0003 ACTIVE | retired-live
  4. scale as directness dimension | "scale-directness (DIRECT/ADJACENT/DOWN-WEIGHTED/NON-ANCHORING)" | governance/evidence-architecture.md:86 | authority: schemas/directness.py | live (different referent)
- self-flagged: yes (evidence-architecture.md:192–200)
- confusion risk: medium | Four names for one triad, one carrying "Tier", keep the Tier collision alive.
- confidence: high

### TOKEN: Universal Mode   (variants: universal design, Universal)
- type: scope-drift
- senses:
  1. equals the code floor | "### 5. Universal design is co-extensive with code compliance — the floor, not an aspiration" | governance/mission-and-epistemics.md:66 | authority: mission #5 | live
  2. code floor raised by evidence | "Universal Mode is a code-floor raised by population-level evidence wherever evidence supports a value above the floor." | governance/mission-and-epistemics.md:107 | authority: D-D | live
  3. home of T4–6-only determinations | "a **Universal-Mode regulatory determination**, flagged `regulatory_stratum_only`" | governance/evidence-architecture.md:121 | authority: G1b | live
- self-flagged: no
- confusion risk: medium | Under sense 1 a Universal value never exceeds code; under sense 2 it does, so the same Universal-Mode value is reported as floor or as above-floor.
- confidence: medium

### TOKEN: Person Mode   (variants: Tier 2, Person scale, Person-Mode handoff)
- type: retired-live
- senses:
  1. position within the population range | "| Tier 2 | Person-Specific Co-Design | OT assessment resolves position within Tier 1 range |" | governance/mission-PROVISIONAL.md:105 | authority: DB D-0003 (status ACTIVE) | superseded but still ACTIVE in `decisions`
  2. the individual's own needs, unbounded | "the design answers may be informed by a related disability population, but that population neither bounds nor defines the person" | governance/mission-and-epistemics.md:62 | authority: delta D-2026-07-13-person-mode-a (governance/doctrine-deltas.json:36) | live
- self-flagged: no
- confusion risk: high | Sense 1 clamps a person's answer to a population range, which the live doctrine forbids.
- confidence: high

### TOKEN: Stage   (variants: stage, Stage A/B/C, Stage 0.5, Design Stage, C-stage)
- type: homonym
- senses:
  1. pipeline stage (base … render) | "SPINE: base -> research -> evidence -> judgment -> synthesis -> specification -> render" | CLAUDE.md §3 | authority: governance/pipeline-contract.yaml | live
  2. workplan stage | "### 1.2 Stage transition (A→B, B→C)" | governance/doctrine-recheck.md:28 (also "**Stage:** 0.5 (Pre-Stage-A doctrinal decisions)", governance/pre-stage-a-decisions.md:4) | authority: workplan-co0007-v3 | superseded (workplan superseded) but triggers still defined
  3. building-project design stage | "| **Design Stage** | `DesignStage` | DD, RFO, retrofit, all |" | governance/conceptual-model.md:53 (also governance/audience-priority.md:42 "at a specific design stage") | authority: `DesignStage` enum | live in doctrine
- self-flagged: no
- confusion risk: medium | A "stage transition recheck" (doctrine-recheck) reads as a pipeline-stage event.
- confidence: high

### TOKEN: Phase   (variants: Stage A Phase N, launch phase, Phase E)
- type: homonym
- senses:
  1. workplan phase A1–A13 | "**Phase:** Stage A Phase 5 — Co-1 operational specification" | governance/co1-operational.md:19 | authority: workplan-co0007-v3 | superseded
  2. launch state | "The guidebook itself has a launch state machine." | governance/time-model.md:137 | authority: A9 | live
  3. render / extraction milestone | "renders at Phase E" | governance/grounds.md:4 (also "the extraction pass is Phase-E work", governance/evidence-architecture.md:112) | authority: none in slice | live
- self-flagged: no
- confusion risk: low | context usually disambiguates.
- confidence: medium

### TOKEN: specification   (variants: Specification entity ENT-01, specifications, Part-4 specification, specification matrix)   [seed]
- type: homonym
- senses:
  1. per-population spec rolling up into an item | "Many specifications roll up into one item. The `item_code` field on Specification already encodes this." | governance/conceptual-model.md:93 | authority: A3 | retired (item layer removed)
  2. determination row keyed on parameter + lens | "Each (`parameter_id` × at least one of `identity_code`, `icf_code`, `needs_code`) cell holds one of four states" | governance/evidence-architecture.md:116 | authority: schema `specifications` | live
  3. marked Part-4 value | "Every Part-4 specification carries an evidence marker" | governance/mission-and-epistemics.md:136 | authority: mission | live
  4. a document | "It is the specification document Amendment 7 calls for" | governance/co1-operational.md:266 | authority: none | live (ordinary)
  5. the space of design values | "**Axes describe specifications, not persons.**" | governance/functional-taxonomy.md:71 | authority: functional-taxonomy | retired-live
  6. Person-Mode specification (stored) vs none stored | "Person-Mode specifications are resolved by OT assessment of the named individual" | governance/co1-operational.md:256 vs "Person Mode produces no stored determinations at all" | governance/evidence-architecture.md:123 | authority: unification DR (later) | conflict
- self-flagged: no
- confusion risk: medium | "Specification" can name the pipeline stage, a determination row, a Part-4 value or a document.
- confidence: high

### TOKEN: determination   [seed]
- type: scope-drift
- senses:
  1. four-state cell record incl. pending/not_applicable | "`pending`/`not_applicable` rows carry a gap link or rationale instead" | governance/evidence-architecture.md:116 | authority: migration 026 | live (but not_applicable no longer stored: governance/evidence-methodology.md:176, owner 2026-10-29)
  2. weak-band best-practice determination | "it **is a best-practice determination at the weak band (○)**" | governance/evidence-architecture.md:121 | authority: Option A | live
  3. a value with marker (CLAUDE.md) | "*therefore 1200 mm, marked ●*" | CLAUDE.md §3 | authority: owner 2026-08-27 | live
- self-flagged: no
- confusion risk: medium | A `pending` row is a "determination" under sense 1 but has no value under sense 3.
- confidence: medium

### TOKEN: cell
- type: scope-drift
- senses:
  1. parameter × population | "Each (parameter × population) cell holds one of four states" | governance/mission-PROVISIONAL.md:90 (also governance/pre-stage-a-decisions.md:77) | authority: T-04 | superseded
  2. parameter under at least one lens | "Each cell (a parameter under at least one lens; `governance/evidence-architecture.md`) holds one of four states" | governance/mission-and-epistemics.md:111 | authority: owner 2026-08-28 | live
  3. page content unit | "apply to the same content cell" | governance/audience-priority.md:108 | authority: none | live
  4. language × jurisdiction coverage | "~82% of coverage cells NOT-RUN" | governance/functional-taxonomy.md:400 | authority: none | live
- self-flagged: no
- confusion risk: medium | T-04, which is still cited as the state-machine authority, keys cells on population.
- confidence: high

### TOKEN: best practice   (variants: best-practice claim, best_practice_synthesis, best-practice synthesis)
- type: scope-drift
- senses:
  1. Population-Mode anchored value, the only full-strength kind | "a **Population-Mode best-practice determination** — the only kind rendered at anchoring strength" | governance/evidence-architecture.md:120 | authority: G1b | live
  2. weak-band code-only value | "a T4–T6-only determination *is* rendered as **"best practice as currently known"**" | governance/tier-system.md:107 | authority: Option A, owner 2026-07-21 | live
  3. code-only = error | "**A best-practice claim derived solely from code consensus is in error.**" | governance/mission-PROVISIONAL.md:49 | authority: superseded by Option A | retired, still live in CANONICAL governance/adversarial-use-framework.md:85 ("a Tier 6 source cannot underpin a best_practice_synthesis"), which contradicts its own :29
  4. different per chair | "all mean something different by "best practice."" | governance/grounds.md:125–126 (also governance/held-tensions.md:217) | authority: held-tensions T5 | live
  5. highest built (as-exists) | ""Highest held standard in practice" is shippable, precedented" | governance/held-tensions.md:302 | authority: T8 | live
  6. a model-routing modifier | "reasoning modifier = best-practice synthesis" | governance/decision-protocol.md:156 | authority: A12 | live
- self-flagged: partly (T5, T8 hold senses 4–5 deliberately)
- confusion risk: high | Sense 3 still in a CANONICAL file forbids what sense 2 requires, so a code-only value is either suppressed or rendered depending on which file is read.
- confidence: high

### TOKEN: ● ◐ ○ ⚠   (variants: marker, band, weak band, full strength, partial, strength_band)
- type: scope-drift
- senses:
  1. tier-keyed (2026-11-14) | "| `◐` | T3, T4 |" / "| `○` | T5, T6 |" / "| `⚠` | in place of the circle, where the value's basis is grey ..., unverified ... or thin |" | governance/tier-system.md:68–70 | authority: owner 2026-11-14 (OD-57/59/64) | live
  2. confirmed / standards / grey | "● (confirmed), ◐ (policy/standards only) or ○ (grey, thin, or unverified because the source could not be retrieved)" | governance/mission-and-epistemics.md:136 | authority: superseded by sense 1 | retired-live (CANONICAL mission)
  3. strength words | "**◐ partial** — supported, with real gaps." / "**○ weak** — ... includes values that many building codes agree on" | governance/grounds.md:61–62 | authority: grounds RATIFIED 2026-07-21 | retired-live (public render source)
  4. all T4–6-only cells at ○ | "any `regulatory_stratum_only` cell renders at ○ weak even where T4/T5 sources are present" | governance/evidence-architecture.md:82 | authority: DR-2026-07-21 §2.3 | superseded by sense 1 ("a cell resting on T4 alone takes `◐`", governance/tier-system.md:107) but unannotated
  5. two-marker world | "No ● or ○ marker." | governance/evidence-methodology.md:381 | authority: A6 | superseded
  6. engine lag | "Until T-117 lands, `schemas/tier_derivation.py` `band()` and the `specifications.marker` CHECK implement the earlier table" | governance/tier-system.md:81 | authority: tier-system §5 | live
- self-flagged: yes (tier-system.md:81)
- confusion risk: high | A T4-only value is ◐ under sense 1 and ○ under sense 4, and grey is ○ under senses 2–3 but ⚠ under sense 1, so the same value carries different markers by file.
- confidence: high

### TOKEN: grey   (variants: `grey` evidence_type, source_type 'grey', grey_flag, metadata_quality 'GREY', T3-grey, grey basis)
- type: key-collision
- senses:
  1. evidence_type, transitional | "`grey` (grey literature, organizational reports not classifiable above) ... transitional states" | governance/evidence-methodology.md:43 | authority: TIER_MAP | live (DB: 6 rows at tier 3)
  2. marker trigger at any tier | "where the value's basis is grey (any tier, T3 grey included)" | governance/tier-system.md:70 | authority: owner 2026-11-14 | live
  3. a quasi-tier | "tiered normally (Co-1/Tier 3/grey per content)" | governance/functional-taxonomy.md:359 | authority: none | live
  4. separate DB columns | schema `evidence_sources.source_type` CHECK includes 'grey'; `grey_flag`; `metadata_quality` 'GREY' | authority: schema | live
- self-flagged: no
- confusion risk: medium | "Grey" set in one of four columns does not imply the others, so the ⚠ trigger can miss a grey source or hit a non-grey one.
- confidence: high

### TOKEN: thin   (variants: THIN, THIN-BASE, thin evidence)
- type: homonym
- senses:
  1. ⚠ basis: not directly about the people, conjecture | "the evidence does not directly concern the people the value is shown for and is conjecture" | governance/tier-system.md:73 | authority: owner 2026-11-14 | live
  2. proxy-coverage disclosure | "All IntD-relevant specifications carry THIN-BASE disclosure." | governance/population-taxonomy.md:47 | authority: A7 | superseded (ID now first-class)
  3. search-coverage status | "| `status` | SEARCHED, THIN, NO-DATA, NOT-RUN |" | governance/jurisdiction-philosophy.md:58 | authority: A8 | live
  4. `provisional` "thin evidence" | "whether a `provisional` cell ("thin evidence", OD-10) is thin in the `⚠` sense" | governance/tier-system.md:80 | authority: not yet ruled | open
- self-flagged: yes (tier-system.md:80)
- confusion risk: medium | Jurisdiction THIN or `provisional` read as sense 1 adds an unruled ⚠.
- confidence: high

### TOKEN: provisional   (variants: PROVISIONAL)
- type: homonym (plus scope-drift)
- senses:
  1. cell state below `stated` | "Synthesis based on evidence that is rich enough to produce a qualified claim, but does not meet the `stated` threshold." | governance/evidence-methodology.md:121 | authority: T-04, schema CHECK | live
  2. Co-1-only synthesis | "the synthesis IS made, marked `provisional` with confidence flag" | governance/pre-stage-a-decisions.md:69 | authority: T-04 original | superseded by "Co-1 alone is sufficient for `stated`" (governance/evidence-methodology.md:134), unannotated in CANONICAL T-04
  3. document status | "**Status:** PROVISIONAL — committed 2026-04-26" | governance/mission-PROVISIONAL.md:2 | authority: none | superseded
  4. link status | "the link is stored with `status: PROVISIONAL` for human review" | governance/time-model.md:92 | authority: A9 | live (spec only)
  5. BPC gate | "A BPC entry is PROVISIONAL until the Co-1 pass covers ≥9 languages." | governance/jurisdiction-philosophy.md:63 | authority: superseded by OD-13 | superseded
- self-flagged: no
- confusion risk: high | Sense 2 still in a CANONICAL decision record downgrades a Co-1-anchored cell the live threshold makes `stated`.
- confidence: high

### TOKEN: stratum   (variants: regulatory stratum, evidence stratum, stratum (i)/(ii)/(iii), regulatory_stratum_only)
- type: homonym
- senses:
  1. T4–T6 | "**T4–T6** — the **regulatory stratum**" | governance/evidence-architecture.md:44 | authority: unification DR | live
  2. claim generality class | "every claim declares its stratum — (i) invariant mechanism (physiological), (ii) typology-conditional parameter ..., (iii) culturally situated application" | governance/held-tensions.md:86–89 | authority: T1 | live
  3. matrix row (tier × type × grain) | "Rows are evidence strata (tier × type × default grain)" | governance/evidence-architecture.md:66 | authority: G4 | live
  4. sampling stratum | "first-alphabetical filename within each topic group's stratum" | governance/doctrine-recheck.md:122 | authority: A13 | live
- self-flagged: no
- confusion risk: medium | "Stratum labels" on pages (grounds §R) can be read as the regulatory stratum flag.
- confidence: high

### TOKEN: regulatory_stratum_only / code_floor_only
- type: synonym-split
- senses:
  1. T4–6-only flag | "flagged `regulatory_stratum_only` (extending migration 026's `code_floor_only`, which covers only the T6-only case" | governance/evidence-architecture.md:121 | authority: schema, both columns live in `specifications` | live
- self-flagged: yes (same line)
- confusion risk: medium | Two live flags with nested scope; a check reading one misses cells set only on the other.
- confidence: high

### TOKEN: anchor   (variants: anchoring, NON-ANCHORING, anchoring-band, ICF anchors, cultural_claim_anchor)
- type: homonym
- senses:
  1. grain-directness outcome | "(a) **NON-ANCHORING** is the *mechanical grain-directness outcome*" | governance/evidence-architecture.md:82 | authority: schemas/directness.py | live
  2. render-anchoring at weighted strength | "(b) **Render-anchoring at weak weighted strength** is now permitted" | governance/evidence-architecture.md:82 | authority: Option A | live
  3. ICF findability hook | "Where an ICF `b`-code anchor (a body-function code) appears, it serves *findability*" | governance/functional-taxonomy.md:38 | authority: functional-taxonomy | retired-live
  4. cultural exemption source | `specifications.cultural_claim_anchor` | governance/evidence-architecture.md:141 | authority: H2 | live
- self-flagged: yes — "Two distinct facts share the word "anchoring" in the code-grain rows" (governance/evidence-architecture.md:82)
- confusion risk: medium | "NON-ANCHORING" T6 read as "cannot render" contradicts Option A.
- confidence: high

### TOKEN: access need   (variants: access needs, needs_code, Axis 1, functional needs)
- type: scope-drift
- senses:
  1. environment's obligation (ICF e) | (DB) `access_needs.design_obligation`, e.g. A-REACH "Be physically reachable"; ruling: "`access_needs` | ICF **e** (environmental factors) | `design_obligation` | what the environment must do" | references/project-standards.md:1119 | authority: owner 2026-08-25 ruling; lens 2026-08-28 | live
  2. a tagging axis | "Access needs (Axis 1) are the tagging axis" | governance/population-taxonomy.md:23 | authority: DR-2026-07-23 | live wording, retired "axis"
  3. a kind of group membership | "`MOVE` and `VES` are access needs, not populations" | governance/population-taxonomy.md:16 | authority: OD-37 | live
  4. a person's functional needs (Person Mode) | "The individual's own specific functional needs — their circumstances, capabilities, impairments, and comorbidities" | governance/mission-and-epistemics.md:62 | authority: mission #4 | live (different referent, similar words)
- self-flagged: no
- confusion risk: medium | Sense 3 treats a need as a group of people; sense 1 makes it what a building must do, so re-tagging MOVE/VES changes the lens's meaning.
- confidence: medium

### TOKEN: functional demand   (variants: demand, icf_demands, environmental demand)
- type: scope-drift
- senses:
  1. demand the environment places | "an environmental demand that bodies meet variably, which design parameters can lower, meet, or fail" | governance/functional-taxonomy.md:140 (column "Demand the environment places", :148) | authority: functional-taxonomy | retired
  2. the person's demand (ICF b/d), opposite of obligation | "| `axes` → `icf_demands` | ICF **b** (body function) + **d** (activity/participation) | `mechanism` | the person's functional demand |" | references/project-standards.md:1118 | authority: owner 2026-08-25 | live ruling (no `icf_demands` table in the DB today)
- self-flagged: yes in the ledger ("demand on one side, obligation on the other", references/project-standards.md:1122)
- confusion risk: medium | Sense 1 puts the demand on the environment side, which the ruling assigns to access needs; reading doctrine as written collapses person and environment.
- confidence: medium

### TOKEN: audience / role / chair / door / view
- type: synonym-split (scope-drift in membership)
- senses:
  1. four audiences | "The four named audiences — designers, disabled people, occupational therapists, policymakers" | governance/audience-priority.md:24 | authority: audience-priority CANONICAL | live
  2. five roles incl. carer | "Designer/technical, OT/clinical, Policymaker/policy, Disabled person/plain-language, Carer/plain-language-care-context" | governance/evidence-architecture.md:163 | authority: armature v4 §4.5 | live; DB `weighting_profile` has no carer row
  3. five chairs incl. advocate, no carer | "**Five chairs.** A disabled person, an advocate, a policymaker, a designer, and a therapist" | governance/grounds.md:124 | authority: grounds | live; advocate is "a **use-pattern within the disabled-person primary audience**", governance/evidence-architecture.md:165
  4. five epistemic communities | "lived experience / advocacy / policy / design / practice" | governance/held-tensions.md:211 | authority: T5 | live
  5. role = mapping weight | "replaces v1.0's flat PRIMARY/SECONDARY roles as the honesty mechanism" | governance/functional-taxonomy.md:232 | authority: none | retired-live
- self-flagged: no
- confusion risk: medium | Rendering views are built per role while priority rules are per audience, and the two lists differ (carer, advocate).
- confidence: high

### TOKEN: practice   (variants: practice-value, practice-stream, `practice` (Co-3), practitioner)   [seed]
- type: homonym
- senses:
  1. as-built value | "Practice-value / possible-value / delta rendering" | governance/held-tensions.md:318 | authority: T8 | live
  2. firm/practitioner evidence stream | "## 10. Practitioner / firm practice-stream (closes GAP-299)" | governance/tier-system.md:115 | authority: DR-2026-07-20 | live
  3. Co-3 encoding | "A dedicated `practice` (Co-3) encoding is defined in the DR; its audit representation is deferred" | governance/tier-system.md:122 | authority: DR | deferred
- self-flagged: no
- confusion risk: medium | "Practice value" (built) beside "best practice" (evidence-anchored) inverts T8.
- confidence: high

### TOKEN: delta
- type: homonym
- senses:
  1. code-vs-evidence gap | "the code-vs-best-practice **delta**" | governance/evidence-architecture.md:165 | authority: G5 | live
  2. doctrine change record | "the delta adopted INTO that state" | governance/doctrine-deltas.json:2 | authority: DR-2026-07-21 | live
  3. PMP threshold-vs-ceiling gap | "PMP walks measure the signed gap between stated thresholds and empirical ceilings (`pmp_gap_signed`)" | governance/held-tensions.md:309 | authority: none | live
  4. FDR classification | "FDR delta-classification CONTRADICTS" | governance/evidence-architecture.md:145 | authority: H4 | live
- self-flagged: no
- confusion risk: low | contexts differ.
- confidence: high

### TOKEN: floor
- type: homonym
- senses:
  1. code minimum (T6) | "Tier 6 codes are the compliance floor, not the aspiration." | governance/mission-and-epistemics.md:46 | authority: Core Doctrine | live
  2. the generalization as baseline | "The generalization is legitimate **as the floor**" | governance/functional-taxonomy.md:112 | authority: owner 2026-07-21 | live
  3. check-registry floor | "changing what stops CI is a different decision from tightening a floor" | governance/evidence-architecture.md:157 | authority: check-registry `min_items` | live
  4. capability floor | "Prescribe **capability floors, not conduct**" | governance/held-tensions.md:252 | authority: T6 | live
- self-flagged: no
- confusion risk: low
- confidence: high

### TOKEN: synthesis
- type: homonym
- senses:
  1. pipeline stage | "| **synthesis** | What the judgments say together" | CLAUDE.md §3 | authority: spine | live
  2. T2 source kind | "**T2** — synthesis: (a) systematic reviews / meta-analyses; (b) named-organisation evidence-based standards." | governance/evidence-architecture.md:42 | authority: tier-system §2 | live
  3. the whole guidebook | "The guidebook is a **pre-launch single-author synthesis**" | governance/mission-and-epistemics.md:153 | authority: mission | live
  4. BPC field | "Each sampled BPC's `best_practice_synthesis` field is classified" | governance/doctrine-recheck.md:128 | authority: A13 | live
- self-flagged: no
- confusion risk: medium | "Synthesis evidence" (a T2 source) is confused with synthesis-stage output.
- confidence: high

### TOKEN: dimension
- type: homonym
- senses:
  1. evidence dimension | "The evidence dimension(s) present (e.g., "Tier 4–5 international standards")" | governance/evidence-methodology.md:154 | authority: A6; columns `confidence_dimensions_present/absent` | live
  2. directness dimension | "Three dimensions: population-directness ..., value-directness ..., scale-directness" | governance/evidence-architecture.md:86 | authority: schemas/directness.py | live
  3. armature dimension (role / person / scope) | "## Three-Dimensional Armature" | governance/pre-decision-multimodal-access-armature.md:17 | authority: none | superseded
  4. filter / interaction dimension | "they are filter dimensions" | governance/conceptual-model.md:49 | authority: A3 | superseded
- self-flagged: no
- confusion risk: low
- confidence: high

### TOKEN: PROXY   (variants: proxy, proxied, rests_on_proxy_inference)
- type: homonym
- senses:
  1. population-directness grade | "population-directness (EXACT/PARTIAL/PROXY/MISMATCH)" | governance/evidence-architecture.md:86 | authority: schema `evidence_population_match.match_grade` | live
  2. coverage proxy | "It is proxied through DEM (wayfinding, cognitive simplicity) and NDV" | governance/population-taxonomy.md:47 | authority: A7 | superseded
  3. project inference | `specifications.rests_on_proxy_inference`; tier_basis "direction(proxy_inference)" (DB) | authority: schema | live
  4. open link to thin | "whether every PROXY grade makes a value thin" | governance/tier-system.md:80 | authority: not yet ruled | open
- self-flagged: yes (tier-system.md:80)
- confusion risk: medium | A PROXY match grade read as a proxy inference (thin, ⚠) changes the marker.
- confidence: high

### TOKEN: EXACT
- type: key-collision
- senses:
  1. population-directness value; 2. value-directness value | "population-directness (EXACT/PARTIAL/PROXY/MISMATCH), value-directness (EXACT/WITHIN-TOLERANCE/NOT-FOUND/CONTRADICTED)" | governance/evidence-architecture.md:86 | authority: schemas/directness.py | live
- self-flagged: no
- confusion risk: low | one token on two scales, so a bare "EXACT" cannot be placed.
- confidence: high

### TOKEN: T1…T9 / T-NN   (variants: [T1]–[T8], T-03, T-117)
- type: key-collision
- senses:
  1. evidence tier | "The Guidebook's evidence tiers run T1–T6" | governance/tier-system.md:11 | authority: tier-system | live
  2. held tension | "Amendments are annotated **[T1]–[T8]** to the tensions they instantiate in `governance/held-tensions.md`" | governance/functional-taxonomy.md:20 (e.g. "### §3.1 The emergence guarantee **[T3]**" directly above a Co-1 tier sentence, :215–220) | authority: held-tensions | live
  3. audit finding | "## Decision T-03 · Co-1 tier encoding" | governance/pre-stage-a-decisions.md:32 | authority: audit v2 | live
  4. validator check id | "| T-03 | Supersedence cycles | ERROR |" | governance/time-model.md:174 | authority: A9 | spec only
  5. task id | "Until T-117 lands" | governance/tier-system.md:81 (also "T-054", "T-114", governance/population-taxonomy.md:16) | authority: none | live
- self-flagged: no
- confusion risk: medium | "[T3]" in functional-taxonomy reads as Tier 3 beside tier text.
- confidence: high

### TOKEN: D- / R- / ENT- / A- prefixes
- type: key-collision
- senses:
  1. D-: decision-register id | "**D-0157 amendment, 2026-08-05.**" | governance/evidence-methodology.md:3 | authority: `decisions` table | live
  2. D-: decision category | "| D-DOCT | Doctrinal |" | governance/decision-protocol.md:25 | authority: schema `decisions.category` | live
  3. D-: lettered decision | "per decision D-E" | governance/mission-and-epistemics.md:44 | authority: DR-2026-05-29 | live
  4. D-: audit finding / pre-Stage decision | "## Decision D-03 · Co-1 operational role" | governance/pre-stage-a-decisions.md:99; "partial D-04 epistemic defense", governance/doctrine-recheck.md:5 | live
  5. D-: doctrine delta id | ""delta_id": "D-2026-06-evidence-ladder"" | governance/doctrine-deltas.json:8 | live
  6. R-: checklist item vs RULINGS | "**checklist item R6**" | governance/functional-taxonomy.md:194 vs "(plan step 1.6, RULINGS R4)" | governance/tier-system.md:55 | live
  7. ENT-: entity type vs pipeline atom | "| ENT-01 | **Specification** |" | governance/conceptual-model.md:19 vs atom "ENT-208" | workplan/pipeline-state-graph/AMBIGUITIES.tsv:117 | live
  8. A-: phase vs access need vs item category | "A5 §3.4" (passim) vs DB need codes `A-REACH` vs "| Item category | A (circulation) through K (technology) |" | governance/pre-decision-multimodal-access-armature.md:85 | live / retired
- self-flagged: yes for E-/ENT- only (governance/conceptual-model.md:13)
- confusion risk: medium | `D-03` vs `D-0003` (both in DB-adjacent records) and `A-REACH` vs `[A-Z]-NN` item codes are visually close.
- confidence: high

### TOKEN: LPA / ID / COM / ALL / SEN–OAD–CHD   (identity codes)
- type: homonym
- senses:
  1. LPA as an organisation (T2 source example) | "LPA, RNID, HLAA, IDA, Habinteg evidence-based standards" | governance/mission-and-epistemics.md:92 | authority: none | live; vs identity code LPA "little people" (DB; governance/population-taxonomy.md:56)
  2. ID as intellectual disability | "`ID` (intellectual disability) is now **first-class**" | governance/population-taxonomy.md:20 | authority: DR-2026-07-23 | live; vs jurisdiction code ID (Indonesia): "leaves BD, BR, EG, ID, IN, KE, NG and ZA out of scope" | governance/jurisdiction-philosophy.md:25
  3. COM = complex conditions (DB identity) vs `AX-COM-E` "Expressive-communication demand" | governance/functional-taxonomy.md:164 | retired-live
  4. ALL: "`ALL` is not a population — it is a scope marker" | governance/population-taxonomy.md:64 | yet a row of the identity lens, description "Item is not population-specific; applies to everyone" (DB) | live
  5. older adults: life-stage `SEN` ("Life stage (SEN older adults, CHD children) is an **orthogonal modifier**", governance/population-taxonomy.md:21) vs "**`OAD` older adults** (demographic ...)" admitted as a profile | governance/functional-taxonomy.md:310; CHD a supplementary population code at :55 | live / retired-live
- self-flagged: no
- confusion risk: medium | `ID` in a jurisdiction column versus the identity lens, or LPA as source versus population, mis-files rows silently.
- confidence: high

### TOKEN: "/" and "+" in codes
- type: key-collision
- senses:
  1. sub-code | "The slash notation for sub-codes (MOB/AMB) is distinct from the slash notation for multi-population spaces." | governance/population-taxonomy.md:132 | authority: CO-0003 | superseded (flat set, no sub-codes)
  2. different people sharing a space | ""DEAF/VIS" means a space must serve both a deaf person and a visually impaired person" | governance/population-taxonomy.md:130 | authority: CO-0003 | live?
  3. "+" = one person, co-occurring | ""MOB+VIS" means a person who has both" | governance/population-taxonomy.md:129 | authority: CO-0003 | live?
- self-flagged: yes (:132)
- confusion risk: low | sub-codes retired, but VIS/BLIND-style shorthand persists (armature:120).
- confidence: medium

### TOKEN: freshness window
- type: scope-drift
- senses:
  1. A9 table | "| 1 | Clinical research | 7 years |" / "| 1 | Co-1 | 5 years |" / Tier 4–6 "edition-driven" | governance/time-model.md:116–124 | authority: A9 CANONICAL | live
  2. A11 restatement | "(Tier 4–5 standards: 5 years; Tier 6 codes: 2 years; Co-1: 7 years; Tier 1–3 lit: 10 years)" | governance/legal-regulatory.md:57 | authority: A11 CANONICAL | live
- self-flagged: no
- confusion risk: medium | Co-1 re-verification is 5 years in one canonical file and 7 in the other.
- confidence: high

### TOKEN: jurisdiction scope   (variants: 24 jurisdictions, 24/46/49 structure)
- type: retired-live
- senses:
  1. owner-ruled, derived from `lang_jur_map.scope_status` | "The scope is held in `base`, on `lang_jur_map.scope_status`" | governance/jurisdiction-philosophy.md:13 | authority: OD-04, OD-112 | live
  2. fixed 24 | "States that the guidebook covers 24 jurisdictions per A8" | governance/legal-regulatory.md:83 (also "The 24/46/49 jurisdiction structure (per A8)", governance/audience-priority.md:86) | authority: retired 2026-12-02 correction | retired-live
- self-flagged: yes (governance/jurisdiction-philosophy.md:25)
- confusion risk: medium | The disclaimer text names a set that no longer exists.
- confidence: high

### TOKEN: CANONICAL   (variants: RATIFIED, OPERATIVE, SIGNED OFF, DECIDED, PRE-DECISION)   [seed: status]
- type: scope-drift
- senses:
  1. superseded and canonical at once | "**Status:** SUPERSEDED (population code set)" | governance/population-taxonomy.md:2 vs "| Status | CANONICAL |" | :171; held-tensions lists it "(CANONICAL)" | governance/held-tensions.md:20 | live
  2. operative and proposed at once | "Doctrine OPERATIVE" | governance/functional-taxonomy.md:3 vs "| `functional-taxonomy.md` + PR #52 | PROPOSED |" | governance/held-tensions.md:382 | live
- self-flagged: no
- confusion risk: medium | A reader or `doctrine_recheck.py` (which reads `Status: CANONICAL`) treats retired text as binding.
- confidence: high

### TOKEN: state
- type: homonym
- senses:
  1. cell state | "| `stated` | Normal rendering |" | governance/evidence-methodology.md:120 | live
  2. collaborator state | "There is no Reviewer state. There is no Drafting state." | governance/co1-operational.md:74 | superseded fiction
  3. launch state | governance/time-model.md:137 | live
  4. contamination rubric | "classify each per the four-state rubric" | governance/doctrine-recheck.md:59 | live
- self-flagged: no
- confusion risk: low
- confidence: high

### TOKEN: pending   [seed]
- type: homonym
- senses:
  1. cell state | "Evidence too sparse across all dimensions to synthesize." | governance/evidence-methodology.md:122 | live
  2. convergence status | "`pending_assessment`: Evidence exists in multiple dimensions but the value-level convergence assessment has not yet been performed." | governance/evidence-methodology.md:248 | live
  3. unverified flag | "carries an `[UNVERIFIED-PENDING]` flag" | governance/evidence-methodology.md:206 | live
- self-flagged: no
- confusion risk: low
- confidence: high

### TOKEN: register
- type: homonym
- senses:
  1. claim-strength language per audience register | "The claim-strength register map" | governance/evidence-architecture.md:167 | live
  2. lists: gap register, axis register, Held Tensions Register | "| `pending` | `[BEST-PRACTICE-PENDING]` + gap link | Evidence sparse across all dimensions | Validator requires gap-register entry |" | governance/mission-and-epistemics.md:117; "### §2.1 The axis register (17)", governance/functional-taxonomy.md:146 | live / retired
- self-flagged: no
- confusion risk: low
- confidence: high

### TOKEN: marker   (variants: evidence marker, display marker, build-state marker, lived-experience markers)
- type: homonym
- senses:
  1. ●◐○⚠ | "Every Part-4 specification carries an evidence marker" | governance/mission-and-epistemics.md:136 | live
  2. pending display text | "1. A `[BEST-PRACTICE-PENDING]` display marker" | governance/evidence-methodology.md:166 | live
  3. build-state annotation | "DR-2026-07-21 §5: markers are removed only by the follow-up that lands the behavior." | governance/evidence-architecture.md:122 | live
  4. provenance chip | "the lived-experience markers, the disagreement displays, and this page are yours" | governance/grounds.md:160 | live
- self-flagged: no
- confusion risk: low
- confidence: high

### TOKEN: item   [seed]
- type: retired-live
- senses:
  1. retired Part-4 container | "the Item entity (ENT-08) and every relationship keyed on it ... were removed with the item layer" | governance/conceptual-model.md:5 | authority: owner 2026-09-01; migration 107 | retired
  2. still used as live unit | "| Item specifications | Designer information-finding + disabled-person information-finding |" | governance/audience-priority.md:142; "instantiated per item and situation", governance/grounds.md:181; "stated per item", governance/held-tensions.md:312; DB `base_taxonomy_identity` ALL: "Item is not population-specific" | retired-live
- self-flagged: yes (conceptual-model.md:5)
- confusion risk: medium | Ratified render doctrine still instantiates questions "per item".
- confidence: high

### TOKEN: slug
- type: scope-drift
- senses:
  1. one population per slug | "Each slug covers exactly one population." | governance/population-taxonomy.md:136 | authority: superseded 2026-08-24 (annotated) | superseded
  2. slugs serve axes | "slugs serve *axes*; population linkage is *derived* through the axis layer" | governance/functional-taxonomy.md:336 | authority: retired with axes | retired-live
- self-flagged: yes (both annotated)
- confusion risk: low
- confidence: high

### TOKEN: source   (variants: source_type, evidence_type, co1_source_type)   [seed]
- type: key-collision
- senses:
  1. `evidence_type` vocabulary | "Values: `clinical`, `co1`, `co2`, `sr_meta`, `standard_eb`, `national_fw`, `code`, `grey`, `unknown`." | governance/evidence-methodology.md:50 | authority: TIER_MAP | live
  2. retired spellings | "(one of: `clinical`, `co1`, `co2`, `sr_meta`, `standard_evidence_based`, `national_framework`, `code`)" | governance/pre-stage-a-decisions.md:42 | authority: T-03 | retired-live (CANONICAL)
  3. `source_type` overlaps (`'grey'`, `'code'`, `'standard'`, `'guideline'`) | schema CHECK on `evidence_sources.source_type` | authority: schema | live
  4. `co1_source_type`, no CHECK | "The column declares no CHECK; `schemas.enums.Co1SourceType` is its vocabulary (RULINGS R11)." | governance/evidence-architecture.md:94 | live
- self-flagged: no
- confusion risk: medium | `code`/`grey` appear in two source columns with different meanings.
- confidence: high

### TOKEN: claim   [seed]
- type: homonym
- senses:
  1. best-practice claim | governance/tier-system.md:11 | live
  2. claim type (mechanism vs preference) | "T1 anchors claims that turn on mechanism; Co-1 anchors claims that turn on user-stated preference" | governance/evidence-architecture.md:41 | live
  3. functional-need vs descriptive claim | "**cannot anchor a functional-need claim**" | governance/tier-system.md:122 | live
  4. the project's hypothesis | "The hypothesis is the project's distinctive epistemic claim." | governance/mission-and-epistemics.md:126 | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: evidence
- type: homonym
- senses:
  1. pipeline stage (admission, identity, verification) | CLAUDE.md §3 table | live
  2. the state machine named "evidence-state" but holding determinations | "## 2. Evidence-state machine" | governance/evidence-methodology.md:112 | live
- self-flagged: no
- confusion risk: low | "evidence-state" work belongs to specification, not the evidence stage.
- confidence: medium

### TOKEN: handoff
- type: homonym
- senses:
  1. Person-Mode handoff record | "What the guidebook stores for Person Mode is the *handoff*" | governance/evidence-architecture.md:123 | live
  2. OT use-pattern | "| Specialist-handoff |" | governance/audience-priority.md:76 | live
  3. phase document | "**Q1 from A6 handoff:**" | governance/evidence-methodology.md:140 | historical
- self-flagged: no
- confusion risk: low
- confidence: high

---

## Examined, one stable meaning
DAR; directness; grain; GRADE; Option A; register map tuple; harm-asymmetry; values-based conflict; meta-methodological citation; DPO; CRPD Art. 4.3; evidence-level engagement; participation-level engagement; solo-only-permanent; situation; root / genealogy; derivation_paths; cultural-claim protection; NOT_ASSESSED; mapping confidence; use-pattern; representation-checking; advocacy-brief; teaches-not-prescribes; V-NN vectors; CS-NN threads; G1–G8; I1–I5; OD-NN; OR-NN; standard family / edition; supersedence; verification_status; parameter; jurisdiction code; UK-not-GB; weighting_profile (as table); code_currency_status; model-routing notation; category (decision); coverage

## Undefined in slice
BPC; PMP; FDA (functional-deficit-auditor skill; also readable as the US agency); FDR; ISW; TIER_MAP contents; Part N numbering; ELCI; DSDG; voice-style §8.1 "tier-located authority"; "specification-tier framing" (governance/adversarial-use-framework.md:58); "Core Doctrine" / "L20" (project-standards line references); "three-dimensional query interface"; RULINGS R-numbers; "the posture DR"; "the ledger"; "situations" table (named, not in the DB)

## Not read
None. All 21 files were read in full. [SKIPPED: none]
