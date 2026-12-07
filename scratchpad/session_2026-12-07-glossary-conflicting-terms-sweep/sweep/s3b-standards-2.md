# Slice s3b-standards-2 — references/project-standards.md lines 3178–6407

Read in full: from the entry straddling 3201 ("Owner ruling 2026-09-13 — a derived figure takes a WEIGHTED AVERAGE", line 3178) to the end of the entry straddling 6400 ("Delegated resolution 2026-11-13 — OD-45", ending line 6406). Every line in that range was read. Dates are entry dates; later entries in this ledger supersede earlier ones. Live-DB facts were checked read-only on 2026-12-07.

---

### TOKEN: lens   (variants: lens set, lens column, lens tag, lens model, lens codes, disability lens, audience lens, identity lens, ICF lens, medical lens)
- type: homonym + scope-drift
- senses:
  1. disability lens = one of the determination-key vocabularies (four, incl. medical) | "which would rename a LENS the owner ruled on 2026-08-28 (identity / ICF / access-need / medical)" | references/project-standards.md:3449 | authority: owner ruling 2026-08-28 | superseded (medical deleted 2026-11-16, outside slice)
  2. three base vocabularies, medical not among them | "READ AS: the three base vocabularies the pipeline keys on — `access_needs` ... `base_icf` ... and `populations`" | references/project-standards.md:3516 | authority: owner statement 2026-09-13 (reading, flagged unresolved) | superseded by later deletion of medical
  3. lens = "model for discussing disability" | "we have different models for discussing disability (ICF, population identity, access needs)--we need to have each model filled out" | references/project-standards.md:4614 | authority: OR-1, 2026-10-29 | live
  4. audience lens (designer, disabled person, OT, policy maker), distinct from disability lens | "There is an audience lens (the four audiences) and a disability lens (population, ICF, access needs)" | references/project-standards.md:4841 | authority: owner ruling 2026-10-30 | live
  5. audit dimension of the adversarial pass | "the audit dimensions (accuracy, logic, sequence) that migration 118 gives the adversarial pass a lens for" | references/project-standards.md:4999 | authority: migration 118 | live
  6. methodological viewpoint for taxonomy | "use advocacy groups and disability ethics as a lens for grouping/sorting/taxonomy" | references/project-standards.md:5931 | authority: owner statement 2026-11-12 (14th) | live
  7. the demand layer explicitly removed from lens status | "The demand layer is untouched and is no longer a lens." | references/project-standards.md:3499 | authority: migration 081 | live
- self-flagged: yes — "it is a lens on how the groupings within them are drawn" (5935) distinguishes sense 6 from the four lens columns.
- confusion risk: high | An instruction to "fill every lens" can be read as audience lenses or as adding a methodological lens, and the lens count (three vs four) depends on the date read.
- confidence: high | all quoted verbatim; medical deletion date taken from CLAUDE.md, outside slice.

### TOKEN: model   (variants: models, lens model, model-generated)
- type: homonym
- senses:
  1. model of disability (identity / ICF / access need), = lens | "Fill every relevant model on a determination and on the figures under it" | references/project-standards.md:4648 | authority: OR-1 2026-10-29 | live
  2. AI model | "a model-generated alias may be used for a search if the search is flagged" | references/project-standards.md:4697 | authority: OR-12b | live
- self-flagged: no
- confusion risk: medium | "the model fills every model" reads ambiguously; "model-generated" codes vs "model" lens codes.
- confidence: high

### TOKEN: population   (variants: populations, population_code, PopulationCode, population lens, design_scale='population', population match, population umbrella, identity population)
- type: retired-live + homonym
- senses:
  1. the identity registry (table `populations`), renamed | "`populations` becomes `base_taxonomy_identity`, `population_icf_links` becomes `identity_icf_map`, and `population_code` becomes `identity_code`" | references/project-standards.md:4461 | authority: migration 115, RULINGS R49(c) | retired (table/column)
  2. `PopulationCode` enum | "`PopulationCode` is retired (R44)" | references/project-standards.md:4435 | authority: RULINGS R44 | retired
  3. owner still names the identity lens "population" on the live surface | "a disability lens (population, ICF, access needs)" | references/project-standards.md:4841 | authority: owner 2026-10-30 | live (as wording)
  4. a design mode, not a group | "different design modes of universal vs population vs person specific?" | references/project-standards.md:6256 | authority: schema `specifications.design_scale IN ('universal','population','person')` | live
  5. study/served population in match grading, names deliberately kept | "`evidence_population_match` and its `target_population` and `study_population` columns keep their names" | references/project-standards.md:4463 | authority: LED-127 (served_group/study_group not applied) | live
- self-flagged: yes — "`populations` is an English word and fails that file's admission test 4, and `population_code` is held back" (4463)
- confusion risk: high | "population" may mean the identity registry, a design scale value, or the served group of a study; writers filling `design_scale='population'` vs tagging an identity code are different acts.
- confidence: high

### TOKEN: ALL   (variants: identity code ALL, universal, design_scale='universal', Universal Mode)
- type: scope-drift
- senses:
  1. scope marker applying to all populations | "`ALL` in this project is a scope marker, not a population ... 'means this specification applies to all populations'" | references/project-standards.md:4935 | authority: population-taxonomy.md §1.3 (cited) | superseded
  2. identity code an ALL figure reaches | "a figure tagged with the identity code ALL reaches only a determination whose identity is ALL" | references/project-standards.md:4688 | authority: OR-1b 2026-10-29 | superseded
  3. not an identity at all; universal is a design_scale value | "`ALL` is not an identity; 'universal' is `design_scale = 'universal'`, held once (rule 5)" | references/project-standards.md:6047 | authority: OD-31, owner 2026-11-12 | live
- self-flagged: yes — owner: "ALL is a generic? what do you even mean?" (4927)
- confusion risk: high | Live DB still holds `ALL` active in `base_taxonomy_identity` (checked 2026-12-07), so a writer can still tag a provision ALL as identity against OD-31.
- confidence: high

### TOKEN: MOB   (variants: mobility, MOB family, AMB, WHEEL, PROSTH, WALKAID, SCI, LMB, UPL, LLD)
- type: scope-drift
- senses:
  1. two-way split AMB/WHEEL (2026-08-25) | "widens the 2026-08-25 two-way split (ambulant people and wheelchair users) to a division by device" | references/project-standards.md:6023 | authority: owner 2026-08-25 | superseded
  2. parent with WHEEL, PROSTH, WALKAID; AMB not minted | "MOB stays as the parent ... with three device children, WHEEL ..., PROSTH ... and WALKAID" | references/project-standards.md:6064 | authority: OD-14 fifth set 2026-11-12 | superseded
  3. + SCI and LMB as children | "SCI and LMB take MOB as their parent" | references/project-standards.md:6102 | authority: OI-13 sixth set | superseded
  4. final: WHEEL (takes SCI), LLD, WALKAID; LMB→UPL outside mobility | "the mobility family is MOB with WHEEL (taking in SCI), LLD and WALKAID; LMB becomes UPL outside mobility" | references/project-standards.md:6158 | authority: OI-13 ninth set | live (ruling); DB not yet migrated
- self-flagged: yes — each set says "This supersedes ..." (6126, 6146, 6162)
- confusion risk: high | Live DB (2026-12-07) still has SCI, LMB active under category `mobility` and no WHEEL/LLD/UPL rows, so the registry contradicts the latest ruling.
- confidence: high

### TOKEN: MOVE / VES
- type: scope-drift
- senses:
  1. identity codes in registry | live row `('MOVE','active','neurological')` | data/guidebook.db base_taxonomy_identity (checked 2026-12-07) | authority: schema rows | live
  2. access needs, not identities | "`MOVE` and `VES` are access needs and not identity populations" | references/project-standards.md:6024 | authority: OD-37 owner 2026-11-12 | live (not executed)
- self-flagged: no
- confusion risk: medium | Tagging MOVE as identity vs need gives divergent lens routing.
- confidence: high

### TOKEN: axis   (variants: axes, axis_code, AX-, demand layer, icf_demands, single_axis, clinical axis, Co-1 axis, category axes, functional-axis terms)
- type: retired-live + homonym
- senses:
  1. ICF-demand registry `axes`, codes `AX-*` — banned | "'AX-' for ICF should never ever exist anywhere." | references/project-standards.md:3399 | authority: owner ruling 2026-09-13 | retired
  2. column named `icf_code` FK into `axes` (pre-081) | "the column called `icf_code` resolves, today, to an `AX-*` value" | references/project-standards.md:3432 | authority: schema pre-migration 081 | retired
  3. evidence axis for convergence | "the cell has evidence on its clinical axis (Tier 1 to 3 clinical ...) and on its Co-1 axis" | references/project-standards.md:6372 | authority: `convergence_assessment.status` CHECK incl. 'single_axis' | live
  4. two category views (technique vs typology/room) | "Two category axes that derive from one set of rows." | references/project-standards.md:5094 | authority: owner 2026-11-06 (third) reading | live
  5. functional-axis terms | "The functional-axis terms and the method terms are declined as parameters" | references/project-standards.md:5060 | authority: E12 | live
- self-flagged: yes — the AX- ruling and the "rename therefore cannot execute as specified" note (3505-3508)
- confusion risk: high | The owner ruled `axes` a bad coined term (CLAUDE.md rule 0 proof), yet "axis" is reintroduced for convergence and categories; a reader may revive the demand layer.
- confidence: high

### TOKEN: icf_code   (variants: ICF lens, base_icf, demand_code)
- type: key-collision (historic) / scope-drift
- senses:
  1. FK into `axes(axis_code)` holding AX- values (four tables) | "each carry a real FK into `axes(axis_code)`, so the column called `icf_code` resolves, today, to an `AX-*` value" | references/project-standards.md:3431 | authority: schema pre-081 | retired
  2. real ICF codes, no FK (two tables) | "`access_need_icf.icf_code` and `population_icf_links.icf_code` ... hold real ICF codes and carry no FK into `axes`" | references/project-standards.md:3434 | authority: migration 080 | retired (now FK to base_icf)
  3. all six → `base_icf` | "all six columns named `icf_code` now point at it" | references/project-standards.md:3471 | authority: migration 081 | live
- self-flagged: yes — "must not be swept with them" (3434)
- confusion risk: medium | Frozen records from before 081 read `icf_code` as demand codes.
- confidence: high

### TOKEN: tier   (variants: T1–T6, tiers 1 and 2 countries, bucket, T-1…T-8, T-008, T-018, T-102, T-4)
- type: key-collision + homonym
- senses:
  1. evidence tier T1–T6 | "T1/Co-1/T2/Co-2/T3-clinical → `●`; T4/T5 → `◐`; T3-grey/T6 → `○`" | references/project-standards.md:3196 | authority: tier-system.md | live (band mapping later changed)
  2. owner's "tiers 1 and 2 countries" = jurisdiction buckets | "Please focus on the tiers 1 and 2 countries" | references/project-standards.md:4295 | authority: owner 2026-09-28 (recorded as Bucket 1/2) | superseded by OD-04
  3. workplan step ids `T-1`…`T-8` | "T-2 is unblocked (OR-2), and T-1 step 8 with D-1 (OR-3)" | references/project-standards.md:4636 | authority: workplan 2026-10-23 | live
  4. remediation task ids `T-008`, `T-018`, `T-102` | "the pilot of task T-008 (a claimed number checked as a number)" | references/project-standards.md:5337 | authority: REMEDIATION-WORKPLAN 2026-11-12 | live
  5. collision in one sentence | "and then ISO for T4-6 as relevant ... T-4 step 3 asks the owner these three" | references/project-standards.md:6171,6173 | authority: OR-5b | live
- self-flagged: no
- confusion risk: high | "T-4" (workplan step), "T4" (tier) and "T-004" (task) differ by one character; "tier 1 countries" invites a jurisdiction-as-evidence-tier reading.
- confidence: high

### TOKEN: D-n   (variants: D-0182 decisions, D-1…D-8 workplan data steps, D1–D13 catalogue decisions, D-27 DoD, D-OP/D-DOCT categories)
- type: key-collision
- senses:
  1. decisions-register id | "D-0170 adopted a **fourth** lens — medical — as a reader's choice, and D-0182 relaxed" | references/project-standards.md:3521 | authority: decisions table | live
  2. workplan data step | "lens tagging (D-2) fills every relevant model" | references/project-standards.md:4630 | authority: workplan 2026-10-23 | live
  3. catalogue-plan decision | "D1: yes figure from source filed by another slug allowed. skimmed values are not publishable" | references/project-standards.md:4396 | authority: owner 2026-10-09 | live
  4. Definition-of-Done item | "The Definition of Done (`...REMEDIATION-WORKPLAN.md` §10, D-27)" | references/project-standards.md:5903 | authority: REMEDIATION-WORKPLAN | live
  5. decision category code | "the conflict "D-DOCT"" | references/project-standards.md:4853 | authority: decisions.category CHECK | live
- self-flagged: no
- confusion risk: medium | "D-2" vs "D2" vs "D-0002" point to three different registers.
- confidence: high

### TOKEN: OD-n   (variants: OD-2 in DR-2026-08-19, OD-02 in REMEDIATION-WORKPLAN, OD-NN STATUS)
- type: key-collision
- senses:
  1. DR-2026-08-19 §9 open decision | "**OD-2** (`decisions/DR-2026-08-19-research-restart-operative-instrument.md` §9) recorded a drafted bucket fill order" | references/project-standards.md:4286 | authority: DR-2026-08-19 | superseded
  2. 2026-11-12 register decision | "OD-02: pages in English, originals with marked translations beside them" | references/project-standards.md:5422 | authority: REMEDIATION-WORKPLAN §8 | live
- self-flagged: no
- confusion risk: medium | `OD-2` and `OD-02` name unrelated decisions; the gate command greps the literal id.
- confidence: high

### TOKEN: R-n   (variants: R7, R13, R17 research contract; RULINGS R1–R49; R10, R11, R14)
- type: key-collision
- senses:
  1. research-contract rule | "which the research contract's R7 makes first-class evidence" | references/project-standards.md:3237 | authority: governance/research-contract.yaml | live
  2. RULINGS.md ruling number | "is `RULINGS.md` R7 as amended by R49(a), not put to the owner at this level" | references/project-standards.md:4483 | authority: RULINGS.md section (G) | live
  3. bare R17 (which register is not said) | "it ends the deferral of cross-parameter synthesis tables (R17) for the element case" | references/project-standards.md:6190 | authority: undefined in slice | live
- self-flagged: no
- confusion risk: medium | R7 names two different rules; bare "R17" cannot be resolved without context.
- confidence: medium | R17's register not confirmed.

### TOKEN: E-n   (variants: E1–E12 base-plan decisions, E-08 item codes)
- type: key-collision
- senses:
  1. base-population plan decision | "| E1 (DG-NON) | A concept first met outside English is named by the instrument's own phrase" | references/project-standards.md:5049 | authority: owner 2026-11-06 (second) | live (E1 narrowed 2026-11-06 eighth)
  2. prior-version item code (seed; CLAUDE.md §7) | "no old item code appears in a live row" | references/project-standards.md:5051 | authority: item layer deleted | retired
- self-flagged: no
- confusion risk: medium | "E1" (naming rule) next to item codes like "E-08" in the same corpus.
- confidence: medium

### TOKEN: marker / band   (variants: ●, ◐, ○, weak band, empty circle, strength_band, full marker)
- type: scope-drift
- senses:
  1. bands by membership, T3-grey and T6 share ○ | "T1/Co-1/T2/Co-2/T3-clinical → `●`; T4/T5 → `◐`; T3-grey/T6 → `○`" | references/project-standards.md:3196 | authority: tier-system.md §8 as of 2026-09-13 | superseded (CLAUDE.md 2026-11-14: ◐ T3,T4; ○ T5,T6)
  2. ○ = no research backing | "○ marks unbacked code" | references/project-standards.md:3246 | authority: owner 2026-09-13 | superseded
  3. ○ widened to unverified-because-unretrieved | "○ now stands for grey, thin **or unverified because the source could not be retrieved**" | references/project-standards.md:4544 | authority: owner 2026-10-21 (third) | superseded (CLAUDE.md now ⚠ for unverified/grey/thin)
  4. two-value schema band | "`v_best_practice.strength_band` computes a two-value band today" | references/project-standards.md:3331 | authority: view | unknown
  5. 1979 grey T3 → ○ | "`evidence_type='grey'`, `scope='intrinsic'` → **T3**, marker **○**" | references/project-standards.md:3947 | authority: owner 2026-09-18 | superseded on marker
- self-flagged: yes — "collides with the 2026-09-13 ACTION to read ○ as 'no research backing'" (4509)
- confusion risk: high | Three successive meanings of ○ and a later ⚠ glyph; a renderer applying the slice's ○ rule contradicts CLAUDE.md §6.
- confidence: high

### TOKEN: weighted / tier_weights
- type: key-collision
- senses:
  1. column that "promises" tier weights but holds audience foregrounding | "`weighting_profile.tier_weights` holds audience foregrounding — all five rows are shapes like `{"foreground":[...]` | references/project-standards.md:3198 | authority: schema column | live (DB confirms)
  2. band ordinals as weights | "The ordinals carry the weighting — inputs are equally weighted and the tiers differ." | references/project-standards.md:3327 | authority: owner 2026-09-13 | live
- self-flagged: yes — "A future implementer looking for the weights will find that column and be misled." (3200)
- confusion risk: medium | An engine reading `tier_weights` as weights computes nonsense.
- confidence: high

### TOKEN: insufficient
- type: homonym
- senses:
  1. relation edge to the baseline a finding says is inadequate | "In the 075 vocabulary `insufficient` is a RELATION, not a quality grade" | references/project-standards.md:3230 | authority: migration 075 vocabulary | live
  2. weak finding (ordinary reading, rejected) | "not a finding that is itself weak" | references/project-standards.md:3232 | authority: none | rejected
- self-flagged: yes — "the phrase carries two opposite readings" (3226)
- confusion risk: high | Reading 2 discards code-insufficiency findings (R7 harm evidence).
- confidence: high

### TOKEN: proxy   (variants: PROXY, proxy determination, proxy search, proxy provenance edge)
- type: homonym
- senses:
  1. population-match grade | "`evidence_population_match.match_grade` carries PROXY for population-of-study vs population-served" | references/project-standards.md:3617 | authority: match_grade CHECK | live
  2. dose-response inference to a range | "yes it's not perfect it's a proxy" | references/project-standards.md:3598 | authority: owner 2026-09-16 | live
  3. a determination resting on findings + threshold | "Parameter 3's proxy determination keeps its marker" | references/project-standards.md:4485 | authority: engine | live
  4. a search a candidate was misfiled on | "When a candidate's search is a proxy, backfill the real step" | references/project-standards.md:4074 | authority: owner 2026-09-26 | live
- self-flagged: yes — "THE PROJECT ALREADY HAS THE VOCABULARY FOR 'PROXY' AND SHOULD USE IT HERE" (3616), while saying the scale is not ratified
- confusion risk: medium | Grading PROXY on a population match is unrelated to marking a proxy determination.
- confidence: high

### TOKEN: verified   (variants: VERIFIED, UNVERIFIED, extraction_status='verified', verification_status, "must be verified", base "not verified")
- type: key-collision + scope-drift
- senses:
  1. source verification status | "A source that is not `VERIFIED` takes the weak band for the marker" | references/project-standards.md:4480 | authority: `evidence_sources.verification_status` CHECK | live
  2. extraction status needing a full-scope scan | "an extraction marked `verified` requires a recorded full-scope `source_scans` reading" | references/project-standards.md:4694 | authority: OR-11a; `extraction_status` CHECK | live
  3. "covered" = read, extracted then verified | "covered means that the source ... has been read and had information extracted from it then verified" | references/project-standards.md:4832 | authority: owner 2026-10-30 | live
  4. base vocabulary exempt | "none of the work in base needs to be verified and stored in evidence." | references/project-standards.md:5182 | authority: owner 2026-11-06 (seventh) | live
- self-flagged: no
- confusion risk: high | A `verified` extraction under an `UNVERIFIED` source is legal; "verified" with no table named cannot be checked.
- confidence: high

### TOKEN: claim   (variants: figure_role='claim', claim_type, claim row, floor claim, claim type, claimed_value)
- type: key-collision (seed)
- senses:
  1. figure_role value | "gathers `figure_role IN ('claim','derived')` only, so a `finding` contributes nothing" | references/project-standards.md:3605 | authority: figure_role CHECK | live
  2. claim_type value 'absent' (a finding row) | "A finding row counts for direction ... only if it is not skimmed and not `claim_type='absent'`" | references/project-standards.md:4479 | authority: claim_type CHECK | live
  3. regulatory floor claim (a cell shape) | "It is a regulatory-stratum-only floor claim, which migration 116's CHECK holds at ○" | references/project-standards.md:4558 | authority: none | live
  4. historical claim type | "Historical-provenance claims are a different claim type" | references/project-standards.md:3969 | authority: owner 2026-09-18 | live
- self-flagged: no
- confusion risk: high | A row can be figure_role='finding' and claim_type='absent'; "claim" names a role, a type and a cell kind.
- confidence: high

### TOKEN: provisional
- type: scope-drift + homonym (with "stage")
- senses:
  1. computed thin evidence (cell state) | "A cell's `provisional` keeps the computed meaning of thin evidence (2026-09-09)." | references/project-standards.md:5984 | authority: OD-10 owner 2026-11-12 | live
  2. a stage: re-read owed | "provisional means that we have to go back and review the source again to confirm information accuracy" | references/project-standards.md:4833 | authority: owner 2026-10-30 | superseded for cells by OD-10 (kept for readings)
- self-flagged: yes — "the open question on `provisional`" (5577)
- confusion risk: medium | A reading's re-read status and a cell's strength state share a word.
- confidence: high

### TOKEN: stage
- type: homonym
- senses:
  1. pipeline stage (spine) | "an earlier stage's row may record a change in its own state" | references/project-standards.md:5577 | authority: pipeline-contract.yaml | live
  2. owner's "provisional is a stage" (= a status of a reading) | "Provisional is a stage; covered means read, extracted and verified." | references/project-standards.md:4854 | authority: owner 2026-10-30 reading | live
  3. "evidence stage" in owner text read as judgment | "'evidence stage ... assign relevant populations/access needs/ICF codes' is read as the judgment stage" | references/project-standards.md:4999 | authority: OD-06 | live
- self-flagged: yes — OD-06 (5471–5477)
- confusion risk: medium | Owner stage names do not always match the spine.
- confidence: medium

### TOKEN: not_applicable / pending   (cell states)
- type: retired-live
- senses:
  1. stored not_applicable state overtaken | "so is the `not_applicable` state as a stored assertion (a cell for a lens the parameter is not relevant to is not stored)" | references/project-standards.md:4630 | authority: OR-1 2026-10-29 | retired as stored assertion
  2. stored pending cells removed | "No determination row is stored for a cell without a figure." | references/project-standards.md:5509 | authority: OD-08 delegated | live
  3. still in schema | `specifications.state IN ('stated','provisional','pending','not_applicable')` | data/guidebook.db (checked) | authority: CHECK | live; CLAUDE.md §6 still lists all four
- self-flagged: yes — "The prose that restates the four cell states and still lists `not_applicable` ... is swept in the tooling change" (4638)
- confusion risk: medium | Writers may store not_applicable/pending rows the rulings forbid.
- confidence: high

### TOKEN: item   (variants: item page, specification item, item subjects, item layer, OD/catalogue "item", "an item to which no route exists")
- type: retired-live + homonym (seed)
- senses:
  1. an unreachable source/candidate | "An item to which no route exists from anywhere this project can reach is not queued" | references/project-standards.md:3983 | authority: owner 2026-09-25 | live
  2. the topic being discussed | "we will note in discussion of the item that it has been disputed by the T2 source" | references/project-standards.md:4626 | authority: OR-6 owner | live
  3. item page = specification page | "An item page is the specification." | references/project-standards.md:4855 | authority: owner 2026-10-30 | live
  4. old Part 4 item subjects as candidate-name source | "The 93 item subjects are admitted as a basis." | references/project-standards.md:5023 | authority: owner 2026-11-06 | live; "never as containers" (5030)
  5. "an item is one parameter" (open decision) | "D6 (an item is one parameter)" | references/project-standards.md:4419 | authority: none (unanswered) | open
- self-flagged: yes — "an item subject is a lead for a quantity, never a container" (5024)
- confusion risk: high | Owner uses "item" for a page or topic while the item layer is retired and its name is a known bias source.
- confidence: high

### TOKEN: element
- type: homonym
- senses:
  1. building element (a ramp) whose page derives from parameters | "a book page for an element (a ramp) is derived from a typed term pointer to the live determinations of its parameters" | references/project-standards.md:4699 | authority: OR-14, OR-14b | live
  2. page/HTML element | "take its element-to-table mapping from the render contract" | references/project-standards.md:4866 | authority: render contract | live
  3. shared feature in a relation | "Commonality: they share an identified element (a quantity, a basis, a root)" | references/project-standards.md:5662 | authority: OD-25 | live
- self-flagged: no
- confusion risk: medium | "element" in a render context could mean the building element or the page widget.
- confidence: high

### TOKEN: specification   (variants: specifications table, specification stage, specifications pass, top-down specification, schema-spec, specification item)
- type: homonym (seed)
- senses:
  1. stage/table of determinations | "rendering is done on the basis of whatever specification has been synthesized" | references/project-standards.md:4760 | authority: OW-1 | live
  2. "specifications pass" that adjudicates and derives across rows | "This derivation is what I expect the specifications pass to be doing--adjudicating, deriving and synthesizing" | references/project-standards.md:4679 | authority: OR-14 | live
  3. top-down specification document | "The cold-entry and re-entry conditions of the top-down specification §3 stand" | references/project-standards.md:5577 | authority: OD-18 | live
  4. SQL spec document | "issued `architecture/schema-spec.md` as the SQL specification for the SQLite storage form" | references/project-standards.md:4762 | authority: D-0139 | live (does not match DB)
- self-flagged: no
- confusion risk: medium | Owner's "specifications pass ... synthesizing" overlaps synthesis stage duties.
- confidence: medium

### TOKEN: category
- type: key-collision (seed)
- senses:
  1. technique category vs building typology/room | "we have categories according to the kind of technique (acoustic, circulation, etc) as well as categories according to building typology and room" | references/project-standards.md:5072 | authority: owner 2026-11-06 (third) | live
  2. identity category (MOB etc.) | "MOB is more difficult than other categories in that it decomposes" | references/project-standards.md:5916 | authority: owner 2026-11-12 | live
  3. `base_taxonomy_identity.category` value | "`UPL`: display name ..., category `general`" | references/project-standards.md:6208 | authority: CHECK ('mobility',...,'general') | live
  4. `gaps.category` | "`REVIEW` is not a `gaps.category` value" | references/project-standards.md:4951 | authority: CHECK | live
  5. owner's "categories/topics/parameters" | "every research row for a source must list all different categories/topics/parameters" | references/project-standards.md:4985 | authority: owner 2026-11-06 | live
- self-flagged: no
- confusion risk: medium | Four vocabularies under one word.
- confidence: high

### TOKEN: term / parameter / quantity / concept   (synonym cluster)
- type: synonym-split + scope-drift
- senses:
  1. terms as base vocabulary; parameters are their promotion | "`base_parameters` — the *promotion* of those terms into the parameter layer — went" | references/project-standards.md:3363 | authority: owner 2026-09-13 | live
  2. owner treats them as one | "Ensure that all of our terms/parameters in catalogued will be leveraged" | references/project-standards.md:4385 | authority: owner 2026-10-09 | live
  3. parameters = quantities | "the list of quantities (parameters) is seeded by an open-pass scan" | references/project-standards.md:4698 | authority: OR-13 | live
  4. parameter = one measured quantity, coarse | "A parameter is one measured quantity, with every clause variation a typed condition" | references/project-standards.md:5645 | authority: OD-24 delegated | live
  5. concept = equivalence class of forms | "The unit of the register is an equivalence class." | references/project-standards.md:5165 | authority: owner 2026-11-06 (sixth) | live
  6. "concepts/items/terms/techniques" undifferentiated | "a comprehensive register of concepts/items/terms/techniques" | references/project-standards.md:5080 | authority: owner | live
- self-flagged: no
- confusion risk: high | Whether a new phrase becomes a term, a parameter or a form is the minting decision; the owner's slash-lists blur it.
- confidence: high

### TOKEN: form
- type: homonym
- senses:
  1. surface form of a concept | "A concept has many surface forms per language and jurisdiction." | references/project-standards.md:5165 | authority: owner 2026-11-06 (sixth) | live
  2. notation of one quantity (ratio vs percent) | "The determination does not select a 'canonical' form and relegate the other to a note." | references/project-standards.md:3659 | authority: owner 2026-09-17 | live
  3. storage form | "the SQL specification for the SQLite storage form" | references/project-standards.md:4762 | authority: D-0139 | live
- self-flagged: no
- confusion risk: low | Context usually separates them.
- confidence: medium

### TOKEN: alias
- type: scope-drift
- senses:
  1. attested only through observed_terms + evidence | "`db.py add-alias` requires an adjudicated observation whose quote verifies in a file saved for its source" | references/project-standards.md:5192 | authority: migration 125 | superseded for base
  2. base self-grounds with URL/page/line | "Ground a base cell by its own source columns (URL, page, line), not by an `evidence_sources` row." | references/project-standards.md:5197 | authority: owner 2026-11-06 (seventh) | live
  3. model-generated alias as flagged search aid, never vocabulary | "The model-generated and unrecorded aliases stay as flagged search aids, never vocabulary" | references/project-standards.md:5052 | authority: E4 / OR-17b | live
- self-flagged: yes — "This supersedes, for base vocabulary only, the route" (5192)
- confusion risk: medium | Whether an alias row is vocabulary or a search seed depends on provenance columns not named here.
- confidence: high

### TOKEN: cell
- type: homonym
- senses:
  1. determination cell (parameter × lens) | "No determination row is stored for a cell without a figure." | references/project-standards.md:5509 | authority: OD-08 | live
  2. base matrix cell (concept × language × jurisdiction × form) | "A base cell (a concept, a language, a jurisdiction, a form) carries where it was found" | references/project-standards.md:5191 | authority: owner 2026-11-06 (seventh) | live
  3. database table cell | "we do NOT want to have data joined in cells" | references/project-standards.md:4963 | authority: owner 2026-11-06 | live
- self-flagged: no
- confusion risk: medium | "absent cell" in base coverage vs absent determination cell.
- confidence: high

### TOKEN: coverage / covered   (variants: research coverage, search coverage, search_coverage, v_coverage_jurisdiction, coverage bucket)
- type: scope-drift (seed)
- senses:
  1. frozen grid table | "`search_coverage` ... is FROZEN" | references/project-standards.md:4341 | authority: db.py refusal | retired
  2. derived from logged searches | "The live mechanism is `search_executions.jurisdiction` plus `v_coverage_jurisdiction`/`v_coverage_language`" | references/project-standards.md:4344 | authority: correction 2026-09-28 | live
  3. covered source = read, extracted, verified | "A source counts as covered only when that has happened" | references/project-standards.md:4854 | authority: owner 2026-10-30 | live
  4. derived from base matrix | "the base register is the list the research coverage is derived from" | references/project-standards.md:5090 | authority: owner 2026-11-06 (third) reading | live
  5. criterion 3 "disability coverage" | "ensuring comprehensive coverage across all disability lenses" | references/project-standards.md:5386 | authority: delegation criteria | live
- self-flagged: no
- confusion risk: medium | "covered" (source) vs "coverage" (searches/jurisdictions) vs (disability lenses).
- confidence: high

### TOKEN: bucket   (variants: Bucket 1/2, bucket member, P1+P2+P3)
- type: scope-drift
- senses:
  1. jurisdiction list | "Bucket 1 = UN, ISO, Canada, USA, UK, Germany, Norway, Sweden, Japan, Australia; Bucket 2 = EU, ..." | references/project-standards.md:4312 | authority: owner 2026-09-28 | superseded
  2. jurisdiction-and-language pair | "a bucket member is: a jurisdiction together with its associated language, never the jurisdiction alone" | references/project-standards.md:4687 | authority: OR-8 | live
  3. replaced by P1+P2+P3 | "This replaces buckets 1 and 2 of 2026-09-28 as the first floor of research" | references/project-standards.md:5950 | authority: OD-04 owner | live
  4. covers instruments only | "the 2026-09-28 bucket order covers codes and standards, not laboratory or clinical studies" | references/project-standards.md:5987 | authority: OD-34 | live
- self-flagged: no
- confusion risk: medium | Membership and unit (country vs pair) changed three times.
- confidence: high

### TOKEN: exhausted   (variants: EXHAUSTED disposition, categorically exhausted)
- type: homonym
- senses:
  1. no route exists to an item | "`search_candidates.disposition = 'EXHAUSTED'`" | references/project-standards.md:3990 | authority: migration 096 | live
  2. bucket searched fully for a slug | "'Categorically exhausted' means a search-coverage record ... exists for every bucket-1 and bucket-2 jurisdiction" | references/project-standards.md:4302 | authority: owner 2026-09-28 | superseded with buckets
- self-flagged: no
- confusion risk: low | Context usually separates them.
- confidence: high

### TOKEN: deferred
- type: key-collision (seed)
- senses:
  1. citation mining not run yet | "`mined` means the pass ran; `deferred` means it did not." | references/project-standards.md:3746 | authority: citation_mining_status CHECK | live
  2. search not run (deferred_reason) | "A logged search whose request returned no result list ... is a search not run: recorded with `deferred_reason`" | references/project-standards.md:6394 | authority: OD-45 | live
  3. jurisdiction deliberately not searched | "including deferred ones, which are how a jurisdiction is marked deliberately not searched" | references/project-standards.md:4346 | authority: correction 2026-09-28 | live
  4. owner defers a decision | "One further status value, `DEFERRED BY THE OWNER`" | references/project-standards.md:5905 | authority: convention addendum | live
- self-flagged: no
- confusion risk: medium | A deferred search (blocked) vs a deferred jurisdiction (chosen not to search) are opposite evidential states under one column.
- confidence: medium

### TOKEN: retired   (variants: RETIRED, retired_at, deprecated, retire in place)
- type: key-collision
- senses:
  1. lower case status | "`base_parameters.status = 'retired'`" | references/project-standards.md:3545 | authority: CHECK | live
  2. upper case status | "`source_locators.status = 'RETIRED'`" | references/project-standards.md:3545 | authority: CHECK | live
  3. identity registry uses another word | "`base_taxonomy_identity.status` takes `deprecated`, not 'retired'" | references/project-standards.md:5753 | authority: CHECK ('active','deprecated') | live
- self-flagged: yes (5753)
- confusion risk: medium | Readers that filter on 'retired' miss RETIRED and deprecated rows, the exact failure the 2026-09-16 execution condition guards.
- confidence: high

### TOKEN: gate
- type: homonym
- senses:
  1. check in run_checks | "a gate on the database" | references/project-standards.md:3692 | authority: check registry | live
  2. task precondition opened by OD status lines | "A task's precondition on a decision is OPEN only when (1) the last status line is `ANSWERED BY THE OWNER`" | references/project-standards.md:5734 | authority: convention 2026-11-12 | live
  3. open question on a published cell | "recorded in the database as an open gate on the cell" | references/project-standards.md:5611 | authority: OD-21 | live
  4. determination gate | "determination gate 1 stays open, and C10 still refuses" | references/project-standards.md:3961 | authority: raise-determination-gate | live
- self-flagged: no
- confusion risk: medium | "open gate" means blocked in sense 3 but passable in sense 2.
- confidence: high

### TOKEN: instrument
- type: homonym
- senses:
  1. the operative DR | "the operative instrument ('`deferred_reason` is for searches *not run*')" | references/project-standards.md:6396 | authority: DR-2026-08-19 | live
  2. code/standard document | "native-language open passes over each P1+P2+P3 instrument" | references/project-standards.md:5097 | authority: none | live
  3. walkability script | "The walkability instrument is run as a command at the end of every wave" | references/project-standards.md:5679 | authority: OD-26 | live
  4. measurement screen | "A retraction published on an unvalidated instrument" | references/project-standards.md:3834 | authority: none | live
- self-flagged: no
- confusion risk: medium | "the instrument wins" (CLAUDE.md) vs "an instrument of that language" refer to different things.
- confidence: high

### TOKEN: identity
- type: homonym
- senses:
  1. identity lens / registry | "`populations` becomes `base_taxonomy_identity`" | references/project-standards.md:4461 | authority: migration 115 | live
  2. a concept's neutral id | "A concept's identity is its neutral id." | references/project-standards.md:5441 | authority: OD-03 | live
  3. source identity destroyed by delete | "repairs applied after a delete has already destroyed identity" | references/project-standards.md:3563 | authority: none | live
- self-flagged: no
- confusion risk: low | Sense 2 is a design term for the concept-identity change.
- confidence: medium

### TOKEN: locator
- type: homonym
- senses:
  1. page number and line in a source | "a locator is the page number and, where needed, the line" | references/project-standards.md:5134 | authority: owner 2026-11-06 (fifth) | live
  2. table of reference leads (clue store) | "the clue store already holds a lead's jurisdiction, origin and claimed tier (`PRAGMA table_info(source_locators)`)" | references/project-standards.md:5855 | authority: schema | live
- self-flagged: no
- confusion risk: medium | `source_locators` holds leads, not locators in the owner's sense.
- confidence: high

### TOKEN: persistence
- type: scope-drift
- senses:
  1. persist retrieved payload in repo (R10) | "persisted through `retrieval_log.fetch`" | references/project-standards.md:3886 | authority: R10 | superseded for large files
  2. track where it can be found | "tracking where they can be found for reference which is our version of persistence" | references/project-standards.md:5130 | authority: owner 2026-11-06 (fifth) | live
- self-flagged: yes — "This narrows the fourth entry of the same day" (5134)
- confusion risk: medium | CLAUDE.md §7 still says "R10's persistence requirement" with the older sense in view.
- confidence: high

### TOKEN: anchor
- type: homonym
- senses:
  1. anchoring band / to anchor a claim | "the anchoring band (T1 / Co-1 / T2 / Co-2) is the band the guidebook uses" | references/project-standards.md:3943 | authority: tier-system | live
  2. a source admitted for citation mining | "a batch that admits an anchor cannot mine it in the same pass" | references/project-standards.md:3755 | authority: citation-miner | live
  3. T4–T6 sources as anchors | "T4 to T6 anchors are not mined backward for root tracing" | references/project-standards.md:4755 | authority: OR-20 | live
  4. ICF anchor columns | "`icf_b_anchors` / `icf_d_anchors`" | references/project-standards.md:3441 | authority: schema | live
- self-flagged: no
- confusion risk: medium | "anchor" for a mined source vs a band-carrying source.
- confidence: medium

### TOKEN: root   (variants: root_id, root_ref_id, independent root, root_type)
- type: synonym-split / key-collision
- senses:
  1. root_id → external registry only | "`source_value_extractions.root_id` references `external_root_registry` and nothing else; an in-corpus root is named by `root_ref_id`" | references/project-standards.md:4439 | authority: RULINGS R24, migration 114 | live
  2. earlier: root_id could resolve to a ref_id | "a `root_id` must resolve either to a `root_ref_id` in `evidence_sources` or to a registered external-root stub" | references/project-standards.md:4450 | authority: evidence-architecture.md | superseded
- self-flagged: yes — SUPERSEDES pair (4450)
- confusion risk: medium | Independence counts `COALESCE(root_ref_id, root_id)` (3271).
- confidence: high

### TOKEN: convergent / divergent / convergence
- type: scope-drift
- senses:
  1. strict convergent | "convergent only when Tier 1 to 3 clinical evidence and Co-1 evidence agree on the parameter's value or range" | references/project-standards.md:6370 | authority: OD-43 delegated; evidence-methodology.md | live
  2. divergent extended to any two tiers | "The owner's OR-6 and OR-6c already call a disagreement between any two tiers `divergent`, which the ratified definition does not" | references/project-standards.md:6378 | authority: OR-6, OR-6c | live
  3. convergence-not-evidence (echo laundering) | "That is the laundering this project already names *convergence-not-evidence*" | references/project-standards.md:3268 | authority: doctrine | live
- self-flagged: yes — "That asymmetry predates this resolution and is the owner's to remove." (6378)
- confusion risk: medium | Two clinical sources can be divergent but never convergent.
- confidence: high

### TOKEN: pass
- type: homonym
- senses:
  1. adversarial pass (table row) | "the still-open `adversarial_passes` pass_id=1" | references/project-standards.md:4186 | authority: schema | live
  2. citation mining pass | "a pass that ran from one that was logged" | references/project-standards.md:3741 | authority: citation_mining | live
  3. specifications pass (stage step) | "the specifications pass to be doing--adjudicating" | references/project-standards.md:4679 | authority: OR-14 | live
  4. dedicated reading | "skimmed findings cue tools for a dedicated pass." | references/project-standards.md:4472 | authority: owner 2026-10-21 | live
  5. delegated pass (a decision session) | "Recorded by an Opus-class model in the same delegated pass" | references/project-standards.md:5726 | authority: none | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: notation vs unit
- type: synonym-split
- senses:
  1. notation of one quantity (ratio, %) composable | "This is a ruling about NOTATION of one quantity, not about UNITS" | references/project-standards.md:3681 | authority: owner 2026-09-17 | live
  2. exact linear units now composable too | "the engine composes across exact linear units (inches and feet with millimetres and metres)" | references/project-standards.md:4693 | authority: OR-10 | live
  3. `ratio` stored as a unit | "The stored rows whose unit is the bare word `ratio` are amended in place" | references/project-standards.md:6332 | authority: OD-41 | live
- self-flagged: yes (3681)
- confusion risk: medium | `ratio` sits in `claimed_unit` though ruled a notation.
- confidence: high

### TOKEN: INT vs ISO
- type: homonym (self-flagged)
- senses:
  1. ISO-published standard | "`ISO` means an ISO-published standard" | references/project-standards.md:3706 | authority: JurisdictionCode | live
  2. multi-jurisdiction work | "`INT` means a work spanning jurisdictions without being one" | references/project-standards.md:3707 | authority: owner 2026-09-18 | live
- self-flagged: yes — "Both meta-codes, different meanings" (3708)
- confusion risk: low
- confidence: high

### TOKEN: jurisdiction (column value `colloquial`)
- type: key-collision
- senses:
  1. jurisdiction code | "UK, never GB" | references/project-standards.md:3698 | authority: JurisdictionCode | live
  2. register label in jurisdiction column | "`colloquial` on TERM-027 'place handicapé' — which is not a jurisdiction at all but a register label" | references/project-standards.md:3720 | authority: none | live (owed decision)
- self-flagged: yes (3720)
- confusion risk: low
- confidence: high

### TOKEN: base
- type: scope-drift (seed)
- senses:
  1. base vocabulary minted, kept on clears | "`terms`, `term_aliases` and `slugs` are base vocabulary minted 2026-05-09" | references/project-standards.md:3362 | authority: owner 2026-09-13 | live
  2. self-grounding multilingual matrix, not evidence | "we are working on the base to create a comprehensive multilingual multijurisdictional matrix of terms/concepts" | references/project-standards.md:5180 | authority: owner 2026-11-06 (seventh) | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: register
- type: homonym
- senses:
  1. base concept register | "the base register is the list the research coverage is derived from" | references/project-standards.md:5090 | authority: owner 2026-11-06 | live
  2. decisions register (YAML / table) | "retire the `decisions` table / YAML register" | references/project-standards.md:4156 | authority: OQ-5 | live
  3. OD register of the remediation workplan | "the register `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md` §8" | references/project-standards.md:5728 | authority: convention | live
  4. retired-vocabulary register | "the retired-vocabulary register's `deferred:` section" | references/project-standards.md:3406 | authority: governance/retired-vocabulary.yaml | live
  5. gap register; refusal register | "a proper register of specific instances of refusals" | references/project-standards.md:6268 | authority: owner 2026-11-13 | proposed
  6. linguistic register (colloquial) | "a register label written into the jurisdiction column" | references/project-standards.md:3721 | authority: none | live
- self-flagged: no
- confusion risk: medium | "the register" without qualifier is ambiguous across six senses.
- confidence: high

### TOKEN: condition
- type: homonym
- senses:
  1. typed condition on a figure (figure_role='condition') | "that is a typed condition on the figure and the determination branches by it" | references/project-standards.md:5407 | authority: figure_role CHECK | live
  2. delegation condition (a)–(e) | "under the delegation's condition (d)" | references/project-standards.md:5403 | authority: owner delegation 2026-11-12 | live
  3. ledger CONDITION: field | "CONDITION: Any session assigning a band" | references/project-standards.md:3210 | authority: ledger form | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: lead
- type: synonym-split
- senses:
  1. out-of-scope evidence staged | "staged as a lead with the mined source it came from" | references/project-standards.md:5458 | authority: OD-05 | live
  2. source_locators rows = leads | "held as source_locators leads REF-00578 and REF-00325" | references/project-standards.md:4764 | authority: schema | live
  3. research_code_leads (no values) | "`research_code_leads` names which documents to fetch but deliberately holds no values" | references/project-standards.md:3637 | authority: 2026-08-12 ruling | live
  4. a lead not a finding | "A LEAD THIS OPENS, recorded as a lead and not as a finding." | references/project-standards.md:3624 | authority: none | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: topic / slug
- type: synonym-split
- senses:
  1. slug guides search only | "Slugs guide our searches, but they do not guide what we derive" | references/project-standards.md:4385 | authority: owner 2026-10-09 | live
  2. topic used for slug | "deaf and hard-of-hearing people belong on the room-acoustic-performance topic" | references/project-standards.md:4764 | authority: D-0165 | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: P1 / P1+P2+P3
- type: key-collision
- senses:
  1. jurisdiction ranking | "The jurisdictions shown are the major identified countries, P1+P2+P3 of the jurisdiction ranking" | references/project-standards.md:4859 | authority: owner 2026-10-30 | live
  2. (outside slice) "Migration 071 (the P1.0 migration)" in CLAUDE.md §6 | — | CLAUDE.md | live
- self-flagged: no
- confusion risk: low
- confidence: low | second sense outside slice

### TOKEN: skim / skimmed / preliminary
- type: scope-drift
- senses:
  1. assumed = extraction_method 'skim' | "[ASSUMPTION: 'skimmed' means a figure whose `extraction_method` is `skim`" | references/project-standards.md:4405 | authority: assumption 2026-10-09 | superseded by ruling
  2. ruled | "'skimmed' means `extraction_method = 'skim'`" | references/project-standards.md:4759 | authority: OR-24 | live
  3. preliminary full-read may set value | "a figure read in full but still `preliminary` may set a published value, flagged" | references/project-standards.md:4695 | authority: OR-11b | live
- self-flagged: yes
- confusion risk: low
- confidence: high

### TOKEN: best practice
- type: scope-drift
- senses:
  1. most accommodating value, not most common | "best practice =/= most common or agreed upon" | references/project-standards.md:4821 | authority: owner 2026-10-30 | live
  2. code-only may be best practice at weaker tier | "if code documents are the only things that inform a specification, then they can be best practice...it's just going to be a weaker evidence tier" | references/project-standards.md:4997 | authority: owner 2026-11-06 | live
  3. output, not an input label | "an output of the determination and not a label on an input" | references/project-standards.md:6261 | authority: Q1 2026-11-13 | live
- self-flagged: yes — "we have been through this a million times" (4821)
- confusion risk: medium | `best_practice_synthesis` (table) vs "best practice" (determination output) vs the view `v_best_practice`.
- confidence: high

### TOKEN: universal / mode   (variants: Universal Mode, Person Mode, design modes)
- type: synonym-split
- senses:
  1. design_scale values | "different design modes of universal vs population vs person specific?" | references/project-standards.md:6256 | authority: design_scale CHECK | live
  2. Person Mode co-design flag | "keeps the Kawa rule's flag for Person Mode co-design" | references/project-standards.md:5769 | authority: Kawa rule | live
  3. umbrella adjective = inclusion of disabled people | "'universal' and 'inclusive' have a general-population sense outside this project" | references/project-standards.md:5168 | authority: CLAUDE.md §9 | live
- self-flagged: yes (5168)
- confusion risk: medium | "universal" = design_scale value vs synonym for "accessible".
- confidence: medium

### TOKEN: layer
- type: homonym (seed)
- senses:
  1. demand layer | "It does not retire the demand layer" | references/project-standards.md:3440 | authority: none | live
  2. parameter layer | "the promotion of those terms into the parameter layer" | references/project-standards.md:3363 | authority: none | live
  3. Layer 0–4 model | "'layer conformance' is checked against CLAUDE.md's own Layer 0-4 model" | references/project-standards.md:4137 | authority: owner 2026-09-09 | live
  4. owner's "layer 2 protocol" | "it could be like a layer 2 protocol or something" | references/project-standards.md:6267 | authority: owner 2026-11-13 (read as Layer 2 per assumption 6271) | live
  5. item layer | "The item layer the deferral spoke of, A-18 and its population links, no longer exists" | references/project-standards.md:4764 | authority: drop_item_layer_cluster | retired
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: basis
- type: homonym
- senses:
  1. extraction_lens_links.basis enum (carried, named_in_text, heading…) | "every value into `extraction_lens_links` as a `carried` link" | references/project-standards.md:6228 | authority: CHECK | live
  2. candidate-name source | "use the 93 items with stripped values as a basis" | references/project-standards.md:5019 | authority: owner 2026-11-06 | live
- self-flagged: no
- confusion risk: low
- confidence: medium

---

## Examined, one stable meaning
determination, value (value_min/value_max), source, extraction, slug (as search guide), stratum (regulatory stratum), echo, scan contract, full-scope scan, figure, finding, derived, RULE_VERSION / rule_version, render table, template, input hash, warrant, judge, link table, extraction_lens_links, design_scale, harm ordering, quantity kind, equivalence/commonality/similarity/adjacency, OR-n, OW-n, OT-n, OI-n, PQ-n, O1–O8, STATUS/CHECK lines, delegated resolution, attestation, retrieval-log manifest, EXHAUSTED, results_admitted, origin (planned/incidental), backfill, mined, confirms edge, absent finding, regulatory_stratum_only, code_floor_only, academically sound, valid academic route, gentlest value, rest landing, barrier-free path of travel, accessible route, circulation route, ramp (TERM-089), ramp gradient (TERM-001), device_class, parent_code, lang_jur_map, UN, UG, JurisdictionCode, translation (marked, beside original), claimed_value (numeral after translation), Fable, Opus floor.

## Undefined in slice
R17 (register not named), H1, C-17, C10, K01/K02, S-1, DG-NON (category named, not defined), WR-3, LED-127, LED-154, "Definition of Done", "wave", "fold", "Person Mode", "Universal Mode", "academically sound" (test partly named in OR-5b, edges open), "dead end", "hard-coded behaviour" (examples only), "flexible", "grain", "clause inventory", "retained text".

## Not read
None. Every line 3178–6406 was read. Lines 6407–6409 (the header of the OD-49 entry) belong to the next slice and were not reported on.
