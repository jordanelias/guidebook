# Governance audit — Reader D notes: conceptual model, taxonomies, armature drafts

Reader D, 2026-12-02. Read in full, every line: `governance/conceptual-model.md` (200 lines),
`functional-taxonomy.md` (438), `population-taxonomy.md` (177), `armature_v3_review.md` (372),
`armature_v4.md` (486), `armature_v4_resolutions.md` (866), `armature_v4_integration.md` (335),
`pre-decision-multimodal-access-armature.md` (127). (Line counts: `wc -l governance/<file>`; re-run
them, do not trust these.)

Method. Readers: `git grep -n -F '<file>' -- scripts schemas .github .claude skills tests references
architecture decisions attestations governance CLAUDE.md` (no `.ignore` blind spot). Live schema: read-only
`sqlite3` on `data/guidebook.db` (`PRAGMA user_version` gave 168 on 2026-12-02; re-derive it). Every DB figure
below carries the query that produces it; the figure beside it is the value on 2026-12-02, to be re-run, not
trusted. Anything not verified is marked [UNVERIFIED].

Rulings used throughout (cite once here; referred to by tag below):

- **R-AXIS**: "axes" retired as a domain term. Owner 2026-08-24, `references/project-standards.md:810`
  (*"I don't want axis to be used"*), superseding "the RULEs of 2026-07-22/23" (:813–817); executed by
  `scripts/migrations/109_drop_axes.sql` (drops `axes`, `access_need_axis_map`, `population_axis_map`,
  `situations`, `slugs.serves_axes`; header lines 4–6 also cite 2026-08-18 and 2026-09-13 *"AX- for an ICF
  code must never exist"*). `workplan/pipeline-state-graph/RULINGS.md:248` (R35): *"sentences in D-0170, D-0184,
  functional-taxonomy and the instrument that treat axes as live are stale"*, left to "an owner merge". The
  2026-08-18 statement itself: home not found in `sessions/`, `decisions/` or the ledger by `grep -rn
  relitigate` / `git grep` [UNVERIFIED beyond CLAUDE.md rule 0 and the 109 header].
- **R-POP**: population code scheme replaced. `decisions/DR-2026-07-23-population-schema-replace.md:1–10`
  (ADOPTED, owner 2026-07-23): flat community-organized set, no parent codes; supersedes
  DR-2026-07-21-two-layer-functional-taxonomy and DR-2026-07-22-population-representation-reconciliation "as to
  the population code scheme"; sub-decision 6 (:46–56) ratifies `COM`/`BRAIN` umbrella exceptions.
- **R-UMB**: anti-umbrella rule `project-standards.md:561–564` (2026-07-22) as amended by the design-equivalence
  exception :567–570 (2026-07-23).
- **R-LENS**: 2026-08-28 lens ruling `project-standards.md:2491–2544` (`population_code` retired in favour of
  lens columns), relaxed to "at least one" :2548–2585 (D-0182), lens count reduced to three by
  **R-MED** `project-standards.md:7688–7711` (owner 2026-11-16, *"delete medical taxonomy , medical maps and
  medical codes"*; migration 138).
- **R-ITEM**: item layer deleted (owner 2026-09-01; `scripts/migrations/107_drop_item_layer_cluster.sql`;
  `decisions/DR-2026-09-02-restore-research-code-leads.md:21`).
- **R-SUBJ**: judgment object is the canonical parameter, `project-standards.md:1317` (owner 2026-08-26).
- **R-SPINE**: the 2026-08-27 stage spine (D-0167), `governance/pipeline-contract.yaml:11–17`, replacing the
  ENT entity spine.
- **R-ENT**: entity codes `E-##`→`ENT-##`, `decisions/DR-2026-07-21-entity-code-namespace-rename.md`.
- **R-LENSES-BROWSE**: `decisions/DR-2026-08-27-four-taxonomies-are-browsing-lenses.md` (D-0170) — users choose
  the lens to browse by; medical lens later deleted by R-MED.
- **R-MARK**: markers ● T1/T2/Co-1/Co-2 · ◐ T3/T4 · ○ T5/T6 · ⚠ (owner 2026-11-14; `governance/tier-system.md`
  §5; CLAUDE.md §6).
- **R-VOCAB-MODE**: "Tier 1/Tier 2" as design modes and "Mode P/S" retired for Universal / Population / Person
  Mode, `governance/evidence-architecture.md:190–199`; `retired-vocabulary.yaml` RV-025/RV-026.

Live-schema facts used below (2026-12-02; query in brackets):
- Absent tables: `items`, `axes`, `population_axis_map`, `access_need_axis_map`, `situations`,
  `item_taxonomy_links`, `item_population_links`, `base_taxonomy_medical`, `population_icf_links` (renamed
  `identity_icf_map` by migration 115), `bpc_metadata`, `search_log`, `jurisdictional_values`
  [`select name from sqlite_master where type in ('table','view')`].
- `specifications` columns include `parameter_id, identity_code, icf_code, needs_code, design_scale, marker`;
  no `population_code`, `item_code`, `populations`, `design_stages`, `project_types`, `bpc_source_slug`
  [`PRAGMA table_info(specifications)`].
- `slugs` has no `serves_axes`; `evidence_sources` has no `used_in_slugs` [`PRAGMA table_info`].
- `base_taxonomy_identity`: 23 rows, all `status='active'`, incl. `MOVE`, `VES`, `BAR`, `ALL`, `MH`; `parent_code`
  NULL on every row [`select identity_code,status,parent_code from base_taxonomy_identity`].
- `life_stage_modifiers`: rows `SEN`, `CHD` [`select * from life_stage_modifiers`].
- `identity_icf_map.mapping_confidence` CHECK is `('high_predictive','moderate_contextual','low_indicative')`
  [`select sql from sqlite_master where name='identity_icf_map'`].
- No script named `validate_population.py`, `validate_items.py`, `validate_axes.py`; `schemas/` holds no
  `specification.py`, `bpc_metadata.py`, `connection.py`, `slug.py`, `gap.py`; no `scripts/convert_*.py`
  [`ls schemas scripts`]. `scripts/validate_schema.py` has `ENTITY_REGISTRY = {}` and its registry entry was
  deleted 2026-09-10 (`governance/check-registry.yaml:487–503`).

---

## 1. `governance/conceptual-model.md`

**(1) What / type.** The A3 "Conceptual Model" sign-off of 2026-04-26: a 20-entity inventory (`ENT-01`…`ENT-20`),
an ASCII relationship map, an A3 session plan, T-03 schema encoding, four open A3 decisions, and a final audit.
TYPE: **historical phase record (signed-off, superseded as the data model)**, with two later banners (line 4
R-ENT amendment; line 5 R-ITEM note added 2026-11-26) and one tail pointer (line 200, 2026-08-23).

**(2) Readers.**
- `CLAUDE.md:543` — §9 table: *"Entity model, ICF frame | `governance/conceptual-model.md`,
  `governance/functional-taxonomy.md`"* (prose pointer, loaded every turn).
- `governance/pipeline-contract.yaml:287–288` — specification stage `anchor:` *"conceptual-model.md:91 ("BPC
  synthesis produces specifications"), restored by D-0167"*. A hand-typed LINE-NUMBER anchor. It was 90 until
  commit 183a6d6 (2026-11-26) inserted line 5 and moved it; that commit updated the contract in step. No check
  validates `anchor:` text (`scripts/audit/pipeline_contract_audit.py` only uses `anchor` in fixtures, :255, :329).
- `governance/pipeline-contract.yaml:136` — evidence `anchor: 'EvidenceSource corpus (ENT-02)…'` (uses this
  file's code).
- `governance/research-contract.yaml:120` — R4 `anchor: "governance/conceptual-model.md;
  governance/functional-taxonomy.md; specifications"`. Surfaced at SessionStart by the research-contract hook;
  `research_contract_sync` is blocking (CLAUDE.md §7). Editing R4 needs the hook text kept in sync.
- `references/project-standards.md:1325` (R-SUBJ entry) cites *"`governance/conceptual-model.md:92`"* for the
  item-rollup sentence. That line is now **blank**; the sentence is line 93 (the 2026-11-26 insertion moved it).
  Append-only ledger — stale pointer, cannot be edited in place.
- Decisions: `DR-2026-07-13-pipeline-contract.md:8,24` (cites "§2.1 (the E-02→E-03→E-01→E-08 spine)", pre-R-ENT
  codes), `DR-2026-07-21-entity-code-namespace-rename.md:5,14,43,65`, `DR-2026-05-29-evidence-hierarchy-
  reconciliation.md:4`; `armature_v4_integration.md:5`; `scripts/migrations/057_baseline_2026-08-12.sql` (text).
- **No code parses it.** No skill reads it (grep of `skills/` `.claude/` empty). `ENT-20` is used in
  `architecture/schema-spec.md:701`, `architecture/d0139-amendment-2.md:346,353`; `schemas/evidence_source.py:10`
  docstring cites `ENT-03`.

**(3) Stated vs actual status.** Stated (line 4): *"SIGNED OFF 2026-04-26 · Amended 2026-07-21"*, plus line 5
banner. Actual: the entity model is **not the live data model**. R-SPINE replaced the entity spine
(`pipeline-contract.yaml:11–16`: *"This line still carried the pre-2026-08-27 ENTITY spine … The owner's
2026-08-27 ruling replaced that spine"*). CLAUDE.md §9 still routes "Entity model" here.

**(4) Outdated passages (quote → what overtook it).**
- :17–28 table "Schema | Converter": `specification.py`, `bpc_metadata.py`, `connection.py`, `slug.py`, `gap.py`
  and every `convert_*.py` — **absent from the repo**; only `schemas/evidence_source.py` survives.
- :24 *"ENT-06 Search Log … DEFERRED"* and :21 *"ENT-03 BPC Entry"* — no `search_log` or `bpc_metadata` table;
  research is `search_executions`; BPC survives only as `slugs.bpc_path` and `evidence_sources.bpc_shorthand`/
  `bpc_note`, and `references/bpc/` (31 entries, `ls references/bpc | wc -l`).
- :26, :72, :93, :95, :97 Item (ENT-08) — R-ITEM; banner line 5 covers this but the body is unchanged.
- :36 *"ENT-11 Population | DONE (enum)"* — `PopulationCode` enum retired (population-taxonomy.md:154, R44); the
  identity lens is `base_taxonomy_identity` (CLAUDE.md §6).
- :47–56 *"### 1.3 Cross-cutting axes … `design_stages: list[str]` on Specification"* — the term is R-AXIS-retired as
  a layer name, and `specifications` has no `design_stages`/`project_types` columns. `schemas/enums.py:264,276`
  `DesignStage`, `ProjectType` survive with **no reader** (`git grep -n -E 'DesignStage|ProjectType' -- scripts
  schemas` hits only their definitions) — dead code outside this audit's scope, flagged.
- :91 (the pipeline-contract anchor) *"Sources feed into BPC entries. BPC synthesis produces specifications … The
  `bpc_source_slug` field on Specification already encodes this. The `used_in_slugs` field on Evidence Source
  encodes the inverse."* — line 5 claims this paragraph *"is not affected"*. It is: neither column exists, and the
  ruled spine is evidence → judgment → synthesis → specification (R-SPINE; CLAUDE.md §3), not "BPC synthesis".
  The contract's specification anchor therefore points at a sentence whose mechanism is gone.
- :101 *"The `populations` array on Specification encodes this"* — R-LENS (`identity_code`, `icf_code`,
  `needs_code`).
- :105–141 §3 A3 session plan; :161–168 §5 D-A3-01…04; :197 *"Next phase: A4 (Voice)"* — the Stage-A phase plan
  is not the operative plan (CLAUDE.md §9 → DR-2026-08-19 instrument). D-A3-0n codes appear nowhere else
  (`git grep D-A3-0` hits only this file).
- :181 *"scripts/validate_schema.py (6 entity types + cross-check) ✓"*, :182 *"CI schema job ✓"* — `ENTITY_REGISTRY
  = {}`; the `validate_schema` registry entry was deleted 2026-09-10 (`check-registry.yaml:487`).

**(5) Hand-typed volatile facts (rule 7/7a).** All presented as current "Records"/status with no generation stamp
except the closing `DATE: 2026-04-26` (:198):
- :19 *"73"* specifications — live 8 [`select count(*) from specifications`]. **False now.**
- :20, :155, :180 *"531"* sources, *"531/531 pass"* — live 59 [`select count(*) from evidence_sources`]. **False.**
- :22 *"191"* connections; :122 *"181 records"* — live 0 [`… from connections`]. **False.**
- :23 *"64"* slugs — live 106 [`… from slugs`]. **False.**
- :25 *"161"* gaps — live 392 [`… from gaps`]. **False.**
- :21 *"78"* BPC, :115 *"76 files"*, :24 *"~76"* search log, :26 *"~90"* items, :30 *"1098 records"*, :155
  *"clinical+co1=91=tier1"*, :185 *"17 diagnostic issues"* — subjects gone; unverifiable/void.
- :178 jurisdictions correctly written as a command (`SELECT COUNT(*) FROM base_jurisdictions`) — compliant.
- :191 *"defines 20 entities … 6 entity types are schematized … 4 entities are deferred … 6 entities … 2 cross-cutting
  axes"* — structural counts of a frozen design; false as a description of the repo now.

**(6) Contradictions.**
- With CLAUDE.md §3/§9 and `pipeline-contract.yaml` `stages:`: CLAUDE.md sends readers here for "Entity model",
  yet the spine CLAUDE.md marks as checked is the seven stages; this file has no stage concept.
- Internal: line 5 says §2.1's evidence-flow paragraph is "not affected"; that paragraph names two dead columns.
- With the live schema: every column named in §2.1 (`bpc_source_slug`, `used_in_slugs`, `item_code`,
  `populations`) is absent.
- With `project-standards.md:1325`: the ledger's `:92` pointer is now a blank line.

**(7) Duplication.** :13 namespace note restates `DR-2026-07-21-entity-code-namespace-rename.md` (single home: the
DR). :200 pointer restates the 2026-08-23 directive (home: ledger).

**(8) Proposed disposition: ARCHIVE to `_archived/governance/conceptual-model.md` (frozen A3 record)**, after
repointing its callers. It is **not** the sole home of any live decision found: the ENT codes are frozen
vocabulary (no live code keys on them), and the only live idea it carries ("specifications are produced by
synthesis") has its ruled home in R-SPINE. Pre-conditions (rule 4 sweep): repoint `pipeline-contract.yaml:287`
(specification anchor → the R-SPINE stage text, not a line number) and :136 (`ENT-02`), `research-contract.yaml:120`
(R4 anchor → R-LENS entries), CLAUDE.md:543 (→ `pipeline-contract.yaml` `stages:` / `governance/stage-map.yaml`).
Owner sign-off not required (data-model description, not doctrine), but CLAUDE.md §9 edits are the owner's file.

---

## 2. `governance/functional-taxonomy.md`

**(1) What / type.** "Two-Layer Model (Axes × Profiles)" v1.2: §0.5 irreducibility principle; 17-axis register
(`AX-AMB`…`AX-CNT`); reconciliation with armature §5; profile layer (emergence guarantee, mapping confidence,
membership doctrine, anti-umbrella rule); per-code disposition table; curation rules (situations, assisted use,
non-DOI intake); vocabulary reconciliation; migration plan. TYPE: header says **operative doctrine (RATIFIED)**;
in fact **largely superseded doctrine** whose core mechanism (axes) was dropped, with several **sole-home doctrinal
passages** still live.

**(2) Readers.**
- `CLAUDE.md:543` §9 table ("ICF frame").
- `governance/research-contract.yaml:120` R4 anchor (as above).
- `governance/retired-vocabulary.yaml:611,616,632` — RV-010 (*physically disabled*) and RV-011 (*energy-limiting
  chronic illness*) `exempt_paths` and `replacement: … see governance/functional-taxonomy.md §3.3`. **Read by code**:
  `scripts/audit/retired_vocabulary_audit.py:58` loads the register and :221 reports any exempt path that no longer
  exists as a DEAD EXEMPTION. Moving this file without editing the register changes that check's output; and the
  file contains the banned phrase twice (`grep -c 'physically disabled' governance/functional-taxonomy.md` → 2),
  so moving it outside `_archived/**` (globally exempt, `retired-vocabulary.yaml:86`) would also raise hits.
- `governance/held-tensions.md:124,351,371,382` (T2/T3/T4/T9 canon), `decisions/RATIFICATION-RECORD-2026-07-21.md`,
  DR-2026-07-21-two-layer…, DR-2026-07-22-work-from-axes, DR-2026-07-22-population-representation…,
  DR-2026-07-23-population-schema-replace, attestations ×2, `project-standards.md` ×2 (incl. :561 the RULE).
- Migrations 057/074/109 and two 2026-11-21 data migrations quote it (text, frozen).
- `workplan/pipeline-state-graph/atoms/atoms-ent.jsonl` quotes lines 163, 252, 339, 422 by number (ENT-076,
  ENT-105, ENT-156, ENT-180) — line-anchored atoms that break on any edit.
- No script or skill parses it.

**(3) Stated vs actual status.** Stated :3–4 *"RATIFIED — owner directive "Ratify all", 2026-07-21. Doctrine
OPERATIVE"*. Actual:
- Layer 1 (axes) is **retired and dropped** (R-AXIS; migration 109). R35 names this file stale.
- Layer 2 code scheme and §4 dispositions superseded by R-POP (DR-2026-07-23:6–8).
- Anti-umbrella rule amended by R-UMB exception (COM, BRAIN) — not reflected here.
- `held-tensions.md:382` lists it as *"PROPOSED"* — a third status for the same file.
- CLAUDE.md §6 states the successor frame: *"Work from the ICF/access-need frame with codes AND names, never bare
  axis codes, never population umbrellas"*.

**(4) Outdated passages.**
- :12–22 *"This taxonomy is the data-model execution of `governance/armature_v4.md` §§4.2–4.3 and §5"* — the
  execution was dropped (109).
- :9 *"Staged schema: `working/taxonomy/staged_schema_functional_axes.sql`"* — **file does not exist** (`ls`).
- :95–99 §0.5(5) *"curated in the `situations` entity (§5.4) … Their existence in the schema is the project's
  structural admission that the person exceeds the profile"* — `situations` dropped by 109 (0 rows when dropped).
  The principle's stated structural guarantee is now **false**.
- :121–125 §1 table *"Live database … flat codes (… CFS, POTS, MCAS, PCS…)"* — R-POP; none of CFS/POTS/MCAS/PCS/
  VIS/UPL/SENS/OFS/NEU/DBL/LCOV/OAD is in `base_taxonomy_identity`.
- :141–144 *"`item_taxonomy_links.icf_code` (`item_axis_links` until migration 065 folded it in)"* — R-ITEM.
- :146–166 §2.1 axis register, :168–172, :174–185 §2.2, :187–205 §2.3 — R-AXIS. Ledger entry ENT-076
  (`AMBIGUITIES.tsv:99`) records that the AX-COG-L requirement survives under ICF codes b117/b167/d166/d310/d315.
- :225–234 §3.2 mapping confidence *"high-predictive … moderate … low … minimal"* — live CHECK is three values
  `high_predictive`/`moderate_contextual`/`low_indicative` (rule 8: the CHECK is the vocabulary). Four vs three.
- :252–271 §3.3 *"Work from axes — no armchair umbrellas … Broad umbrellas … are forbidden as profile codes"* —
  "axes" retired (R-AXIS); the forbidding is amended by the R-UMB exception (`COM` is precisely an
  "energy-limiting" style cluster: DR-2026-07-23:28 `{OFS,CFS,MCAS,POTS,LCOV}→COM`). The prohibition's surviving
  form is CLAUDE.md §6.
- :282–306 §4 disposition table and :308–315 admitted/deferred profiles (`OAD`, `LCOV`, `PCS-TBI`, `NEU/EPI`…) —
  R-POP (DR-2026-07-23:24–30).
- :327–341 §5.3 annotation *"SUPERSEDED by owner ruling DR-2026-08-24 §2.4"* — that DR §2.4 was itself overruled
  (CLAUDE.md §6: *"The crossing is JUDGMENT's output (owner, 2026-08-27, overruling `DR-2026-08-24` §2.4)"*); the
  column it discusses no longer exists; *"measured 2026-09-02, `serves_axes` is populated on 1 of 106 rows"*.
- :365–366 §5.8 *"`axis with zero slugs` … (extend `db.py validate`)"*; :386 §7 *"Item codes A–K"*; :396–405 §8;
  :425–438 §9.2–9.8 (backfill `slugs.serves_axes`, regenerate FDA skill from axis register, close GAP-277 via
  AX-COG-L) — all void after 107/109.

**(5) Hand-typed volatile facts.** :146 *"(17)"*, :125 *"17 axes"*, :187 *"20-axis candidate set"*, :397 *"five STUB
axes"*, :426 *"the 17 axes"* (table dropped; was 17 at drop per 109 header). :334 *"1 of 106 rows"* (column dropped).
:430 *"(79 slugs)"* (live 106 [`select count(*) from slugs`] — **false**), :431 *"the 87 FDA audit briefs"*
[UNVERIFIED], :400 *"AR/HI/BN/SW at zero; ~82% of coverage cells NOT-RUN"* [UNVERIFIED; no stamp]. :392 lang_jur_map
correctly carries the command — compliant.

**(6) Contradictions.**
- Header RATIFIED/OPERATIVE vs `held-tensions.md:382` PROPOSED vs R35 stale.
- §3.2 four confidence levels vs live CHECK three levels vs armature_v4 §4.2 four levels.
- §3.3 "forbidden" umbrellas vs R-UMB ratified exceptions.
- §0.5(5) "existence in the schema" of `situations` vs migration 109.
- §1 reconciles with `population-taxonomy.md` "(CANONICAL, A7)" — itself now superseded (see §3 below).
- §2.3 cites armature §5 as 20 axes; resolutions Q7 settled 18; this file 17; pre-decision 12 (see cross-file).
- CLAUDE.md §9 calls this the "ICF frame"; the live ICF frame is `base_icf` + `access_needs` + `access_need_icf` +
  `identity_need_icf` + `identity_icf_map` (`select name from sqlite_master where name like '%icf%'`), for which
  this file says nothing.

**(7) Duplication.** §3.2 copies armature_v4 §4.2 and resolutions Q12 (single home today: the
`identity_icf_map.mapping_confidence` CHECK for the vocabulary; the doctrine sentence "navigation hypotheses, not
prescriptions" is in armature_v4.md:89/:230 and here :227). §0.5 is summarized in `RATIFICATION-RECORD-2026-07-21.md:7,28`
and `held-tensions.md` T9 (:326–371). §3.3 is a copy of the ledger RULE :561–564 (home: ledger). §2.3 restates
armature §5. The DeafSpace / d340 carve-out (:164, :287) restates resolutions Q9.

**(8) Proposed disposition: ARCHIVE the body; first LIFT the live remainder into its proper home.** This file is the
**sole home** of live material that cannot be archived with it:
1. **§9.1 (:409–424) owner directive 2026-07-21** — *"We don't have access to lived experience… that implies … an
   infinite surface"*; lived experience is a standing openness, never a completeness gate. `git grep -i 'infinite
   surface\|completeness gate'` outside this file finds only the atoms file. Sole home of an owner statement.
2. **§0.5 irreducibility principle (:58–115)** in full text — the RATIFICATION-RECORD and held-tensions T9 only
   summarize/cite it; T9 calls it the operationalization. Owner adjudication ("something is better than nothing…")
   also at RATIFICATION-RECORD:7.
3. **§3.3 membership doctrine (:236–250)**: diagnosis-optional, ICD-11 negative commitment, identity profiles carry no
   ICD anchor, naming defers to community via `term_aliases` [no other home found by grep for "negative commitment"
   — UNVERIFIED that none exists].
4. **§5.6 non-DOI intake path (:356–362)** — `git grep -i 'non_doi_intake'` finds no other home (DR-2026-07-20-
   citation-mining-methodology-corrections.md:33–39 is adjacent but not the same rule).
5. Population-specific design-demand content in §2.1/§4 that has no other governance home: squat and sitting WC
   typologies first-class (:166), floor-level living (:150), post-exertional malaise as harm vector (:301), MCAS
   contested-legitimacy note (:302) (`git grep -l -i` for each: functional-taxonomy plus at most a DR/ledger copy).
Everything else (axis register, §4 table, §6, §8, §9.2–9.8) is superseded and archivable. **Owner sign-off required**:
this is population-taxonomy and doctrine (owner-only), R35 explicitly reserves it to "an owner merge", and
retired-vocabulary RV-010/011 exempt paths and replacement text must move with it.

---

## 3. `governance/population-taxonomy.md`

**(1) What / type.** A7 Population Taxonomy (2026-04-29): 11 top-level codes + slash sub-codes, supplementary codes,
inheritance rules, distinctness / co-occurrence / one-slug-one-population rules, conflict domains, change process.
Carries a superseded banner (:9–25). TYPE: **superseded doctrine with a banner**; body explicitly "await[s] a full
rewrite" (:25).

**(2) Readers.** `architecture/schema-spec.md:860` (*"Population taxonomy | `governance/population-taxonomy.md`
(A7) | `population` | enumerated 12+ codes present; sub-codes have parent FK"* — false on both counts);
`governance/held-tensions.md` 13 hits (:20 "CANONICAL", :64, :142, :188, :198, :204, :209, :290, :298, :370, :380,
:394, :399); `functional-taxonomy.md` 8 hits; `project-standards.md` 10 hits; 6 decisions, 4 attestations,
`references/audits/methodological-audit_2026-04-30.md`; migrations (text). No code or skill parses it.

**(3) Stated vs actual status.** Self-contradictory: :2 *"SUPERSEDED (population code set)"* vs :171 *"Status |
CANONICAL"*. `held-tensions.md:20,380` still calls it CANONICAL. Actual: R-POP replaced the code set and the
parent/slash model; `base_taxonomy_identity` is the single source (:154, CLAUDE.md §6). The rewrite owed by
`DR-2026-07-23-population-schema-replace.md:84` (*"`governance/population-taxonomy.md` full rewrite to the
community-organized model"*) is outstanding since 2026-07-23.

**(4) Outdated passages.**
- :9, :23 *"Access-Taxonomy Axis-2 population set"*, *"Access needs (Axis 1) are the tagging axis"* — R-AXIS
  vocabulary inside the banner itself.
- :29–47 §1.1 11 codes, sub-codes; :47 *"IntD … is NOT a top-level code. It is proxied through DEM … No §2.12"* —
  R-POP (`ID` first-class; banner :20 says so).
- :49–60 §1.2 *"BAR in Volumes I–II is an error. The validator flags any BAR code outside Supplementary Part 4"* —
  no such validator exists; `BAR` is an active row of `base_taxonomy_identity` (category `general`).
- :66, :120–123, :132 *"The validator rejects …"* — no validator (`scripts/validate_population.py` absent; `git grep
  -E 'VIS/DEAF|Supplementary Part 4' -- scripts` empty). False present-tense enforcement claims.
- :70–110 §2 sub-code hierarchy — R-POP (*"no parent codes, no containment"*); `parent_code` NULL on all rows.
- :118 *"VIS, DEAF, DBL"* — codes renamed `BLIND`, `DEAF`, `DEAFBLIND`; doctrine DBL ≠ VIS+DEAF survives as a rule
  (ledger :38).
- :136 §3.3 already marked superseded (2026-11-15 record, ledger :7617).
- :140–144 §3.4 *"At Universal Mode … At Tier 1 … At Tier 2: they step aside"* — R-VOCAB-MODE (should be Population /
  Person Mode).
- :148 *"11 × 10 = 110 population pairs vs. 12 conflict domains"* — 11 is the retired count.
- :5, :172 *"workplan-orchestrator §Population Codes"* — skill deleted (ledger :4951); :5 *"project-standards (L11,
  L38, L41, L96, L118)"* — line pointers into the append-only ledger: L41 is blank, L96 a `DATE:` line, L118 a
  heading (`sed -n '<n>p'`). Drifted.
- :173 *"Forward dependencies | A13 doctrine-recheck"* — phase plan obsolete.

**(5) Hand-typed volatile facts.** :12, :15 *"23 codes"* with the list — true today (23 rows), but `MOVE`/`VES` are
slated to retire in place (T-114, :16), and the count is typed, not derived (rule 7a). :29, :31 *"11 top-level"*,
:51 *"Four additional codes"*, :148 *"12 conflict domains"* [12 UNVERIFIED; `conflicts` has 0 rows, `select count(*)
from conflicts`].

**(6) Contradictions.** :2 SUPERSEDED vs :171 CANONICAL (internal). Section numbering jumps §3 → §5: **no §4
exists**, yet `held-tensions.md:204` cites *"the validator's category rules (population-taxonomy §4)"* — dangling
pointer [whether a §4 ever existed: UNVERIFIED; shallow history]. `functional-taxonomy.md:123` and armature_v4 §5.3 /
resolutions Q10 restate the retired 11-code set as current. `architecture/schema-spec.md:860` asserts parent FKs.
With CLAUDE.md §6 ("never population umbrellas"): consistent in spirit; with R-UMB: silent on COM/BRAIN exceptions.

**(7) Duplication.** :118 restates ledger RULE :38; :127–132 restates CO-0003 (ledger); :140 restates ledger :11
("not uniform"); :146–148 restates the `cross-population-conflict-mapper` skill's conflict-domain method. The 11-code
list is copied in functional-taxonomy §1/§4, armature_v4 §5.3, resolutions Q10.

**(8) Proposed disposition: REWRITE (owner-gated), then archive the old body.** Keep a short live file whose only
content is the rules that survive R-POP and that have no other home: ALL is a scope qualifier and not combinable
(:62–66, currently unenforced — say so), DBL ≠ BLIND + DEAF (:118, already ledger :38), `+`/`/` co-occurrence
notation (:127–132, ledger CO-0003), the change process (:152–161), and a pointer to `base_taxonomy_identity` +
`life_stage_modifiers` for the codes (derived, never listed). Archive §§1–2 and the crosswalk banner. The BAR
"Supplementary only" rule needs an owner answer (below). **Owner sign-off required** (population taxonomy is
owner-only; DR-2026-07-23:5 *"DG-NON (population taxonomy is owner-only)"*). Repoint `architecture/schema-spec.md:860`
and `held-tensions.md:204`.

---

## 4. `governance/armature_v3_review.md`

**(1) What / type.** Sonnet 4.6 "Tri-Lens Review" (2026-04-27) of the (unfiled) `armature_v3.md` through CRPD,
WCAG 2.2/COGA and usability lenses; 26 synthesis items. TYPE: **critique (historical review)**. The reviewed
document `armature_v3.md` is not in the repo (`ls governance/armature_v3.md` → absent) [UNVERIFIED whether it
exists elsewhere].

**(2) Readers.** `governance/evidence-architecture.md:216` (*"the full article-by-article critique is
`governance/armature_v3_review.md`"*) — a live doctrinal pointer; `governance/migration-survival.md:125`;
`armature_v4_integration.md:322`; `DR-2026-07-12-versioning-and-archive-consolidation.md:19`; attestation
`sessions_session_2026-08-16-ladder-and-vocabulary-sweeps.json:43` (it was vocabulary-swept). No code reads it.

**(3) Stated vs actual status.** Stated :6 *"Sonnet-drafted critique … flagged for Opus session"*. Actual: a frozen
audit trail; its actionable items were consumed by armature_v4 (synthesis items 1, 3, 5, 6 partly, 7, 8, 9, 11, 12
appear in v4 §§4.5, 5, 7.3, 8, 9, 10) and resolutions Q19/Q21/Q26/Q32–Q37.

**(4) Outdated passages.**
- :52 item 9 *"remove "natural workflow" framing"* — **not fully adopted**: armature_v4.md:99 still says *"The
  natural workflow for many users is population entry followed by axis refinement"*.
- :23, :58 items 1/12 (Art 12 supported decision-making for the carer role) — **rejected** by resolutions Q26
  heading :570 *"Not proxy. Not supported-decision-making frame."* (see cross-file).
- :30–35, :311 *"Universal Mode / 1 / 2"*, *"Tier 1 … Tier 2"* — R-VOCAB-MODE.
- :127, :137 *"evidence marker (●/○)"* two markers — R-MARK (four).
- :48, :103–110 auditory axes / "20 axes" — R-AXIS.
- :85 *"KFA, BPC, DAR, … DEM, NDV, OFS, IntD"* — codes retired (R-POP).

**(5) Hand-typed volatile facts.** :103, :108, :327 "20 axes", "6 clusters" — design-draft counts of a retired layer;
not live claims. None about the DB.

**(6) Contradictions.** With resolutions Q26 (carer framing). With R-MARK. With armature_v4:99 (natural workflow).

**(7) Duplication.** CRPD Art 9/Art 5 mapping :30–35 → copied into armature_v4 §7.3 (:310–315), integration :18,
:125, :258, and evidence-architecture.md:216 (live home). WCAG 2.2 criteria :68–73 → resolutions Q32 table
(:692–706). Evidence-marker text equivalents :135–137 → armature_v4 §10 :438, resolutions Q36.

**(8) Proposed disposition: ARCHIVE to `_archived/governance/`** after repointing `evidence-architecture.md:216`
(the "article-by-article critique" pointer can follow the file to `_archived/`). Not the sole home of any adopted
decision: the Art 9/Art 5 mapping lives in evidence-architecture.md:216. It is, however, the only written CRPD
Art 12 / Art 19 analysis in governance [UNVERIFIED by full grep of governance for "Art 12"]; that is review content,
not a decision. No owner sign-off needed for an archive move of a non-doctrinal review.

---

## 5. `governance/armature_v4.md`

**(1) What / type.** "Pre-Decision: Person-Profile Armature — Query Architecture", v4 (2026-04-28), Sonnet-drafted:
definitions, two-layer architecture, entry paths, five scope sub-dimensions, role layer, output, worked example,
20-axis candidate set, methodological transparency, framework reconciliation, 37 open questions, authority and
validation, tool accessibility. TYPE: **pre-decision draft** (self-declared :3 *"NOT decision-quality"*).

**(2) Readers (most cited of the family).** `governance/evidence-architecture.md:5` (listed under *"Doctrinal
basis"*), :29 (*"Role presentation layer ("role does not change the underlying data") | `governance/armature_v4.md`
§4.5"*), :163, :165, :196–197; `governance/held-tensions.md:21,60,61,142,209,220–221,344,381`;
`functional-taxonomy.md:12–22`; decisions: DR-2026-07-12-evidence-architecture-unification (:7, :14, :52, :82, :93),
DR-2026-07-12-website-architecture-lock (:6, :15, :29, :36), DR-2026-07-13-person-mode… (:51), DR-2026-07-14-person-
mode-governance-reconciliation (:50), DR-2026-07-21-held-tensions-register, DR-2026-07-21-two-layer…;
`project-standards.md:8982` (OD-108: *"Callers owed a pointer to §5, each still putting expert consensus at ○ …
`governance/armature_v4.md`"*). No code or skill reads it.

**(3) Stated vs actual status.** Stated pre-decision. Actual, mixed:
- **Live by citation**: §4.5 role layer (*"Role does not change the underlying data"* :131; *"Carer as distinct
  role"* :129) is cited as doctrinal basis by evidence-architecture.md:29 and held-tensions T5 (:220–221). It is
  effectively the **sole full-text home** of the five-role table and the carer-not-proxy sentence
  (`audience-priority.md` holds primary/secondary audiences and the advocacy-brief use pattern, :57, not the role
  table) [UNVERIFIED that no other governance file restates the five-role table; grep for "carer" in
  audience-priority/evidence-architecture/mission/voice-style found only :57 and citations].
- **Deferred then voided**: DR-2026-07-12-website-architecture-lock:29,36 (ACCEPTED 2026-07-13) scoped the
  18-axis/`PopulationCategory` model to *"a deferred v2 enhancement layer … not retired, only deferred"*; R-AXIS then
  retired axes outright, removing the premise of that deferral.
- **Transformed into live successors**: two parallel entry paths, *"Neither is primary. Neither is fallback"* (:93)
  → R-LENSES-BROWSE (users choose the lens); mapping-confidence (§4.2) → `identity_icf_map.mapping_confidence`
  (three-level CHECK, via DR-2026-07-13-value-genealogy-and-derivation-handshake.md:33 "armature Q12 mapping-
  confidence classifications"); age modifier → `life_stage_modifiers`.

**(4) Outdated passages.**
- :35 *"Evidence marker. ● … tiers 1–6 … ○ … inferred from clinical reasoning, adjacent evidence, or expert
  consensus"* — R-MARK; and OD-108 (`project-standards.md:8975–8983`) records this file as a caller still owing a
  pointer to tier-system §5 on expert consensus. **Unrepaired.**
- :41, :168, :313–317 *"Universal Mode … Tier 1 … Tier 2"* as design hierarchy — R-VOCAB-MODE; the
  unification DR's rename was applied only to §4.5/§4.6 (DR-2026-07-12-evidence-architecture-unification.md:93), so
  §2/§4.7/§7.3 still use the retired sense.
- :45 *"KFA. Key Functional Attribute — structured specification entity"*, :46 *"DAR. Design for Ageing and
  Resilience"* — terms with no other home in governance/decisions/scripts/skills (`git grep -l -F KFA` → this file and
  v3 review only). Dead vocabulary.
- :56, :101, :238–240 *"The current population taxonomy (MOB, VIS, DEAF, NEU, DEM, NDV, etc.)"*, *"11 population
  codes … Population codes are embedded throughout the data model — all 6 A3 entity types reference them"* — R-POP,
  R-LENS.
- :70 *"It is not a 7th entity type in the A3 data model"* and :341–347 *"A3 signed off with 6 entity types … implies a
  7th entity type: PopulationCategory"* — A3 entity model obsolete (see §1 above); `PopulationCategory` appears
  nowhere in schema or code (`git grep -l PopulationCategory` → armature files + two DRs).
- :76–101 Layer 1 axes, :176–216 §5 axis candidate set, :99 "natural workflow", :101 reverse retrieval by population
  code — R-AXIS, R-LENS.
- :109 *"Item categories per A3 entity model (A–K)"* — R-ITEM.
- :220 *"IntD … has no standalone population code — provisions proxied through DEM and NDV"* — R-POP (`ID` first-class).
- :244 *"BAR is not a main taxonomy code … Supplementary Volume only"* — `BAR` is an active identity code (owner Q).
- :260, :319 *"The 7-tier hierarchy"* / *"Evidence hierarchy is separate (7 tiers)"* — tier-system has T1–T6 with
  Co-1/Co-2 as evidence types (`schemas/enums.py:25–34`); "7" matches neither.
- :351–400 §8 open questions by Stage-A phase; :467–486 §12 *"A7 session … A3 amendment likely follows"* — phase plan
  obsolete; none of the listed A3 amendments landed (below).

**(5) Hand-typed volatile facts.** :180 *"20 axes in 6 clusters"*, :238 *"11 population codes"*, *"all 6 A3 entity
types"*. Draft counts; :238 is stated as present fact and is false (23 identity codes; no A3 entity types in code).

**(6) Contradictions.** Internal: :93 *"Neither is primary. Neither is fallback"* vs :99 *"The natural workflow …
population entry followed by axis refinement"*. With tier-system/CLAUDE.md §6 (markers, tier count). With R-LENS
(:101 reverse mapping keyed on population codes). With resolutions Q7 (18 vs 20 axes). With the live
`identity_icf_map` CHECK (four levels :82–87 vs three).

**(7) Duplication.** §4.5 role table → also `pre-decision…md:21–28` (4 roles), resolutions Q25/Q26; §4.2 mapping
table → resolutions Q12, functional-taxonomy §3.2; §6.3 metadata extensions → resolutions Q5 and the resolutions
"Summary of entity model changes" (:809–849) and integration A3-AM table (:276–290) — the same field list three
times; §7.5–§7.6 restate ledger rules (variable conflation, "adjustable is not universal conflict resolution");
§10 → resolutions Q32/Q36/Q37; §7.3 → v3 review :30–35, evidence-architecture.md:216.

**(8) Proposed disposition: ARCHIVE, after lifting §4.5.** Lift the role layer (§4.5 :117–131: five roles, register
column, "carer as distinct role", "role does not change the underlying data") into the operative home that already
cites it — `governance/audience-priority.md` or `evidence-architecture.md` §5 — and repoint evidence-architecture.md:5,
:29, :163, :165 and held-tensions T2/T5/T6. Then archive. Doing so also discharges OD-108's owed pointer (the stale
○-for-consensus text leaves the live tree). **Owner sign-off required** for the role layer move (audience/doctrine).

---

## 6. `governance/armature_v4_resolutions.md`

**(1) What / type.** Opus 4.6 resolutions (2026-04-28) of armature_v4's 37 open questions, with concrete
schemas, vocabularies, CRPD spatial-scope list, WCAG commitments, export/URL design. TYPE: **resolution
document (agent-authored, never owner-ratified)** — `project-standards.md:5769`: *"`governance/
armature_v4_resolutions.md` Q29 (an Opus 4.6 resolution, not an owner ruling)"*.

**(2) Readers.** `DR-2026-07-12-website-architecture-lock.md:6,15,29`; `DR-2026-07-13-value-genealogy-and-derivation-
handshake.md:33` (Q12 → `population_icf_links`, now `identity_icf_map`); `DR-2026-07-20-intra-category-cross-test.md:91`
(compound-interaction surfacing → Person Mode); `DR-2026-08-12-specification-rename-and-replay-order.md:12,21`
(*"Specification layer named in `armature_v4_resolutions.md`"* — the name `specifications` was taken from here);
`project-standards.md:5769` (Q29 as warrant that culture/climate are conditions, not keys); `armature_v4_integration.md`;
attestation `sessions_session_2026-08-15-ratified-unimplemented-sweep.json:55`; migration 057 (text). No code reads it.

**(3) Stated vs actual status.** Stated :5 *"Authoritative resolution for architectural and best-practice synthesis
questions"*. Contradicted by: integration :310 Risk 4 (*"pre-decision work that could be overturned at A7"*);
website-lock DR (deferred to v2); the ledger :5769 (*"not an owner ruling"*). Actual: **non-binding agent
resolutions**, a few of which were adopted in altered form:
- Adopted/transformed: Q12 mapping confidence → `identity_icf_map` (three levels, not four); Q19 age modifier →
  `life_stage_modifiers` (`SEN`, `CHD`; two values, not three); Q29 culture as condition-not-key, cited at ledger
  :5769; Q27 variable-conflation check — the three-step check echoes ledger rules [adoption into a DR UNVERIFIED];
  the noun "Specification" (DR-2026-08-12).
- Overtaken: Q2/Q10/Q11 PopulationCategory (never built); Q3 *"Population codes remain on Specifications as a
  parallel attribute"* (:69) — R-LENS retired `population_code`; Q7/Q8/Q9/Q16 axis set — R-AXIS; Q1 *"Design tier: 0 /
  1 / 2"* (:22) — R-VOCAB-MODE; Q36 two-marker dual encoding (:769–777) — R-MARK; Q15 BAR "Supplementary Volume
  only" (:363) — BAR active in `base_taxonomy_identity`; Q17 IntD as `population_code` (:398) — R-POP; Q20
  *"ISO 3166-1 country code"* (:454) vs project convention `UK` not `GB` (`project-standards.md:5771`,
  jurisdiction-philosophy §3.3).
- Never actioned (no schema/code trace): `axes_applicable`, `jurisdiction_scope`, `synthesis_method_indicator`,
  `physical_variable`, `tier2_handoff`, `adjustability_metadata` (`git grep -l` for each → armature files and one DR
  only). Website-build Q32–Q37 are dormant pending a website phase.
- **Sole-home candidates**: Q21 CRPD-mapped spatial-scope minimum list (:477–492) and Q31 adoption of ISO 24495-1
  plain-language standard (:676) [UNVERIFIED that no other governance file holds either; `git grep 'ISO 24495'` not
  run across all of governance — flag for the auditor]. These are agent proposals, not decisions; if the owner wants
  them they need a ruling, not preservation as-is.

**(4) Outdated passages.** As listed in (3); plus :20 *"category (A–K)"* (R-ITEM); :23 *"marker (●/○)"*; :238–243
*"existing data model references to population codes (on Specification, BPCMetadata, Connection, Slug, Gap) are
retained"* (R-LENS; BPCMetadata gone); :504–508 BPC-entry-level methodology (BPC not a stage under R-SPINE); :866
priorities *"MOB-bathroom, MOB-bedroom, VIS-wayfinding, DEAF-communication-systems"* (retired code `VIS`; slug-by-
population framing superseded, ledger :7617 item 1).

**(5) Hand-typed facts and internal arithmetic defects.**
- :144, :154 *"18 axes in 6 clusters"*, yet :160 *"**Sensory (4):** visual acuity …, visual field, auditory acuity,
  auditory processing, sensory regulation"* lists five; :166 retains raw reasoning in an "authoritative" text:
  *"That's 17 by my count. Let me recount: 4 + 3 + 5 + 2 + 4 = 18. No — sensory is … = 5. Total = … 18. Correct."*
- :201 *"4 of 18+4 = 22 axes would be cognitive"* — incoherent arithmetic.
- :855 *"Fully resolved (30):"* followed by 35 question numbers; :857 *"Resolved with caveat (5)"* lists Q7, Q12, Q25,
  Q26, Q29 — Q25/Q26/Q29 appear in both lists. 37 questions; the tallies do not reconcile.
- :291 Q12 table row *"DEAF (profound, signing) | High for physical specifications; …"* has two cells in a three-
  column table (malformed).
- :90 initial weights *"3×"*, *"≥0.5"* — design constants for an algorithm never built.

**(6) Contradictions.** Q26 :570 *"Not supported-decision-making frame"* vs its own body :585 *"how to support [person]
in making this decision"* (which is supported decision-making) and vs v3 review :23/:58 (CRPD Art 12 / General
Comment 1). Q7 18 axes vs armature_v4 20 vs functional-taxonomy 17. Q12/Q17 "minimal" level vs live CHECK (no
minimal). Status line vs integration Risk 4 vs ledger :5769.

**(7) Duplication.** Q5 field list = armature_v4 §6.3 = resolutions "Summary of entity model changes" :809–849 =
integration A3-AM-01…13 (:276–290). Q32 = v3 review WCAG list + armature_v4 §10. Q9 = functional-taxonomy :164/:287.
Q12 = armature_v4 §4.2 = functional-taxonomy §3.2.

**(8) Proposed disposition: ARCHIVE to `_archived/governance/`.** Cited live only by the ledger (append-only,
exempt) and DRs (frozen). The ledger :5769 citation of Q29 can resolve to the archived path. If the owner wants Q21
(CRPD spatial scope) or Q31 (ISO 24495-1) to bind, they need a ruling — flag as an owner question; do not keep the
file to preserve unratified proposals. Owner sign-off: not required for archiving an agent proposal; required for any
proposal promoted to doctrine.

---

## 7. `governance/armature_v4_integration.md`

**(1) What / type.** Opus 4.6 workplan judgment (2026-04-28): doctrinal conflict check, A3 amendment sequence,
Stage A/B/C session-budget revisions, integration and commit plan, risks. TYPE: **workplan/planning record**
(not doctrine; belongs with workplan history).

**(2) Readers.** `DR-2026-07-12-evidence-architecture-unification-impact-appendix.md:25`,
`DR-2026-07-21-entity-code-namespace-rename.md:45` (11 ENT refs renamed). Nothing else; no code.

**(3) Stated vs actual status.** No status line. Actual: entirely historical. None of its plan executed as written:
`workplan/a3-amendment-register.md` (:274, *"Create …"*) does not exist (`ls` → absent); A3-AM-01…13 fields appear in
no schema (`git grep` for `axes_applicable`, `jurisdiction_scope`, `synthesis_method_indicator`, `physical_variable`
→ armature files only); the Stage A/B/C phase model is not the operative plan (CLAUDE.md §9).

**(4) Outdated passages.**
- :5 references *"workplan-orchestrator_SKILL.md"* — deleted (`project-standards.md:4951`).
- :16 *"● maps to `stated`. ○ maps to `provisional` or `pending`"* — R-MARK (four markers; ⚠ replaces the circle).
- :18, :125, :258 *"Universal Mode/1/2"* — R-VOCAB-MODE.
- :24 *"no doctrinal conflicts … No locked decisions require revision"* — later overtaken by R-AXIS/R-POP/R-LENS.
- :30, :36–47 A3 "6 entity types … 1098 records", `populations: list[str]`, `jurisdictions_supporting` — schemas gone.
- :60 *"extend PopulationCode enum if needed"* — enum retired.
- :70–206 critical path and session budgets — superseded plan.
- :214 *"Commit `armature_v4.md` … replacing the existing `governance/pre-decision-multimodal-access-armature.md`"*
  vs :323 *"Retain v1 as audit trail. v4 does not overwrite"* — internal contradiction (the latter happened).

**(5) Hand-typed volatile facts.** :30 *"1098 records"*; :154–206 session estimates *"18–28"*, *"25–38"*, *"33–50"*,
*"220–336 session project"*; :308 *"37 resolutions"*. All stale planning numbers with no stamp beyond the date.

**(6) Contradictions.** :214 vs :323. :16 vs R-MARK. :24 "no conflicts" vs every later ruling above.

**(7) Duplication.** A3-AM table :276–290 triplicates armature_v4 §6.3 and resolutions Q5 / summary. A7/A12 scope
lists :233–268 restate the resolutions' question list.

**(8) Proposed disposition: ARCHIVE to `_archived/workplan/` (or delete; git keeps it).** It is planning content, not
governance; no live reader; sole home of nothing live. No owner sign-off needed.

---

## 8. `governance/pre-decision-multimodal-access-armature.md`

**(1) What / type.** v1 of the armature (2026-04-26): three dimensions (role, person profile with diagnosis/
impairment-axis entry, scope), 12 draft impairment axes, diagnosis-to-profile examples. TYPE: **superseded
pre-decision draft** (superseded by v4 per armature_v4.md:5).

**(2) Readers.** `armature_v4.md:5`; `armature_v4_integration.md:214,323`; `governance/migration-survival.md:126`
(*"SURVIVES_AS_IS … Pre-decision artifact; audit-trail value"*). No code.

**(3) Stated vs actual status.** Stated :3 *"PRE-DECISION (captures design intent for A7+ formalization)"*. Actual:
superseded twice (by v4, then by R-AXIS/R-POP). Nothing in it is adopted that v4 does not also carry.

**(4) Outdated passages.** :13 *"Amputees/limb difference are not represented at all"* — `LMB` (limb difference) is an
identity code now. :25–26 *"Universal Mode/1 values"*, *"Tier 2 resolution guidance"* (R-VOCAB-MODE). :28 *"Person
with lived experience"* role (v4 split into disabled person / carer). :42–59 impairment axes (R-AXIS). :85 *"Item
category | A (circulation) through K (technology)"* (R-ITEM). :102 *"Term: "Multimodal access""* — superseded by v4
and resolutions Q6 ("Person profile"). :120 *"VIS/BLIND vs VIS/LOW, MOB/PWC …"* sub-codes (R-POP).

**(5) Hand-typed volatile facts.** Implicit 12-row axis table; no live counts.

**(6) Contradictions.** Its "Mode A — Diagnosis entry" (:36) makes diagnosis an entry point; later doctrine is
diagnosis-optional (functional-taxonomy §3.3) and medical lens deleted (R-MED). Historical only.

**(7) Duplication.** Role table → armature_v4 §4.5; axis table → armature_v4 §5; diagnosis examples → armature_v4 §4.7,
resolutions Q12.

**(8) Proposed disposition: ARCHIVE to `_archived/governance/` (or delete).** No live reader; sole home of nothing.
Repoint `migration-survival.md:126` (another group's file). No owner sign-off needed.

---

## Cross-file conflicts seen from this group

1. **Axis count, four values for one retired thing**: pre-decision 12 rows (:46–59); armature_v4 *"20 axes in 6
   clusters"* (:180); resolutions *"18 axes"* (:144) with a 5-item "Sensory (4)" cluster (:160); functional-taxonomy
   *"17"* (:146); DR-2026-07-12-website-architecture-lock:15 *"18-functional-axis"*; DB had 17 when dropped (109
   header). All moot under R-AXIS, but three governance files still present them as current.
2. **Mapping-confidence vocabulary**: armature_v4 §4.2 and functional-taxonomy §3.2 four levels (… minimal);
   resolutions Q12 uses *"Moderate-High"* (:300) as well; live CHECK three levels (`high_predictive`,
   `moderate_contextual`, `low_indicative`). Per rule 8 the CHECK is the vocabulary; the documents are a second,
   divergent home.
3. **Evidence markers**: armature_v4:35, resolutions Q36, integration :16, v3 review :127/:137 all have two markers
   (●/○, ○ = consensus/inferred) vs R-MARK four markers. OD-108 (`project-standards.md:8975–8983`) already flagged
   armature_v4 and it remains unrepaired.
4. **Status of functional-taxonomy.md**: RATIFIED/OPERATIVE (its :3) vs PROPOSED (`held-tensions.md:382`) vs stale
   (RULINGS R35) vs superseded as to codes (DR-2026-07-23:6–8).
5. **Status of population-taxonomy.md**: SUPERSEDED (:2) vs CANONICAL (:171; `held-tensions.md:20,380`).
6. **Status of armature_v4_resolutions.md**: "Authoritative" (:5) vs "could be overturned" (integration :310) vs
   "not an owner ruling" (ledger :5769).
7. **Carer framing**: v3 review :23/:58 (supported decision-making per CRPD Art 12) vs resolutions Q26 :570 ("Not
   supported-decision-making frame") vs Q26's own body :585.
8. **BAR**: "Supplementary only; BAR in Volumes I–II is an error" (population-taxonomy :51–60; armature_v4 :244;
   resolutions Q15 :363; functional-taxonomy :308–310) vs `BAR` an active flat identity code under DR-2026-07-23.
9. **IntD**: proxied/no code (population-taxonomy :47, armature_v4 :220, resolutions Q17 as `population_code`) vs `ID`
   first-class (DR-2026-07-23; population-taxonomy banner :20).
10. **Design-mode vocabulary**: "Tier 1/Tier 2" as design modes persists in armature_v4 :41/:168/:313–317,
    population-taxonomy :142–144, pre-decision :25–26, resolutions :22/:557, integration :18 — vs R-VOCAB-MODE.
11. **CLAUDE.md §9 row "Entity model, ICF frame"** points at conceptual-model.md (dead entity model) and
    functional-taxonomy.md (dropped axes). The live ICF/access-need frame has **no governance document in this
    group**; it lives in the schema (`base_icf`, `access_needs`, `access_need_icf`, `identity_need_icf`,
    `identity_icf_map`) and in ledger entries. CLAUDE.md is the owner's file; flag only.
12. **Line-number anchors into these files** (fragile, rule 7a in spirit): `pipeline-contract.yaml:287`
    (`conceptual-model.md:91`), `project-standards.md:1325` (`conceptual-model.md:92`, now blank),
    `population-taxonomy.md:5` (ledger `L11…L118`, three drifted), `workplan/pipeline-state-graph/atoms/
    atoms-ent.jsonl` (functional-taxonomy :163, :252, :339, :422). Any rebuild that edits or moves these files breaks
    them; the auditor should replace anchors with heading or ruling references.
13. **Dangling section pointer**: `held-tensions.md:204` cites population-taxonomy §4; the file has no §4.
14. **Dead file pointers**: functional-taxonomy :9 `working/taxonomy/staged_schema_functional_axes.sql` (absent);
    integration :5 `workplan-orchestrator_SKILL.md` (deleted); integration :274 `workplan/a3-amendment-register.md`
    (never created); armature_v3_review reviews `armature_v3.md` (absent).
15. **Rule-4 callers an archive must sweep** (derived by the greps in §§1–8): CLAUDE.md:543;
    `pipeline-contract.yaml:136,287`; `research-contract.yaml:120` (hook-synced, blocking `research_contract_sync`);
    `retired-vocabulary.yaml:611,616,632` (read by `retired_vocabulary_audit.py`, dead-exemption report);
    `evidence-architecture.md:5,29,163,165,196,197,216`; `held-tensions.md` (≈25 hits); `architecture/schema-spec.md:860`;
    `governance/migration-survival.md:125–126`.
16. **CLAUDE.md exemption in RV-010/RV-011** notes say *"CLAUDE.md §10 quotes both umbrellas"* /
    *"Named in CLAUDE.md §6"*; `grep -n -E 'physically disabled|energy-limiting' CLAUDE.md` returns nothing today.
    The exemption is dead weight (reported here because it rides with functional-taxonomy's exemption; the
    register itself belongs to whichever reader holds `retired-vocabulary.yaml`).

## Questions only the owner can answer

1. **functional-taxonomy.md merge (RULINGS R35 reserves it to you).** Which of its surviving passages do you want
   kept as doctrine, and where: §0.5 irreducibility principle; §9.1 your 2026-07-21 directive that lived experience
   is a standing openness, not a completeness gate (its only home); §3.3 diagnosis-optional membership and the ICD-11
   negative commitment; §5.6 non-DOI intake path; the population-specific design demands (squat/sitting WC, floor-level
   living, post-exertional malaise as harm, MCAS contested legitimacy)? The rest is retired by your axes ruling.
2. **population-taxonomy.md rewrite (owed since DR-2026-07-23:84).** Do you want a short live rules file (ALL as a
   scope qualifier, DEAFBLIND ≠ BLIND + DEAF, `+`/`/` notation, change process) with the code list derived from
   `base_taxonomy_identity`, or none at all (the table and the ledger suffice)?
3. **BAR**: is the "Supplementary Volume only / an error in Volumes I–II" rule still yours, given BAR is now a flat
   active identity code? Same question for LPA and TALL.
4. **Role layer**: armature_v4 §4.5 (five roles, carer distinct, "role does not change the underlying data") is cited
   as doctrinal basis by evidence-architecture and held-tensions but sits in a self-declared non-decision draft. Ratify
   it into audience-priority/evidence-architecture, or drop it?
5. **Carer framing**: supported decision-making (CRPD Art 12, v3 review) or the resolutions' "not supported-decision-
   making frame"? The two are opposite and neither is ruled.
6. **Mapping confidence**: the live CHECK has three levels; the drafts have four (incl. "minimal" for intellectual
   disability). Is the fourth level wanted?
7. **Unratified agent proposals**: do you want either of resolutions Q21 (CRPD-mapped spatial-scope list) or Q31
   (ISO 24495-1 plain-language standard) to bind? If not, the whole armature family can be archived.
8. **CLAUDE.md §9 "Entity model, ICF frame" row**: both targets are dead as described; which document (if any)
   should that row name for the three-lens model?
