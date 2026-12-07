# Glossary

Status: DRAFT, not ratified.

**What it rests on.** The thirteen owner entries of 2026-12-07 at the end of `references/project-standards.md`, in order, the later refining the earlier: "Owner statement 2026-12-07 — how the owner uses page, item, category, specifications, lens, approach and parameter" (first); "(second) — each category carries a letter and each item a number within it, so that a ramp can be C-04"; "Owner statements 2026-12-07 (third) — the item-code scheme takes no letters from the prior version"; "(fourth) — the worked example is the standing usage"; "(fifth) — the example supersedes all"; "(sixth) — parameter is quantitative; provision is qualitative or spatial; an item page says how to execute the item"; "(seventh) — a session is a Claude chat session"; "(eighth) — a cell is the intersection of a column and a row in a table"; "(ninth) — a tier is a level in a hierarchy, typically the evidence tier"; "(tenth) — the parameter-by-lens unit is called by its relationship"; "(eleventh) — name a relationship by a hyphenated term, not a new word"; "(twelfth) — an item's number is its position in its category, and is not permanent until the website is live"; "(thirteenth) — reader-lens and disability-lens". Below, "the first entry" to "the thirteenth entry" name them. Every [OPEN] and [ASSUMPTION] in them stays open and unratified.

**Where it and an older file disagree on a word the owner has ruled, the glossary wins** (fifth entry: "it supersedes all"; the glossary is the backpointer, reading 2). An older file using a word in another sense is a stale carrier, listed under **Not**; it is not edited from here. For process and rules, read `CLAUDE.md`; this file holds words only.

**Authority order** (sweep brief): the owner entries of 2026-12-07; a later owner ruling over an earlier; the live schema (a `CHECK` list is a vocabulary); `CLAUDE.md`; everything else. A delegated resolution is cited as such, never as the owner's words.

**Sweep.** 2026-12-07, session `session_2026-12-07-glossary-conflicting-terms-sweep`. Evidence: the nine slice reports and the four merge files `merge-F1.md` to `merge-F4.md` in `scratchpad/session_2026-12-07-glossary-conflicting-terms-sweep/sweep/` (Part 1 of each is the register, with every sense, slice and `file:line`); what assembly changed: `ASSEMBLY-NOTES.md` in the same folder.

**The cut.** An entry is written for every token with two or more live senses of medium or high risk, every token the owner named, every id space, and a one-line pointer for each retired token. Low-risk tokens (one live sense, or ordinary English) stay in the merge files' registers only.

**Conventions.** `PS:N` is `references/project-standards.md` line N. A `[UNVERIFIED]` mark means the citation was carried from a slice report and not re-read in assembly. Enum values are not listed: read a column's vocabulary with `python3 -c "import sqlite3,sys;sys.path.insert(0,'scripts');import dbcore;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);print(sorted(dbcore.check_values(c,'<table>','<column>')))"`.

**Counts** (re-run; no figure is typed here):
- entries per section: `awk '/^## /{s=$0} /^### /{n[s]++} END{for(k in n) print n[k]"\t"k}' governance/glossary.md`
- entries in all: `grep -c '^### ' governance/glossary.md`
- entries whose status is OWNER DECISION NEEDED: `grep -c '^- \*\*Status:\*\* OWNER DECISION NEEDED' governance/glossary.md`
- items in section 7: `sed -n '/^## 7\./,$p' governance/glossary.md | grep -cE '^[0-9]+\. \*\*'`
- the schema version the citations were read against: `python3 -c "import sqlite3;print(sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True).execute('pragma user_version').fetchone()[0])"`

---

## 1. The owner's example words

### page
- **Means:** A page of the website about one item ("the website has a page on ramps"). An item page says how to execute its item and is the specification for that item, rendered from the database.
- **Authority:** First entry; sixth entry, reading 1; "Owner rulings 2026-10-30 — best practice, the specification page and rendering" (PS:4855).
- **Not:** a page of a source — `term_aliases.source_page`, a locator — say "source page"; the spec page's thirteen sections or facets — `architecture/navigation-modes.md`, `architecture/page-templates.md` — say "page section"; a draft test page — PS:9483 — say "draft page".
- **Status:** RULED

### item
- **Means:** The thing a page is about, whose page says how to execute it, by a quantitative method, a spatial strategy or otherwise; a ramp is one. An item sits under a category and carries a code (see **code**); it is never a container that findings are filed into.
- **Authority:** First, fourth, fifth, sixth and twelfth entries; `CLAUDE.md` §6 (`items` is a render aggregate derived from specifications; no `items` table exists). That an item is the conceptual model's Item and OR-14's element is the first entry's reading 1 [ASSUMPTION].
- **Not:** the prior-version Part-4 item and its layer — `CLAUDE.md` §7, `_archived/references/part04-item-index.md` — retired; `<stage>-item` (evidence item, judgment item) — D-0168, D-0169 — say "source" and "extraction"; a unit of work or report column — `.claude/skills/prose-style-checker/SKILL.md:6`, `.claude/skills/evidence-auditor/SKILL.md:115` — say "parameter" or "page"; a physical product — `architecture/schema-spec.md:651` — historical; a list entry (approval item, gap item) — ordinary English, keep it out of data-model prose.
- **Status:** RULED (whether every item is an **element** term: OWNER DECISION NEEDED, section 7)

### category
- **Means:** In the owner's sense, the group an item sits under (circulation), the topic area of a parameter. In the code scheme a category carries a one-letter label; which letter, and who assigns it, is open. No table or column holds it.
- **Authority:** First, second, third, fourth, fifth and twelfth entries; "Owner answers 2026-11-17 — … OD-69 (what "category" means)"; "Owner statements 2026-11-28 (third) — domains connect to groups automatically …". That the category is `terms.domain` is the first entry's reading 2 [ASSUMPTION].
- **Not:** a prior-version item-code letter — `architecture/schema-reconciliation.md:50`, `decisions/DR-2026-07-20-intra-category-cross-test.md:40` — retired, no old letter carries over (third entry); a named cluster of parameters — `.claude/skills/connection-discovery/SKILL.md:49` — say "cluster"; the four columns named `category` (`base_taxonomy_identity`, `decisions`, `gaps`, each with its own CHECK; `rooms`, with none) — schema, DERIVED — say `<table>.category`, never bare; the "category of judgment item" — superseded; `terms.domain` — see **domain**.
- **Status:** RULED (the columns: DERIVED)

### specifications (the umbrella)
- **Means:** The owner's umbrella over categories and items: "the items and categories are under the umbrella of specifications".
- **Authority:** First, fourth and fifth entries; tenth entry, reading 2. That it names a section or body of the book is the first entry's reading 3 [ASSUMPTION].
- **Not:** the sixth stage and the table `specifications` — see **specification and determination** — say "the specification stage" or "`specifications`"; the ICF "classification umbrellas" and umbrella identities — see **umbrella**.
- **Status:** RULED

### reader-lens
- **Means:** Who is reading: a way of navigating a page by reader role (person with disability, advocate, architect and the rest of the roles ruled 2026-12-04). Stored in no column.
- **Authority:** Thirteenth entry, reading 1; first entry, reading 4; "Owner statements 2026-12-02 and 2026-12-04 — the ramp render pilot …" (advocate is a reader role).
- **Not:** bare "lens" — see **lens**; "audience lens" — PS:4841, `architecture/navigation-modes.md`, `architecture/page-templates.md` — say "reader-lens" (see **audience**); a `role` column — see **role**; a disability-lens — never.
- **Status:** RULED (membership beyond the roles of 2026-12-04 is open)

### disability-lens
- **Means:** One of identity, access need and ICF code. In the schema, the three columns `identity_code`, `icf_code` and `needs_code`, carried by every table that attaches a determination or extraction to a group of disabled people, with at least one stated (on `specifications`: `CHECK (COALESCE(identity_code, icf_code, needs_code) IS NOT NULL)`). The columns and the `*_lens_*` tables keep their names.
- **Authority:** Thirteenth entry, reading 2 and ACTION 3; owner ruling 2026-08-28 and D-0182 (`CLAUDE.md` §6); "Owner instruction 2026-11-16 — the medical taxonomy, the medical maps and the medical codes are deleted"; schema `specifications`, `extraction_lens_links`.
- **Not:** "approach" — first entry — replaced by "disability-lens" (thirteenth entry); "lens column(s)" in prose — `CLAUDE.md:386`, `scripts/dbcore.py:1456` — say "disability-lens column"; four lens columns with `medical_code` — `governance/retired-vocabulary.yaml:174-175`, `architecture/conformance-schema-findings.md:116`, `architecture/meta-scripts-spec.md:39`, `scripts/db.py:12006` — superseded (migration 138); the exactly-one CHECK across the columns and a stored crossing map — D-0182, D-0184 — superseded; "disability lens (population, ICF, access need)" — `.claude/skills/run-pipeline/SKILL.md:430`, `skills/voice-style_SKILL.md:201` — say "identity", not "population"; "all three modes" — PS:1236 — superseded; "model of disability" — OR-1 of 2026-10-29 — say "disability-lens"; `adversarial_findings.lens` — a different column, see **lens**.
- **Status:** RULED (the columns: DERIVED)

### parameter
- **Means:** A quantitative design variable: one measured quantity with a kind (a ramp's slope). It is what a determination is keyed on, held in `base_parameters`, whose row points at its name in `terms`.
- **Authority:** Sixth entry, readings 2 and ACTION 1 (withdrawing the first entry's reading 6); OD-24 ("Delegated resolution 2026-11-12 — OD-24 how coarse a parameter is, and its quantity kinds"); PS:1317 (owner 2026-08-26); schema `base_parameters`.
- **Not:** a practice, placement or spatial strategy — first entry, reading 6 — superseded, say "provision"; a free-text or slug column, or a sub-part of an item — `architecture/schema-reconciliation.md:51`, `architecture/navigation-modes.md:64` — historical; a spelling variant ("grab bar" twice) — say "form"; the owner's "terms/parameters" — say which: a `terms` row or a `base_parameters` row.
- **Status:** RULED

### provision
- **Means:** The qualitative or spatial counterpart of a parameter: how to place, locate or install something, or whether it is present (a hearing loop). Never a parameter, and never declined for lacking a quantity; where its content lives is open.
- **Authority:** Sixth entry, readings 3 to 5 and ACTION 1; "Owner answer 2026-11-14 — OD-56: how a provision whose question is whether it is present is included"; schema `term_relations.kind` (`element has provision`).
- **Not:** a clause of an instrument — OD-31 usage — say "clause"; "tiers of provision" — `.claude/skills/prose-style-checker/SKILL.md:52` — say "levels"; "practice" as a category noun — retired (sixth entry, ACTION 3), see **practice**.
- **Status:** RULED

### code
- **Means:** In the owner's sense, an item's label: its category's letter, a hyphen and the item's number (C-04 in the example). The number is the item's position in its category and moves when the category changes; until the website is live a code is a position, not an address, and is not stored, keyed on or cited in a durable record. Every other "code" is qualified.
- **Authority:** Second, third, fourth and twelfth entries; for the column and tier senses, the schema.
- **Not:** a prior-version code (E-08, A-03) — `CLAUDE.md` §7, `architecture/page-templates.md:32` — prior-version content, never a new code; the key column `code` of `access_duration`, `access_stakes`, `life_stage_modifiers`, and each `*_code` key — schema, DERIVED — say the column; "the lens codes" — `.claude/skills/run-pipeline/SKILL.md:382` — say "the disability-lens columns"; a statutory code, `evidence_type = 'code'`, which `derive_tier` computes to T6 (`schemas/tier_derivation.py:65`) — say "statutory code (T6)"; "code stratum" — membership unruled, see **minimum**; a jurisdiction or language code — section 4; another `[A-Z]-NN`, `C-n` or `R-n` id — section 5; software ("code is not" doctrine, `CLAUDE.md` §8) — ordinary English.
- **Status:** RULED (the scheme; what orders the items, who assigns a letter and what counts as live are open, section 7); DERIVED (column and tier senses)

### session
- **Means:** One Claude chat session. Its identifier is the stem `session_YYYY-MM-DD-<slug>`: bare in the database, with `.md` in pointers and `emit_data_migration --session`; the running one is named by `scratchpad/CURRENT` (see **current_session**).
- **Authority:** Seventh entry; `CLAUDE.md` §7. That the stems, folders and `created_by_session` columns already name such sessions is the seventh entry's reading 2 [ASSUMPTION].
- **Not:** a numbered `session_NNN.md` — `.claude/skills/session-consolidator/SKILL.md:148` — stale, use the stem; "every 25 working sessions" — `.claude/skills/doctrine-recheck/SKILL.md:47`, `schemas/enums.py:408` — stale, the counter was retired 2026-08-19; a workplan sitting ("B1 Session 8/9") — `governance/repo-strategy-revision-co.md:28`, `architecture/schema-spec.md:987` — say "workplan step"; a recheck record — `schemas/doctrine_recheck.py:112` — say "recheck"; a session filename in `created_by_session` — `architecture/sqlite-data-layer.md:109` — historical, the DB holds the bare stem; a branch slug — say "branch"; the rows a session ships — say "batch"; a pull request or a scheduled run — say which.
- **Status:** RULED

### cell
- **Means:** A table cell: the intersection of one column and one row.
- **Authority:** Eighth entry; `CLAUDE.md` rule 5 (owner 2026-08-24) and §4 (owner 2026-11-06).
- **Not:** the unit a determination is keyed on, and "cell states" — `CLAUDE.md:371`, `governance/mission-and-epistemics.md:111`, `governance/evidence-architecture.md:116`, `.claude/skills/run-pipeline/SKILL.md:382`, `scripts/db.py:335` — stale, say "parameter-by-disability-lens"; `assess_cell` — `scripts/assess/assess_cell.py` — the engine's file name, not renamed; parameter × population, item × population, parameter × population × outcome — `schemas/enums.py:135`, `architecture/schema-spec.md:136`, `.claude/skills/supersession-audit/SKILL.md:163` — retired; slug × jurisdiction × language coverage — `decisions/DR-2026-07-24-lang-jur-map-roles.md:67`, `.claude/skills/multilingual-research/SKILL.md:60`, `governance/functional-taxonomy.md:400` — stale, no ruled name; a base matrix position — PS:5191 — stale, no ruled name; a source × parameter reading — `scripts/migrations/142_deferred_acts_standing_by_cell.sql:19` — stale, no ruled name; identity × need × ICF — `scripts/migrations/165_identity_need_icf.sql:12` — stale, say "identity-need-ICF triple"; a page content unit — `governance/audience-priority.md:108` — say "content block".
- **Status:** RULED (names for the other crossings: OWNER DECISION NEEDED, section 7)

### tier
- **Means:** A level in a hierarchy; unqualified, a level of the evidence ladder (T1 to T6, with Co-1 and Co-2 beside it). A source's tier is computed from its judged `evidence_type` and `scope`, never set by hand. The ladder is held in `governance/tier-system.md` §1; read it there.
- **Authority:** Ninth entry; OD-70 ("Owner answers 2026-11-17 — … OD-70 (who assigns the evidence tier)"); `schemas/tier_derivation.py` `derive_tier`.
- **Not:** design-mode "Tier 0/1/2" — D-0003 (ACTIVE), `governance/legal-regulatory.md:53`, `governance/population-taxonomy.md:143`, `governance/evidence-methodology.md:406`, `skills/voice-style_SKILL.md:228` — Item V (`decisions/DR-2026-07-12-evidence-architecture-unification.md`) made the Mode names canonical and reserved "Tier N" for the evidence ladder; whether D-0003 and the skills keep the word is the ninth entry's [OPEN]; meanwhile qualify it, "design-mode tier"; the old ladder (T2 = NGO/DPO guidance, T3 = systematic reviews) — `governance/time-model.md:118-120`, `governance/research-contract.yaml:69-71`, `schemas/temporal.py:410` — retired; "orthogonal to evidence_type" — bibliography-compiler skill — retired by OD-70; model class — `governance/decision-protocol.md:144` — say "model class"; Co-1 attribution obligation — `governance/co1-operational.md:210` — say "attribution obligation level"; jurisdiction cohorts and priorities (Tier A/B, "tiers 1 and 2 countries") — say "cohort" or "priority"; economics E-1 to E-7, ICF spatial bands, armature validation tiers, parser and weighting tiers — say the ranking's own noun; `case_studies.evidence_quality_tier` — a separate ladder, name it in full; "tier N or above" — `scripts/db.py:1697` — numerically higher is weaker, say "tier 4 to 6".
- **Status:** RULED

---

## 2. Pipeline and data-model words

### adjudicate
- **Means:** To determine, from the evidence, which figure is best supported and how strongly; done at judgment.
- **Authority:** `CLAUDE.md` §6; "Owner statement 2026-11-28 (fifth) — judgment adjudicates what evidence cannot determine, and thereby admissibility".
- **Not:** "never adjudicate a correct" path — DR-2026-07-21 product posture — that declines authority, not adjudication; resolving an escalated item — D-0188 — say "resolve".
- **Status:** RULED

### admission
- **Means:** A source admitted to evidence (`search_admissions`, `v_source_admission`, research-contract R17). Which stage decides admission is open (see **evidence**).
- **Authority:** Schema; `governance/research-contract.yaml` R17.
- **Not:** admitting a code to a base registry — `scripts/db.py:2599`, `:9979`, `base_jurisdictions.admission_ref` — say "base admission"; an owner ruling, not a search, backs it.
- **Status:** DERIVED

### alias
- **Means:** A written form of a term, held in `term_aliases.alias`; its provenance columns say whether it is attested vocabulary or a flagged search aid.
- **Authority:** Schema `term_aliases`; "Owner statements 2026-11-06 (seventh) — the base grounds itself; base vocabulary is not verified and stored in evidence".
- **Not:** a relation between concepts — PS:612 — a shared alias is a collision, never a link.
- **Status:** DERIVED

### approach
- **Means:** Not a current name. The first entry's "approaches for processing the information" are the **disability-lens** (thirteenth entry, reading 2).
- **Authority:** Thirteenth entry, reading 2.
- **Not:** a frame for processing (access needs, identity, ICF) — first entry, PS:8412 — say "disability-lens"; a design method shown like a value — PS:6839 ([ASSUMPTION] there) — superseded, say "provision" or "method"; "parameter-by-approach" — never written.
- **Status:** RULED

### attestation
- **Means:** The JSON record `attestations/<slug>.json` that touching a synthesis path requires.
- **Authority:** `CLAUDE.md` rule 2; `schemas/attestation.schema.json`.
- **Not:** `term_aliases.attestation` — where an alias's form came from (CHECK) — say "form provenance"; `co1-attestation` — an `evidence_sources.verification_method` value; the derivation hash — `scripts/assess/assess_cell.py:1009`, migration 075 — say `derivation_sha`.
- **Status:** RULED

### audience
- **Means:** Who is reading: the **reader-lens**. Say "reader-lens".
- **Authority:** First entry, reading 4; thirteenth entry, reading 1.
- **Not:** four audiences without advocate — `governance/audience-priority.md:24` — stale membership; advocate as a use-pattern — `governance/evidence-architecture.md:165` — stale; five roles with carer — `governance/evidence-architecture.md:163`; five chairs — `governance/grounds.md:124`; homepage doors and audience lenses — `architecture/navigation-modes.md`, `architecture/page-templates.md` — superseded in part; `weighting_profile` audience emphasis — see **profile**.
- **Status:** RULED

### basis
- **Means:** A registry check's `basis:` field: a `<stage>/<criterion>` reference into `governance/pipeline-contract.yaml` (or a sentinel such as `hygiene` or `unattributed`).
- **Authority:** `CLAUDE.md` §1; `governance/check-registry.yaml`; `run_checks.py --selftest` C7.
- **Not:** `extraction_lens_links.basis` — the warrant for a disability-lens link (CHECK), DERIVED — say "link basis"; free text in a `basis:` field — `governance/check-registry.yaml:639` — stale; "Doctrinal basis:" in a document header — say "authority".
- **Status:** RULED (the column: DERIVED)

### batch
- **Means:** The research rows one session writes and ships in their own pull request. A batch is not the session that writes it.
- **Authority:** `CLAUDE.md` §1 and rule 10; seventh entry, reading 1.
- **Not:** a skill's sweep mode — citation-miner, gap-driven-mining and citation-verifier skills — say "BATCH mode"; a language-family search group — multilingual-research skill — say "language-family group"; a scan work unit — `governance/owner-browser.yaml` — say "scan unit"; a decision, pilot or retirement batch — DRs of 2026-05 to 2026-08 — say "decision set"; the session itself — say "session".
- **Status:** RULED

### battery
- **Means:** A group of checks in `governance/check-registry.yaml` `batteries:`, sharing their dependencies.
- **Authority:** `CLAUDE.md` §1.
- **Not:** "integrity-protocol Mode-3 mechanical battery" — `governance/pipeline-contract.yaml` criterion `definition-of-done` — membership undefined; say "Mode-3 checks" and name them.
- **Status:** RULED

### check
- **Means:** An entry in `governance/check-registry.yaml`, run only by `scripts/run_checks.py`.
- **Authority:** `CLAUDE.md` §8.
- **Not:** an SQL `CHECK` constraint — the schema — say "CHECK constraint"; a numbered sub-check of `scripts/tests/test_db_integrity.py` — say "test_db_integrity C07"; a selftest step — say "selftest C7"; a contract `check:` field — `governance/pipeline-contract.yaml` — say "criterion script"; a numbered audit check in a DR — say "<script> check 7"; the table `supersession_check` — say "supersession-check row"; a meta-script — `architecture/meta-scripts-spec.md` — say "meta-script".
- **Status:** RULED

### claim
- **Means:** No single sense governs. In data-model prose name the column: an extraction whose `figure_role` is `claim`; a `claim_type` value (two tables, see **claim_type**); the `claim_attacked` of an adversarial finding.
- **Authority:** Schema CHECKs on `source_value_extractions.figure_role` and `.claim_type`; `adversarial_findings.claim_attacked`.
- **Not:** Co-1 or T1 "claim types" (preference, mechanism) — `governance/evidence-architecture.md:41` — evidence doctrine; "qualitative claim" — sixth entry, ACTION 3 — undefined; "every claim row" in the render — `.claude/skills/run-pipeline/SKILL.md:432` — ambiguous, say which rows.
- **Status:** OWNER DECISION NEEDED

### cross-stage
- **Means:** Two live senses, told apart by form. A **cross-stage view** joins two stages on the shared reference ID: the pointer of rule 5 and the most protected object in the schema. **`cross-stage`** in `governance/stage-map.yaml` marks a table written and read by several stages with no single home; it is not a stage.
- **Authority:** `CLAUDE.md` §3 (the view); `governance/stage-map.yaml:28-29`, "Delegated resolution 2026-11-12 — OD-11 which stage owns the gap register" (the marker; delegated, not the owner's words).
- **Not:** `cross_stage:` — the contract block of criteria at every boundary, used as a registry basis prefix — `governance/pipeline-contract.yaml:340` — keep the underscore; the CO-0007 workplan thread — superseded. In prose say "cross-stage view" or "cross-stage table", never bare.
- **Status:** RULED

### crossing
- **Means:** Judgment's output linking harvested terms to the disability-lens columns.
- **Authority:** `CLAUDE.md` §6 (owner 2026-08-27).
- **Not:** a stored crossing map between disability-lenses — `scripts/assess/assess_cell.py:270`, D-0184 — measured and rejected.
- **Status:** RULED

### derived
- **Means:** Computed by the machine from what is stored, never curated.
- **Authority:** `CLAUDE.md` rule 8.
- **Not:** `figure_role` 'derived' — a figure a source computed from others (schema); `specifications.derivation_paths` — which evidence routes reached a determination (migration 080) — say "derivation path".
- **Status:** RULED

### element
- **Means:** No single sense governs. Live senses: a building component (door, handle) whose row points at its term (OD-49); the "element" of the `term_relations` kinds `element has parameter` and `element has provision`; and OR-14's "element (a ramp)", which the owner's example calls an item.
- **Authority:** OD-49; OR-14, OR-14b ("Owner rulings 2026-10-29 (second) — …"); PS:612; schema `term_relations.kind`.
- **Not:** a page or HTML element, or a render-contract element E0 to E16 — `.claude/skills/run-pipeline/SKILL.md:416` — say "page element"; a shared feature in a relation — ordinary English.
- **Status:** OWNER DECISION NEEDED

### enforcement level
- **Means:** No governing sense. Three numberings stand: the 1–5 spectrum of `architecture/project-architecture-guidebook-v2.3.md` `<enforcement_spectrum>`, and older DR ladders in which level 3 is a pre-commit hook (DR-2026-05-09) or non-blocking CI (DR-2026-07-25).
- **Authority:** None in authorities 1 to 4.
- **Not:** a registry `level:` — see **level**.
- **Status:** OWNER DECISION NEEDED

### evidence
- **Means:** The third stage: what was found and admitted, its identity and its verification. Whether admission is decided at evidence or at judgment is not settled.
- **Authority:** `CLAUDE.md` §3; "Owner statement 2026-11-28 (sixth) — what evidence and judgment are"; "Owner statement 2026-11-28 (fifth) — judgment adjudicates … and thereby admissibility".
- **Not:** "evidence item" as the extracted claim — superseded (D-0168: the evidence item is the source; the extraction is judgment's); "evidence-state" for the states of a parameter-by-disability-lens — `governance/evidence-methodology.md:112`; "evidence" as the whole corpus — ordinary English.
- **Status:** OWNER DECISION NEEDED

### extraction
- **Means:** A `source_value_extractions` row: what one source asserts for one parameter, recorded at judgment. It needs a `parameter_id`.
- **Authority:** `CLAUDE.md` §3 (`CLAUDE.md:257`); schema `source_value_extractions`.
- **Not:** an evidence-stage row — superseded; "judgment item" — D-0168 — say "extraction"; reading figures from a source, called "mining" — see **mining**.
- **Status:** DERIVED

### fixed by hand
- **Means:** A correction a session makes outside a writer, for a qualitative cell or a failed write (correct content a writer cannot take for a reason other than the rule it enforces), recorded openly.
- **Authority:** "Owner answer 2026-12-02 — OD-123 (how far "fixed by hand" reaches)"; "Owner answer 2026-12-02 — OD-129 (the line between a failed write and a refusal)".
- **Not:** a refusal — a writer enforcing its rule — never fixed by hand; `CLAUDE.md` rule 10 ("written through verbs the CLI already has") and §4 ("Do not hand-write SQL against a table the CLI can reach") — stale for these two classes, as OD-132 records (PS:9284; a delegated resolution).
- **Status:** RULED

### form
- **Means:** One `term_aliases` row (`form_id`): one written form of a concept in a language and jurisdiction.
- **Authority:** Schema `term_aliases.form_id`; "Owner statements 2026-11-06 (sixth) — a concept is an equivalence class of forms, for every term researched".
- **Not:** a quantity's notation (ratio, percent) — PS:3659 — say "notation"; a storage form — ordinary English.
- **Status:** DERIVED

### gate
- **Means:** A check whose pass is required before work proceeds (the diff-scoped gate; a gate that passes having examined nothing).
- **Authority:** `CLAUDE.md` §1 and §5(a).
- **Not:** a flag on a determination — table `determination_gates`, queue `open_gates` in `governance/owner-browser.yaml` — DERIVED, say "determination-gate"; an owner-decision field `gates: true` — `governance/owner-browser.yaml` — say "blocks work"; a decision precondition read from ledger status lines — "Convention 2026-11-12 — how a delegated resolution's standing is recorded, and when it opens a task's gate" — say "decision precondition"; the rule #10 existence gate — `governance/project-instructions-v10_14.md` — say "existence check"; admission between discovery and extraction — `governance/pipeline-operations.md` — say "admission".
- **Status:** RULED (the determination-gate sense: DERIVED)

### identity
- **Means:** Disability identity, one of the three disability-lenses; the `identity_code` column, pointing at `base_taxonomy_identity`.
- **Authority:** First and thirteenth entries; owner ruling 2026-08-28 (`CLAUDE.md` §6); schema.
- **Not:** a source's bibliographic identity — `CLAUDE.md:256` — say "source identity"; a concept's neutral id — PS:5441 — say "concept id"; "population" for it — retired, see **population**.
- **Status:** RULED

### layer
- **Means:** One of the owner's five project layers, Layer 0 to Layer 4.
- **Authority:** Owner ruling 2026-09-09 (`CLAUDE.md` §3).
- **Not:** `layer-N` table bucketing — `CLAUDE.md:239` — retired; taxonomy Layer 1 (axes) and Layer 2 (profiles) — `governance/functional-taxonomy.md:13`, `:125` — retired with axes; three runtime layers plus a data layer — `architecture/project-architecture-guidebook-v2.3.md:14`, `:24` — stale, say "runtime precedence" or "data store"; the item layer — retired; demand, parameter, access-needs or conditioning layers — ordinary English, name the table or concept; "Level N" for a layer — never (see **level**).
- **Status:** RULED

### ledger
- **Means:** Unqualified, the owner-rulings file `references/project-standards.md`.
- **Authority:** `CLAUDE.md` §6 usage ("ledger entry of that date"); `gaps.resolution_kind` 'ledger' (migration 163). The owner holds no fixed meaning of the word ("Owner answer 2026-12-02 — OD-134 (what "ledger" meant in the query message)").
- **Not:** `v_scan_ledger` — say "scan ledger"; `data_migrations` — say "migration ledger"; "ledgered" onto a row — `scripts/db.py:1889` — say "appended to the row's notes".
- **Status:** RULED

### lens
- **Means:** Not a name on its own. Write **reader-lens** (who is reading) or **disability-lens** (identity, access need or ICF code).
- **Authority:** Thirteenth entry, reading 3 and ACTION 1.
- **Not:** the adversarial review angles held in `adversarial_findings.lens` (see section 5, L1–L8, S1–S4) — `.claude/agents/antagonist.md:53` — unnamed (thirteenth entry [OPEN]; its recommendation, not a ruling, is "adversarial-lens"), cite "`adversarial_findings.lens` L1"; the render lens of the run-pipeline skill — `.claude/skills/run-pipeline/SKILL.md:430` — unnamed (same [OPEN]); "a row per lens" in an adversarial pass — `.claude/skills/run-pipeline/SKILL.md:460` — same [OPEN]; four lens columns with medical — superseded (migration 138); the disability ↔ function toggle — `governance/held-tensions.md:136` — retired with axes; a methodological viewpoint (cultural, audit) — say "viewpoint"; "parameter-by-lens" — say "parameter-by-disability-lens".
- **Status:** RULED (names for the adversarial and render senses: OWNER DECISION NEEDED, section 7)

### level
- **Means:** A registry check's level, one of the values `scripts/run_checks.py` holds in `LEVELS`.
- **Authority:** `CLAUDE.md` §1 (`--level`) and §2; `scripts/run_checks.py`.
- **Not:** a numbered enforcement level — see **enforcement level**; a building level (`base_building`, a design-document table absent from the live schema) — say "building level"; Layer N — say "Layer N", never "Level N".
- **Status:** RULED

### locator
- **Means:** The page number and, where needed, the line at which a source says something.
- **Authority:** "Owner statement 2026-11-06 (fifth) — log where a large source was retrieved from; do not commit the file" (PS:5132: "just record page number and line if need be too").
- **Not:** a row of `source_locators` — the clue store — say "lead"; the table keeps its name (eleventh entry, reading 3 [ASSUMPTION]).
- **Status:** RULED

### migration
- **Means:** A numbered or timestamped SQL file in `scripts/migrations/`, schema or data, applied by `scripts/migrate_db.py`.
- **Authority:** `CLAUDE.md` rule 3.
- **Not:** moving the pre-pivot corpus — `governance/migration-survival.md` (CO-0007, superseded) — say "corpus survival"; a parameter migration cohort — `governance/workplan-adoption.md` — superseded.
- **Status:** RULED

### mining
- **Means:** No governing sense. The owner used "mined" for citation mining executed (2026-09-18) and "derive and mine from sources" for extraction (2026-10-09, PS:4385).
- **Authority:** None settles the bare word; `governance/pipeline-operations.md` forbids it unqualified but is a PROPOSED document.
- **Not:** citation-mining — reading a source's bibliography (table `citation_mining`); gap-mining — searching to close a `gaps` row (`gap_mining`); extraction — reading figures from a source (`governance/research-contract.yaml:316`).
- **Status:** OWNER DECISION NEEDED

### model
- **Means:** An AI model or model class (Opus-class, Fable).
- **Authority:** `CLAUDE.md` §6.
- **Not:** a model of disability (identity, ICF, access need) — OR-1 of 2026-10-29 — say "disability-lens"; medical or social model as doctrine — `governance/mission-and-epistemics.md` — keep "medical model" only for the framing to avoid; pipeline model, entity model — say "pipeline map", "entity model".
- **Status:** RULED

### pair
- **Means:** No governing sense; several relationships are each called a pair.
- **Authority:** None; the eleventh entry governs how to name them.
- **Not:** a `lang_jur_map` row — run-pipeline skill, OR-8 — say "language-by-jurisdiction"; a source owed a reading for a parameter — run-pipeline skill, `scripts/audit/scan_debt.py:3` — say "source-by-parameter"; jurisdiction-tracker skill — say "jurisdiction-by-standard"; connection-discovery skill — say "parameter-by-parameter"; `schemas/tier_derivation.py` — say "evidence_type-by-scope"; OD-73 — say "identity-by-need". Each replacement is a recommendation (section 7).
- **Status:** OWNER DECISION NEEDED

### parameter-by-disability-lens
- **Means:** A parameter crossed with at least one disability-lens column: the unit a determination is keyed on, and the key of a `specifications` row. Its states are the four values of `specifications.state` (see **state**); `pending` and `not_applicable` are not stored as rows.
- **Authority:** Tenth entry ("parameter-by-lens"), read as parameter-by-disability-lens under the thirteenth entry, reading 3 and ACTION 2 [ASSUMPTION: the unit is crossed with a disability column, never a reader role; the tenth entry's words preceded the split]; that the four states are its states is the tenth entry's reading 3 [ASSUMPTION]; schema `specifications` (`parameter_id NOT NULL`; the COALESCE CHECK); OD-08.
- **Not:** "cell" and "cell states" — `CLAUDE.md:371` and the carriers under **cell** — stale; "specification" for the unit — eighth entry's provisional word — superseded by the tenth; "parameter-by-lens" — the tenth entry's words — write the full form; "evidence-state machine" — `governance/evidence-methodology.md:112`; stated / provisional / silent / contested — `architecture/schema-spec.md:123` — retired; jurisdiction "three-cell-state" — `architecture/d0139-amendment-1.md:163` — say "jurisdiction presence".
- **Status:** RULED

### pass
- **Means:** An adversarial pass, one row of `adversarial_passes`. Any other pass is named by its operation.
- **Authority:** Schema `adversarial_passes`.
- **Not:** a citation-mining run — say "mining run"; a Co-1, T2 or Co-2 search first — `governance/research-contract.yaml` R1 — say "Co-1-first search"; a specifications pass — OR-14b — say "determination run"; re-reading of a figure — `extraction_follow_ups` — say "follow-up reading"; a style round or recheck sub-pass — skills, `schemas/doctrine_recheck.py` — say "round".
- **Status:** DERIVED

### persistence
- **Means:** Recording where a retrieved source can be found (the retrieval-log manifest line), not committing the file.
- **Authority:** "Owner statement 2026-11-06 (fifth) — log where a large source was retrieved from; do not commit the file".
- **Not:** R10 persistence of the payload in the repository — `CLAUDE.md:416` — stale for large files.
- **Status:** RULED

### population
- **Means:** Retired as the name of the identity disability-lens: say "identity".
- **Authority:** Owner ruling 2026-08-28 (PS:2454); `CLAUDE.md` §6.
- **Not:** the identity disability-lens — `skills/voice-style_SKILL.md:201`, `.claude/skills/run-pipeline/SKILL.md:430`, `scripts/db.py` `--population` arguments — say "identity"; the design-scale value `population` — `specifications.design_scale` CHECK — stands, see **design scale**; a study's participants or served group — `evidence_population_match.study_population`, `.target_population` — stands (PS:4463).
- **Status:** RULED

### practice
- **Means:** Retired as a category noun: say "provision" (or "qualitative claim", itself undefined, see **claim**).
- **Authority:** Sixth entry, ACTION 3.
- **Not:** practice as a kind of parameter — first entry, reading 6 — superseded; practice-value — `governance/held-tensions.md:318` — stands in that document's sense; the practitioner practice-stream (Co-3) — `governance/tier-system.md:115` — that document's sense; "best practice" and "most common practice" — section 3, ruled compounds, unaffected.
- **Status:** RULED

### profile
- **Means:** No governing sense for the bare word.
- **Authority:** None; `weighting_profile` is a schema object.
- **Not:** the group evidence is about — `governance/functional-taxonomy.md:209` (Layer 2 codes, retired-live) — say "identity" (never "population"); one person's axis values — armature, superseded; audience emphasis — `weighting_profile` — say "weighting profile"; the evidence make-up of a parameter-by-disability-lens — `governance/evidence-methodology.md:158` — say "evidence make-up".
- **Status:** OWNER DECISION NEEDED

### register
- **Means:** No governing sense; each use names a different list or a voice.
- **Authority:** None.
- **Not:** the owner decision register — `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md` §8; the retired-vocabulary register — `governance/retired-vocabulary.yaml`; the decision register — `_archived/data/decisions/decision_register.yaml` (archived); the base concept register — ledger 2026-11-06; the claim-strength register map — `governance/evidence-architecture.md` — say "audience voice"; the prose register — prose-style-checker skill — say "voice"; the `colloquial` register — say "linguistic register".
- **Status:** OWNER DECISION NEEDED

### render
- **Means:** The seventh stage: book surfaces read from the database when rendered. No committed file is one.
- **Authority:** Owner 2026-08-27 (`CLAUDE.md` §3).
- **Not:** committed generated files — `governance/check-registry.yaml:29-35` — stale, contradicts the ruling; a stage-map membership value (`weighting_profile: render`) — `governance/stage-map.yaml` — a table's stage; the render lens — see **lens**.
- **Status:** RULED

### row
- **Means:** A table row.
- **Authority:** Eighth entry.
- **Not:** no other live sense was found.
- **Status:** RULED

### slug
- **Means:** A research topic, a `slugs` row. It guides searches, not what is mined from a source.
- **Authority:** Schema `slugs`; `governance/research-contract.yaml:316` (owner 2026-10-09).
- **Not:** the slug part of a session stem or branch — `CLAUDE.md:434` — ordinary; an attestation file stem — `CLAUDE.md:93` — an artefact name; one population per slug — `governance/population-taxonomy.md:136` — superseded; a URL segment, entity id or parameter name — `architecture/schema-spec.md:69`, `architecture/schema-reconciliation.md:51` — historical; a category's "topic area" — see **category**.
- **Status:** DERIVED

### specification and determination
- **Means:** *Specification* names the sixth stage, and `specifications` the table whose row records the determination for one parameter-by-disability-lens (answer, marker, state); the owner also uses "specifications" for the umbrella (section 1). A *determination* is that computed answer: the ideal identified within all the evidence, with its quality graded; it is computed, not written.
- **Authority:** D-0167; schema `specifications`; `CLAUDE.md` §6 (owner 2026-09-09); "Owner statement 2026-11-14 (last) — what "determination" means" (PS:7208); tenth entry, reading 2.
- **Not:** "not a stage, a table judgment writes" — `decisions/DR-2026-08-24-scaffolding-is-phase-specific.md:235` — superseded; a per-(item × population) record rolling up into an item — `governance/conceptual-model.md:93` — retired; the singular `specification` entity table — `architecture/schema-spec.md:215` — never shipped; a Part-4 marked value or BPC numerical value — `governance/mission-and-epistemics.md:136`, `governance/project-instructions-v10_14.md:124` — retired, say "determination"; a model's act of determining — `.claude/skills/cross-population-conflict-mapper/SKILL.md:19` — say "synthesis"; a judgment-stage soundness verdict — say "judgment"; a design document — name the file; the parameter-by-disability-lens itself — eighth entry's provisional word, superseded.
- **Status:** OWNER DECISION NEEDED (narrow: whether "determination" stays the noun or stage tools take "specification", "Owner statement 2026-11-14 (last) — a stage's tools carry the stage's own name", PS:7226 [ASSUMPTION])

### stage
- **Means:** One of the seven pipeline stages named in `governance/pipeline-contract.yaml` `stages:` and rendered as `CLAUDE.md` §3's SPINE line.
- **Authority:** D-0167 (`decisions/DR-2026-08-27-seven-stage-spine-base-is-first.md`); `governance/pipeline-contract.yaml:18`.
- **Not:** an earlier five- or six-stage list — `decisions/DR-2026-07-13-pipeline-contract.md:24`, `decisions/DR-2026-08-24-scaffolding-is-phase-specific.md:235` — superseded; "collection" as a stage — retired (section 6); a workplan phase (Stage 0, A, B, C, 0.5, 4.3) — `governance/doctrine-recheck.md:28`, `governance/migration-survival.md:16` — say "workplan phase"; a building-project design stage — `schemas/enums.py:264` (`DesignStage`) — say "design stage"; the adherence log's "stage N" — `governance/pipeline-contract.yaml:342` — say "adherence-log step"; "provisional is a stage" — PS:4854, `.claude/skills/run-pipeline/SKILL.md:439` — a state, say "state".
- **Status:** DERIVED

### substrate
- **Means:** Reserved for construction material (an element's substrate).
- **Authority:** Owner ruling 2026-08-27 (PS:2206-2208).
- **Not:** a pipeline layer or "not a stage" — retired (D-0167); a data store or extraction table — `governance/pipeline-contract.yaml:201`, RATIFICATION-PACKAGE-2026-07-12 — say "table" or "store".
- **Status:** RULED

### surface
- **Means:** Always qualified: the *reading surface* is the files a session reads (`CLAUDE.md` §7); *book surfaces* are rendered output (`CLAUDE.md` §3).
- **Authority:** `CLAUDE.md` §3, §7.
- **Not:** a deployment surface (claude.ai chat) — `architecture/project-architecture-guidebook-v2.3.md:9` — stale.
- **Status:** RULED

### synthesis
- **Means:** The fifth stage: what the judgments say together.
- **Authority:** `CLAUDE.md` §3; `governance/pipeline-contract.yaml` `stages:`.
- **Not:** a T2 source kind — `governance/evidence-architecture.md:42`, `governance/tier-system.md` — say "systematic review" or "T2 source"; the whole guidebook — `governance/mission-and-epistemics.md:153` — say "the guidebook"; the BPC field `best_practice_synthesis` — see **best practice**.
- **Status:** RULED

### term
- **Means:** A `terms` row: a canonical concept in the controlled vocabulary.
- **Authority:** Schema `terms`.
- **Not:** a verbatim phrase from a source — `observed_terms` — say "observed term"; a search term — `search_executions.terms_used` — say "search term"; the owner's "terms/parameters" — say which table.
- **Status:** DERIVED

### value
- **Means:** A number recorded in a determination or extraction (`specifications.value_min`, `value_max`; `source_value_extractions.claimed_value`).
- **Authority:** Schema.
- **Not:** moral values — ordinary English; value/process/figure/goal — superseded by `figure_role`; "value" versus "finding" — name the `figure_role`.
- **Status:** DERIVED

---

## 3. Evidence words

### access need
- **Means:** What the environment must do for a person (ICF environmental factors); one of the three disability-lenses, with identity and ICF code.
- **Authority:** Owner 2026-08-25 (`access_needs.design_obligation`, PS:1119); owner ruling 2026-08-28 (`CLAUDE.md` §6); first and thirteenth entries.
- **Not:** a tagging "Axis 1" — `governance/population-taxonomy.md:23`; a group of people — `governance/population-taxonomy.md:16`; a person's own functional needs — `governance/mission-and-epistemics.md:62` — say "the person's needs" (Person Mode).
- **Status:** RULED

### ALL
- **Means:** Not an identity. A provision for everyone is `design_scale = 'universal'`, held once.
- **Authority:** OD-31 ("Owner answers 2026-11-12 (fourth set) — OD-31 …").
- **Not:** a scope marker or an identity a figure reaches — `governance/population-taxonomy.md:64`, OR-1b — superseded; "universal applicability", "all stages" — `schemas/enums.py:482`, `:273`, `:286`; an umbrella identity in coverage — `.claude/commands/batch-done.md:111`. The `base_taxonomy_identity` row `ALL` is still `active` (data, against OD-31).
- **Status:** RULED

### anchor
- **Means:** To ground a determination in evidence; every tier can anchor, the marker grades the strength, and T4 to T6 are walled off from full-strength anchoring.
- **Authority:** `governance/tier-system.md` §8; `CLAUDE.md` §6.
- **Not:** a confirmed source that citation mining or a supersession check starts from ("anchor source") — citation-miner skill, `.claude/skills/run-pipeline/SKILL.md:143`, `scripts/db.py:1753`, `supersession_check.anchor_tier` — live, named by no ruling (section 7); NON-ANCHORING as a grain-directness outcome — `governance/evidence-architecture.md:82` — not a render gate; ICF anchor columns of the retired `axes` layer — retired; a quote that fixes a ledger pointer, `file_anchor`, `cultural_claim_anchor`, the `scratchpad/CURRENT` "anchor" — say "quote locator", the column name, "session pointer".
- **Status:** OWNER DECISION NEEDED (the mining sense; the evidential sense is RULED)

### axis
- **Means:** Ordinary English only (a dimension). Never the name or code of a vocabulary layer.
- **Authority:** Owner 2026-08-18 (`CLAUDE.md` rule 0, "a bad coined term"); PS:800; owner ruling 2026-09-13 ("'AX-' for ICF should never ever exist anywhere").
- **Not:** the ICF-demand layer `axes`, `AX-*` codes, `axis_code` — retired; `governance/functional-taxonomy.md:139` and `terms.scope_note` AX- values still carry it; "Axis 1" / "Axis-2" — `governance/population-taxonomy.md:9`, `:23` — say "access needs", "identity set"; "evidence axes" and `single_axis` — retired with the old convergence test; the enum value remains.
- **Status:** RULED

### best practice
- **Means:** The most accommodating value or method the research has identified for a parameter in its context; the same as "ideal" and "most accommodating". It is an output of the determination, not a label on an input; where only code informs it, code determines it and the weaker marker says so, and where research shows the more accommodating value leads to worse results, the research wins.
- **Authority:** "Owner rulings 2026-10-30 — best practice, the specification page and rendering"; "Owner statement 2026-11-14 (later still) — best practice, ideal and most accommodating are one definition"; "Owner statement 2026-11-14 (last) — where the only values are code, the code determines the best"; "Owner answer 2026-11-14 (last) — the most accommodating value stands unless research shows it leads to worse results"; "Unification 2026-11-14 — best, most common, minimum; showing and grading" U1, U6; OD-62 (no rename).
- **Not:** the most common value — say "most common practice"; selected by the evidence hierarchy — DR-2026-05-24 — superseded 2026-11-19; only Population-Mode anchored values at full strength — `governance/evidence-architecture.md:120` — stale against U6; code-only best practice is an error — `governance/adversarial-use-framework.md:85`, `governance/mission-PROVISIONAL.md:49` — retired; a rung below "Ideal" — `.claude/skills/prose-style-checker/SKILL.md:6`, `:53` — retired; `best_practice_synthesis` as a required field — `skills/multilingual-research_SKILL.md:346` — no such database object; BPC (Best Practices Compendium) — frozen corpus; `v_best_practice` — the view of live `stated` and `provisional` specification rows (name kept, OD-62).
- **Status:** RULED

### Co-1
- **Means:** Disability-led lived-experience and participatory-design evidence, a level of the evidence ladder beside T1 and co-primary with it (CRPD Art. 4.3), stored as `evidence_type = 'co1'` (tier 1). A source is Co-1 only where its record names the co-production.
- **Authority:** `CLAUDE.md` §6 and its opening item 3; D-0178 (`co1_provenance` must name the co-production); ninth entry; `governance/tier-system.md` §1.
- **Not:** membership by venue alone — `governance/tier-system.md:16` read without D-0178 — superseded as a test; membership by peer review or organisational accountability — `governance/co1-operational.md:52` — not the warrant; "Co-1 is not a tier" — `schemas/base.py:67`, `schemas/enums.py:29` — storage wording, say "stored as evidence_type co1 at tier 1"; Co-1 counted as T1 — `governance/migration-survival.md:174` — co-primary, not identical; a hand-classified tier — citation-verifier skill — tier is computed; "Co-1 pass" — a search phase, say "Co-1-first search"; "Co-1 Collaborator" — people (ENT-15, deferred); co-authorship of the book, OT co-design — say so; `CO-NNNN`, `-co.md` — change orders (section 5).
- **Status:** RULED

### Co-2
- **Means:** OT professional-body clinical practice guidelines, a level of the evidence ladder beside T2 and co-primary with it; stored as `evidence_type = 'co2'` (tier 2).
- **Authority:** "Owner statements 2026-11-26 — one unified ecosystem … Co-2 co-primary with Tier …"; `governance/tier-system.md` §1; `derive_tier`.
- **Not:** `co2` inside T2's own row — `governance/tier-system.md:17` — say "Co-2, beside T2"; "clinical reasoning (Co-2)" — functional-deficit-researcher skill — the project's own reasoning is not Co-2 (it is thin).
- **Status:** RULED

### co-production
- **Means:** Disabled people producing the evidence; the warrant of Co-1, which keeps them credited.
- **Authority:** `CLAUDE.md` §6 and its opening item 3.
- **Not:** disabled people co-producing the guidebook's synthesis — `governance/co1-operational.md:91` (inoperative) — say "participation in synthesis"; a governance document shipped with its code — `governance/conceptual-model.md:7` — stale header; OT co-design at person scale — `governance/evidence-methodology.md` — say "co-design".
- **Status:** RULED

### code (as a tier)
- **Means:** See **code** (section 1): `evidence_type = 'code'` is a statutory code, computed to T6.
- **Authority:** `schemas/tier_derivation.py:65`.
- **Not:** see **code**.
- **Status:** DERIVED

### confidence
- **Means:** In evidence prose, what the marker grades; agreement between values does not raise it. As a column, three unrelated columns named `confidence` (`access_need_icf`, ratification of a mapping; `connections`, strength of a connection; `economics_entries`, strength of an entry), each with its own CHECK.
- **Authority:** `governance/tier-system.md` §§5, 8; "Owner statement 2026-11-14 — convergence means values coming together"; for the columns, their CHECKs.
- **Not:** "the converged claim carries higher confidence" — `governance/evidence-methodology.md:245` — retired; a free-text confidence — `.claude/skills/functional-deficit-researcher/SKILL.md:164` — write the column's CHECK value; `mapping_confidence` — retired with the medical maps (migration 138).
- **Status:** RULED (the columns: DERIVED)

### convergent / convergence
- **Means:** Values coming together, from any tiers, within the owner's 2% tolerance. Convergence is evidence of most common practice, not of best practice, and does not raise a marker.
- **Authority:** "Owner statement 2026-11-14 — convergence means values coming together"; "Owner answers 2026-11-14 (fifteenth set) — OD-63 to OD-66" (2%); `governance/tier-system.md` §3; `convergence_assessment.status` CHECK.
- **Not:** clinical and Co-1 agreement that "carries higher confidence" — `governance/evidence-methodology.md:245` — retired; two or more "evidence axes" as the route to `stated` — `governance/evidence-methodology.md:134` — retired; codes agreeing as "convergence of floors" — DR-2026-07-20 — superseded 2026-11-19, say "most common practice".
- **Status:** RULED

### covered
- **Means:** Of a source: read, its information extracted, then verified. Only then does it count as covered.
- **Authority:** "Owner rulings 2026-10-30 — best practice, the specification page and rendering" (PS:4854).
- **Not:** an adversarial pass with a row per review angle — `.claude/skills/run-pipeline/SKILL.md:460` — say "the adversarial pass is complete"; a full reading covering a source and parameter — `.claude/skills/run-pipeline/SKILL.md:179` — say "the reading covers the source-by-parameter"; search or jurisdiction coverage — see **coverage**.
- **Status:** RULED

### design scale
- **Means:** Whom a determination is for: universal, a population, or a person; one column of a specification.
- **Authority:** Schema `specifications.design_scale` CHECK; OD-48 ("whom it is for", "Owner ratification 2026-11-19 — …"); Item V for the display names.
- **Not:** "Design Hierarchy", "Three-Tier Design Hierarchy" — `governance/evidence-methodology.md:73`, `governance/adversarial-use-framework.md:31`, D-0003 (ACTIVE) — names Item V replaced with the Mode names; whether "tier" survives there is the ninth entry's [OPEN]; "tier values" — `architecture/schema-reconciliation.md:96`; scale-directness — `governance/evidence-architecture.md:86` — say "directness". The owner's word "individual" for the third value (2026-12-02) is recorded, not applied to the schema.
- **Status:** DERIVED

### divergent
- **Means:** Two or more sets of values that each converge, on different values; differing floors that can all be met are not divergent.
- **Authority:** "Owner statement 2026-11-14 — convergence means values coming together"; OR-6b, applied by OD-66 (d) ("Owner answers 2026-11-14 (fifteenth set) — OD-63 to OD-66").
- **Not:** any disagreement between two tiers — OR-6, OR-6c (PS:6378) — narrowed by OD-66 (d).
- **Status:** RULED

### floor
- **Means:** No single sense governs. For the lowest figure the guidebook shows, the owner's later word is **minimum**; the other live senses are compounds that name their thing.
- **Authority:** None fixes "floor" for the figure: "Owner statement 2026-11-14 (last) — three terms: best, most common and floor" (the reading "code floor" is the recorder's); "Unification 2026-11-14 …" U3 uses "minimum".
- **Not:** codes agreeing as the "regulatory floor" — `decisions/DR-2026-07-12-evidence-cell-state-schema-reconciliation.md` (item 2, superseded in part 2026-11-19) — superseded (codes agreeing is most common practice); "convergence of floors" — DR-2026-07-20 — superseded; "most-accommodating floor selection" — DR-2026-07-21 option A — superseded; a source's lower-bound claim (`>=`, "floor claim") — OR-6b, OR-22 — say "lower-bound claim"; `code_floor_only` — a flag (T6-only basis), see **regulatory stratum**; `floor_mean()` — the integer floor of a mean; `min_items`, `no_floor`, `floor_basis` — a check's minimum subject count (`CLAUDE.md` rule 7a); capability floor (Opus-class or above) — say "model-class minimum"; identifier floor — the spent-identifier high-water mark.
- **Status:** OWNER DECISION NEEDED

### freshness window
- **Means:** No governing sense: Co-1 re-verification is five years in `governance/time-model.md:117` (A9) and seven in `governance/legal-regulatory.md:57` (A11), both marked CANONICAL.
- **Authority:** None; tier doctrine needs the owner (`CLAUDE.md` §8).
- **Not:** no other sense.
- **Status:** OWNER DECISION NEEDED

### functional demand
- **Means:** The person's functional demand (ICF body functions and activities), the opposite side from an access need's obligation; its layer is retired and has no table.
- **Authority:** Owner 2026-08-25 (PS:1118, PS:1122).
- **Not:** a demand the environment places — `governance/functional-taxonomy.md:140`, `:148` — retired.
- **Status:** RULED

### grey
- **Means:** Grey-literature basis. `evidence_type = 'grey'` is computed to T3; a grey basis at any tier takes the warning sign in place of a circle.
- **Authority:** `governance/tier-system.md` §5; "Owner correction 2026-11-14 (last) — the warning triangle replaces the circle for a value from a grey or unverified source"; `derive_tier`.
- **Not:** a quasi-tier beside the ladder — `governance/functional-taxonomy.md:359`; ○ for grey — the stale marker carriers (see **marker**). Which stored fact (`evidence_type`, `source_type`, `grey_flag`, `metadata_quality`) makes a basis grey at a tier other than 3 is not ruled (section 7).
- **Status:** OWNER DECISION NEEDED

### independent
- **Means:** No sense governs across uses.
- **Authority:** None.
- **Not:** independent evidentiary roots — DR-2026-07-13 genealogy (roots-count superseded in part 2026-11-19); the ICCT verdict INDEPENDENT ("different physical variables") — DR-2026-07-20 ICCT; an adversarial pass by another model — DR-2026-09-26 (OQ-1 open); the adversarial review angle `L3-independence` — `adversarial_findings.lens`; the use-mode "independent / assisted / collective" — `governance/functional-taxonomy.md:349` — retired-live.
- **Status:** OWNER DECISION NEEDED

### insufficient
- **Means:** A relation from a finding to the baseline it says is not enough: an insufficient finding says the code is insufficient, supplies no value, and is first-class evidence. Stored as the `extraction_relations.relation` value `insufficient`.
- **Authority:** "Owner ruling 2026-09-13 — a finding that a CODE is insufficient supplies no value, and is still first-class evidence" (PS:3221); `extraction_relations` DDL comment and CHECK.
- **Not:** a weak finding — rejected in the same entry — say "weak".
- **Status:** RULED

### marker
- **Means:** The evidence glyph a shown value carries: one of three circles or the warning sign, never both. The mapping from tier and basis to glyph is held only in `governance/tier-system.md` §5 and restated in `CLAUDE.md` §6; read it there. `governance/tier-system.md` §8 calls the markers "bands"; say "marker".
- **Authority:** "Owner answers 2026-11-14 (fourteenth set) — OD-57 to OD-61"; "Owner answers 2026-11-14 (fifteenth set) — OD-63 to OD-66"; "Owner correction 2026-11-14 (last) — the warning triangle replaces the circle …"; schema `specifications.marker` CHECK; `schemas/tier_derivation.py` `band()`.
- **Not:** another mapping — `governance/mission-and-epistemics.md:136`, `governance/owner-browser.yaml:810`, `governance/grounds.md:61-62`, `governance/evidence-architecture.md:82`, `.claude/skills/evidence-auditor/SKILL.md:45-47`, `:55`, `.claude/skills/run-pipeline/SKILL.md:162-163`, `:202`, `:400`, `.claude/skills/cross-population-conflict-mapper/SKILL.md:166`, `architecture/navigation-modes.md:3`, `:301`, `architecture/page-templates.md:3`, `architecture/schema-reconciliation.md:56`, `governance/retired-vocabulary.yaml:992-995`, `governance/tier-system.md:81` — stale, read §5; marker as a state (● stated, ◐ provisional, ○ pending) — the architecture files above — retired; "band", "weak band", "strength band" — `.claude/skills/evidence-auditor/SKILL.md:47`, run-pipeline skill — say the marker or the glyph (band ordinals in weighting, "Owner ruling 2026-09-13 — the derived-figure weighting function …", keep their name); glyphs for jurisdiction presence — `architecture/page-templates.md:145` — say "present / no requirement / not searched"; display marker `[BEST-PRACTICE-PENDING]`, build-state marker, lived-experience marker — say "display flag", "build note", "provenance note".
- **Status:** RULED

### minimum
- **Means:** The least accommodating value in the parameter's accessibility direction, over the code stratum, or over all identified values where there is no code data; a factual data point shown beside the mode, median and maximum. It may be the numerically highest figure.
- **Authority:** "Owner answer 2026-11-14 — the minimum is the code stratum's lowest value, or the lowest identified value where there is no code data"; "Owner statement 2026-11-14 (last) — the figures run in the parameter's accessibility direction; the minimum may be the highest number"; "Unification 2026-11-14 …" U3, U4.
- **Not:** the numerically lowest figure — withdrawn ([CORRECTION], PS:6893); a source's "minimum" or "at least" — a lower-bound claim; the prose rung "Ideal → Best Practice → Acceptable → Minimum" — `.claude/skills/prose-style-checker/SKILL.md:6`, `:53` — retired (OD-60); `is_code_minimum` "= Tier 6" — `architecture/d0139-amendment-1.md:153` — historical. Which tiers form the "code stratum" is not ruled (section 7).
- **Status:** RULED (definition; the code stratum's membership: OWNER DECISION NEEDED)

### mode
- **Means:** Two ruled senses, told apart by form: "Universal Mode", "Population Mode", "Person Mode" are the display names of the design scales; "the mode" of a figure set is the statistical mode (most common practice).
- **Authority:** Item V (`decisions/DR-2026-07-12-evidence-architecture-unification.md:78`, ratified 2026-07-13); "Unification 2026-11-14 …" U4; "Owner statement 2026-11-14 (after "acceptable") — the project holds four data points: minimum, mode, median, maximum".
- **Not:** Mode P, Mode S, MODE-S-ONLY — retired (section 6), `mode_s_trigger` still carries it; `source_scans.mode` — see **catalogue**; INLINE / BATCH, integrity Mode 1–3, matcher and script modes — say "run mode", "integrity mode"; navigation, reading, audience and teaching modes — say "page view" or "reading path"; "all three modes" for identity, access need and ICF — PS:1236 — superseded, say "disability-lens"; `design_mode` values `population_based` / `person_specific` — architecture files — historical. Whether D-0003's "Tier 0/1/2" becomes "mode" or "scale" is the ninth entry's [OPEN].
- **Status:** RULED

### most common practice
- **Means:** Where the identified values come together (convergence, within 2%); the mode of the values shown. Distinct from best practice.
- **Authority:** "Owner statement 2026-11-14 — convergence means values coming together"; "Unification 2026-11-14 …" U2.
- **Not:** best practice — "Owner rulings 2026-10-30 …" ("best practice =/= most common"); the regulatory floor — `decisions/DR-2026-07-12-evidence-cell-state-schema-reconciliation.md` (item 2) — superseded in part 2026-11-19.
- **Status:** RULED

### proxy
- **Means:** Two schema senses: the match grade `PROXY` in `evidence_population_match.match_grade`, and a determination resting on inference (`specifications.rests_on_proxy_inference`).
- **Authority:** The two schema objects. Whether every PROXY grade makes a value thin is open (`governance/tier-system.md:80`, "Not yet ruled (owner)").
- **Not:** a search a candidate was misfiled on — ledger 2026-09-26 — say "stand-in search"; coverage proxy — `governance/population-taxonomy.md:47` — superseded.
- **Status:** DERIVED

### regulatory stratum
- **Means:** Tiers T4 to T6 taken together. A value whose basis lies only there is flagged `regulatory_stratum_only` (and `code_floor_only` where the basis is T6 alone), may still be shown, and never carries the full circle.
- **Authority:** `CLAUDE.md` §6; `governance/tier-system.md` §§1, 5, 8; schema `specifications.regulatory_stratum_only`, `code_floor_only` and the marker CHECK.
- **Not:** STRONG / MODERATE / EMERGING / ABSENT — evidence-auditor skill — a retired strength scale; claim-generality strata, matrix strata, sampling strata — say "claim stratum", "matrix row", "sample group"; "code stratum" for the minimum — membership unruled (see **minimum**).
- **Status:** RULED

### root
- **Means:** The origin of a value: an in-corpus root is `root_ref_id`; `root_id` points only into `external_root_registry`.
- **Authority:** RULINGS R24 (`workplan/pipeline-state-graph/RULINGS.md`); migration 114; schema.
- **Not:** `root_id` resolving to a ref_id — superseded (PS:4450).
- **Status:** DERIVED

### T2
- **Means:** The evidence-ladder level that `derive_tier` returns 2 for: systematic reviews and meta-analyses, and named-organisation (national) evidence-based standards. Co-2 is computed to the same tier and stands beside it.
- **Authority:** `governance/tier-system.md` §1; `schemas/tier_derivation.py`; OD-70.
- **Not:** disability-led NGO or DPO guidance — multilingual-research skill, `governance/research-contract.yaml:69-71`, `governance/time-model.md:118` — retired ladder; "international standards" for `standard_eb` — `schemas/enums.py:127` — national is T2, international is T4; "T2" as a command or review id — `CLAUDE.md:146` — see section 5, T1–T6.
- **Status:** DERIVED

### T3
- **Means:** The evidence-ladder level that `derive_tier` returns 3 for: lower-control clinical primary research and grey-literature primary research.
- **Authority:** `governance/tier-system.md` §1; `schemas/tier_derivation.py`; OD-70.
- **Not:** "grey primary" alone — `CLAUDE.md:367` — omits lower-control clinical research; systematic reviews — `governance/time-model.md:120` — retired ladder; `(3, "sr_meta")` — `schemas/temporal.py:410` — a pair the ladder cannot produce; `clinical` = "OT intervention-tested" — `schemas/enums.py:123` — stale comment.
- **Status:** DERIVED

### thin
- **Means:** A basis that does not directly concern the people the value is shown for and is conjecture, including the project's own inferences; it takes the warning sign in place of a circle.
- **Authority:** "Owner statement 2026-11-14 (last) — thin means the evidence does not directly concern the people served and is conjecture"; "Owner statement 2026-11-14 (last) — the project's own inferences are conjecture and carry the triangle"; `governance/tier-system.md` §5.
- **Not:** few sources ("thin base", `[THIN BASE]`) — `.claude/skills/evidence-auditor/SKILL.md:47`, gap-driven-mining and multilingual-research skills — retired; "THIN-BASE disclosure" — `governance/population-taxonomy.md:47`, `governance/adversarial-use-framework.md:103`, `:121` — superseded; search status THIN — `governance/jurisdiction-philosophy.md:58` — say "search returned little". Whether a `provisional` parameter-by-disability-lens is thin is not yet ruled (`governance/tier-system.md` §5).
- **Status:** RULED

### umbrella
- **Means:** No governing sense for keying rows on an umbrella identity: `CLAUDE.md` §6 says "never population umbrellas", and the owner's answer of 2026-11-21 is read, as an [ASSUMPTION], to allow a need keyed on an umbrella identity beside its members.
- **Authority:** "Owner answer 2026-11-21 (second) — a need may be keyed on an umbrella identity and on its members, both"; `CLAUDE.md` §6.
- **Not:** a WHO ICF block ("classification umbrellas", OD-74) — say "ICF block"; the owner's umbrella of specifications — section 1.
- **Status:** OWNER DECISION NEEDED

### universal
- **Means:** As a design scale, a determination for everyone (OD-48); as an adjective, inclusion of persons with disabilities.
- **Authority:** OD-48; `CLAUDE.md` §9; OD-31 (`design_scale = 'universal'` replaces identity `ALL`).
- **Not:** universal design as code compliance, "the floor" — `governance/mission-and-epistemics.md:66`, `governance/mission-PROVISIONAL.md:117`, `schemas/enums.py:249`, `governance/legal-regulatory.md:53` — stale against OD-48 and U6; Universal Mode as the home of T4–T6-only determinations — `governance/evidence-architecture.md:121` — superseded (U6).
- **Status:** RULED

### unverified
- **Means:** For the warning sign: a source that could not be retrieved, stored `verification_status = 'UNVERIFIED'`.
- **Authority:** "Owner statement 2026-11-14 (last) — grey, thin and unverified sources are kept, and carry a triangle warning"; `governance/tier-system.md` §5.
- **Not:** ○ for unverified — `.claude/skills/evidence-auditor/SKILL.md:47`, `:55`, `.claude/skills/run-pipeline/SKILL.md:162-163`, `:202` — retired; `UNVERIFIED-1`, `UNVERIFIED-2` — retired (section 6); a retrieved source stored UNVERIFIED for identity or edition — OD-99, referred (section 7).
- **Status:** OWNER DECISION NEEDED

### verified
- **Means:** Depends on the column. A source's `verification_status = 'VERIFIED'`: the document was obtained and its recorded metadata read from it. An extraction's `extraction_status = 'verified'`: the figure was checked against a recorded full-scope reading. The two are independent.
- **Authority:** D-0157; OR-11a ("Owner rulings 2026-10-29 (second) — …"); schema CHECKs on `evidence_sources.verification_status` and `source_value_extractions.extraction_status`.
- **Not:** existence only — DR-2026-05-13, `governance/project-instructions-v10_14.md:148` — superseded; numbered suffixes (`VERIFIED-1` and the rest) — retired (section 6); alias provenance VERIFIED-GLOSSARY / -NATIVE / -CROSS — a separate vocabulary (DR-2026-07-25); "reviewed" — see **reviewed**.
- **Status:** DERIVED

---

## 4. Keys and enum values whose meaning differs by table

### backfill
- **Means:** On `search_executions.backfill`, a flag that a search row was reconstructed after the fact rather than logged as it happened.
- **Authority:** CHECK on `search_executions.backfill`; R8 in `governance/research-contract.yaml` ("Never delete or backfill them").
- **Not:** a retrieval made now for an old source — `scripts/research/retrieval_log.py:2396` — say "late retrieval"; a back-fill reading — `source_scans` — say "targeted reading"; filling NULLs in a new column — migration headers — say "populate". None of these is the act R8 forbids.
- **Status:** DERIVED

### base
- **Means:** The first stage: the vocabularies and registries every other stage points into, standing where the owner would otherwise ask for a topic directly; it grounds itself.
- **Authority:** D-0167 (PS:2306); `CLAUDE.md:10`; PS:8127 (owner 2026-11-20); "Owner statements 2026-11-06 (seventh) — the base grounds itself …".
- **Not:** "base is not a stage" — PS:2849 — stale; `extraction_relations.input_role = 'base'` — schema CHECK — say "base input"; an alias "base route", a git diff base (`@BASE@`) — qualify.
- **Status:** RULED

### catalogue
- **Means:** Two schema-held senses, no ruling between them: a permitted external vocabulary file a term may be minted from (`terms.catalogue`, whose value is the file path), and the list of active parameters up to a version that a reading is made against (`source_scans.mode`, `catalogue_version`).
- **Authority:** DDL of `terms` and `source_scans`; `scripts/db.py:9417`, `:2443`.
- **Not:** the base stage's registries in general — `.claude/skills/run-pipeline/SKILL.md:62` — say "base vocabularies"; the misuse-vector list — `schemas/adversarial_use.py:6`.
- **Status:** OWNER DECISION NEEDED

### claim_type
- **Means:** Two columns of that name with different vocabularies: the kind of figure an extraction holds, and the kind of claim a reasoning-document citation makes.
- **Authority:** CHECKs on `source_value_extractions.claim_type` and `reasoning_doc_citations.claim_type`.
- **Not:** the ruled "category of judgment item" — owner 2026-08-27 — adjacent, not the same; `spec_value_probes.claim_type` — DR-2026-05-10 — table absent.
- **Status:** DERIVED

### coverage
- **Means:** What the logged searches reach, derived by the `v_coverage_*` views (by branch, jurisdiction, language, lens, parameter, priority).
- **Authority:** The `v_coverage_*` views; PS:4344 (correction 2026-09-28).
- **Not:** the frozen grid table `search_coverage` — PS:4341 — absent from the schema; a source being covered — see **covered**. `v_coverage_lens` keeps its name (thirteenth entry, ACTION 3).
- **Status:** DERIVED

### current_session
- **Means:** The Claude chat session running now, named by `scratchpad/CURRENT` as a database session stem.
- **Authority:** `CLAUDE.md` §7; seventh entry.
- **Not:** the function `current_session()` — `scripts/run_checks.py:197` — returns the `LATEST` continuity pointer (the previous session); `session_pointer: LATEST-RESEARCH` — `governance/check-registry.yaml:418` — the previous research session.
- **Status:** RULED

### deferred
- **Means:** Depends on the column: a search deliberately not run (`search_executions.deferred_reason`, R6); a reading owed and not yet done (`reading_deferrals`); a mining or capture pass not run (`evidence_sources` status columns); a decision or conflict deliberately not addressed this pass (status CHECK, D-0161); an adjudication answer (`term_adjudications.outcome`).
- **Authority:** Each column's CHECK; R6 in `governance/research-contract.yaml`.
- **Not:** a findings channel — R6 — findings go in `findings_note`; connection status DEFERRED — `.claude/skills/session-consolidator/SKILL.md:60` — the CHECK has `CONSUMED-DEFERRED`; a search-log disposition — `.claude/skills/multilingual-research/SKILL.md:331` — retired.
- **Status:** DERIVED

### domain
- **Means:** A column: on `terms`, a class a term is filed under; on `conflicts`, a skill's prose label for the parameter; `DOMAIN` as an `alias_type`. Neither `terms.domain` nor `conflicts.domain` has a CHECK.
- **Authority:** DDL of `terms`, `conflicts`, `term_aliases`; `dbcore.NON_QUANTITY_DOMAINS`.
- **Not:** the owner's category — first entry, reading 2 [ASSUMPTION], OD-69 — unratified, see **category**.
- **Status:** OWNER DECISION NEEDED (held with T-135, PS:7764)

### icf_code
- **Means:** A column holding a real ICF code, a foreign key into `base_icf` on every table that carries it; one of the three disability-lens columns where it attaches a row to a group.
- **Authority:** FKs to `base_icf(icf_code)`; migration 081; hierarchy migration 167.
- **Not:** an `AX-*` demand code — pre-081 records — retired; "no registry", "no hierarchy", "b/d only" — `scripts/db.py:2787`, `:11900`, `:1685` — stale help text.
- **Status:** DERIVED

### jurisdiction code
- **Means:** A code in `base_jurisdictions`, the FK target of jurisdiction columns: upper case, UK not GB; `ISO` is an ISO-published standard and `INT` a work spanning jurisdictions without being one.
- **Authority:** CHECK and FKs of `base_jurisdictions`; PS:3698 ("UK, never GB"); PS:3706-3707 (owner 2026-09-18).
- **Not:** GB as an example — `scripts/db.py:1857` — the CHECK refuses it; `MULTI` — `economics_entries.jurisdiction` comment, no FK — say `INT`; a register label (`colloquial`) in `term_aliases.jurisdiction` — PS:3718-3720 — left for a ruling (section 7); the jurisdiction set as a fixed number — `schemas/enums.py:10`, `governance/legal-regulatory.md:83` — derive it from `v_research_scope`.
- **Status:** RULED (the codes); DERIVED (the columns)

### kind
- **Means:** In the check registry, the path class that selects checks for a diff; in a table, a typed sort of row whose vocabulary is that column's CHECK.
- **Authority:** `kinds:` in `governance/check-registry.yaml`; `kind:` in `governance/pipeline-contract.yaml`; CHECKs on `base_jurisdictions.kind`, `term_relations.kind` and the `*_kind` columns.
- **Not:** a registry kind used as a column value, or the reverse — say which file or table; a check-level kind absent from `kinds:` — `governance/check-registry.yaml:508` — it selects nothing.
- **Status:** DERIVED

### language code
- **Means:** An ISO 639-1 code; stored case differs by table.
- **Authority:** DDL of `observed_terms`, `term_aliases`, `lang_jur_map`; migration `132_language_fold`; `scripts/db.py:8787`.
- **Not:** "always upper case" — `scripts/db.py:3275` — true of that argument only; compare case-folded.
- **Status:** DERIVED

### match_grade and value_match
- **Means:** Grades of how directly a source matches: `evidence_population_match.match_grade` for the group served; `reasoning_doc_citations.value_match` and `claim_match` for value and claim. Shared words (EXACT, PARTIAL) are different scales.
- **Authority:** CHECKs on those columns; `governance/evidence-architecture.md:86`.
- **Not:** a PROXY grade read as a proxy inference — `specifications.rests_on_proxy_inference` (see **proxy**); "grade" for a shown value's marker — PS:7320 — say "marker".
- **Status:** DERIVED

### outcome
- **Means:** A column holding the result of one act (a supersession check, a gap-mining pass, a term adjudication, a decision).
- **Authority:** CHECKs on `supersession_check.outcome`, `gap_mining.outcome`, `term_adjudications.outcome`; `decisions.outcome` is free text with no CHECK.
- **Not:** an outcome measure in "parameter × population × outcome" — DR-2026-05-24 — say "outcome measure".
- **Status:** DERIVED

### owed
- **Means:** Depends on the view: a language-by-jurisdiction the research scope requires (`v_research_scope`), or a source-by-parameter reading not yet done (`v_reading_owed`).
- **Authority:** Both views; OR-8 for research scope.
- **Not:** `v_research_scope` as "the ONE home" of owed — its own comment — a second view holds the reading sense; say "pair owed" or "reading owed".
- **Status:** DERIVED

### pending
- **Means:** Depends on the column. On `specifications.state`, a state of a parameter-by-disability-lens: nothing yet states a value (a grey-only basis stays here), and no row is stored for it. On `identity_need_icf.state`, a triple proposed and awaiting the owner's review. Elsewhere: work not yet run (`evidence_sources.citation_mining_status`, `data_capture_status`); a supersession check that could not finish (`supersession_check.outcome`); an unapplied connection (`connections.status`).
- **Authority:** Each column's CHECK; OD-08 ("Delegated resolution 2026-11-12 — OD-08 what an absent cell means", PS:5503); `governance/tier-system.md` §8; `.claude/skills/supersession-audit/SKILL.md:33` for "terminal".
- **Not:** a search-log disposition — `.claude/skills/multilingual-research/SKILL.md:330` — retired; a stored pending determination row — OD-08 — not written although the CHECK admits it; ratification "PENDING" in prose — say "awaiting ratification"; `pending_assessment` — a `convergence_assessment.status` value, not this; `[UNVERIFIED-PENDING]`, "CHECK: pending" — say what is pending.
- **Status:** DERIVED

### provisional
- **Means:** On `specifications.state`, a state of a parameter-by-disability-lens: computed, rich enough for a qualified answer but below `stated`. On `identity_need_icf.state`, a triple the owner accepted with a review note.
- **Authority:** OD-10 ("Owner answers 2026-11-12 (second set) — …"); `specifications.state` and `identity_need_icf.state` CHECKs; tenth and thirteenth entries.
- **Not:** a re-read owed — a reading's own status (OD-10); "a stage" — PS:4854, `.claude/skills/run-pipeline/SKILL.md:439` — a state, not a stage; Co-1-only synthesis — `governance/pre-stage-a-decisions.md:69` — superseded (Co-1 alone can be `stated`); `slugs.status` PROVISIONAL, a retired decision status (now PROPOSED), document and link statuses — see **status**.
- **Status:** DERIVED

### ref_id
- **Means:** The global source identifier, minted by `dbcore.next_ref_id(conn)` over the union of every table holding one.
- **Authority:** `CLAUDE.md` §4; `scripts/dbcore.py` `def next_ref_id`.
- **Not:** `citation_mining.global_ref_id` — the same value under another name; `local_ref_id` — the per-slug label — `.claude/skills/citation-miner/SKILL.md:299`; a `Co1-NN` id — `schemas/evidence_source.py:89` — never minted; a positional `[REF:{slug}:{NN}]` endnote — retired.
- **Status:** DERIVED

### reviewed
- **Means:** A value meaning a person checked the row: on `source_value_extractions.extraction_status`, an extraction; on `translations.status`, an English rendering (with reviewer and date, `CLAUDE.md` item 2); on `identity_need_icf`, `reviewed_at` set by the owner's review.
- **Authority:** The CHECKs and DDL of those tables.
- **Not:** `verified` — section 3; a historical `review_status` — `architecture/schema-spec.md:326` — retired design.
- **Status:** DERIVED

### role
- **Means:** A column naming the part a row plays in a link (a language's role for a jurisdiction, a source's role in a specification or a convergence, an author's role). Its vocabulary is that column's CHECK; `evidence_source_authors.role` has none.
- **Authority:** CHECKs on `lang_jur_map.role`, `specification_source_links.role`, `specification_extraction_links.role`, `convergence_sources.role`; `figure_role` and `input_role` are separate columns.
- **Not:** the reader role (person with disability, advocate, architect and the rest) — first entry, reading 4; thirteenth entry — that is a **reader-lens**, stored in no `role` column; population applicability — `architecture/d0139-amendment-1.md:205` — retired design.
- **Status:** DERIVED

### scope
- **Means:** Depends on the column: `evidence_sources.scope` is the study-design control value that, with the evidence type, derives the tier; `source_scans.text_scope` is how much of a source a reading covered; `lang_jur_map.scope_status` and `v_research_scope` hold the research scope (which language-by-jurisdiction combinations are owed); `search_executions.target_scope` is what a search sought.
- **Authority:** The CHECKs in those tables; `schemas/tier_derivation.py`; OD-04 ("Owner answers 2026-11-12 — OD-04 (research scope) …"), OD-112 for research scope.
- **Not:** "in scope" meaning not superseded — `v_scan_ledger` — say "not superseded"; "out-of-scope" as a processing block — say "outside the corpus"; a source's claimed coverage written into `evidence_sources.scope` — breaks tier derivation; `ALL` as a "scope marker" — see **ALL**; unqualified "in scope" — say "research scope", "text scope" or "design-control scope".
- **Status:** DERIVED

### source
- **Means:** In evidence prose, an admitted document: one `evidence_sources` row carrying its reference ID. A place to look for evidence is a research target, not a source.
- **Authority:** D-0172 (`base_sources` is a registry of research targets, neither evidence nor research); D-0168 (the evidence item is the source).
- **Not:** `base_sources` — a ruled target registry with no table today — say "research target"; `source_locators` — the clue store — say "lead"; `source_type` versus `evidence_type` versus `co1_source_type` — three columns, name the one meant; `standard_evidence_based`, `national_framework` — `governance/pre-stage-a-decisions.md:42` — retired spellings.
- **Status:** RULED

### state
- **Means:** A column holding a row's evidential or review state. On `specifications` it is the state of a parameter-by-disability-lens; on `identity_need_icf` it is the owner's review state of an identity-need-ICF triple, in the same four words with different meanings.
- **Authority:** The CHECKs on `specifications.state` and `identity_need_icf.state`; tenth entry, reading 3 [ASSUMPTION: the owner did not touch the states]; thirteenth entry; migration 165 header for the triple.
- **Not:** "cell state" — `CLAUDE.md:371`, `governance/mission-and-epistemics.md`, `governance/tier-system.md:105` — say "state of a parameter-by-disability-lens"; `pending` on a triple read as "nothing states a value" — say "proposed, awaiting the owner's review"; "provisional is a stage" — `.claude/skills/run-pipeline/SKILL.md:439` — a state is not a stage; "State:" meaning covered — `.claude/skills/run-pipeline/SKILL.md:437` — say "covered"; a coded status value — `governance/pipeline-operations.md:102` — say "status value"; launch state, collaborator state — `governance/time-model.md`, `governance/co1-operational.md` — say "launch status".
- **Status:** DERIVED

### stated
- **Means:** On `specifications.state`, a state of a parameter-by-disability-lens: the evidence is sufficient for the answer shown. On `identity_need_icf.state`, a triple the owner accepted.
- **Authority:** `specifications.state` and `identity_need_icf.state` CHECKs; `CLAUDE.md` §6; tenth and thirteenth entries.
- **Not:** how explicitly a source names a referent — `extraction_relations.stated` (its own CHECK); `STATED-ABSENT` — `v_scan_ledger`.
- **Status:** DERIVED

### status
- **Means:** A column holding a row's lifecycle value. Its vocabulary is the CHECK of that table's `status` column and differs by table, in case as well as in words.
- **Authority:** The CHECK on each table's `status`; `dbcore.check_values(conn, table, 'status')`. `gaps.status` is a pattern CHECK (`LIKE 'OPEN%'` / `'CLOSED%'`), which `check_values` cannot list. Decisions and conflicts share one vocabulary (D-0161, D-0163).
- **Not:** gap closure values no CHECK admits — `.claude/skills/session-consolidator/SKILL.md:41`, `skills/adversarial-research_SKILL.md:25`, `governance/project-instructions-v10_14.md:100`, `:146` — say what `gaps` holds; a retired decision word (WITHDRAWN, OPEN, PROVISIONAL as a status) — `governance/retired-vocabulary.yaml:823` — say its successor; a three-value `source_locators` list — `scripts/dbcore.py:1360` — read the CHECK; a document's or DR's **Status:** line — no vocabulary governs it, so say "in force" only with the ruling that makes it so; lower-case "retired" for every table — PS:3545 — `base_taxonomy_identity` says `deprecated`, `source_locators` upper case.
- **Status:** DERIVED

### superseded
- **Means:** Depends on the column, and two senses are opposite: on `evidence_sources.superseded_by_ref_id`, the same work entered twice (a mirror or re-entry); in `supersession_check.outcome`, replaced by better or newer evidence. On decisions, conflicts and research leads, a lifecycle status with a named successor (D-0163).
- **Authority:** DDL of `evidence_sources`, `supersession_check`, `decisions`, `conflicts`, `research_code_leads`; D-0163.
- **Not:** "no supersede design" for determinations — `scripts/assess/assess_cell.py:2646` — stale since migration 083. For a duplicate source say "duplicate of <ref_id>"; for better evidence say "superseded by" with the check row.
- **Status:** DERIVED

### tier_weights
- **Means:** A column of `weighting_profile` that holds audience foregrounding, not tier weights.
- **Authority:** The column's content; PS:3198; weighting is by band ordinals ("Owner ruling 2026-09-13 — the derived-figure weighting function: mean of band ordinals, ROUNDED DOWN").
- **Not:** numeric weights by tier — the name — never compute from it.
- **Status:** DERIVED

### verdict
- **Means:** The judgment an object records, in that object's own vocabulary: an adversarial finding, a determination gate, an attestation.
- **Authority:** CHECKs on `adversarial_findings.verdict`, `determination_gates.verdict`; the `verdict` enum in `schemas/attestation.schema.json`.
- **Not:** a tier verdict on an evidence item — superseded (OD-70) — say "derived tier"; a design claim — PS:7218 — say "claim"; a meta-script's zero-subject token — `architecture/meta-scripts-spec.md:167` — say NOTHING-IN-SCOPE.
- **Status:** DERIVED

---

## 5. Id spaces

Each entry gives the prefix, what it numbers, where its register lives, and its collisions. Ids are not listed.

### [A-Z]-NN, E-##, E-n
- **Means:** A code of this shape met in the corpus is prior-version item content, never a container (index: `_archived/references/part04-item-index.md`). The owner's new scheme is **code** (section 1): it takes no prior letter and is a position, not an identifier, until the website is live.
- **Authority:** `CLAUDE.md` §7; second, third and twelfth entries.
- **Not:** entity type E-01 … — renamed ENT-## (`governance/conceptual-model.md`; DR-2026-07-21 entity-code rename); B1 epistemic requirement E-## — DR-2026-07-21 option-A execution; base-plan decision E1 … — ledger 2026-11-06 (second); render-contract element E0 … and rules E1, E4 — run-pipeline skill; economics evidence tier E-1 … — economics-researcher skill — say "economics tier"; execution-register item E9 — RATIFICATION-RECORD-2026-07-21; access-need codes such as `A-SIZE` — schema — alphabetic, not item codes. Collisions: every `[A-Z]-NN` space with the new scheme.
- **Status:** RULED

### C-n (C7, C07)
- **Means:** No default. Spaces: `run_checks.py --selftest` C1 …; `scripts/tests/test_db_integrity.py` C01 …; the deleted validator `decision_capture.py` C1 … (D-0105); render-contract rules and render-audit checks; UI components C-01 … (`architecture/page-templates.md`); retired validate_db checks; B1 criteria C-n.n; ratification actions; the owner's new item codes (second entry) and prior-version C-NN.
- **Authority:** None.
- **Not:** C7 (selftest, registry basis refs) against C07 (test_db_integrity), one zero apart; C5 in `governance/retired-vocabulary.yaml:196` (test_db_integrity) against selftest C5; decision_capture C9 against selftest C9; C-04 as a new item, a prior item and a component. Say "selftest C7", "test_db_integrity C07".
- **Status:** OWNER DECISION NEEDED

### D-NNNN, D-n, DR
- **Means:** D-NNNN is a decision id in `decisions.decision_id`; a DR is a file `decisions/DR-YYYY-MM-DD-slug.md`; rulings live in the ledger.
- **Authority:** Table `decisions`; `CLAUDE.md` §9.
- **Not:** a decision category D-DOCT … — `decisions.category` CHECK — a category, not an id; workplan data step D-n — 2026-10-23 workplan — say "data step D-2"; catalogue decision D1 … — ledger 2026-10-09; Definition-of-Done line D-27, done-line D-02 — REMEDIATION-WORKPLAN §10; pre-Stage-A D-03 — superseded; lettered D-E, D-A …; doctrine delta id `D-2026-…` — `governance/doctrine-deltas.json`; design series D-NAV, D-TMPL, D-SCHEMA — architecture documents; directive D-1 — 2026-08-20 workplan. Collisions: D-2, D2, D-0002; D-03, D-0003; D-SCHEMA as category and series.
- **Status:** DERIVED

### document-local series (F-n, I-n, B-n, G-n, RC-n, CO-n)
- **Means:** No default; each code is defined only by the document that numbers it (findings, invariants, ratification items, doctrine gaps, remediation classes of DR-2026-09-26, recheck ids of `schemas/doctrine_recheck.py`, change orders).
- **Authority:** None.
- **Not:** cite every such code with its document, e.g. "DR-2026-09-26 F5". Collisions: F5 and F5; I3 and I3; B1 and B1; RC4 and RC-004; CO-0009 and Co-1.
- **Status:** OWNER DECISION NEEDED

### FDR
- **Means:** Functional Deficit Research (`references/fdr/`).
- **Authority:** DR-2026-07-13 H6 rename (`architecture/schema-spec.md:733-734`).
- **Not:** Failure-Demand-Recovery — `architecture/schema-spec.md:730` (module `schemas/failure_demand_recovery.py`, not in the tree), `fdr_scenario` — say it in full; FDA — the functional-deficit-auditor skill (`scripts/db.py:10848`) — say the skill's name.
- **Status:** RULED

### L1–L8, S1–S4
- **Means:** The adversarial review angles: the values of `adversarial_findings.lens`. The space has no ruled name and bare "lens" is not one; until the owner names it, cite "`adversarial_findings.lens` L1".
- **Authority:** CHECK on `adversarial_findings.lens`; thirteenth entry, reading 3 and its [OPEN] (its recommendation, not a ruling, is "adversarial-lens"). The thirteenth entry writes "S1 to S3"; the CHECK holds S1 to S4.
- **Not:** L0–L4 as Layer 0–4 — `architecture/meta-scripts-spec.md` — say "Layer 1"; test ids L01 … — test_db_integrity; S1, S3 in `architecture/page-templates.md` — undefined there; a disability-lens or a reader-lens — never.
- **Status:** DERIVED

### OD-n, OQ-n
- **Means:** No default. The live owner decision register is `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md` §8, answered in the ledger; an older series sits in DR-2026-08-19 §9.
- **Authority:** None picks a default numbering.
- **Not:** DR-2026-08-19 §9 OD-n — mostly spent — say "OD-2 (2026-08-19)"; plan decisions OD-A … OD-G — decided 2026-08-31; OQ-n — DR records. Collisions: OD-2 and OD-02; two OD-10s in `governance/pipeline-contract.yaml` (`:348` and the 2026-11-12 one in the `re_entry` text); OD-17 both pending (`:7`) and ratified (`:396`) in one file.
- **Status:** OWNER DECISION NEEDED

### OR-n, OW-n
- **Means:** Owner prompts of `workplan/2026-10-23-pipeline-resolution-workplan.md` §4, written as prompts in `governance/owner-browser.yaml`; the answers are ledger entries ("Owner rulings 2026-10-29 — OR-1, OR-2, OR-3, OR-5 and OR-6 answered" and its sequels).
- **Authority:** PS:4600, PS:4608.
- **Not:** no colliding space found.
- **Status:** RULED

### P1–P3, P1+P2+P3
- **Means:** No default. Spaces: gap priority (`gaps.priority` CHECK); jurisdiction ranking (ledger 2026-10-30, OD-04); integrity-protocol modes (DR-2026-07-13); pipeline-contract principles P-1 … (DR-2026-07-13); the P1.0 migration (071).
- **Authority:** None for bare P1; `gaps.priority` is DERIVED.
- **Not:** say "gap priority P1", "jurisdiction ranking P1+P2+P3", "integrity mode P1".
- **Status:** OWNER DECISION NEEDED

### PCS
- **Means:** Nothing live: a retired population code with two expansions.
- **Authority:** `scripts/migrations/data_20260913060346_2026-09-13-derivation-handshake.sql:25-34`, `:81` (crosswalked to COM).
- **Not:** post-concussion syndrome or post-COVID syndromes — never file by the string.
- **Status:** RULED

### R-n
- **Means:** No default. Spaces: research-contract rules (`governance/research-contract.yaml`); RULINGS (`workplan/pipeline-state-graph/RULINGS.md`); spec-page render rules (`workplan/2026-10-30-ramp-spec-pages/reports/spec-page-design-requirements-2026-10-29.md`); owner rulings of 2026-08-18 and 2026-08-23 (DR-2026-08-19, DR-2026-08-24); audit items in code comments; schema representations (`architecture/schema-reconciliation.md`); project_rule R-NNNN and room ids R-ENT (architecture specs).
- **Authority:** None.
- **Not:** bare "R17" — `governance/owner-browser.yaml:603` — say "RULINGS R17" or "research-contract R17". Collisions: R5, R6, R7, R8, R11, R17 each name two or more rules.
- **Status:** OWNER DECISION NEEDED

### rule N, §N
- **Means:** Unqualified, a `CLAUDE.md` rule (§2) or section.
- **Authority:** `CLAUDE.md`.
- **Not:** Project Instructions standing rule #N — the highest `governance/project-instructions-v*.md` — say "PI rule #7"; "rule #7 fields" — gap-driven-mining skill — say "the four gap falsification columns"; Standing Rule 2 — `schemas/temporal.py` — say "date-format convention"; earlier `CLAUDE.md` numbering (§2(b), rule 4b) in frozen ledger entries — historical.
- **Status:** RULED

### T1–T6, T-n
- **Means:** An unqualified T1 to T6 is a level of the evidence ladder; register `governance/tier-system.md` §1.
- **Authority:** Ninth entry, ACTION 1.
- **Not:** held tension [Tn] — `governance/held-tensions.md` — say "held tension T3"; task T-n — `workplan/2026-10-23-pipeline-resolution-workplan.md` (glossed in `governance/owner-browser.yaml:120`) — say "task T-3 (2026-10-23)"; task T-NNN — `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md` §3 — say "task T-117"; throughline T-NN — `architecture/d0139-amendment-2.md` — say "throughline"; temporal validator check T-01 … — `governance/time-model.md` — historical; pre-Stage-A decision T-0n — `governance/pre-stage-a-decisions.md` — superseded; workplan throughlines T1–T5 — superseded; "tooling T1" — `governance/stage-map.yaml:71` — say "tooling task"; the probe "T2" — `CLAUDE.md:146` — a command label in a brief; payload labels T0, T1–T7 — DR records. Collisions: Tn as tier, held tension, task and throughline; T-001 and T-01; T-NN matches the item-code pattern.
- **Status:** RULED

---

## 6. Retired tokens

One line each; the register is `governance/retired-vocabulary.yaml`. Read the entry there; it is not restated.

- `audit.yml` — see `governance/retired-vocabulary.yaml` RV-003.
- `UNVERIFIED-1`, `VERIFIED-1`, `VERIFIED-2`, `UNVERIFIED-2`, `VERIFIED-WITH-CORRECTION` — see `governance/retired-vocabulary.yaml` (RV-012 to RV-016).
- `Mode P`, `Mode S`, `MODE-S-ONLY` — see `governance/retired-vocabulary.yaml` (RV-025 and its neighbours).
- `two-marker scheme` — see `governance/retired-vocabulary.yaml` (deferred entry).
- `cross-population` — see `governance/retired-vocabulary.yaml` (deferred entry).
- `E-01` … `E-20` (entity codes) — see `governance/retired-vocabulary.yaml` (deferred entry).
- `[DOCTRINE: sha]` — retired by OD-10 item 4 (2026-08-19); not registered in `governance/retired-vocabulary.yaml`. The attestation field `doctrine_sha` is live.
- `collection` (as a stage) — retired by D-0167 (the stage is `evidence`); not registered in `governance/retired-vocabulary.yaml`.

---

## 7. Owner decisions needed

Each recommendation is the recorder's, not a ruling. Per the eleventh entry, a hyphenated relationship term is proposed first, written `X-by-Y` for a crossing on the model of the owner's "parameter-by-lens"; a new word is proposed only where no relationship is named. Nothing here answers an [OPEN] item. The ledger's own open questions come first.

1. **What orders the items within a category, and who judges it.** Senses: none stated; the twelfth entry makes the number a position and leaves the ordering open. Carriers: PS:9672, PS:9675. Recommendation: name the order by its relationship, "item-in-category order", and, under `CLAUDE.md` rule 8, derive it or name its judge before any code is generated.
2. **Who assigns a category's letter, and how a clash is settled.** Senses: none stated (second entry, second [OPEN]; third entry's [OPEN]). Carriers: PS:9536, PS:9550. Recommendation: a "category-letter" assigned by a named judge and recorded with its warrant; no prior-version letter carries over.
3. **What event counts as the website being "finally live".** Senses: the owner's launch against a deploy of a preview (twelfth entry). Carriers: PS:9675. Recommendation: the owner names the launch event; until then every code is a position.
4. **A name for the adversarial review angles and the render lens.** Senses: the values of `adversarial_findings.lens` (L1–L8, S1–S4); the render lens of the run-pipeline skill; bare "lens" is not a name (thirteenth entry). Carriers: `.claude/agents/antagonist.md:53`, `.claude/skills/run-pipeline/SKILL.md:430`, `:460`; PS:9689. Recommendation: "adversarial-lens" (the entry's own recommendation) for the review angles; for the render, "reader-lens" and "disability-lens" where the skill means those, and the owner's word where it means something else.
5. **Where the content of a provision lives.** Senses: an observed phrase with its quotation (`observed_terms`) against a statement row of its own; an extraction needs a `parameter_id`. Carriers: PS:9596. Recommendation: name a new row by its relationship, "provision-statement", keyed on the provision term and the source, if the owner wants one.
6. **What the determination engine computes for a parameter where its question has no quantity.** Senses: the first entry's second [OPEN], which the sixth entry leaves standing with "a parameter with no quantity" no longer in question. Carriers: PS:9518, PS:9594. Recommendation: ask whether the [OPEN] still has a subject; if not, record it closed.
7. **Design-mode "Tier 0/1/2".** Senses: D-0003 and the skills that use it against Item V's reservation of "Tier N" for the evidence ladder. Carriers: `governance/legal-regulatory.md:53`, `governance/population-taxonomy.md:143`, `governance/evidence-methodology.md:406`, `skills/voice-style_SKILL.md:228`; PS:9635. Recommendation: "design-scale" (the schema's own column, `specifications.design_scale`), with the Mode names for display.
8. **item and element.** Senses: the owner's item (a ramp); OR-14 and OR-14b's element (a ramp whose page derives from its parameters); OD-49's element (a building component); `term_relations.kind` `element has parameter`, `element has provision`. Carriers: PS:4651 (OR-14), PS:612; the first entry's reading 1 [ASSUMPTION]. Recommendation: item is the page subject and element the building-component term; if every item is an element term, name its links "item-by-parameter" and "item-by-provision", otherwise keep `element has …`. Ask whether every item is an element term.
9. **Names for the other crossings once called "cell".** Senses: slug × jurisdiction × language coverage; the base matrix position; a source × parameter reading; identity × need × ICF; the unit a search covers. Carriers: `decisions/DR-2026-07-24-lang-jur-map-roles.md:67`, `.claude/skills/multilingual-research/SKILL.md:60`, `governance/functional-taxonomy.md:400`, PS:5191, `scripts/migrations/142_deferred_acts_standing_by_cell.sql:19`, `scripts/migrations/165_identity_need_icf.sql:12`. Recommendation: "slug-by-jurisdiction-by-language", "concept-by-language-by-jurisdiction-by-form", "source-by-parameter", "identity-by-need-by-ICF" (the table `identity_need_icf` keeps its name); "search-by-target" for the unit a search covers, whose coordinates the `search_executions.deferred_reason` DDL comment ("this cell") does not state.
10. **determination as a noun.** Senses: the computed answer (`CLAUDE.md` §6, owner 2026-09-09; `determination_gates`, `v_determination_provenance`, `v_open_determination_gates`) against "a stage's tools carry the stage's own name" (PS:7226, whose reading as a noun rule is an [ASSUMPTION]). Recommendation: keep "determination" for the computed answer and "specification" for the stage, the table and the umbrella; rename stage tools only if the owner confirms. No relationship is named, so no hyphenated term.
11. **claim, bare, and the sixth entry's "qualitative claim".** Senses: `figure_role = 'claim'`; `claim_type` (two tables); `adversarial_findings.claim_attacked`; Co-1 and T1 claim types; "qualitative claim". Carriers: `governance/evidence-architecture.md:41`, `.claude/skills/run-pipeline/SKILL.md:432`, PS:9599. Recommendation: never write bare "claim" in data-model prose; ask whether "qualitative claim" means an extraction with a qualitative `claim_type` or a provision's statement (item 5).
12. **`<stage>-item` (evidence item, judgment item).** Senses: D-0168 and D-0169 against the owner's item. Carriers: PS:1495 (owner 2026-08-27), `scripts/db.py`. Recommendation: say "source" and "extraction", the nouns D-0168 equates them with; "<stage>-item" relates the wrong thing now that "item" is the page subject.
13. **anchor (the mining sense).** Senses: evidence grounding a determination against a confirmed source that citation mining or a supersession check starts from. Carriers: `.claude/skills/run-pipeline/SKILL.md:143`, `scripts/db.py:1753`, `supersession_check.anchor_tier`. Recommendation: keep "anchor" for grounding; call the seed "citation-mining-source" and "supersession-check-source"; no column renamed.
14. **floor (as a figure).** Senses: the owner's "best, most common and floor" (read by the recorder as the code floor); the owner's later "minimum"; a source's lower-bound claim. Carriers: PS:6761, `governance/mission-and-epistemics.md:46`, `:66`, `governance/owner-browser.yaml:356`, `:779`. Recommendation: "minimum" for the figure; "source-lower-bound" for a source's `>=` statement; "floor" only in compounds that name their thing.
15. **The code stratum of the minimum.** Senses: T6 only (PS:6947); T4 to T6 (PS:6976); T4 as the "code side" (PS:8791, OD-94 referred); `evidence_type = 'code'` (PS:9383); `tier >= 4` (PS:9229). Recommendation: "code-stratum minimum", its membership fixed once in `governance/tier-system.md` by owner answer; until then a query states which set it uses.
16. **grey (which stored fact).** Senses: `evidence_type = 'grey'` (T3 only), `source_type = 'grey'`, `grey_flag`, `metadata_quality = 'GREY'`; tier-system §5 says "grey (any tier)". Recommendation: the owner names one column as the warning-sign trigger, read as "grey-basis" from that column only.
17. **unverified (OD-99).** Senses: could not be retrieved (owner 2026-11-14) against retrieved but identity or edition unconfirmed. Carriers: PS:8846. Recommendation: answer OD-99; if both take the warning sign, keep "unverified"; if only the first, call the second "edition-unconfirmed".
18. **evidence (where admission sits).** Senses: `CLAUDE.md` §3 (evidence holds what was admitted) against the owner's 2026-11-28 statement that judgment determines admissibility. Carriers: `CLAUDE.md:256`, PS:9107-9109. Recommendation: the owner says which stage admits; name the two acts "evidence-recording" and "judgment-admission".
19. **independent.** Senses: root independence; the ICCT verdict; an independent adversarial pass (OQ-1 open); the review angle `L3-independence`; a use-mode. Carriers: `governance/functional-taxonomy.md:349`. Recommendation: "root-independent", "variable-independent", "model-independent pass".
20. **catalogue.** Senses: a permitted external vocabulary file (`terms.catalogue`) against the active parameter list a reading is made against (`source_scans.mode`, `catalogue_version`). Carriers: `scripts/db.py:9417`, `:2443`, `.claude/skills/run-pipeline/SKILL.md:62`. Recommendation: "parameter-list" for the reading sense in prose; keep "catalogue" for the vocabulary file; no column renamed.
21. **tombstone.** Senses: a duplicate source (`scripts/db.py:13512`), a retired lead (`scripts/db.py:4824`), an empty kept table (migrations 062, 063), a never-reissued identifier (migration 082). Recommendation: no relationship is named, so no hyphenated term; retire the metaphor for "superseded source", "retired lead", "retired identifier".
22. **`colloquial` in `term_aliases.jurisdiction`.** Senses: a register label stored in a jurisdiction column. Carriers: PS:3718-3720. Recommendation: give the label its own column (one value per cell, owner 2026-11-06), named "alias-register"; the jurisdiction column holds only `base_jurisdictions` codes.
23. **domain and category.** Senses: `terms.domain` holds both topic areas and concept kinds refused as parameters; the first entry reads the owner's category as `terms.domain` only as an [ASSUMPTION]; T-135 is held. Carriers: PS:7746, PS:7764, `dbcore.NON_QUANTITY_DOMAINS`. Recommendation: ask the owner to confirm or refuse reading 2 with T-135; until then "domain" names the column and "category" only the owner's sense.
24. **enforcement level.** Senses: the v2.3 1–5 spectrum; DR-2026-05-09 (level 3 a pre-commit hook); DR-2026-07-25 (level 3 non-blocking CI); the contract's `enforcement_level`. Carriers: `governance/pipeline-contract.yaml:10`, `schemas/pipeline_contract.py:68`, `governance/check-registry.yaml:797`. Recommendation: the registry `level:` alone names enforcement; where the spectrum is meant, write "enforcement-spectrum level N (architecture v2.3)".
25. **mining.** Senses: citation mining executed; extraction; gap-driven mining. Carriers: `governance/research-contract.yaml:316`, `governance/pipeline-operations.md:12`. Recommendation: never bare; "citation-mining", "gap-mining", and "extraction" for reading figures.
26. **register.** Senses: owner decision register, retired-vocabulary register, decision register (archived), base concept register, audience voice, prose voice, linguistic register. Carriers: `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md`, `governance/retired-vocabulary.yaml`, `governance/evidence-architecture.md`. Recommendation: never bare; "owner-decision register", "retired-vocabulary register", and "voice" for the prose sense.
27. **pair.** Senses: a language and a jurisdiction; a source and a parameter; a jurisdiction and a standard; two parameters; an evidence type and a scope; an identity and a need. Carriers: run-pipeline, jurisdiction-tracker and connection-discovery skills; `schemas/tier_derivation.py`; OD-73. Recommendation: "language-by-jurisdiction", "source-by-parameter", "jurisdiction-by-standard", "parameter-by-parameter", "evidence_type-by-scope", "identity-by-need"; drop bare "pair".
28. **profile.** Senses: identity codes under the retired Layer 2; one person's axis values (superseded); audience emphasis (`weighting_profile`); evidence make-up. Carriers: `governance/functional-taxonomy.md:209`, `governance/evidence-architecture.md:180`, `governance/evidence-methodology.md:158`. Recommendation: "audience-weighting" for the `weighting_profile` sense and "parameter-by-disability-lens evidence make-up" for the last; retire bare "profile".
29. **freshness window.** Senses: Co-1 re-verification at five years against seven. Carriers: `governance/time-model.md:117`, `governance/legal-regulatory.md:57`. Recommendation: the owner picks one figure and the other file points at the one that holds it (rule 5); no new word.
30. **umbrella.** Senses: `CLAUDE.md` §6 "never population umbrellas"; the 2026-11-21 reading ([ASSUMPTION]) that a need may be keyed on an umbrella identity beside its members; the ICF block; the umbrella of specifications. Carriers: `CLAUDE.md:376-377`, PS:8285. Recommendation: the owner says whether the §6 ban covers umbrella-identity rows; name the allowed case "umbrella-by-member" keying and the ICF sense "ICF block".
31. **OD-n.** Senses: the DR-2026-08-19 §9 series; OD-A … OD-G; the 2026-11-12 register. Carriers: `governance/pipeline-contract.yaml:7`, `:179`, `:348`, `:396`. Recommendation: the REMEDIATION-WORKPLAN §8 register is the default; cite an older one as "OD-n (2026-08-19)".
32. **R-n.** Senses: at least eight registers. Carriers: `governance/owner-browser.yaml:603`, `schemas/tier_derivation.py:7`, `schemas/evidence_state.py:11`. Recommendation: no bare R-n; cite "research-contract R17", "RULINGS R17", "render-rule R17".
33. **C-n.** Senses: selftest, test_db_integrity, decision_capture, render contract, components, criteria, new item codes. Carriers: `governance/pipeline-operations.md:116`, `governance/retired-vocabulary.yaml:196`, `CLAUDE.md:110`. Recommendation: cite "selftest C7", "test_db_integrity C07", "decision_capture C9"; reserve bare `X-NN` for the owner's new item codes once the scheme is built.
34. **P1–P3.** Senses: gap priority, jurisdiction ranking, integrity mode, contract principle, the P1.0 migration. Recommendation: "gap-priority P1", "jurisdiction-ranking P1+P2+P3", "integrity-mode P1".
35. **Document-local series (F-, I-, B-, G-, RC-, CO-).** Senses: each document's own numbering. Recommendation: cite with the document ("DR-2026-09-26 F5"); no new word.
