# s1-operational — conflicting-terms sweep

Slice: CLAUDE.md; .claude/agents/ (3); .claude/commands/ (4); .claude/skills/*/SKILL.md (17); skills/ (20 files: 17 are byte-identical mirrors of .claude/skills, verified with `cmp`; adversarial-research, integrity-protocol and voice-style exist only there); schemas/ (13 files). Paths below cite `.claude/skills/<name>/SKILL.md` for the mirrored skills; the same line numbers hold in `skills/<name>_SKILL.md`. Live vocabularies were read with `dbcore.check_values()` on the read-only DB.

---

### TOKEN: tier   (variants: Tier N, T1–T6, Tier A/B, Tier E-1…E-7, TIER-0, tiers of provision, "at every tier")
- type: homonym
- senses:
  1. evidence ladder | "**T1** primary controlled research · **Co-1** lived experience … · **T2** synthesis · **Co-2** OT professional-body CPGs · **T3** grey primary · **T4–T6** the regulatory stratum" | CLAUDE.md:365 | authority: governance/tier-system.md; schemas/tier_derivation.py | live
  2. design mode (Universal / Population / Person) | "| Tier | Authority | Canonical construction |" (rows: Universal Mode, Population Mode, Person Mode) | skills/voice-style_SKILL.md:228 | authority: none (contradicts schemas/enums.py:255-257) | retired-live
  3. design mode again | "determining a parameter for a shared space (Universal Mode or Tier 1)"; "Irreconcilable at Universal Mode; resolved at Tier 1–2" | .claude/skills/cross-population-conflict-mapper/SKILL.md:10, :200 | authority: none | retired-live
  4. jurisdiction-onboarding cohort | "Tier A: IN/ZA/MX/CL/CR/ID/BD/NG/PH/EG; Tier B: KE/TH/…" | .claude/skills/multilingual-research/SKILL.md:38 | authority: CO-0005 | live (skill text)
  5. ICF activity-code spatial-dependency band | "**Tier A — High spatial dependency (always in scope):**" | .claude/skills/functional-deficit-researcher/SKILL.md:44 | authority: none | live (skill text)
  6. Universal-Mode nomination | "→ `TIER-0-CANDIDATE`. Route to connection-scout." | .claude/skills/functional-deficit-researcher/SKILL.md:205 | authority: none | live (skill text)
  7. economics source hierarchy | "| E-1 | Peer-reviewed studies, systematic reviews |" under "| Tier | Source type |" | .claude/skills/economics-researcher/SKILL.md:41-43 | authority: none | live
  8. qualitative provision levels | "At item level, where multiple tiers of provision exist, sequence as: **Ideal → Best Practice → Acceptable → Minimum**" | .claude/skills/prose-style-checker/SKILL.md:52-53 | authority: none | live
  9. model class | "model_routing notation … Tiers name a model CLASS, never a version number." | schemas/doctrine_recheck.py:29-30 | authority: governance/decision-protocol.md §4.4 | live
- self-flagged: yes — ""Tier N" is reserved for the evidence ladder, and the design scales are named Universal / Population / Person only." schemas/enums.py:256-257 (ratified 2026-07-13). voice-style and cross-population-conflict-mapper still use senses 2–3.
- confusion risk: high | "Tier 1" in a conflict skill reads as T1 evidence, so a mode-level recommendation could be weighed as if it were anchoring evidence, or the reverse.
- confidence: high | every sense quoted; the reservation is explicit in schema.

### TOKEN: T2 / Tier 2 (membership)   (variants: Tier 2 (a)/(b), T2 review)
- type: scope-drift + key-collision
- senses:
  1. synthesis only | "**T2** synthesis" | CLAUDE.md:366 | authority: none stated beyond tier-system | live
  2. sr_meta or national standard_eb (or co2) | "standard_eb:  national -> Tier 2   named-organisation / national evidence-based standard" | schemas/tier_derivation.py:21-23 | authority: tier-system.md, D-A | live
  3. disability-led NGO / DPO guidance | "| 2 | Disability-led NGO / DPO / advocacy guidelines |" | .claude/skills/multilingual-research/SKILL.md:428 | authority: none; self-marked SUPERSEDED at :418 | retired-live
  4. a review event, not a tier | "(added after the T2 review)" | skills/adversarial-research_SKILL.md:173-174 | authority: none | live
  5. a command id | "Count them with T2 in `workplan/2026-09-16-infrastructure-remediation-brief.md` §10.1" | CLAUDE.md:146 | authority: that brief | live
- self-flagged: yes — multilingual-research: "The inline table below is illustrative and SUPERSEDED where it conflicts with canonical" (:418), but the table is still printed.
- confusion risk: high | a DPO guideline tiered 2 by the multilingual table would be T2 by the ladder only if it is national standard_eb; CLAUDE.md's "synthesis" omits standards entirely.
- confidence: high

### TOKEN: T3 / Tier 3 (membership)
- type: scope-drift
- senses:
  1. grey primary | "**T3** grey primary" | CLAUDE.md:367 | authority: none | live
  2. lower-control clinical plus grey | "Tier 3 = Lower-control primary clinical research (…) plus grey-literature primary research" | schemas/enums.py:38-40 | authority: tier-system.md §1 | live
  3. systematic reviews | "| 3 | Systematic reviews and meta-analyses |" | .claude/skills/multilingual-research/SKILL.md:432 | authority: pre-2026-05-25 draft | superseded (still printed)
  4. sr_meta at tier 3 in a lookup key | "(3, "sr_meta"): 5," | schemas/temporal.py:410 | authority: none; contradicts tier_derivation.py:30 "sr_meta -> 2" | retired-live (in code)
- self-flagged: partly — enums.py:32-33 records the T2/T3 reordering; temporal.py does not.
- confusion risk: high | `freshness_window_years(2,'sr_meta')` returns None and `(3,'sr_meta')` keys a combination the ladder can never produce, so an SR gets no window.
- confidence: high

### TOKEN: Co-1 / Co-2 (as tier)
- type: homonym (tier vs evidence_type)
- senses:
  1. listed among the tiers | "**Co-1** lived experience / participatory design, **co-primary with T1**" in the tier list | CLAUDE.md:365-366 | authority: tier-system.md | live
  2. not a tier | "Co-1 is not a tier — it's an evidence_type with tier=1 (co-primary)." | schemas/base.py:67 | authority: T-03 | live
  3. not a tier | "Co-1 and Co-2 are evidence_types, not tiers." | schemas/enums.py:29 | authority: T-03 | live
  4. a tier value | "Classify by evidence tier (1–6, Co-1, Co-2)" | .claude/skills/citation-verifier/SKILL.md:54 | authority: none | live
  5. Co-2 as clinical reasoning | "document the interaction as clinical reasoning (Co-2)" | .claude/skills/functional-deficit-researcher/SKILL.md:266 | authority: none | live; contradicts enums.py:125 "OT professional body CPGs"
- self-flagged: no
- confusion risk: medium | a writer that takes `--tier Co-1` is refused (tier is 1–6), and "clinical reasoning (Co-2)" would tier an author's own reasoning at 2.
- confidence: high

### TOKEN: standard_eb / clinical (evidence_type definitions)
- type: scope-drift
- senses:
  1. standard_eb = international standard | "STANDARD_EB = "standard_eb"  # International standards with evidence basis" | schemas/enums.py:127 | authority: none | live
  2. standard_eb spans T2 (national) and T4 (international) | "standard_eb:  national -> Tier 2 … international -> Tier 4" | schemas/tier_derivation.py:21-25 | authority: D-A/D-D | live
  3. same type in two sections of one skill | "Tier 2 (b) — named-organisation evidence-based standard (… 'standard_eb', occasionally 'co2')" vs "Tier 4 (international standard; evidence_type = 'standard_eb')" | .claude/skills/supersession-audit/SKILL.md:93, :122 | authority: tier_derivation | live
  4. clinical = OT only | "CLINICAL = "clinical"        # OT intervention-tested research" | schemas/enums.py:123 | authority: none | live; contradicts tier_derivation.py:14-16 ("high-control non-OT primary research is admitted at T1")
- self-flagged: no
- confusion risk: medium | an enum comment tells a reader a national DPO standard is not standard_eb, which mis-tiers it.
- confidence: high

### TOKEN: tier vs evidence_type ("orthogonal")
- type: scope-drift
- senses:
  1. orthogonal | "`tier` and `evidence_type` are as named and are **orthogonal** — a tier is not a type." | .claude/skills/bibliography-compiler/SKILL.md:43-44 | authority: T-03 | live
  2. tier derived from type | "tier becomes a function of evidence_type and a `scope` discriminator rather than a free integer." | schemas/tier_derivation.py:7-8 | authority: R6 closure, 2026-09-10 | live
- self-flagged: no
- confusion risk: medium | "orthogonal" licenses setting tier independently, which `add-source` now refuses.
- confidence: high

### TOKEN: marker / ● ◐ ○ ⚠ (and "weak band")
- type: scope-drift + retired-live
- senses:
  1. owner 2026-11-14 scheme | "**●** T1, T2, Co-1, Co-2 · **◐** T3, T4 · **○** T5, T6 · **⚠** … for a grey, unverified or thin basis" | CLAUDE.md:370 | authority: tier-system.md §5, OD-57/59/64 | live
  2. same in code | "PARTIAL = "◐"   # T3 (not grey), T4" | schemas/enums.py:95 | authority: same | live
  3. ◐ = T4/T5, ● includes T3-clinical, ○ = T6/T3-grey/unverified | "| **◐** | policy or standards basis only, not primary evidence | EMERGING, where the basis is T4 or T5 |" | .claude/skills/evidence-auditor/SKILL.md:46 (also :45, :47, :55) | authority: none (predates OD-64) | retired-live
  4. unverified → ○ | "admit with `--verification-status UNVERIFIED …` and marker ○." | .claude/skills/run-pipeline/SKILL.md:162-163 | authority: none | retired-live (tier-system says ⚠)
  5. T4–T6-only determination → ○ | "A determination resting on T4–T6 alone may be named, at the weak band **○**" | .claude/skills/run-pipeline/SKILL.md:399-400 | authority: Option A 2026-10-30 | superseded by "a cell resting on tier 4 only takes the half circle" (schemas/tier_derivation.py:104)
  6. three-circle matrix with no ⚠ | "| | | | | | | | ● ◐ ○ |" | .claude/skills/cross-population-conflict-mapper/SKILL.md:166 | authority: none | retired-live
- self-flagged: partly — evidence-auditor:41 "a ●/○-only audit is auditing a retired scheme", but its own three-circle table is itself pre-OD-64.
- confusion risk: high | the audit skill would flag a correct ◐ on a T3-clinical value as MARKER-STRATUM-MISMATCH and demand ●, and run-pipeline would mark an unverified source ○ where the doctrine requires ⚠.
- confidence: high | checked against governance/tier-system.md:68-75.

### TOKEN: band   (variants: weak band, anchoring bands, band())
- type: synonym-split
- senses:
  1. a marker circle, by function | "def band(tier: int, evidence_type: str) -> EvidenceMarker: A source's circle" | schemas/tier_derivation.py:102-103 | authority: tier-system §5 | live
  2. a strength level for a determination | "at the weak band **○**" | .claude/skills/run-pipeline/SKILL.md:400 | authority: tier-system §8 | live
  3. the ○ meaning | "| **○** | weak band — grey, expert consensus, thin base, code-floor, or unverified" | .claude/skills/evidence-auditor/SKILL.md:47 | authority: none | retired-live
- self-flagged: no
- confusion risk: medium | "weak band" means ○ in one place and the whole non-● range in another.
- confidence: medium

### TOKEN: stratum   (variants: STRONG/MODERATE/EMERGING/ABSENT, regulatory stratum)
- type: synonym-split
- senses:
  1. audit strength class | "| STRONG | Primary research … | T1, Co-1 |" | .claude/skills/evidence-auditor/SKILL.md:32 | authority: none | live
  2. the T4–T6 group | "**T4–T6** the regulatory stratum" | CLAUDE.md:367 | authority: tier-system | live
  3. one-stratum basis | `regulatory_stratum_only` column | specifications (DB) / run-pipeline:401 | authority: schema | live
- self-flagged: no
- confusion risk: low | separate words for overlapping groupings; STRONG/MODERATE map tiers differently from the markers.
- confidence: medium

### TOKEN: cell
- type: homonym + scope-drift
- senses:
  1. one value in a table cell (schema shape) | "one value per cell, and each fact in the cell that names it." | CLAUDE.md:304 | authority: owner 2026-11-06 | live
  2. determination unit = parameter × lens codes | "**A cell** is a parameter × the lens codes given (`specifications`' unique row identity)" | .claude/skills/run-pipeline/SKILL.md:382-383 | authority: owner 2026-08-26/28 | live
  3. parameter × lens, plus jurisdiction and language | "`cell-status --parameter-id <id> [--identity|--icf|--needs <code>] [--jurisdiction <code>] [--language <L>]`" | .claude/skills/run-pipeline/SKILL.md:26 | authority: none | live
  4. parameter × population | "T-04 evidence-state machine for (parameter × population) cells." | schemas/enums.py:135 (also :144, :156; evidence_state.py:70) | authority: T-04 | retired-live (population_code retired)
  5. parameter × population × outcome | "Match the cell (parameter × population × outcome) first" | .claude/skills/supersession-audit/SKILL.md:202 | authority: none | live
  6. language × jurisdiction | "priority cells searched genuinely, remainder marked PROVISIONAL-NOT-SEARCHED" | .claude/skills/multilingual-research/SKILL.md:60, :356 | authority: D-4.3-G | superseded by OR-8 (note at :30)
  7. a JSON string element | "one string per cell" (a clause in `--clauses <json>`) | .claude/skills/run-pipeline/SKILL.md:221 | authority: none | live
  8. a coverage-matrix entry | "# a parent's cell counts its descendants' figures (T-055)" | .claude/commands/batch-done.md:101 | authority: T-055 | live
- self-flagged: no
- confusion risk: high | "every lens the cell states" (run-pipeline:383-384) and "parameter irrelevant for this population" (enums.py:144) describe different keys for the same `specifications` row, and the schema-shape sense collides in any sentence about "a cell holding two things".
- confidence: high

### TOKEN: state   (variants: cell states, State:, state cell)
- type: homonym
- senses:
  1. determination state | "Cell states: `stated` / `provisional` / `pending` / `not_applicable`." | CLAUDE.md:371 | authority: specifications.state CHECK | live
  2. render coverage state | "**State:** "covered" means read, extracted and verified … provisional is a stage;" | .claude/skills/run-pipeline/SKILL.md:437-439 | authority: none | live
  3. any status column | "carrier_column: str  # the typed pointer, or the state cell, that marks it" | schemas/pipeline_contract.py:34 | authority: none | live
- self-flagged: no
- confusion risk: medium | "provisional is a stage" makes a state value a stage, colliding with the spine.
- confidence: high

### TOKEN: provisional / PROVISIONAL
- type: key-collision
- senses:
  1. cell state | "provisional: T3-clinical-alone, or Tier 4–6 only meeting the richness threshold" | schemas/enums.py:141-142 | authority: specifications.state CHECK | live
  2. "a stage" | "provisional is a stage;" | .claude/skills/run-pipeline/SKILL.md:439 | authority: none | live
  3. BPC entry status | "PROVISIONAL: initial extraction, not all 24 jurisdictions recorded." | schemas/enums.py:234 | authority: T-04 | retired-live
  4. decision status | "SELECT * FROM decisions WHERE status = 'PROVISIONAL'" | .claude/skills/doctrine-recheck/SKILL.md:39 | authority: none; decisions.status CHECK has no PROVISIONAL (live values: ACTIVE, DEFERRED, PROPOSED) | retired-live
  5. economics flag | "`[PROVISIONAL — independent verification required]`" | .claude/skills/economics-researcher/SKILL.md:51 | authority: none | live
  6. supersedence-link status | "PROVISIONAL: link detected by textual cue, awaits human review" | schemas/enums.py:323 | authority: time-model §4 | live (model)
- self-flagged: no
- confusion risk: medium | doctrine-recheck's query always returns zero rows, a vacuous pass.
- confidence: high

### TOKEN: pending / PENDING
- type: key-collision
- senses:
  1. cell state | "pending: too sparse to synthesize (includes T3-grey-alone)" | schemas/enums.py:143 | authority: specifications.state CHECK | live
  2. terminal state of an incomplete check | "`pending` is the explicit terminal state for incomplete checks" | .claude/skills/supersession-audit/SKILL.md:33 | authority: supersession_check.outcome CHECK | live
  3. connection status | "`db.py connections --status PENDING`" | .claude/skills/connection-discovery/SKILL.md:66 | authority: connections.status CHECK | live
  4. search-log disposition | "`PENDING` — if sources were found but BPC Key sources table has not yet been updated" | .claude/skills/multilingual-research/SKILL.md:330 | authority: none | retired-live
- self-flagged: no
- confusion risk: medium | supersession calls "pending" terminal; for a cell it is a gap awaiting work.
- confidence: high

### TOKEN: deferred / DEFERRED
- type: key-collision
- senses:
  1. deliberately not searched | "R6: deferred_reason means DELIBERATELY NOT SEARCHED and is not a findings channel." | .claude/skills/citation-miner/SKILL.md:120-121 | authority: research contract R6 | live
  2. adjudication outcome | "`adjudicate-term` … (`NOT-OURS` and `DEFERRED` are answers)" | .claude/skills/run-pipeline/SKILL.md:299 | authority: term_adjudications.outcome CHECK | live
  3. conflict status | "DEFERRED | Deliberately not addressed this pass. Distinct from UNRESOLVED" | .claude/skills/cross-population-conflict-mapper/SKILL.md:96 | authority: conflicts.status CHECK | live
  4. gap_mining outcome = connector blocked | "`deferred`: a required connector for the gap's pattern is unavailable" | .claude/skills/gap-driven-mining/SKILL.md:222 | authority: gap_mining.outcome CHECK | live
  5. search-log disposition | "`DEFERRED` — if sources were found but deliberately held back" | .claude/skills/multilingual-research/SKILL.md:331 | authority: none | retired-live
  6. connection status | "Every connection described as DEFERRED or SUPERSEDED" | .claude/skills/session-consolidator/SKILL.md:60 | authority: none; connections.status CHECK has CONSUMED-DEFERRED, not DEFERRED | retired-live
- self-flagged: yes — citation-miner:119-121 ("NEVER --deferred-reason" for a pass that found nothing).
- confusion risk: medium | an adjudication DEFERRED is an answer, a mining deferral is work owed, a gap_mining deferral is a blocker.
- confidence: high

### TOKEN: lens / lenses
- type: homonym
- senses:
  1. determination key columns | "three lens columns (identity, ICF, access need), one CHECK, real FKs" | CLAUDE.md:386 | authority: owner 2026-08-28, D-0182, 2026-11-16 | live
  2. adversarial-review category | "**The lenses** (the list is the CHECK on `adversarial_findings.lens`…)" | .claude/agents/antagonist.md:53 | authority: adversarial_findings.lens CHECK | live
  3. render control set incl. "audience" and "population" | "**Lenses:** an audience lens and a disability lens (population, ICF, access need)" | .claude/skills/run-pipeline/SKILL.md:430 | authority: render contract (DRAFT) | live
  4. review attack line | "ethics/CRPD lens" | skills/integrity-protocol_SKILL.md:37 | authority: none | live
  5. a term naming a group | "Declining a population-lens term (`TERM-016` wheelchair user, for example)" | skills/adversarial-research_SKILL.md:180-181 | authority: none | live
- self-flagged: no
- confusion risk: high | run-pipeline §8 says "covered" means "a row per lens" (adversarial sense) two sections after "every lens the cell states" (determination sense); and the render's "population" lens is the retired word for the identity lens.
- confidence: high

### TOKEN: covered
- type: homonym
- senses:
  1. render: read, extracted, verified | ""covered" means read, extracted and verified (`extraction_status` as stored …)" | .claude/skills/run-pipeline/SKILL.md:437 | authority: none | live
  2. adversarial pass: every lens has a row | "what "covered" means (a row per lens, at least one `SURVIVED` row naming a committed artefact)" | .claude/skills/run-pipeline/SKILL.md:460-461 | authority: close-adversarial-pass | live
  3. a reading covers a pair | "a pair a `full` reading covers" | .claude/skills/run-pipeline/SKILL.md:179 | authority: v_scan_ledger | live
- self-flagged: no
- confusion risk: medium | three definitions of one quoted word in one file.
- confidence: high

### TOKEN: population / population code
- type: retired-live
- senses:
  1. retired key | "`population_code` is retired in favour of them" | CLAUDE.md:387 | authority: owner 2026-08-28 | retired
  2. = identity code | "Population codes are `base_taxonomy_identity.identity_code`" | .claude/skills/cross-population-conflict-mapper/SKILL.md:21 | authority: migration 121 | live
  3. descriptors that are not identity codes | "its population descriptors (`VIS`, `DBL`, `OFS`, …) are not identity codes" | .claude/skills/cross-population-conflict-mapper/SKILL.md:21 | authority: none | live (self-flag)
  4. still endorsed | "Population codes (MOB, VIS, DEM, NDV, etc.) are acceptable throughout." | skills/voice-style_SKILL.md:201 | authority: none | retired-live
  5. still used as search key | "for the slug's population code(s)" | .claude/skills/multilingual-research/SKILL.md:50; functional-deficit-researcher:28, :170 | authority: none | retired-live
  6. example value | "`--target-population AUT`" | skills/adversarial-research_SKILL.md:211 | authority: none | retired-live (AUT is a descriptor)
- self-flagged: yes — cross-population-conflict-mapper:21 "The matrix below is prior-version content".
- confusion risk: high | `add-population-match --target-population AUT` and the voice-style licence teach descriptors the writer refuses.
- confidence: high

### TOKEN: item   (variants: item level, item code, per-item, specification item, discovered item, P2 items)
- type: retired-live + homonym
- senses:
  1. retired layer | "THE ITEM LAYER IS GONE FROM THE DATABASE AND STILL LIVE ON THE READING SURFACE." | CLAUDE.md:447 (§7) | authority: owner 2026-09-01; migration 107 | retired
  2. render rollup | "`items` is a Part-4 render aggregate **derived from** specifications, not a key." | CLAUDE.md:393 | authority: owner 2026-08-26 | live
  3. still a unit of work | "qualitative sequencing … at item level" | .claude/skills/prose-style-checker/SKILL.md:6, :52 | authority: none | retired-live
  4. still a column | "| ID | Item | Sentence | Marker |"; "--section [item_code or section_id]" | .claude/skills/evidence-auditor/SKILL.md:60, :115 | authority: none | retired-live
  5. other live uses | "per-item source lists" (bibliography-compiler:6); "Record all item codes that cite this source" (citation-verifier:55); "the linked item's metadata" (gap-driven-mining:102); "Vol II item audit" (content-gap-analyzer:24); "display of a specification item" (run-pipeline:412); "CONSUMED: integrated into item specification." (schemas/enums.py:238); "class ItemAssignmentStatus" (schemas/enums.py:75) | authority: none | retired-live
  6. a discovered candidate | "**Stage each discovered item on the record BEFORE calling log-mining.**" | .claude/skills/citation-miner/SKILL.md:94 | authority: none | live (ordinary sense, but collides)
  7. a gap row | "append to `SQLite gaps table` as P2 items" | .claude/skills/functional-deficit-researcher/SKILL.md:218; session-consolidator:26 "GAP-XXX items" | authority: none | live
- self-flagged: yes — voice-style:4, cross-population-conflict-mapper:21, connection-discovery:21.
- confusion risk: high | eight live skill texts still route work by item; the owner deleted the layer because filing into containers biases findings.
- confidence: high

### TOKEN: `[A-Z]-NN` codes and other short identifiers   (variants: E-08, A-03, E1, E4, E0–E16, E-1)
- type: key-collision
- senses:
  1. prior-version item code | "**`E-08 Corridor Clear Width (≥1200 mm Minimum on All Primary Routes)`**" | CLAUDE.md:451 | authority: none | retired
  2. still used as a reference | "Not "the document" but "the evidence table for A-03."" | skills/voice-style_SKILL.md:111 | authority: none | retired-live
  3. render-contract element | "elements E0–E16, rules C1–C11, invariants I1–I6" | .claude/skills/run-pipeline/SKILL.md:416 | authority: RENDER-CONTRACT (DRAFT) | live
  4. a rule in another register | "is derived by `v_term_names` (E1)"; "a seed never counts, E4" | .claude/skills/run-pipeline/SKILL.md:76, :90 | authority: none named | live
  5. economics tier | "| E-1 | Peer-reviewed studies, systematic reviews |" | .claude/skills/economics-researcher/SKILL.md:43 | authority: none | live
- self-flagged: no
- confusion risk: medium | E-, E and E-N codes from four namespaces appear on one surface with no prefix to tell them apart.
- confidence: high

### TOKEN: R-numbers   (variants: R1–R17, R1–R32, R2, R6, R11, RULINGS R11)
- type: key-collision
- senses:
  1. research contract | "the research contract (`governance/research-contract.yaml`, rule ids `R1`…`R17`" | .claude/skills/run-pipeline/SKILL.md:33-34 | authority: research-contract.yaml | live
  2. spec-page design requirements | "`reports/spec-page-design-requirements-2026-10-29.md` R1–R32" | .claude/skills/run-pipeline/SKILL.md:413 | authority: PR #205 | live
  3. a remediation item | "Closes R6 ("tier hand-set, not derivable")" | schemas/tier_derivation.py:7 | authority: an older audit | live comment; collides with contract R6 ("deferred_reason means DELIBERATELY NOT SEARCHED", citation-miner:120)
  4. another remediation item | "migration 024, closing R2" | schemas/evidence_state.py:10-11 | authority: same audit | live comment; collides with contract R2 (citation mining)
  5. rulings list | "(RULINGS R11: corrected from the live sample …)" | schemas/enums.py:177 | authority: none named | live; collides with contract R11 (run-pipeline:121)
- self-flagged: no
- confusion risk: medium | a reader resolving "R6" or "R11" picks the wrong rule set.
- confidence: high

### TOKEN: rule #N / rule N   (variants: PI rule #7, rule #10, rule #2, Standing Rule 2, CLAUDE.md rule 7)
- type: key-collision
- senses:
  1. CLAUDE.md rules 0–10 | "**2. Attestation on synthesis paths.**" | CLAUDE.md:92 | authority: CLAUDE.md | live
  2. Project Instructions rules | "the topic-evidence vs claim-evidence anti-pattern PI standing rule #7 fights" | .claude/skills/citation-miner/SKILL.md:28 | authority: governance/project-instructions-v* | live
  3. "rule #7 fields" = four gap columns | "the four rule #7 fields (`falsification_condition`, `confidence_interval`, `shift_conditions`, `named_dissenter`)" | .claude/skills/gap-driven-mining/SKILL.md:196 | authority: DR-2026-05-09 | live
  4. capability floor | "per rule #2 capability floor — DR-2026-06-10-A" | .claude/skills/multilingual-research/SKILL.md:17 | authority: PI | live
  5. date format | "Date format convention (Standing Rule 2)" | schemas/temporal.py:15 | authority: none | live
  6. stable named ids, not numbers | "Stable rule identifiers per references/skill-registry.md, not rule numbers" | schemas/attestation.schema.json:18 | authority: schema | live
- self-flagged: partly — attestation schema deliberately avoids numbers.
- confusion risk: medium | "rule 2" is attestation (CLAUDE.md), the Opus floor (PI) or date format (Standing Rule).
- confidence: high

### TOKEN: RC / pass_id / T-NN namespaces   (variants: RC4, RC6, RC-NNN; pass_id; T-03, T-055, T-5)
- type: key-collision
- senses:
  1. remediation classes | "`adversarial_pass_recorded`, RC4" | CLAUDE.md:436 (also RC6 at :223) | authority: DR-2026-09-26 | live
  2. recheck record ids | "RECHECK_ID_PATTERN = re.compile(r"^RC-\d{3,4}$")" | schemas/doctrine_recheck.py:26 | authority: A13 | live
  3. adversarial pass id | "`close-adversarial-pass --pass-id N`" | .claude/skills/run-pipeline/SKILL.md:470 | authority: DB | live
  4. recheck pass id | "pass_id: str  # 2.2 / 2.3 / 2.4 / 2.5 / 2.6" | schemas/doctrine_recheck.py:44 | authority: A13 | live
  5. T-numbers: two widths | "Per T-03: tier is one dimension" (schemas/base.py:66); "T-055" (batch-done.md:101); "T-5 of `workplan/2026-10-23-pipeline-resolution-workplan.md`" (run-pipeline:418) | authority: different workplans | live
- self-flagged: no
- confusion risk: low | each is resolvable from context but no prefix separates the registers; T-03 and T-030 differ by one character.
- confidence: medium

### TOKEN: session
- type: homonym + key-collision
- senses:
  1. DB stem, bare | "**`CURRENT` holds the DB SESSION STEM** (`session_YYYY-MM-DD-<slug>`), not a bare branch slug" | CLAUDE.md:433-434 | authority: CLAUDE.md §7 | live
  2. pointer form with .md | "SESSION_ID_PATTERN = re.compile(r"^session_\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md$")" | schemas/temporal.py:47 | authority: CLAUDE.md:461 | live
  3. attestation form, no .md, optional letter | ""session": { "pattern": "^session_\\d{4}-\\d{2}-\\d{2}[a-z]?(-.*)?$" }" | schemas/attestation.schema.json:12 | authority: schema | live
  4. numbered file | "Parse the number from the current value (e.g. `session_083.md` → 83). Next file = zero-padded three-digit increment" | .claude/skills/session-consolidator/SKILL.md:148 | authority: none | retired-live (run-pipeline:18 says the skill "is not run")
  5. research vs tooling kind | "a **research session** (writes rows only …) or a **tooling session**" | .claude/commands/session-open.md:37-39 | authority: RC6 | live
  6. a recheck record | "class RecheckSession … Container record per recheck session." | schemas/doctrine_recheck.py:112-113 | authority: A13 | live
  7. counted working session | "Every 25 working sessions (count from session files)" | .claude/skills/doctrine-recheck/SKILL.md:47 | authority: none | retired-live (session-consolidator:95 "RETIRED 2026-08-19 … retire the dead recheck counter"; enums.py:408 still says "every 25 working sessions")
- self-flagged: yes — CLAUDE.md:461 "Wrong form scopes a gate to nothing and it passes green."
- confusion risk: high | three id shapes are validated by three different patterns; a numbered `session_084.md` passes none of them, and a stale "25 working sessions" counter can never fire.
- confidence: high

### TOKEN: batch
- type: synonym-split + homonym
- senses:
  1. research batch = a research session's work | "`/session-open` to open a batch" | CLAUDE.md:57 (also :430 "Set it when you create the batch folder") | authority: none | live
  2. carry-only batch | "A carry-only batch (it searches nothing and admits nothing; OD-84)" | .claude/commands/batch-done.md:5 | authority: OD-84 | live
  3. language-family search group | "Batch web searches by language family (Batch A: SV/NO/DA/FI · …)" | .claude/skills/multilingual-research/SKILL.md:575-580 | authority: none | live
  4. standalone sweep mode | "BATCH (standalone pass over all unmined sources in a slug or globally)" | .claude/skills/citation-miner/SKILL.md:6; gap-driven-mining:8; citation-verifier:95 ("ENRICH BATCH") | authority: none | live
  5. scenario group | "After completing Steps 1–3 for a scenario batch" | .claude/skills/functional-deficit-researcher/SKILL.md:140 | authority: none | live
- self-flagged: no
- confusion risk: medium | "the batch" is a session in CLAUDE.md and batch-done but a mode or search group in three skills, and the corpus never says whether a tooling session is a batch.
- confidence: high

### TOKEN: stage
- type: homonym
- senses:
  1. pipeline stage | "SPINE: base -> research -> evidence -> judgment -> synthesis -> specification -> render" | CLAUDE.md:244 | authority: governance/pipeline-contract.yaml `stages:` | live
  2. numbered run-pipeline stages incl. an eighth | "## 8. adversarial audit — a separate critic, then repair" | .claude/skills/run-pipeline/SKILL.md:458 (stage numbers at :12, :21-24) | authority: none; the spine has seven | live
  3. a state value | "provisional is a stage;" | .claude/skills/run-pipeline/SKILL.md:439 | authority: none | live
  4. plan/workplan step | "the Stage 2.5 tier-consistency sweep targets" | schemas/tier_derivation.py:148 (also directness.py:2 "Stage 2.2", evidence_state.py:4 "Stage 0.5") | authority: older workplan | live comments
  5. project phase letter | "At every stage transition (B→C, C3→C4, etc.)" | .claude/skills/doctrine-recheck/SKILL.md:48; enums.py:409 "STAGE_TRANSITION: A->B, B->C" | authority: doctrine-recheck.md | live
  6. construction phase | "class DesignStage … Cross-cutting axis: project design stage." (DD, RFO, retrofit) | schemas/enums.py:264-266 | authority: workplan A3 T-06 | live
  7. audit-trail boundary tag | "`[STAGE: gap-driven-mining-{GAP-NNN}]` boundary" | .claude/skills/gap-driven-mining/SKILL.md:319 | authority: PI rule #11 | live
- self-flagged: no
- confusion risk: medium | "stage transition" in doctrine-recheck reads as a pipeline handoff; a STAGE_TRANSITION recheck would never be triggered by one.
- confidence: high

### TOKEN: layer / Level
- type: homonym
- senses:
  1. owner's five layers | "**Layer 0** is Claude.md and tools/scripts that ensure that Layer 1's architecture … are working" | CLAUDE.md:233 | authority: owner 2026-09-09 | live
  2. retired table bucketing | "`layer-N` in a frozen record is the retired `pipeline-map.yaml`'s old table bucketing" | CLAUDE.md:239 | authority: CLAUDE.md | retired
  3. directness as a layer | "Directness is a CONDITIONING LAYER over the single population-anchored ladder" | schemas/directness.py:13 | authority: D-D | live
  4. enforcement level | "enforcement: Level 2 (audit query at scripts/audit/research_protocol_audit.py)" | skills/adversarial-research_SKILL.md:9; pipeline_contract.py:68 `enforcement_level: int` | authority: none | live
- self-flagged: yes — CLAUDE.md:239.
- confusion risk: low | "Level 2" sits beside "Layer 2" (run-pipeline:493) with different meanings.
- confidence: medium

### TOKEN: claim
- type: homonym
- senses:
  1. figure_role value | "VS = "x.figure_role IN ('claim','derived')"" | .claude/commands/batch-done.md:92 | authority: source_value_extractions.figure_role CHECK | live
  2. the assertion under attack | "You attack the claim." | .claude/agents/antagonist.md:13 | authority: none | live
  3. the specific spec assertion a source must support | "Does the cited evidence specifically validate THE SPECIFIC CLAIM, or does it just speak to the topic?" | skills/adversarial-research_SKILL.md:322 | authority: DR-2026-05-09 | live
  4. claim's design scale | "weighted by how well its GRAIN matches the GRAIN OF THE CLAIM" | schemas/directness.py:15-16 | authority: D-D | live
  5. operator's unverified assertion | "it lands as the operator's claim" | .claude/skills/run-pipeline/SKILL.md:213 | authority: none | live
  6. any withdrawn row | "a retired connection is a withdrawn claim" | .claude/skills/connection-discovery/SKILL.md:67-68 | authority: none | live
  7. render row | "every claim row listed with tier, evidence type, population-match grade, locator" | .claude/skills/run-pipeline/SKILL.md:432-433 | authority: render contract | live
  8. two claim_type vocabularies | (seed: `reasoning_doc_citations.claim_type` vs `source_value_extractions.claim_type`) — slice adds evidence-auditor/citation-verifier "claim_id, … claim_type" output fields (evidence-auditor:20, citation-verifier:17) with a third, unstated vocabulary | authority: none | live
- self-flagged: no
- confusion risk: medium | "every claim row" in render could mean only figure_role='claim' rows or every extraction.
- confidence: high

### TOKEN: determination / specification
- type: synonym-split
- senses:
  1. determination is computed | "a determination is computed, not written (owner, 2026-09-09)" | CLAUDE.md:380-381 | authority: owner 2026-09-09 | live
  2. table and verbs say specification | "`retire-specification` first"; "`specifications` with `retired_at IS NULL`" | .claude/skills/run-pipeline/SKILL.md:327, :483 | authority: schema | live
  3. "proxy determination" | "the engine writes a proxy determination (`rests_on_proxy_inference` 1" | .claude/skills/run-pipeline/SKILL.md:403 | authority: engine | live
  4. a Opus synthesis act | "Opus-class or above (resolution synthesis + best-practice determination)" | .claude/skills/cross-population-conflict-mapper/SKILL.md:19 | authority: none | live; conflicts with sense 1
- self-flagged: no
- confusion risk: medium | cross-population-conflict-mapper assigns "determination" to a model, which sense 1 forbids.
- confidence: medium

### TOKEN: best practice   (variants: Best Practice, v_best_practice, best_practice_synthesis, BPC)
- type: homonym + retired-live
- senses:
  1. view of live stated/provisional determinations | "`v_best_practice` (the live `stated`/`provisional` determinations" | .claude/skills/run-pipeline/SKILL.md:446 | authority: schema | live
  2. Opus prose field | "`best_practice_synthesis` populated — non-empty … Empty = BLOCKER." | .claude/skills/multilingual-research/SKILL.md:346 | authority: none; run-pipeline:374 "no database object of that name exists" | retired-live
  3. a qualitative provision level | "Ideal → Best Practice → Acceptable → Minimum" | .claude/skills/prose-style-checker/SKILL.md:53 | authority: none | live
  4. BPC = Best Practices Compendium | "GET `references/best-practices-compendium.md` + SHA" | .claude/skills/functional-deficit-researcher/SKILL.md:210 | authority: none | retired-live (references/bpc/ is frozen; `BPC` appears in 858 files)
  5. T4–T6 label | "a T4–T6-only determination *is* rendered as "best practice as currently known"" | governance/tier-system.md:107 (outside slice, cited by run-pipeline:399) | authority: Option A | live
- self-flagged: yes — run-pipeline:374-375.
- confusion risk: high | the multilingual pre-LOG gate blocks on a field that does not exist; "Best Practice" as a provision level collides with the view name.
- confidence: high

### TOKEN: mode / scale / Universal Mode
- type: synonym-split
- senses:
  1. DesignMode enum | "Universal Mode = Universal Design / Code Compliance … Person Mode = Person-Specific Co-Design" | schemas/enums.py:249-252 | authority: Core Doctrine | live
  2. design_scale column | "the cell records its `design_scale` (universal/population/person)" | schemas/evidence_state.py:12 | authority: migration 024 | live
  3. mixed in one comment | "SCALE_UNIVERSAL … (Universal Mode) / SCALE_POPULATION … (Population scale) / SCALE_PERSON … (Person scale)" | schemas/directness.py:51-53 | authority: D-D | live
  4. "Tier" | see TOKEN tier sense 2–3 | | | retired-live
  5. skill run modes | "Runs in two modes: INLINE … and BATCH" | .claude/skills/citation-miner/SKILL.md:5-6 | authority: none | live (ordinary, collides)
- self-flagged: yes — enums.py:255-257.
- confusion risk: medium | four names for one three-valued concept.
- confidence: high

### TOKEN: axis / axes
- type: retired-live
- senses:
  1. retired coined term | "the owner ruled `axes` a bad coined term, marked "do not relitigate"" | CLAUDE.md:83 | authority: owner 2026-08-18 | retired
  2. coverage dimensions | "## Coverage axes — both must be satisfied independently" | .claude/skills/multilingual-research/SKILL.md:28-37 | authority: none; superseded note at :30 | retired-live
  3. convergence status value | "SINGLE_AXIS = "single_axis"" | schemas/enums.py:161 | authority: schema; in 49 files | live
  4. design_scale, stage, project type as "axis" | "the axis from which each source's directness is computed" (evidence_state.py:12); "Cross-cutting axis: project design stage." (enums.py:265); "Five temporal axes" (temporal.py:4) | authority: none | live
- self-flagged: yes — CLAUDE.md:83, :376 ("never bare axis codes").
- confusion risk: low | the ruling targeted `axis_code`; the general word persists in a live enum value.
- confidence: medium | seed token; slice evidence added.

### TOKEN: slug
- type: homonym
- senses:
  1. research topic (slugs.slug) | "`--slug` names an existing topic, `SELECT slug FROM slugs`, and selects no evidence" | .claude/skills/run-pipeline/SKILL.md:381 | authority: slugs table | live
  2. what is researched | "*"you research slugs, evidence research, judge evidence …"*" | CLAUDE.md:247 | authority: owner 2026-08-27 | live
  3. session-name suffix / branch slug | "`session_YYYY-MM-DD-<slug>`), not a bare branch slug" | CLAUDE.md:434 | authority: CLAUDE.md | live
  4. attestation file stem | "needs `attestations/<slug>.json`" | CLAUDE.md:93 (run-pipeline:14 gives `attestations/sessions_<STEM>.json`) | authority: rule 2 | live
  5. BPC entry | "used_in_slugs: list[str] = []  # BPC slugs citing this source" | schemas/evidence_source.py:61 | authority: none | retired-live
- self-flagged: no
- confusion risk: medium | sense 2 makes the slug the research object, sense 1 says it "selects no evidence"; run-pipeline:203 "The slug guides the search, not the reading" sits between them.
- confidence: high

### TOKEN: label / local_ref_id
- type: key-collision
- senses:
  1. per-slug label | "`--local-ref-id` is the **per-slug label**, `RAP-04`, meaningful only inside `{slug}`" | .claude/skills/citation-miner/SKILL.md:299 | authority: source_slug_links | live
  2. slug-prefixed form | "local_ref_ids: list[str] = []  # slug:local_id format" | schemas/evidence_source.py:62 | authority: none | retired-live
  3. a term's English name | "`terms.canonical_en` is our English descriptive label, never a form" | .claude/skills/run-pipeline/SKILL.md:75 | authority: schema | live
  4. FDR scenario id | "indexed by label (e.g. `FDR-RRC-01`)" | .claude/skills/functional-deficit-researcher/SKILL.md:187 | authority: none | live
  5. citation short-key | "take one or more BPC short-keys" | .claude/skills/citation-verifier/SKILL.md:93 | authority: none | retired-live
- self-flagged: yes — citation-miner:142-153 records the label/ref_id drift.
- confusion risk: medium | "a label is refused" (run-pipeline:146) refers to sense 1; a term label (sense 3) is required by other verbs.
- confidence: high

### TOKEN: ref_id format
- type: key-collision
- senses:
  1. REF-NNNNN | "**Never compute a ref_id by hand** — `dbcore.next_ref_id(conn)` is the rule" | CLAUDE.md:311 | authority: dbcore | live
  2. also Co1-NN | "if not re.match(r"^(REF-\d{5}|Co1-\d{2,3})$", v)" | schemas/evidence_source.py:89 | authority: none | retired-live
- self-flagged: no
- confusion risk: low | the model admits an id the high-water mark never mints.
- confidence: medium

### TOKEN: ledger
- type: homonym
- senses:
  1. owner-ruling ledger | "the later live owner statement wins (rule 0), recorded in the ledger." | .claude/skills/run-pipeline/SKILL.md:38 (also CLAUDE.md:388 "ledger entry of that date") | authority: references/project-standards.md | live
  2. harness WebSearch/WebFetch log | "reads the WebSearch/WebFetch ledger the harness hook wrote" | .claude/commands/batch-done.md:25-26 | authority: hook | live
  3. scan ledger view | "The ledger alone says whether a pair is still blocked." | .claude/skills/run-pipeline/SKILL.md:169-170 (`v_scan_ledger`) | authority: schema | live
- self-flagged: no
- confusion risk: medium | run-pipeline uses all three within 140 lines, unqualified.
- confidence: high

### TOKEN: pair
- type: homonym
- senses:
  1. language × jurisdiction | "a jurisdiction **with its associated language**, a `lang_jur_map` row" | .claude/skills/run-pipeline/SKILL.md:44-45 | authority: OR-8 | live
  2. source × parameter | "list every pair owed for it (`scripts/audit/scan_debt.py --reread`)" | .claude/skills/run-pipeline/SKILL.md:216-217 | authority: v_scan_ledger | live
  3. jurisdiction × standard | "one YAML entry per jurisdiction-standard pair." | .claude/skills/jurisdiction-tracker/SKILL.md:16 | authority: none | live
  4. parameter pair in a cluster | "Per pair (per program) give one verdict" | .claude/skills/connection-discovery/SKILL.md:51 | authority: DR-2026-07-20 | live
  5. evidence_type × scope | "Raises TierDerivationError when the pair is not in the ratified map" | schemas/tier_derivation.py:88 | authority: schema | live
- self-flagged: no
- confusion risk: medium | "the pair stays owed" is a source × parameter pair; "pairs_unsearched" is language × jurisdiction; both in §2–3 of run-pipeline.
- confidence: high

### TOKEN: scope
- type: key-collision
- senses:
  1. research scope | "What is owed has one home, the view `v_research_scope`" | .claude/skills/run-pipeline/SKILL.md:50 | authority: migration 123 | live
  2. tier discriminator | "`scope` only does disambiguation work for the two evidence types that span more than one tier" | schemas/tier_derivation.py:10-11 | authority: schema | live
  3. reading extent | "`record-scan --mode catalogue --text-scope …`" | .claude/skills/run-pipeline/SKILL.md:209 | authority: source_scans.text_scope CHECK | live
  4. search target | "takes no `--target-tier`, `--target-evidence-type` or `--target-scope`" | .claude/skills/run-pipeline/SKILL.md:370-371 | authority: search_executions | live
  5. ALL as scope marker | "`ALL` (a scope marker, not a population)" | .claude/skills/cross-population-conflict-mapper/SKILL.md:21 | authority: none | live
- self-flagged: no
- confusion risk: medium | `--target-scope` could be read as research scope or tier scope.
- confidence: medium

### TOKEN: jurisdiction set ("in scope")
- type: scope-drift
- senses:
  1. 46 | "**Axis 2 — Jurisdiction (46):**" | .claude/skills/multilingual-research/SKILL.md:37 | authority: CO-0005 | superseded (OR-8 note at :30)
  2. 24 | "Jurisdiction codes: jurisdiction-tracker §4.7.3 (24 canonical + meta-codes)." | schemas/enums.py:10 (also :234 "all 24 jurisdictions") | authority: none | retired-live
  3. 17 named | "## Jurisdictions in scope (§4.7.3)" (17 listed) | .claude/skills/jurisdiction-tracker/SKILL.md:30-31 | authority: none | live
  4. live registry / owed set | "one row per in-scope jurisdiction (the jurisdictions of `v_research_scope`)" | .claude/skills/run-pipeline/SKILL.md:431 | authority: v_research_scope | live (`base_jurisdictions` holds 37 rows today: `SELECT count(*) FROM base_jurisdictions`)
- self-flagged: partly — multilingual:30.
- confusion risk: medium | enums cites a §4.7.3 count the cited section contradicts.
- confidence: high

### TOKEN: anchor   (variants: anchoring, NON-ANCHORING, anchor source)
- type: homonym
- senses:
  1. the running-session pointer | "`scratchpad/CURRENT` is the anchor for the running session" | CLAUDE.md:425 | authority: none | live
  2. full-strength evidential support | "walled off from full-strength anchoring" | CLAUDE.md:367-368 | authority: tier-system §8 | live
  3. a confirmed source mined outward | "Citation mining of every confirmed T1–T3 anchor" | .claude/skills/run-pipeline/SKILL.md:143 | authority: R2 | live
  4. contract field | "anchor: str" (class Stage) | schemas/pipeline_contract.py:42 | authority: pipeline-contract.yaml | live
- self-flagged: no
- confusion risk: low | sense 3 (any T1–T3 source) differs from sense 2 (anchoring tiers exclude T3).
- confidence: medium

### TOKEN: verdict
- type: key-collision
- senses:
  1. adversarial finding | "`verdict` is `SUSTAINED` … `SURVIVED` … `NOT-ATTACKED` … or `WITHHELD-FOR-OWNER`" | .claude/agents/antagonist.md:93-100 | authority: adversarial_findings.verdict CHECK | live
  2. attestation | ""verdict": { "enum": ["CLEAN","DEVIATION-LOGGED","NON-COMPLIANT","REVERT"] }" | schemas/attestation.schema.json:52 | authority: schema | live
  3. determination objection | "with `--verdict QUESTION` (no source, no tier) it records an objection" | .claude/skills/run-pipeline/SKILL.md:408 | authority: writer | live
  4. untyped pair judgment | "give one verdict, in words, because no column holds a verdict" | .claude/skills/connection-discovery/SKILL.md:51-52 | authority: none | live
- self-flagged: no
- confusion risk: low | each verb carries its own; seed token, slice adds senses 2–4.
- confidence: high

### TOKEN: status (gap, decision, connection)
- type: key-collision + retired-live
- senses:
  1. gap closure values in skill | "status field is CLOSED / CLOSED-RESOLVED / CLOSED-DELETED / CLOSED-NOTED." | .claude/skills/session-consolidator/SKILL.md:41 | authority: none | retired-live
  2. other gap values | "`CLOSED-SYNC` … `CLOSED-FALSE-POSITIVE`" | skills/adversarial-research_SKILL.md:25-26 | authority: none | retired-live
  3. live gap values | (no CHECK) live rows: CLOSED-DECIDED, CLOSED-DUPLICATE, CLOSED-FIXED, OPEN (`SELECT status, count(*) FROM gaps GROUP BY 1`) | DB | live
  4. decisions and conflicts share one CHECK vocabulary | conflicts.status and decisions.status both read ACTIVE…UNRESOLVED (`dbcore.check_values`) | DB | live
- self-flagged: no
- confusion risk: medium | gaps.status has no CHECK, so skills teach values the DB never holds.
- confidence: high

### TOKEN: verified / VERIFIED
- type: key-collision
- senses:
  1. source standing | "VERIFIED means the source document itself was obtained and the metadata recorded was read from it" | schemas/enums.py:189-190 | authority: D-0157 | live
  2. extraction status | "`--extraction-status verified` without a full-scope covering reading (OR-11a)" | .claude/skills/run-pipeline/SKILL.md:314 | authority: source_value_extractions CHECK | live
  3. retired suffixed values still cited | "has_unverified_sources: bool = False  # Any UNVERIFIED-1 sources in basis" | schemas/evidence_state.py:182 | authority: none | retired-live
- self-flagged: yes — gap-driven-mining:198-214 (D-0157 translation note).
- confusion risk: medium | a "verified" extraction on an UNVERIFIED source is refused; the two words share a token.
- confidence: high

### TOKEN: pass
- type: homonym
- senses:
  1. adversarial pass (numbered, held open) | "**Never run it on pass 1:**" | .claude/commands/adversarial.md:58 | authority: owner 2026-09-27 | live
  2. a mining run | "a pass was *logged*, never that it happened" | .claude/skills/citation-miner/SKILL.md:72-73 | authority: owner 2026-09-18 | live
  3. a reading phase | "The open pass of a `full` reading records the source's clauses" | .claude/skills/run-pipeline/SKILL.md:220 | authority: none | live
  4. a style-check round | "**Passes:** 2. Pass 1: flag. Pass 2: rewrite flagged items." | .claude/skills/prose-style-checker/SKILL.md:19 | authority: none | live
  5. a recheck sub-pass | "pass_id … 2.2 / 2.3 / 2.4 / 2.5 / 2.6" | schemas/doctrine_recheck.py:44 | authority: A13 | live
- self-flagged: no
- confusion risk: low | context mostly disambiguates; "pass 1" vs "Pass 1" is the sharp case.
- confidence: medium

### TOKEN: attestation
- type: homonym
- senses:
  1. synthesis-path adherence file | "needs `attestations/<slug>.json` against `schemas/attestation.schema.json`" | CLAUDE.md:93-94 | authority: rule 2 | live
  2. alias evidence column | "it writes `attestation`, `other_source` unless `--attestation instrument`" | .claude/skills/run-pipeline/SKILL.md:68-69 | authority: term_aliases | live
  3. Co-1 verification artefact | "For a Co-1 source the artefact is the attestation (DR section 3.1)" | schemas/enums.py:191-192 | authority: D-0157 | live
- self-flagged: no
- confusion risk: medium | "co1-attestation" is a verification method; a reader may look for it under attestations/.
- confidence: high

### TOKEN: doctrine_sha / [DOCTRINE: sha]
- type: retired-live
- senses:
  1. required attestation field | ""required": [ "schema_version", "session", "artifact", "doctrine_sha", …" | schemas/attestation.schema.json:6 | authority: schema | live
  2. abolished token | "(The `[DOCTRINE: <sha>]` token was ABOLISHED 2026-08-19 by OD-10 item 4; do not add it.)" | skills/integrity-protocol_SKILL.md:31 | authority: OD-10 | retired
- self-flagged: yes (integrity-protocol)
- confusion risk: low | the inline token is gone, the schema field remains; a reader may think both are abolished.
- confidence: medium

### TOKEN: category
- type: homonym
- senses:
  1. gap category code | "`add-gap --category CR --priority P3`" | .claude/skills/connection-discovery/SKILL.md:91 | authority: gaps.category CHECK | live
  2. named cluster of parameters | "("category" is now a named cluster of parameters)"; "what a letter-category was" | .claude/skills/connection-discovery/SKILL.md:46, :49-50 | authority: DR-2026-07-20 | live
  3. Part II population category codes | "tag with declared Part II category codes." | .claude/skills/content-gap-analyzer/SKILL.md:21 | authority: none | retired-live
- self-flagged: yes — connection-discovery:49-50.
- confusion risk: low | seed token; slice adds sense 3.
- confidence: medium

### TOKEN: confidence
- type: key-collision
- senses:
  1. connections.confidence (HIGH, MODERATE) | "Confidence is `connections.confidence`, read from the column's own CHECK" | .claude/skills/connection-discovery/SKILL.md:88 | authority: CHECK | live
  2. FDR extraction (HIGH, MODERATE, LOW) | "confidence: "{HIGH | MODERATE | LOW}"" | .claude/skills/functional-deficit-researcher/SKILL.md:164 | authority: none | live
  3. numerical interval on a gap | "confidence_interval = '60-80%'" | skills/adversarial-research_SKILL.md:73 | authority: DR-2026-05-09 | live
- self-flagged: no
- confusion risk: low | seed token; LOW is admissible in one and refused in the other.
- confidence: medium

### TOKEN: proxy / PROXY
- type: homonym
- senses:
  1. population-match grade | "children, general population, no participants are PROXY" | .claude/skills/run-pipeline/SKILL.md:335 | authority: match_grade CHECK | live
  2. inference basis of a determination | "the engine writes a proxy determination (`rests_on_proxy_inference` 1" | .claude/skills/run-pipeline/SKILL.md:403 | authority: engine | live
- self-flagged: no
- confusion risk: low | different objects, same word, same file.
- confidence: medium

### TOKEN: code
- type: homonym
- senses:
  1. regulatory code (T4–T6 source) | "*When you record a value from a code (a tier 4 to 6 source), give it its lens" | .claude/skills/run-pipeline/SKILL.md:254-255 | authority: none | live
  2. lens code | "**A cell** is a parameter × the lens codes given" | .claude/skills/run-pipeline/SKILL.md:382 | authority: schema | live
  3. evidence_type value | "national_fw -> 5   code -> 6" | schemas/tier_derivation.py:31 | authority: schema | live
  4. evidence grain | "GRAIN_CODE = "code"  # standards / code floor" | schemas/directness.py:71 | authority: D-D | live
- self-flagged: no
- confusion risk: medium | "a code value's lens" (a value from a building code) and "a lens code" sit 130 lines apart.
- confidence: medium

### TOKEN: ALL
- type: key-collision
- senses:
  1. scope marker, refused as a population | "`ALL` (a scope marker, not a population)" | .claude/skills/cross-population-conflict-mapper/SKILL.md:21 | authority: writer | live
  2. universal applicability | "ALL: universal applicability (legacy migration default)." | schemas/enums.py:482 | authority: none | retired-live
  3. all design stages / project types | "ALL = "all"  # Applies at all stages" | schemas/enums.py:273, :286 | authority: none | live
  4. umbrella in coverage | "| {"ALL"}" (treated as an umbrella identity) | .claude/commands/batch-done.md:111 | authority: none | live
- self-flagged: no
- confusion risk: low | run-pipeline:294 "Never `ALL`" while batch-done counts ALL-filed figures.
- confidence: medium

### TOKEN: catalogue
- type: homonym
- senses:
  1. the base stage's registries | "The catalogue every source is read against" | .claude/skills/run-pipeline/SKILL.md:62 | authority: none | live
  2. reading mode | "`record-scan --mode catalogue`" | .claude/skills/run-pipeline/SKILL.md:209 | authority: writer | live
  3. misuse-vector list | "MisuseVectorCatalog: the top-level catalogue" | schemas/adversarial_use.py:6 | authority: A10 | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: version
- type: key-collision
- senses:
  1. schema version | "`PRAGMA user_version` is the schema version." | CLAUDE.md:278 | authority: DB | live
  2. guidebook release | "version_tag: str  # canonical form: vMAJOR.MINOR" | schemas/temporal.py:145 | authority: A9 | live
  3. contract version | "version: int" | schemas/pipeline_contract.py:63 | authority: schema | live
  4. closure definition | "downgrade to v1 closure" | .claude/skills/supersession-audit/SKILL.md:206 | authority: DR-2026-05-24 | live
  5. catalogue version at a reading | "A scan row records that a reading happened at a catalogue version" | .claude/skills/run-pipeline/SKILL.md:224 | authority: none | live
- self-flagged: no
- confusion risk: low
- confidence: medium

---

## Examined, one stable meaning
spine stage ids; parameter (as base_parameters row, within this slice); observation / observe-term; adjudication outcome NAMES-EXISTING/NAMES-NEW/NOT-OURS; extraction; figure_role (four values); comparator; relation / extraction_relations; condition_on; governing / conditioning / excluded (role); gap (as gaps row); GAP-NNN; CON-NNNN; CONF-NNNN; REF-NNNNN (within db.py usage); match_grade EXACT/PARTIAL/PROXY/MISMATCH; absence_class; text_scope; verification_disposition; Co1Provenance; Co1SourceType; SURVIVED/SUSTAINED/NOT-ATTACKED/WITHHELD-FOR-OWNER; L1–L8/S1–S4 lens ids; CURRENT; sessions/LATEST; preflight; selftest; scratch DB; write path; UNWRITABLE; translation / record-translation / review-translation; lang_jur_map; bucket member; harm_finding; deferred_reason (column); NULL-RESULT; Depth-1; Opus-class floor; grain; directness; conditioning; contested (direction value); retire-* verbs.

## Undefined in slice
item-specification-writer (functional-deficit-researcher:7, :189); connection-scout (functional-deficit-researcher:205; session-consolidator:59, superseded by connection-discovery per D-0146); evidence-marker (evidence-auditor:14); haiku-chunker (prose-style-checker:18; citation-verifier:13); ISW (evidence-auditor:103; multilingual-research:412); BPC (expanded only by the file name at functional-deficit-researcher:210); PI (Project Instructions; never expanded in multilingual-research, gap-driven-mining); Universal Mode / Person-Mode handoff (cross-population-conflict-mapper:94); DAR (voice-style); Part II / Part III / Vol II (content-gap-analyzer); OR-, OD-, OI-, OW-, D-, CO-, A- identifier series (used throughout, never glossed); carry-only (batch-done:5 glosses it inline, nothing else does); program (connection-discovery:51-53); richness threshold (enums.py:142); "thin" (tier-system leaves it unruled; skills use "THIN" as a search status and "thin base (<3 studies)"); Phase 2B–3, Phase 5, Phase B/E, Phase 1-C (cross-population, citation-verifier, tier_derivation, session-consolidator).

## Not read
None. Every file in the slice was read in full. The 17 mirrored files under skills/ were confirmed byte-identical to .claude/skills/*/SKILL.md with `cmp` rather than read twice.
