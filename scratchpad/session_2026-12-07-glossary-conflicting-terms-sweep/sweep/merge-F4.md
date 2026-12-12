# merge-F4: id spaces, process words, retired-live tokens and the remainder

Family F4 of the merge in `GLOSSARY-SPEC.md`. Session `session_2026-12-07-glossary-conflicting-terms-sweep`, written 2026-12-07.
Governing authority: the thirteen "Owner statement 2026-12-07" entries at the end of `references/project-standards.md` (first to thirteenth; the tenth names the parameter-by-lens, read as parameter-by-disability-lens under the thirteenth entry's [ASSUMPTION]; the eleventh asks for hyphenated relationship terms in every recommendation; the twelfth makes an item number a position until launch; the thirteenth splits "lens" into reader-lens and disability-lens and makes bare "lens" no name), then later-over-earlier owner rulings, then the live schema, then `CLAUDE.md`. Every other file is a carrier.
Distinct tokens merged in Part 1 (re-run, do not trust a typed figure):
`grep -c '^### ' <(sed -n '/^## Part 1/,/^## Part 2/p' scratchpad/session_2026-12-07-glossary-conflicting-terms-sweep/sweep/merge-F4.md)`
Glossary entries in Part 2: `grep -c '^### ' <(sed -n '/^## Part 2/,/^## Owner decisions needed/p' scratchpad/session_2026-12-07-glossary-conflicting-terms-sweep/sweep/merge-F4.md)`
OWNER DECISION NEEDED entries: `grep -c '^- \*\*Status:\*\* OWNER DECISION NEEDED' scratchpad/session_2026-12-07-glossary-conflicting-terms-sweep/sweep/merge-F4.md`

Line numbers below were re-read on 2026-12-07 with `grep -n -F`/`git grep -n -F`. Where a slice report gave a line that has since moved, the re-read line is given. A citation not re-read is tagged `[UNVERIFIED: slice]`.

## Derivation of the F4 remainder

Method: take the 269 lines of `token-index.tsv`; remove every line whose head token (or a variant listed in that token's slice heading) is named in the F1, F2 or F3 list of `GLOSSARY-SPEC.md`; remove every line reported by `s5` (F3 takes "every token from `s5-code`") and every line that is a column, table, view or enum value (F3 takes `<table>.<column>`, view and table names, and key-collision blocks on keys); keep every token F4 is named for (id spaces, gap, batch, check, gate, level, mining, session counters, retired-live). Count the kept lines with
`sed -n '/^```f4-remainder/,/^```$/p' scratchpad/session_2026-12-07-glossary-conflicting-terms-sweep/sweep/merge-F4.md | grep -vc '^```'`

```f4-remainder
"/" and "+" in codes
[a-z]-nn codes and other short identifiers
a-size
adjudicate
audience
audience / role / chair / door / view
audit.yml
b-codes
band
basis
batch
battery
bucket
c-codes
canonical
check
check / meta-script / verdict tokens
check and rule ids r/c/t/g/d
claude.md rule and section numbers
closure
co / co-
co-production
collection
condition
conflict / domain
connection
contract
criterion
cross-population
cross-stage
d- / r- / ent- / a- prefixes
d-codes / decision vs decision record
d-n
decision
delta
dimension
doctrine sha
doctrine_sha / [doctrine: sha]
e-##
e-n
enforcer
entry
exact
exhausted
f-codes
facet vs section (spec page)
fdr
fixed by hand
freshness window
gap
gate
grade
grain
handoff
handshake
i-codes
infrastructure
instrument
insufficient
layer / level
lead
level
locator
matrix
migration
mining
model
notation vs unit
od- / oq- codes
od-n
p-codes
p1 / p1+p2+p3
pair
pass
persistence
phase
profile
provenance
proxy
proxy / proxy
r-codes
r-n
r-numbers
rc / pass_id / t-nn namespaces
re_entry
register
route
rule #n / rule n
rule and item identifiers
selftest
skim / skimmed / preliminary
spine
state
subject
substrate
synthesis
t-codes
t-n / d-n / r-n / od-n / or-n
t1…t9 / t-nn
target
taxonomy
topic
translation (stage placement)
umbrella
unverified-1
version
within
```

Mixed lines kept here for one half only: `audience / role / chair / door / view` (role is F3), `conflict / domain` (domain is F3, s5), `layer / level` (layer is F1), `e-##` (the item-code sense and the owner's code scheme are F1; F4 holds the id space and its collisions).

Borderline lines handed to another family (one-line pointers, no entry here): `co-primary` (F2, a listed variant of Co-1 in s2a:25); `divergent` (F2, merges with convergent); `stratum` (F2, regulatory stratum); `navigation mode vs question mode vs dc-6 questions-led` (F2, mode); `most common practice` (F1 practice / F2 best practice); `evidence item`, `evidence / judgment (stage boundary)`, `lpa / id / com / all / sen–oad–chd (identity codes)`, `mob`, `move / ves`, `medical`, `topic / slug` (F1: item, stage, identity, population, reader-lens and disability-lens, slug); `closed-deleted / closed- gap statuses`, `int vs iso`, `label / local_ref_id`, `ref_id`, `ref_id format`, `summary / evidence_summary`, `claim_type`, `base_taxonomy_ names`, the five `jurisdiction ...` lines, `retired` (status values `retired`/`RETIRED`/`deprecated`), and the s5 lines `attestation`, `crossing`, `ledger`, `domain`, `tombstone`, `writable_tables` (F3).

The tenth entry closes the eighth entry's [OPEN] on the name of the unit (written here "parameter-by-disability-lens", per the thirteenth entry, ACTION (2), and its unratified [ASSUMPTION]); the thirteenth entry's [OPEN] on a name for the adversarial and render senses of "lens" is left open; F4 meets it only under `state`, where the four values are the states of a parameter-by-disability-lens and "cell state" is a stale sense.

---

## Part 1 — REGISTER

### `[A-Z]-NN`, E-##, E-n (prior-version item codes and the other E-spaces)
Type: key-collision (five live numbering systems share the shape).
- prior-version item code | "`E-08 Corridor Clear Width (≥1200 mm Minimum on All Primary Routes)`" | CLAUDE.md:451 | s1, s4b | retired
- same, still used as a reference | "the evidence table for A-03" | skills/voice-style_SKILL.md:111 | s1 | retired-live
- entity type, renamed ENT-## | "The repo used `E-##` in **two unrelated numbering systems**" | decisions/DR-2026-07-21-entity-code-namespace-rename.md:12 | s4b, s2a | retired (ENT-## live, governance/conceptual-model.md:13)
- B1 epistemic requirement | "namespace was left intact" | decisions/DR-2026-07-21-evidence-architecture-option-a-execution.md:95 | s4b | live
- base-population plan decision E1–E12 | "| E1 (DG-NON) | A concept first met outside English" | references/project-standards.md:5049 | s3b | live
- render-contract element | "elements E0–E16, rules C1–C11, invariants I1–I6" | .claude/skills/run-pipeline/SKILL.md:416 | s1 | live
- run-pipeline rule E1/E4 | "is derived by `v_term_names` (E1)" | .claude/skills/run-pipeline/SKILL.md:76 [UNVERIFIED: slice] | s1 | live
- economics evidence tier | "| E-1 | Peer-reviewed studies, systematic reviews |" | .claude/skills/economics-researcher/SKILL.md:43 | s1 | live
- ratification execution-register item | "(register E9)" | decisions/RATIFICATION-RECORD-2026-07-21.md:132 | s4b | live in record
- the owner's new code scheme (category letter + item number) | "so a ramp can have a code like C-04" | references/project-standards.md:9529 | owner second entry | live (F1 holds it)
Governing: an `[A-Z]-NN` code met in the corpus is prior-version content (CLAUDE.md §7, :454 "Treat every `[A-Z]-NN` code you meet as prior-version content"); the owner's second and third 2026-12-07 entries keep that and add a new scheme that takes no prior letters; the twelfth makes the new number a position in its category, provisional until the website is live (its remaining [OPEN] items stay open). F1 writes the code-scheme entry.
Stale carriers: skills/voice-style_SKILL.md:111; governance/retired-vocabulary.yaml:973-980 (deferred entry "E-01 .. E-20 (entity codes)", which still calls `items.item_code` "a live" key though `items` is dropped). [UNVERIFIED: the owner's second entry refers to "the `item_code` entries" of retired-vocabulary.yaml; the file holds only that deferred entry.]

### T-n, T1…T9, T-NN, T-codes
Type: key-collision / homonym.
- evidence tier T1–T6 | "The Guidebook's evidence tiers run T1–T6" | governance/tier-system.md:11 | s2a, s4a, s4b | live
- held tension [T1]–[T8] | "Amendments are annotated **[T1]–[T8]**" | governance/functional-taxonomy.md:20; "### T3 — Frameworks vs lived experience" governance/held-tensions.md:145 | s2a, s4b | live
- task of the 2026-10-23 workplan | "Pieces of work in the 2026-10-23 resolution workplan" | governance/owner-browser.yaml:120 | s2b | live
- task T-NNN of the bidirectional plan | "carried, not judged, until T-127" | governance/check-registry.yaml:1400; task table workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md §3 | s2b, s4a | live
- task in the ledger | "SUPERSEDED IN PART (marked 2026-11-15, T-001)" | architecture/navigation-modes.md:3; "Until T-117 lands" governance/tier-system.md:81 | s4a, s2a | live
- pre-Stage-A doctrinal decision | "## Decision T-03 · Co-1 tier encoding" | governance/pre-stage-a-decisions.md:32 | s2a, s3a | superseded
- temporal validator check T-01–T-12 | "| T-03 | Supersedence cycles | ERROR |" | governance/time-model.md:174 (validator deleted 2026-08-20, :157) | s2a | spec only
- throughline T-NN | "throughline_id   TEXT PRIMARY KEY,           -- T-NN" | architecture/d0139-amendment-2.md:311 | s4a | unmarked
- workplan throughline T1–T5 | "throughlines T1–T5 retained" | decisions/DR-2026-08-19-research-restart-operative-instrument.md:35 | s4b | superseded
- a tooling batch | "tooling T1 (scan contract and vocabulary lifecycle" | governance/stage-map.yaml:71 | s2b | live
- payload labels T0, T1–T7 | DR-2026-05-28-c-population-junctions-governance-close.md:34; DR-2026-09-26-recurring-defect-shapes-remediation.md:332 [UNVERIFIED: slice] | s4b | live in record
Governing: an unqualified T1–T6 is the evidence ladder (owner ninth entry, ACTION (1)). Every other T-space is qualified by its register.
Stale carriers (unqualified T in a non-tier sense beside tier text): governance/functional-taxonomy.md:20 and its section tags; governance/stage-map.yaml:71.
Collisions: T1–T6 tier × [T1]–[T8] held tension × T-1…T-8 task × T1–T5 throughline; T-001 (task) × T-01 (throughline, temporal check); T-NN matches the item-code regex.

### D-n, D-NNNN, D- prefixes, decision, Decision Record
Type: key-collision + synonym-split.
- decisions-register id D-NNNN | `decisions.decision_id` (schema) ; "D-0170 adopted a **fourth** lens" references/project-standards.md:3521 [UNVERIFIED: slice] | s2a, s3b, s4a, s4b | live
- decision category D-DOCT…D-PRES | `decisions.category` CHECK (D-DOCT, D-METH, D-SCHEMA, D-OP, D-PRES) | schema | s2a, s3b | live
- workplan data step D-n | "lens tagging (D-2) fills every relevant model" | references/project-standards.md:4630 | s3b, s2b | live
- catalogue-plan decision D1–D13 | "D1: yes figure from source filed by another slug allowed" | references/project-standards.md:4396 | s3b | live
- Definition-of-Done line D-27 / done-line D-02 | references/project-standards.md:5903, :8992 [UNVERIFIED: slice] | s3b, s3c | live
- pre-Stage-A decision D-03 | "## Decision D-03 · Co-1 operational role" governance/pre-stage-a-decisions.md:99 [UNVERIFIED: slice] | s2a, s3a | superseded
- lettered decision D-E, D-A/D-D | governance/mission-and-epistemics.md:44 [UNVERIFIED: slice] | s2a, s4b | live
- doctrine delta id | "\"delta_id\": \"D-2026-06-evidence-ladder\"" | governance/doctrine-deltas.json:8 | s2a | live
- design-document series D-NAV, D-TMPL, D-SCHEMA | "| D-NAV-001 | Four-door homepage entry model | D-NAV | DG-REVIEW |" | architecture/navigation-modes.md:312 | s4a | superseded in part
- workplan directive D-1 | DR-2026-08-24-scaffolding-is-phase-specific.md:29 [UNVERIFIED: slice] | s4b | superseded in part
- Decision Record file DR-YYYY-MM-DD-slug | "standalone Decision Records, analogous to ADRs" | architecture/project-architecture-guidebook-v2.3.md:43 [UNVERIFIED: slice] | s4a, s4b | live
- three homes per decision | DR-2026-09-11-adjudication-delegated-medical-lens-enforced.md:15-16 [UNVERIFIED: slice] | s4b | live
Governing: D-NNNN is `decisions.decision_id` (DERIVED); a DR is a file in `decisions/`; rulings live in the ledger (`references/project-standards.md`). Register file `_archived/data/decisions/decision_register.yaml` is archived (s4b: register stopped at D-0188).
Collisions: D-2 × D2 × D-0002; D-03 × D-0003; D-SCHEMA as category value and id series (architecture/schema-reconciliation.md:92 [UNVERIFIED: slice]).

### OD-n, OQ-n
Type: key-collision.
- DR-2026-08-19 §9 owner decision OD-1…OD-12 | "RATIFIED 2026-08-19 … as OD-1 of §9" | decisions/DR-2026-08-19-research-restart-operative-instrument.md:89 | s3b, s4b | mostly spent
- 2026-08-22 plan decisions OD-A…OD-G | "The owner decision batch OD-A … OD-G" | same file :323 | s4b | decided
- 2026-11-12 owner decision register OD-01… | "OD-02: pages in English" | references/project-standards.md:5422; register `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md` §8 (line 384) | s3b, s3c | live
- OD-10 twice | "abolished 2026-08-19 by OD-10 item 4" governance/pipeline-contract.yaml:348 vs "OD-10 (answered 2026-11-12)" governance/pipeline-contract.yaml:179 [line re-read: the 2026-11-12 OD-10 text sits in the re_entry `when:` lines 179/269] | s2b | live
- OD-17 pending and done | "Ratifying the corrected contract is owner decision OD-17." governance/pipeline-contract.yaml:7; "OD-17 ratified the" :396 | s2b | live
- OQ-n | "retire the `decisions` table / YAML register" (OQ-5) references/project-standards.md:4156 [UNVERIFIED: slice] | s3b, s4b | live in record
Governing: none picks a default. The live register is REMEDIATION-WORKPLAN §8 with answers in the ledger; the 2026-08-19 series is spent.
Stale carriers: governance/pipeline-contract.yaml:7 and :396 (OD-17 both pending and ratified; `ratified: false` at :3 per s2b [UNVERIFIED: slice]); :348 vs :179 (two OD-10s in one file).
Collisions: OD-2 × OD-02; OD-5 (2026-08-19) × OD-05 (2026-11-12); OD-10 × OD-10.

### OR-n, OW-n
Type: single space (s3b lists OR-n and OW-n as one stable meaning).
- owner prompts of the 2026-10-23 workplan §4 | "OR-1 to OR-25 with their sub-parts, OW-1 and OW-2" | references/project-standards.md:4600 | s2b, s3b | live
- answers | "## Owner rulings 2026-10-29 — OR-1, OR-2, OR-3, OR-5 and OR-6 answered" | references/project-standards.md:4608 | — | live
- prompt home | "  - id: OR-1" governance/owner-browser.yaml:123; "  - id: OW-1" :908 | s2b | live
Governing: register is `workplan/2026-10-23-pipeline-resolution-workplan.md` §4 (line 70) and `governance/owner-browser.yaml`; rulings in the ledger. No collision found in the sweep (OI-n, OT-n, PQ-n are named "stable" by s3b).

### R-n, R-codes, R-numbers
Type: key-collision.
- research-contract rule R1–R17 | "  - id: R17" | governance/research-contract.yaml:337; "rule ids `R1`…`R17`" .claude/skills/run-pipeline/SKILL.md:34 | s1, s2b, s3b, s3c, s4b | live
- RULINGS register R1–R49 | "| R1 | Render apparatus" | workplan/pipeline-state-graph/RULINGS.md:43; "RULINGS R11" schemas/enums.py:177; "(RULINGS R5)" architecture/project-architecture-guidebook-v2.3.md:86 | s1, s2b, s3b, s4a | live
- spec-page render rule R1–R32 | ".md` R1–R32" .claude/skills/run-pipeline/SKILL.md:413; "the render rules R17 to R32" references/project-standards.md:9500 | s1, s3c | live
- owner rulings of 2026-08-18 and 2026-08-23 | "### R8 — \"axis\" is a descriptive word" | decisions/DR-2026-08-24-scaffolding-is-phase-specific.md:89 | s4b | live
- remediation-audit item | "Closes R6 (\"tier hand-set, not derivable\")" schemas/tier_derivation.py:7; "closing R2" schemas/evidence_state.py:11 | s1 | live comment
- schema representation R1–R5 | "| R1 | SQL DDL |" | architecture/schema-reconciliation.md:29 | s4a | unresolved
- project_rule id R-NNNN | "-- \"R-NNNN\"" | architecture/schema-spec.md:562 | s4a | historical
- room id R-ENT | "-- R-ENT, R-BA, etc." | architecture/d0139-amendment-2.md:56 | s4a | unmarked
- reconciliation R1–R4; render-audit R1–R3; findings R-01…R-17b; taxonomy fork R8 | references/project-standards.md:8442, :588 (s3a range), DR-2026-08-19:33, RATIFICATION-RECORD-2026-07-21.md:44 [UNVERIFIED: slice] | s3a, s3c, s4b | mixed
- bare R17 deferral | "deferred by a ruling (R17)" | governance/owner-browser.yaml:603 | s2b, s3b | live (register not named)
Governing: none. CLAUDE.md uses "R10" for the research contract (§7 trap) without defining bare R-n.
Stale carriers: governance/owner-browser.yaml:603 (bare R17); schemas/tier_derivation.py:7 and schemas/evidence_state.py:11 (audit R-numbers colliding with contract R6, R2).
Collisions: R5, R6, R7, R8, R11, R17 each name two or more rules.

### C-n, C7 / C07, C-codes
Type: key-collision.
- run_checks selftest C1–C10 | "`run_checks.py --selftest` C7 for registry basis refs" | CLAUDE.md:110; "C5  selection honours kinds" scripts/run_checks.py:24 | s2b, s4a, s4b | live
- test_db_integrity numbered check C01… | "Check `C07` now forbids the pattern." governance/pipeline-operations.md:116; `record("C07", …)` scripts/tests/test_db_integrity.py:644 | s2b | live
- decision_capture check C1–C9 | "C9 lives in `scripts/decision_capture.py`, not in `run_checks.py --selftest`" | decisions/DR-2026-09-11-adjudication-delegated-medical-lens-enforced.md:13 | s3a, s4b | live
- render-contract rule C1–C11; render-audit C1–C4 | .claude/skills/run-pipeline/SKILL.md:416 | s1, s3a | live
- UI component C-01–C-10 | "### C-01: Evidence Marker Badge" | architecture/page-templates.md:22 | s4a | superseded in part
- validate_db check (retired) | "C5  evidence_sources carrying NO stable identifier" | architecture/sqlite-data-layer.md:1085 | s4a, s4b | retired
- B1 storage criterion C-1.3, C-9.1 | architecture/storage-derivation.md:35, :56 [UNVERIFIED: slice] | s4a | historical
- ratification owner action C1; approval item C1; command C1(P); payload label C9 | RATIFICATION-PACKAGE-2026-07-12.md:99, references/project-standards.md:8668/8712 [UNVERIFIED: slice] | s3c, s4b | spent / live
- new item code C-04 (owner second entry) and prior-version C-NN | references/project-standards.md:9529; architecture/meta-scripts-spec.md:81 | s4a | live / retired
Governing: none. Stale carrier: governance/retired-vocabulary.yaml:196 ("why C5 lapsed", a test_db_integrity check) beside run_checks selftest C5.
Collisions: C7 × C07 (one zero apart, different scripts); C5 × C5 × C5; C9 × C9; C-04 new item × C-04 prior item × C-04 component.

### L1–L8, S1–S4 (adversarial review angles; name [OPEN]) and L0–L4
Type: key-collision.
- adversarial review angle (stale: bare "lens") | `adversarial_findings.lens` CHECK ('L1-existence' … 'L8-query-shape', 'S1-harm-reached-row' … 'S4-sequence') | schema | s2b, s3c, s4b, s5 | live
- layer abbreviation L0–L4 | "L0 ensures L1 works. L1 ensures L2 works." | architecture/meta-scripts-spec.md:97-98 [UNVERIFIED: slice] | s4a | live
- test id L01/L02 | "including L01, which caught this session's own dual-store divergence" | decisions/DR-2026-08-14-status-vocabulary-ratification.md:206 | s4b | live
- registry basis citing lens L1 | "basis: DR-2026-08-19 §7 adversarial pass, lens L1 (2026-08-19)" | governance/check-registry.yaml:639 | s2b | live
- S1/S3 in page templates | "per S1/S3" architecture/page-templates.md:147 | s4a (undefined) | unknown
- render lens of the run-pipeline skill | named in the thirteenth entry's [OPEN] beside the adversarial angles | — | unnamed (F1 writes it; pointer only)
Governing: the values are DERIVED (the CHECK on `adversarial_findings.lens`). The space has no ruled name: bare "lens" is not a name (thirteenth entry, reading 3), and its [OPEN] asks what to call these review angles (recommendation there, not a ruling: "adversarial-lens"). The entry says "S1 to S3"; the CHECK holds S1–S4 (`S4-sequence`, migration 118 per s5). F1 holds reader-lens and disability-lens.
Collisions: L1 (adversarial existence) × L1 (Layer 1) × L01 (test); "lens L1" in the registry (stale: bare "lens") sits beside the three disability-lens columns.

### P1, P1+P2+P3, P-codes
Type: key-collision.
- gap priority | `gaps.priority` CHECK ('P1','P2','P3') | schema | s2b | live
- jurisdiction ranking | "P1+P2+P3 of the jurisdiction ranking" | references/project-standards.md:4859 | s3b | live
- integrity-protocol mode | "**P1 — Mode 1, preventative prior structuring" | decisions/DR-2026-07-13-integrity-protocol-three-modes.md:12 | s4b | live
- pipeline-contract principle | "**P-1 — Stage spine.**" | decisions/DR-2026-07-13-pipeline-contract.md:24 | s4b | live in record
- P1.0 migration (071) | CLAUDE.md §6 "Migration 071 (the P1.0 migration)" | s3b | live
- hook id phase | "#### Hook P1.6" governance/citation-mining-protocol-memo-2026-05-11.md:29 [UNVERIFIED: slice] | s2b | superseded
Governing: none for bare P1. `gaps.priority` is DERIVED.

### rule N, rule #N, CLAUDE.md section numbers
Type: key-collision / scope-drift.
- CLAUDE.md rules 0–10 (§2) and sections 1–9 | CLAUDE.md:92 ff. | s1 | live
- Project Instructions standing rule #N | "PI standing rule #7" .claude/skills/citation-miner/SKILL.md:28; "rule #2 capability floor" .claude/skills/multilingual-research/SKILL.md:17 | s1 | live
- "rule #7 fields" = four gap columns | .claude/skills/gap-driven-mining/SKILL.md:196, :255 | s1 | live
- Standing Rule 2 = date format | "Date format convention (Standing Rule 2)" | schemas/temporal.py:15 | s1 | live
- stable named ids, not numbers | schemas/attestation.schema.json:18 [UNVERIFIED: slice] | s1 | live
- retired CLAUDE.md numbering (§2(b), rule 4b, old §7, old §1) | references/project-standards.md:829, :1630, :630, :1817 [UNVERIFIED: slice] | s3a | retired numbering in frozen entries
Governing: "rule N" with no qualifier is a CLAUDE.md rule (CLAUDE.md §2 numbers them 0–10). Carriers: the three skills and schemas/temporal.py above (PI or local numbering, unqualified "rule #N").

### Other document-local series: F-n, I-n, B-n, G-n, RC-n, A-…, CO-
Type: key-collision (each scoped to its document).
- F-n defect/finding lists | "The review's findings are F1–F11." | decisions/DR-2026-09-26-recurring-defect-shapes-remediation.md:82; F1–F9 DR-2026-08-19:41; F-5 DR-2026-08-31 [UNVERIFIED: slice] | s4b | mixed
- I-n invariants and inferences | "My inference I2 was WRONG and is struck." | decisions/DR-2026-08-24-scaffolding-is-phase-specific.md:214; I1–I5 RATIFICATION-PACKAGE-2026-07-12.md:43; I1–I6 render contract .claude/skills/run-pipeline/SKILL.md:416 | s4b, s1 | mixed
- B-n ratification items / epistemic requirements / prior item B-10 | "the B6 extraction substrate" | decisions/RATIFICATION-PACKAGE-2026-07-12.md:47 | s4b | mixed
- G-n doctrine gaps G1–G8, re-grain rules G1–G6 | s3a:383, s4b:364 | mixed
- RC-n: remediation class RC4/RC6 (CLAUDE.md:223, :436) × recheck id RC-NNN ("RECHECK_ID_PATTERN", schemas/doctrine_recheck.py:26) | s1 | live
- A-: access-need code `A-SIZE` ("served by the `A-SIZE` access need", decisions/DR-2026-07-23-population-schema-replace.md:45) × prior item category A × governance document ids A3…A13 | s2a, s4b | live / retired
- CO-: Change Order CO-0009 × Co-1 tier × ref_id prefix Co1-NN | architecture/sqlite-data-layer.md:1067, :247 [UNVERIFIED: slice] | s4a | historical / live
Governing: none; each code is resolved only by its document.

### session numbering and working-session counters
Type: retired-live (stale senses of session; F1 holds "session").
- numbered session file | "Parse the number from the current value (e.g. `session_083.md` → 83)" | .claude/skills/session-consolidator/SKILL.md:148 | s1 | retired-live
- 25-session recheck counter | "- Every 25 working sessions (count from session files)" | .claude/skills/doctrine-recheck/SKILL.md:47 (and :4); "PERIODIC: every 25 working sessions" schemas/enums.py:408 | s1 | retired-live
- counter retired | "**RETIRED 2026-08-19 (OD-10 item 4, per DR-2026-08-19 §2.3 \"retire the dead recheck counter\").**" | .claude/skills/session-consolidator/SKILL.md:95 | s1 | retired
- workplan sitting | "| B1 Session 9 | COMPLETE |" architecture/schema-spec.md:987; "B1 Session 8" governance/repo-strategy-revision-co.md:61 | s2b, s4a | historical
- session filename in an audit column | "created_by_session  TEXT NOT NULL    -- session filename" | architecture/sqlite-data-layer.md:109 | s4a | historical, contradicts CLAUDE.md:461
Governing: a session is one Claude chat session (owner seventh entry, reading 1; its [ASSUMPTION] names "a numbered `session_084.md`, a '25 working sessions' counter" as stale senses).
Stale carriers: .claude/skills/doctrine-recheck/SKILL.md:4, :47; schemas/enums.py:408; .claude/skills/session-consolidator/SKILL.md:148; architecture/sqlite-data-layer.md:109.

### batch
Type: synonym-split + homonym.
- a research session's rows, shipped in one PR | "`/session-open` to open a batch" CLAUDE.md:57; "A research batch's rows go in their own PR after." CLAUDE.md:214-215 | s1, s4b | live
- carry-only batch | "A carry-only batch (it searches nothing and admits nothing; OD-84)" | .claude/commands/batch-done.md:5 | s1, s3c | live
- per-BATCH contract | "is per-BATCH" | governance/check-registry.yaml:881 | s2b | live
- skill sweep mode BATCH vs INLINE | "BATCH (standalone pass over all unmined sources" | .claude/skills/citation-miner/SKILL.md:6 | s1, s2b, s4b | live
- language-family search group | "Batch web searches by language family" | .claude/skills/multilingual-research/SKILL.md:575 | s1 | live
- scan work unit | "D-3 batches by source." | governance/owner-browser.yaml:902 | s2b | live
- remediation-plan batch; owner review batch of triples | references/project-standards.md:7599, :8163 [UNVERIFIED: slice] | s3c | live
- decision batch, pilot batch, retirement batch | DR-2026-08-19:323; DR-2026-05-19:225; DR-2026-08-14-tier-1-retirement-batch.md:1 | s4b | spent
Governing: CLAUDE.md rule 10 and §1: a research batch is the research rows a session writes and ships in its own PR. The seventh entry says a session is not a batch.
Stale carriers: none that contradict; the skill modes are a second live sense (always "BATCH mode").

### check
Type: homonym.
- registry entry run by run_checks.py | "Adding a check means editing `governance/check-registry.yaml`" | CLAUDE.md:521 | s2b, s4b | live
- SQL CHECK constraint | "Every base vocabulary validates against its declared schema and its own CHECK constraints." | governance/pipeline-contract.yaml:28 [UNVERIFIED: slice] | s2b, s4b | live
- test_db_integrity sub-check C01… | governance/pipeline-operations.md:116 | s2b | live
- run_checks selftest step | CLAUDE.md:110 | s2b | live
- contract criterion `check:` field | "check: scripts/audit/adherence_log_audit.py" | governance/pipeline-contract.yaml:345 [UNVERIFIED: slice] | s2b | live
- numbered audit checks CHECK 7, Check #3 | DR-2026-07-21-re-attestation-materiality-and-window.md:11; DR-2026-08-12-specification-curator-rename.md:45 [UNVERIFIED: slice] | s4b | live
- table `supersession_check` | schema | s2b, s4b | live
- meta-script, explicitly not a check | "**These are NOT checks.**" | architecture/meta-scripts-spec.md:15 | s4a | live (spec)
- ledger "CHECK:" status lines | s3c:404 | live
Governing: CLAUDE.md §8 (:521): a check is a registry entry in `governance/check-registry.yaml`, invoked only by `run_checks.py`.

### check / meta-script / verdict tokens
Type: synonym-split. VACUOUS (meta-script) and NOTHING-IN-SCOPE (run_checks) name one zero-subject state: architecture/meta-scripts-spec.md:167 [UNVERIFIED: slice], CLAUDE.md:344-346. Governing: CLAUDE.md §5(a) (NOTHING-IN-SCOPE). Verdict values are F3.

### gate
Type: homonym.
- a check whose pass is required | "Run the diff-scoped gate once" CLAUDE.md:39; "**(a) A gate that passes having examined nothing.**" CLAUDE.md:344 | s2b, s3b, s3c, s5 | live
- determination gate row | table `determination_gates` (schema); "recorded in the database as an open gate on the cell" references/project-standards.md:5611 | s2b, s3b, s3c, s5 | live
- owner-decision field: the answer blocks work | "    gates: true" | governance/owner-browser.yaml:124 | s2b | live
- queue of open determination gates | "  - id: open_gates" | governance/owner-browser.yaml:1119 | s2b | live
- decision precondition from ledger status lines | references/project-standards.md:5734, :6401 [UNVERIFIED: slice] | s3b, s3c | live
- existence gate on sources | "rule #10 existence gate" | governance/project-instructions-v10_14.md:85 | s2b | live (deployed PI)
- admission between discovery and extraction | "it is the gate between 1–3 and 4" | governance/pipeline-operations.md:35 | s2b | live
- workplan milestone | governance/workplan-adoption.md:160 [UNVERIFIED: slice] | s2b | superseded
Governing: bare "gate" is a required check (CLAUDE.md §1, §5(a)); a determination gate is DERIVED (`determination_gates`).
Stale carriers: governance/owner-browser.yaml:124 (`gates:` beside `open_gates` at :1119); references/project-standards.md:5611 ("open gate on the cell": "cell" is stale per the eighth and tenth entries).

### level
Type: key-collision.
- registry check level | "level: informational" governance/check-registry.yaml:428; `LEVELS = ("blocking", "advisory", "informational")` scripts/run_checks.py:96 | s2b | live
- enforcement-spectrum level 1–5 | `<enforcement_spectrum>` table | architecture/project-architecture-guidebook-v2.3.md:58-74 | s2b, s3a, s4b | live
- same, as a contract field | "enforcement_level: 2" governance/pipeline-contract.yaml:10; `enforcement_level: int` schemas/pipeline_contract.py:68 | s2b, s1 | live
- same, in the deployed PI | "**Live enforcement (level 4, blocking on push/PR):**" | governance/project-instructions-v10_14.md:77 | s2b | live
- same, inside a registry note | "note: Level-2 shakedown per audit.yml's original comment" | governance/check-registry.yaml:797 | s2b | live
- same, in a skill header | "enforcement: Level 2 (audit query at scripts/audit/research_protocol_audit.py)" | skills/adversarial-research_SKILL.md:9 | s1 | live
- older ladders that disagree | "Level 3: pre-commit hook blocks commits" decisions/DR-2026-05-09-adversarial-research-protocol.md:63; "All checks ship non-blocking (level 3)" decisions/DR-2026-07-25-research-contract-mechanical-enforcement.md:53; "Pre-commit hooks (level 5)" decisions/DR-2026-05-15-migration-history-drift-repair.md:117 [UNVERIFIED: slice line] | s4b | live in record
- building hierarchy level | "`base_building` is THREE levels" | references/project-standards.md:2053 [UNVERIFIED: slice] | s3a | live
Governing: CLAUDE.md §1 (`--level`) and §2's "blocking"/"advisory" notes; the vocabulary home is `scripts/run_checks.py` LEVELS. `informational` is in the code and not in CLAUDE.md's prose.

### enforcement level
Type: scope-drift (one name, three numberings). Senses as under `level` (v2.3 spectrum; DR-2026-05-09 L3 = pre-commit; DR-2026-07-25 L3 = non-blocking CI; contract `enforcement_level`). Governing: none in authorities 1–4. Carriers: governance/pipeline-contract.yaml:10, schemas/pipeline_contract.py:68, governance/project-instructions-v10_14.md:77, governance/check-registry.yaml:797, skills/adversarial-research_SKILL.md:9.

### battery
Type: homonym.
- registry grouping with shared deps | "`batteries:` is the one home of the dependency list" | CLAUDE.md:65 | s2b | live
- integrity-protocol Mode-3 battery | "while the integrity-protocol Mode-3" | governance/pipeline-contract.yaml:353 | s2b | live, membership undefined
Governing: CLAUDE.md §1. Stale carrier: governance/pipeline-contract.yaml:353 (no registry battery is Mode-3).

### basis
Type: key-collision.
- registry `basis:` ref | "The registry encodes stage-qualified `basis: <stage>/<criterion>` refs" | CLAUDE.md:69 | s2b | live
- free-text basis in the registry | "basis: DR-2026-08-19 §7 adversarial pass, lens L1 (2026-08-19)" | governance/check-registry.yaml:639 | s2b | live
- `extraction_lens_links.basis` vocabulary | schema CHECK | s2b, s3b | live (F3)
- document header "Doctrinal basis:" | governance/migration-survival.md:4 [UNVERIFIED: slice] | s2b | superseded
- ordinary "use … as a basis" | references/project-standards.md:5019 [UNVERIFIED: slice] | s3b | live
Governing: CLAUDE.md §1. Stale carrier: governance/check-registry.yaml:639.

### criterion, enforcer, selftest, subject, target, entry, re_entry, infrastructure (registry and contract keys)
Type: homonym / key-collision, low risk.
- criterion: contract criterion (governance/pipeline-contract.yaml:25-28 [UNVERIFIED: slice]) × workplan done-criteria (governance/workplan-adoption.md:86) × B1 storage criterion × table `performance_criterion` (architecture/d0139-amendment-1.md:182) | s2b, s4a.
- enforcer: "enforcer: scripts/audit/research_batch_dod.py" governance/research-contract.yaml:47 × "enforcer: R1" :66 | s2b.
- selftest: registry `no_floor` kind (governance/check-registry.yaml:89-91 [UNVERIFIED: slice]) × `run_checks.py --selftest` (CLAUDE.md:110) | s2b.
- subject: check subject (architecture/meta-scripts-spec.md:154) × gap subject (view `v_gap_subject`) × connection endpoint role | s4a.
- target: "A target is what a search sought" governance/research-contract.yaml:136 [UNVERIFIED: re-read did not match; slice quote] × PI "target population" governance/project-instructions-v10_14.md:41 | s2b.
- entry: contract `entry:`, retired-vocabulary `entries:`, ledger entry, adherence-log entry | s2b.
- re_entry: one carrier listed for two stages with the same `when:` text | governance/pipeline-contract.yaml:179 and :269 | s2b.
- infrastructure: stage-map pseudo-stage | "`infrastructure` is not a stage." governance/stage-map.yaml:31 | s2b.
Governing: each key is defined by the file that holds it; no conflict reaches the guidebook. Register only.

### cross-stage
Type: key-collision.
- stage-map pseudo-stage | "`cross-stage` is not a stage. It marks a table written by several stages" | governance/stage-map.yaml:28 | s2b | live
- contract block used as basis prefix | "basis: cross_stage/reproducibility-invariant" | governance/check-registry.yaml:259 | s2b | live
- a view joining two stages | "**A cross-stage view IS the pointer" | CLAUDE.md:266 | s2b | live
- CO-0007 workplan thread | governance/migration-survival.md:274 [UNVERIFIED: slice] | s2b | superseded
Governing: CLAUDE.md §3 for "cross-stage view"; the hyphen/underscore spellings name the other two.

### mining
Type: homonym (self-flagged).
- citation mining | "Citation mining reads a source's _bibliography_." | governance/pipeline-operations.md:42 [UNVERIFIED: slice] | s2b | live
- gap-driven mining | governance/pipeline-operations.md:26 [UNVERIFIED: slice] | s2b | live
- extraction from a source (owner's own words) | "Slugs guide our searches, but they do not guide what we derive and mine from sources!" | references/project-standards.md:4385 | s2b, s3b | live
- same, in R16 hook text | "slugs guide searches, not what is mined from a source." | governance/research-contract.yaml:316 | s2b | live
- `mined` = executed | "Owner ruling of that date: *executed is `mined`*." | governance/citation-mining-protocol-memo-2026-05-11.md:36 | s2b | live
- the rule against bare use | "**No column, check, or skill may use \"mining\" unqualified.**" | governance/pipeline-operations.md:12 | s2b | live (PROPOSED doc)
Governing: none; two owner usages (2026-09-18 citation mining executed; 2026-10-09 extraction) differ.

### pass
Type: homonym.
- adversarial pass | table `adversarial_passes`; "holds pass 1 OPEN" .claude/commands/adversarial.md:59-60 | s1, s2b, s3b | live
- mining run | .claude/skills/citation-miner/SKILL.md:72-73 [UNVERIFIED: slice]; governance/citation-mining-protocol-memo-2026-05-11.md:37 | s1, s2b, s3b | live
- search phase "Co-1 / T2 / Co-2 pass FIRST" | governance/research-contract.yaml:64 [UNVERIFIED: slice] | s2b | live
- specifications pass | governance/owner-browser.yaml:593 [UNVERIFIED: slice]; references/project-standards.md:4679 | s2b, s3b | live
- re-reading / open pass of a reading | .claude/skills/run-pipeline/SKILL.md:220 [UNVERIFIED: slice]; table `extraction_follow_ups` | s1, s2b, s3b | live
- style-check round | "**Passes:** 2. Pass 1: flag." | .claude/skills/prose-style-checker/SKILL.md:19 | s1 | live
- recheck sub-pass | "pass_id: str  # 2.2 / 2.3 / 2.4 / 2.5 / 2.6" | schemas/doctrine_recheck.py:44 | s1 | live
- delegated pass (a decision session) | references/project-standards.md:5726 [UNVERIFIED: slice] | s3b | live
Governing: "adversarial pass" is DERIVED (`adversarial_passes`); other passes are named by their operation.

### migration
Type: homonym.
- SQL migration file | "Migrations only: `scripts/emit_data_migration.py` → `scripts/migrate_db.py`" | CLAUDE.md:98-99 | s2b | live
- corpus migration (Migration Survival Register) | "A canonical register of every artifact category in the pre-pivot corpus" | governance/migration-survival.md:32 | s2b | superseded, still CANONICAL by header
- parameter migration cohort | governance/workplan-adoption.md:56 [UNVERIFIED: slice] | s2b | superseded
- three-phase data migration; migration phase 1–13 | architecture/sqlite-data-layer.md:48; architecture/schema-spec.md:857 [UNVERIFIED: slice] | s4a | historical
Governing: CLAUDE.md rule 3. Stale carrier: governance/migration-survival.md (title and :32).

### state
Type: homonym + synonym-split.
- the four states of a parameter-by-disability-lens | `specifications.state` CHECK; "Cell states: `stated` / `provisional` / `pending` / `not_applicable`." CLAUDE.md:371 | s1, s2a, s2b | live (word "cell" stale)
- "provisional is a stage" | ".claude/skills/run-pipeline/SKILL.md:439" | s1 | live
- any coded status value | "A **state** is a coded value: `pending`, `deferred`, `no-full-text`." | governance/pipeline-operations.md:102 | s2b | live (PROPOSED doc)
- state cell in code | "the typed pointer, or the state cell, that marks it" | schemas/pipeline_contract.py:34 | s1 | live
- launch state; collaborator state; contamination rubric | governance/time-model.md:137; governance/co1-operational.md:74; governance/doctrine-recheck.md:59 [UNVERIFIED: slice] | s2a | live / superseded
Governing: DERIVED (`specifications.state` CHECK); the tenth entry reading 3 calls those four values the states of a parameter-by-disability-lens [ASSUMPTION there: the owner's answer does not touch the states].
Stale carriers: CLAUDE.md:371 ("Cell states"); governance/tier-system.md:105 ("does not set the cell's state"); .claude/skills/run-pipeline/SKILL.md:439; governance/pipeline-operations.md:102.

### synthesis
Type: homonym.
- pipeline stage | CLAUDE.md §3 stage table | s2a, s2b | live
- T2 source kind | "- **T2** — synthesis: (a) systematic reviews / meta-analyses" | governance/evidence-architecture.md:42 | s2a | live
- the whole guidebook | "The guidebook is a **pre-launch single-author synthesis**" | governance/mission-and-epistemics.md:153 | s2a | live
- BPC field `best_practice_synthesis` | governance/doctrine-recheck.md:128 [UNVERIFIED: slice] | s2a, s3a | live (F2 holds best practice)
- synthesis paths (attestation) | CLAUDE.md rule 2 | s2b | live
Governing: CLAUDE.md §3 (the stage; `governance/pipeline-contract.yaml` `stages:`).

### register
Type: homonym.
- decision register | "`data/decisions/decision_register.yaml`" (now `_archived/`) | s4a, s4b | archived
- retired-vocabulary register | governance/retired-vocabulary.yaml | s3b, s4b | live
- owner decision register | `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md` §8 ("## 8. Owner decision register", line 384) | s3b | live
- base concept register | references/project-standards.md:5090 [UNVERIFIED: slice] | s3b | live
- claim-strength register map (audience voice) | governance/evidence-architecture.md:167 [UNVERIFIED: slice]; RATIFICATION-PACKAGE-2026-07-12.md:43 | s2a, s4b | live
- prose register (skill) and linguistic register (`colloquial`) | prose-style-checker skill; references/project-standards.md:3721 [UNVERIFIED: slice] | s3b, s4a | live
- gap register, axis register, conflict register, execution register, refusal register | governance/mission-and-epistemics.md:117; governance/functional-taxonomy.md:146; architecture/page-templates.md:236 [UNVERIFIED: slice] | s2a, s4a, s4b | live / retired
Governing: none; each sense is a different object.

### pair
Type: homonym.
- language and jurisdiction (a `lang_jur_map` row) | .claude/skills/run-pipeline/SKILL.md:44-45 [UNVERIFIED: slice]; `pairs_unsearched` :52 | s1, s3c | live (OR-8)
- source and parameter, owed a reading | .claude/skills/run-pipeline/SKILL.md:216-217 [UNVERIFIED: slice] | s1 | live
- jurisdiction and standard | "one YAML entry per jurisdiction-standard pair" | .claude/skills/jurisdiction-tracker/SKILL.md:16 | s1 | live
- parameter and parameter in a cluster | .claude/skills/connection-discovery/SKILL.md:51 [UNVERIFIED: slice] | s1 | live
- evidence_type and scope | schemas/tier_derivation.py:88 [UNVERIFIED: slice] | s1 | live
- identity and access need | references/project-standards.md:8587 [UNVERIFIED: slice] | s3c | live (OD-73)
- supersession back-pointer pair; pair testing | references/project-standards.md:7883, :7124 [UNVERIFIED: slice] | s3c | live
Governing: none. The eleventh entry asks for the hyphenated relationship name.

### profile
Type: homonym.
- group evidence is about (Layer 2) | "A **profile** is who evidence is about" | governance/functional-taxonomy.md:209 | s2a | retired-live
- one person's axis values | governance/pre-decision-multimodal-access-armature.md:40 [UNVERIFIED: slice] | s2a | superseded
- audience emphasis | `weighting_profile` (schema); governance/evidence-architecture.md:180 | s2a | live
- a parameter-by-disability-lens's evidence make-up | "the cell's evidence profile" | governance/evidence-methodology.md:158 | s2a | live
- functional character of a condition | governance/population-taxonomy.md:110 [UNVERIFIED: slice] | s2a | superseded
Governing: none for bare "profile"; `weighting_profile` is DERIVED.

### audience (and role, chair, door, view)
Type: scope-drift in membership.
- four audiences | "The four named audiences — designers, disabled people, occupational therapists, policymakers" | governance/audience-priority.md:24 | s2a | live
- five roles incl. carer | governance/evidence-architecture.md:163 | s2a | live (no carer row in `weighting_profile`, per s2a)
- five chairs incl. advocate | "**Five chairs.** A disabled person, an advocate, a policymaker, a designer, and" | governance/grounds.md:124 | s2a | live
- advocate as a use-pattern | "\"Advocate\" is not currently a named aud…" | governance/evidence-architecture.md:165 | s2a | live
- five epistemic communities | "### T5 — The stakeholder chain: lived experience / advocacy / policy / design / practice" | governance/held-tensions.md:211 | s2a | live
- homepage doors / audience lenses | architecture/navigation-modes.md:18-21; architecture/page-templates.md:126-129 [UNVERIFIED: slice] | s4a | superseded in part
Governing: owner first 2026-12-07 entry, reading 4 (reader roles, "person with disability, advocate, architect, etc."), named "reader-lens" by the thirteenth entry ("reader-lens for who is reading"). Membership is left open by "etc." beyond the roles ruled 2026-12-04. F1 holds the reader-lens entry.
Stale carriers: governance/audience-priority.md:24 (no advocate); governance/evidence-architecture.md:165 (advocate not an audience).

### model
Type: homonym.
- AI model class | CLAUDE.md:379 ("Only a model at the Opus-class-or-above floor") | s3a, s3b | live
- model of disability = lens | "Fill every relevant model on a determination" | references/project-standards.md:4648 [UNVERIFIED: slice] (OR-1) | s3b | superseded in wording: the owner's "approaches" (first entry), now "disability-lens" (thirteenth entry; first entry, reading 5)
- medical model / social model (doctrine) | references/project-standards.md:7711 [UNVERIFIED: slice] | s3c, s3a | live (framing to avoid)
- pipeline model; entity model | s3a | historical / live
Governing: CLAUDE.md §6 for "model" as an AI model; the disability sense is a disability-lens (thirteenth entry, reading 2, replacing the first entry's "approach"; F1).

### adjudicate
Type: homonym (self-flagged).
- determine the best-supported figure | "To *adjudicate* is to determine, from the evidence, which figure is best-supported" | decisions/DR-2026-07-21-product-posture-thinking-tool-not-authority.md:59 | s4b | live
- "we never adjudicate a correct" path | same file :54 [UNVERIFIED: slice] | s4b | live
- resolve an escalated item | decisions/DR-2026-09-11-adjudication-delegated-medical-lens-enforced.md:26 [UNVERIFIED: slice] | s4b | live
- adjudicate harvested concepts at judgment | "adjudicate at judgment" | CLAUDE.md:378-379 | — | live
Governing: CLAUDE.md §6 (judgment adjudicates) and the DR-2026-07-21 product-posture definition (RATIFIED, per s4b).

### insufficient
Type: homonym (self-flagged).
- a relation to the baseline a finding says is inadequate | "In the 075 vocabulary `insufficient` is a RELATION, not a quality grade" | references/project-standards.md:3230-3231 | s3b | live
- a weak finding | same entry :3232-3233 | s3b | rejected
Governing: "## Owner ruling 2026-09-13 — a finding that a CODE is insufficient supplies no value, and is still first-class evidence" (references/project-standards.md:3221).

### fixed by hand
Type: scope-drift.
- qualitative columns | references/project-standards.md:8264 heading "Owner statements 2026-11-21 — a session may correct a qualitative cell by hand" | s3c | narrowed
- qualitative or failed writes | "\"fixed by hand is qualitative or for failed writes" | references/project-standards.md:9211 | s3c | live
- failed write vs refusal | "A failed write is correct content that a writer cannot take for a reason other than the rule it enforces" | references/project-standards.md:9325 | s3c | live
Governing: "## Owner answer 2026-12-02 — OD-123 (how far \"fixed by hand\" reaches)" (:9210) and "## Owner answer 2026-12-02 — OD-129 (the line between a failed write and a refusal)" (:9322).
Stale carriers (named by the ledger itself, :9284): CLAUDE.md rule 10 ("either left unwritten or written through verbs the CLI already has"), CLAUDE.md §4 ("Do not hand-write SQL against a table the CLI can reach"), skills/run-pipeline_SKILL.md line 489 [UNVERIFIED: that line].

### substrate
Type: homonym + retired-live (self-flagged).
- construction material, reserved | "**\"Substrate\" is RESERVED, not retired. It belongs to construction elements.** Owner ruling 2026-08-27" | references/project-standards.md:2206-2208 | s3a | live
- pipeline layer (agent-coined) | "Ends the \"substrate is not a stage\" convention" | decisions/DR-2026-08-27-seven-stage-spine-base-is-first.md:17-18 [UNVERIFIED: slice] | s3a, s4b | retired
- data store / extraction table | "the B6 extraction substrate" decisions/RATIFICATION-PACKAGE-2026-07-12.md:47; "The root-count substrate exists" governance/pipeline-contract.yaml:201 | s3a, s4b | retired-live
- provisional data edge | DR-2026-08-31-item-population-links-are-substrate-provisionally.md:1 | s4b | retired with item layer
Governing: owner ruling 2026-08-27 (reserved for construction elements). Stale carrier: governance/pipeline-contract.yaml:201.

### translation (stage placement)
Type: scope-drift. Synthesis (owner 2026-11-12, superseded) → before judgment: "> \"yes, translation runs before judgment\"" references/project-standards.md:8139, under "## Owner statements 2026-11-20 — translation runs before judgment" (:8119). The contract now reads `default_stage: judgment` (governance/pipeline-contract.yaml:382), so the slice's suspected stale carrier is not stale. s3c. Register only (no live conflict).

### notation vs unit
Type: synonym-split (self-flagged).
- notation of one quantity | "ruling about NOTATION of one quantity, not about UNITS" | references/project-standards.md:3681 (under "## Owner ruling 2026-09-17 — PRESENT BOTH notations", :3642) | s3b | live
- exact linear units composable | references/project-standards.md:4693 (OR-10) [UNVERIFIED: slice] | s3b | live
- `ratio` stored as a unit, amended | references/project-standards.md:6332 (OD-41) [UNVERIFIED: slice] | s3b | live
Governing: owner ruling 2026-09-17. Register only (low-medium; settled).

### locator
Type: homonym.
- page number and line in a source | "a locator is the page number" (owner fifth statement of 2026-11-06, references/project-standards.md:5118 heading, :5134) | s3b | live
- table of leads | table `source_locators` (F3) | s3b | live
Governing: "## Owner statement 2026-11-06 (fifth)". Carrier: the table name `source_locators` (F3 entry).

### persistence
Type: scope-drift (self-flagged).
- persist the payload in the repo (R10) | "R10's persistence requirement" | CLAUDE.md:416 | s3b | superseded for large files
- track where it can be found | "> \"we don't need to be saving these PDFs in repo just tracking where they can be found for reference whic…" | references/project-standards.md:5130 | s3b | live
Governing: "## Owner statement 2026-11-06 (fifth) — log where a large source was retrieved from; do not commit the file" (:5118). Stale carrier: CLAUDE.md:416 (CLAUDE.md §5(c) already carries the carve-out).

### umbrella
Type: homonym.
- WHO ICF classification block | references/project-standards.md:8404 [UNVERIFIED: slice] (OD-74) | s3c | live
- umbrella identity (NDV, COM, BRAIN, MH) keyed beside members | "## Owner answer 2026-11-21 (second) — a need may be keyed on an umbrella identity and on its members, both" (:8285); reading at :8296 is an [ASSUMPTION] | s3c | live
- forbidden population umbrellas | "never bare axis codes, never population umbrellas" | CLAUDE.md:376-377 | s3c | live
- the specifications umbrella | owner first entry, "under the umbrella of specifications" | — | live (F1)
Governing: none settles whether CLAUDE.md's ban covers the 2026-11-21 umbrella-identity rows; the 2026-11-21 reading is marked [ASSUMPTION].

### co-production
Type: homonym.
- disabled people produced the evidence (Co-1 warrant) | "**Co-1's warrant is co-production.**" | CLAUDE.md:373 | s2a | live
- disabled people co-producing the guidebook's synthesis | governance/co1-operational.md:91 | s2a | live, declared inoperative
- governance doc shipped with its code | "**Co-production:** governance document + 6 schemas" | governance/conceptual-model.md:7 | s2a | historical header
- OT/person co-design | governance/evidence-methodology.md:312 [UNVERIFIED: slice] | s2a | live
Governing: CLAUDE.md §6. Stale carrier: governance/conceptual-model.md:7.

### freshness window
Type: scope-drift. Co-1 re-verification is "| 1 | Co-1 | 5 years |" (governance/time-model.md:117, A9 CANONICAL) and "Co-1: 7 years" (governance/legal-regulatory.md:57, A11 CANONICAL [line re-read: the sentence is in the paragraph at :57]). s2a. Governing: none.

### band
Type: synonym-split.
- a marker, by function | `band()` schemas/tier_derivation.py:102-103 [UNVERIFIED: slice]; "The bands are the markers of §5" governance/tier-system.md:101 | s1, s2a, s3a, s3b | live
- "weak band" for ○ only vs the whole non-● range | .claude/skills/evidence-auditor/SKILL.md:47; .claude/skills/run-pipeline/SKILL.md:400 [UNVERIFIED: slice] | s1 | retired-live
Governing: governance/tier-system.md §8 (:101) points band at the §5 markers. F2 writes the marker entry; one pointer entry below.

### proxy
Type: homonym.
- population-match grade PROXY | `evidence_population_match.match_grade` CHECK | s1, s2a, s3b | live
- project inference behind a determination | `specifications.rests_on_proxy_inference`; ".claude/skills/run-pipeline/SKILL.md:403" | s1, s2a, s3b | live
- dose-response proxy; proxy search | references/project-standards.md:3598, :4074 [UNVERIFIED: slice] | s3b | live
- open link between them | "whether every PROXY grade makes a" value thin | governance/tier-system.md:80 ("Not yet ruled (owner)") | s2a | open
Governing: DERIVED (two schema objects). The tier-system.md:80 question stays open.

### grade
Type: homonym. Population-match grade (`match_grade`, schema) × the marker of a showcased value (OD-59, references/project-standards.md:7320 [UNVERIFIED: slice]). s3c. Governing: DERIVED for match grade.

### bucket
Type: scope-drift. Jurisdiction list (2026-09-28) → jurisdiction-language member (OR-8) → replaced: "replaces buckets 1 and 2 of 2026-09-28 as the first floor of research" references/project-standards.md:5950, under "## Owner answers 2026-11-12 — OD-04 (research scope)…" (:5942). s3b. Governing: OD-04 answer; "bucket" is a superseded sense. Register only.

### instrument
Type: homonym.
- the operative DR | "that instrument wins" | CLAUDE.md:21-22 | s3b | live
- a code or standard document | references/project-standards.md:5097 [UNVERIFIED: slice] | s3b | live
- walkability script; measurement instrument | references/project-standards.md:5679, :3834 [UNVERIFIED: slice] | s3b | live
Governing: CLAUDE.md preamble for "the instrument" (DR-2026-08-19).

### cross-population
Type: retired-live (self-flagged). Retired by CO-0003 (governance/retired-vocabulary.yaml:985, deferred section); live in governance/project-instructions-v10_14.md:133 and as the skill id `cross-population-conflict-mapper`. s2b, s3a.

### audit.yml
Type: retired-live (self-flagged). RV-003 (governance/retired-vocabulary.yaml:216-217); live in governance/project-instructions-v10_14.md:79 and in a registry note (governance/check-registry.yaml:797). s2b.

### UNVERIFIED-1
Type: retired-live (self-flagged). RV-012 (governance/retired-vocabulary.yaml:388-389); live as an admission predicate in governance/project-instructions-v10_14.md:112, :146. s2b. (The VERIFIED/UNVERIFIED value vocabulary is F2/F3.)

### doctrine_sha, [DOCTRINE: sha], doctrine SHA
Type: retired-live. The inline token was abolished by OD-10 item 4 (skills/integrity-protocol_SKILL.md:31; governance/pipeline-contract.yaml:348); the attestation field `doctrine_sha` stays required (schemas/attestation.schema.json:6, :14). Not registered in governance/retired-vocabulary.yaml. s1, s4b.

### collection
Type: retired-live. Stage renamed "evidence" (D-0167); "Five stages (`research → collection → judgment → synthesis → r…`" decisions/DR-2026-07-13-pipeline-contract.md:24; still in a title, "Relevance is an adjudication made at evidence collection" decisions/DR-2026-08-27-relevance-is-adjudicated-at-collection.md:1. Not registered in retired-vocabulary.yaml. s4b, s3a.

### "/" and "+" in codes
Type: key-collision (self-flagged), low. Sub-code slash (retired), "DEAF/VIS" multi-population, "MOB+VIS" co-occurring | governance/population-taxonomy.md:129-132 | s2a. Register only.

### a-size
Pointer: access-need code `A-SIZE` vs prior item category A; see "Other document-local series". s4b.

### co / co-
Pointer: Co-1 (F2) vs Change Order CO-NNNN vs ref_id prefix Co1-NN; see "Other document-local series". s4a.

### CANONICAL (document status header)
Type: scope-drift. "**Status:** SUPERSEDED (population code set)" governance/population-taxonomy.md:2 vs "CANONICAL" in its own table (:171 [UNVERIFIED: slice]); "Doctrine OPERATIVE" governance/functional-taxonomy.md:3 vs PROPOSED in governance/held-tensions.md:382 [UNVERIFIED: slice]. s2a. Pointer: F3 holds status; register only here.

### FDR
Type: homonym (self-flagged). Functional Deficit Research (`references/fdr/`) vs Failure-Demand-Recovery; module renamed "to end the collision with Functional Deficit Research" architecture/schema-spec.md:734 (DR-2026-07-13 H6); table `fdr_scenario` keeps the acronym. s4a, s4b. Governing: DR-2026-07-13 H6 rename. Register only (low on the live surface).

### decision
See "D-n". s4b.

### phase
Type: homonym, low. Research-contract hook section (`phases:`, governance/research-contract.yaml:49-50 [UNVERIFIED: slice]); workplan phases A–G; rollout phases; launch phase; "base phase" for the base stage (architecture/meta-scripts-spec.md:304; owner "judgment phase", references/project-standards.md:2006 [UNVERIFIED: slice]). s2a, s2b, s3a, s4a. Governing: CLAUDE.md §3 calls the seven units stages; "phase" for a stage is informal. Register only.

### version
Type: key-collision, low. Schema version (`PRAGMA user_version`, CLAUDE.md:278), release `version_tag`, contract `version`, closure-definition version, catalogue version. s1. Register only.

### delta, dimension, handoff, EXACT, within, route, provenance, grain, matrix, taxonomy, lead, condition, exhausted, skim, closure, contract, spine, handshake, connection, conflict, facet vs section, topic, gap
Type: homonym or scope-drift, each reported low risk by its slice; one line each.
- delta: code-vs-evidence gap × doctrine change record × PMP gap × FDR classification | s2a:375.
- dimension: evidence × directness × armature × filter | s2a:408.
- handoff: Person-Mode handoff × OT use-pattern × phase document | s2a:604.
- EXACT: value on two directness scales | governance/evidence-architecture.md:86 | s2a:430.
- within: source bound word × owner's grouping tolerance (self-flagged, references/project-standards.md:6687) | s3c:150.
- route: academic route for an unretrievable source × pipeline variant | s3c:535.
- provenance: OD-71 "ONLY for provenance" × solution provenance column × `v_determination_provenance` | s3c:516.
- grain: key granularity × directness classification × re-grain × ICD-11 level | s3a:321.
- matrix: research cross-product × book tables × identity-need-ICF triples | s3a:500, s3c:476.
- taxonomy: DG-NON topic × two-layer taxonomy × four lenses × "names the layer" | s3a:428.
- lead: staged out-of-scope evidence × `source_locators` rows × `research_code_leads` | s3b:531.
- condition: `figure_role = 'condition'` × delegation condition × ledger CONDITION: field | s3b:521.
- exhausted: `search_candidates.disposition = 'EXHAUSTED'` × bucket fully searched | s3b:349.
- skim: ruled `extraction_method = 'skim'` (OR-24) × preliminary | s3b:560.
- closure: slug closure × gap closure × `closure_reason` | s4b:535.
- contract: research contract × pipeline contract | s4b:545.
- spine: entity spine (retired codes) × stage spine (CLAUDE.md §3, checked line) | s4b:405.
- handshake: "not doctrinal vocabulary" × "derivation handshake" in one DR | s4b:476.
- connection: `connections` table × connection entity × target item code × DB connection | s4a:365.
- conflict: conflict keyed by domain × CONF-NNNN entity (domain is F3) | s4a:376.
- facet vs section: one spec page as 13 sections or 13 facets | s4a:434.
- topic: a slug names a topic ("A slug names a topic; it is not a population", references/project-standards.md:7622) × OD-69 topic area | s3b:542, s3c:544. Pointer: F1 slug and category entries.
- gap: `gaps` row × inline `[GAP: …]` × doctrine gaps G1–G8 × writer gap "filed as a GAP" (CLAUDE.md:215, DR-2026-09-26:727) | s4b:364. Governing: DERIVED (`gaps`); CLAUDE.md rule 10's GAP is a `gaps` row (owner instruction 2026-11-20, "issues are filed in the `gaps` table", references/project-standards.md:8080). Closed-status values are F3.

---

## Part 2 — GLOSSARY ENTRIES

Cut: an entry is written for every F4 token with two or more live senses at medium or high risk, plus the id spaces (each prefix, what it numbers, where its register lives, and its collisions; no ids listed), plus one-line retired pointers. Low-risk tokens stay in Part 1.

<!-- Section (2): pipeline, process and data-model words -->

### batch
- **Means:** the research rows one research session writes and ships in its own pull request (`CLAUDE.md` rule 10). A batch is not the session that writes it.
- **Authority:** `CLAUDE.md` §1 and rule 10; Owner statement 2026-12-07 (seventh), reading 1.
- **Not:** skill sweep mode — `citation-miner`, `gap-driven-mining` and `citation-verifier` skills — say "BATCH mode"; language-family search group — `multilingual-research` skill — say "language-family group"; scan work unit — `governance/owner-browser.yaml` — say "scan unit"; decision, pilot or retirement batch — DRs of 2026-05 to 2026-08 — say "decision set"; the session itself — say "session".
- **Status:** RULED

### check
- **Means:** an entry in `governance/check-registry.yaml`, run only by `scripts/run_checks.py`.
- **Authority:** `CLAUDE.md` §8.
- **Not:** SQL `CHECK` constraint — the schema — say "CHECK constraint"; numbered sub-check of `scripts/tests/test_db_integrity.py` (C01…) — say "test_db_integrity C07"; selftest step of `run_checks.py` — say "selftest C7"; contract `check:` field — `governance/pipeline-contract.yaml` — say "criterion script"; numbered audit check (CHECK 7, Check #3) — DRs — say "<script> check 7"; table `supersession_check` — say "supersession-check row"; a meta-script — `architecture/meta-scripts-spec.md` — say "meta-script" (it is not a check).
- **Status:** RULED

### gate
- **Means:** a check whose pass is required before work proceeds (the diff-scoped gate; a gate that passes having examined nothing).
- **Authority:** `CLAUDE.md` §1 and §5(a); for the row sense, the table `determination_gates`.
- **Not:** a flag on a determination — table `determination_gates`, queue `open_gates` in `governance/owner-browser.yaml` — say "determination-gate"; owner-decision field `gates: true` — `governance/owner-browser.yaml` — say "blocks work"; a decision precondition read from ledger status lines — `references/project-standards.md` convention of 2026-11-12 — say "decision precondition"; rule #10 existence gate — `governance/project-instructions-v10_14.md` — say "existence check"; admission between discovery and extraction — `governance/pipeline-operations.md` — say "admission".
- **Status:** RULED (the determination-gate sense is DERIVED)

### level
- **Means:** a registry check's level, one of the values in `scripts/run_checks.py` `LEVELS` (`blocking`, `advisory`, `informational`).
- **Authority:** `CLAUDE.md` §1 (`--level`) and §2; `scripts/run_checks.py` holds the vocabulary.
- **Not:** numbered enforcement level — see "enforcement level"; building hierarchy level of `base_building` — say "building level"; Layer N (owner 2026-09-09) — say "Layer N", never "Level N".
- **Status:** RULED

### enforcement level
- **Means:** no governing sense. Three numberings stand: the 1–5 spectrum of `architecture/project-architecture-guidebook-v2.3.md` `<enforcement_spectrum>`, and older DR ladders in which level 3 is a pre-commit hook (DR-2026-05-09) or non-blocking CI (DR-2026-07-25).
- **Authority:** none in authorities 1–4.
- **Not:** registry `level:` — see "level".
- **Status:** OWNER DECISION NEEDED

### battery
- **Means:** a group of checks in `governance/check-registry.yaml` `batteries:`, sharing their dependencies.
- **Authority:** `CLAUDE.md` §1.
- **Not:** "integrity-protocol Mode-3 mechanical battery" — `governance/pipeline-contract.yaml` criterion `definition-of-done` — membership undefined; say "Mode-3 checks" and name them.
- **Status:** RULED

### basis
- **Means:** a registry check's `basis:` field, a `<stage>/<criterion>` reference into `governance/pipeline-contract.yaml` (or `hygiene` / `unattributed`).
- **Authority:** `CLAUDE.md` §1; `run_checks.py --selftest` C7.
- **Not:** the warrant of a lens link — column `extraction_lens_links.basis` (DERIVED; F3) — say "disability-lens-link basis"; free text in a `basis:` field — `governance/check-registry.yaml:639` — stale; document header "Doctrinal basis:" — say "authority".
- **Status:** RULED

### cross-stage
- **Means:** a view joining two stages on the shared reference ID: the pointer of rule 5.
- **Authority:** `CLAUDE.md` §3.
- **Not:** stage-map pseudo-stage for a table several stages write — `governance/stage-map.yaml` value `cross-stage` — say "multi-stage table"; contract block of every-boundary criteria — `governance/pipeline-contract.yaml` `cross_stage:` and registry `basis: cross_stage/…` — keep the underscore; CO-0007 workplan thread — superseded.
- **Status:** RULED

### mining
- **Means:** no governing sense. The owner used "mined" for citation mining executed (2026-09-18) and "derive and mine from sources" for extraction (2026-10-09, `references/project-standards.md:4385`).
- **Authority:** none settles the bare word; `governance/pipeline-operations.md` forbids it unqualified but is a PROPOSED document.
- **Not:** citation-mining — reading a source's bibliography (table `citation_mining`); gap-mining — searching to close a `gaps` row; extraction — reading figures from a source's content (R16 hook text, `governance/research-contract.yaml:316`).
- **Status:** OWNER DECISION NEEDED

### pass
- **Means:** an adversarial pass, one row of `adversarial_passes`. Any other pass is named by its operation.
- **Authority:** the table `adversarial_passes`.
- **Not:** a citation-mining run — say "mining run"; Co-1 / T2 / Co-2 search first — `governance/research-contract.yaml` R1 — say "Co-1-first search"; specifications pass — OR-14b — say "determination run"; re-reading of a figure — table `extraction_follow_ups` — say "follow-up reading"; style round, recheck sub-pass — skills, `schemas/doctrine_recheck.py` — say "round".
- **Status:** DERIVED

### migration
- **Means:** a numbered or timestamped SQL file in `scripts/migrations/`, schema or data, applied by `scripts/migrate_db.py`.
- **Authority:** `CLAUDE.md` rule 3.
- **Not:** moving the pre-pivot corpus — `governance/migration-survival.md` (CO-0007, superseded) — say "corpus survival"; parameter migration cohort — `governance/workplan-adoption.md` — superseded.
- **Status:** RULED

### state
- **Means:** one of the four states of a parameter-by-disability-lens (`stated`, `provisional`, `pending`, `not_applicable`), held in `specifications.state`.
- **Authority:** the `CHECK` on `specifications.state`; Owner statement 2026-12-07 (tenth), reading 3 (unratified [ASSUMPTION] that the states are untouched).
- **Not:** "cell state" — `CLAUDE.md` §6, `governance/tier-system.md:105` — say "state of a parameter-by-disability-lens"; "provisional is a stage" — `.claude/skills/run-pipeline/SKILL.md:439` — a state is not a stage; any coded status value — `governance/pipeline-operations.md:102` — say "status value"; launch state, collaborator state — `governance/time-model.md`, `governance/co1-operational.md` — say "launch status".
- **Status:** DERIVED

### synthesis
- **Means:** the pipeline stage holding what the judgments say together.
- **Authority:** `CLAUDE.md` §3; `governance/pipeline-contract.yaml` `stages:`.
- **Not:** T2 source kind — `governance/evidence-architecture.md:42`, `governance/tier-system.md` — say "systematic review" or "T2 source"; the whole guidebook — `governance/mission-and-epistemics.md:153` — say "the guidebook"; BPC field `best_practice_synthesis` — see F2 best practice.
- **Status:** RULED

### register
- **Means:** no governing sense; each use names a different list or a voice.
- **Authority:** none.
- **Not:** owner decision register — `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md` §8; retired-vocabulary register — `governance/retired-vocabulary.yaml`; decision register — `_archived/data/decisions/decision_register.yaml` (archived); base concept register — ledger 2026-11-06; claim-strength register map — `governance/evidence-architecture.md` — say "audience voice"; prose register — `prose-style-checker` skill — say "voice"; `colloquial` register — say "linguistic register".
- **Status:** OWNER DECISION NEEDED

### pair
- **Means:** no governing sense; seven relationships are each called a pair.
- **Authority:** none; Owner statement 2026-12-07 (eleventh) governs how to name them.
- **Not:** a `lang_jur_map` row — run-pipeline skill, OR-8 — say "language-jurisdiction"; a source owed a reading for a parameter — run-pipeline skill, `scan_debt.py` — say "source-parameter"; `jurisdiction-tracker` skill — say "jurisdiction-standard"; `connection-discovery` skill — say "parameter-parameter"; `schemas/tier_derivation.py` — say "evidence_type-scope"; OD-73 — say "identity-need".
- **Status:** OWNER DECISION NEEDED

### profile
- **Means:** no governing sense for the bare word.
- **Authority:** none; `weighting_profile` is a schema object.
- **Not:** the group evidence is about — `governance/functional-taxonomy.md:209` (retired-live, Layer 2 codes) — say "population" (F1); one person's axis values — armature, superseded; audience emphasis — `weighting_profile` — say "weighting profile"; evidence make-up of a parameter-by-disability-lens — `governance/evidence-methodology.md:158` — say "evidence make-up".
- **Status:** OWNER DECISION NEEDED

### audience
- **Means:** who is reading: a reader-lens, the owner's "lens for navigating the page": "person with disability, advocate, architect, etc." (membership beyond the roles ruled 2026-12-04 left open).
- **Authority:** Owner statement 2026-12-07, reading 4; Owner statement 2026-12-07 (thirteenth), reading 1.
- **Not:** four audiences without advocate — `governance/audience-priority.md:24` — stale membership; advocate as a use-pattern — `governance/evidence-architecture.md:165` — stale; five roles with carer — `governance/evidence-architecture.md:163`; five chairs — `governance/grounds.md:124`; homepage doors and audience lenses — `architecture/navigation-modes.md`, `architecture/page-templates.md` (superseded in part). Say "reader-lens".
- **Status:** RULED

### model
- **Means:** an AI model or model class (Opus-class, Fable).
- **Authority:** `CLAUDE.md` §6.
- **Not:** a model of disability (identity, ICF, access need) — OR-1 of 2026-10-29 — say "disability-lens" (Owner statement 2026-12-07 (thirteenth), reading 2, which replaces the first entry's "approach"; F1); medical or social model as doctrine — `governance/mission-and-epistemics.md` — keep "medical model" only for the framing to avoid; pipeline model, entity model — say "pipeline map", "entity model".
- **Status:** RULED

### adjudicate
- **Means:** to determine, from the evidence, which figure is best-supported and how strongly; done at judgment.
- **Authority:** `CLAUDE.md` §6; DR-2026-07-21 product posture.
- **Not:** "never adjudicate a correct" path — same DR — that declines authority, not adjudication; resolve an escalated item (D-0188) — say "resolve".
- **Status:** RULED

### fixed by hand
- **Means:** a correction a session makes outside a writer, for a qualitative column or a failed write (correct content a writer cannot take for a reason other than the rule it enforces), recorded openly.
- **Authority:** Owner answer 2026-12-02 — OD-123; Owner answer 2026-12-02 — OD-129.
- **Not:** a refusal — a writer enforcing its rule — never fixed by hand; `CLAUDE.md` rule 10 ("written through verbs the CLI already has") and §4 ("Do not hand-write SQL against a table the CLI can reach") — stale where the ledger at `references/project-standards.md:9284` says rule 0 carries the owner's words.
- **Status:** RULED

### substrate
- **Means:** reserved for construction material (an element's substrate).
- **Authority:** owner ruling 2026-08-27 (`references/project-standards.md:2206-2208`).
- **Not:** a pipeline layer or "not a stage" — retired (D-0167); a data store or extraction table — `governance/pipeline-contract.yaml:201`, RATIFICATION-PACKAGE-2026-07-12 — say "table" or "store".
- **Status:** RULED

### locator
- **Means:** the page number and, where needed, the line in a source.
- **Authority:** Owner statement 2026-11-06 (fifth).
- **Not:** the table `source_locators` — it holds leads — say "lead" (F3).
- **Status:** RULED

### persistence
- **Means:** recording where a retrieved source can be found (the retrieval-log manifest line), not committing the file.
- **Authority:** Owner statement 2026-11-06 (fifth).
- **Not:** R10 persistence of the payload in the repository — `CLAUDE.md:416` — stale for large files.
- **Status:** RULED

### session numbering and working-session counters
- **Means:** stale senses of "session"; a session is one Claude chat session (F1 entry).
- **Authority:** Owner statement 2026-12-07 (seventh), reading 2 (its [ASSUMPTION] names these as stale).
- **Not:** a numbered `session_NNN.md` — `.claude/skills/session-consolidator/SKILL.md:148` — use the `session_YYYY-MM-DD-<slug>` stem; "every 25 working sessions" — `.claude/skills/doctrine-recheck/SKILL.md:4, :47`, `schemas/enums.py:408` — the counter was retired 2026-08-19 (session-consolidator skill :95); "B1 Session 8/9" — `architecture/schema-spec.md`, `governance/repo-strategy-revision-co.md` — say "workplan sitting"; a session filename in `created_by_session` — `architecture/sqlite-data-layer.md:109` — the DB holds the bare stem (`CLAUDE.md` §7).
- **Status:** RULED

<!-- Section (3): evidence words -->

### band
- **Means:** a marker, by its strength; `governance/tier-system.md` §8 says the bands are the markers of §5. Pointed at, not reproduced.
- **Authority:** `governance/tier-system.md` §8; F2's marker entry.
- **Not:** "weak band" for ○ alone versus every non-● marker — `.claude/skills/evidence-auditor/SKILL.md:47`, run-pipeline skill — say the marker glyph.
- **Status:** RULED

### proxy
- **Means:** two schema senses: the match grade `PROXY` in `evidence_population_match.match_grade`, and a determination resting on inference (`specifications.rests_on_proxy_inference`).
- **Authority:** the two schema objects. Whether every PROXY grade makes a value thin is open (`governance/tier-system.md:80`, "Not yet ruled (owner)").
- **Not:** a search a candidate was misfiled on — ledger 2026-09-26 — say "stand-in search"; coverage proxy — `governance/population-taxonomy.md:47` — superseded.
- **Status:** DERIVED

### insufficient
- **Means:** a relation from a finding to the baseline it says is inadequate: an insufficient finding says the code is insufficient, supplies no value, and is first-class evidence.
- **Authority:** Owner ruling 2026-09-13 — a finding that a CODE is insufficient supplies no value, and is still first-class evidence.
- **Not:** a weak finding — rejected in the same entry.
- **Status:** RULED

### co-production
- **Means:** disabled people producing the evidence; the warrant of Co-1, which keeps them credited.
- **Authority:** `CLAUDE.md` §6 and the opening of `CLAUDE.md` (item 3).
- **Not:** disabled people co-producing the guidebook's synthesis — `governance/co1-operational.md:91` (inoperative) — say "participation in synthesis"; a governance document shipped with its code — `governance/conceptual-model.md:7` — stale header; OT co-design at person scale — `governance/evidence-methodology.md` — say "co-design".
- **Status:** RULED

### freshness window
- **Means:** no governing sense: Co-1 re-verification is five years in `governance/time-model.md:117` (A9) and seven in `governance/legal-regulatory.md:57` (A11), both CANONICAL.
- **Authority:** none; tier-related doctrine needs the owner (`CLAUDE.md` §8).
- **Not:** —
- **Status:** OWNER DECISION NEEDED

### umbrella
- **Means:** no governing sense for keying rows on an umbrella identity: `CLAUDE.md` §6 says "never population umbrellas", and the owner's 2026-11-21 answer is read (as an [ASSUMPTION]) to allow a need keyed on NDV, COM, BRAIN or MH beside its members.
- **Authority:** Owner answer 2026-11-21 (second) (reading marked [ASSUMPTION]); `CLAUDE.md` §6.
- **Not:** WHO ICF block ("classification umbrellas", OD-74) — say "ICF block"; the specifications umbrella of the owner's example — F1 specifications.
- **Status:** OWNER DECISION NEEDED

<!-- Section (5): id spaces. Each entry: prefix, what it numbers, where the register lives, collisions. Ids are not listed. -->

### T1–T6, T-n
- **Means:** an unqualified T1–T6 is a level of the evidence ladder; register `governance/tier-system.md` §1.
- **Authority:** Owner statement 2026-12-07 (ninth), ACTION (1).
- **Not:** held tension [Tn] — `governance/held-tensions.md` — say "held tension T3"; task T-n — `workplan/2026-10-23-pipeline-resolution-workplan.md` (glossed in `governance/owner-browser.yaml:120`) — say "task T-3 (2026-10-23)"; task T-NNN — `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md` §3 and ledger supersession records — say "task T-117"; throughline T-NN — `architecture/d0139-amendment-2.md` — say "throughline"; temporal validator check T-01… — `governance/time-model.md` (validator deleted) — historical; pre-Stage-A decision T-0n — `governance/pre-stage-a-decisions.md` — superseded; workplan throughlines T1–T5 — superseded; "tooling T1" — `governance/stage-map.yaml:71` — say "tooling task"; payload labels T0, T1–T7 — DR records. Collisions: Tn tier × held tension × task × throughline; T-001 × T-01; T-NN matches the item-code regex.
- **Status:** RULED

### D-NNNN, D-n, DR
- **Means:** D-NNNN is a decision id in `decisions.decision_id`; a DR is a file `decisions/DR-YYYY-MM-DD-slug.md`; rulings live in the ledger.
- **Authority:** the table `decisions`; `CLAUDE.md` §9.
- **Not:** decision category D-DOCT… — `decisions.category` CHECK — a category, not an id; workplan data step D-n — 2026-10-23 workplan — say "data step D-2"; catalogue decision D1… — ledger 2026-10-09; Definition-of-Done line D-27, done-line D-02 — REMEDIATION-WORKPLAN §10; pre-Stage-A D-03 — superseded; lettered D-E, D-A…; doctrine delta id `D-2026-…` — `governance/doctrine-deltas.json`; design series D-NAV, D-TMPL, D-SCHEMA — architecture documents; directive D-1 — 2026-08-20 workplan. Collisions: D-2 × D2 × D-0002; D-03 × D-0003; D-SCHEMA as category and id series.
- **Status:** DERIVED

### OD-n, OQ-n
- **Means:** no default. The live owner decision register is `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md` §8, answered in the ledger; an older series sits in DR-2026-08-19 §9.
- **Authority:** none picks a default numbering.
- **Not:** DR-2026-08-19 §9 OD-n — mostly spent — say "OD-2 (2026-08-19)"; plan decisions OD-A…OD-G — decided 2026-08-31; OQ-n — DR records. Collisions: OD-2 × OD-02; two OD-10s in `governance/pipeline-contract.yaml` (:348 and the 2026-11-12 one in the `re_entry` text); OD-17 both pending (:7) and ratified (:396) in one file.
- **Status:** OWNER DECISION NEEDED

### OR-n, OW-n
- **Means:** owner prompts of `workplan/2026-10-23-pipeline-resolution-workplan.md` §4, written as prompts in `governance/owner-browser.yaml`; answers are ledger entries ("Owner rulings 2026-10-29 — OR-1, …").
- **Authority:** `references/project-standards.md:4600`, :4608.
- **Not:** no colliding space found.
- **Status:** RULED

### R-n
- **Means:** no default. Spaces: research-contract rules (`governance/research-contract.yaml`); RULINGS (`workplan/pipeline-state-graph/RULINGS.md`); spec-page render rules (`workplan/2026-10-30-ramp-spec-pages/reports/spec-page-design-requirements-2026-10-29.md`); owner rulings of 2026-08-18 and 2026-08-23 (DR-2026-08-19, DR-2026-08-24); audit items in code comments; schema representations (`architecture/schema-reconciliation.md`); project_rule R-NNNN and room ids R-ENT (architecture specs).
- **Authority:** none.
- **Not:** bare "R17" — `governance/owner-browser.yaml:603` — say "RULINGS R17" or "research-contract R17". Collisions: R5, R6, R7, R8, R11, R17 each name two or more rules.
- **Status:** OWNER DECISION NEEDED

### C-n (C7, C07)
- **Means:** no default. Spaces: `run_checks.py --selftest` C1…; `scripts/tests/test_db_integrity.py` C01…; `scripts/decision_capture.py` C1…; render-contract rules and render-audit checks; UI components C-01… (`architecture/page-templates.md`); retired validate_db checks; B1 criteria C-n.n; ratification actions; the owner's new item codes (second entry) and prior-version C-NN.
- **Authority:** none.
- **Not:** C7 (selftest, registry basis refs) × C07 (test_db_integrity, state-as-prose ban), one zero apart; C5 in `governance/retired-vocabulary.yaml:196` (test_db_integrity) × selftest C5; C9 decision_capture × selftest C9; C-04 new item × prior item × component. Say "selftest C7", "test_db_integrity C07".
- **Status:** OWNER DECISION NEEDED

### L1–L8, S1–S4
- **Means:** the adversarial review angles, the values of `adversarial_findings.lens` (L1 to L8 and S1 to S4). The space has no ruled name; bare "lens" is not one.
- **Authority:** the `CHECK` on `adversarial_findings.lens` for the values; Owner statement 2026-12-07 (thirteenth), reading 3 and its [OPEN] (left open; that entry's recommendation, not a ruling, is "adversarial-lens").
- **Not:** L0–L4 as Layer 0–4 — `architecture/meta-scripts-spec.md` — say "Layer 1"; test ids L01… — `test_db_integrity`; S1/S3 in `architecture/page-templates.md` — undefined; the three disability-lens columns — F1 — never call these a disability-lens or a reader-lens; until the owner names the space, cite "adversarial_findings.lens L1". The thirteenth entry writes "S1 to S3"; the CHECK holds S1–S4.
- **Status:** DERIVED

### `[A-Z]-NN`, E-##, E-n
- **Means:** a code of this shape met in the corpus is prior-version item content, never a container (index: `_archived/references/part04-item-index.md`). The owner's new scheme (category letter, item number) is F1's code entry, takes no prior letter, and is a position in the category, not an identifier, until the website is live.
- **Authority:** `CLAUDE.md` §7; Owner statements 2026-12-07 (second), (third) and (twelfth).
- **Not:** entity type E-01… — renamed ENT-## (`governance/conceptual-model.md`; DR-2026-07-21 entity-code rename); B1 epistemic requirement E-## — DR-2026-07-21 option-A execution; base-plan decision E1… — ledger 2026-11-06 (second); render-contract element E0… — run-pipeline skill; run-pipeline rule E1/E4; economics evidence tier E-1… — `economics-researcher` skill — say "economics tier"; execution-register item E9 — RATIFICATION-RECORD-2026-07-21; access-need codes such as `A-SIZE` — schema — alphabetic, not item codes. Collisions: every `[A-Z]-NN` space with the new scheme.
- **Status:** RULED

### P1–P3, P1+P2+P3
- **Means:** no default. Spaces: gap priority (`gaps.priority` CHECK); jurisdiction ranking (ledger 2026-10-30, OD-04); integrity-protocol modes (DR-2026-07-13); pipeline-contract principles P-1… (DR-2026-07-13); the P1.0 migration (071).
- **Authority:** none for bare P1; `gaps.priority` is DERIVED.
- **Not:** say "gap priority P1", "jurisdiction ranking P1+P2+P3", "integrity mode P1".
- **Status:** OWNER DECISION NEEDED

### rule N, §N
- **Means:** unqualified, a `CLAUDE.md` rule (0–10, §2) or section (1–9).
- **Authority:** `CLAUDE.md`.
- **Not:** Project Instructions standing rule #N — highest `governance/project-instructions-v*.md` — say "PI rule #7"; "rule #7 fields" — `gap-driven-mining` skill — say "the four gap falsification columns"; Standing Rule 2 — `schemas/temporal.py` — say "date-format convention"; earlier `CLAUDE.md` numbering (§2(b), rule 4b) in frozen ledger entries — historical.
- **Status:** RULED

### document-local series (F-n, I-n, B-n, G-n, RC-n, CO-n)
- **Means:** no default; each code is defined only by the document that numbers it (F1–F11 findings; I1–I6 invariants; B1–B9 ratification items; G1–G8 doctrine gaps; RC1–RC6 remediation classes of DR-2026-09-26 and RC-NNN recheck ids of `schemas/doctrine_recheck.py`; CO-NNNN change orders).
- **Authority:** none.
- **Not:** cite every such code with its document, e.g. "DR-2026-09-26 F5". Collisions: F5 × F5; I3 × I3; B1 × B1; RC4 × RC-004; CO-0009 × Co-1.
- **Status:** OWNER DECISION NEEDED

<!-- Section (6): retired tokens. One line each; never restated. -->

### audit.yml
Retired: see `governance/retired-vocabulary.yaml` RV-003.

### UNVERIFIED-1
Retired: see `governance/retired-vocabulary.yaml` RV-012.

### cross-population
Retired: see `governance/retired-vocabulary.yaml` (deferred entry `cross-population`).

### E-01 … E-20 (entity codes)
Retired: see `governance/retired-vocabulary.yaml` (deferred entry "E-01 .. E-20 (entity codes)").

### [DOCTRINE: sha]
Retired by OD-10 item 4 (2026-08-19); not registered in `governance/retired-vocabulary.yaml`. The attestation field `doctrine_sha` is live.

### collection (as a stage)
Retired by D-0167 (the stage is `evidence`); not registered in `governance/retired-vocabulary.yaml`.

---

## Owner decisions needed

Each recommendation is the recorder's, not a ruling. Per the eleventh entry, a hyphenated relationship term is proposed first where a relationship is being named.

1. **enforcement level.** Senses: the v2.3 1–5 spectrum; DR-2026-05-09 (level 3 = pre-commit); DR-2026-07-25 (level 3 = non-blocking CI); contract `enforcement_level`. Carriers: `governance/pipeline-contract.yaml:10`, `schemas/pipeline_contract.py:68`, `governance/project-instructions-v10_14.md:77`, `governance/check-registry.yaml:797`, `skills/adversarial-research_SKILL.md:9`. Recommendation: name enforcement by the registry `level:` alone; where the spectrum is meant, write "enforcement-spectrum level N (architecture v2.3)" and never bare "Level N".
2. **mining.** Senses: citation mining executed (owner 2026-09-18); extraction (owner 2026-10-09); gap-driven mining. Carriers: `governance/research-contract.yaml:316`, `governance/pipeline-operations.md:12`, `governance/citation-mining-protocol-memo-2026-05-11.md:36`. Recommendation: never bare; "citation-mining" (reading a source's bibliography), "gap-mining" (searching to close a gap), and "extraction" for reading figures.
3. **register.** Senses: owner decision register, retired-vocabulary register, decision register (archived), base concept register, audience voice, prose voice, linguistic register. Carriers: s3b:508, s4a:219, s4b:321. Recommendation: never bare; name the list ("owner-decision register", "retired-vocabulary register") and say "voice" for the prose sense.
4. **pair.** Senses: seven relationships. Carriers: run-pipeline, jurisdiction-tracker and connection-discovery skills; `schemas/tier_derivation.py`; ledger OD-73. Recommendation: "language-jurisdiction", "source-parameter", "jurisdiction-standard", "parameter-parameter", "evidence_type-scope", "identity-need"; drop bare "pair".
5. **profile.** Senses: population codes (retired-live), one person's axis values (superseded), audience emphasis (`weighting_profile`), evidence make-up. Carriers: `governance/functional-taxonomy.md:209`, `governance/evidence-architecture.md:180`, `governance/evidence-methodology.md:158`. Recommendation: "audience-weighting" for the `weighting_profile` sense and "parameter-by-disability-lens evidence make-up" for the last; retire bare "profile".
6. **freshness window.** Senses: Co-1 five years (`governance/time-model.md:117`, A9) and seven years (`governance/legal-regulatory.md:57`, A11). Recommendation: the owner picks one figure; the other file points at the one that holds it (rule 5). No new word is needed.
7. **umbrella.** Senses: `CLAUDE.md` §6 "never population umbrellas"; the 2026-11-21 reading (an [ASSUMPTION]) that a need may be keyed on an umbrella identity beside its members; ICF block; the specifications umbrella. Carriers: `CLAUDE.md:376-377`, `references/project-standards.md:8296`. Recommendation: the owner says whether the §6 ban covers umbrella-identity rows; name the allowed case "umbrella-member" keying and the ICF sense "ICF block".
8. **OD-n.** Senses: DR-2026-08-19 §9 series; OD-A…OD-G; the 2026-11-12 register. Carriers: `governance/pipeline-contract.yaml:7, :179, :348, :396`. Recommendation: the REMEDIATION-WORKPLAN §8 register is the default; an older OD is cited as "OD-n (2026-08-19)".
9. **R-n.** Senses: at least eight registers. Carriers: `governance/owner-browser.yaml:603`; `schemas/tier_derivation.py:7`; `schemas/evidence_state.py:11`. Recommendation: no bare R-n; cite "research-contract R17", "RULINGS R17", "render-rule R17".
10. **C-n.** Senses: selftest, test_db_integrity, decision_capture, render contract, components, criteria, new item codes. Carriers: `governance/pipeline-operations.md:116`, `governance/retired-vocabulary.yaml:196`, `CLAUDE.md:110`. Recommendation: cite "selftest C7", "test_db_integrity C07", "decision_capture C9"; reserve bare `X-NN` for the owner's new item codes once the scheme is built (positions until launch, twelfth entry).
11. **P1–P3.** Senses: gap priority, jurisdiction ranking, integrity mode, contract principle, P1.0 migration. Recommendation: "gap-priority P1", "jurisdiction-ranking P1+P2+P3", "integrity-mode P1".
12. **document-local series (F-, I-, B-, G-, RC-, CO-).** Recommendation: cite with the document ("DR-2026-09-26 F5"); no new word.
