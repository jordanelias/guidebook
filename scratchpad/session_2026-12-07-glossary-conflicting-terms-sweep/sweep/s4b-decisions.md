# s4b-decisions — terminology sweep of `decisions/` (89 files)

Reader: subagent, read-only. Read in date order (`ls decisions | sort`). All paths below are relative to `decisions/`.
Status words are each record's own Status line. "Superseded 2026-11-19" means the appended callouts that cite the ledger entry "Unification 2026-11-14 — best, most common, minimum; showing and grading" (`references/project-standards.md`).

---

### TOKEN: tier   (variants: Tier N, T1–T6, Tier-1, Tier A/B/C, capability tier)
- type: homonym
- senses:
  1. evidence ladder, NEW (sr_meta at T2) | "sr_meta sits at Tier 2" | DR-2026-05-29-evidence-hierarchy-reconciliation.md:17 | authority: DR-2026-05-29 (ACCEPTED; ratified A1, RATIFICATION-RECORD-2026-07-13.md:7) | live (tier now computed: DR-2026-08-19…md:1063, OD-70)
  2. evidence ladder, OLD (T2 = NGO, T3 = SR) | "Tier 2 (NGO/DPO guideline)" / "Tier 3 (SR/meta-analysis)" | DR-2026-05-24-best-practice-supersession-protocol.md:50,52 | authority: DR-2026-05-24 (ACCEPTED) | superseded by DR-2026-05-29, still printed
  3. OLD T2 restated after the reconciliation | "Tier 2 here is **disability-led NGO/advocacy publication**" | DR-2026-08-01-research-contract-single-source.md:59 | authority: DR-2026-08-01 (ACCEPTED) | retired-live (contradicts sense 1; the DR claims not to touch the ladder)
  4. design mode ("Tier 1/Tier 2" = Universal/Population) | "\"Tier 1/Tier 2\" as design modes: ~22 live files" | DR-2026-07-12-evidence-architecture-unification-impact-appendix.md:29 | authority: Item V, DR-2026-07-12-evidence-architecture-unification.md:78 | retired (Item V reserves "Tier N" for evidence)
  5. design mode, still live after Item V | "\"OT assessment at Tier 2 resolves position within range\"" | DR-2026-07-14-person-mode-governance-reconciliation.md:22 | authority: DR-2026-07-14 (APPLIED) | retired (quoted as text to rewrite)
  6. armature validation tier | "Tier A validation only**, with Tier B (clinical specialist) and Tier C (PWLE/DPO" | DR-2026-07-12-website-architecture-lock.md:29 | authority: DR-2026-07-12-website (ACCEPTED) | live in armature_v4 only (deferred to v2)
  7. cull-priority tier | "The Tier-1 retirement batch" | DR-2026-08-14-tier-1-retirement-batch.md:1 | authority: workplan/2026-08-14-remediation-workplan.md §6 | live (record title)
  8. model capability tier | "an Opus-class-or-above model (the project's top capability tier)" | PI-update-needed.md:144 | authority: DR-2026-06-10-synthesis-model-floor | live
- self-flagged: yes — "vocabulary collision in which 'Tier 1/Tier 2' name design modes … and evidence tiers everywhere else" (DR-2026-07-12-evidence-architecture-unification.md:14); "Two tier ladders are live in prose" (…impact-appendix.md:9)
- confusion risk: high | A reader who meets OLD T2 (NGO) in DR-2026-08-01 files an advocacy publication at the synthesis tier and mis-marks it ● or mis-orders the R1 pass.
- confidence: high | Every sense quoted from the record; senses 2 and 3 post-date or ignore the 2026-05-29 reconciliation.

### TOKEN: T-codes   (variants: T0, T1–T9, T1–T5, T-02, T-117, T1–T7, T3-clinical/T3-grey)
- type: key-collision
- senses:
  1. evidence tier | "**T3-grey, T6** (code-floor), expert-consensus / thin base" | DR-2026-07-20-weighted-strength-anchor-model.md:28 | authority: DR-2026-07-20 weighted-strength (OPERATIVE; bands superseded in part 2026-11-14) | live
  2. held tension | "**nine held tensions** (T1–T8" | DR-2026-07-21-held-tensions-register.md:41 | authority: DR-2026-07-21 held tensions (ACCEPTED) | live
  3. workplan throughline | "throughlines T1–T5 retained as diagnosis" | DR-2026-08-19-research-restart-operative-instrument.md:35 | authority: workplan/2026-08-17 (SUPERSEDED) | superseded
  4. source tag "T0" | "SOURCE: T0 — data/guidebook.db + scripts/migrations/021_value_claim_population_junctions.sql" | DR-2026-05-28-c-population-junctions-governance-close.md:34 | authority: none | live in record
  5. payload label | "batch 19 fetched T1–T7 between 03:05:59 and 03:07:11" | DR-2026-09-26-recurring-defect-shapes-remediation.md:332 | authority: none (session label) | live in record
  6. task / throughline ids (T-117, T-02) | weighted-strength bands "SUPERSEDED IN PART by the 2026-11-14 circle table, OD-57/T-117/T-120" (summary of DR-2026-07-20 weighted-strength header) | DR-2026-07-20-weighted-strength-anchor-model.md (header) | authority: ledger | live
- self-flagged: no
- confusion risk: high | "T3" in a held-tensions or throughline context read as a tier (or the reverse) changes a marker or a weighting.
- confidence: medium | Senses 1–5 quoted; sense 6 recorded from my first-pass reading of the header, not re-quoted.

### TOKEN: axis   (variants: axes, AX-*, axis_code, Axis-2, armature axis)
- type: homonym
- senses:
  1. orthogonal dimension (plain English) | "the verification_status axis is orthogonal to the metadata_quality axis" | DR-2026-05-18-statutory-metadata-completeness.md:62 | authority: none | live (allowed use per R8)
  2. evidence stream for convergence | "`convergence_assessment.status = 'convergent'` with ≥2 evidence axes" | DR-2026-07-12-tier3-stated-threshold.md:23 | authority: DR-2026-07-12 tier3 (ACCEPTED) | live
  3. 17 ICF-anchored interaction axes (`axes`, Layer 1) | "**17 person-environment interaction axes** (Layer 1), ICF-anchored" | DR-2026-07-21-two-layer-functional-taxonomy.md:47 | authority: DR-2026-07-21 two-layer (ACCEPTED) | retired as identifier (R8, DR-2026-08-24; renamed base_taxonomy_icf, DR-2026-08-27-four-taxonomies…md:17)
  4. 18-axis armature | "an 18-functional-axis + `PopulationCategory` query data model" | DR-2026-07-12-website-architecture-lock.md:15 | authority: armature_v4 | deferred to v2
  5. population-code set | "replace with the Access-Taxonomy Axis-2 set" | DR-2026-07-23-population-schema-replace.md:1 | authority: DR-2026-07-23 (ADOPTED) | live as populations / identity lens
  6. coverage dimension | "the columns are exactly the five coverage axes the mission commits to making auditable" | DR-2026-07-24-search-executions-substrate.md:183 | authority: D-0151 | live
  7. method/initiation axis (plain English) | "`origin` is the **initiation** axis … `mining_direction` stays the **method** axis" | DR-2026-09-26-recurring-defect-shapes-remediation.md:634 | authority: DR-2026-09-26 (RATIFIED) | live
- self-flagged: yes — "\"Axis\" is ordinary English … it may not be appropriated as the identifier of one specific vocabulary layer" (DR-2026-08-24-scaffolding-is-phase-specific.md:99-101)
- confusion risk: high | Framing searches on a bare axis code hid a second mechanism (four of five searches on AX-AUD, DR-2026-08-24…md:113).
- confidence: high | Owner ruling and seven distinct senses quoted.

### TOKEN: layer   (variants: Layer 0–4, Layer 1/2, schema layer, render layer)
- type: homonym
- senses:
  1. taxonomy layer (axes vs profiles) | "| **Functional dimensions (Layer 1)** | `axes` |" | DR-2026-07-22-population-representation-reconciliation.md:73 | authority: DR-2026-07-21 two-layer (ACCEPTED; DR-2026-07-22 SUPERSEDED by 07-23) | superseded (`axes` retired by R8)
  2. owner's five project layers | "The rows are Layer 3, and the transcripts are Layer 4." | DR-2026-09-26-recurring-defect-shapes-remediation.md:281 | authority: owner ruling 2026-09-09 | live
  3. table in a verification chain | "| Layer | What it records | Status at mining |" | DR-2026-05-28-b-source-value-extractions-schema.md:58 | authority: DR-2026-05-28-b (ACCEPTED) | live in record
  4. gate layer | "| Layer | Pre-DR-2026-05-18 | Post-DR-2026-05-18 | Notes |" | DR-2026-05-19-channel-2-manual-verification.md:18 | authority: DR-2026-05-19 | live in record
  5. base as first layer (stage) | "it's the first layer of information." | DR-2026-08-27-seven-stage-spine-base-is-first.md:25 | authority: D-0167 | live
  6. enforcement layer (Python vs DB) | "Two layers policed these fields and disagreed." | DR-2026-08-14-status-vocabulary-ratification.md:76 | authority: D-0161 | live in record
- self-flagged: no
- confusion risk: high | "Layer 1" means the 17-axis register in July records and code architecture after 2026-09-09; a reader assigns work to the wrong layer.
- confidence: high | Distinct quoted senses; the 2026-09-09 model post-dates every sense-1 record.

### TOKEN: level   (variants: Level 2/3/4/5, level-4 blocking)
- type: key-collision
- senses:
  1. 05-09 ladder: L3 = pre-commit | "Level 3: pre-commit hook blocks commits closing gaps without all 4 fields" | DR-2026-05-09-adversarial-research-protocol.md:63 | authority: DR-2026-05-09 (ADOPTED) | superseded in practice
  2. architecture v2.3 ladder: L4 = blocking CI | "a level-4 blocking enforcement (per architecture v2.3 `<enforcement_spectrum>`)" | DR-2026-05-15-migration-history-drift-repair.md:43 | authority: architecture v2.3 | live in record
  3. same record: pre-commit = level 5 | "Pre-commit hooks (level 5)" | DR-2026-05-15-migration-history-drift-repair.md:117 | authority: architecture v2.3 | conflicts with sense 1
  4. L3 = non-blocking CI | "All checks ship non-blocking (level 3)" | DR-2026-07-25-research-contract-mechanical-enforcement.md:53 | authority: DR-2026-07-25 (ADOPTED) | live in record
  5. Level-2 = stage-gate index | "the canonical Level-2 stage-gate index" | RATIFICATION-RECORD-2026-07-21.md:126 | authority: DR-2026-07-13 pipeline contract | superseded (registry `level:` is now advisory/blocking)
- self-flagged: no
- confusion risk: medium | "Level 3" means blocking pre-commit in one record and non-blocking CI in another, so a reader misjudges whether a rule is enforced.
- confidence: high | All quoted; the live registry uses `level: advisory|blocking`, a third scheme.

### TOKEN: stage   (variants: Stage B/C, Stage 4.3, stage N, evidence collection, five/six/seven stages)
- type: scope-drift
- senses:
  1. five-stage pipeline with "collection" | "Five stages (`research → collection → judgment → synthesis → render`)" | DR-2026-07-13-pipeline-contract.md:24 | authority: DR-2026-07-13 pipeline contract (ACCEPTED doctrine) | superseded by D-0167
  2. specification is a table, not a stage | "`specifications` is **not** a stage but a table that `judgment` writes" | DR-2026-08-24-scaffolding-is-phase-specific.md:235 | authority: owner RULE 2026-08-25 | superseded by D-0167 (specification is stage 6)
  3. seven-stage spine | "Supersedes the five-stage list (2026-08-25) and the six-stage list (2026-08-27 am)." | DR-2026-08-27-seven-stage-spine-base-is-first.md:18-19 | authority: D-0167 | live
  4. deployed adherence-log step | "`[ADHERENCE-LOG — stage N: <name>]` list lives only in the *deployed* claude.ai user-preferences" | DR-2026-07-13-pipeline-contract.md:14 | authority: none (deployed config) | retired
  5. rollout step | "Stage B: write `skills/progressive-measurement_SKILL.md`" | DR-2026-05-10-progressive-measurement-protocol.md:91 | authority: DR-2026-05-10 | live in record
  6. workplan phase | "Stage 4.3 runs under Fable 5" | PI-update-needed.md:146 | authority: Stage 4.3 plan | live in record
- self-flagged: yes — "THE STAGE LIST IN THIS SECTION WAS SUPERSEDED BY THE OWNER ON 2026-08-25" (DR-2026-08-24…md:229); "a table is never a stage" (DR-2026-08-27-seven-stage…md:42)
- confusion risk: high | Assigning a table to a stage under the five-stage list puts judgment data in "collection" and breaks rule 5's stage-specific test.
- confidence: high | Three successive stage lists quoted with their supersessions.

### TOKEN: collection   (variants: evidence collection, collection stage)
- type: retired-live
- senses:
  1. stage name | "Five stages (`research → collection → judgment → synthesis → render`)" | DR-2026-07-13-pipeline-contract.md:24 | authority: DR-2026-07-13 | superseded by D-0167 ("evidence")
  2. stage name used after the seven-stage ruling | "Relevance is an adjudication made at evidence collection, against a topic" | DR-2026-08-27-relevance-is-adjudicated-at-collection.md:1 | authority: D-0174 | live (record title, same date as D-0167)
- self-flagged: no
- confusion risk: medium | A reader looks for a "collection" stage that the spine no longer has.
- confidence: high | Both quoted.

### TOKEN: floor   (variants: code floor, regulatory floor, capability floor, mechanical floor, R7 floor, minimum)
- type: scope-drift
- senses:
  1. regulatory floor = code convergence | "\"regulatory floor\" (jurisdiction-specific code convergence, e.g. 1800mm)" | DR-2026-07-12-evidence-cell-state-schema-reconciliation.md:22 | authority: DR-2026-07-12 cell-state (ACCEPTED) | superseded 2026-11-19 (same file :23: "agreement among jurisdictions' codes is most common practice (the mode), not the floor")
  2. convergence of floors | "codes agreeing on a value is convergence of floors" | DR-2026-07-20-weighted-strength-anchor-model.md:33 | authority: DR-2026-07-20 weighted-strength | superseded 2026-11-19 (:37)
  3. most-accommodating floor selection | "**Direction-aware most-accommodating floor selection.**" | DR-2026-07-21-evidence-architecture-option-a-execution.md:33 | authority: DR-2026-07-21 option A (OPERATIVE; AMENDED 2026-11-19) | superseded (minimum = least accommodating code value)
  4. model capability floor | "Rule #2 is a capability floor, expressed as \"Opus-class or above.\"" | DR-2026-06-10-synthesis-model-floor.md:18 | authority: DR-2026-06-10 (RATIFIED) | live
  5. numeric gate floor (R7) | "R7 floor: ≥1 candidate per 25 screened." | DR-2026-08-19-research-restart-operative-instrument.md:865 | authority: DR-2026-08-19 | retired 2026-10-02 (:880-892)
  6. lower bound of a count | "42 is a floor: looser condition-words reach 49" | DR-2026-08-19-research-restart-operative-instrument.md:130 | authority: none | ordinary English
- self-flagged: yes — the 2026-11-19 callouts at DR-2026-07-12-evidence-cell-state…md:23 and DR-2026-07-20-weighted-strength…md:37
- confusion risk: high | Reading "floor" as the code consensus rather than the least accommodating code value renders the mode as the minimum.
- confidence: high | All senses quoted with their supersession markers.

### TOKEN: best practice   (variants: best, most common practice, minimum, v_best_practice)
- type: scope-drift
- senses:
  1. selected by the evidence hierarchy | "best practice for the guidebook is determined by the evidence hierarchy, not by code consensus" | DR-2026-05-24-best-practice-supersession-protocol.md:12 | authority: DR-2026-05-24 (ACCEPTED) | superseded 2026-11-19 (:14)
  2. most accommodating value; tier sets marker | "best practice is the most accommodating value the research has identified for a cell and its context" | DR-2026-05-24-best-practice-supersession-protocol.md:14 | authority: Unification 2026-11-14 ledger entry | live
  3. code-only cell excluded from best practice | "excludes it from `v_best_practice`" | RATIFICATION-PACKAGE-2026-07-12.md:8 | authority: A5 G1 | superseded 2026-11-19 (:10)
  4. roots-count engine of best vs consensus | "The adjudication engine for best-practice-vs-consensus, made computable" | RATIFICATION-PACKAGE-2026-07-12.md:47 | authority: A6 H1 | superseded 2026-11-19 (:51)
- self-flagged: yes — "SUPERSEDED IN PART — appended 2026-11-19, not edited." (DR-2026-07-21-product-posture…md:70 and the lines above)
- confusion risk: high | A session citing a pre-November DR selects best practice by tier, not by accommodation.
- confidence: high | Old and new senses quoted side by side in the same files.

### TOKEN: mode   (variants: Universal/Population/Person Mode, Mode P/S, MODE-S-ONLY, Mode 1/2/3, BATCH/INLINE, the mode)
- type: homonym
- senses:
  1. design scale | "Universal Mode / Population Mode / Person Mode become the sole canonical design-scale names" | DR-2026-07-12-evidence-architecture-unification.md:78 | authority: Item V (ratified 2026-07-13) | live
  2. retired Mode-S spelling | "**`MODE-S-ONLY` carried information that `UNRESOLVED` alone does not.**" | DR-2026-08-14-status-vocabulary-ratification.md:121 | authority: D-0161 | retired (field `mode_s_trigger` still live, :168)
  3. integrity mode | "**P1 — Mode 1, preventative prior structuring (authoring-time constraints).**" | DR-2026-07-13-integrity-protocol-three-modes.md:12 | authority: DR-2026-07-13 integrity (ACCEPTED) | live
  4. skill run mode | "**BATCH (primary).** Sweep over `gaps WHERE status LIKE 'OPEN%'" | DR-2026-05-26-gap-driven-mining-protocol.md:47 | authority: DR-2026-05-26 | live
  5. statistical mode | "agreement among jurisdictions' codes is most common practice (the mode)" | DR-2026-07-12-evidence-cell-state-schema-reconciliation.md:23 | authority: Unification 2026-11-14 | live
- self-flagged: yes — "\"Mode P/S\" deprecated" (RATIFICATION-PACKAGE-2026-07-12.md:42)
- confusion risk: medium | "Mode 2" (live claims docket) and Population Mode, or "the mode" (most common practice) and a design mode, are read as one another.
- confidence: high | Each quoted.

### TOKEN: Person Mode / Population-Mode range
- type: retired-live
- senses:
  1. rejected framing | "\"OT assessment resolves position **within the Population-Mode range**.\"" | DR-2026-07-13-person-mode-functional-capacity-not-population-range.md:23 | authority: owner ladder, DR-2026-07-13 person-mode (APPLIED; completeness superseded by DR-2026-07-14) | retired
  2. same framing restated a week later | "it is OT co-design resolving a value within the Population-M[ode range]" | DR-2026-07-20-intra-category-cross-test.md:87 | authority: DR-2026-07-20 ICCT (ACCEPTED) | retired-live
- self-flagged: yes (sense 1 is quoted as the rejected text)
- confusion risk: medium | Person Mode gets bounded by the population range the owner rejected.
- confidence: high | Both quoted.

### TOKEN: E-##   (variants: E-01…E-20, ENT-##, E-08, E2/E3, E9–E11, Phase E)
- type: key-collision
- senses:
  1. entity code | "the E-02→E-03→E-01→E-08 spine" | DR-2026-07-13-pipeline-contract.md:8 | authority: conceptual-model §2.1 | retired (renamed ENT-##, DR-2026-07-21-entity-code-namespace-rename)
  2. item code (prior-version content) | "`E-08 Corridor Clear Width (≥1200 mm Minimum on All Primary Routes)`" | DR-2026-08-19-research-restart-operative-instrument.md:127 | authority: `items` (dropped) | retired
  3. B1 epistemic requirement | "the B1 epistemic-requirement `E-##` namespace was left intact" | DR-2026-07-21-evidence-architecture-option-a-execution.md:94-95 | authority: none named | live
  4. ratification execution-register item | "correctness-against-deployed-reality remains owner-verifiable (register E9)" | RATIFICATION-RECORD-2026-07-21.md:132 | authority: workplan/ratification-execution-register-2026-07-21.md | live in record
- self-flagged: yes — "The repo used `E-##` in **two unrelated numbering systems**" and "`E-08` names both the Item entity and the corridor parameter" (DR-2026-07-21-entity-code-namespace-rename.md:12,26)
- confusion risk: high | "E-08" read as an entity, an item or an epistemic requirement leads to filing into a deleted container.
- confidence: high | Rename DR names the collision; a third and fourth namespace survive it.

### TOKEN: R-codes   (variants: R1–R17, R1–R8 rulings, R6/R7/R8 forks, R9, R-01/R-12)
- type: key-collision
- senses:
  1. research-contract rule | "It does not touch the R1–R15 research contract" | DR-2026-08-19-research-restart-operative-instrument.md:296 | authority: governance/research-contract.yaml (DR-2026-07-25) | live
  2. owner rulings of 2026-08-18 | "R1–R6 preserved; R1's strip *mechanism* overturned by §1" | DR-2026-08-19-research-restart-operative-instrument.md:38 | authority: owner, 2026-08-18 | partly superseded
  3. owner rulings of 2026-08-23 | "### R8 — \"axis\" is a descriptive word; it may not be a domain identifier" | DR-2026-08-24-scaffolding-is-phase-specific.md:89 | authority: owner, 2026-08-23 | live
  4. taxonomy fork | "**R8 — respiratory / oxygen:** **decomposed** into `AX-STA` + `AX-CHM`" | RATIFICATION-RECORD-2026-07-21.md:44 | authority: DR-2026-07-21 two-layer | live in record
  5. reconciliation-register item | "closing reconciliation-register item R9" | RATIFICATION-PACKAGE-2026-07-12.md:17 | authority: DR-2026-05-29 | closed
  6. findings-register item | "R-01, R-06/07/08 verified resolved; **R-12 and R-17b transferred forward**" | DR-2026-08-19-research-restart-operative-instrument.md:33 | authority: workplan/2026-08-11 register | historical
- self-flagged: no
- confusion risk: high | "R8" is the verbatim-query rule, the axis ruling and a respiratory fork; citing "R8" points to the wrong obligation.
- confidence: high | Six namespaces quoted.

### TOKEN: C-codes   (variants: C1–C4, C7/C9/C10, C1–C9, C4)
- type: key-collision
- senses:
  1. decision-capture check C9 | "C9 lives in `scripts/decision_capture.py`, not in `run_checks.py --selftest`" | DR-2026-09-11-adjudication-delegated-medical-lens-enforced.md:13-14 | authority: DR-2026-09-11 (RATIFIED ON CONTACT) | live
  2. run_checks selftest class | "**A selftest class, C10.** `run_checks.py --selftest` gains C10 … on the pattern of C7's" | DR-2026-09-26-recurring-defect-shapes-remediation.md:405 | authority: DR-2026-09-26 | live (CLAUDE.md names selftest C9 = no_floor_kinds)
  3. owner-only action | "**C1 — apply to the canonical DB** (after A2/A3/A5)" | RATIFICATION-PACKAGE-2026-07-12.md:99 | authority: ratification package | spent
  4. payload label | "C9, \"Co-1: Raghuram 2026 full text XML\"" | DR-2026-09-26-recurring-defect-shapes-remediation.md:328 | authority: none | live in record
  5. validate_db finding | "C4, **31 connections with zero targets**" | DR-2026-08-14-tier-1-retirement-batch.md:33 | authority: validate_db registry entry (retired) | live finding
- self-flagged: yes (sense 1 notes the confusion with the selftest)
- confusion risk: medium | "C9" names a register-file check and a registry selftest; a reader verifies the wrong one.
- confidence: high | All quoted.

### TOKEN: F-codes   (variants: F1–F9, F-5…F-8, F1–F11, F-07)
- type: key-collision
- senses:
  1. 08-19 critique defects | "F1–F9 are the defect list" | DR-2026-08-19-research-restart-operative-instrument.md:41 | authority: workplan/2026-08-19 critique | absorbed
  2. 08-22 plan findings | "it is F-5 in the 2026-08-22 agonist-antagonist plan" | DR-2026-08-31-item-population-links-are-substrate-provisionally.md:29 | authority: workplan/2026-08-22 | live in record
  3. 09-26 review findings | "The review's findings are F1–F11." | DR-2026-09-26-recurring-defect-shapes-remediation.md:82 | authority: DR-2026-09-26 | live
- self-flagged: no
- confusion risk: low | Each is scoped by its document, but "F5" exists in two (transactions in 08-19, a review finding in 09-26).
- confidence: high | Quoted.

### TOKEN: OD- / OQ- codes   (variants: OD-1…OD-12, OD-A…OD-G, OD-57, OD-70, OQ-1…OQ-8)
- type: key-collision
- senses:
  1. 08-19 owner-decision batch | "| **OD-1** | Ratify this DR as amended" | DR-2026-08-19-research-restart-operative-instrument.md:584 | authority: DR-2026-08-19 §9 | mostly spent
  2. 08-22 plan decisions | "**The owner decision batch OD-A … OD-G**" | DR-2026-08-19-research-restart-operative-instrument.md:323 | authority: D-0175…D-0181 | decided 2026-08-31
  3. ledger open decisions | "The owner answered OD-70 on 2026-11-17" | DR-2026-08-19-research-restart-operative-instrument.md:1063 | authority: references/project-standards.md | live
- self-flagged: no
- confusion risk: medium | "OD-5" (identifier stash, 08-19 §9) and the ledger's numbered ODs share a prefix and range.
- confidence: medium | Ledger OD numbering seen only through citations here.

### TOKEN: I-codes   (variants: I1–I5, I1–I4, I2 inference, I-08, I-45)
- type: key-collision
- senses:
  1. register-map invariants | "the claim-strength register map + invariants I1–I5" | RATIFICATION-PACKAGE-2026-07-12.md:43 | authority: A5 Item R | live
  2. verification invariants I1–I4 | (I1–I4 block) | DR-2026-08-04-*.md:202-213 | authority: DR-2026-08-04 (ADOPTED) | live
  3. agent inferences | "**My inference I2 was WRONG and is struck.**" | DR-2026-08-24-scaffolding-is-phase-specific.md:214 | authority: none | struck
  4. workplan items | "G6/I-45 — the Universal/Population doctrine tension" | DR-2026-08-19-research-restart-operative-instrument.md:594 | authority: workplan | deferred
- self-flagged: no
- confusion risk: low | "I3" names two different invariants.
- confidence: medium | Sense 2 recorded from first pass; quote not re-taken.

### TOKEN: lens   (variants: four lenses, three lenses, L1–L8, adversarial_findings.lens, L01/L02)
- type: homonym
- senses:
  1. taxonomy lens (identity/ICF/needs/medical) | "base_taxonomy_medical (new), base_taxonomy_identity (populations), base_taxonomy_icf (axes), base_taxonomy_needs (access_needs)" | DR-2026-08-27-four-taxonomies-are-browsing-lenses.md:17-18 | authority: D-0170 | live as three (medical deleted 2026-11-16 per CLAUDE.md, outside slice)
  2. lens as link-table column | "The lens is a COLUMN, not a traversal" | DR-2026-09-01-the-lens-is-a-column-not-a-traversal.md:1 | authority: D-0184 (ADOPTED, REVIEW PENDING) | live
  3. adversarial lens | "**Eight lenses**, each naming its claim and its evidence obligation: **L1 Existence**" | DR-2026-08-19-research-restart-operative-instrument.md:538 | authority: DR-2026-08-19 §7 | live
  4. same, as a schema column | "lens            TEXT NOT NULL CHECK (lens IN (" | DR-2026-09-26-recurring-defect-shapes-remediation.md:160 | authority: DR-2026-09-26 (RATIFIED) | live
  5. test ids L01/L02/L04 | "including L01, which caught this session's own dual-store divergence" | DR-2026-08-14-status-vocabulary-ratification.md:206 | authority: test_db_integrity | live
- self-flagged: no
- confusion risk: high | A column named `lens` holding L1–L8 sits in the same schema as the three lens columns; a query or render over "lens" picks the wrong one.
- confidence: high | Both schema senses quoted.

### TOKEN: item   (variants: items, item_code, evidence item, judgment item, specification_items, Item V)
- type: homonym
- senses:
  1. design provision (deleted layer) | "items (93) holds design provisions ABOUT elements" | DR-2026-08-27-base-building-three-levels-items-is-not-one.md:25-26 | authority: D-0171 | retired (item layer deleted)
  2. "design-parameter categories" | "the design-parameter categories (`items`)" | DR-2026-08-06-clean-room-evidence-reset.md:25 | authority: DR-2026-08-06 (ADOPTED) | retired
  3. evidence item / judgment item | "The evidence item is the SOURCE; the judgment item is the extracted, tiered, categorised value." | DR-2026-08-27-evidence-is-the-source-judgment-is-the-extraction.md:1 | authority: D-0168 | live
  4. stage hand-off row | "the hand-off reads specification_items" | DR-2026-08-27-naming-grammar-underscore-icf-family-singular-stage-ids.md:30 | authority: D-0169 | live
  5. DR agenda item | "**Item V** — vocabulary normalization" | RATIFICATION-PACKAGE-2026-07-12.md:42 | authority: ratification package | live in record
- self-flagged: yes — "That is the class the owner retired `items` for." (DR-2026-08-27-base-sources-is-a-target-registry.md:41-42)
- confusion risk: high | "judgment item" read as an `items` row reintroduces the deleted container the owner removed to avoid predisposed filing.
- confidence: high | All quoted.

### TOKEN: cell   (variants: evidence cell, cell_id, evidence_cell_state, cell state)
- type: retired-live
- senses:
  1. (item_code, population_code) record | "**Keep schema A's cell identity** — `(item_code, population_code)`" | DR-2026-07-12-evidence-cell-state-schema-reconciliation.md:21 | authority: DR-2026-07-12 cell-state (ACCEPTED) | retired (renamed specification, D-0158)
  2. three-part cell | "**cell = (item_code × population × design_scale)**" | DR-2026-07-20-intra-category-cross-test.md:13 | authority: DR-2026-07-20 ICCT | retired
  3. coverage cell | "(slug, jurisdiction, language) cell is required" | DR-2026-07-24-lang-jur-map-roles.md:67 | authority: D-0152 | live
  4. used after the rename | "for a cell chosen **applicability-edge-first**" | DR-2026-08-19-research-restart-operative-instrument.md:330 | authority: DR-2026-08-19 | retired-live
- self-flagged: yes — "A reader meeting \"cell\" could not tell whether it meant a determination, a table row, or a grid position." (DR-2026-08-12-specification-rename-and-replay-order.md:21-22)
- confusion risk: high | A skill writing "cell records" queries a table that does not exist (DR-2026-08-12-specification-curator-rename.md:53-55).
- confidence: high | Rename and later use both quoted.

### TOKEN: specification   (variants: specifications, Specification layer, spec, determination)
- type: scope-drift
- senses:
  1. per-(item × population) record | "Rename the (item × population) determination to `specification`" | DR-2026-08-12-specification-rename-and-replay-order.md:1 | authority: D-0158 | superseded (re-keyed on parameter_id, migration 071 per CLAUDE.md)
  2. a table, not a stage | "`specifications` is **not** a stage but a table that `judgment` writes" | DR-2026-08-24-scaffolding-is-phase-specific.md:235 | authority: owner RULE 2026-08-25 | superseded
  3. pipeline stage 6 | "Base, Research, Evidence, Judgment, Synthesis, Specification, Render" | DR-2026-08-27-seven-stage-spine-base-is-first.md:1 | authority: D-0167 | live
  4. synonym of item in ICCT | "every specification adjudicated against its category-siblings" | RATIFICATION-RECORD-2026-07-21.md:134 | authority: DR-2026-07-20 ICCT | retired
- self-flagged: yes (sense 1's DR: "the Specification layer that `armature_v4_resolutions.md` already reserved by name", :11-12)
- confusion risk: high | Reading pre-August "specification" as today's parameter-keyed determination restores the item key.
- confidence: high | Quoted.

### TOKEN: SUPERSEDED   (variants: superseded, SUPERSEDED IN PART, SUPERSEDED-TWIN, superseded_by, SUPERSEDES)
- type: homonym
- senses:
  1. status value with named successor | "| `SUPERSEDED` | replaced, and a successor exists |" | DR-2026-08-15-superseded-status-retained.md:37 | authority: D-0163 | live
  2. briefly retired | "| `SUPERSEDED` | `CLOSED` | **Not named in the ruling.**" | DR-2026-08-14-status-vocabulary-ratification.md:94 | authority: D-0161 | superseded by D-0163
  3. partial-supersession callout | "**SUPERSEDED IN PART — appended 2026-11-19, not edited.**" | DR-2026-05-24-best-practice-supersession-protocol.md:14 | authority: ledger | live (prose convention)
  4. lead status | "CHECK (lead_status IN ('LEAD','SUPERSEDED-TWIN','CONSUMED','DEAD-LOCATOR'))" | DR-2026-08-19-research-restart-operative-instrument.md:479 | authority: DR-2026-08-19 §6 | live if built
  5. supersession_check outcome (newer source) | "| `superseded_by` | A higher-tier work, or a more recent same-tier work" | DR-2026-05-24-best-practice-supersession-protocol.md:33 | authority: DR-2026-05-24 | live
  6. verification state | verification states include SUPERSEDED (DR-2026-05-19); retired from status by DR-2026-08-04 | DR-2026-05-19-channel-2-manual-verification.md (state list) | authority: DR-2026-08-04 | retired
- self-flagged: yes — "each is load-bearing under a *different* live vocabulary nobody retired" (DR-2026-08-14-status-vocabulary-ratification.md:180-181)
- confusion risk: medium | A source "superseded" by newer evidence is confused with a decision superseded by a ruling.
- confidence: medium | Senses 1–5 quoted; sense 6 from first pass.

### TOKEN: status   (variants: DR Status line, decisions.status, conflicts.status, verification_status, register status)
- type: key-collision
- senses:
  1. decisions/conflicts vocabulary | "`ACTIVE` · `PROPOSED` · `DEFERRED` · `RESOLVED-EVIDENCE` · `RESOLVED-CONSENSUS` · `UNRESOLVED` ·" | DR-2026-08-15-superseded-status-retained.md:17 | authority: D-0163, migration 060 | live
  2. register status (older) | "the register holds decisions, status ∈ {ACTIVE, SUPERSEDED, RETIRED}" | DR-2026-07-24-lang-jur-map-roles.md:10-11 | authority: D-0152 | superseded by D-0161/D-0163
  3. DR Status-line words | "**Status:** **RATIFIED ON CONTACT**" vs "**Status:** OPERATIVE" vs "ADOPTED, REVIEW PENDING" | DR-2026-08-27-*.md:3; DR-2026-08-12-*.md:3; DR-2026-09-01-the-lens…md:3 | authority: none (no vocabulary) | live, uncontrolled
  4. verification_status | "`verification_status ∈ {VERIFIED, UNVERIFIED-1}`" | DR-2026-05-18-statutory-metadata-completeness.md:89 | authority: DR-2026-05-18 | live
- self-flagged: yes — "Which word was legal depended on whether the write went through Python or SQL." (DR-2026-08-14-status-vocabulary-ratification.md:83)
- confusion risk: medium | DR Status lines use ACCEPTED/ADOPTED/OPERATIVE/RATIFIED/APPLIED with no CHECK, so "is this record in force?" cannot be derived.
- confidence: high | Seed `status` (14 tables) confirmed; slice adds the uncontrolled DR Status-line set.

### TOKEN: PROVISIONAL   (variants: provisional, PROPOSED)
- type: key-collision
- senses:
  1. slug status | "`slugs.status` already permits `'PROVISIONAL'` by CHECK constraint" | DR-2026-08-19-research-restart-operative-instrument.md:185-186 | authority: DR-2026-08-19 §1.4 | live
  2. decision status, retired into PROPOSED | "| `PROVISIONAL` | `PROPOSED` | Owner ruling 2. 1 row — D-0139" | DR-2026-08-14-status-vocabulary-ratification.md:92 | authority: D-0161 ("PROPOSED = PROVISIONAL FOR ME", :53) | retired
  3. cell state | "T3-clinical-alone ⇒ `provisional`" | RATIFICATION-PACKAGE-2026-07-12.md:25 | authority: DR-2026-07-12 tier3 | live
- self-flagged: yes — "`WITHDRAWN`, `PROVISIONAL`, `SUPERSEDED` and `OPEN` are recorded in `deferred:`" (DR-2026-08-14…md:179-180)
- confusion risk: medium | The owner equates PROPOSED and PROVISIONAL for decisions while both survive with other meanings elsewhere.
- confidence: high | Quoted.

### TOKEN: VERIFIED   (variants: verification_status, VERIFIED-GLOSSARY, verified)
- type: scope-drift
- senses:
  1. existence only | "VERIFIED… means existence-verified only" | DR-2026-05-13-evidence-verification-methodology.md:12 | authority: DR-2026-05-13 (ADOPTED) | superseded
  2. source obtained and read | "the source document itself was obtained, and the metadata recorded here was read from it" | DR-2026-08-04-*.md:126 | authority: DR-2026-08-04 (ADOPTED) | live
  3. alias provenance | MODEL-GENERATED / VERIFIED-GLOSSARY / VERIFIED-NATIVE / VERIFIED-CROSS | DR-2026-07-25-controlled-vocabulary-grouping-and-provenance.md | authority: DR-2026-07-25 | live
- self-flagged: no
- confusion risk: medium | A May-era VERIFIED row is read as content-read when it was only existence-checked.
- confidence: medium | Senses 1 and 2 from first-pass reading with line numbers; sense 3 not re-quoted.

### TOKEN: DEFERRED   (variants: deferred, deferred_reason, DEFERRED-V2-AUTOMATED, deferred:)
- type: homonym
- senses:
  1. status: deliberately not addressed this pass | "| `DEFERRED` | deliberately not addressed this pass |" | DR-2026-08-14-status-vocabulary-ratification.md:40 | authority: D-0161 | live
  2. search not run | "A deliberate non-search: `--deferred-reason '…'`." | DR-2026-08-19-research-restart-operative-instrument.md:859 | authority: research contract R6 | live
  3. retired-vocabulary section | "are recorded in `deferred:` with their reason" | DR-2026-08-14-status-vocabulary-ratification.md:180 | authority: governance/retired-vocabulary.yaml | live
  4. verification state | DEFERRED-V2-AUTOMATED (state list) | DR-2026-05-19-channel-2-manual-verification.md | authority: DR-2026-05-19 | live in record
- self-flagged: no
- confusion risk: low | A deferred search (not run) and a deferred decision (counted pass-over) are different measurements.
- confidence: medium | Seed `deferred` exists; slice shows four homes.

### TOKEN: decision   (variants: Decision Record, DR, D-NNNN, decisions table, D-A/D-D, D-1)
- type: synonym-split
- senses:
  1. register row D-NNNN | "**Register row:** `D-0171` · category `D-SCHEMA`" | DR-2026-08-27-base-building-three-levels-items-is-not-one.md:8 | authority: data/decisions/decision_register.yaml | live (stopped at D-0188, DR-2026-09-26…md:524)
  2. DR file | "A Decision Record is read once and cited thereafter." | DR-2026-08-19-research-restart-operative-instrument.md:112 | authority: decision-protocol | live
  3. three homes per decision | "a decision costs three hand-maintained homes: the register row, this file, and the `decisions` table row" | DR-2026-09-11-adjudication-delegated-medical-lens-enforced.md:15-16 | authority: DR-2026-09-11 | live
  4. workplan directive "D-1" | "Supersedes in part: the D-1 directive" | DR-2026-08-24-scaffolding-is-phase-specific.md:29 | authority: workplan/2026-08-20 | superseded in part
- self-flagged: yes — "Decisions" vs "Decision Records" (DR-2026-07-12-decision-tracking…md:14-15); sense 3 above
- confusion risk: medium | "D-1" (directive) reads as decision D-0001; a ruling recorded only in the ledger looks absent from the register.
- confidence: high | Quoted.

### TOKEN: register   (variants: decision register, register map, held-tensions register, retired-vocabulary register, execution register)
- type: homonym
- senses:
  1. decision register | "`data/decisions/decision_register.yaml`" | DR-2026-08-27-*.md:9 | authority: decision-protocol §5 | live
  2. audience register (claim-strength rendering) | "the claim-strength register map + invariants I1–I5 as the testable form of \"role changes register, never data.\"" | RATIFICATION-PACKAGE-2026-07-12.md:43 | authority: A5 Item R | live
  3. retired-vocabulary register | "which is precisely the failure the retired-vocabulary register exists to prevent" | DR-2026-08-12-specification-curator-rename.md:55 | authority: governance/retired-vocabulary.yaml | live
  4. execution register | "staged (register E10), not run" | RATIFICATION-RECORD-2026-07-21.md:138 | authority: workplan | live in record
- self-flagged: no
- confusion risk: low | "register" as audience voice vs a store of rows.
- confidence: high | Quoted.

### TOKEN: independent   (variants: INDEPENDENT, independence, L3 Independence)
- type: homonym
- senses:
  1. independent evidentiary roots | "derivations must be recorded, independent-counted" | DR-2026-07-13-value-genealogy-and-derivation-handshake.md:15 | authority: DR-2026-07-13 genealogy (roots-count superseded in part 2026-11-19) | partly superseded
  2. ICCT verdict | "INDEPENDENT | Different physical variables" | DR-2026-07-20-intra-category-cross-test.md:54 | authority: DR-2026-07-20 ICCT | live
  3. independent adversarial pass (different model) | "Is a same-model antagonist an independent pass?" | DR-2026-09-26-recurring-defect-shapes-remediation.md:812 | authority: OQ-1 (open) | live
  4. adversarial lens | "**L3 Independence** (same dataset twice; circular values)" | DR-2026-08-19-research-restart-operative-instrument.md:540 | authority: DR-2026-08-19 §7 | live
- self-flagged: no
- confusion risk: medium | Two parameters marked INDEPENDENT (different variables) are read as independent corroboration.
- confidence: high | Quoted (sense 2 from verified first-pass line).

### TOKEN: anchor   (variants: anchor source, anchoring, anchor-type, icf_*_anchors, quote anchor)
- type: scope-drift
- senses:
  1. confirmed source to mine from | "the anchors that exist are" | DR-2026-05-26-gap-driven-mining-protocol.md:22 | authority: DR-2026-05-26 | live
  2. claim-anchoring strength | "**Every tier can anchor a best-practice claim; the claim's strength is weighted**" | DR-2026-07-20-weighted-strength-anchor-model.md:18 | authority: DR-2026-07-20 weighted-strength (OPERATIVE) | live (bands superseded in part)
  3. ICF anchor code | "`axes` carries `icf_b_anchors` and `icf_d_anchors`" | DR-2026-08-24-scaffolding-is-phase-specific.md:104 | authority: schema | live (renamed icf_*)
  4. quote anchor for a ledger pointer | "Every pointer is anchored on a quote that occurs once" | DR-2026-09-26-recurring-defect-shapes-remediation.md:51 | authority: DR-2026-09-26 | live
- self-flagged: no
- confusion risk: medium | "anchor source" (mining seed) read as "anchors the claim at ● strength".
- confidence: high | Quoted.

### TOKEN: convergence   (variants: convergent, convergence of floors, convergence-laundering)
- type: scope-drift
- senses:
  1. ≥2 evidence axes, path to `stated` | "convergence (≥2 axes) remains the path to `stated`" | RATIFICATION-PACKAGE-2026-07-12.md:25 | authority: DR-2026-07-12 tier3 | live
  2. code agreement as weak convergence | "codes agreeing on a value is convergence of floors" | DR-2026-07-20-weighted-strength-anchor-model.md:33 | authority: DR-2026-07-20 | superseded 2026-11-19 (= most common practice)
  3. laundering channel to close | "close the convergence-laundering channel" | RATIFICATION-PACKAGE-2026-07-12.md:34 | authority: A5 G1 | live
- self-flagged: yes (2026-11-19 callout at DR-2026-07-20-weighted-strength…md:37)
- confusion risk: high | Code agreement counted as evidential convergence promotes a regulatory value to `stated`.
- confidence: high | Quoted.

### TOKEN: gap   (variants: gaps, GAP-NNN, [GAP: …], G1–G8)
- type: homonym
- senses:
  1. gaps-table row | "Every gap closure that involves research must populate five fields" | DR-2026-05-09-adversarial-research-protocol.md:23 | authority: DR-2026-05-09 | live
  2. inline annotation | "[GAP: items.bpc_source_slug is NULL for A-02 and A-08" | DR-2026-05-10-progressive-measurement-protocol.md:94 | authority: none | historical
  3. doctrine gap / agenda code | "resolves the six gaps adversarial review found" | RATIFICATION-PACKAGE-2026-07-12.md:33 | authority: A5 G1–G8 | live in record
  4. writer gap | "A writer gap met mid-batch is filed as a GAP" | DR-2026-09-26-recurring-defect-shapes-remediation.md:727 | authority: DR-2026-09-26 RC6 | live
- self-flagged: no
- confusion risk: low | A G-code agenda item is not a gaps row.
- confidence: high | Quoted.

### TOKEN: population   (variants: populations, population_code, PopulationCode, Axis-2 set, identity lens)
- type: scope-drift
- senses:
  1. 22 flat codes vs 25-value enum | "`schemas/enums.PopulationCode` (25 values, compound style) ≠ live `populations` table (22 flat codes" | RATIFICATION-PACKAGE-2026-07-12.md:106 | authority: none (drift) | superseded
  2. Axis-2 replacement set | "replace with the Access-Taxonomy Axis-2 set" | DR-2026-07-23-population-schema-replace.md:1 | authority: DR-2026-07-23 (ADOPTED) | live
  3. identity lens only | "base_taxonomy_identity (populations)" | DR-2026-08-27-four-taxonomies-are-browsing-lenses.md:18 | authority: D-0170 | live
  4. population of study vs served | "No match row = silently claiming study and served populations are the same." | DR-2026-08-19-research-restart-operative-instrument.md:945-946 | authority: R13 | live
- self-flagged: no
- confusion risk: medium | "population" read as the whole lens frame reintroduces slug × population traversal (D-0184).
- confidence: high | Quoted.

### TOKEN: substrate
- type: homonym
- senses:
  1. retired "substrate is not a stage" | "Ends the \"substrate is not a stage\" convention, which was agent-coined on 2026-08-24" | DR-2026-08-27-seven-stage-spine-base-is-first.md:17-18 | authority: D-0167 | retired
  2. provisional data edge | "item_population_links are SUBSTRATE, provisionally" | DR-2026-08-31-item-population-links-are-substrate-provisionally.md:1 | authority: D-0175 | retired with item layer
  3. extraction table | "genealogy fields on the B6 extraction substrate" | RATIFICATION-PACKAGE-2026-07-12.md:47 | authority: A6 | live in record
- self-flagged: yes — "\"substrate\" was never owner vocabulary" (DR-2026-08-27-seven-stage…md:37)
- confusion risk: low | The word survives in later rulings after being struck as a stage concept.
- confidence: high | Quoted.

### TOKEN: sources   (variants: base_sources, evidence_sources)
- type: homonym
- senses:
  1. where to look (target registry) | "none of these are evidence, and none of these are research. they are all prompts for research" | DR-2026-08-27-base-sources-is-a-target-registry.md:24-25 | authority: D-0172 | live
  2. what was found | "base_sources is where to look, evidence_sources is what we found" | DR-2026-08-27-base-sources-is-a-target-registry.md:41 | authority: D-0172 | live
- self-flagged: yes — "Nomenclature hazard flagged at ratification: \"sources\" would then do two jobs" (DR-2026-08-27-base-sources…md:40)
- confusion risk: medium | A target body (a journal, a ministry) is admitted as evidence.
- confidence: high | Self-flagged.

### TOKEN: spine
- type: homonym
- senses:
  1. entity spine | "the E-02→E-03→E-01→E-08 spine" | DR-2026-07-13-pipeline-contract.md:8 | authority: conceptual-model §2.1 | retired codes (ENT-##)
  2. stage spine | "**P-1 — Stage spine.** Five stages" | DR-2026-07-13-pipeline-contract.md:24 | authority: now governance/pipeline-contract.yaml `stages:` | live (seven stages)
- self-flagged: no
- confusion risk: low | The same record maps one spine onto the other.
- confidence: high | Quoted.

### TOKEN: check   (variants: CHECK, CHECK 0/7/8, Check #3, check registry, supersession_check)
- type: homonym
- senses:
  1. SQL constraint | "`CHECK(status IN (…))` on both tables, migration 058" | DR-2026-08-14-status-vocabulary-ratification.md:174 | authority: schema | live
  2. numbered audit check | "CHECK 7 fires when the last doctrine-touching commit is `> RE_ATTESTATION_WINDOW`" | DR-2026-07-21-re-attestation-materiality-and-window.md:11 | authority: DR-2026-07-21 re-attestation | live
  3. adherence-audit check number | "Check #3 resolves both existing citations" | DR-2026-08-12-specification-curator-rename.md:45 | authority: adherence_log_audit.py | live
  4. registry check | "No new check in `governance/check-registry.yaml`." | DR-2026-08-19-research-restart-operative-instrument.md:265 | authority: check-registry | live
  5. supersession check table | "`supersession_check` table" | DR-2026-05-24-best-practice-supersession-protocol.md:102 | authority: migration 015 | live
- self-flagged: no
- confusion risk: low | "CHECK 7" (attestation audit) and a schema CHECK are both called "the check".
- confidence: high | Quoted.

### TOKEN: batch   (variants: research batch, BATCH mode, pilot batch, decision batch, Tier-1 retirement batch)
- type: homonym
- senses:
  1. research batch | "`session_2026-08-19-research-batch-01-room-acoustic-performance`" | DR-2026-08-19-research-restart-operative-instrument.md:319 | authority: DR-2026-08-19 | live
  2. skill sweep mode | "**BATCH (primary).**" | DR-2026-05-26-gap-driven-mining-protocol.md:47 | authority: DR-2026-05-26 | live
  3. verification pilot batch | "pilot batch 1 findings" | DR-2026-05-19-channel-2-manual-verification.md:225 | authority: DR-2026-05-19 | historical
  4. owner-decision batch | "The owner decision batch OD-A … OD-G" | DR-2026-08-19-research-restart-operative-instrument.md:323 | authority: DR-2026-08-19 | spent
  5. cull batch | "The Tier-1 retirement batch" | DR-2026-08-14-tier-1-retirement-batch.md:1 | authority: owner approval 2026-08-14 | spent
- self-flagged: no
- confusion risk: low | Context usually separates them; "batch" in a gate name could mean a research batch or a decision batch.
- confidence: high | Quoted.

### TOKEN: session   (variants: session stem, session_….md, CURRENT, harness sid)
- type: key-collision
- senses:
  1. bare DB stem | "(**bare stem** — the DB stores stems; only pointer files and `emit_data_migration --session` take `.md`)" | DR-2026-08-19-research-restart-operative-instrument.md:781-782 | authority: DR-2026-08-19 | live
  2. branch slug written as session | "Batches 11–15 wrote branch slugs such as `batch-15-t2-synthesis-threshold`" | DR-2026-09-26-recurring-defect-shapes-remediation.md:233 | authority: none | retired
- self-flagged: yes — "**This repo has produced that failure four times.**" (DR-2026-08-19…md:1036)
- confusion risk: high | A wrong session form scopes a gate to zero rows and it passes green.
- confidence: high | Quoted.

### TOKEN: claim_type
- type: key-collision
- senses:
  1. spec_value_probes | "claim_type TEXT NOT NULL CHECK (claim_type IN ('minimum','maximum','target','range_low','range_high'))" | DR-2026-05-10-progressive-measurement-protocol.md:46 | authority: DR-2026-05-10 | status of table not checked
  2. reasoning_doc_citations | "(claim_type IN ('numerical_spec','jurisdiction_value') AND claimed_value IS NOT NULL" | DR-2026-05-13-evidence-verification-methodology.md:136 | authority: DR-2026-05-13 | live (seed)
  3. source_value_extractions | 'numerical'|'range'|'qualitative'|'framework'|'absent' | DR-2026-05-28-b-source-value-extractions-schema.md:42 | authority: DR-2026-05-28-b | live (seed)
- self-flagged: no
- confusion risk: low | Same column name, three vocabularies.
- confidence: high | Seed lists two; slice adds a third (spec_value_probes).

### TOKEN: outcome   (variants: outcome measure, supersession outcome, ## Outcome)
- type: homonym
- senses:
  1. outcome measure in a research key | "addresses the same parameter × population × outcome" | DR-2026-05-24-best-practice-supersession-protocol.md:33 | authority: DR-2026-05-24 | live
  2. enum of a check result | supersession_check / gap_mining outcomes (current_best, closure_evidence_found …) | DR-2026-05-24 / DR-2026-05-26 | authority: those DRs | live (seed)
  3. DR section | "## Outcome" then "ADOPTED by owner ruling 2026-08-27." | DR-2026-08-27-*.md:15-17 | authority: register template | live
- self-flagged: no
- confusion risk: low | "outcome" as a health outcome vs as a verdict.
- confidence: medium | Sense 2 from first pass.

### TOKEN: FDR
- type: key-collision
- senses:
  1. Functional Deficit Research | "\"FDR\" collides (Functional Deficit Research in `references/fdr/` vs Failure-Demand-Recovery in `schemas/fdr_specialist.py`)" | DR-2026-07-13-value-genealogy-and-derivation-handshake.md:45 | authority: DR-2026-07-13 genealogy | live
  2. Failure-Demand-Recovery | same line | same | authority: schemas/fdr_specialist.py | live (rename recommended, not confirmed in slice)
- self-flagged: yes (quoted above)
- confusion risk: medium | An FDR CONTRADICTS gate is read against the wrong artefact.
- confidence: high | Self-flagged.

### TOKEN: handshake
- type: scope-drift
- senses:
  1. not doctrinal vocabulary | "\"handshake\" / \"contract\" / \"definition of done\" are **not** doctrinal vocabulary here" | DR-2026-07-13-pipeline-contract.md:26 | authority: DR-2026-07-13 pipeline contract | live claim
  2. derivation handshake (doctrine) | "the Tier-3-alone threshold, the derivation handshake, invariants I1" | DR-2026-07-13-pipeline-contract.md:12 | authority: DR-2026-07-13 genealogy H2 (ratified A6) | live
- self-flagged: no
- confusion risk: low | The same record calls the word non-doctrinal and cites a ratified "handshake".
- confidence: high | Quoted.

### TOKEN: adjudicate
- type: homonym
- senses:
  1. determine which figure is best-supported | "To *adjudicate* is to determine, from the evidence, which figure is best-supported and how strongly." | DR-2026-07-21-product-posture-thinking-tool-not-authority.md:59 | authority: DR-2026-07-21 product posture (RATIFIED) | live
  2. owner: never adjudicate a path | "we never adjudicate a correct" [path or conclusion] | DR-2026-07-21-product-posture-thinking-tool-not-authority.md:54 | authority: owner, 2026-07-21 | live
  3. resolve an escalated item | "\"Fable 5.1 to adjudicate and resolve all items that are presented to me.\"" | DR-2026-09-11-adjudication-delegated-medical-lens-enforced.md:26 | authority: D-0188 | live
- self-flagged: yes — "*\"does not dictate values\"* means the product declines **authority**, not **adjudication**." (DR-2026-07-21-product-posture…md:58)
- confusion risk: medium | Read as "does not adjudicate", the mission line forbids the product's core act (same file :61).
- confidence: high | Self-flagged.

### TOKEN: B-codes   (variants: B1–B9, B1 epistemic requirement, B6 substrate, B-10)
- type: key-collision
- senses:
  1. ratification package item | "### B6. `DR-2026-05-28-b-source-value-extractions-schema`" | RATIFICATION-PACKAGE-2026-07-12.md:81 | authority: package | spent
  2. extraction substrate (= B6) | "the B6 extraction substrate" | RATIFICATION-PACKAGE-2026-07-12.md:47 | authority: A6 | live in record
  3. epistemic requirement | "the B1 epistemic-requirement `E-##` namespace" | DR-2026-07-21-evidence-architecture-option-a-execution.md:94 | authority: none named | live
  4. item code B-10 (prior-version) | "(cell B-10×NEU)" | RATIFICATION-PACKAGE-2026-07-12.md:40 | authority: items (dropped) | retired
- self-flagged: no
- confusion risk: low | "B1" names a package item and an epistemic-requirement family.
- confidence: high | Quoted.

### TOKEN: A-SIZE   (variants: A-NN item codes)
- type: key-collision
- senses:
  1. access need | "served by the `A-SIZE` access need" | DR-2026-07-23-population-schema-replace.md:45 | authority: DR-2026-07-23 | live
  2. item category A (prior-version) | "`A-02 Acoustic Ceiling Panels (NRC ≥0.85) in Occupied Spaces`" | DR-2026-08-19-research-restart-operative-instrument.md:127 | authority: items (dropped) | retired
- self-flagged: no
- confusion risk: low | `grep '[A-Z]-[0-9]'`-style sweeps for item codes miss or catch access-need codes.
- confidence: medium | Shapes differ (A-SIZE is alphabetic); risk is in loose greps.

### TOKEN: category   (variants: item-code category A–K, functional group, decisions.category)
- type: homonym
- senses:
  1. item letter A–K | "**Item-code category** (A–K) — the enumerable unit the owner named" | DR-2026-07-20-intra-category-cross-test.md:40 | authority: DR-2026-07-20 ICCT | retired
  2. functional neighbourhood | "**X2** (category = functional neighbourhood, not title silo)" | RATIFICATION-RECORD-2026-07-21.md:135-136 | authority: ICCT fork X2 | live in record
  3. decision category | "category `D-SCHEMA` · delegation `DG-NON`" | DR-2026-08-27-*.md:8 | authority: decisions.category CHECK | live
- self-flagged: no
- confusion risk: low | The ICCT ratified one meaning of "category" while its body uses the other.
- confidence: high | Seed `category` confirmed (decisions.category); slice adds the ICCT split.

### TOKEN: parameter   (variants: parameter, parameter_canonical, element)
- type: scope-drift
- senses:
  1. free-text column | "`parameter TEXT NOT NULL`" (reasoning_doc_citations) | DR-2026-05-13-evidence-verification-methodology.md (DDL) | authority: DR-2026-05-13 | superseded by base_parameters key (outside slice)
  2. dimension distinct from its element | "**2.1 A parameter and its element are distinct terms, related explicitly.**" | DR-2026-07-25-controlled-vocabulary-grouping-and-provenance.md:76 | authority: DR-2026-07-25 (RATIFIED) | live
  3. conflated inside item names | "items conflates the element (door), the parameter (STC) and the determination (>=35)" | DR-2026-08-27-base-building-three-levels-items-is-not-one.md:28-29 | authority: D-0171 | live
- self-flagged: no
- confusion risk: medium | A free-text `parameter` cell is read as a base_parameters key.
- confidence: medium | Sense 1 from first pass.

### TOKEN: closure   (variants: gap closure, slug closure, closure_reason)
- type: homonym
- senses:
  1. slug closure standard | "add a `closure_definition_version` column to bpc_metadata" | DR-2026-05-24-best-practice-supersession-protocol.md:69 | authority: DR-2026-05-24 | live in record
  2. gap closure | "Every gap closure that involves research must populate five fields" | DR-2026-05-09-adversarial-research-protocol.md:23 | authority: DR-2026-05-09 | live
  3. verification closure reason | `closure_reason` (DISPUTED → disputed-existence) | DR-2026-08-04-*.md | authority: DR-2026-08-04 | live
- self-flagged: no
- confusion risk: low | Three things close.
- confidence: medium | Sense 3 from first pass.

### TOKEN: contract   (variants: research contract, pipeline contract)
- type: homonym
- senses:
  1. research contract R1–R15 | "the R1–R15 research contract" | DR-2026-08-19-research-restart-operative-instrument.md:296 | authority: research-contract.yaml | live
  2. pipeline contract (stage gates) | "`DR-2026-07-13-pipeline-contract`** (→ **ACCEPTED, doctrine**)" | RATIFICATION-RECORD-2026-07-21.md:125 | authority: pipeline-contract.yaml | live
- self-flagged: no
- confusion risk: low | "the contract" names either.
- confidence: high | Quoted.

### TOKEN: doctrine SHA
- type: scope-drift
- senses:
  1. blob vs commit hash | "the blob-vs-commit `doctrine_sha` convention inconsistency" | RATIFICATION-RECORD-2026-07-21.md:130 | authority: DR-2026-07-14 | token apparatus abolished (DR-2026-08-19 §10 item 4)
- self-flagged: yes (same line)
- confusion risk: low | Retired with the doctrine token.
- confidence: high | Quoted.

### TOKEN: P-codes   (variants: P1–P3, P-1…P-3)
- type: key-collision
- senses:
  1. integrity-protocol mode | "**P1 — Mode 1, preventative prior structuring**" | DR-2026-07-13-integrity-protocol-three-modes.md:12 | authority: A7 | live
  2. pipeline-contract principle | "**P-1 — Stage spine.**" / "**P-3 — The contract introduces no new doctrine.**" | DR-2026-07-13-pipeline-contract.md:24,26 | authority: DR-2026-07-13 pipeline | live in record
- self-flagged: no
- confusion risk: low | "P3's hard gate" and "P-3" differ.
- confidence: high | Quoted.

---

## Examined, one stable meaning
attestation; ref_id; slug; jurisdiction; language; alias; term (TERM-NNN); observe-term / harvest; relevance; applicability; scaffolding; pointer; dual home; migration; data migration; AFTER_DATA; replay plan; scratch DB; lead / lead index; source_locators; clue store; rationale_ref; co-production / Co-1 warrant; DG-NON / DG-REVIEW; RATIFIED ON CONTACT; append-not-edit; Wayback; retrieval log; payload; artefact; EXAMINED; NOTHING-IN-SCOPE; quarantine; freeze; amnesty; agonist / antagonist; SURVIVED / SUSTAINED; origin; mined_ref_id; surfaced_in; determination (computed); marker (●/◐/○)

## Undefined in slice
stratum (used as "regulatory stratum", "code stratum"; never defined in slice); root cause / RC1–RC6 (used, defined only by the external survey); Co-3 practice stream (DR-2026-07-20 weighted-strength; not defined); G1–G8 content beyond one-line glosses; X2/X5 forks (defined in DR-2026-07-20 body only by name); "throughline"; "armature"; "definition-of-done" (cited as a contract criterion, not defined here); OD-57; T-117/T-120.

## Not read
[SKIPPED: decisions/DR-2026-05-23-cohort-manifest.json: 70 uniform data entries read structurally (keys slug/path/in_meta/tags and the tag values summarised), not entry by entry]
