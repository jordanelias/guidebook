# merge-F2 — evidence and weighing words

Family F2 of the merge (`GLOSSARY-SPEC.md`). Merger session `session_2026-12-07-glossary-conflicting-terms-sweep`, written 2026-12-07.
Inputs read: the nine slice reports (every block whose heading carries an F2 token or variant, extracted by heading and read in full), `PROTOCOL.md`, `GLOSSARY-SPEC.md`, `token-index.tsv`, the eleven "Owner statement 2026-12-07" entries of `references/project-standards.md` (first to eleventh; the tenth and eleventh arrived mid-merge and are applied), `CLAUDE.md`, `governance/tier-system.md` §§1, 3, 5, 8, `schemas/tier_derivation.py`, and the live schema (read-only, `PRAGMA user_version` 169 at the time of reading; re-derive).
Count of merged register blocks: `grep -c '^### ' scratchpad/session_2026-12-07-glossary-conflicting-terms-sweep/sweep/merge-F2.md` (Part 1 and Part 2 together; Part 1 alone: `awk '/^# Part 2/{exit} /^### /' <this file> | wc -l`).

Conventions. `PS` = `references/project-standards.md`. Slice ids: s1, s2a, s2b, s3a, s3b, s3c, s4a, s4b, s5. Each sense: `label | quote | file:line | slice | live|retired|superseded`. "Re-verified" means `git grep -n -F`, `grep -n -F` or a read-only query was run in this merge and the line matched. Where the slice cited a line I did not re-run, the citation is carried as the slice gave it and marked `(slice)`.

Applied owner statements (2026-12-07): **ninth** (tier = a level in a hierarchy, by default the evidence ladder; other rankings qualified; [OPEN] on design-mode "Tier 0/1/2" kept open); **tenth** (the unit a determination is keyed on is a parameter-by-lens; "cell" for it is stale), read through the **thirteenth** (bare "lens" is not a name: "reader-lens" is who is reading, "disability-lens" is identity, access need or ICF code; the unit is written **parameter-by-disability-lens**, the entry's [ASSUMPTION], unratified; the adversarial and render senses of "lens" are unnamed, the entry's [OPEN]); **eleventh** (name a relationship by the two names joined with a hyphen; recommendations propose a hyphenated term first); **eighth** (cell = table cell). The first to seventh bear on F2 only through parameter and provision (F1).

---

# Part 1 — REGISTER

### tier
- type: homonym + scope-drift + retired-live
- senses:
  1. evidence ladder | "The Guidebook's evidence tiers run T1–T6 with two parallel community-knowledge tracks (Co-1, Co-2)" | governance/tier-system.md:11 | s2a, s3a, s4b, s1 | live (re-verified)
  2. ladder level defined by claim kind | "Tier number reflects what kind of claim a source can anchor, not how good the source is." | governance/tier-system.md:11 | s2a | live (re-verified)
  3. ladder level defined as "clinical-evidence position" | "**`tier`** (integer, 1–6): the clinical-evidence position." | governance/evidence-methodology.md:49 | s2a | live, older definition (re-verified)
  4. tier computed, not judged | "OD-70: type and scope judged, tier computed" | PS:7755 | s3c | live (re-verified; entry "Owner answers 2026-11-17 — OD-68 … OD-70")
  5. tier computed from type and scope in code | "tier becomes a function of evidence_type and a `scope` discriminator rather than a free integer." | schemas/tier_derivation.py:7-8 | s1 | live (re-verified)
  6. "orthogonal" to evidence_type | "`tier` and `evidence_type` are as named and are **orthogonal** — a tier is not a" | .claude/skills/bibliography-compiler/SKILL.md:43 | s1 | live, contradicts 4–5 (re-verified)
  7. tier as a judgment verdict | "delivers a verdict on an evidence item for what tier of evidence hierarchy it belongs to" | ON:89 (s3c's thought-document) | s3c | superseded by OD-70 (slice)
  8. retired ladder (T2 = NGO/DPO, T3 = SR) | "| 2 | NGO/DPO guidelines | 5 years |" | governance/time-model.md:118 | s2a | retired-live (re-verified); also .claude/skills/multilingual-research/SKILL.md:428 (re-verified), decisions/DR-2026-05-24-best-practice-supersession-protocol.md:50 (re-verified), decisions/DR-2026-08-01-research-contract-single-source.md:59 (re-verified), governance/research-contract.yaml:69-71 (re-verified), schemas/temporal.py:410 `(3, "sr_meta")` (re-verified)
  9. legacy auditor ladder (Tier 4 = SR) | "`[Tier 4]` = systematic review / meta-analysis. That mapping is **superseded**." | governance/tier-system.md:85 | s2a | superseded
  10. design mode Tier 0/1/2 (Universal/Population/Person) | "Universal Mode = code; Tier 1 = evidence; Tier 2 = OT-assessed" | governance/legal-regulatory.md:53 | s2a, s3c, s4b, s1 | retired-live under Item V (DR-2026-07-12-evidence-architecture-unification.md:78, re-verified) and `schemas/enums.py:256` (re-verified); still live in DB decision D-0003, status ACTIVE (re-verified by query: summary "Three-Tier Design Hierarchy governs all specifications"); governance/population-taxonomy.md:143, governance/evidence-methodology.md:406, .claude/skills/cross-population-conflict-mapper/SKILL.md:10, skills/voice-style_SKILL.md:228, architecture/schema-reconciliation.md:339 (all re-verified); s3a PS:204 (slice). **[OPEN] in the ninth entry; not answered here.**
  11. model capability class | "**A tier names a class, never a version.**" | governance/decision-protocol.md:144 | s2a, s4b, s3a, s4a, s1 | live (re-verified)
  12. Co-1 attribution obligation level | "**Tier 1 obligation — All cited Co-1 sources.**" | governance/co1-operational.md:210 | s2a | live (re-verified)
  13. jurisdiction priority band (P1–P3) / "tiers 1 and 2 countries" | "Please focus on the tiers 1 and 2 countries" | PS:4295 | s3b, s2a | superseded by OD-04 (slice)
  14. jurisdiction onboarding cohort | "Tier A: IN/ZA/MX/CL/CR/ID/BD/NG/PH/EG; Tier B: KE/TH/…" | .claude/skills/multilingual-research/SKILL.md:38 | s1 | live (re-verified)
  15. ICF spatial-dependency band; `TIER-0-CANDIDATE` | "**Tier A — High spatial dependency (always in scope):**" | .claude/skills/functional-deficit-researcher/SKILL.md:44, :205 | s1 | live (slice)
  16. economics source hierarchy E-1…E-7 | "| Tier | Source type | Use for |" | .claude/skills/economics-researcher/SKILL.md:41 | s1 | live (re-verified)
  17. "tiers of provision" (prose rungs) | "where multiple tiers of provision exist, sequence as: **Ideal → Best Practice → Acceptable → Minimum**" | .claude/skills/prose-style-checker/SKILL.md:52-53 | s1 | retired-live (see best practice)
  18. armature validation tier A/B/C | "Tier A validation only**, with Tier B (clinical specialist) and Tier C (PWLE/DPO" | decisions/DR-2026-07-12-website-architecture-lock.md:29 | s4b | live in record (re-verified)
  19. cull-priority / placeholder-review tiers | "The Tier-1 retirement batch"; "Tier C executed 2026-05-02; Tier A/B pending" | decisions/DR-2026-08-14-tier-1-retirement-batch.md:1; governance/migration-survival.md:134 | s4b, s2b | spent
  20. delegation tiers | "Five categories, three delegation tiers, capture protocol" | governance/decision-protocol.md:187 | s2a | live (slice)
  21. website parser build tiers T1–T5 | "| **T1 (reference)** |" | architecture/schema-reconciliation.md:275 | s4a | historical (slice)
  22. weighting tier 3/2/1 | "tiered weighting (3/2/1)" | architecture/storage-derivation.md:72 | s4a | historical (slice)
  23. code-minimum = Tier 6 flag | "is_code_minimum  INTEGER DEFAULT 1,      -- 1 = code minimum (Tier 6)" | architecture/d0139-amendment-1.md:153 | s4a | unmarked (re-verified)
  24. "above" direction | "(a source of tier 4 or above)" | scripts/db.py:1697 (also :3084) | s5 | live (re-verified): "above" = numerically higher = weaker, opposite to the ladder image ("INVERT THE LADDER", db.py:10840, slice)
  25. other tier columns (schema): `case_studies.evidence_quality_tier` CHECK 1–3 (a three-level ladder, not the evidence ladder); `source_locators.tier_claimed` TEXT with no CHECK, live values include `'Co-2'`, `'Co-1/3'`, `'Tier 3'`, `'INT'`, `'NO'` (read-only query, this merge); `search_candidates.tier_guess`, `search_executions.target_tier`, `determination_gates.trigger_tier`, `economics_entries.evidence_tier`, `supersession_check.anchor_tier` all CHECK 1–6 (evidence ladder) | not in any slice | new evidence
- governing sense: **a level of the evidence ladder** (T1–T6 with Co-1 and Co-2 beside it) when unqualified; computed from judged `evidence_type` and `scope`. Authority: Owner statement 2026-12-07 (ninth); OD-70 (PS:7755); ladder held in `governance/tier-system.md` §1; computation `schemas/tier_derivation.py` `derive_tier`.
- stale carriers: sense 3 (governance/evidence-methodology.md:49; slice also governance/pre-stage-a-decisions.md:42); sense 6 (.claude/skills/bibliography-compiler/SKILL.md:43 and its mirror); sense 8 (all files listed); sense 10 (all files listed; D-0003 row); sense 23 (architecture/d0139-amendment-1.md:153); sense 25 `source_locators.tier_claimed` (a free-text tier with values outside the ladder: a joined-cell and vocabulary defect, for F3).
- pointers: `T-NNN`, `T-n`, `[T1]–[T8]` held tensions, throughlines → **F4** (id spaces). `tier_weights`, `weighting_profile` → **F3**.

### T2 / Tier 2 (membership)
- type: scope-drift + key-collision
- senses:
  1. CLAUDE.md gloss | "**T2** synthesis" | CLAUDE.md:366 | s1 | live (re-verified)
  2. two streams: SR/meta-analysis and named-organisation evidence-based standards (`sr_meta`, national `standard_eb`, occasionally `co2`) | "Two streams: (a) systematic reviews / meta-analyses; (b) named-organisation evidence-based standards" | governance/tier-system.md:17 | s2a, s3a | live (read)
  3. code | "standard_eb:  national -> Tier 2" | schemas/tier_derivation.py:21-23 | s1 | live (re-verified)
  4. retired: disability-led NGO/DPO guidance | "| 2 | Disability-led NGO / DPO / advocacy guidelines |" | .claude/skills/multilingual-research/SKILL.md:428 | s1, s2b, s4b | retired-live (re-verified); governance/research-contract.yaml:69-71 ("Tier 2 in this pass means disability-led NGO/advocacy publication", injected into every session; re-verified); decisions/DR-2026-08-01-research-contract-single-source.md:59 (re-verified); governance/time-model.md:118 (re-verified)
  5. a review event | "(added after the T2 review)" | skills/adversarial-research_SKILL.md:173-174 | s1 | live (slice)
  6. a command id | "Count them with T2 in `workplan/2026-09-16-infrastructure-remediation-brief.md` §10.1" | CLAUDE.md:146 | s1 | live → F4
- governing sense: T2 is whatever `derive_tier` returns 2 for (sr_meta; national standard_eb; co2 sits beside it as Co-2). Authority: OD-70; `schemas/tier_derivation.py`; `governance/tier-system.md` §1. CLAUDE.md's "synthesis" is a gloss compatible with §1 (both streams are syntheses) and is not a conflict.
- stale carriers: sense 4 files; `schemas/enums.py:127` comment "International standards with evidence basis" (re-verified), which omits the national stream that is T2.

### T3 / Tier 3 (membership)
- type: scope-drift
- senses:
  1. CLAUDE.md gloss | "**T3** grey primary" | CLAUDE.md:367 | s1 | live (re-verified): narrower than the ladder
  2. lower-control clinical plus grey primary | "Clinical primary research at lower control level (…) plus grey-literature primary research" | governance/tier-system.md:19 (read) ; schemas/enums.py:38-40 (slice) | s1 | live
  3. code | `clinical` + `lower_control` → 3; `grey` → 3 | schemas/tier_derivation.py:18-19, :31 | — | live (read)
  4. retired: systematic reviews | "| 3 | Systematic reviews and meta-analyses |" | .claude/skills/multilingual-research/SKILL.md:432 | s1 | retired-live (slice); governance/time-model.md:120 (slice)
  5. code key on a pair the ladder cannot produce | `(3, "sr_meta"): 5,` | schemas/temporal.py:410 | s1 | retired-live in code (re-verified)
- governing sense: as `derive_tier` and tier-system §1 (sense 2). Authority: OD-70; tier-system §1.
- stale carriers: CLAUDE.md:367 (gloss omits lower-control clinical; correction waits for the glossary pointer, not made here); sense 4 files; schemas/temporal.py:410; `schemas/enums.py:123` comment "OT intervention-tested research" for `clinical` (re-verified; tier_derivation.py:14-17 admits high-control non-OT research at T1).

### standard_eb / clinical (evidence_type definitions)
- type: scope-drift
- senses: (1) `standard_eb` = international only, schemas/enums.py:127 (re-verified); (2) `standard_eb` national → T2, international → T4, schemas/tier_derivation.py:21-25 (re-verified); (3) both in one skill, .claude/skills/supersession-audit/SKILL.md:93, :122 (slice); (4) `clinical` = OT only, schemas/enums.py:123 (re-verified) vs tier_derivation.py:14-17. s1.
- governing sense: `schemas/tier_derivation.py` (OD-70 computes the tier from these). Vocabulary of `evidence_type`: no CHECK on `evidence_sources.evidence_type` (read-only query); the vocabulary lives in `schemas.enums.EvidenceType` and `VALID_SCOPES_BY_TYPE`. Register only (F3 owns the column).
- stale carriers: schemas/enums.py:123, :127.

### marker (and the glyphs ● ◐ ○ ⚠; band, weak band, strength band, evidence marker)
- type: scope-drift + retired-live + homonym
- governing sense: the owner's table of 2026-11-14, held in **`governance/tier-system.md` §5** and restated in **`CLAUDE.md` §6**; not restated here. Authority: ledger entries "Owner answers 2026-11-14 (fourteenth set)" (OD-57, OD-59; PS:7298), "Owner answers 2026-11-14 (fifteenth set)" (OD-64; PS:7394), "Owner correction 2026-11-14 (last) — the warning triangle replaces the circle for a value from a grey or unverified source" (PS:7050), "Owner answer 2026-11-14 (last) — Co-1 and Co-2 take the full circle" (PS:6986). Schema: `specifications.marker` CHECK (four glyphs; `regulatory_stratum_only = 0 OR marker <> '●'`; marker present iff state is `stated` or `provisional`) — read-only query. Engine: `schemas/tier_derivation.py` `band()` docstring now implements the §5 table (read).
- senses carrying ANOTHER mapping (each a stale carrier; all re-verified unless marked):
  1. ● confirmed / ◐ policy-standards / ○ grey-thin-unverified | governance/mission-and-epistemics.md:136 | s2a, s3c | retired-live
  2. same gloss | governance/owner-browser.yaml:810 ("A regulation-only determination reads ○ (grey, thin or unverified)") | s2b | retired-live. (governance/owner-browser.yaml:111, cited by s2b and s3c, no longer carries it: the block at :100-114 now points at CLAUDE.md; re-read this merge.)
  3. strength words ◐ partial / ○ weak, ○ including code-agreed values | governance/grounds.md:61-62 | s2a | retired-live
  4. every `regulatory_stratum_only` value at ○ even with T4/T5 | governance/evidence-architecture.md:82 | s2a | superseded by tier-system §5 and §8 ("a cell resting on T4 alone takes `◐`", tier-system.md:107)
  5. ◐ = T4/T5, ● includes T3-clinical, ○ = grey/thin/code-floor/unverified; UNVERIFIED → ○ | .claude/skills/evidence-auditor/SKILL.md:45, :46, :47, :55 and its byte-identical mirror skills/evidence-auditor_SKILL.md (cmp: same) | s1, s3c | retired-live
  6. UNVERIFIED shown ○ | .claude/skills/run-pipeline/SKILL.md:162-163, :202 | s1 | retired-live (§5 gives ⚠)
  7. T4–T6-only at "the weak band ○" | .claude/skills/run-pipeline/SKILL.md:400 | s1 | superseded (T4-only takes ◐)
  8. three circles, no ⚠ | .claude/skills/cross-population-conflict-mapper/SKILL.md:166 | s1 | retired-live
  9. banner "○ grey, thin or unverified (`CLAUDE.md` §6)" | architecture/navigation-modes.md:3; architecture/page-templates.md:3 | s4a | conflicts with the CLAUDE.md §6 it cites
  10. marker = cell state (● stated, ◐ provisional, ○ pending) | architecture/navigation-modes.md:301 (superseded by its banner); architecture/schema-reconciliation.md:56 (no banner) | s4a | superseded / unresolved
  11. "two-marker" vs "three-marker" (now four glyphs) | governance/retired-vocabulary.yaml:992-995 | s2b | superseded wording
  12. the engine-lag sentence | "Until T-117 lands, `schemas/tier_derivation.py` `band()` and the `specifications.marker` CHECK implement the earlier table" | governance/tier-system.md:81 | s2a | **itself stale** (new evidence): `band()` now returns PARTIAL for T3 and T4 and WEAK for T5 and T6, and the CHECK admits ⚠.
  13. superseded ledger entries (frozen history, not carriers): PS:3196 (2026-09-13 band table), PS:4544 (2026-10-21 ○ widened to unverified), PS:3947 (1979 grey → ○), PS:6677 (pre-owner table) | s3a, s3b, s3c | superseded
- homonyms of "marker" and of the glyphs (different referents, not mappings):
  14. display text marker `[BEST-PRACTICE-PENDING]` | governance/evidence-methodology.md:166 | s2a | live (slice)
  15. build-state annotation | governance/evidence-architecture.md:122 | s2a | live (slice)
  16. lived-experience provenance markers | governance/grounds.md:160 | s2a | live (slice)
  17. glyphs for jurisdiction presence (● present · ○ no requirement · ◌ not searched) | architecture/page-templates.md:145 | s4a | superseded in part
  18. "No ● or ○ marker" for pedagogy citations | governance/evidence-methodology.md:381 | s2a | two-glyph wording, low
  19. "band": a marker circle by function (`band()`), a determination's strength level ("weak band"), and ○ itself ("weak band", evidence-auditor:47) | s1, s3a, s3b | synonym-split; `v_best_practice.strength_band` (PS:3331, slice) — note the live view `v_best_practice` is `SELECT * FROM specifications WHERE state IN ('stated','provisional') AND retired_at IS NULL` (query); it has no computed band column of its own.
- stale carriers: senses 1–12 above (files and lines as given).

### Co-1
- type: scope-drift + homonym
- senses:
  1. a ladder level beside T1, co-primary | "**Co-1** lived experience / participatory design, **co-primary with T1** under CRPD Art 4.3" | CLAUDE.md:365-366 | s1 | live (re-verified)
  2. an evidence tier | "Co-1 is the evidence tier that the Evidence Hierarchy designates as **co-primary with Tier 1 OT-intervention clinical research**" | governance/co1-operational.md:29 | s2a | live (re-verified)
  3. not a tier: an evidence_type stored at tier 1 | "Co-1 is not a tier — it's an evidence_type with tier=1 (co-primary)." | schemas/base.py:67 ; "Co-1 and Co-2 are evidence_types, not tiers." schemas/enums.py:29 | s1 | live (re-verified)
  4. co-primary, not identical | "Co-1 is *co-primary with* Tier 1, not *identical to* Tier 1." | governance/evidence-methodology.md:52 | s2a | live (re-verified)
  5. a value a tier argument takes | "Classify by evidence tier (1–6, Co-1, Co-2)" | .claude/skills/citation-verifier/SKILL.md:54 | s1 | live (re-verified); tier is computed (OD-70), so a hand-classified tier is stale
  6. Co-1 counted as Tier 1 | "Tier 1 Co-1 entries (verification complete)" | governance/migration-survival.md:174 | s2b | superseded (re-verified)
  7. membership by venue: disability-led publication | "Disability-led lived-experience publications — DPOs, named-org Deaf / blind / wheelchair-user / mental-health / autism-organisation outputs" | governance/tier-system.md:16 | s2a | live (read)
  8. membership by methodological grounding | "Co-1 requires methodological grounding: peer review, organizational accountability, or scholarly authorship." | governance/co1-operational.md:52 (slice; line 52 re-read, text present on that line's paragraph) | s2a | live
  9. membership by named co-production | D-0178 outcome: "a Co-1 tier is unwarranted-pending unless co1_provenance NAMES the co-production. 'published_corpus' is not a co-production warrant." (DB `decisions`, ADOPTED 2026-08-31; query); "It names the co-production" governance/co1-operational.md:138 (re-verified) | s2a | live
  10. "engaged through the published corpus only" | governance/mission-and-epistemics.md:159 | s2a | live, read against 9
  11. collaborators (people) | "| ENT-15 | **Co-1 Collaborator** | Deferred | Post-launch |" | governance/conceptual-model.md:43 | s2a | live (deferred)
  12. a research pass | "A BPC entry is PROVISIONAL until the Co-1 pass covers ≥9 languages." | governance/jurisdiction-philosophy.md:63 | s2a | superseded (OD-13)
  13. co-production: (a) the Co-1 warrant; (b) disabled people as co-producers of the guidebook (inoperative), governance/co1-operational.md:91; (c) a governance document shipped with code, governance/conceptual-model.md:7 (CO-0008); (d) Person-Mode OT co-design, governance/evidence-methodology.md:312 | s2a | (a) live, (b) declared inoperative, (c) superseded, (d) live
  14. `CO-` / `-co.md` prefixes = Change Order | architecture/sqlite-data-layer.md:1067, architecture/schema-spec.md:979 | s4a | historical → F4
- self-flag: "Co-1 (evidence tier) and audience-priority "disabled people" (audience class) are related but distinct. They must not be conflated." governance/co1-operational.md:184 (slice).
- governing sense: **a level of the evidence ladder beside T1** (ninth entry: "T1 to T6, with Co-1 and Co-2 beside it"), stored as `evidence_type = 'co1'`, which `derive_tier` maps to tier 1; **membership is warranted only by named co-production** (D-0178, a later owner ruling than tier-system §1's venue wording of 2026-05-25; CLAUDE.md §6 "Co-1's warrant is co-production", CLAUDE.md:373, re-verified). The co-producers are evidence and stay credited (CLAUDE.md, three things never to be got wrong, item 3).
- stale carriers: governance/tier-system.md:16 (venue as the membership test, read alone); governance/co1-operational.md:52 (grounding as the test); .claude/skills/citation-verifier/SKILL.md:54; governance/migration-survival.md:174; governance/jurisdiction-philosophy.md:63. schemas/base.py:67 and schemas/enums.py:29 are storage statements, not wrong, but read against the ninth entry they should say "stored as evidence_type co1 at tier 1".

### Co-2
- type: scope-drift
- senses: (1) "OT professional-body CPGs, co-primary with T2" governance/evidence-architecture.md:42 (re-verified); (2) "parallel to Tier 2" governance/mission-and-epistemics.md:93 (re-verified); (3) `co2` as an occupant of T2 itself, governance/tier-system.md:17 (read); (4) "clinical reasoning (Co-2)" .claude/skills/functional-deficit-researcher/SKILL.md:266 (re-verified). s2a, s1.
- governing sense: OT professional-body CPGs, a ladder level beside T2, co-primary with it. Authority: "Owner statements 2026-11-26 — … Co-2 co-primary with Tier 2" (PS:8643, quote at PS:8655 re-verified); `derive_tier` co2 → 2. The sweep that would bring every document to it (C1) was not approved (PS:8668).
- stale carriers: governance/tier-system.md:17 (co2 inside T2's own row); .claude/skills/functional-deficit-researcher/SKILL.md:266 (an author's own reasoning is not Co-2). Sense 2 is compatible wording, low.

### anchor (anchoring, NON-ANCHORING, anchor source, anchor_tier, icf_*_anchors, file_anchor)
- type: homonym
- senses:
  1. evidence grounding a determination, weighted by tier | "**Every tier can anchor a best-practice claim; the strength of the claim is weighted by the tier of its evidence.**" | governance/tier-system.md:101 (read, §8) | s4b, s3b | live
  2. full-strength anchoring walled off from T4–T6 | "walled off from full-strength anchoring" | CLAUDE.md:367-368 | s1 | live (re-verified)
  3. grain-directness outcome NON-ANCHORING vs render-anchoring | "Two distinct facts share the word "anchoring"" | governance/evidence-architecture.md:82 | s2a | live, self-flagged (re-verified)
  4. a confirmed source mined outward (citation mining seed) | "Citation mining of every confirmed T1–T3 anchor" | .claude/skills/run-pipeline/SKILL.md:143 (slice); "Why this anchor was NOT mined" scripts/db.py:1753 (slice) | s1, s3b, s4b, s5 | live
  5. source checked for supersession | `supersession_check.anchor_tier` CHECK 1–6 (query) | s5 | live
  6. ICF anchor columns of the retired `axes` layer | "`icf_b_anchors` / `icf_d_anchors`" | PS:3441 | s3a, s3b, s4b | retired with the table (no `axes` table today: query)
  7. ICD-11 block chosen for a medical disability-lens row | "anchor on the block whose title states the presentation" | PS:3043-3044 | s3a | live (slice); medical disability-lens deleted 2026-11-16, so likely spent
  8. quote anchor for a ledger pointer | "Every pointer is anchored on a quote that occurs once" | decisions/DR-2026-09-26-recurring-defect-shapes-remediation.md:51 | s4b | live (slice)
  9. `specifications.cultural_claim_anchor`; `source_value_extractions.file_anchor` | schema (query) | s2a, s5 | live
  10. the running-session pointer | "`scratchpad/CURRENT` is the anchor for the running session" | CLAUDE.md §7 | s1 | live
- governing sense for the evidence words: senses 1–2 (tier-system §8; CLAUDE.md §6). No ruling names the mining-seed sense (4), which differs in membership (mining takes any confirmed T1–T3, or T1–T2, source). → OWNER DECISION NEEDED.
- stale carriers: none wrong; the collision is between live senses 1 and 4.

### best practice (Best Practice, best-practice claim, `v_best_practice`, `best_practice_synthesis`, BPC)
- type: scope-drift + homonym + retired-live
- senses:
  1. the most accommodating value identified | "best practice is the best/most forgiving/etc of all values/approaches for a given term" | PS:6707 (also PS:6251) | s3c | live (re-verified; entry "Owner statements 2026-11-13 (eleventh set)")
  2. one definition with ideal and most accommodating | "my definition of best practice IS the same as ideal IS the same as most accommodating" | PS:6747 | s3c | live (re-verified; entry "Owner statement 2026-11-14 (later still) — best practice, ideal and most accommodating are one definition")
  3. not the most common | "best practice =/= most common or agreed upon" | PS:4821 | s3b | live (re-verified; "Owner rulings 2026-10-30 — best practice, …")
  4. code alone can be best practice, at a weaker marker | "if code documents are the only things that inform a specification, then they can be best practice...it's just going to be a weaker evidence tier" | PS:4997 | s3b | live (re-verified; "Owner statements 2026-11-06 — the pipeline skill's requirements"); Unification U6 (PS:7865)
  5. an output of the determination, not a label on an input | PS:6261 | s3b | live, recorder's reading of Q1 (re-verified)
  6. T4–T6-only rendered "best practice as currently known", flagged code-derived | governance/tier-system.md:107 | s1, s2a | live, compatible with 4
  7. name kept | "OD-62: no rename (the registered default)" | PS:8009 | — | live (re-verified)
  8. selected by the evidence hierarchy | "best practice for the guidebook is determined by the evidence hierarchy" | decisions/DR-2026-05-24-best-practice-supersession-protocol.md:12 | s4b, s3c | superseded 2026-11-19 (marked in file)
  9. only Population-Mode anchored values reach full strength | "a **Population-Mode best-practice determination** — the only kind rendered at anchoring strength" | governance/evidence-architecture.md:120 | s2a | live, partly stale against 4 (re-verified)
  10. code-only best practice is an error | "a Tier 6 source cannot underpin a best_practice_synthesis" | governance/adversarial-use-framework.md:85 | s2a | retired-live (re-verified); governance/mission-PROVISIONAL.md:49 (slice)
  11. a prose rung below Ideal | "**Ideal → Best Practice → Acceptable → Minimum**" | skills/prose-style-checker_SKILL.md:53 (and :6) and .claude/skills/prose-style-checker/SKILL.md:53 (and :6) | s1, s3c | retired-live (re-verified); OD-60 declared it stale (PS:7310, slice); owner "acceptable isn't relevant as that's a value judgment" (U5)
  12. `best_practice_synthesis` as a required BPC field | "**`best_practice_synthesis` populated**" | skills/multilingual-research_SKILL.md:346 | s1, s3a | retired-live (re-verified); no database object of that name (query: only `v_best_practice` matches)
  13. BPC = Best Practices Compendium | "GET `references/best-practices-compendium.md` + SHA" | skills/functional-deficit-researcher_SKILL.md:210 | s1 | retired-live (re-verified); `references/bpc/` frozen
  14. a model-routing floor / modifier | "`fable` and `opus` satisfy the `best_practice_synthesis` floor" | PS:606 (slice); governance/decision-protocol.md:156 (slice) | s3a, s2a | live (routing)
  15. different per chair; "highest held standard in practice" | governance/grounds.md:125-126; governance/held-tensions.md:217, :302 | s2a | live, deliberately held tensions (T5, T8)
  16. `v_best_practice` | view = live `specifications` rows in `stated` or `provisional` (query) | s1 | live (DERIVED)
- governing sense: senses 1–5 and 7 (owner 2026-10-30, 2026-11-06, 2026-11-13, 2026-11-14; OD-62). The harm exception (U1: "does the research prove that the more accommodating value leads to worse results? if so, research wins. if no, code wins") qualifies sense 1.
- stale carriers: senses 9–13 (files and lines as given); decisions/DR-2026-05-24-…:12 and RATIFICATION-PACKAGE-2026-07-12.md:8, :47 (s4b; superseded-in-part marks appended).

### most common practice (most common, the mode)
- type: synonym-split
- senses: (1) "convergence is not evidence of best practice but most common practice" PS:6652 (re-verified; "Owner statement 2026-11-14 — convergence means values coming together"); (2) "*most common* is the mode" PS:6803, recorder [ASSUMPTION] on the owner's "we just have minimum, mode, median, maximum" (re-verified, entry PS:6797); (3) agreement among codes is most common practice, not the floor: decisions/DR-2026-07-12-evidence-cell-state-schema-reconciliation.md:23 (re-verified, appended 2026-11-19). s3c, s4b.
- governing sense: where values come together (within the owner's 2% tolerance, PS:7408), distinct from best practice. Authority: owner 2026-11-14 (PS:6646, PS:6652); Unification U2 (PS:7872).
- note: "mode" in the statistical sense collides with design-scale "Mode" (see mode).

### floor (code floor, regulatory floor, capability floor, min_items/no_floor, identifier floor, floor claim, code_floor_only, floored mean)
- type: homonym + scope-drift
- senses:
  1. owner's word for one of three figures | "we have best, most common, and floor" | PS:6765 (entry "Owner statement 2026-11-14 (last) — three terms: best, most common and floor", PS:6761) | s3c | live (re-verified)
  2. recorder's reading: the code floor, lowest value the regulatory stratum requires | "*floor* (the code floor: the lowest value the regulatory stratum requires)" | PS:6767 | s3c | [ASSUMPTION], live (re-verified); later gathered as "minimum" (U3, PS:7873)
  3. code minimum, the compliance floor | "Tier 6 codes are the compliance floor, not the aspiration." | governance/mission-and-epistemics.md:46 | s2a | live (slice); data/adversarial_use/catalog.yaml:14 and governance/adversarial-use-framework.md:28 (re-verified)
  4. universal design = the floor | "Universal design is co-extensive with code compliance — the floor, not an aspiration" | governance/mission-and-epistemics.md:66 | s2a | live (re-verified); see universal
  5. regulatory floor = code convergence | decisions/DR-2026-07-12-evidence-cell-state-schema-reconciliation.md:22 | s4b | superseded 2026-11-19 (:23: codes agreeing is most common practice, "not the floor")
  6. convergence of floors | decisions/DR-2026-07-20-weighted-strength-anchor-model.md:33 | s4b, s3c | superseded 2026-11-19 (:37)
  7. direction-aware most-accommodating floor selection | decisions/DR-2026-07-21-evidence-architecture-option-a-execution.md:33 | s4b | superseded (minimum = least accommodating)
  8. a source's lower-bound claim | "Do anchoring floors that differ but can all be met count as divergent?" governance/owner-browser.yaml:356 (OR-6b; slice); "a floor claim that a study confirms" governance/owner-browser.yaml:779 (OR-22; slice); comparator: "minimum" (and "at least") a floor, `>=` PS:6687 [ASSUMPTION]; `bound_on_scale` "a floor: (v, None)" scripts/assess/assess_cell.py (slice) | s2b, s3c, s5 | live
  9. flags | `specifications.code_floor_only` (T6-only basis) and `regulatory_stratum_only` (T4–T6-only basis), both CHECK (0,1) (query) | s2a, s2b, s5 | live (DERIVED)
  10. integer floor of a mean | "the floor of the mean of its rows"; `floor_mean()` | schemas/tier_derivation.py (read), scripts/assess/assess_cell.py (slice) | s5 | live
  11. minimum subject count of a check | `min_items`, `no_floor`, `floor_basis` | governance/check-registry.yaml:1060-1061 (slice) | s2b, s5 | live (CLAUDE.md rule 7a, §5)
  12. spent-identifier high-water mark | governance/pipeline-contract.yaml:71 (slice) | s2b | live
  13. model capability floor | "Rule #2 is a capability floor, expressed as "Opus-class or above."" decisions/DR-2026-06-10-synthesis-model-floor.md:18 (slice) | s2b, s4b, s5 | live
  14. retired ratio and yield thresholds; "detection floor"; "42 is a floor" (plain English) | governance/research-contract.yaml:170-171 (retired), governance/mining-screens.yaml:10-11, governance/migration-based-writes-adopted-2026-05-11.md:89, DR-2026-08-19…:130 | s2b, s4b | mixed
- governing sense: no single one. For the figure, the owner's later and repeated word is **minimum** (U3; see minimum); "floor" in the owner's 2026-11-14 statement is read by the recorder as that figure, unratified. → OWNER DECISION NEEDED (whether "floor" names the minimum figure or is retired for it).
- stale carriers: senses 5–7 (marked superseded in place); sense 3–4 wording in governance/mission-and-epistemics.md:46, :66 where it equates the code minimum with what universal design delivers (see universal).

### minimum (Minimum rung, code minimum, is_code_minimum)
- type: scope-drift
- senses:
  1. the code stratum's lowest value, else the lowest identified | "minimum is code stratum unless there is no code data" | PS:6819 | s3c | live (re-verified; "Owner answer 2026-11-14 — the minimum is the code stratum's lowest value, or the lowest identified value where there is no code data", PS:6815)
  2. least accommodating in the parameter's direction, not numerically lowest | "the minimum in some contexts may be the highest allowable number in absolute terms" | PS:6889 | s3c | live (re-verified; "Owner statement 2026-11-14 (last) — the figures run in the parameter's accessibility direction; the minimum may be the highest number", PS:6885); withdraws the numeric reading ([CORRECTION], PS:6893)
  3. a factual data point, one of four shown | "the minimum is a factual data point"; "we just have minimum, mode, median, maximum" | PS:7873 (U3), PS:6803 | s3c | live
  4. a source's bound word | ""minimum" (and "at least") a floor, `>=`" | PS:6687 | s3c | [ASSUMPTION], live: a source's word, not the guidebook's minimum
  5. a prose rung | "Ideal → Best Practice → Acceptable → Minimum" | skills/prose-style-checker_SKILL.md:53; .claude/skills/prose-style-checker/SKILL.md:53 | s1, s3c | retired-live (re-verified)
  6. code minimum = Tier 6 | `is_code_minimum` "1 = code minimum (Tier 6)" | architecture/d0139-amendment-1.md:153; architecture/schema-reconciliation.md:181 | s4a | historical DDL (re-verified); no such column live
- open sub-question (not answered): which tiers count as "code stratum" for the minimum: T6 only (PS:6947), T4–T6 (PS:6976), T4 as "code side" (PS:8791, OD-94 referred), `evidence_type='code'` excluding T4 standards (PS:9383), `tier >= 4` including T5 non-codes (PS:9229) — all s3c. Two live queries already disagree (s3c F4, F10). → OWNER DECISION NEEDED (scope only; the definition is RULED).
- governing sense: senses 1–3. Authority: the three owner entries above; Unification U3.
- stale carriers: sense 5 files; architecture/d0139-amendment-1.md:153.

### thin (THIN, THIN-BASE, [THIN BASE], thin evidence)
- type: homonym + scope-drift
- senses:
  1. ⚠ basis: does not directly concern the people served, and is conjecture | "I think thin is when the evidence doesn't directly concern someone but is conjecture" | PS:7088 | s3c, s2a | live (re-verified; entry "Owner statement 2026-11-14 (last) — thin means …", PS:7084); tier-system.md §5 (read)
  2. the project's own inferences are thin | "we aren't clinicians so it is flagged as thin" | PS:7124 | s3c | live (re-verified; PS:7120)
  3. sparse evidence / few sources ([THIN BASE]) | skills: .claude/skills/evidence-auditor/SKILL.md:47 "thin base"; gap-driven-mining, multilingual-research (s3c by grep) | s3c | retired-live
  4. proxy-coverage disclosure | "All IntD-relevant specifications carry THIN-BASE disclosure." governance/population-taxonomy.md:47 (slice); data/adversarial_use/catalog.yaml:164, governance/adversarial-use-framework.md:103, :121 (re-verified) | s2a | superseded (ID first-class)
  5. search-coverage status THIN | "| `status` | SEARCHED, THIN, NO-DATA, NOT-RUN |" governance/jurisdiction-philosophy.md:58 | s2a | live (slice)
  6. `provisional` "thin evidence" (OD-10) | governance/tier-system.md:80 | s2a, s3b | **not yet ruled** whether it is thin in the ⚠ sense (tier-system §5 lists it as not yet ruled; not answered here)
- governing sense: senses 1–2. Authority: the two owner entries; tier-system §5.
- stale carriers: senses 3–4 files.

### grey (`grey` evidence_type, `source_type` 'grey', `grey_flag`, `grey_reason`, `metadata_quality` 'GREY', T3-grey, grey basis)
- type: key-collision
- senses:
  1. evidence_type `grey`, tier 3 | `grey -> 3` | schemas/tier_derivation.py:31 (read) | s2a | live
  2. ⚠ trigger at any tier | "grey (any tier, T3 grey included)" | governance/tier-system.md:70 | s2a | live (read)
  3. a quasi-tier | "tiered normally (Co-1/Tier 3/grey per content)" | governance/functional-taxonomy.md:359 | s2a | live (slice)
  4. four separate stored facts | `evidence_sources.source_type` CHECK includes 'grey'; `grey_flag` INTEGER; `grey_reason`; `metadata_quality` CHECK includes 'GREY' (query) | s2a | live
- governing sense: a grey basis takes ⚠ (tier-system §5; owner 2026-11-14 correction, PS:7050). Which stored fact makes a basis grey "at any tier" is not ruled: `evidence_type='grey'` is tier 3 only, so "any tier" must read another column. → OWNER DECISION NEEDED.
- stale carriers: governance/functional-taxonomy.md:359 (grey beside tiers as if a tier).

### verified / VERIFIED (verification_status, extraction_status 'verified', VERIFIED-GLOSSARY, verified reading)
- type: key-collision + scope-drift
- senses:
  1. source standing: obtained and metadata read from it | "VERIFIED means the source document itself was obtained and the metadata recorded was read from it" | schemas/enums.py:189-190 (slice); DR-2026-08-04 (D-0157) :126 (slice) | s1, s4b | live; `evidence_sources.verification_status` CHECK ('VERIFIED','UNVERIFIED') (query)
  2. existence only (May 2026) | "VERIFIED… means existence-verified only" | decisions/DR-2026-05-13-evidence-verification-methodology.md:12 | s4b | superseded
  3. existence, not content (deployed PI) | "**`VERIFIED` confirms source existence, not content.**" | governance/project-instructions-v10_14.md:148 | s2b | live in deployed PI (slice); contradicts sense 1
  4. extraction status after a full-scope reading | "an extraction marked `verified` requires a recorded full-scope `source_scans` reading" | PS:4694 (OR-11a) | s3b, s2b, s1 | live; `source_value_extractions.extraction_status` CHECK includes 'verified' (query)
  5. part of "covered" | PS:4832 | s3b | live (see covered)
  6. base needs no verification | "none of the work in base needs to be verified and stored in evidence." | PS:5182 | s3b | live (slice)
  7. alias provenance VERIFIED-GLOSSARY / -NATIVE / -CROSS | DR-2026-07-25-controlled-vocabulary-grouping-and-provenance.md | s4b | live (slice)
  8. retired suffixed values | `UNVERIFIED-1`, `VERIFIED-1`, `VERIFIED-2`, `UNVERIFIED-2`, `VERIFIED-WITH-CORRECTION` | governance/retired-vocabulary.yaml:389, :423, :448, :476, :501 (re-verified) | s1, s2b | retired; still a predicate in governance/project-instructions-v10_14.md:112, :146 (slice) and `has_unverified_sources … UNVERIFIED-1` schemas/evidence_state.py:182 (slice)
- governing sense: DERIVED per column — a source's `verification_status` (D-0157 definition, sense 1) and an extraction's `extraction_status = 'verified'` (OR-11a, sense 4) are different facts; a verified extraction may sit under an UNVERIFIED source.
- stale carriers: governance/project-instructions-v10_14.md:148 (sense 3), :112, :146 (retired values); schemas/evidence_state.py:182.

### unverified (UNVERIFIED, could not be retrieved)
- type: key-collision
- senses: (1) "a source that could not be retrieved, stored with `verification_status` `UNVERIFIED`" PS:7008 (re-verified; entry "Owner statement 2026-11-14 (last) — grey, thin and unverified sources are kept, and carry a triangle warning", PS:7002); tier-system.md §5 "unverified (the source could not be retrieved)"; (2) "A source that was retrieved and logged but is stored UNVERIFIED, its identity or edition unconfirmed" PS:8846 (OD-99, referred; entry "Delegated resolutions 2026-11-27 …", PS:8703). s3c.
- governing sense: for ⚠, sense 1 (owner's tie to retrieval). Whether a retrieved-but-UNVERIFIED source also takes ⚠ is OD-99, referred and unanswered. → OWNER DECISION NEEDED.
- stale carriers: the ○-for-unverified carriers under marker (senses 5–6).

### covered (coverage pointer)
- type: homonym
- senses: (1) a source counts as covered only when read, extracted and verified: "covered means that the source that has been listed in the database ha[s been read …]" PS:4832 (re-verified; "Owner rulings 2026-10-30", PS:4814), PS:4854; .claude/skills/run-pipeline/SKILL.md:437 (slice); (2) adversarial pass covered: a row per adversarial review angle (an unnamed "lens", thirteenth entry [OPEN]) with one SURVIVED row naming a committed artefact, run-pipeline:460-461 (slice); (3) a full reading covers a source-parameter pair, run-pipeline:179, `v_scan_ledger` (slice). s1, s3b.
- governing sense: sense 1 for a source. Authority: owner rulings 2026-10-30. Senses 2–3 are other referents in the same skill; say "the adversarial pass is complete" and "a full reading covers the pair".
- pointer: coverage (searches, jurisdictions, `v_coverage_*`) → **F3**.

### convergent / convergence (converge, convergence_status, single_axis, convergence of floors, convergence-laundering)
- type: scope-drift + retired-live
- senses:
  1. values coming together, across any tiers | "convergence just means values coming together." | PS:6646 | s3c | live (re-verified; PS:6640)
  2. within a 2% tolerance | "2% is a tolerance. it applies to whatever is converging." | PS:7408 | s3c | live (re-verified; "Owner answers 2026-11-14 (fifteenth set)")
  3. convergence is evidence of most common practice, not of best practice | PS:6652; governance/tier-system.md §3 "convergence-not-evidence trap" (read) | s2a, s3b, s3c | live
  4. clinical (T1–T3) and Co-1 agreeing, raising confidence | "Tier 1–3 clinical evidence and Co-1 evidence agree on the parameter value or range. The c[onverged claim carries higher confidence …]" | governance/evidence-methodology.md:245 | s3c, s2a, s3b | retired-live (re-verified)
  5. ≥2 evidence axes as a route to `stated` | governance/evidence-methodology.md:134 (re-verified); RATIFICATION-PACKAGE-2026-07-12.md:25 (slice); validator "two or more axes" (PS:6698 item 7, slice) | s2a, s4b, s3c | retired-live against 1–2
  6. code agreement as "convergence of floors" | decisions/DR-2026-07-20-weighted-strength-anchor-model.md:33 | s4b, s3c | superseded 2026-11-19 (:37)
  7. dual derivation paths agreeing as evidence | governance/evidence-architecture.md:137 | s2a | live (slice)
  8. documents re-deriving one design | governance/functional-taxonomy.md:17 | s2a | ordinary
  9. enum | `convergence_assessment.status` CHECK ('convergent','divergent','single_axis','pending_assessment') (query) | s2a | live (DERIVED; F3 owns the column)
- governing sense: senses 1–3. Authority: owner 2026-11-14 (PS:6646, PS:6652, PS:7408); Unification U2.
- stale carriers: governance/evidence-methodology.md:245, :134; RATIFICATION-PACKAGE-2026-07-12.md:25; the convergence validator (s3c PS:6698 item 7, not re-located).

### divergent
- type: scope-drift
- senses: (1) two clusters converging on different values, PS:6654 (re-verified; owner 2026-11-14); (2) differing floors that can all be met are not divergent (OR-6b), PS:6679; closed by default to OR-6b by OD-66 (d) (PS:7450-7454, re-verified: "take the registered recommendations for parts (c) and (d)"); (3) disagreement between any two tiers (OR-6, OR-6c), PS:6378. s3c, s3b.
- governing sense: sense 1, narrowed by OR-6b through OD-66 (d). Authority: owner 2026-11-14; OD-66 (owner, fifteenth set).
- stale carriers: none located; the strict "convergent" of OD-43 (PS:6370) that made convergence asymmetric with divergence is superseded by convergence sense 1.

### confidence (evidential sense; column sense pointer)
- type: key-collision
- senses: (1) convergence raises confidence (retired-live, evidence-methodology.md:245, see convergent); (2) the marker grades the confidence behind a proposal: "The tiers exist so a reader can grade the confidence behind each proposal" governance/tier-system.md §8 (read); (3) columns with disjoint vocabularies: `connections.confidence` ('HIGH','MODERATE'), `economics_entries.confidence` ('HIGH','MODERATE','LOW'), `access_need_icf.confidence` ('confirmed','proposed'), `mapping_confidence` (query; s1, s5); FDR free text HIGH/MODERATE/LOW (s1); "confidence flag" on provisional (governance/pre-stage-a-decisions.md:69, s2a). s1, s5, s2a, s3c.
- governing sense (evidence): the marker carries evidential confidence; agreement is not a confidence raise. Authority: tier-system §§5, 8; owner 2026-11-14 on convergence.
- pointer: confidence-as-column → **F3**.

### provisional (PROVISIONAL)
- type: key-collision + homonym
- senses:
  1. a state of a parameter-by-disability-lens: computed thin evidence | "A cell's `provisional` keeps the computed meaning of thin evidence (2026-09-09)." | PS:5984 | s3b | live (re-verified; "Owner answers 2026-11-12 (second set) — OD-28, OD-10, …"); `specifications.state` CHECK (query)
  2. a reading's re-read owed | "provisional means that we have to go back and review the source again" | PS:4833 | s3b | live for readings only (OD-10)
  3. "provisional is a stage" | .claude/skills/run-pipeline/SKILL.md:439 | s1 | retired-live (collides with the spine) (slice)
  4. Co-1-only synthesis marked provisional | governance/pre-stage-a-decisions.md:69 | s2a | superseded ("Co-1 alone is sufficient for `stated`", governance/evidence-methodology.md:134, re-verified)
  5. `slugs.status` 'PROVISIONAL' | DR-2026-08-19…:185-186 | s4b, s2b | live (DERIVED; F3)
  6. retired decision status → PROPOSED | governance/retired-vocabulary.yaml:820 (re-verified, `tokens: [WITHDRAWN, PROVISIONAL, OPEN]`); doctrine-recheck query `status = 'PROVISIONAL'` returns nothing, .claude/skills/doctrine-recheck/SKILL.md:39 (slice) | s1, s2b, s4b | retired-live
  7. BPC entry status; economics flag; supersedence-link status; document status | schemas/enums.py:234, :323; economics-researcher:51; governance/time-model.md:92; governance/mission-PROVISIONAL.md:2 | s1, s2a | mixed
  8. state of an identity-need-ICF triple (owner-reviewed with a note) | `identity_need_icf` CHECK `(state = 'provisional') = (review_note IS NOT NULL)` (query) | s5 | live (different table)
- governing sense: sense 1 for a parameter-by-disability-lens (tenth entry names the unit). Authority: OD-10; `specifications.state` CHECK.
- stale carriers: run-pipeline:439; governance/pre-stage-a-decisions.md:69; .claude/skills/doctrine-recheck/SKILL.md:39.

### stated
- type: homonym
- senses: (1) state of a parameter-by-disability-lens, `specifications.state` (query; CLAUDE.md §6); (2) owner-accepted triple in `identity_need_icf` ("Only the review verb … sets `stated`", migration 165 header; CHECK `state NOT IN ('stated','provisional') OR reviewed_at IS NOT NULL`, query); (3) `extraction_relations.stated` ('named','unnamed','inferred'): how explicitly a source names a referent (s5, schema); (4) `STATED-ABSENT` in `v_scan_ledger` (s5). s3c, s5.
- governing sense: DERIVED per table. "stated" unqualified in evidence prose = sense 1.
- stale carriers: none; key-collision for F3.

### pending (as a state)
- type: key-collision
- senses: (1) state of a parameter-by-disability-lens: nothing states a value / too sparse (`specifications.state`; schemas/enums.py:143 slice; assess_cell.py:807 "pending-versus-never-read collision", slice); a grey-only basis stays `pending` (tier-system §8, read); (2) stored pending rows removed: "No determination row is stored for a cell without a figure." PS:5509 (OD-08, slice); (3) `identity_need_icf` 'pending' = judged to apply, awaiting the owner (query); (4) `pending_assessment` convergence status; `supersession_check` terminal pending; `connections.status` PENDING; `[UNVERIFIED-PENDING]`; "CHECK: pending" ledger convention (s1, s2a, s3c, s4a). s1, s2a, s3b, s3c, s5.
- governing sense: sense 1 for a parameter-by-disability-lens; not stored as a row (OD-08). Others DERIVED per column → F3.

### parameter-by-disability-lens states (state, cell state, not_applicable)
- type: synonym-split + retired-live
- senses: (1) "Cell states: `stated` / `provisional` / `pending` / `not_applicable`." CLAUDE.md:371 (re-verified); (2) the four states are the states of the unit, tenth entry reading 3 [ASSUMPTION, unratified], the unit written parameter-by-disability-lens under the thirteenth entry's [ASSUMPTION]; (3) `not_applicable` as a stored assertion overtaken, PS:4630 (OR-1, slice); stored pending rows removed, PS:5509 (OD-08); CHECK still admits all four (query); (4) "state" = any coded status value, governance/pipeline-operations.md:102 (s2b); collaborator/launch/contamination states (s2a); (5) older cell-state vocabulary stated/provisional/silent/contested, architecture/schema-spec.md:123 (s4a); jurisdiction "three-cell-state", architecture/d0139-amendment-1.md:163 (s4a). s1, s2a, s2b, s3b, s4a.
- governing sense: the four `specifications.state` values, as states of a parameter-by-disability-lens. Authority: Owner statements 2026-12-07 (tenth, thirteenth); `specifications.state` CHECK; OR-1 and OD-08 for what is stored.
- stale carriers: "cell" for the unit: CLAUDE.md:371 and §§2, 6; governance/mission-and-epistemics.md; .claude/skills/run-pipeline/SKILL.md (all per the eighth and tenth entries; CLAUDE.md is corrected with the glossary pointer, not here). → `cell` itself: **F1**.

### regulatory stratum (stratum, regulatory_stratum_only, code_floor_only, code stratum)
- type: synonym-split + homonym
- senses:
  1. T4–T6 | "**T4–T6** the regulatory stratum" | CLAUDE.md:367 | s1, s2a | live (re-verified); governance/evidence-architecture.md:44 (slice)
  2. flags | `specifications.regulatory_stratum_only` (T4–T6-only) and `code_floor_only` (T6-only), both CHECK (0,1); marker CHECK forbids ● with `regulatory_stratum_only = 1` (query) | s2a, s2b, s5 | live (DERIVED); nested scope, self-flagged at governance/evidence-architecture.md:121
  3. "code stratum" for the minimum: T6 only / T4–T6 / T4 as "code side" / `evidence_type='code'` / `tier >= 4` | PS:6947, :6976, :8791, :9383, :9229 | s3c | live, unruled (see minimum)
  4. audit strength classes STRONG/MODERATE/EMERGING/ABSENT | .claude/skills/evidence-auditor/SKILL.md:32 | s1 | live, maps tiers differently from the markers
  5. claim-generality stratum (i)/(ii)/(iii) | governance/held-tensions.md:86-89 | s2a | live
  6. matrix row stratum (tier × type × grain); sampling stratum | governance/evidence-architecture.md:66; governance/doctrine-recheck.md:122 | s2a | live
- governing sense: sense 1. Authority: CLAUDE.md §6; tier-system §1. Flags DERIVED. "Code stratum" scope open (see minimum).
- stale carriers: evidence-auditor:32 (strength classes that put T3-clinical with ●-strength and conflict with §5).

### independent (independence, INDEPENDENT, L3 Independence)
- type: homonym
- senses: (1) independent evidentiary roots, counted: DR-2026-07-13-value-genealogy-and-derivation-handshake.md:15 (roots-count superseded in part 2026-11-19; "a count of independent roots is not the test of thin", PS:7090 [ASSUMPTION]); (2) ICCT verdict "INDEPENDENT | Different physical variables", DR-2026-07-20-intra-category-cross-test.md:54; (3) an independent adversarial pass (different model), DR-2026-09-26…:812 (OQ-1, open); (4) adversarial review angle "L3 Independence" (an unnamed "lens", thirteenth entry [OPEN]), DR-2026-08-19…:540; (5) "independent / assisted / collective use-mode", governance/functional-taxonomy.md:349 (s2a, retired-live). s4b (slice citations).
- governing sense: none ruled across senses. → OWNER DECISION NEEDED (naming only).

### root (root_id, root_ref_id, independent root)
- type: synonym-split
- senses: (1) `source_value_extractions.root_id` references `external_root_registry` only; an in-corpus root is `root_ref_id` (PS:4439, RULINGS R24, migration 114; table `external_root_registry` exists, query); (2) earlier: root_id could resolve to a ref_id (PS:4450, superseded by a SUPERSEDES pair). s3b.
- governing sense: DERIVED (schema, R24). Low-medium; register only.

### ground / grounds
- No slice reports a conflicting sense of "ground". `governance/grounds.md` is a file name (the public page source), cited above as a stale marker carrier. Register only.

### source / sources (base_sources, evidence_sources, source_type, source_locators, governing source)
- type: homonym + key-collision
- senses:
  1. research targets, "where to look" | D-0172 summary: "base_sources is a registry of research TARGETS -- prompts for where to look. It is neither evidence nor research." (DB `decisions`, ACTIVE; query); decisions/DR-2026-08-27-base-sources-is-a-target-registry.md:41 "where to look, evidence_sources is what we found" (re-verified) | s3a, s3c, s4b | live as ruling; **no `base_sources` table exists** (query)
  2. an admitted document (`evidence_sources` row) | "the evidence item is the SOURCE" (owner 2026-08-27; s3a PS:1880-1881) | s3a, s3c | live
  3. clue/identifier index (`source_locators`) | s3a | live → F3
  4. governing source of a value | PS:7056 | s3c | live (recorder's term)
  5. `source_type` vs `evidence_type` vs `co1_source_type`, overlapping values ('grey','code') | schema (query); governance/evidence-architecture.md:94 (slice) | s2a | live → F3
  6. retired spellings `standard_evidence_based`, `national_framework` | governance/pre-stage-a-decisions.md:42 | s2a | retired-live (slice)
- governing sense: sense 2 for "source" in evidence prose; sense 1 is "research target". Authority: D-0172; owner 2026-08-27.
- stale carriers: governance/pre-stage-a-decisions.md:42 (sense 6).

### evidence (evidence item, evidence stage, evidence-state machine, evidence/judgment boundary)
- type: scope-drift + homonym
- senses: (1) stage: "What was admitted, its identity and its verification" CLAUDE.md §3 (CLAUDE.md:256 per s3c); (2) owner: "Evidence is the recording of our research, and Judgment is the vetting of it to show saliency" PS:9113 (re-verified; "Owner statement 2026-11-28 (sixth) — what evidence and judgment are", PS:9112); (3) admissibility decided at judgment: PS:9108 (s3c; "the judgment phase will adjudicate … and thereby determine admissible"); the ledger itself flags "this statement may move part of admission" (PS:9109, s3c); (4) evidence item = the source (owner 2026-08-27, PS:1880-1881) vs the extracted claim (superseded, PS:1467) (s3a); (5) "Evidence-state machine" holding determination states, governance/evidence-methodology.md:112 (s2a). s2a, s3a, s3c.
- governing sense: the stage holds what was recorded (owner 2026-11-28); where admission sits between evidence and judgment is not settled in CLAUDE.md. → OWNER DECISION NEEDED.
- stale carriers: governance/evidence-methodology.md:112 ("evidence-state" for parameter-by-disability-lens states).

### mode (Universal / Population / Person Mode, Mode P / Mode S, the mode, source_scans.mode, INLINE/BATCH, integrity Mode 1–3, navigation and reading modes)
- type: homonym + synonym-split + retired-live
- senses:
  1. design scale names | "Universal Mode / Population Mode / Person Mode become the sole canonical design-scale names" | decisions/DR-2026-07-12-evidence-architecture-unification.md:78 (Item V, ratified 2026-07-13) | s4b, s2b, s1 | live (re-verified)
  2. statistical mode | owner "we just have minimum, mode, median, maximum" (U4, PS:7874 region); "most common practice (the mode)" DR-2026-07-12-evidence-cell-state…:23 | s3c, s4b | live
  3. Mode P / Mode S, MODE-S-ONLY | governance/retired-vocabulary.yaml RV-025, RV-026 (re-verified :749, :780), :710 | s2a, s2b, s4a, s4b | retired; `mode_s_trigger` column name still live (s2b, s4a)
  4. `source_scans.mode` ('catalogue','targeted') | CHECK (s2b, s5) | live → F3
  5. skill run modes INLINE/BATCH; integrity Mode 1–3; check-script `--mode`; matcher modes; citation-verifier PROVISIONAL mode | s1, s2b, s3a, s4b | live
  6. navigation/reading/audience/teaching modes; Mode A/B entry paths | governance/audience-priority.md:45, governance/mission-and-epistemics.md:72, architecture/navigation-modes.md:29, architecture/schema-spec.md:800-804 | s2a, s4a | live / superseded in part
  7. "all three modes" = populations, access needs, ICF | PS:1236-1237 (owner 2026-08-25) | s3a | superseded: the owner called these "approaches" (first entry), now "disability-lens" (thirteenth entry; F1)
  8. `design_mode` column values `population_based` / `person_specific` | architecture/d0139-amendment-1.md:104; architecture/page-templates.md:79-82 | s4a | historical
- governing sense: sense 1 for capitalised "X Mode" (Item V); sense 2 for "the mode" of a figure set (owner U4). The ninth entry's [OPEN] (whether D-0003's "Tier 0/1/2" and the skills using it are renamed to "mode" or "scale") is kept open.
- stale carriers: sense 3 (`mode_s_trigger`, Mode S page rows under `[RETIRED-VOCAB-OK]`); sense 8 files.

### design scale (`design_scale`, scale, Design Hierarchy, Three-Tier Design Hierarchy)
- type: synonym-split
- senses: (1) `specifications.design_scale` CHECK ('universal','population','person') (query); (2) owner's words "universal versus population versus individual" PS:9478 (s3c, owner 2026-12-02); (3) "Design Hierarchy", governance/evidence-methodology.md:73 (s2a); (4) "Three-Tier Design Hierarchy", governance/adversarial-use-framework.md:31, governance/co1-operational.md:464, DB D-0003 ACTIVE (s2a; D-0003 re-verified); (5) "scale-directness" (DIRECT/ADJACENT/…), a different referent, governance/evidence-architecture.md:86 (s2a); (6) "tier values (universal/population/person)", architecture/schema-reconciliation.md:96 (s4a). s1, s2a, s3c, s4a.
- governing sense: DERIVED, `specifications.design_scale`; display names per Item V (mode sense 1). What `universal` states: OD-48 "whom it is for" (PS:7996, re-verified; "Owner ratification 2026-11-19").
- stale carriers: senses 3, 4, 6 files; D-0003.

### universal (Universal Mode, universal design)
- type: scope-drift + homonym
- senses: (1) universal design = code compliance, the floor: governance/mission-and-epistemics.md:66 (re-verified), governance/mission-PROVISIONAL.md:117 (re-verified), schemas/enums.py:249 "Universal Mode = Universal Design / Code Compliance" (re-verified); (2) code floor raised by evidence: governance/mission-and-epistemics.md:107 (s2a); (3) home of T4–T6-only determinations: governance/evidence-architecture.md:121 (s2a; DR-2026-07-12 G1(a), superseded by U6, PS:7901, s3c); (4) whom it is for: OD-48 (PS:7996); (5) CLAUDE.md §9: "Inclusive / accessible / universal" always means inclusion of persons with disabilities; (6) `design_scale = 'universal'` replaces identity `ALL` (OD-31, PS:6047, re-verified). s2a, s3a, s3b, s3c.
- governing sense: as a design scale, sense 4 (OD-48, owner-ratified); as an adjective, sense 5 (CLAUDE.md §9).
- stale carriers: sense 1 and 3 files; governance/legal-regulatory.md:53 ("Universal Mode = code", re-verified).

### axis / axes (AX-*, axis_code, single_axis, evidence axes, Axis 1 / Axis-2)
- type: retired-live + homonym
- senses:
  1. retired coined term and identifier | CLAUDE.md:83 (owner 2026-08-18, "bad coined term", re-verified); "RULE: "Axis" is descriptive vocabulary, not a domain identifier." PS:800 (re-verified); "'AX-' for ICF should never ever exist anywhere." PS:3399 (re-verified; "Owner ruling 2026-09-13 …") | s1, s2a, s3a, s3b, s4b | retired
  2. ICF-demand layer `axes` → `icf_demands` | no `axes` or `icf_demands` table today (query) | s2a, s3a, s3c | retired; governance/functional-taxonomy.md:139 still defines it ("Doctrine OPERATIVE", s2a); `terms.scope_note` holds `AX-` values (s2a)
  3. evidence axis for convergence (clinical / Co-1) | governance/evidence-methodology.md:134 (re-verified); `convergence_assessment.status` value 'single_axis' (query) | s2a, s3b, s3c, s4b | live enum, sense retired with convergence sense 5
  4. Access-Taxonomy "Axis 1" (access needs) / "Axis-2" (identity set) | governance/population-taxonomy.md:23, :9 | s2a, s3a, s4b | retired-live
  5. coverage axes; temporal axes; category axes; method/initiation axes; orthogonal columns | s1, s2a, s3a, s3b, s4b | ordinary English, allowed by PS:800
- governing sense: ordinary English only; never an identifier. Authority: owner 2026-08-18 (CLAUDE.md rule 0 proof); PS:800 RULE; owner 2026-09-13.
- stale carriers: governance/functional-taxonomy.md:139; governance/population-taxonomy.md:9, :23; the `single_axis` enum value (DERIVED, F3); `terms.scope_note` AX- values.

### ALL
- type: scope-drift + key-collision
- senses: (1) not an identity; "universal" is `design_scale = 'universal'`, held once: PS:6047 (OD-31, re-verified; "Owner answers 2026-11-12 (fourth set) — OD-31 …"); scripts/db.py:11846 (slice); (2) a scope marker (older): governance/population-taxonomy.md:64, PS:4935 (superseded); (3) an identity code a figure reaches: PS:4688 (OR-1b, superseded); (4) "universal applicability (legacy migration default)", schemas/enums.py:482 (slice); all design stages / project types, schemas/enums.py:273, :286 (slice); (5) an umbrella identity counted in coverage, .claude/commands/batch-done.md:111 (slice). Live DB: `base_taxonomy_identity` row `ALL`, status `active` (query). s1, s2a, s3b, s5.
- governing sense: sense 1 (OD-31).
- stale carriers: `base_taxonomy_identity` row ALL still active (data, against OD-31); schemas/enums.py:482; .claude/commands/batch-done.md:111; governance/population-taxonomy.md:64.

### access need (access needs, needs_code, Axis 1)
- type: scope-drift
- senses: (1) what the environment must do (ICF e): "`access_needs` | ICF **e** (environmental factors) | `design_obligation` | what the environment must do" PS:1119 (re-verified; owner 2026-08-25, "SUPERSESSION RECORD — owner directive 2026-08-25, pipeline smoke test", PS:1058); table `access_needs` exists (query); (2) one of the three disability-lens columns (CLAUDE.md §6, ruling 2026-08-28; Owner statement 2026-12-07, thirteenth); (3) one of the owner's three "approaches for processing the information" (Owner statement 2026-12-07, first), a word the thirteenth entry replaces with "disability-lens"; (4) a tagging axis, governance/population-taxonomy.md:23 (s2a); (5) a group of people ("MOVE and VES are access needs, not populations", governance/population-taxonomy.md:16, s2a); (6) a person's own functional needs (Person Mode), governance/mission-and-epistemics.md:62 (s2a). s2a.
- governing sense: senses 1–3. Authority: owner 2026-08-25; disability-lens ruling 2026-08-28 (CLAUDE.md §6); Owner statements 2026-12-07 (first, thirteenth). "Approach" and "reader-lens" → **F1**.
- stale carriers: governance/population-taxonomy.md:23 ("Axis 1").

### functional demand (demand, icf_demands)
- type: scope-drift
- senses: (1) a demand the environment places, governance/functional-taxonomy.md:140, :148 (s2a); (2) the person's functional demand (ICF b + d), "the person's functional demand", PS:1118 (owner 2026-08-25, slice), "demand on one side, obligation on the other" PS:1122 (slice). The `icf_demands` table was never built (query) and the demand layer "is no longer a lens" (PS:3499, s3b).
- governing sense: sense 2 where the word is used (owner 2026-08-25); the layer is retired. Register only, medium.
- stale carriers: governance/functional-taxonomy.md:140, :148.

### Pointers (tokens of other families met in F2 blocks)
- `cell` → F1 (eighth and tenth entries). `practice`, `code` (including "code as a tier" naming), `population`, `lens` (reader-lens, disability-lens, and the unnamed adversarial and render senses), `approach`, `item` → F1. `tier_weights` / `weighting_profile`, `role`, `scope`, `status`, `kind`, `basis`, `catalogue`, `coverage`, confidence-as-column, `source_locators` → F3. `T-NNN`, `T-n`, `[T1]–[T8]`, `R-n`, `OD-n`, `CO-NNNN`, `batch`, `pass`, `floor` as a check's `min_items` → F4 (the registry sense is listed under floor sense 11 only so the collision is visible).

---

# Part 2 — GLOSSARY ENTRIES (F2, ready to paste)

Section 3 of `governance/glossary.md` (evidence words), in the spec's order, followed by the other F2 entries.

### tier
- **Means:** A level in a hierarchy; unqualified, a level of the evidence ladder (T1 to T6, with Co-1 and Co-2 beside it). A source's tier is computed from its judged `evidence_type` and `scope`, never set by hand.
- **Authority:** Owner statement 2026-12-07 (ninth); OD-70 ("type and scope judged, tier computed", owner answers 2026-11-17); ladder: `governance/tier-system.md` §1; computation: `schemas/tier_derivation.py` `derive_tier`.
- **Not:** "Tier 0/1/2" for design scales — D-0003 (ACTIVE), `governance/legal-regulatory.md:53`, `governance/population-taxonomy.md:143`, `governance/evidence-methodology.md:406`, cross-population-conflict-mapper skill:10, `skills/voice-style_SKILL.md:228` — retired by Item V; what replaces "Tier" there is the ninth entry's [OPEN], not decided here · the old ladder (T2 = NGO/DPO guidance, T3 = systematic reviews) — `governance/time-model.md:118-120`, multilingual-research skill:428-432, `governance/research-contract.yaml:69-71`, DR-2026-05-24:50, DR-2026-08-01:59, `schemas/temporal.py:410` — retired; use tier-system §1 · "the clinical-evidence position" — `governance/evidence-methodology.md:49` — say "computed evidence tier" · "orthogonal to evidence_type" — bibliography-compiler skill:43 — retired by OD-70 · model class — `governance/decision-protocol.md:144` — say "model class" · Co-1 attribution obligation — `governance/co1-operational.md:210` — say "attribution obligation level" · jurisdiction cohorts and priorities (Tier A/B, P1–P3, "tiers 1 and 2 countries") — say "cohort" or "priority" · economics E-1…E-7, ICF spatial bands, armature validation tiers, prose "tiers of provision", parser and weighting tiers — say the ranking's own noun · `case_studies.evidence_quality_tier` (1–3) — a separate ladder; name it in full · "tier N or above" — `scripts/db.py:1697` — means numerically higher, that is weaker; say "tier 4 to 6".
- **Status:** RULED

### marker
- **Means:** The evidence glyph a shown value carries: one of three circles or the warning sign, never both. The mapping from tier and basis to glyph is held only in `governance/tier-system.md` §5 and restated in `CLAUDE.md` §6; read it there.
- **Authority:** Owner answers 2026-11-14 (fourteenth set: OD-57, OD-59; fifteenth set: OD-64); Owner correction 2026-11-14 (last) on the warning triangle; schema `specifications.marker` CHECK; engine `schemas/tier_derivation.py` `band()`.
- **Not:** stale carriers of another mapping — `governance/mission-and-epistemics.md:136`; `governance/owner-browser.yaml:810`; `governance/grounds.md:61-62`; `governance/evidence-architecture.md:82`; `.claude/skills/evidence-auditor/SKILL.md:45-47, :55` (and mirror `skills/evidence-auditor_SKILL.md`); `.claude/skills/run-pipeline/SKILL.md:162-163, :202, :400`; `.claude/skills/cross-population-conflict-mapper/SKILL.md:166`; `architecture/navigation-modes.md:3, :301`; `architecture/page-templates.md:3`; `architecture/schema-reconciliation.md:56`; `governance/retired-vocabulary.yaml:992-995` ("three-marker"); `governance/tier-system.md:81` (says the engine lags; it no longer does) — read §5 instead · marker = cell state (● stated, ◐ provisional, ○ pending) — architecture files above — retired · "band", "weak band", "strength band" — say "marker" or the glyph · glyphs for jurisdiction presence — `architecture/page-templates.md:145` — say "present / no requirement / not searched" · display marker `[BEST-PRACTICE-PENDING]`, build-state marker, lived-experience marker — say "display flag", "build note", "provenance note".
- **Status:** RULED

### Co-1
- **Means:** Disability-led lived-experience and participatory-design evidence, a level of the evidence ladder beside T1 and co-primary with it (CRPD Art. 4.3); stored as `evidence_type = 'co1'` (tier 1). A source is Co-1 only where its record names the co-production; the disabled co-producers are evidence and stay credited.
- **Authority:** `CLAUDE.md` §6 ("Co-1's warrant is co-production") and its item 3; D-0178 (owner ruling 2026-08-31: "unwarranted-pending unless co1_provenance NAMES the co-production; 'published_corpus' is not a co-production warrant"); Owner statement 2026-12-07 (ninth); `governance/tier-system.md` §1.
- **Not:** membership by venue alone (DPO or named-organisation output) — `governance/tier-system.md:16` read without D-0178 — superseded as a test · membership by peer review or organisational accountability — `governance/co1-operational.md:52` — not the warrant · "Co-1 is not a tier" — `schemas/base.py:67`, `schemas/enums.py:29` — storage wording; say "stored as evidence_type co1 at tier 1" · Co-1 counted as T1 — `governance/migration-survival.md:174` — co-primary, not identical · a hand-classified tier value — citation-verifier skill:54 — tier is computed · "Co-1 pass" — a search phase · "Co-1 Collaborator" — people (ENT-15, deferred) · co-production of the guidebook itself, or OT co-design — say "co-authorship of the book", "Person-Mode co-design" · `CO-NNNN`, `-co.md` — Change Orders (F4).
- **Status:** RULED

### Co-2
- **Means:** OT professional-body clinical practice guidelines, a level of the evidence ladder beside T2 and co-primary with it; stored as `evidence_type = 'co2'` (tier 2).
- **Authority:** Owner statements 2026-11-26 ("Co-2 is co-primary with tier 2."); `governance/tier-system.md` §1; `derive_tier`.
- **Not:** `co2` inside T2's own row — `governance/tier-system.md:17` — say "Co-2, beside T2" · "clinical reasoning (Co-2)" — functional-deficit-researcher skill:266 — the project's own reasoning is not Co-2 (it is thin, see thin).
- **Status:** RULED

### T2
- **Means:** The evidence-ladder level that `derive_tier` returns 2 for: systematic reviews and meta-analyses, and named-organisation (national) evidence-based standards.
- **Authority:** `governance/tier-system.md` §1; `schemas/tier_derivation.py`; OD-70.
- **Not:** disability-led NGO or DPO guidance — multilingual-research skill:428, `governance/research-contract.yaml:69-71`, DR-2026-08-01:59, `governance/time-model.md:118` — retired ladder · "international standards" for `standard_eb` — `schemas/enums.py:127` comment — national `standard_eb` is T2, international is T4 · "T2" as a command or review id — `CLAUDE.md:146`, adversarial-research skill — F4.
- **Status:** DERIVED

### T3
- **Means:** The evidence-ladder level that `derive_tier` returns 3 for: lower-control clinical primary research and grey-literature primary research.
- **Authority:** `governance/tier-system.md` §1; `schemas/tier_derivation.py`; OD-70.
- **Not:** "grey primary" alone — `CLAUDE.md:367` — omits lower-control clinical research · systematic reviews — multilingual-research skill:432, `governance/time-model.md:120` — retired ladder · `(3, "sr_meta")` — `schemas/temporal.py:410` — a pair the ladder cannot produce · `clinical` = "OT intervention-tested" — `schemas/enums.py:123` — stale comment.
- **Status:** DERIVED

### regulatory stratum
- **Means:** Tiers T4 to T6 taken together. A value whose basis lies only there is flagged `regulatory_stratum_only` (and `code_floor_only` where the basis is T6 alone), may still be shown, and never carries the full circle.
- **Authority:** `CLAUDE.md` §6; `governance/tier-system.md` §§1, 5, 8; schema `specifications.regulatory_stratum_only`, `code_floor_only` and the marker CHECK.
- **Not:** STRONG / MODERATE / EMERGING / ABSENT — evidence-auditor skill:32 — a retired strength scale · claim-generality strata (i)–(iii), matrix strata, sampling strata — say "claim stratum", "matrix row", "sample group" · "code stratum" for the minimum — scope unruled (see minimum and Owner decisions needed).
- **Status:** RULED

### anchor
- **Means:** To ground a determination in evidence; every tier can anchor, and the strength is graded by the marker. T4 to T6 are walled off from full-strength anchoring.
- **Authority:** `governance/tier-system.md` §8; `CLAUDE.md` §6.
- **Not:** a confirmed source that citation mining starts from ("anchor source") — citation-miner, run-pipeline skill:143, `scripts/db.py:1753`, `supersession_check.anchor_tier` — live, unnamed by any ruling (Owner decisions needed) · NON-ANCHORING as a grain-directness outcome — `governance/evidence-architecture.md:82` — not a render gate · ICF anchor columns of the retired `axes` layer — retired · a quote that fixes a ledger pointer, `file_anchor`, `cultural_claim_anchor`, `scratchpad/CURRENT` "anchor" — say "quote locator", the column name, "session pointer".
- **Status:** OWNER DECISION NEEDED (for the mining sense; the evidential sense is RULED)

### convergent / convergence
- **Means:** Values coming together, from any tiers, within the owner's 2% tolerance. Convergence is evidence of most common practice, not of best practice, and does not raise a marker.
- **Authority:** Owner statement 2026-11-14 — convergence means values coming together; Owner answers 2026-11-14 (fifteenth set) (2%); `governance/tier-system.md` §3; enum `convergence_assessment.status`.
- **Not:** clinical and Co-1 agreement that "carries higher confidence" — `governance/evidence-methodology.md:245` — retired · two or more "evidence axes" as the route to `stated` — `governance/evidence-methodology.md:134`, RATIFICATION-PACKAGE-2026-07-12.md:25 — retired with it · codes agreeing as "convergence of floors" — DR-2026-07-20:33 — superseded 2026-11-19; say "most common practice".
- **Status:** RULED

### divergent
- **Means:** Two or more sets of values that each converge, on different values; differing floors that can all be met are not divergent.
- **Authority:** Owner statement 2026-11-14 (divergence between converged sets); OR-6b, applied by OD-66 (d) (owner answers 2026-11-14, fifteenth set).
- **Not:** any disagreement between two tiers — OR-6, OR-6c (PS:6378) — narrowed by OD-66 (d).
- **Status:** RULED

### verified
- **Means:** Depends on the column. A source's `verification_status = 'VERIFIED'`: the document was obtained and its recorded metadata read from it. An extraction's `extraction_status = 'verified'`: the figure was checked against a recorded full-scope reading. The two are independent.
- **Authority:** D-0157; OR-11a; schema CHECKs on `evidence_sources.verification_status` and `source_value_extractions.extraction_status`.
- **Not:** existence only — DR-2026-05-13:12; `governance/project-instructions-v10_14.md:148` — superseded · `UNVERIFIED-1`, `VERIFIED-1`, `VERIFIED-2`, `UNVERIFIED-2`, `VERIFIED-WITH-CORRECTION` — retired (see retired vocabulary) · alias provenance VERIFIED-GLOSSARY / -NATIVE / -CROSS — a separate vocabulary (DR-2026-07-25).
- **Status:** DERIVED

### covered
- **Means:** Of a source: read, its information extracted, then verified. Only then does it count as covered.
- **Authority:** Owner rulings 2026-10-30 (PS:4832).
- **Not:** an adversarial pass with a row per review angle (the run-pipeline skill's "lens"; unnamed, thirteenth entry [OPEN]) — run-pipeline skill:460-461 — say "the adversarial pass is complete" · a full reading that covers a source-parameter pair — run-pipeline skill:179 — say "the reading covers the pair" · search or jurisdiction coverage — F3 (`coverage`).
- **Status:** RULED

### floor
- **Means:** No single sense governs. For the lowest figure the guidebook shows, the owner's later and repeated word is **minimum**; other live senses are listed below.
- **Authority:** none fixes "floor" for the figure: Owner statement 2026-11-14 (last) — three terms: best, most common and floor (the reading "code floor" is the recorder's, unratified); Unification 2026-11-14 U3 uses "minimum".
- **Not:** codes agreeing as the "regulatory floor" — DR-2026-07-12-evidence-cell-state:22 — superseded (codes agreeing is most common practice) · "convergence of floors" — DR-2026-07-20:33 — superseded · "most-accommodating floor selection" — DR-2026-07-21-option-a:33 — superseded · a source's lower-bound claim (`>=`; "anchoring floors", "floor claim") — OR-6b, OR-22 — say "lower-bound claim" · `code_floor_only` — a flag (T6-only basis), see regulatory stratum · `floor_mean()` — integer floor of a mean · `min_items` / `no_floor` / `floor_basis` — a check's minimum subject count (`CLAUDE.md` rule 7a) · capability floor (Opus-class or above) — say "model-class minimum" · identifier floor — the spent-identifier high-water mark.
- **Status:** OWNER DECISION NEEDED

### minimum
- **Means:** The least accommodating value in the parameter's accessibility direction, taken over the code stratum, or over all identified values where there is no code data; a factual data point shown beside the mode, median and maximum. It may be the numerically highest figure.
- **Authority:** Owner answer 2026-11-14 — the minimum is the code stratum's lowest value …; Owner statement 2026-11-14 (last) — the figures run in the parameter's accessibility direction; Unification 2026-11-14 U3, U4.
- **Not:** the numerically lowest figure — withdrawn ([CORRECTION], PS:6893) · a source's word "minimum" or "at least" — a lower-bound claim, not the guidebook's minimum · the prose rung "Ideal → Best Practice → Acceptable → Minimum" — prose-style-checker skill:6, :53 (both copies) — retired (OD-60; "acceptable isn't relevant") · `is_code_minimum` "= Tier 6" — `architecture/d0139-amendment-1.md:153` — historical. Which tiers form the "code stratum" is not ruled (Owner decisions needed).
- **Status:** RULED (definition); scope OWNER DECISION NEEDED

### best practice
- **Means:** The most accommodating value or approach the research has identified for a parameter in its context; the same as "ideal" and "most accommodating". It is an output of the determination, not a label on an input; where only code informs it, code determines it and the weaker marker says so. Exception: where research shows the more accommodating value leads to worse results, the research wins.
- **Authority:** Owner rulings 2026-10-30; Owner statements 2026-11-06; Owner statement 2026-11-14 (later still) — best practice, ideal and most accommodating are one definition; Unification 2026-11-14 U1, U6; OD-62 (no rename).
- **Not:** the most common value — say "most common practice" · selected by the evidence hierarchy — DR-2026-05-24:12 — superseded 2026-11-19 · only Population-Mode anchored values at full strength — `governance/evidence-architecture.md:120` — stale against U6 · code-only best practice is an error — `governance/adversarial-use-framework.md:85`, `governance/mission-PROVISIONAL.md:49` — retired · a rung below "Ideal" — prose-style-checker skill:6, :53 (both copies) — retired · `best_practice_synthesis` as a required field — `skills/multilingual-research_SKILL.md:346` — no such database object · BPC (Best Practices Compendium) — `skills/functional-deficit-researcher_SKILL.md:210` — frozen corpus · `v_best_practice` — the view of live `stated` and `provisional` specification rows (name kept, OD-62).
- **Status:** RULED

### most common practice
- **Means:** Where the identified values come together (convergence, within 2%); the mode of the values shown. Distinct from best practice.
- **Authority:** Owner statement 2026-11-14 — convergence means values coming together; Unification 2026-11-14 U2.
- **Not:** best practice — Owner rulings 2026-10-30 ("best practice =/= most common") · the regulatory floor — DR-2026-07-12-evidence-cell-state:23.
- **Status:** RULED

### thin
- **Means:** A basis that does not directly concern the people the value is shown for and is conjecture, including the project's own inferences; it takes the warning sign in place of a circle.
- **Authority:** Owner statement 2026-11-14 (last) — thin means …; Owner statement 2026-11-14 (last) — the project's own inferences are conjecture; `governance/tier-system.md` §5.
- **Not:** few sources ("thin base", `[THIN BASE]`) — evidence-auditor skill:47, gap-driven-mining and multilingual-research skills — retired · the IntD proxy "THIN-BASE disclosure" — `governance/population-taxonomy.md:47`, `governance/adversarial-use-framework.md:103, :121` — superseded · search status THIN — `governance/jurisdiction-philosophy.md:58` — say "search returned little". Whether a `provisional` parameter-by-disability-lens is thin is not yet ruled (tier-system §5).
- **Status:** RULED

### grey
- **Means:** Grey-literature basis. `evidence_type = 'grey'` is computed to T3; a grey basis at any tier takes the warning sign in place of a circle.
- **Authority:** `governance/tier-system.md` §5; Owner correction 2026-11-14 (last); `derive_tier`.
- **Not:** a quasi-tier beside the ladder — `governance/functional-taxonomy.md:359` · ○ for grey — the stale marker carriers (see marker). Which stored fact (`evidence_type`, `source_type`, `grey_flag`, `metadata_quality`) makes a basis grey at a tier other than 3 is not ruled (Owner decisions needed).
- **Status:** OWNER DECISION NEEDED

### unverified
- **Means:** For the warning sign: a source that could not be retrieved, stored `verification_status = 'UNVERIFIED'`.
- **Authority:** Owner statement 2026-11-14 (last) — grey, thin and unverified sources are kept, and carry a triangle warning; `governance/tier-system.md` §5.
- **Not:** ○ for unverified — evidence-auditor skill:47, :55; run-pipeline skill:162-163, :202 — retired · `UNVERIFIED-1`, `UNVERIFIED-2` — retired. Whether a retrieved source stored UNVERIFIED for identity or edition also takes the warning sign is OD-99, referred.
- **Status:** OWNER DECISION NEEDED

### provisional
- **Means:** A state of a parameter-by-disability-lens: computed, rich enough for a qualified answer but below `stated` (thin evidence in the 2026-09-09 sense).
- **Authority:** OD-10 (owner answers 2026-11-12, second set); Owner statements 2026-12-07 (tenth, thirteenth); `specifications.state` CHECK.
- **Not:** a re-read owed — a reading's own status (OD-10) · "a stage" — run-pipeline skill:439 — collides with the spine · Co-1-only synthesis — `governance/pre-stage-a-decisions.md:69` — superseded (Co-1 alone can be `stated`) · `slugs.status` PROVISIONAL, retired decision status (now PROPOSED), document and link statuses — F3 · owner-reviewed-with-note triple — `identity_need_icf.state`.
- **Status:** DERIVED

### stated
- **Means:** A state of a parameter-by-disability-lens: the evidence is sufficient for the answer shown.
- **Authority:** `specifications.state` CHECK; `CLAUDE.md` §6; Owner statements 2026-12-07 (tenth, thirteenth).
- **Not:** an owner-accepted triple — `identity_need_icf.state` · how explicitly a source names a referent — `extraction_relations.stated` ('named', 'unnamed', 'inferred') · `STATED-ABSENT` — `v_scan_ledger`.
- **Status:** DERIVED

### pending
- **Means:** A state of a parameter-by-disability-lens: nothing yet states a value (a grey-only basis stays here). No row is stored for it.
- **Authority:** `specifications.state` CHECK; OD-08 (PS:5509); `governance/tier-system.md` §8.
- **Not:** judged to apply, awaiting the owner — `identity_need_icf.state` · `pending_assessment`, `connections.status` PENDING, `supersession_check` terminal pending, `[UNVERIFIED-PENDING]`, "CHECK: pending" — F3 / F4.
- **Status:** DERIVED

### parameter-by-disability-lens states
- **Means:** The four values of `specifications.state` (`stated`, `provisional`, `pending`, `not_applicable`), read as states of a parameter-by-disability-lens; `pending` and `not_applicable` are not stored as rows.
- **Authority:** Owner statements 2026-12-07 (tenth; thirteenth, whose reading of the unit as parameter-by-disability-lens is an [ASSUMPTION]); `specifications.state` CHECK; OR-1; OD-08.
- **Not:** "cell states" — `CLAUDE.md:371` and §§2, 6, `governance/mission-and-epistemics.md`, run-pipeline skill — stale (eighth and tenth entries) · "evidence-state machine" — `governance/evidence-methodology.md:112` · stated / provisional / silent / contested — `architecture/schema-spec.md:123` — retired · jurisdiction "three-cell-state" — `architecture/d0139-amendment-1.md:163` — say "jurisdiction presence".
- **Status:** RULED

### independent
- **Means:** No sense governs across uses.
- **Authority:** none.
- **Not:** independent evidentiary roots — DR-2026-07-13 genealogy:15 (roots-count superseded in part 2026-11-19) · ICCT verdict INDEPENDENT ("different physical variables") — DR-2026-07-20 ICCT:54 · an adversarial pass by another model — DR-2026-09-26:812 (OQ-1 open) · adversarial review angle "L3 Independence" (unnamed "lens") — DR-2026-08-19:540 · use-mode "independent / assisted / collective" — `governance/functional-taxonomy.md:349` — retired-live.
- **Status:** OWNER DECISION NEEDED

### source
- **Means:** In evidence prose, an admitted document: one `evidence_sources` row carrying its reference ID. A place to look for evidence is a research target, not a source.
- **Authority:** D-0172 ("base_sources is a registry of research TARGETS … neither evidence nor research"); owner 2026-08-27 ("the evidence item is the SOURCE").
- **Not:** `base_sources` — a ruled target registry with no table today — say "research target" · `source_locators` (clue and identifier index) — F3 · `source_type` vs `evidence_type` vs `co1_source_type` — F3 · `standard_evidence_based`, `national_framework` — `governance/pre-stage-a-decisions.md:42` — retired spellings.
- **Status:** RULED

### evidence
- **Means:** The stage that records research: what was found, its identity and its verification. Where admission is decided, at evidence or at judgment, is not settled.
- **Authority:** `CLAUDE.md` §3; Owner statement 2026-11-28 (sixth) — what evidence and judgment are.
- **Not:** "evidence item" as the extracted claim — superseded (owner 2026-08-27: the evidence item is the source; the extraction is judgment's) · "evidence-state" for parameter-by-disability-lens states — `governance/evidence-methodology.md:112`.
- **Status:** OWNER DECISION NEEDED

### mode
- **Means:** Two ruled senses, told apart by form: "Universal Mode", "Population Mode", "Person Mode" are the display names of the design scales; "the mode" of a figure set is the statistical mode (most common practice).
- **Authority:** Item V (DR-2026-07-12-evidence-architecture-unification.md:78, ratified 2026-07-13); Unification 2026-11-14 U4 (owner: "minimum, mode, median, maximum").
- **Not:** Mode P, Mode S, MODE-S-ONLY — retired (see retired vocabulary); `mode_s_trigger` still carries it · `source_scans.mode` — F3 · INLINE / BATCH run modes, integrity Mode 1–3, matcher and script modes — say "run mode", "integrity mode" · navigation, reading, audience and teaching modes — say "page view" or "reading path" · "all three modes" for populations, access needs and ICF — PS:1236 — superseded; the owner now calls these "approaches" (F1) · `design_mode` values `population_based` / `person_specific` — architecture files — historical. Whether D-0003's "Tier 0/1/2" is renamed to "mode" or "scale" is the ninth entry's [OPEN].
- **Status:** RULED

### design scale
- **Means:** Whom a determination is for: universal, a population, or a person; one column of a specification.
- **Authority:** schema `specifications.design_scale` CHECK; OD-48 ("whom it is for", owner ratification 2026-11-19); Item V for the display names.
- **Not:** "Design Hierarchy", "Three-Tier Design Hierarchy" — `governance/evidence-methodology.md:73`, `governance/adversarial-use-framework.md:31`, D-0003 — retired names · "tier values" — `architecture/schema-reconciliation.md:96` · scale-directness — `governance/evidence-architecture.md:86` — a different referent; say "directness". The owner's word "individual" for the third value (2026-12-02) is recorded, not applied to the schema.
- **Status:** DERIVED

### universal
- **Means:** As a design scale, a determination for everyone (OD-48); as an adjective, inclusion of persons with disabilities.
- **Authority:** OD-48; `CLAUDE.md` §9; OD-31 (`design_scale = 'universal'` replaces identity `ALL`).
- **Not:** universal design as code compliance, "the floor" — `governance/mission-and-epistemics.md:66`, `governance/mission-PROVISIONAL.md:117`, `schemas/enums.py:249`, `governance/legal-regulatory.md:53` — stale against OD-48 and U6 · Universal Mode as the home of T4–T6-only determinations — `governance/evidence-architecture.md:121` — superseded (U6).
- **Status:** RULED

### ALL
- **Means:** Not an identity. A provision for everyone is `design_scale = 'universal'`, held once.
- **Authority:** OD-31 (owner answers 2026-11-12, fourth set).
- **Not:** a scope marker or an identity a figure reaches — `governance/population-taxonomy.md:64`, OR-1b — superseded · "universal applicability", "all stages" — `schemas/enums.py:482, :273, :286` · an umbrella identity in coverage — `.claude/commands/batch-done.md:111`. The `base_taxonomy_identity` row `ALL` is still `active` (data, against OD-31).
- **Status:** RULED

### axis
- **Means:** Ordinary English only (a dimension). Never the name or code of a vocabulary layer.
- **Authority:** owner 2026-08-18 (`CLAUDE.md` rule 0, "a bad coined term"); RULE "Axis" is descriptive vocabulary (PS:800); owner ruling 2026-09-13 ("'AX-' for ICF should never ever exist anywhere").
- **Not:** the ICF-demand layer `axes`, `AX-*` codes, `axis_code` — retired; `governance/functional-taxonomy.md:139`, `terms.scope_note` AX- values still carry it · "Axis 1" / "Axis-2" — `governance/population-taxonomy.md:9, :23` — say "access needs", "identity set" · "evidence axes" and `single_axis` — retired with the old convergence test; the enum value remains (F3).
- **Status:** RULED

### access need
- **Means:** What the environment must do for a person (ICF environmental factors); one of the three disability-lenses (with identity and ICF code), the owner's first-entry "approaches for processing the information".
- **Authority:** owner 2026-08-25 (`access_needs.design_obligation`, PS:1119); disability-lens ruling 2026-08-28 (`CLAUDE.md` §6); Owner statements 2026-12-07 (first, thirteenth).
- **Not:** a tagging "Axis 1" — `governance/population-taxonomy.md:23` · a group of people — `governance/population-taxonomy.md:16` · a person's own functional needs — `governance/mission-and-epistemics.md:62` — say "the person's needs" (Person Mode).
- **Status:** RULED

### confidence
- **Means:** In evidence prose, what the marker grades; agreement between values does not raise it.
- **Authority:** `governance/tier-system.md` §§5, 8; Owner statement 2026-11-14 — convergence means values coming together.
- **Not:** "the converged claim carries higher confidence" — `governance/evidence-methodology.md:245` — retired · columns named `confidence` with disjoint vocabularies — F3.
- **Status:** RULED

### functional demand
- **Means:** The person's functional demand (ICF body functions and activities), the opposite side from an access need's obligation; its layer is retired and has no table.
- **Authority:** owner 2026-08-25 (PS:1118, :1122).
- **Not:** a demand the environment places — `governance/functional-taxonomy.md:140, :148` — retired.
- **Status:** RULED

### root
- **Means:** The origin of a value: an in-corpus root is `root_ref_id`; `root_id` points only into `external_root_registry`.
- **Authority:** RULINGS R24; migration 114; schema.
- **Not:** `root_id` resolving to a ref_id — superseded (PS:4450).
- **Status:** DERIVED

## Retired tokens (section 6; one line each, see `governance/retired-vocabulary.yaml`)
- `UNVERIFIED-1`, `VERIFIED-1`, `VERIFIED-2`, `UNVERIFIED-2`, `VERIFIED-WITH-CORRECTION` — see `governance/retired-vocabulary.yaml`.
- `Mode P`, `Mode S`, `MODE-S-ONLY` — see `governance/retired-vocabulary.yaml`.
- `two-marker scheme` — see `governance/retired-vocabulary.yaml`.

## Owner decisions needed (F2)

1. **anchor (mining sense).** Competing: evidence grounding a determination (tier-system §8, `CLAUDE.md` §6) vs a confirmed source that citation mining or supersession checking starts from (citation-miner and run-pipeline skills, `scripts/db.py:1753`, `supersession_check.anchor_tier`). Memberships differ (any confirmed T1–T3 source vs a graded ground). Recommendation: keep "anchor" for evidential grounding; name the mining seed by its relationship, **"citation-mining source"** (and "supersession-check source"); `anchor_tier` would read `mined_source_tier` only if the column is ever renamed.
2. **floor (as a figure).** Competing: the owner's "best, most common, and floor" (2026-11-14), read by the recorder as the code floor; the owner's later "minimum" for the same figure (U3); and a source's lower-bound claim (OR-6b, OR-22). Carriers: PS:6765-6767; `governance/mission-and-epistemics.md:46, :66`; DR-2026-07-12-evidence-cell-state:22; DR-2026-07-20:33; DR-2026-07-21-option-a:33; `governance/owner-browser.yaml:356, :779`. Recommendation: "minimum" for the figure; **"lower-bound claim"** (or "source-lower-bound") for a source's `>=` statement; keep "floor" only in compounds that name their thing (`code_floor_only`, `min_items`/"check-floor", "model-class floor").
3. **minimum (scope of "code stratum").** Competing: T6 only (PS:6947); T4–T6 (PS:6976); T4 as the "code side" (PS:8791, OD-94 referred); `evidence_type = 'code'` (PS:9383); `tier >= 4` (PS:9229). Two live queries disagree. Recommendation: name the set by its relationship, **"code-stratum minimum"**, and fix its tier membership once, in `governance/tier-system.md`, by owner answer; until then a query states which set it uses.
4. **grey (which stored fact).** Competing columns: `evidence_type = 'grey'` (T3 only), `source_type = 'grey'`, `grey_flag`, `metadata_quality = 'GREY'`; tier-system §5 says "grey (any tier)". Recommendation: the owner names one column as the ⚠ trigger; a hyphenated term for the trigger, **"grey-basis"**, read from that column only.
5. **unverified (OD-99).** Competing: could not be retrieved (owner 2026-11-14) vs retrieved but identity or edition unconfirmed (PS:8846, referred). Recommendation: answer OD-99; if both take ⚠, keep "unverified"; if only the first, call the second **"edition-unconfirmed"**.
6. **evidence (where admission sits).** Competing: `CLAUDE.md` §3 (evidence holds what was admitted) vs the owner's 2026-11-28 statement that judgment "will … determine admissible", which the ledger flags may move admission (PS:9108-9109). Recommendation: the owner says which stage admits; name the two acts by their relationship, **"evidence-recording"** and **"judgment-admission"**, so neither word carries both.
7. **independent.** Competing: root independence of evidence; ICCT verdict "different physical variables"; an independent adversarial pass (OQ-1 open); adversarial review angle L3 (an unnamed "lens", thirteenth entry [OPEN]); use-mode. Recommendation: **"root-independent"** for evidence counted on separate roots; **"variable-independent"** for the ICCT verdict; **"model-independent pass"** for OQ-1.

Kept open, not answered (owner's [OPEN] items touching F2): the ninth entry's question whether design-mode "Tier 0/1/2" (D-0003 and the skills that use it) keeps the word or becomes "mode" or "scale"; tier-system §5's not-yet-ruled list (⚠ in a derived figure; whether a `provisional` parameter-by-disability-lens is thin; PROXY grades; vetting; a single clinician's unvetted opinion).
