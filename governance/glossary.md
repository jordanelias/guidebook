# Glossary

Status: DRAFT, not ratified.

**Read with** `governance/owner-rulings-guide.md`: this file fixes what a word means; that guide records what the owner has ruled, by question type. Neither redefines the other.

**What it rests on.** The owner entries of 2026-12-07 at the end of `references/project-standards.md`, in order, the later refining the earlier: "Owner statement 2026-12-07 — how the owner uses page, item, category, specifications, lens, approach and parameter" (the first entry); "Owner statement 2026-12-07 (second) — each category carries a letter and each item a number within it, so that a ramp can be C-04"; "Owner statements 2026-12-07 (third) — the item-code scheme takes no letters from the prior version"; "Owner statement 2026-12-07 (fourth) — the worked example is the standing usage"; "Owner statement 2026-12-07 (fifth) — the example supersedes all"; "Owner statement 2026-12-07 (sixth) — parameter is quantitative; provision is qualitative or spatial; an item page says how to execute the item"; "Owner statement 2026-12-07 (seventh) — a session is a Claude chat session"; "Owner statement 2026-12-07 (eighth) — a cell is the intersection of a column and a row in a table"; "Owner statement 2026-12-07 (ninth) — a tier is a level in a hierarchy, typically the evidence tier"; "Owner statement 2026-12-07 (tenth) — the parameter-by-lens unit is called by its relationship"; "Owner statement 2026-12-07 (eleventh) — name a relationship by a hyphenated term, not a new word"; "Owner statement 2026-12-07 (twelfth) — an item's number is its position in its category, and is not permanent until the website is live"; "Owner statement 2026-12-07 (thirteenth) — reader-lens and disability-lens"; and, after them, "Owner statement 2026-12-09 — a provision's content is evidence; add a column if need be" (the entry of 2026-12-09). Below, "the first entry" onward name them. In every one of them the owner's quoted words are the ruling; the numbered readings are the recorder's and unratified, and every [OPEN] and [ASSUMPTION] stays open.

**What the fifth entry says, and what this file is.** The fifth entry's ACTION (1): "The first four entries of this date win. Do not weigh them against the older record." Its reading 2 (the recorder's): the glossary built from the sweep "names each superseded sense and the record that holds it. The glossary is the backpointer." This file is that backpointer. It wins over nothing: where it and the owner's words differ, the owner's words win, and where it states a reading it says so. A file using a word in a superseded sense is listed under **Not** with where it lives; it is not edited from here. For process and rules, read `CLAUDE.md`; this file holds words only.

**Authority order** (sweep brief): a later owner statement over an earlier, without exception, the owner entries of 2026-12-07 included; within the entries of that date, the fifth entry's order; the live schema (a `CHECK` list is a vocabulary); `CLAUDE.md`; everything else. A delegated resolution is cited as "delegated resolution OD-n" with its ledger status, a decision record as a decision record, and "Unification 2026-11-14 — best, most common, minimum; showing and grading" as not the owner's words (it says so of itself, PS:7867).

**Status words.**
- **RULED** — the owner's quoted words or an owner ruling fix the sense: an owner statement, answer, ruling or ratification in the ledger, a `decisions` row the owner decided, or a decision record the owner directed or ratified. A delegated resolution counts only where the owner ratified it, and is cited as one. The authority is cited.
- **RULED (reading unratified)** — the sense follows the recorder's reading of the owner's words, not the words alone.
- **DERIVED** — an object the machine reads and enforces fixes it: a table, column, `CHECK`, foreign key or view of `data/guidebook.db`, or a registry, schema file or constant that a script or check enforces. The object is cited.
- **CLAUDE.md** — only `CLAUDE.md` (authority 4) fixes it; no owner ruling, ledger entry, decision record or enforced object does.
- **OWNER DECISION NEEDED** — live senses stand and no authority picks one; section 7 carries the question.
A Status may add the standing of one part (`; the columns: DERIVED`) and, once, `; open: section 7 item(s) N` naming every section 7 item that names the entry. Every OWNER DECISION NEEDED entry, every open part and every live sense marked "no ruled replacement" has such an item.

**Sweep.** 2026-12-07, session `session_2026-12-07-glossary-conflicting-terms-sweep`. Evidence: the slice reports and the merge files `merge-F1.md` to `merge-F4.md` in `scratchpad/session_2026-12-07-glossary-conflicting-terms-sweep/sweep/` (Part 1 of each is the register, with every sense, slice and `file:line`); what assembly and the repairs changed: `ASSEMBLY-NOTES.md` in the same folder.

**The cut.** An entry is written for every token with two or more live senses of medium or high risk, every token the owner named, every id space found on the live surface, and a one-line pointer for each retired token. Low-risk tokens (one live sense, or ordinary English) stay in the merge files' registers only.

**Conventions.** `PS:N` is `references/project-standards.md` line N. Citations were read against schema version 169 on 2026-12-07 (a `file:N` into a file the pull request that added this file also edited is given at its merge commit 8120a5f, remapped from the parent; a `PS:N` is a line of `references/project-standards.md` at 8120a5f), and those naming migration 170 (in **provision**, **claim** and **extraction**) against 170 on 2026-12-09; re-check before relying on a line number or on a statement that a table holds no rows: both drift, and no check reads them. Enum values and column lists are not typed; each is given as the query that derives it. A column with a `CHECK` gives its vocabulary through `python3 -c "import sqlite3,sys;sys.path.insert(0,'scripts');import dbcore;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);print(sorted(dbcore.check_values(c,'<table>','<column>')))"`. Columns with no `CHECK` return an empty set there: `evidence_sources.evidence_type` (its values and their tiers live in `schemas/tier_derivation.py`, `derive_tier`) and `terms.domain` (its values live only in the rows, `select domain, count(*) from terms group by 1`, and in `dbcore.NON_QUANTITY_DOMAINS`). The columns of a name: `select m.name||'.'||p.name from sqlite_master m join pragma_table_info(m.name) p where m.type='table' and p.name like '<pattern>'`. Tables and views with no rows, which an entry marks "empty on 2026-12-07" (so what they do with a row is unproven): `python3 -c "import sqlite3;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);print([n for (n,) in c.execute(\"select name from sqlite_master where type in ('table','view')\") if c.execute('select count(*) from \"%s\"'%n).fetchone()[0]==0])"`. "Live surface" means the tracked files outside `_archived/`, `versions/`, `audits/`, `transcripts/`, `sessions/`, `scratchpad/` and this file. A **Not** line names a stale sense and where it lives; it names a word to use instead only where the owner ruled that word, or the word is used in that sense on the live surface (the carrier is cited), or the word is a schema object's own name. Otherwise it says "no ruled replacement", and section 7 carries the naming question. A recommendation is the recorder's and sits in section 7 only.

**Counts** (re-run; no figure is typed here):
- entries in all: `grep -c '^### ' governance/glossary.md`
- entries per section: `awk '/^## /{s=$0} /^### /{n[s]++} END{for(k in n) print n[k]"\t"k}' governance/glossary.md`
- entries by status word: `grep -oE '^- \*\*Status:\*\* (RULED \(reading unratified\)|RULED|DERIVED|CLAUDE\.md|OWNER DECISION NEEDED)' governance/glossary.md | sort | uniq -c`
- entries whose whole status is OWNER DECISION NEEDED: `grep -c '^- \*\*Status:\*\* OWNER DECISION NEEDED' governance/glossary.md`
- entries with an open item in section 7 (whole or part): `grep -c '^- \*\*Status:\*\*.*section 7 item' governance/glossary.md`
- items in section 7: `sed -n '/^## 7\./,$p' governance/glossary.md | grep -cE '^[0-9]+\. \*\*'`
- Status and section 7 agree both ways, and every entry stating an open question points at an item: `python3 scratchpad/session_2026-12-07-glossary-conflicting-terms-sweep/sweep/agree_check.py` (prints nothing under each heading when they agree).

---

## 1. The owner's example words

### page
- **Means:** A page of the website about one item: "the website has a page on ramps"; "each item just needs to discuss how to execute the item whether it be a quantitative method or a spatial strategy or whatever the hell". The owner also said on 2026-10-30 "specification in book and item pages now are the same idea" (PS:4827); its continuation, "in that it tells you the correct way to design something", is overridden by the owner's later statement that the project "does not claim with own authority that something is the correct way to design but instead simply showcases the best/ideal value/approach/datum for the parameter in whatever context it's in" (PS:6837, owner 2026-11-14), and a determination is not "the project deciding how to design" (ACTION, PS:7222). See **specification and determination**.
- **Authority:** First entry; sixth entry; "Owner rulings 2026-10-30 — best practice, the specification page and rendering (from the ramp-slope session)" (PS:4827), as limited by PS:6837 (2026-11-14).
- **Not:** a page of a source — the column `term_aliases.source_page` — name the column; a section or facet of the spec page — `architecture/navigation-modes.md`, `architecture/page-templates.md` — no ruled replacement; the ramp test page — "Treat this ramp specification draft as provisional only" (PS:9483) — no ruled replacement; "it tells you the correct way to design something" (PS:4827) — superseded by PS:6837 as to what a page claims.
- **Status:** RULED; open: section 7 item 51

### item
- **Means:** The thing a page is about: "ramps are an item that can be found under the circulation category"; its page says "how to execute the item". It carries a code (see **code**). That an item is the conceptual model's Item and OR-14's element, and is never a container findings are filed into, is the recorder's reading (first entry reading 1, second entry reading 2, both [ASSUMPTION]).
- **Authority:** First, fourth, sixth and twelfth entries (the owner's words); `CLAUDE.md` §6 (`items` is a render aggregate derived from specifications; no `items` table exists).
- **Not:** the prior-version Part-4 item and its layer — `CLAUDE.md` §7, `_archived/references/part04-item-index.md` — retired; `<stage>-item` (evidence-item, judgment-item) — the owner's ruling of 2026-08-27 (PS:1495), decided in D-0168 and D-0169, both ACTIVE — whether the 2026-12-07 example supersedes it is the fifth entry's reading 1 [ASSUMPTION], open; a physical product — `architecture/schema-spec.md:651` — historical; a list entry (approval item, gap item) — ordinary English.
- **Status:** RULED; open: section 7 items 7, 11

### category
- **Means:** What an item sits under: "ramps are an item that can be found under the circulation category"; "each specification category can have a label". In the code scheme the label and the item's number make the code. No table or column holds a category of an item. That the label is one letter (second entry reading 1) and that the category is `terms.domain` (first entry reading 2) are the recorder's readings, unratified.
- **Authority:** First, second, third and twelfth entries (the owner's words). OD-69: the owner's earlier words "the overall class of a parameter eg circulation for all the ones that deal with ramps and stairs and corridors and doors etc." (PS:7739); its resolution "a concept's topic area; the list is not fixed; held as rows extended by data with a warrant" was RESOLVED UNDER DELEGATION and confirmed (PS:8016-8018) in "Owner ratification 2026-11-19 — the third adjudication's resolutions are appended and ratified (OD-17, OD-46 to OD-48, OD-51, OD-52, OD-54, OD-62, OD-67, OD-69, OD-71's residue, OD-72, and the stack's design questions)" ("Sure, append. Ratify all.", PS:7976). The 2026-11-17 owner words put the category over parameters, and so do the owner's words of 2026-11-28 ("this is why we have categories for parameters too", "Owner statements 2026-11-28 (third) — domains connect to groups automatically; evidence is not refused for lacking a classification", PS:9091; "accessible design domains under which parameters are categorized", "Owner statement 2026-11-28 (fourth) — the chain from scope to groups to domains", PS:9102); the 2026-12-07 example puts it over items. That conflict is not answered here.
- **Not:** a prior-version item-code letter — `architecture/schema-reconciliation.md:50`, `decisions/DR-2026-07-20-intra-category-cross-test.md:40` — retired, no old letter carries over (third entry); a named cluster of parameters — `.claude/skills/connection-discovery/SKILL.md:49` ("'category' is now a named cluster of parameters") — that file's own word is "cluster"; the columns named `category` (derive them with the Conventions query, pattern `category`; each has its own `CHECK` or none) — write `<table>.category`, never bare; `terms.domain` — see **domain**.
- **Status:** RULED; the columns: DERIVED; open: section 7 items 2, 22

### specifications (the umbrella)
- **Means:** The owner's umbrella over categories and items: "the items and categories are under the umbrella of specifications". That it names a section or body of the book is the first entry's reading 3 [ASSUMPTION].
- **Authority:** First and fourth entries; tenth entry, reading 2.
- **Not:** the specification stage and the table `specifications` — see **specification and determination** — write "the specification stage" or "`specifications`"; the ICF "classification umbrellas" and umbrella identities — see **umbrella**.
- **Status:** RULED

### reader-lens
- **Means:** "reader-lens for who is reading": the lenses "for navigating the page: person with disability, advocate, architect, etc." Stored in no column.
- **Authority:** Thirteenth entry; first entry; "Owner statements 2026-12-02 and 2026-12-04 — the ramp render pilot (a test case): softer contrast, curation, roles and scales as page organisers, precedent reuse, colour chips, nothing computed before specification" ("Advocate is a reader role.").
- **Not:** bare "lens" — see **lens**; "audience lens" — the owner's word of 2026-10-30 (PS:4841), which the thirteenth entry renames; still written in `.claude/skills/run-pipeline/SKILL.md:434`, `architecture/page-templates.md:49`, `:98`, `:119` — write "reader-lens"; a `role` column — see **role**.
- **Status:** RULED; which roles beyond the owner's list: OWNER DECISION NEEDED, open: section 7 item 35

### disability-lens
- **Means:** "disability-lens for identity/access needs/icf". In the schema, the columns `identity_code`, `icf_code` and `needs_code`, carried by every table that attaches a determination or extraction to a group of disabled people; how many must be stated is the `specifications` CHECK (read it with `select sql from sqlite_master where name='specifications'`). The columns and the `*_lens_*` tables keep their names (thirteenth entry ACTION 3).
- **Authority:** Thirteenth entry; owner ruling 2026-08-28 (`CLAUDE.md` §6), relaxed by D-0182 (ACTIVE, decided by the owner); "Owner instruction 2026-11-16 — the medical taxonomy, the medical maps and the medical codes are deleted"; D-0184 (ACTIVE, decided by a session: the lens is a column, not a traversal); schema `specifications`, `extraction_lens_links`.
- **Not:** "approach" for these — first entry ("different approaches for processing the information") — replaced by "disability-lens" (thirteenth entry); "lens column(s)" in prose — `CLAUDE.md:390`, `scripts/dbcore.py:1456` — write "disability-lens" or name the column; lens columns with `medical_code` — `governance/retired-vocabulary.yaml:175-176`, `architecture/conformance-schema-findings.md:116`, `architecture/meta-scripts-spec.md:39`, `scripts/db.py:12044` — superseded (migration 138); exactly one lens per row — the 2026-08-28 ruling's CHECK as first built — superseded by D-0182; "disability lens (population, ICF, access needs)" — the owner's words of 2026-10-30 (PS:4841), whose "population" the 2026-08-28 ruling had retired; still written in `.claude/skills/run-pipeline/SKILL.md:434` — write "identity" (see **population**); "all three modes" — the owner ruling of 2026-08-25 (PS:1235-1237), which the thirteenth entry renames — write "disability-lens"; "models for discussing disability" — the owner's OR-1 note of 2026-10-29 (PS:4614) — write "disability-lens"; `adversarial_findings.lens` — a different column, see **lens**.
- **Status:** RULED; the columns: DERIVED

### parameter
- **Means:** "you can reserve the term parameter for quantitative so long as we ensure that the term provision is being used for qualitative/spatial?" (the sixth entry, PS:9604, ending in a question mark; read as a condition the owner sets, the recorder's [ASSUMPTION], PS:9609): a measured quantity with a kind (a ramp's slope), held in `base_parameters`, whose row points at its name in `terms`. The column `base_parameters.quantity_kind` is NULL on some active rows (`select status, quantity_kind is null, count(*) from base_parameters group by 1,2`), so the kind is not recorded for every parameter.
- **Authority:** Sixth entry (withdrawing the first entry's reading 6); delegated resolution OD-24 ("Delegated resolution 2026-11-12 — OD-24 how coarse a parameter is, and its quantity kinds", RESOLVED UNDER DELEGATION, CHECK not required; its list of kinds stands); PS:1317 (owner 2026-08-26); schema `base_parameters`.
- **Not:** a practice, placement or spatial strategy — the owner's own worked example, "its parameters, whether they be quantitative slope values for ramps or how to place and install hearing loops" (PS:9524, first entry reading 6, PS:9532) — superseded by the sixth entry, owner against owner, write "provision"; a free-text or slug column, or a sub-part of an item — `architecture/schema-reconciliation.md:51`, `architecture/navigation-modes.md:64` — historical; a spelling variant ("grab bar" twice) — a form, one `term_aliases` row (see **form**); the owner's "terms/parameters" (PS:4385) — name the table: a `terms` row or a `base_parameters` row.
- **Status:** RULED

### provision
- **Means:** "the term provision is being used for qualitative/spatial": how to place, locate or install something, or whether it is present (a hearing loop; presence-only provisions stay provisions, sixth entry reading 4). Never a parameter. What a source says about a provision (how to place or install it, that it be present) is evidence: the owner's whole statement of 2026-12-09 was "...it's evidence? just add a column if need be?" (PS:9721), a question. The recorder's reading (PS:9721-9726, unratified) keeps it as an extraction naming the provision's term (`source_value_extractions.provision_term_id`) and no parameter. "The owner named neither the column nor the constraint" (PS:9725): the choice of table, the nullable `parameter_id`, the exactly-one `CHECK` and the `claim_type` restriction are the recorder's [ASSUMPTION], built by migration 170 before any ratification, and "Recording 2026-12-09 — what the provision column supersedes" (PS:9732-9739) narrows the premise of the owner's RULE of 2026-08-26 (PS:1317) and relaxes migration 073's `NOT NULL` on that reading.
- **Authority:** Sixth entry; the entry of 2026-12-09 (the column and its `CHECK`s are its reading 2 [ASSUMPTION], built by migration 170); "Owner answer 2026-11-14 — OD-56: how a provision whose question is whether it is present is included"; schema `term_relations.kind` (`element has provision`; `term_relations` empty on 2026-12-07, so no item points at a provision yet).
- **Not:** "tiers of provision" — `.claude/skills/prose-style-checker/SKILL.md:52` — qualify the hierarchy (ninth entry ACTION 2), no ruled replacement; "practice" as a category noun — see **practice**. OD-31's "a provision under a disability heading that names no one" (PS:6040) uses the word for a clause of an instrument; whether that sense stands beside the sixth entry's is open.
- **Status:** RULED (reading unratified); the column: DERIVED from migration 170, which carries the unratified reading; open: section 7 items 36 and 58

### code
- **Means:** The owner's item label: "each specification category can have a label, and each specification item within that category has a number assigned to it. so a ramp can have a code like C-04"; the number "is the item's position in its category, and it will not be permanent until website is finally live". That a code is therefore not stored, keyed on or cited in a durable record before launch is the twelfth entry's ACTION (2), the recorder's. Every other "code" is qualified.
- **Authority:** Second, third and twelfth entries (the owner's words); for the column sense, the schema.
- **Not:** a prior-version code (E-08) — `CLAUDE.md` §7; `[A-K]-NN` rendered as a link to `/specs/[item_code]` — `architecture/page-templates.md:32` — prior-version content, never a new code; the columns named `code` or ending `_code` (derive them with the Conventions query, patterns `code` and `%\_code` with `escape '\'`) — name the column; "the lens codes" — `.claude/skills/run-pipeline/SKILL.md:386` — name the columns; a statutory code (`evidence_type = 'code'`) — see **code (as a tier)**; a jurisdiction or language code — section 4; another `[A-Z]-NN`, `C-n` or `R-n` id — section 5; software — ordinary English.
- **Status:** RULED; the column sense: DERIVED; open: section 7 items 1, 2, 3

### session
- **Means:** "session should be referring to a Claude chat session like this". Its identifier is the stem `session_YYYY-MM-DD-<slug>`: bare in the database, with `.md` in pointers and `emit_data_migration --session`; the running one is named by `scratchpad/CURRENT` (see **current_session**). That the existing stems, folders and `created_by_session` columns already name such sessions is the seventh entry's reading 2 [ASSUMPTION].
- **Authority:** Seventh entry; `CLAUDE.md` §7.
- **Not:** a numbered `session_NNN.md` — `.claude/skills/session-consolidator/SKILL.md:148` — stale, use the stem; "every 25 working sessions" — `.claude/skills/doctrine-recheck/SKILL.md:47`, `schemas/enums.py:408` — stale, no ruled replacement; a workplan sitting ("B1 Session 8") — `governance/repo-strategy-revision-co.md:28`, `architecture/schema-spec.md:987` — no ruled replacement; a recheck record — `schemas/doctrine_recheck.py:112` — no ruled replacement; a session filename in `created_by_session` — `architecture/sqlite-data-layer.md:109` — historical, the database holds the bare stem; a branch slug — a git branch; the rows a session ships — a batch (see **batch**); a pull request or a scheduled run — name which.
- **Status:** RULED; open: section 7 item 51

### cell
- **Means:** "cell is supposed to be the intersection of a column and a row in a table".
- **Authority:** Eighth entry; `CLAUDE.md` rule 5 (owner 2026-08-24) and §4 (owner 2026-11-06).
- **Not:** the unit a determination is keyed on, and "cell states" — `CLAUDE.md` section 6 (corrected in the pull request that added this file), `governance/mission-and-epistemics.md:111`, `governance/evidence-architecture.md:116`, `.claude/skills/run-pipeline/SKILL.md:386`, `scripts/db.py:335`, `governance/research-contract.yaml:119` (rule R4, injected into every session at start: "a cell is parameter_id (base_parameters) x at least one of the three lens columns") — superseded, write "parameter-by-disability-lens"; `assess_cell` — `scripts/assess/assess_cell.py` — the engine's file name, not renamed; parameter × population, specification × population, parameter × population × outcome — `schemas/enums.py:135`, `architecture/schema-spec.md:136`, `.claude/skills/supersession-audit/SKILL.md:163` — retired; slug × jurisdiction × language coverage — `decisions/DR-2026-07-24-lang-jur-map-roles.md:67`, `.claude/skills/multilingual-research/SKILL.md:60`, `governance/functional-taxonomy.md:400` — no ruled replacement; "a base cell" (a concept, language, jurisdiction or form) — PS:5191 — no ruled replacement; a source × parameter reading — `scripts/migrations/142_deferred_acts_standing_by_cell.sql:19` — no ruled replacement; an identity, need and ICF triple — `scripts/migrations/165_identity_need_icf.sql:12` — the schema says "triple" (`identity_need_icf.triple_id`); the unit a search covers — the `search_executions.deferred_reason` DDL comment ("this cell") — no ruled replacement; a page content unit — `governance/audience-priority.md:108` — no ruled replacement.
- **Status:** RULED; names for the other crossings: OWNER DECISION NEEDED, open: section 7 item 8

### tier
- **Means:** "tier refers to a hierarchy, which is used in evidence tier typically": a level in a hierarchy; unqualified, a level of the evidence ladder held in `governance/tier-system.md` §1 (read it there). A source's tier is computed from its judged `evidence_type` and `scope`, never set by hand (OD-70).
- **Authority:** Ninth entry; OD-70 ("Owner answers 2026-11-17 — OD-68 (one written word naming different concepts in two languages), OD-69 (what "category" means) and OD-70 (who assigns the evidence tier)"); `schemas/tier_derivation.py` `derive_tier`.
- **Not:** any other hierarchy's level — qualify it with its hierarchy, as the ninth entry's ACTION (2) does ("design-mode tier", "model tier"), the one instruction for every non-evidence use: design-mode "Tier 0/1/2" — D-0003 (ACTIVE), `governance/legal-regulatory.md:53`, `governance/population-taxonomy.md:143`, `governance/evidence-methodology.md:406`, `skills/voice-style_SKILL.md:228` — whether D-0003 keeps the word is the ninth entry's [OPEN]; economics E-1 to E-7 — `skills/economics-researcher_SKILL.md:49`; model class — `governance/decision-protocol.md:144`; Co-1 attribution obligation — `governance/co1-operational.md:210`; jurisdiction cohorts and priorities (Tier A/B); ICF spatial bands, armature validation, parser and weighting tiers; `case_studies.evidence_quality_tier` and `financial_evidence_tier` (empty on 2026-12-07) — separate ladders, name the column. The old ladder (T2 = NGO/DPO guidance, T3 = systematic reviews) — `governance/time-model.md:118-120`, `governance/research-contract.yaml:69-71`, `schemas/temporal.py:410` — retired; "`tier` and `evidence_type` … are **orthogonal**" — `.claude/skills/bibliography-compiler/SKILL.md:43` — retired by OD-70; "tier 4 or above" — `scripts/db.py:1697` — numerically higher is weaker; name the tiers as `CLAUDE.md` §6 does ("T4–T6").
- **Status:** RULED; the unqualified default as the evidence ladder: RULED (reading unratified), the ninth entry's reading 1 and ACTION (1); design-mode Tier 0/1/2: open: section 7 item 6

---

## 2. Pipeline and data-model words

### adjudicate
- **Means:** No single sense governs. Live senses: judgment supplies what evidence cannot determine for itself, "and thereby determine admissible" (the owner, 2026-11-28); judgment adjudicates harvested concepts (`CLAUDE.md` §6, owner 2026-08-27), stored as `term_adjudications` rows (whether an observed phrase names a held term, a new concept or none, with a rationale); and "to determine, from the evidence, which figure is best-supported and how strongly" (decision record DR-2026-07-21, line 59). The last is the owner's own sense since 2026-12-14: a determination is "a contextual adjudication" (answer 3; delegated resolution OD-136), choosing the ideal in context at specification ("Do not compute until specification stage", PS:9483).
- **Authority:** "Owner statement 2026-11-28 (fifth) — judgment adjudicates what evidence cannot determine, and thereby admissibility"; `CLAUDE.md` §6; schema `term_adjudications`; decision record `decisions/DR-2026-07-21-product-posture-thinking-tool-not-authority.md:59` (RATIFIED); PS:9483; D-0188 (ACTIVE, decided by the owner: "Adjudication of the escalated item set is delegated"), a fourth use: settling escalated items.
- **Not:** "we never adjudicate a correct" path — the same decision record — declines authority, not adjudication.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 37

### admission
- **Means:** A source admitted to evidence (`search_admissions`, `v_source_admission`, research-contract R17). Which stage decides admission is open (see **evidence**).
- **Authority:** Schema `search_admissions`, `v_source_admission`; `governance/research-contract.yaml` R17.
- **Not:** admitting a code to a base registry — `scripts/db.py:2599`, `:9984`, the column `base_jurisdictions.admission_ref` — an owner ruling, not a search, backs it; no ruled replacement.
- **Status:** DERIVED; open: section 7 item 17

### alias
- **Means:** A written form of a term, held in `term_aliases.alias`; its provenance columns say whether it is attested vocabulary or a flagged search aid.
- **Authority:** Schema `term_aliases`; "Owner statements 2026-11-06 (seventh) — the base grounds itself; base vocabulary is not verified and stored in evidence".
- **Not:** a relation between concepts — PS:612 — a shared alias is a collision, never a link.
- **Status:** DERIVED

### approach
- **Means:** As the name of identity, access need and ICF code, replaced by **disability-lens** ("disability-lens for identity/access needs/icf", thirteenth entry). The owner's other uses stand in their own sense, among them "values/approaches/data" and "the best/ideal value/approach/datum" (PS:6837).
- **Authority:** Thirteenth entry; "Owner statement 2026-11-14 (last) — the project is radically transparent: it shows every value and source and claims no authority over the design".
- **Not:** a frame for processing (access needs, identity, ICF) — the owner's word in the first entry and at PS:8412 ("our project filters specifications based on three approaches"), which the thirteenth entry renames — write "disability-lens".
- **Status:** RULED

### attestation
- **Means:** The JSON record `attestations/<slug>.json` that touching a synthesis path requires.
- **Authority:** `schemas/attestation.schema.json`, enforced by the blocking checks `attestation_presence` and `attestation_schema` (`governance/check-registry.yaml`); `CLAUDE.md` rule 2.
- **Not:** `term_aliases.attestation` — where an alias's form came from (`CHECK`) — name the column; `co1-attestation` — an `evidence_sources.verification_method` value; the derivation hash — `scripts/assess/assess_cell.py:1011` — name the column `derivation_sha`; a stored derived figure a check recomputes — `scripts/migrations/075_extraction_relations.sql:224` — name the view `v_derived_figure_check`.
- **Status:** DERIVED

### audience
- **Means:** Who is reading: the **reader-lens**.
- **Authority:** Thirteenth entry ("reader-lens for who is reading"); first entry, reading 4.
- **Not:** four audiences without advocate — `governance/audience-priority.md:24` — stale membership ("Advocate is a reader role", 2026-12-04); advocate as a use-pattern — `governance/evidence-architecture.md:165`; five roles with carer — `governance/evidence-architecture.md:163`; five chairs — `governance/grounds.md:124`; homepage doors and audience lenses — `architecture/navigation-modes.md`, `architecture/page-templates.md` — superseded in part; `weighting_profile` audience emphasis — see **profile**.
- **Status:** RULED (reading unratified); open: section 7 item 35

### basis
- **Means:** A registry check's `basis:` field: a `<stage>/<criterion>` reference into `governance/pipeline-contract.yaml` (or a sentinel such as `hygiene` or `unattributed`).
- **Authority:** `governance/check-registry.yaml`, whose basis refs `run_checks.py --selftest` C7 enforces; `CLAUDE.md` §1.
- **Not:** `extraction_lens_links.basis` — the warrant for a disability-lens link (`CHECK`) — name the column; free text in a `basis:` field — `governance/check-registry.yaml:639` — stale; "Doctrinal basis:" in a document header (e.g. `governance/adversarial-use-framework.md:5`) — no ruled replacement.
- **Status:** DERIVED; the column: DERIVED; open: section 7 item 52

### batch
- **Means:** The research rows one session writes and ships in their own pull request. A batch is not the session that writes it.
- **Authority:** `CLAUDE.md` §1 and rule 10; seventh entry, reading 1 (the recorder's).
- **Not:** a skill's sweep mode — the citation-miner skill's "BATCH mode" (`.claude/skills/citation-miner/SKILL.md:159`), also gap-driven-mining and citation-verifier — the skills' own word; a language-family search group — multilingual-research skill — no ruled replacement; a scan work unit — `governance/owner-browser.yaml` — no ruled replacement; a decision, pilot or retirement batch — decision records of 2026-05 to 2026-08 — historical; the session itself — a session (see **session**).
- **Status:** CLAUDE.md; open: section 7 item 51

### battery
- **Means:** A group of checks in `governance/check-registry.yaml` `batteries:`, sharing their dependencies.
- **Authority:** `governance/check-registry.yaml` `batteries:`, read by `scripts/run_checks.py` (a misspelt `--battery` exits 2); `CLAUDE.md` §1.
- **Not:** "integrity-protocol Mode-3 mechanical battery" — `governance/pipeline-contract.yaml` criterion `definition-of-done` — membership undefined, no ruled replacement.
- **Status:** DERIVED; open: section 7 item 52

### check
- **Means:** An entry in `governance/check-registry.yaml`, run only by `scripts/run_checks.py`.
- **Authority:** `governance/check-registry.yaml` and `scripts/run_checks.py`; `CLAUDE.md` §8.
- **Not:** an SQL `CHECK` constraint — the schema — the corpus's own phrase ("its own CHECK constraints", `governance/pipeline-contract.yaml:28`); a numbered sub-check of `scripts/tests/test_db_integrity.py` — name the file and number; a selftest step — `CLAUDE.md:114` writes "`run_checks.py --selftest` C7"; a contract `check:` field — `governance/pipeline-contract.yaml` — no ruled replacement; a numbered audit check in a decision record — name the record and number; the table `supersession_check` (empty on 2026-12-07) — name the table; a meta-script — `architecture/meta-scripts-spec.md` — that file's own word.
- **Status:** DERIVED; open: section 7 item 52

### claim
- **Means:** No single sense governs. In data-model prose name the column: an extraction whose `figure_role` is `claim`; a `claim_type` value (see **claim_type**); the `claim_attacked` of an adversarial finding. A provision's statement is an extraction naming the provision's term, whose `claim_type` is qualitative, framework or absent (the entry of 2026-12-09; the second `CHECK` of migration 170).
- **Authority:** Schema `CHECK`s on `source_value_extractions.figure_role` and `.claim_type`, and its table `CHECK` on a provision row's `claim_type`; `adversarial_findings.claim_attacked`; the entry of 2026-12-09.
- **Not:** Co-1 or T1 "claim types" (preference, mechanism) — `governance/evidence-architecture.md:41` — evidence doctrine; "qualitative claim" — sixth entry, ACTION 3 — undefined; "every claim row" in the render — `.claude/skills/run-pipeline/SKILL.md:436` — ambiguous, no ruled replacement.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 10

### corpus
- **Means:** No single sense governs. Live senses: the prior version's content still on the reading surface ("the prior-version corpus", PS:2639; `CLAUDE.md` §7); the admitted sources ("in-corpus root", PS:4454, `root_ref_id`); the whole repository or evidence base ("corpus-wide", `CLAUDE.md` §7).
- **Authority:** None picks one.
- **Not:** a corpus database file — `_archived/data/corpus-pre-reset-2026-08-06.db` — archived. Qualify every use.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 38

### cross-stage
- **Means:** Live senses, told apart by form. A **cross-stage view** joins two stages on the shared reference ID: the pointer of rule 5 and the most protected object in the schema. **`cross-stage`** in `governance/stage-map.yaml` marks a table written and read by several stages with no single home, "walkable as an intermediate and counted in no stage"; it is not a stage.
- **Authority:** `CLAUDE.md` §3 (the view); `governance/stage-map.yaml:28-29`; delegated resolution OD-11 ("Delegated resolution 2026-11-12 — OD-11 which stage owns the gap register", RESOLVED UNDER DELEGATION, CHECK not required), as corrected in "Owner ratification 2026-11-19 — …" (PS:8029, "Correction to the delegated resolution of OD-11").
- **Not:** `cross_stage:` — the contract block of criteria at every boundary, used as a registry basis prefix — `governance/pipeline-contract.yaml:340` — keep the underscore; the CO-0007 workplan thread — superseded. In prose write "cross-stage view" (`CLAUDE.md` §3) or "cross-stage table" (PS:8029), never bare.
- **Status:** CLAUDE.md; the marker: RULED

### crossing
- **Means:** Judgment's output linking harvested terms to the disability-lens columns. For code values the owner said "at the moment of recording the row is when you will have best idea of context" and, asked, "yes lens in judgment": judged in the call that records the row; the 2026-08-27 ruling stands (PS:7527).
- **Authority:** `CLAUDE.md` §6 (owner 2026-08-27, overruling DR-2026-08-24 §2.4); "Owner instruction 2026-11-14 (sixteenth set)" (PS:7440); D-0184 (decided by session `session_2026-09-01-lens-architecture`, DG-REVIEW) (ACTIVE), which measured and rejected a stored crossing map.
- **Not:** a stored crossing map between disability-lenses — named as refused at `scripts/assess/assess_cell.py:272` — never built.
- **Status:** RULED

### derived
- **Means:** Computed by the machine from what is stored, never curated.
- **Authority:** `CLAUDE.md` rule 8.
- **Not:** `figure_role` 'derived' — a figure a source computed from others (schema); `specifications.derivation_paths` — which evidence routes reached a determination (migration 080) — name the column; the Status word DERIVED of this file — defined in the header.
- **Status:** CLAUDE.md

### element
- **Means:** No single sense governs. Live senses: a building component (door, handle) whose row points at its term (OD-49); the "element" of the `term_relations` kinds `element has parameter` and `element has provision` (`term_relations` empty on 2026-12-07); and OR-14's "element (a ramp)", which the owner's example calls an item.
- **Authority:** Delegated resolution OD-49 ("Delegated resolution 2026-11-13 — OD-49 building type, a figure's other circumstances, and where an element lives", RESOLVED UNDER DELEGATION, confirmed with corrections); OR-14, OR-14b ("Owner rulings 2026-10-29 (second) — OR-8, OR-1b, OR-4, OR-6b, OR-7, OR-9, OR-10, OR-11a, OR-11b, OR-12a, OR-12b, OR-13, OR-14, OR-15 and OR-16 answered"); PS:612; schema `term_relations.kind`.
- **Not:** a page or HTML element, or a render-contract element E0 to E16 — `.claude/skills/run-pipeline/SKILL.md:420` — no ruled replacement; a shared feature in a relation — ordinary English.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 7

### enforcement level
- **Means:** No governing sense. The 1–5 spectrum of `architecture/project-architecture-guidebook-v2.3.md` `<enforcement_spectrum>` stands beside older decision-record numberings in which level 3 is a pre-commit hook (DR-2026-05-09) or non-blocking CI (DR-2026-07-25).
- **Authority:** None in authorities 1 to 4.
- **Not:** a registry `level:` — see **level**.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 23

### evidence
- **Means:** The evidence stage: what was found and admitted, its identity and its verification (`CLAUDE.md` §3). The owner: "Evidence is the recording of our research, and Judgment is the vetting of it to show saliency". Whether admission is decided at evidence or at judgment is not settled.
- **Authority:** `CLAUDE.md` §3; "Owner statement 2026-11-28 (sixth) — what evidence and judgment are"; "Owner statement 2026-11-28 (fifth) — judgment adjudicates what evidence cannot determine, and thereby admissibility".
- **Not:** "evidence item" as the extracted claim — superseded (D-0168: the evidence item is the source; the extraction is judgment's); "evidence-state" for the states of a parameter-by-disability-lens — `governance/evidence-methodology.md:112` — superseded; "evidence" as the whole corpus — ordinary English.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 17

### extraction
- **Means:** A `source_value_extractions` row: what one source asserts for one parameter, or about one provision, recorded at judgment. It names a `parameter_id` (a figure) or a `provision_term_id` (a statement about a provision: how to place or install it, that it be present), exactly one (the recorder's design, unratified, PS:9725). The `CHECK`s bar `numerical` and `range` and a unit on a provision row, but do not bar a value: a qualitative provision row must carry a `claimed_value`, as every non-`absent` row does.
- **Authority:** `CLAUDE.md` §3; schema `source_value_extractions` and its two `CHECK`s of migration 170; the entry of 2026-12-09 and "Recording 2026-12-09 — what the provision column supersedes" (PS:9732; the recorder's reading, narrowing PS:1317); D-0168 (ACTIVE, decided by the owner: the judgment item is the extracted value).
- **Not:** an evidence-stage row — superseded; "judgment item" — D-0168 — the owner's `<stage>-item` name, open (section 7 item 11); reading figures from a source, called "mining" — see **mining**.
- **Status:** DERIVED; open: section 7 item 11

### fixed by hand
- **Means:** "fixed by hand is qualitative or for failed writes, the latter of which needs logging for future correction to tool": a correction a session makes outside a writer, for a qualitative cell or for a failed write (correct content a writer cannot take for a reason other than the rule it enforces, OD-129). A hand fix of a failed write is logged in three places: a gap in the `FAILED / WORKAROUND / PROPOSED` form, the data migration's header, and the refused call in the session's `refusals.jsonl`. A bibliographic or verification value is hand-written only from a logged payload, with `retrieval_log.py --verify-authors` re-run (PS:9325, ACTION (4) of the OD-129 answer, which supersedes ACTION (3) of the OD-123 answer at PS:9212; `CLAUDE.md` §5(c)). A later owner statement, "Owner statement 2026-12-07 — spot repairs may reach the canonical database, logged for later tool correction" (PS:9503), in the owner's words "spot repairs can touch canonical database though? we just have to log what we spot repaired to pass on for future tool correction" (PS:9504), lets a spot repair touch the canonical database; that it is made on the scratch database and reaches the canonical one only through a data migration is the recorder's [ASSUMPTION] (PS:9505, ACTION (2)); its ACTION (1), also the recorder's, logs each in the session's `spot-repairs.jsonl` and a gap. Since migration 180 ("Owner statement 2026-12-23 — a research routine across jurisdictions and topics, an issue register, and Opus hand fixes") that file is loaded into `gap_handfixes`, one row per cell with its value before and after, pointing at the problem's row in the **issue register**.
- **Authority:** "Owner answer 2026-12-02 — OD-123 (how far "fixed by hand" reaches)" (PS:9211-9212); "Owner answer 2026-12-02 — OD-129 (the line between a failed write and a refusal)"; "Owner statement 2026-12-07 — spot repairs may reach the canonical database, logged for later tool correction" (PS:9503).
- **Not:** a refusal — a writer enforcing its rule — never fixed by hand; `CLAUDE.md` rule 10 ("written through verbs the CLI already has") and §4 ("Do not hand-write SQL against a table the CLI can reach") — stale for these two classes, as delegated resolution OD-132 records (PS:9284; RESOLVED UNDER DELEGATION, confirmed with corrections); `CLAUDE.md` rule 3 ("Never write `data/guidebook.db` directly") — superseded by the spot-repair statement (its SUPERSEDES line, PS:9506), to the extent the statement reaches.
- **Status:** RULED; the migration route and the logging: RULED (reading unratified)

### form
- **Means:** One `term_aliases` row (`form_id`): one written form of a concept in a language and jurisdiction.
- **Authority:** Schema `term_aliases.form_id`; "Owner statements 2026-11-06 (sixth) — a concept is an equivalence class of forms, for every term researched".
- **Not:** a quantity's notation (ratio, percent) — PS:3659 — the owner's word is "notation" ("Owner ruling 2026-09-17 — PRESENT BOTH notations; never choose between ratio and percentage"); a storage form — ordinary English.
- **Status:** DERIVED

### gap
- **Means:** A `gaps` row: an issue filed with its resolution and where the solution came from. `CLAUDE.md` rule 10's "filed as a GAP" is such a row.
- **Authority:** "Owner instruction 2026-11-20 — issues are filed in the `gaps` table, and a gap carries its resolution and where the solution came from"; schema `gaps`.
- **Not:** an inline `[GAP: …]` mark in a ledger reading — e.g. PS:7746 — a note, not a row; the architecture gaps G1 … of `decisions/RATIFICATION-PACKAGE-2026-07-12.md` — cite with the document (section 5); gap-mining — searching to close a `gaps` row (`gap_mining`, empty on 2026-12-07), see **mining**; an evidence gap in prose — ordinary English.
- **Status:** RULED; the table: DERIVED

### gate
- **Means:** What stops work before it proceeds: a check whose result is required (the diff-scoped gate; "six gates passed it"), or, where no check exists, the session itself ("you are the gate").
- **Authority:** `CLAUDE.md` §1, §2 and §5.
- **Not:** a flag on a determination — table `determination_gates`, queue `open_gates` in `governance/owner-browser.yaml` — name the table; an owner-decision field `gates: true` — `governance/owner-browser.yaml` — no ruled replacement; a decision precondition read from ledger status lines — "Convention 2026-11-12 — how a delegated resolution's standing is recorded, and when it opens a task's gate" — no ruled replacement; the rule #10 evidence verification gate — `governance/project-instructions-v10_14.md:146` — no ruled replacement; admission between discovery and extraction — `governance/pipeline-operations.md` — see **admission**.
- **Status:** CLAUDE.md; the determination-gate sense: DERIVED; open: section 7 item 52

### glossary
- **Means:** No single sense governs. Live senses: the book's own Glossary, a back-matter part ("Appendices, Bibliography, and Glossary follow Volume II", PS:94, a signed-off RULE; `governance/legal-regulatory.md:15`; the `/glossary` route, `architecture/navigation-modes.md:101`); the owner's ICF listing ("some kind of glossary that shows all the codes bundled under those classification umbrellas", 2026-11-22), built as the read verb `db.py icf-glossary` (`scripts/db.py:2776`; delegated resolution OD-75: "the glossary is a read verb"); the `glossary:` block of `governance/owner-browser.yaml:36`, plain descriptions of tables for the owner; and this file.
- **Authority:** PS:94 (RULE, signed off 2026-03-30); "Owner statements 2026-11-22 and 2026-11-23 — ICF classification umbrellas and a glossary of the codes under each; …"; "Delegated resolutions 2026-11-23 — the ICF hierarchy, the glossary, the umbrella gather and a hold on the identity-to-ICF map (OD-74, OD-75, OD-77); …" (OD-75 RESOLVED UNDER DELEGATION, confirmed with corrections).
- **Not:** `VERIFIED-GLOSSARY` — an alias-provenance marker, `scripts/audit/alias_provenance_audit.py:55` — a national standards body's glossary. Qualify every use.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 39

### identity
- **Means:** Disability identity, one of the disability-lenses; the `identity_code` column, pointing at `base_taxonomy_identity`.
- **Authority:** First and thirteenth entries; owner ruling 2026-08-28 (`CLAUDE.md` §6); schema.
- **Not:** a source's bibliographic identity — `CLAUDE.md:260` ("What was admitted, its identity and its verification") — no ruled replacement; a concept's neutral id — PS:5441 — no ruled replacement; "population" for it — retired, see **population**.
- **Status:** RULED; open: section 7 item 53

### instrument
- **Means:** No single sense governs. Live senses: the operative decision record (`CLAUDE.md`'s preamble: "that instrument wins", naming `decisions/DR-2026-08-19-research-restart-operative-instrument.md`); a code or standard document a pass reads ("each P1+P2+P3 instrument", PS:5097); the `term_aliases.attestation` value `instrument` (`CHECK`); the device that carries a held tension ("**Instrument.**", `governance/held-tensions.md:104`, `:136`, `:169`); a screening query ("BATCHES WERE COMPARED THAT USED DIFFERENT INSTRUMENTS", `governance/mining-screens.yaml:8`, `:12`); a workplan apparatus ("The pipeline-state-graph instrument is scheduled to retire", `governance/owner-browser.yaml:989`).
- **Authority:** `CLAUDE.md` preamble for the decision record; schema for the value; none for the bare word.
- **Not:** a measuring instrument — ordinary English. Qualify every use.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 40

### layer
- **Means:** One of the owner's project layers, Layer 0 upward, as ruled 2026-09-09.
- **Authority:** Owner ruling 2026-09-09 (`CLAUDE.md` §3).
- **Not:** `layer-N` table bucketing — `CLAUDE.md:243` — retired; taxonomy Layer 1 (axes) and Layer 2 (profiles) — `governance/functional-taxonomy.md:13`, `:125` — retired with axes; runtime layers and a data layer — `architecture/project-architecture-guidebook-v2.3.md:14`, `:24` — no ruled replacement; the item layer — retired; demand, parameter, access-needs or conditioning layers — ordinary English, name the table or concept; "Level N" for a layer — never (see **level**).
- **Status:** RULED; open: section 7 item 53

### lead
- **Means:** No single sense governs. Live senses: a `source_locators` row, "a lead into the clue store" (`scripts/db.py:3146`); a `research_code_leads` row, "a code/standard lead" (`scripts/db.py:1855`, verb `add-code-lead`); a research lead met while working, a backward edge (`CLAUDE.md:275`); a lead that "records where to look" (`governance/research-contract.yaml:310`).
- **Authority:** Schema `source_locators`, `research_code_leads`; none for the bare word.
- **Not:** a retired lead as a "tombstone" — see **tombstone**. Qualify every use with its table.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 41

### ledger
- **Means:** Unqualified, the owner-rulings file `references/project-standards.md`.
- **Authority:** `gaps.resolution_kind` value `ledger`, whose DDL comment reads "references/project-standards.md :: "<verbatim quote>"" (`scripts/migrations/163_gap_resolution_kind.sql:8`); `CLAUDE.md` §6 usage ("ledger entry of that date"). The owner holds no fixed meaning of the word ("Owner answer 2026-12-02 — OD-134 (what "ledger" meant in the query message)": "I don't know? i was using your terminology"; OD-134 RESOLVED UNDER DELEGATION, confirmed with corrections).
- **Not:** `v_scan_ledger` — name the view; the table `data_migrations` — name the table; "ledgered" onto a row — `scripts/db.py:1889` — no ruled replacement.
- **Status:** DERIVED; open: section 7 item 54

### lens
- **Means:** Not a name on its own. Write **reader-lens** (who is reading) or **disability-lens** (identity, access need or ICF code).
- **Authority:** Thirteenth entry, reading 3 and ACTION 1.
- **Not:** the adversarial review angles held in `adversarial_findings.lens` (section 5) — `.claude/agents/antagonist.md:53`, "a row per lens" at `.claude/skills/run-pipeline/SKILL.md:464` — unnamed, the thirteenth entry's [OPEN]; cite "`adversarial_findings.lens` L1"; "the render lens of the run-pipeline skill" — the thirteenth entry's [OPEN] asks a name for it too; the skill's render line reads "**Lenses:** an audience lens and a disability lens (population, ICF, access need)" (`.claude/skills/run-pipeline/SKILL.md:434`), and that this line is what the [OPEN] means is the recorder's reading, unratified; lens columns with medical — superseded (migration 138); the disability ↔ function toggle — `governance/held-tensions.md:136` — retired with axes; a methodological viewpoint (cultural, audit) — no ruled replacement; "parameter-by-lens" — write "parameter-by-disability-lens".
- **Status:** RULED; the thirteenth entry's [OPEN] (adversarial angles, render lens) and the viewpoint sense: OWNER DECISION NEEDED, open: section 7 item 4

### level
- **Means:** A registry check's level, one of the values `scripts/run_checks.py` holds in `LEVELS`.
- **Authority:** `scripts/run_checks.py` `LEVELS` (a misspelt `--level` exits 2); `CLAUDE.md` §1 and §2.
- **Not:** a numbered enforcement level — see **enforcement level**; a building level (`base_building`, a design-document table absent from the live schema) — historical; Layer N — the owner's word is "Layer", never "Level N".
- **Status:** DERIVED

### live
- **Means:** No single sense governs. Live senses: the website "finally live" (twelfth entry; what event counts is open); "a live owner statement" (`CLAUDE.md:83`); a row not retired ("a live (not retired, migration 158) … extraction", the `v_scan_ledger` DDL; `v_live_lens_links`); present in the database ("Live rows are a *sample* of a vocabulary", `CLAUDE.md:315`); in force ("is live", of the highest Project Instructions file, `CLAUDE.md:471`); running ("while a session is live", `CLAUDE.md:475`); still present ("STILL LIVE ON THE READING SURFACE", `CLAUDE.md:451`); "the live schema", "the live repo" (now, as against a record); "the LIVE surface" (`CLAUDE.md` §7).
- **Authority:** Twelfth entry for the website; the `v_scan_ledger` DDL for rows; `CLAUDE.md` for the others; none picks one.
- **Not:** qualify every use.
- **Status:** OWNER DECISION NEEDED; open: section 7 items 3, 42

### locator
- **Means:** No single sense governs. Live senses: "the page number and, where needed, the line" (the recorder's "What this decides" of the owner statement 2026-11-06 (fifth), PS:5134, after the owner's "just record page number and line if need be too", PS:5132); a clause, section or page for a code value and "DOI + page/table, or a direct URL" for an outcome claim (research-contract R3, `governance/research-contract.yaml:96-101`); a DOI or URL to re-retrieve (R10, "Re-retrieve every locator", `governance/research-contract.yaml:211-215`); a lead in the clue store (`source_locators`). Columns: derive them with the Conventions query, pattern `%locator%` (`source_clauses` and `reasoning_doc_citations` are empty on 2026-12-07).
- **Authority:** "Owner statement 2026-11-06 (fifth) — log where a large source was retrieved from; do not commit the file"; `governance/research-contract.yaml` R3, R10; the columns.
- **Not:** qualify every use, or name the column.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 43

### method
- **Means:** No single sense governs. Live senses: the owner's "a quantitative method or a spatial strategy" as ways of executing an item (sixth entry); and the columns the Conventions query returns for pattern `%method%`, each read for its own vocabulary or, where it has no `CHECK`, as free text. The owner has not said, and no reading states, whether a quantitative method is a parameter's and a spatial strategy a provision's.
- **Authority:** Sixth entry (the words); the columns.
- **Not:** a design method shown like a value — no ruled sense; name the column for every stored method.
- **Status:** OWNER DECISION NEEDED; the columns: DERIVED; open: section 7 item 44

### migration
- **Means:** A numbered or timestamped SQL file in `scripts/migrations/`, schema or data, applied by `scripts/migrate_db.py` and recorded in `data_migrations`.
- **Authority:** `scripts/migrate_db.py` (`build_plan()`) and the table `data_migrations`, held by the blocking check `migration_reproducibility`; `CLAUDE.md` rule 3.
- **Not:** moving the pre-pivot corpus — `governance/migration-survival.md` (CO-0007) — superseded; a parameter migration cohort — `governance/workplan-adoption.md` — superseded.
- **Status:** DERIVED

### mining
- **Means:** No governing sense. The owner used "executed is 'mined'" for a citation-mining record (2026-09-18, PS:3733) and "derive and mine from sources" for extraction (2026-10-09, PS:4385).
- **Authority:** None settles the bare word; `governance/pipeline-operations.md` forbids it unqualified but is a PROPOSED document.
- **Not:** citation-mining — reading a source's bibliography (table `citation_mining`); gap-mining — searching to close a `gaps` row (`gap_mining`, empty on 2026-12-07); extraction — reading figures from a source (`governance/research-contract.yaml:322`).
- **Status:** OWNER DECISION NEEDED; open: section 7 item 24

### model
- **Means:** An AI model or model class (Opus-class, Fable).
- **Authority:** `CLAUDE.md` §6.
- **Not:** a model of disability (identity, ICF, access need) — OR-1 of 2026-10-29 — write "disability-lens"; medical or social model as doctrine — `governance/mission-and-epistemics.md` — keep "medical model" only for the framing to avoid; the entity model — the owner's words ("the render rollup the entity model already calls it", PS:1317); a pipeline model — no ruled replacement.
- **Status:** CLAUDE.md; open: section 7 item 53

### pair
- **Means:** No governing sense; several relationships are each called a pair.
- **Authority:** None; the eleventh entry governs how to name them.
- **Not:** a `lang_jur_map` row — run-pipeline skill, OR-8 — no ruled replacement; a source owed a reading for a parameter — run-pipeline skill, `scripts/audit/scan_debt.py:163` — the schema's own phrase is "source-by-parameter" (`scripts/migrations/103_source_scans_and_ledger.sql:2`); a jurisdiction and a standard — jurisdiction-tracker skill; two parameters — connection-discovery skill; an evidence type and a scope — `schemas/tier_derivation.py`; an identity and a need — delegated resolution OD-73 (PS:8588, RESOLVED UNDER DELEGATION, confirmed). No ruled replacement for the last four.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 26

### parameter-by-disability-lens
- **Means:** "parameter-by-lens is fine by me", written in full under the thirteenth entry: a parameter crossed with at least one disability-lens column, the unit a determination is keyed on and the key of a `specifications` row. Its states are the values of `specifications.state` (see **state**). No `specifications` row is live on 2026-12-07 (see **pending**), so how a live row behaves is unproven.
- **Authority:** Tenth entry; thirteenth entry, reading 3 and ACTION 2 [ASSUMPTION: crossed with a disability column, never a reader role]; tenth entry reading 3 for the states [ASSUMPTION]; schema `specifications` (`parameter_id NOT NULL` and its `CHECK`).
- **Not:** "cell" and "cell states" — the carriers under **cell** (`CLAUDE.md` section 6 was corrected in the pull request that added this file) — superseded; "specification" for the unit — eighth entry's provisional word — superseded by the tenth; "parameter-by-lens" — the tenth entry's words — write the full form; "evidence-state machine" — `governance/evidence-methodology.md:112` — superseded; stated / provisional / silent / contested — `architecture/schema-spec.md:123` — retired; jurisdiction "three-cell-state" — `architecture/d0139-amendment-1.md:163` — historical design.
- **Status:** RULED (reading unratified)

### pass
- **Means:** An adversarial pass, one row of `adversarial_passes`.
- **Authority:** Schema `adversarial_passes`.
- **Not:** a citation-mining run — no ruled replacement; a Co-1, T2 or Co-2 search run first — `governance/research-contract.yaml` R1 — no ruled replacement; a specifications pass — OR-14b — no ruled replacement; re-reading a figure — `extraction_follow_ups` (empty on 2026-12-07) — no ruled replacement; a style round or recheck sub-pass — skills, `schemas/doctrine_recheck.py` — no ruled replacement.
- **Status:** DERIVED; open: section 7 item 55

### persistence
- **Means:** "tracking where they can be found for reference which is our version of persistence": the retrieval-log manifest line (URL, time, status, byte count, sha256), not the file. A large retrieved file, or text extracted from it, is not committed; an artefact that a search-execution or admission gate must find is committed.
- **Authority:** "Owner statement 2026-11-06 (fifth) — log where a large source was retrieved from; do not commit the file" (PS:5130, ACTION (1) and (2) at PS:5137); `CLAUDE.md` §5(c).
- **Not:** committing every retrieved payload to the repository — the earlier convention the fifth entry of 2026-11-06 narrows — superseded for large files. `CLAUDE.md:418-420` ("Persist whatever comes back through `retrieval_log.fetch()` … R10's persistence requirement", for a Wayback snapshot) is not stale: `fetch()` writes the manifest line.
- **Status:** RULED

### phase
- **Means:** No single sense governs. Live senses: a pipeline stage in the owner's words ("the judgment phase will adjudicate", PS:9108); a research-contract rule's timing (`phases:` and `phase: before-admitting`, `governance/research-contract.yaml:51`, `:61`); a search phase ("Co-1 pass", see **Co-1**; R1's Co-1-first run); a dated step of a schema remediation ("2026-09-27 (phase 2)", `governance/pipeline-contract.yaml:151`; "phase 2b", `governance/pipeline-contract.yaml:162`); a workplan phase (A, B, C …).
- **Authority:** None picks one; `CLAUDE.md` §3 calls the units of the spine stages.
- **Not:** qualify every use; for a pipeline stage the ruled word is "stage" (`CLAUDE.md` §3, D-0167).
- **Status:** OWNER DECISION NEEDED; open: section 7 item 45

### population
- **Means:** Retired as the name of the identity disability-lens: write "identity".
- **Authority:** Owner ruling 2026-08-28 (PS:2454: "Population" is retired vocabulary); `CLAUDE.md` §6.
- **Not:** the identity disability-lens — "population codes (MOB, VIS, DEM, NDV, etc.)" at `skills/voice-style_SKILL.md:201`, "disability lens (population, …)" at `.claude/skills/run-pipeline/SKILL.md:434`, `scripts/db.py` `--population` arguments — write "identity"; the design-scale value `population` — `specifications.design_scale` `CHECK` — stands, see **design scale**; a study's participants or served group — `evidence_population_match.study_population`, `.target_population` — stands (PS:4463).
- **Status:** RULED

### position
- **Means:** An item's number in its code: "it is the item's position in its category". What orders the items is open.
- **Authority:** Twelfth entry.
- **Not:** `evidence_source_authors.position` — an author's order in a source (part of its UNIQUE key) — name the column; a positional `[REF:{slug}:{NN}]` endnote marker — `_archived/data/decisions/decision_register.yaml:818` — retired.
- **Status:** RULED; the column: DERIVED; open: section 7 item 1

### practice
- **Means:** As a category noun, replaced by "provision" (the sixth entry's ACTION 3, the recorder's, after the owner's "so long as we ensure that the term provision is being used for qualitative/spatial").
- **Authority:** Sixth entry.
- **Not:** practice as a kind of parameter — first entry, reading 6 — superseded; practice-value — `governance/held-tensions.md:318` — that document's sense; the practitioner practice-stream (Co-3) — `governance/tier-system.md:115` — that document's sense; "best practice" and "most common practice" — section 3, unaffected.
- **Status:** RULED (reading unratified)

### profile
- **Means:** No governing sense for the bare word.
- **Authority:** None; `weighting_profile` is a schema object.
- **Not:** the group evidence is about — `governance/functional-taxonomy.md:209` (Layer 2 codes) — write "identity"; one person's axis values — armature, superseded; audience emphasis — the table `weighting_profile` — name the table; the evidence make-up of a parameter-by-disability-lens — `governance/evidence-methodology.md:158` — no ruled replacement.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 27

### reading
- **Means:** In data-model prose, one reading of a source: a `source_scans` row ("a record of each READING of a source", migration 103 header); a reading owed is a `v_reading_owed` row, a reading deferred a `reading_deferrals` row (empty on 2026-12-07). "Scan" names the same thing in object names (`record-scan`, `v_scan_ledger`).
- **Authority:** Schema `source_scans`, `v_reading_owed`, `reading_deferrals`; `scripts/migrations/103_source_scans_and_ledger.sql:2`.
- **Not:** the ledger's "Readings, each the recorder's and unratified" — the recorder's interpretation of the owner's words — always so headed, never a `source_scans` row; a full-scope reading in OR-11a — the `source_scans.text_scope` sense.
- **Status:** DERIVED

### register
- **Means:** No governing sense; each use names a different list or a voice.
- **Authority:** None.
- **Not:** the owner decision register — `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md` §8; the retired-vocabulary register — `governance/retired-vocabulary.yaml`; the decision register — `_archived/data/decisions/decision_register.yaml` (archived); the base concept register — ledger 2026-11-06; the claim-strength register map — `governance/evidence-architecture.md`; the prose register — prose-style-checker skill — no ruled replacement; the linguistic register of a form — the column `term_aliases.usage_type` (see **jurisdiction code**).
- **Status:** OWNER DECISION NEEDED; open: section 7 item 25

### render
- **Means:** The render stage: book surfaces read from the database when rendered. No committed file is one.
- **Authority:** Owner 2026-08-27 (`CLAUDE.md` §3).
- **Not:** committed generated files — `governance/check-registry.yaml:29-35` — stale, contradicts the ruling; a stage-map membership value (`weighting_profile: render`) — `governance/stage-map.yaml` — a table's stage.
- **Status:** RULED

### row
- **Means:** A table row (the eighth entry's "a column and a row in a table").
- **Authority:** Eighth entry.
- **Not:** no other live sense was found.
- **Status:** RULED

### slug
- **Means:** A research topic, a `slugs` row. It guides searches, not what is mined from a source.
- **Authority:** Schema `slugs`; `governance/research-contract.yaml:322` (owner 2026-10-09).
- **Not:** the slug part of a session stem or branch — `CLAUDE.md:438` — ordinary; an attestation file stem — `CLAUDE.md:97` — an artefact name; one population per slug — `governance/population-taxonomy.md:136` — superseded; a URL segment, entity id or parameter name — `architecture/schema-spec.md:69`, `architecture/schema-reconciliation.md:51` — historical.
- **Status:** DERIVED

### specification and determination
- **Means:** *Specification* names the specification stage, and `specifications` the table whose row records the determination for one parameter-by-disability-lens (answer, marker, state); the owner also uses "specifications" for the umbrella (section 1) and for the item page ("specification in book and item pages now are the same idea", PS:4827; the continuation "in that it tells you the correct way to design something" is overridden by the owner's 2026-11-14 statement that the project "does not claim with own authority that something is the correct way to design but instead simply showcases the best/ideal value/approach/datum for the parameter in whatever context it's in" (PS:6837, owner 2026-11-14); the ledger's ACTION for determination: "do not describe it as the project deciding how to design", PS:7222). *Determination*, in the owner's words, is an act: "determination means to determine the ideal within the context of all evidence factors and consequently what to choose and how to grade quality of evidence for it" (PS:7212); its result is "not so much a strict computation as a contextual adjudication" (owner, 2026-12-14, answer 3; delegated resolution OD-136): the engine computes the state and the marker (owner, 2026-09-09), and where context decides which value is the ideal, an Opus-class-or-above model chooses by pointing at recorded figures with its reason, never typing a value (`CLAUDE.md` §6).
- **Authority:** D-0167 (decided by the owner); schema `specifications`; `CLAUDE.md` §6; "Owner statement 2026-11-14 (last) — what "determination" means"; PS:6837 (owner 2026-11-14, no authority claimed); "Owner rulings 2026-10-30 — best practice, the specification page and rendering (from the ramp-slope session)", limited by PS:6837; tenth entry, reading 2; "Owner answers 2026-12-14", answer 3, and delegated resolution OD-136.
- **Not:** "not a stage but a table" — `decisions/DR-2026-08-24-scaffolding-is-phase-specific.md:235` — superseded; a per-(item × population) record rolling up into an item — `governance/conceptual-model.md:93` — retired; the singular `specification` entity table — `architecture/schema-spec.md:215` — never shipped; a Part-4 marked value — `governance/mission-and-epistemics.md:136` — and a "BPC item asserting a numerical specification value" — `governance/project-instructions-v10_14.md:63` — retired, write "determination"; a model typing a determination's value, state or marker — `.claude/skills/cross-population-conflict-mapper/SKILL.md:19` — none may: the value points at a recorded figure, the state and marker are computed; a judgment-stage soundness verdict — the judgment stage's own; the parameter-by-disability-lens itself — eighth entry's provisional word, superseded.
- **Status:** RULED; whether "determination" stays the noun, and what the engine computes without a quantity: OWNER DECISION NEEDED, open: section 7 items 5, 9

### stage
- **Means:** One of the pipeline stages named in `governance/pipeline-contract.yaml` `stages:` and rendered as `CLAUDE.md` §3's SPINE line.
- **Authority:** D-0167 (decided by the owner; `decisions/DR-2026-08-27-seven-stage-spine-base-is-first.md`); owner 2026-08-27 (`CLAUDE.md` §3); `governance/pipeline-contract.yaml:18`, held by the blocking check `claude_md_spine`.
- **Not:** an earlier stage list — `decisions/DR-2026-07-13-pipeline-contract.md:24`, `decisions/DR-2026-08-24-scaffolding-is-phase-specific.md:235` — superseded; "collection" as a stage — retired (section 6); a workplan phase (Stage 0, A, B, C, 0.5, 4.3) — `governance/doctrine-recheck.md:28`, `governance/migration-survival.md:16` — see **phase**; a building-project design stage — `schemas/enums.py:264` (`DesignStage`) — name the enum; the adherence log's "stage N" — `governance/pipeline-contract.yaml:342` — no ruled replacement; "provisional is a stage" — the owner's answer 10 of 2026-10-30 (PS:4833), `.claude/skills/run-pipeline/SKILL.md:443` — OD-10 reads it as a reading's status; the column is `specifications.state`. The owner's "judgment phase" (PS:9108) means a stage; see **phase**.
- **Status:** RULED; open: section 7 item 45

### standard
- **Means:** No single sense governs. Live senses: a published standard as a source (`evidence_sources.source_type = 'standard'`; its number in `evidence_sources.standard_number` and `source_locators.standard_number`, its name in `research_code_leads.standard_name`); an evidence type (`standard_eb`, computed by `derive_tier` from its scope); the project's rules file `references/project-standards.md` (the ledger); "built-environment standards" in the book's subject (`CLAUDE.md` §9).
- **Authority:** Schema for the columns; `schemas/tier_derivation.py` for `standard_eb`; none for the bare word.
- **Not:** "national standards" against "international standards" for `standard_eb` — `schemas/enums.py:127` — see **T2**; name the column or the file.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 46

### substrate
- **Means:** Reserved for construction material (an element's substrate).
- **Authority:** Owner ruling 2026-08-27 (PS:2206-2208).
- **Not:** a pipeline layer or "not a stage" — retired (D-0167); a data store or extraction table — `governance/pipeline-contract.yaml:201`, `decisions/RATIFICATION-PACKAGE-2026-07-12.md` — name the table.
- **Status:** RULED

### surface
- **Means:** Always qualified: *book surfaces* are rendered output (`CLAUDE.md` §3, after the owner's 2026-08-27 render ruling); the *reading surface* is the files a session reads (`CLAUDE.md` §7).
- **Authority:** Owner 2026-08-27 (`CLAUDE.md` §3) for book surfaces; `CLAUDE.md` §7 for the reading surface.
- **Not:** a deployment surface (claude.ai chat) — `architecture/project-architecture-guidebook-v2.3.md:9` — stale.
- **Status:** CLAUDE.md; book surfaces: RULED

### synthesis
- **Means:** The synthesis stage: what the judgments say together ("synthesize judgments", owner 2026-08-27).
- **Authority:** `CLAUDE.md` §3; D-0167; `governance/pipeline-contract.yaml` `stages:`.
- **Not:** a T2 source kind — `CLAUDE.md:370` ("**T2** synthesis"), `governance/evidence-architecture.md:42`, `governance/tier-system.md` — no ruled replacement; the whole guidebook — `governance/mission-and-epistemics.md:153` — ordinary English; the BPC field `best_practice_synthesis` — see **best practice**.
- **Status:** RULED; open: section 7 item 53

### term
- **Means:** A `terms` row: a canonical concept in the controlled vocabulary.
- **Authority:** Schema `terms`.
- **Not:** a verbatim phrase from a source — an `observed_terms` row; a search term — the column `search_executions.terms_used`; the owner's "terms/parameters" — name the table.
- **Status:** DERIVED

### tombstone
- **Means:** No governing sense: a metaphor with several live uses. A superseded source ("Refuse to file new work against a SUPERSEDED source (a tombstone)", `scripts/db.py:13569`); a retired lead ("RETIRED leads are tombstones", `scripts/db.py:4829`); an empty table kept because a committed data migration writes it ("It survives as an EMPTY tombstone", `scripts/migrations/062_locators_carry_bibliography.sql:32`); a writer-retired column kept and NULLed forward ("They stay in the schema as tombstones", `scripts/migrations/063_authors_are_derived.sql:44-45`; PS:841, PS:891; `schemas/evidence_source.py:41`); a never-reissued identifier (`scripts/migrations/082_locator_screened_out.sql:44`, after migration 076).
- **Authority:** None.
- **Not:** no ruled replacement for any of them.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 20

### value
- **Means:** A number recorded in a determination or extraction (`specifications.value_min`, `value_max`; `source_value_extractions.claimed_value`).
- **Authority:** Schema.
- **Not:** moral values — ordinary English; value/process/figure/goal — superseded by `figure_role`; "value" versus "finding" — name the `figure_role`; the owner's "values/approaches/data" — see **approach**.
- **Status:** DERIVED

---

## 3. Evidence words

### access need
- **Means:** What the environment must do for a person (ICF environmental factors); one of the disability-lenses, with identity and ICF code.
- **Authority:** Owner 2026-08-25 (`access_needs.design_obligation`, PS:1119); owner ruling 2026-08-28 (`CLAUDE.md` §6); first and thirteenth entries.
- **Not:** a tagging "Axis 1" — `governance/population-taxonomy.md:23` — retired with axes; a group of people — `governance/population-taxonomy.md:16` — superseded; a person's own functional needs — `governance/mission-and-epistemics.md:62` — no ruled replacement (Person Mode).
- **Status:** RULED; open: section 7 item 53

### ALL
- **Means:** Not an identity. A determination for everyone is `design_scale = 'universal'`, held once.
- **Authority:** OD-31 ("Owner answers 2026-11-12 (fourth set) — OD-31 (a provision under a disability heading that names no one; ALL) and OD-36 (the harm ordering)").
- **Not:** a scope marker or an identity a figure reaches — `governance/population-taxonomy.md:64`, OR-1b — superseded; "universal applicability", "all stages" — `schemas/enums.py:482`, `:273`, `:286`; an umbrella identity in coverage — `.claude/commands/batch-done.md:111`. The `base_taxonomy_identity` row `ALL` is still `active` (data, against OD-31).
- **Status:** RULED

### anchor
- **Means:** To ground a determination in evidence: "all evidence tiers can be used to anchor a best practice claim, but the strength of the claim is weighted by their tier"; the marker grades the strength, and T4 to T6 are walled off from full-strength anchoring.
- **Authority:** Owner directive 2026-07-20 (decision record `decisions/DR-2026-07-20-weighted-strength-anchor-model.md:4-5`); `governance/tier-system.md` §8; `CLAUDE.md` §6.
- **Not:** a confirmed source that citation mining or a supersession check starts from ("anchor source") — citation-miner skill, `.claude/skills/run-pipeline/SKILL.md:143`, `scripts/db.py:1753`, `supersession_check.anchor_tier` (empty on 2026-12-07) — live, named by no ruling; NON-ANCHORING as a grain-directness outcome — `governance/evidence-architecture.md:82` — not a render gate; ICF anchor columns of the retired `axes` layer — retired; a quote that fixes a ledger pointer, `file_anchor`, `cultural_claim_anchor`, the `scratchpad/CURRENT` "anchor" — name the column or file.
- **Status:** RULED; the mining sense: OWNER DECISION NEEDED, open: section 7 item 12

### axis
- **Means:** Ordinary English only (a dimension). Never the name or code of a vocabulary layer.
- **Authority:** Owner 2026-08-18 (`CLAUDE.md` rule 0, "a bad coined term"); PS:800; owner ruling 2026-09-13 ("'AX-' for ICF should never ever exist anywhere").
- **Not:** the ICF-demand layer `axes`, `AX-*` codes, `axis_code` — retired; `governance/functional-taxonomy.md:139` and `terms.scope_note` AX- values still carry it; "Axis 1" / "Axis-2" — `governance/population-taxonomy.md:9`, `:23` — write "access needs" for the first; "evidence axes" and `single_axis` — retired with the old convergence test; the enum value remains.
- **Status:** RULED

### best practice
- **Means:** The owner: "best practice = the best way to do something according to how it benefits the intended group"; "the most accommodating/gentle best practice"; "the best/ideal value/approach/datum for the parameter in whatever context it's in". Best practice, ideal and most accommodating are one definition. It is an output of the determination, not a label on an input; where only code informs it, code determines it; where research shows the more accommodating value leads to worse results, the research wins.
- **Authority:** "Owner rulings 2026-10-30 — best practice, the specification page and rendering (from the ramp-slope session)"; "Owner statement 2026-11-14 (last) — the project is radically transparent: it shows every value and source and claims no authority over the design" (PS:6837); "Owner statement 2026-11-14 (later still) — best practice, ideal and most accommodating are one definition"; "Owner statement 2026-11-14 (last) — where the only values are code, the code determines the best"; "Owner answer 2026-11-14 (last) — the most accommodating value stands unless research shows it leads to worse results". "Unification 2026-11-14 — best, most common, minimum; showing and grading" (not the owner's words) gathers them as U1, U6; delegated resolution OD-62 (no rename; RESOLVED UNDER DELEGATION, confirmed, ratified 2026-11-19).
- **Not:** the most common value — the owner's word is "most common practice" (PS:6573, PS:6652); selected by the evidence hierarchy — DR-2026-05-24 — superseded 2026-11-19; only Population-Mode anchored values at full strength — `governance/evidence-architecture.md:120` — stale; code-only best practice is an error — `governance/adversarial-use-framework.md:85`, `governance/mission-PROVISIONAL.md:49` — retired; a rung below "Ideal" — `.claude/skills/prose-style-checker/SKILL.md:6`, `:53` — retired; `best_practice_synthesis` as a required field — `skills/multilingual-research_SKILL.md:346` — no such database object; BPC (Best Practices Compendium) — frozen corpus; `v_best_practice` — the view of live `stated` and `provisional` specification rows (name kept, OD-62; empty on 2026-12-07).
- **Status:** RULED

### Co-1
- **Means:** The Co-1 level of the evidence ladder, co-primary with T1; defined in `governance/tier-system.md` §1 and `CLAUDE.md` §6 (read it there). A source is Co-1 only where its record names the co-production.
- **Authority:** `CLAUDE.md` §6 and its opening item 3; D-0178 (ACTIVE, decided by the owner: `co1_provenance` must name the co-production); `governance/tier-system.md` §1.
- **Not:** membership by venue alone — `governance/tier-system.md:16` read without D-0178 — superseded as a test; membership by peer review or organisational accountability — `governance/co1-operational.md:52` — not the warrant; "Co-1 is not a tier" — `schemas/base.py:67`, `schemas/enums.py:29` — storage wording; Co-1 counted as T1 — `governance/migration-survival.md:174` — co-primary, not identical; a hand-classified tier — citation-verifier skill — tier is computed; "Co-1 pass" — a search phase (see **phase**); "Co-1 Collaborator" — people (ENT-15, deferred); `CO-NNNN`, `-co.md` — change orders (section 5).
- **Status:** RULED

### Co-2
- **Means:** The Co-2 level of the evidence ladder, co-primary with T2; defined in `governance/tier-system.md` §1 (read it there).
- **Authority:** "Owner statements 2026-11-26 — one unified ecosystem …"; `governance/tier-system.md` §1; `derive_tier`.
- **Not:** `co2` inside T2's own row — `governance/tier-system.md:17` — Co-2 stands beside T2; "clinical reasoning (Co-2)" — functional-deficit-researcher skill — the project's own reasoning is not Co-2 (it is thin).
- **Status:** RULED

### co-production
- **Means:** Disabled people producing the evidence; the warrant of Co-1, which keeps them credited.
- **Authority:** D-0178 (ACTIVE, decided by the owner: a Co-1 tier is unwarranted unless `co1_provenance` names the co-production); `governance/tier-system.md` §1; `CLAUDE.md` §6 and its opening item 3.
- **Not:** disabled people co-producing the guidebook's synthesis — `governance/co1-operational.md:91` — inoperative; "Governance+code co-production" — PS:492 — a different rule (a governance document shipped with its code), with `governance/conceptual-model.md:7` a stale header carrying it; OT co-design at person scale — `governance/evidence-methodology.md` — that document's word is "co-design".
- **Status:** RULED

### code (as a tier)
- **Means:** `evidence_type = 'code'`, a statutory code; `derive_tier` computes its tier. See **code** (section 1) for the other senses.
- **Authority:** OD-70 (the tier is computed by `derive_tier`); `schemas/tier_derivation.py`.
- **Not:** see **code**.
- **Status:** RULED

### confidence
- **Means:** In evidence prose, what the marker grades; agreement between values does not raise it. As a column, the unrelated columns named `confidence` (derive them with the Conventions query, pattern `confidence`), each with its own `CHECK`.
- **Authority:** `governance/tier-system.md` §§5, 8; "Owner statement 2026-11-14 — convergence means values coming together"; for the columns, their `CHECK`s.
- **Not:** "the converged claim carries higher confidence" — `governance/evidence-methodology.md:245` — retired; a free-text confidence — `.claude/skills/functional-deficit-researcher/SKILL.md:164` — write the column's `CHECK` value; `mapping_confidence` — a live column of `identity_icf_map` with its own `CHECK` (name the column); the medical maps' column of that name was dropped by migration 138.
- **Status:** RULED; the columns: DERIVED

### convergent / convergence
- **Means:** Values coming together, from any tiers, within a 2% tolerance (set in the fifteenth set; the sixteenth set said "just ignore the 2% and convergence because it doesn't matter enough", PS:7440, and that the 2% survives as the working tolerance is the recorder's [ASSUMPTION], PS:7448). Convergence is evidence of most common practice, not of best practice, and does not raise a marker.
- **Authority:** "Owner statement 2026-11-14 — convergence means values coming together"; "Owner answers 2026-11-14 (fifteenth set) — OD-63 to OD-66" (2%); "Owner instruction 2026-11-14 (sixteenth set)" (PS:7440); `governance/tier-system.md` §3; `convergence_assessment.status` `CHECK`.
- **Not:** clinical and Co-1 agreement that "carries higher confidence" — `governance/evidence-methodology.md:245` — retired; two or more "evidence axes" as the route to `stated` — `governance/evidence-methodology.md:134` — retired; codes agreeing as "convergence of floors" — DR-2026-07-20 — superseded 2026-11-19, write "most common practice".
- **Status:** RULED (reading unratified), for the 2% only; the sense is RULED

### covered
- **Means:** "covered means that the source that has been listed in the database has been read and had information extracted from it then verified".
- **Authority:** "Owner rulings 2026-10-30 — best practice, the specification page and rendering (from the ramp-slope session)" (PS:4832).
- **Not:** an adversarial pass with a row per review angle — `.claude/skills/run-pipeline/SKILL.md:464` — no ruled replacement; a full reading covering a source and parameter — `.claude/skills/run-pipeline/SKILL.md:179` — no ruled replacement; search or jurisdiction coverage — see **coverage**.
- **Status:** RULED; open: section 7 item 55

### design scale
- **Means:** Whom a determination is for; one column of a specification, whose values are its `CHECK` (`specifications.design_scale`).
- **Authority:** Schema `specifications.design_scale` `CHECK`; OD-48 ("whom it is for"; "Referral 2026-11-13 — OD-48 what `design_scale = 'universal'` states", ANSWERED BY THE OWNER in "Owner ratification 2026-11-19 — …"); Item V (decision record `decisions/DR-2026-07-12-evidence-architecture-unification.md`) for the display names.
- **Not:** "Design Hierarchy", "Three-tier design hierarchy" — `governance/evidence-methodology.md:73`, `governance/adversarial-use-framework.md:31`, D-0003 (ACTIVE) — names Item V replaced with the Mode names; whether "tier" survives there is the ninth entry's [OPEN]; meanwhile "design-mode tier" (ninth entry ACTION 2); "tier values" — `architecture/schema-reconciliation.md:96` — historical; scale-directness — `governance/evidence-architecture.md:86` — no ruled replacement. The owner's word "individual" for the person value (2026-12-02) is recorded, not applied to the schema.
- **Status:** DERIVED; design-mode Tier 0/1/2 and scale-directness: open: section 7 item 6

### divergent
- **Means:** Two or more sets of values that each converge, on different values; differing floors that can all be met are not divergent.
- **Authority:** "Owner statement 2026-11-14 — convergence means values coming together"; OR-6b ("Owner rulings 2026-10-29 (second) — …"), taken as OD-66 (d)'s registered recommendation by "Owner instruction 2026-11-14 (sixteenth set) — the convergence and render details are not the owner's to decide; lenses for code values are assigned in the evidence stage" (PS:7440; that closure is the recorder's [ASSUMPTION], PS:7448, and the fifteenth set left (d) "not answered", PS:7418).
- **Not:** any disagreement between two tiers — OR-6, OR-6c (PS:6378) — narrowed by OD-66 (d).
- **Status:** RULED (reading unratified): the closure of OD-66 (d) is the recorder's

### floor
- **Means:** No single sense governs. For the lowest figure the guidebook shows, the owner's later word is **minimum**; the other live senses are compounds that name their thing.
- **Authority:** None fixes "floor" for the figure: "Owner statement 2026-11-14 (last) — three terms: best, most common and floor" (the reading "code floor" is the recorder's); "Unification 2026-11-14 …" (not the owner's words) U3 uses "minimum".
- **Not:** codes agreeing as the "regulatory floor" — `decisions/DR-2026-07-12-evidence-cell-state-schema-reconciliation.md` (item 2, superseded in part 2026-11-19) — write "most common practice"; "convergence of floors" — DR-2026-07-20 — superseded; "most-accommodating floor selection" — `decisions/DR-2026-07-21-evidence-architecture-option-a-execution.md:33` — live, no supersession recorded (its amendment at :147 keeps the rule); only the word "floor" for the values is the stale use; a source's "at least" figure ("floor claim") — OR-6b, OR-22, `governance/owner-browser.yaml:359-360`, `:781` — no ruled replacement; `code_floor_only` — a flag (T6-only basis), see **regulatory stratum**; `floor_mean()` — the integer floor of a mean; `min_items`, `no_floor`, `floor_basis` — registry fields for how many subjects a check must examine (`CLAUDE.md` rule 7a); the model floor — DR-2026-06-10, `CLAUDE.md` §6 ("Opus-class-or-above floor"); identifier floor — the spent-identifier high-water mark.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 13

### freshness window
- **Means:** No governing sense: Co-1 re-verification has one period in `governance/time-model.md:117` (A9) and another in `governance/legal-regulatory.md:57` (A11), both marked CANONICAL.
- **Authority:** None; tier doctrine needs the owner (`CLAUDE.md` §8).
- **Not:** no other sense.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 28

### functional demand
- **Means:** The person's functional demand (ICF body functions and activities), the opposite side from an access need's obligation; its layer is retired and has no table.
- **Authority:** Owner 2026-08-25 (PS:1118, PS:1122).
- **Not:** a demand the environment places — `governance/functional-taxonomy.md:140`, `:148` — retired.
- **Status:** RULED

### grey
- **Means:** Grey-literature basis; how it is marked is held in `governance/tier-system.md` §5 (read it there). `derive_tier` computes `evidence_type = 'grey'` to its tier. A commissioned report that nothing outside its authors reviewed is grey unless a disability institute published it ("grey unless it's a disability institute", owner, 2026-12-24, OD-172); REF-01126 is the one exception ("make it an exception, tier 3 research", owner, 2026-12-24). A disability institute's report is tier 2 ("those should be t2", owner, 2026-12-24, OD-175). So are the letters, policy statements and methods of disability organisations that were graded grey ("Move all four to tier 2", owner, 2026-12-24, OD-176).
- **Authority:** `governance/tier-system.md` §5; "Owner correction 2026-11-14 (last) — the warning triangle replaces the circle for a value from a grey or unverified source"; `derive_tier`.
- **Not:** a quasi-tier beside the ladder — `governance/functional-taxonomy.md:359` — superseded; ○ for grey — the stale marker carriers (see **marker**). Which stored fact (`evidence_type`, `source_type`, `grey_flag`, `metadata_quality`) makes a basis grey at another tier is not ruled.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 15

### held figure
- **Means:** A value figure from a source that does not fix a cell's state, asking for more than the answer shown: it stands beside the answer, named in the value's note, until a session judges it the same case or records the condition that makes it a special case. From a verified source that is not grey.
- **Authority:** the coordinating session's reading (2026-12-26) of the owner's 2026-11-14 and 2026-12-14 words, unratified; `scripts/assess/assess_cell.py` (`_beside_note`, `judgeable_refs`).
- **Not:** a held source (one the project already has on file); a conditioned claim, which is a branch.
- **Status:** RULED (reading unratified)

### independent
- **Means:** No sense governs across uses.
- **Authority:** None.
- **Not:** independent evidentiary roots — DR-2026-07-13 genealogy (roots-count superseded in part 2026-11-19); the ICCT verdict INDEPENDENT ("different physical variables") — DR-2026-07-20 ICCT; an adversarial pass by another model — DR-2026-09-26 (OQ-1 open); the adversarial review angle `L3-independence` — `adversarial_findings.lens`; the use-mode "independent / assisted / collective" — `governance/functional-taxonomy.md:349` — retired-live.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 18

### insufficient
- **Means:** A relation from a finding to the baseline it says is not enough: an insufficient finding says the code is insufficient, supplies no value, and is first-class evidence. Stored as the `extraction_relations.relation` value `insufficient`.
- **Authority:** "Owner ruling 2026-09-13 — a finding that a CODE is insufficient supplies no value, and is still first-class evidence" (PS:3221); `extraction_relations` DDL comment and `CHECK`.
- **Not:** a finding that is itself weak — the reading rejected in the same entry.
- **Status:** RULED

### ladder
- **Means:** Unqualified, the evidence ladder of `governance/tier-system.md` §1.
- **Authority:** Ninth entry, reading 1 (the recorder's: "the evidence ladder (T1 to T6, with Co-1 and Co-2 beside it, `governance/tier-system.md`)"); "the ratified ladder" (PS:3101); `CLAUDE.md` rule 8 ("a tier from the ladder").
- **Not:** "The owner's articulation of the full ladder" — the heading the record's author wrote at `decisions/DR-2026-07-13-person-mode-functional-capacity-not-population-range.md:9`, over the owner's words at `:13-15`, which do not use the word — the design scales, see **design scale**; the old evidence ladder (T2 = NGO/DPO guidance) — see **tier** — retired; `case_studies.evidence_quality_tier` and `financial_evidence_tier` (empty on 2026-12-07) — separate scales, name the column.
- **Status:** RULED (reading unratified)

### marker
- **Means:** The evidence glyph a shown value carries. The mapping from tier and basis to glyph is held only in `governance/tier-system.md` §5 and restated in `CLAUDE.md` §6; read it there. `governance/tier-system.md` §8 calls the markers "bands".
- **Authority:** "Registration 2026-11-14 — OD-57 to OD-62: the term-resolution plan's open questions, referred to the owner" and its answers; "Owner answers 2026-11-14 (fifteenth set) — OD-63 to OD-66"; "Owner correction 2026-11-14 (last) — the warning triangle replaces the circle for a value from a grey or unverified source"; schema `specifications.marker` `CHECK`; `schemas/tier_derivation.py` `band()` (T-117 landed in commit 5570c7f with migration 168; `governance/tier-system.md:81` still says it has not, and is stale).
- **Not:** another mapping — `governance/mission-and-epistemics.md:136`, `governance/owner-browser.yaml:810`, `governance/grounds.md:61-62`, `governance/evidence-architecture.md:82`, `.claude/skills/evidence-auditor/SKILL.md:45-47`, `:55`, `.claude/skills/run-pipeline/SKILL.md:162-163`, `:202`, `:404`, `.claude/skills/cross-population-conflict-mapper/SKILL.md:166`, `architecture/navigation-modes.md:3`, `:301`, `architecture/page-templates.md:3`, `architecture/schema-reconciliation.md:56`, `governance/retired-vocabulary.yaml:993-996` — stale, read §5; marker as a state — the architecture files above — retired; "band", "weak band" — `.claude/skills/evidence-auditor/SKILL.md:47`, run-pipeline skill — write "marker" (`CLAUDE.md` §6 "Markers (owner, 2026-11-14 …)"; band ordinals in weighting, "Owner ruling 2026-09-13 — the derived-figure weighting function: mean of band ordinals, ROUNDED DOWN", keep their name); glyphs for jurisdiction presence — `architecture/page-templates.md:145` — no ruled replacement; display marker `[BEST-PRACTICE-PENDING]`, build-state marker, lived-experience marker — no ruled replacement.
- **Status:** RULED; open: section 7 item 55

### minimum
- **Means:** The least accommodating value in the parameter's accessibility direction, over the code stratum, or over all identified values where there is no code data; a factual data point shown beside the mode, median and maximum. It may be the numerically highest figure.
- **Authority:** "Owner answer 2026-11-14 — the minimum is the code stratum's lowest value, or the lowest identified value where there is no code data"; "Owner statement 2026-11-14 (last) — the figures run in the parameter's accessibility direction; the minimum may be the highest number"; "Unification 2026-11-14 …" (not the owner's words) U3, U4.
- **Not:** the numerically lowest figure — withdrawn ([CORRECTION], PS:6893); a source's "minimum" or "at least" — no ruled replacement (see **floor**); the prose rung "Ideal → Best Practice → Acceptable → Minimum" — `.claude/skills/prose-style-checker/SKILL.md:6`, `:53` — retired (OD-60); `is_code_minimum` "code minimum (Tier 6)" — `architecture/d0139-amendment-1.md:153` — historical.
- **Status:** RULED; the code stratum's membership: OWNER DECISION NEEDED, open: section 7 items 13, 14

### mode
- **Means:** Ruled senses, told apart by form: "Universal Mode", "Population Mode", "Person Mode" are the display names of the design scales; "the mode" of a figure set is the statistical mode (most common practice).
- **Authority:** Item V (decision record `decisions/DR-2026-07-12-evidence-architecture-unification.md:78`, ratified 2026-07-13); "Owner statement 2026-11-14 (after "acceptable") — the project holds four data points: minimum, mode, median, maximum"; "Unification 2026-11-14 …" (not the owner's words) U4.
- **Not:** Mode P, Mode S, MODE-S-ONLY — retired (section 6), `mode_s_trigger` still carries it; `source_scans.mode` — see **catalogue**; INLINE / BATCH, integrity Mode 1–3, matcher and script modes — no ruled replacement; navigation, reading, audience and teaching modes — `architecture/navigation-modes.md` — no ruled replacement; "all three modes" for identity, access need and ICF — the owner ruling of 2026-08-25 (PS:1235-1237), renamed by the thirteenth entry — write "disability-lens"; `design_mode` values `population_based` / `person_specific` — architecture files — historical.
- **Status:** RULED; open: section 7 items 6, 56

### most common practice
- **Means:** Where the identified values come together (convergence, within 2%); the mode of the values shown. Distinct from best practice.
- **Authority:** "Owner statement 2026-11-14 — convergence means values coming together"; the owner's words "it helps define most common practice (which isn't same as best practice)" (PS:6573) and "convergence is not evidence of best practice but most common practice" (PS:6652); "Owner rulings 2026-10-30 — best practice, the specification page and rendering (from the ramp-slope session)" ("best practice =/= most common or agreed upon"); "Unification 2026-11-14 …" (not the owner's words) U2.
- **Not:** the regulatory floor — `decisions/DR-2026-07-12-evidence-cell-state-schema-reconciliation.md` (item 2) — superseded in part 2026-11-19. "Within 2%" carries the convergent entry's caveat on the 2%.
- **Status:** RULED

### proxy
- **Means:** Schema senses: the match grade `PROXY` in `evidence_population_match.match_grade`, and a determination resting on inference (`specifications.rests_on_proxy_inference`). Whether every PROXY grade makes a value thin is open ("**Not yet ruled (owner):** … whether every PROXY grade makes a value thin", `governance/tier-system.md:80`).
- **Authority:** The two schema objects.
- **Not:** a search a candidate was misfiled on — ledger 2026-09-26 — no ruled replacement; coverage proxy — `governance/population-taxonomy.md:47` — superseded.
- **Status:** DERIVED; open: section 7 item 49

### regulatory stratum
- **Means:** The tiers `CLAUDE.md` §6 names "the regulatory stratum, walled off from full-strength anchoring"; grey literature stating a code's value belongs there ("If T3-grey is the same value as T6, I think T3-grey is not T3 but T6"). A value whose basis lies only there is flagged `regulatory_stratum_only`, and `code_floor_only` where the basis is T6 alone; how it is marked is `governance/tier-system.md` §5 (read it there).
- **Authority:** "Owner ruling 2026-09-13 — grey literature that states a code's value is regulatory stratum, not independent evidence" (PS:3259); `governance/tier-system.md` §§1, 5, 8; `CLAUDE.md` §6; schema `specifications.regulatory_stratum_only`, `code_floor_only`.
- **Not:** STRONG / MODERATE / EMERGING / ABSENT — evidence-auditor skill — a retired strength scale; claim-generality strata and matrix strata — no ruled replacement; sampling strata — ordinary statistics; "code stratum" for the minimum — membership unruled (see **minimum**).
- **Status:** RULED; the columns: DERIVED; open: section 7 item 56

### root
- **Means:** The origin of a value: an in-corpus root is `root_ref_id` (FK to `evidence_sources`); `root_id` points only into `external_root_registry` (FK; empty on 2026-12-07, so no external root is recorded yet). A figure whose `root_type` is `committee_assertion` and which names another work (`root_ref_id` or `echo_of`) is taken from a rule and shows the rule's mark where that is weaker (OD-180, `governance/tier-system.md` §5).
- **Authority:** The two foreign keys on `source_value_extractions`; migration 114; "Recording 2026-10-14 — the root registry: a `root_id` references the registry and nothing else" (RULINGS R24, adopted under the owner's delegation).
- **Not:** `root_id` resolving to a ref_id — superseded (PS:4450).
- **Status:** DERIVED

### same case
- **Means:** A session's judgment that a held figure is about the same element, setting and measurement as the figure that states a cell's answer, for every group they are recorded for. Stored as the `extraction_relations.relation` value `same_case_as`, with its reason in `judged_reason` (migration 182); withdrawn, never deleted, by giving `withdrawn_reason`. It is the project's judgment, never a claim of the source, and the engine then takes the held figure as the answer unless a limit the answer states on its other side stops it or it is in another unit. No session records one where a finding of worse results at the more accommodating value is recorded.
- **Authority:** the coordinating session's reading (2026-12-26) of the owner's 2026-11-14 and 2026-12-14 words, unratified; `extraction_relations` `CHECK`; `assess_cell.judged_same_case`.
- **Not:** `confirms` — a source's study confirming a rule's figure; `exceeds` — the source's own claim that the other value is more than needed.
- **Status:** RULED (reading unratified)

### T2
- **Means:** The evidence-ladder level T2, defined in `governance/tier-system.md` §1 (read it there); `derive_tier` computes which evidence types and scopes reach it.
- **Authority:** OD-70 (the tier is computed by `derive_tier`); `governance/tier-system.md` §1; `schemas/tier_derivation.py`.
- **Not:** a disability-led NGO or DPO publication as T2 by issuer alone — multilingual-research skill, `governance/research-contract.yaml:69-71`, `governance/time-model.md:118` — retired ladder; a disability-led lived-experience publication is Co-1, and a named-organisation evidence-based standard (a DPO guideline, a professional-body standard, or a disability organisation's restatement of a norm, filed `standard_eb` with scope `national`) is T2 (`governance/tier-system.md` §1 stream (b); "Owner answer 2026-12-07 — a disability organisation's restatement of a norm is T2", PS:9512); "international standards" for `standard_eb` — `schemas/enums.py:127` — `derive_tier` gives national and international scopes different tiers; "T2" as a command or review id — `CLAUDE.md:150` — see section 5, T-n.
- **Status:** RULED

### T3
- **Means:** The evidence-ladder level T3, defined in `governance/tier-system.md` §1 (read it there); `derive_tier` computes which evidence types reach it.
- **Authority:** OD-70; `governance/tier-system.md` §1; `schemas/tier_derivation.py`.
- **Not:** "grey primary" alone — `CLAUDE.md:371` — narrower than §1; systematic reviews — `governance/time-model.md:120` — retired ladder; `(3, "sr_meta")` — `schemas/temporal.py:410` — a pair `derive_tier` cannot produce; `clinical` = "OT intervention-tested" — `schemas/enums.py:123` — stale comment.
- **Status:** RULED

### thin
- **Means:** A basis that does not directly concern the people the value is shown for and is conjecture, including the project's own inferences; how it is marked is `governance/tier-system.md` §5. For a figure shown for a group its source does not name: thin if and only if no source recorded in the repository establishes the connection between the group and the figure (a contextual lens link with no `connection_ref_id`), which is a call for targeted research and connection mining.
- **Authority:** "Owner statement 2026-11-14 (last) — thin means the evidence does not directly concern the people served and is conjecture"; "Owner statement 2026-11-14 (last) — the project's own inferences are conjecture and carry the triangle"; "Owner answers 2026-12-14 (second)" answer 3 and its addendum; "Owner answers 2026-12-14 (third)" answer 2; `governance/tier-system.md` §5.
- **Not:** few sources ("thin base", `[THIN BASE]`) — `.claude/skills/evidence-auditor/SKILL.md:47`, gap-driven-mining and multilingual-research skills — retired; "THIN-BASE disclosure" — `governance/population-taxonomy.md:47`, `governance/adversarial-use-framework.md:103`, `:121` — superseded; search status THIN — `governance/jurisdiction-philosophy.md:58` — no ruled replacement. Whether a `provisional` state is thin in this sense is not yet ruled (`governance/tier-system.md:80`; see **provisional**), nor whether every PROXY grade is (see **proxy**).
- **Status:** RULED; open: section 7 items 47, 49

### umbrella
- **Means:** A need may be keyed on an umbrella identity and on its members, both; an umbrella is barred only where it erases its members' differences.
- **Authority:** "Owner answer 2026-11-21 (second) — a need may be keyed on an umbrella identity and on its members, both"; RULE 2026-07-23 ("umbrellas are bad when they erase differences"); `CLAUDE.md` §6.
- **Not:** a WHO ICF block ("classification umbrellas", the owner's 2026-11-22 words; delegated resolution OD-74, confirmed with corrections) — the recorder reads the umbrellas as the WHO ICF blocks (PS:8426, [ASSUMPTION]); the owner's umbrella of specifications — section 1.
- **Status:** RULED (reading unratified: which question "3" answered)

### universal
- **Means:** As a design scale, a determination for everyone (OD-48); as an adjective, inclusion of persons with disabilities.
- **Authority:** OD-48 (ANSWERED BY THE OWNER, 2026-11-19); `CLAUDE.md` §9; OD-31 (`design_scale = 'universal'` replaces identity `ALL`).
- **Not:** universal design as code compliance, "the floor" — `governance/mission-and-epistemics.md:66`, `governance/mission-PROVISIONAL.md:117`, `schemas/enums.py:249`, `governance/legal-regulatory.md:53` — stale against OD-48; Universal Mode as the home of determinations resting only on the regulatory stratum — `governance/evidence-architecture.md:121` — superseded.
- **Status:** RULED

### unverified
- **Means:** For the warning sign: a source that could not be retrieved, stored `verification_status = 'UNVERIFIED'`.
- **Authority:** "Owner statement 2026-11-14 (last) — grey, thin and unverified sources are kept, and carry a triangle warning"; `governance/tier-system.md` §5.
- **Not:** ○ for unverified — `.claude/skills/evidence-auditor/SKILL.md:47`, `:55`, `.claude/skills/run-pipeline/SKILL.md:162-163`, `:202` — retired; `UNVERIFIED-1`, `UNVERIFIED-2` — retired (section 6); a retrieved source stored UNVERIFIED for identity or edition — OD-99, answered 2026-12-06 (it takes ⚠; not yet built).
- **Status:** RULED; the retrieved-but-unconfirmed sense: OWNER DECISION NEEDED, open: section 7 item 16

### verified
- **Means:** Depends on the column. A source's `verification_status = 'VERIFIED'`: the document was obtained and its recorded metadata read from it. An extraction's `extraction_status = 'verified'`: the figure, or the statement about a provision, was checked against a recorded full-scope reading, by a second reader who did not write it (since 2026-12-25; findings 697 and 716). The two are independent.
- **Authority:** D-0157 (ACTIVE, owner directive 2026-08-04); OR-11a ("Owner rulings 2026-10-29 (second) — OR-8, OR-1b, OR-4, OR-6b, OR-7, OR-9, OR-10, OR-11a, OR-11b, OR-12a, OR-12b, OR-13, OR-14, OR-15 and OR-16 answered"); "Owner rulings 2026-12-26" OD-191; schema `CHECK`s on `evidence_sources.verification_status` and `source_value_extractions.extraction_status`.
- **Not:** existence only — DR-2026-05-13, `governance/project-instructions-v10_14.md:148` — superseded; numbered suffixes (`VERIFIED-1` and the rest) — retired (section 6); alias provenance VERIFIED-GLOSSARY / -NATIVE / -CROSS — a separate vocabulary (DR-2026-07-25); "reviewed" — see **reviewed**.
- **Status:** RULED; the columns: DERIVED

---

## 4. Keys and enum values whose meaning differs by table

### backfill
- **Means:** On `search_executions.backfill`, a flag that a search row was reconstructed after the fact rather than logged as it happened.
- **Authority:** `CHECK` on `search_executions.backfill`; R8 in `governance/research-contract.yaml` ("Never delete or backfill them").
- **Not:** a retrieval made now for an old source — `scripts/research/retrieval_log.py:2396` — no ruled replacement; a back-fill reading — `source_scans` — no ruled replacement; filling NULLs in a new column — migration headers — no ruled replacement. None of these is the act R8 forbids.
- **Status:** DERIVED; open: section 7 item 57

### base
- **Means:** The base stage: the vocabularies and registries every other stage points into, standing where the owner would otherwise ask for a topic directly ("base is the substitute for me asking for a research topic directly"); it grounds itself.
- **Authority:** D-0167 (PS:2306); `CLAUDE.md:10`; PS:8127 (owner 2026-11-20); "Owner statements 2026-11-06 (seventh) — the base grounds itself; base vocabulary is not verified and stored in evidence".
- **Not:** "base is not a stage" — PS:2849 — stale; `extraction_relations.input_role = 'base'` — schema `CHECK` — name the column value; an alias "base route", a git diff base (`@BASE@`) — qualify.
- **Status:** RULED

### catalogue
- **Means:** Schema-held senses, no ruling between them: a permitted external vocabulary file a term may be minted from (`terms.catalogue`, whose value is the file path), and the list of active parameters up to a version that a reading is made against (`source_scans.mode`, `catalogue_version`).
- **Authority:** DDL of `terms` and `source_scans`; `scripts/db.py:9422`, `:2443`.
- **Not:** the base stage's registries in general — `.claude/skills/run-pipeline/SKILL.md:62` — no ruled replacement; the misuse-vector list — `schemas/adversarial_use.py:6` — that file's own sense.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 19

### claim_type
- **Means:** Columns of that name with different vocabularies: the kind of figure an extraction holds, and the kind of claim a reasoning-document citation makes (`reasoning_doc_citations` empty on 2026-12-07).
- **Authority:** `CHECK`s on `source_value_extractions.claim_type` and `reasoning_doc_citations.claim_type`.
- **Not:** the ruled "category of judgment item" — owner 2026-08-27 — adjacent, not the same; `spec_value_probes.claim_type` — DR-2026-05-10 — table absent.
- **Status:** DERIVED

### coverage
- **Means:** What the logged searches reach, derived by the `v_coverage_*` views (list them: `select name from sqlite_master where name like 'v_coverage%'`).
- **Authority:** The `v_coverage_*` views; PS:4344 (correction 2026-09-28).
- **Not:** the frozen grid table `search_coverage` — PS:4341 — absent from the schema; a source being covered — see **covered**. `v_coverage_lens` keeps its name (thirteenth entry, ACTION 3).
- **Status:** DERIVED

### current_session
- **Means:** The Claude chat session running now, named by `scratchpad/CURRENT` as a database session stem.
- **Authority:** Seventh entry (what a session is); `CLAUDE.md` §7 (the `CURRENT` anchor).
- **Not:** the function `current_session()` — `scripts/run_checks.py:197` — returns the `LATEST` continuity pointer (the previous session); `session_pointer: LATEST-RESEARCH` — `governance/check-registry.yaml:418` — the previous research session.
- **Status:** RULED; the `scratchpad/CURRENT` anchor: CLAUDE.md

### deferred
- **Means:** Depends on the column, each with its own vocabulary or comment. Derive the homes rather than trust a list: columns named for it, the Conventions query with pattern `%defer%`; tables whose `CHECK` admits the value, `select name from sqlite_master where type='table' and (sql like '%''DEFERRED''%' or sql like '%''deferred''%')`. Read each column's `CHECK` or DDL comment for its sense.
- **Authority:** Each column's `CHECK` or DDL; R6 in `governance/research-contract.yaml` for searches.
- **Not:** a findings channel — R6 — findings go in `findings_note`; connection status DEFERRED — `.claude/skills/session-consolidator/SKILL.md:60` — the `CHECK` has `CONSUMED-DEFERRED` (`connections` empty on 2026-12-07); a search-log disposition — `.claude/skills/multilingual-research/SKILL.md:331` — retired.
- **Status:** DERIVED

### domain
- **Means:** A column: on `terms`, a class a term is filed under; on `conflicts` (empty on 2026-12-07), a skill's prose label for the parameter; `DOMAIN` as an `alias_type`. Neither `terms.domain` nor `conflicts.domain` has a `CHECK`.
- **Authority:** DDL of `terms`, `conflicts`, `term_aliases`; `dbcore.NON_QUANTITY_DOMAINS`.
- **Not:** the owner's category — first entry, reading 2 [ASSUMPTION], OD-69 — unratified as to items, see **category**.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 22

### icf_code
- **Means:** A column holding a real ICF code, a foreign key into `base_icf` on every table that carries it; a disability-lens column where it attaches a row to a group.
- **Authority:** FKs to `base_icf(icf_code)`; migration 081; hierarchy migration 167.
- **Not:** an `AX-*` demand code — pre-081 records — retired; "registry to point at yet" (`scripts/db.py:2787`), "`base_icf` holds no hierarchy" (`scripts/db.py:11933`), "a real ICF b/d code" (`scripts/db.py:1685`) — stale help text.
- **Status:** DERIVED

### issue register
- **Means:** "a register for future fixing", where "the same issues repeated across different sessions" go "into the same log row with a count of how many times it has occurred and a pointer to the session where it occurred": the software rows of `gaps`, each with one `gap_occurrences` row per time the problem happened and one `gap_handfixes` row per cell changed by hand because of it. `db.py load-issues` fills it from a session's folder and `db.py issues` reads it (`v_issue_register`; the count is computed).
- **Authority:** "Owner statement 2026-12-23 — a research routine across jurisdictions and topics, an issue register, and Opus hand fixes"; migration 180. That it is the `gaps` table is the recorder's design (`workplan/2026-12-23-research-routine/PLAN.md` section 3).
- **Not:** a list of faults only: a refusal that was right is a row too, closed as such.
- **Status:** RULED; the design unratified

### jurisdiction code
- **Means:** A code in `base_jurisdictions.jurisdiction_code`: upper case; a country's code is its ISO 3166-1 alpha-3 code (`USA`, `GBR`, `KOR`; owner, 2026-12-15, "alpha-3", OD-163); `EU`, `UN`, `INT` and `ISO` are meta codes, not countries, and keep their own: `ISO` is an ISO-published standard and `INT` a work spanning jurisdictions without being one. The database holds no foreign key into `base_jurisdictions` except its own `parent_code`; the `jurisdiction` columns of other tables carry no key and no shape `CHECK` (derive them with the Conventions query, pattern `jurisdiction`), so the `CHECK` that holds a country's code to three letters binds `base_jurisdictions` only. Outside the schema, the blocking check `jurisdiction_db_vocabulary` (`scripts/audit/jurisdiction_db_vocabulary.py`) fails an undeclared code in every `jurisdiction` column it reads except `source_locators.jurisdiction`, which it does not read (free text); it only reports an undeclared code in `term_aliases`, and it does not test `lang_jur_map` (candidate jurisdictions) for undeclared codes. What those three columns must hold is not ruled.
- **Authority:** `CHECK` of `base_jurisdictions`; the blocking check `jurisdiction_db_vocabulary`; "Owner answers 2026-12-15 (sixth)" ("alpha-3", OD-163), applied by migration 179 and recorded in "Applied 2026-12-16 — country codes renamed to ISO 3166-1 alpha-3 (OD-163)", whose table is the one home of old-to-new. It supersedes "Owner ruling 2026-09-18 — UK is canonical" (INT and ISO, PS:3706-3707, the recorder's text; `lang_jur_map` left as a scope decision and `term_aliases` left for a ruling, PS:3710-3720, stand).
- **Not:** a country's former two-letter code (`UK`, `US`, `KR`) — the table no longer holds it and the check refuses it as undeclared; `MULTI` — `economics_entries.jurisdiction` comment — the ruled code for a cross-jurisdiction work is `INT`; a register label (`colloquial`) in `term_aliases.jurisdiction` — PS:3718-3720 — one row, whose `usage_type` is NULL although `term_aliases.usage_type` admits `colloquial` (owner statements 2026-11-06 (sixth)) — left for a ruling; the jurisdiction set as a fixed number — `schemas/enums.py:10`, `governance/legal-regulatory.md:83` — derive it from `v_research_scope`.
- **Status:** RULED; the `base_jurisdictions` codes and the audited columns: DERIVED; what the exempt and report-only columns hold: OWNER DECISION NEEDED, open: section 7 item 21

### kind
- **Means:** In the check registry, the path class that selects checks for a diff; in a table, a typed sort of row whose vocabulary is that column's `CHECK`.
- **Authority:** `kinds:` in `governance/check-registry.yaml`; `kind:` in `governance/pipeline-contract.yaml`; the `CHECK`s on the columns the Conventions query returns for patterns `kind` and `%\_kind` (with `escape '\'`).
- **Not:** a registry kind used as a column value, or the reverse — name the file or table; a check-level kind absent from `kinds:` — `governance/check-registry.yaml:508` — it selects nothing.
- **Status:** DERIVED

### language code
- **Means:** An ISO 639-1 code; stored case differs by table.
- **Authority:** DDL of `observed_terms`, `term_aliases`, `lang_jur_map`; migration `132_language_fold`; `scripts/db.py:8792`.
- **Not:** "uppercase (EN, FR)" — `scripts/db.py:3280` — true of that argument only; compare case-folded.
- **Status:** DERIVED

### match_grade and value_match
- **Means:** Grades of how directly a source matches: `evidence_population_match.match_grade` for the group served; `reasoning_doc_citations.value_match` and `claim_match` for value and claim (`reasoning_doc_citations` empty on 2026-12-07). Shared words (EXACT, PARTIAL) are different scales.
- **Authority:** `CHECK`s on those columns; `governance/evidence-architecture.md:86`.
- **Not:** a PROXY grade read as a proxy inference — `specifications.rests_on_proxy_inference` (see **proxy**); "grade" for a shown value's marker — PS:7320 — write "marker".
- **Status:** DERIVED

### outcome
- **Means:** A column holding the result of one act; derive the columns with the Conventions query, pattern `outcome`, and read each one's `CHECK` (some have none, and are free text). `supersession_check` and `gap_mining` are empty on 2026-12-07.
- **Authority:** The `CHECK`s on those columns.
- **Not:** an outcome measure in "parameter × population × outcome" — DR-2026-05-24 — retired with that key.
- **Status:** DERIVED

### owed
- **Means:** Depends on the view: a language and jurisdiction combination the research scope requires (`v_research_scope`), or a source-by-parameter reading not yet done (`v_reading_owed`).
- **Authority:** Both views; OR-8 for research scope.
- **Not:** `v_research_scope` as "the ONE home" of owed — its own comment — a second view holds the reading sense; name the view.
- **Status:** DERIVED

### pending
- **Means:** Depends on the column. On `specifications.state`, one of the states of a parameter-by-disability-lens (`CLAUDE.md` §6 lists it); no ruling gives it a meaning beyond the `CHECK`. On `identity_need_icf.state`, a triple proposed and awaiting the owner's review (its `CHECK` refuses `reviewed_at` on a pending row). On `supersession_check.outcome` (empty on 2026-12-07), "the explicit terminal state for incomplete checks" (`.claude/skills/supersession-audit/SKILL.md:33`). Elsewhere: work not yet run (`evidence_sources.citation_mining_status`, `data_capture_status`); an unapplied connection (`connections.status`, empty on 2026-12-07).
- **Authority:** Each column's `CHECK`; delegated resolution OD-08 ("Delegated resolution 2026-11-12 — OD-08 what an absent cell means", RESOLVED UNDER DELEGATION, CHECK not required: "No determination row is stored for a cell without a figure", PS:5509).
- **Not:** a search-log disposition — `.claude/skills/multilingual-research/SKILL.md:330` — retired; ratification "PENDING" in prose — no ruled replacement; `pending_assessment` — a `convergence_assessment.status` value, not this; `[UNVERIFIED-PENDING]`, "CHECK: pending" — name what is pending; a grey-only basis as `pending` ("T3-grey alone is `pending`", `governance/tier-system.md:105`, after `governance/evidence-methodology.md` §2.2) — stale against tier-system §5, where a grey basis shows its value with the warning sign. What the database holds: `specifications` rows with state `pending` exist, and none is live (`select state, retired_at is null, count(*) from specifications group by 1,2`); so how a live pending row behaves, and whether OD-08 holds of new rows, is unproven.
- **Status:** DERIVED; what `specifications.state = 'pending'` means beyond the `CHECK`: OWNER DECISION NEEDED, open: section 7 items 8, 48

### provisional
- **Means:** On `specifications.state`, a state of a parameter-by-disability-lens; the owner selected "Strength: 'provisional' = thin evidence; a re-read is a reading's own status" (OD-10). On `identity_need_icf.state`, a triple the owner accepted with a review note (its `CHECK` ties the state to `review_note`).
- **Authority:** OD-10 ("Owner answers 2026-11-12 (second set) — OD-28, OD-10, OD-34, OD-13, OD-32, OD-09, OD-27, OD-35"); `specifications.state` and `identity_need_icf.state` `CHECK`s. Whether OD-10's "thin" is the owner's later "thin" (see **thin**) is not ruled (`governance/tier-system.md:80`).
- **Not:** a re-read owed — a reading's own status (OD-10); "a stage" — PS:4833, `.claude/skills/run-pipeline/SKILL.md:443` — a state, not a stage; Co-1-only synthesis — `governance/pre-stage-a-decisions.md:69` — superseded (Co-1 alone can be `stated`); "rich enough to produce a qualified claim" — `governance/evidence-methodology.md:121` — stale gloss, not OD-10's words; a cell whose evidence is code only (T4–T6) — `governance/evidence-methodology.md` §2.3 as it stood before 2026-12-14 — superseded: such a cell is `stated` (OD-96), and `provisional` stays for T3-clinical-alone and for a proxy determination; `slugs.status` PROVISIONAL, a retired decision status (now PROPOSED), document and link statuses — see **status**. No live `specifications` row holds it (see **pending** for the command).
- **Status:** RULED; whether OD-10's thin is the later thin: OWNER DECISION NEEDED, open: section 7 item 47

### ref_id
- **Means:** The global source identifier, minted by `dbcore.next_ref_id(conn)` over the union of every table holding one.
- **Authority:** `scripts/dbcore.py` `def next_ref_id`, held by the check `identifier_floor_audit`; `CLAUDE.md` §4.
- **Not:** `citation_mining.global_ref_id` — the same value under another name; `local_ref_id` — the per-slug label — `.claude/skills/citation-miner/SKILL.md:299`; a `Co1-NN` id — `schemas/evidence_source.py:89` — never minted; a positional `[REF:{slug}:{NN}]` endnote — retired (see **position**).
- **Status:** DERIVED

### reviewed
- **Means:** A value meaning a person checked the row: on `source_value_extractions.extraction_status`, an extraction; on `translations.status`, an English rendering (with reviewer and date, `CLAUDE.md` item 2); on `identity_need_icf`, `reviewed_at` set by the owner's review.
- **Authority:** The `CHECK`s and DDL of those tables.
- **Not:** `verified` — section 3; a historical `review_status` — `architecture/schema-spec.md:326` — retired design.
- **Status:** DERIVED

### role
- **Means:** A column naming the part a row plays in a link (a language's role for a jurisdiction, a source's role in a specification or a convergence, an author's role); derive the columns with the Conventions query, pattern `role`. Its vocabulary is that column's `CHECK`, where it has one. `figure_role` and `input_role` are separate columns.
- **Authority:** The `CHECK`s on those columns.
- **Not:** the reader role (person with disability, advocate, architect and the rest) — first and thirteenth entries — a **reader-lens**, stored in no `role` column; population applicability — `architecture/d0139-amendment-1.md:205` — retired design.
- **Status:** DERIVED

### scope
- **Means:** Depends on the column: `evidence_sources.scope` is the study-design control value that, with the evidence type, derives the tier; `source_scans.text_scope` is how much of a source a reading covered; `lang_jur_map.scope_status` and `v_research_scope` hold the research scope (which language and jurisdiction combinations are owed); `search_executions.target_scope` is what a search sought.
- **Authority:** The `CHECK`s in those tables; `schemas/tier_derivation.py`; OD-04 ("Owner answers 2026-11-12 — OD-04 (research scope), …"); delegated resolution OD-112 for research scope (RESOLVED UNDER DELEGATION, confirmed with corrections, PS:9047).
- **Not:** "in scope" meaning not superseded — `v_scan_ledger` — no ruled replacement; "out-of-scope" as a processing block — no ruled replacement; a source's claimed coverage written into `evidence_sources.scope` — breaks tier derivation; `ALL` as a "scope marker" — see **ALL**; unqualified "in scope" — name the view or column.
- **Status:** DERIVED; open: section 7 item 57

### source
- **Means:** In evidence prose, an admitted document: one `evidence_sources` row carrying its reference ID. A place to look for evidence is a research target, not a source.
- **Authority:** D-0172 (decided by the owner: `base_sources` is a registry of research TARGETS); D-0168 (the evidence item is the source).
- **Not:** `base_sources` — a ruled target registry with no table today — the ruled word is "research target" (D-0172); `source_locators` — the clue store — see **lead**; `source_type` versus `evidence_type` versus `co1_source_type` — name the column meant; `standard_evidence_based`, `national_framework` — `governance/pre-stage-a-decisions.md:42` — retired spellings.
- **Status:** RULED

### state
- **Means:** A column holding a row's evidential or review state. On `specifications` it is the state of a parameter-by-disability-lens; on `identity_need_icf` it is the owner's review state of a triple, in the same words with different meanings.
- **Authority:** The `CHECK`s on `specifications.state` and `identity_need_icf.state`; tenth entry, reading 3 [ASSUMPTION: the owner did not touch the states]; thirteenth entry; migration 165 header.
- **Not:** "cell state" — `CLAUDE.md` section 6 (corrected in the pull request that added this file), `governance/mission-and-epistemics.md`, `governance/tier-system.md:105` — superseded; `pending` on a triple read as a specification's state — see **pending**; "provisional is a stage" — `.claude/skills/run-pipeline/SKILL.md:443` — a state is not a stage; "State:" meaning covered — `.claude/skills/run-pipeline/SKILL.md:441` — the owner's word is "covered" (PS:4832); a coded status value — `governance/pipeline-operations.md:102` — see **status**; launch state, collaborator state — `governance/time-model.md`, `governance/co1-operational.md` — no ruled replacement.
- **Status:** DERIVED; open: section 7 items 8, 57

### stated
- **Means:** The value `stated` of `specifications.state` (a state of a parameter-by-disability-lens) and of `identity_need_icf.state` (a triple the owner accepted; its `CHECK` requires `reviewed_at`). One sense is ruled: a cell whose evidence is code only (T4–T6) is `stated`, at its tier's marker (`governance/tier-system.md` §5), from one source up (OD-96: "Code-only answer is stated. Code is acceptable and can be used to ground specifications."); the weaker grade is its marker, not its state [reading, unratified: the ledger entry's reading 2]. No ruling gives `stated` a meaning beyond that and the `CHECK`; `CLAUDE.md` §6 lists it among the states.
- **Authority:** `specifications.state` and `identity_need_icf.state` `CHECK`s; `CLAUDE.md` §6; tenth and thirteenth entries; OD-96 ("Owner answer 2026-12-14 (seventh)").
- **Not:** a code-only cell held `provisional` or `pending` until two or three jurisdictions agree — `governance/evidence-methodology.md` §2.3 as it stood before 2026-12-14 — superseded by OD-96; how explicitly a source names a referent — `extraction_relations.stated` (its own `CHECK`); `STATED-ABSENT` — `v_scan_ledger`; "the evidence is sufficient for the answer" — no source; never a gloss. No live `specifications` row holds it.
- **Status:** RULED for a code-only cell (OD-96); otherwise OWNER DECISION NEEDED; the columns: DERIVED; open: section 7 item 48

### status
- **Means:** A column holding a row's lifecycle value. Its vocabulary is the `CHECK` of that table's `status` column and differs by table, in case as well as in words.
- **Authority:** The `CHECK` on each table's `status`; `dbcore.check_values(conn, table, 'status')`. `gaps.status` is a pattern `CHECK` (`LIKE 'OPEN%'` / `'CLOSED%'`), which `check_values` cannot list. Decisions and conflicts share one vocabulary (D-0161, D-0163, owner directives).
- **Not:** gap closure values no `gaps` row holds (the pattern `CHECK` admits any `CLOSED%` string, so it does not refuse them) — `.claude/skills/session-consolidator/SKILL.md:41`, `skills/adversarial-research_SKILL.md:25`, `governance/project-instructions-v10_14.md:100` — read what `gaps` holds (`select status, count(*) from gaps group by 1`); a retired decision word (WITHDRAWN, OPEN, PROVISIONAL as a status) — `governance/retired-vocabulary.yaml:824` — its successor is in that file; a hand-written `source_locators` status list — `scripts/dbcore.py:1360` — read the `CHECK`; a document's or decision record's **Status:** line — no vocabulary governs it, no ruled replacement; one spelling of the retired value across tables — none exists: PS:3545 itself names `base_parameters.status = 'retired'` and `source_locators.status = 'RETIRED'`, and `base_taxonomy_identity` says `deprecated`; read each `CHECK`.
- **Status:** DERIVED; open: section 7 item 57

### superseded
- **Means:** Depends on the column, and the first two below are opposite: on `evidence_sources.superseded_by_ref_id`, the same work entered twice (a mirror or re-entry); in `supersession_check.outcome` (empty on 2026-12-07), replaced by better or newer evidence. On decisions, conflicts and research leads, a lifecycle status with a named successor (D-0163). Derive every home rather than trust a list: the Conventions query with pattern `%supersed%`, and `select name from sqlite_master where type='table' and (sql like '%''SUPERSEDED''%' or sql like '%''superseded''%')`; read each column's DDL for its sense.
- **Authority:** DDL of those tables; D-0163 (owner directive).
- **Not:** "no supersede design" for determinations — `scripts/assess/assess_cell.py:2648` — stale since migration 083. For a duplicate source name `superseded_by_ref_id` and its target; for better evidence name the `supersession_check` row.
- **Status:** DERIVED

### tier_weights
- **Means:** A column of `weighting_profile` that holds audience foregrounding, not tier weights.
- **Authority:** The column's content; PS:3198; weighting is by band ordinals ("Owner ruling 2026-09-13 — the derived-figure weighting function: mean of band ordinals, ROUNDED DOWN").
- **Not:** numeric weights by tier — the name — never compute from it.
- **Status:** DERIVED

### verdict
- **Means:** The judgment an object records, in that object's own vocabulary: an adversarial finding, a determination gate, an attestation.
- **Authority:** `CHECK`s on `adversarial_findings.verdict`, `determination_gates.verdict`; the `verdict` enum in `schemas/attestation.schema.json`.
- **Not:** a tier verdict on an evidence item — superseded (OD-70: the tier is computed); a design claim — PS:7218 — see **claim**; a meta-script's zero-subject token — `architecture/meta-scripts-spec.md:167` — `CLAUDE.md` §5's token is NOTHING-IN-SCOPE.
- **Status:** DERIVED; open: section 7 item 10

---

## 5. Id spaces

Each entry gives the prefix, what it numbers, where its register lives, and its collisions. Ids are not listed.

### [A-Z]-NN, E-##, E-n
- **Means:** A code of this shape met in the corpus is prior-version item content, never a container (index: `_archived/references/part04-item-index.md`). The owner's new scheme is **code** (section 1): "we don't need to have the old letters", and the number is a position until the website is live.
- **Authority:** `CLAUDE.md` §7; second, third and twelfth entries.
- **Not:** entity type E-01 … — renamed ENT-## (`governance/conceptual-model.md`; DR-2026-07-21 entity-code rename); B1 epistemic requirement E-## — DR-2026-07-21 option-A execution; base-plan decision E1 … — ledger 2026-11-06 (second); render-contract element E0 … and rules E1, E4 — run-pipeline skill; economics evidence tier E-1 … — `skills/economics-researcher_SKILL.md:49` — qualify it (see **tier**); execution-register item E9 — `decisions/RATIFICATION-RECORD-2026-07-21.md`; access-need codes such as `A-SIZE` — `access_needs.need_code` — alphabetic, not item codes. Collisions: every `[A-Z]-NN` space with the new scheme.
- **Status:** RULED

### A-n (document number)
- **Means:** No default. A Stage A step of the CO-0007 workplan (`workplan/_superseded/workplan-co0007-v3.md`, hidden by `.ignore`; e.g. "A6. Evidence methodology", "A9. Time model unification"), still used in governance headers as a document number ("A11 Session 1", `governance/legal-regulatory.md:2`; "A6 §3.2", `governance/adversarial-use-framework.md:73`).
- **Authority:** None.
- **Not:** cite the document by path. Collisions: A6 the ratification action of `decisions/RATIFICATION-RECORD-2026-07-13.md:12` against A6 the evidence-methodology step; A30 an action row of `workplan/pipeline-state-graph/IDEAL-GRAPH.md:107`; access-need codes such as `A-SIZE`; prior-version item codes `A-NN`.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 50

### C-n (C7, C07)
- **Means:** No default. Spaces: `run_checks.py --selftest` C1 …; `scripts/tests/test_db_integrity.py` C01 …; the deleted validator `decision_capture.py` C1 … (D-0105); render-contract rules and render-audit checks; UI components C-01 … (`architecture/page-templates.md`); retired validate_db checks; B1 criteria C-n.n; ratification actions; the owner's new item codes (second entry) and prior-version C-NN.
- **Authority:** None.
- **Not:** C7 (selftest, registry basis refs) against C07 (test_db_integrity), one zero apart; C5 in `governance/retired-vocabulary.yaml:197` (test_db_integrity) against selftest C5; decision_capture C9 against selftest C9; C-04 as a new item, a prior item and a component. `CLAUDE.md:114` writes "`run_checks.py --selftest` C7"; name the file for the others.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 32

### CLM-n, LED-n
- **Means:** Atom ids of the pipeline-state-graph instrument, in `workplan/pipeline-state-graph/ATOMS.tsv` (with `atoms/*.jsonl`): a CLM atom is a claim read from `CLAUDE.md`, a LED atom one read from the ledger (each row cites its `source`). The ids also occur in `workplan/pipeline-state-graph/conflicts.yaml`, `IDEAL-GRAPH.md`, `CONFLICTS.md` and, for LED-n, in database text.
- **Authority:** None; the folder is a PROPOSED design (`workplan/pipeline-state-graph/IDEAL-GRAPH.md:3`).
- **Not:** cite with the folder ("pipeline-state-graph LED-001"). Collisions: none found with another space.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 34

### D-NNNN, D-n, DR
- **Means:** D-NNNN is a decision id in `decisions.decision_id`; a DR is a decision record, a file `decisions/DR-YYYY-MM-DD-slug.md`; rulings live in the ledger.
- **Authority:** Table `decisions`; `CLAUDE.md` §9.
- **Not:** a decision category D-DOCT … — `decisions.category` `CHECK` — a category, not an id; workplan data step D-n — 2026-10-23 workplan; catalogue decision D1 … — ledger 2026-10-09; Definition-of-Done line D-27, done-line D-02 — REMEDIATION-WORKPLAN §10; pre-Stage-A D-03 — superseded; lettered D-E, D-A …; doctrine delta id `D-2026-…` — `governance/doctrine-deltas.json`; design series D-NAV, D-TMPL, D-SCHEMA — architecture documents; directive D-1 — 2026-08-20 workplan. Cite each with its document. Collisions: D-2, D2, D-0002; D-03, D-0003; D-SCHEMA as category and series.
- **Status:** DERIVED

### document-local series (F-n, I-n, B-n, G-n, RC-n, CO-n)
- **Means:** No default; each code is defined only by the document that numbers it (findings, invariants, ratification items, architecture gaps G1 … of `decisions/RATIFICATION-PACKAGE-2026-07-12.md`, remediation classes of DR-2026-09-26, recheck ids of `schemas/doctrine_recheck.py`, change orders).
- **Authority:** None.
- **Not:** cite every such code with its document, e.g. "DR-2026-09-26 F5". Collisions: F5 and F5; I3 and I3; B1 and B1; RC4 and RC-004; CO-0009 and Co-1.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 34

### FDR
- **Means:** Functional Deficit Research (`references/fdr/`).
- **Authority:** Decision record DR-2026-07-13 H6 (`decisions/DR-2026-07-13-value-genealogy-and-derivation-handshake.md:43`), ratified by the owner (`decisions/RATIFICATION-RECORD-2026-07-13.md:12`); `architecture/schema-spec.md:733-734` records the rename.
- **Not:** Failure-Demand-Recovery — `architecture/schema-spec.md:731` (module `schemas/failure_demand_recovery.py`, not in the tree), `fdr_scenario` — write it in full; FDA — the functional-deficit-auditor skill (`scripts/db.py:10858`) — name the skill.
- **Status:** RULED

### GAP-n
- **Means:** A `gaps` row's id, `gaps.gap_id` (the register is the table; e.g. "closes GAP-298", `governance/tier-system.md:109`). Issues registered elsewhere were filed into it (`scripts/migrations/data_20261120045847_2026-11-20-file-open-issues-as-gaps.sql`).
- **Authority:** Table `gaps`; "Owner instruction 2026-11-20 — issues are filed in the `gaps` table, and a gap carries its resolution and where the solution came from".
- **Not:** an inline `[GAP: …]` mark in a ledger reading — a note, not an id; the architecture gaps G1 … — section 5, document-local series. Collisions: GAP-n against G-n.
- **Status:** DERIVED

### adversarial_findings.lens values (L-n, S-n)
- **Means:** The adversarial review angles: the values of `adversarial_findings.lens` (read them with the header's `check_values` command). The space has no ruled name and bare "lens" is not one; until the owner names it, cite "`adversarial_findings.lens` L1".
- **Authority:** `CHECK` on `adversarial_findings.lens`; thirteenth entry, reading 3 and its [OPEN]. The [OPEN]'s range differs from the `CHECK`; the `CHECK` governs.
- **Not:** L0–L4 as Layer 0–4 — `architecture/meta-scripts-spec.md` — the owner's word is "Layer"; test ids L01 … — test_db_integrity; S1, S3 in `architecture/page-templates.md` — undefined there; a disability-lens or a reader-lens — never.
- **Status:** DERIVED; the space's name: open: section 7 item 4

### OD-n, OQ-n
- **Means:** No default. The live owner decision register is `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md` §8, answered in the ledger; an older series sits in DR-2026-08-19 §9.
- **Authority:** None picks a default numbering.
- **Not:** DR-2026-08-19 §9 OD-n — mostly spent — cite with its date; plan decisions OD-A … OD-G — decided 2026-08-31; OQ-n — decision records. Collisions: OD-2 and OD-02; two OD-10s in `governance/pipeline-contract.yaml` (`:348` and the 2026-11-12 one in the `re_entry` text); OD-17 both pending (`:7`) and ratified (`:396`) in one file.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 30

### OI-n
- **Means:** An open item of the remediation plan, numbered in the table of `workplan/2026-11-12-bidirectional-pipeline/OPEN-ITEMS-PLAN.md` (from line 70); cited in `REMEDIATION-WORKPLAN.md`, `ISSUES-REGISTER.md`, the ledger and the gap-filing data migration.
- **Authority:** None; the file is a plan ("This is a plan; it resolves nothing", its line 3).
- **Not:** cite with the plan. Collisions: none found with another space.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 34

### OR-n, OW-n
- **Means:** Owner prompts of `workplan/2026-10-23-pipeline-resolution-workplan.md` §4, written as prompts in `governance/owner-browser.yaml`; the answers are ledger entries ("Owner rulings 2026-10-29 — OR-1, OR-2, OR-3, OR-5 and OR-6 answered" and its sequels).
- **Authority:** PS:4600, PS:4608.
- **Not:** no colliding space found.
- **Status:** RULED

### P1–P3, P1+P2+P3
- **Means:** No default. Spaces: gap priority (`gaps.priority` `CHECK`); jurisdiction ranking (ledger 2026-10-30, OD-04); integrity-protocol modes (DR-2026-07-13); pipeline-contract principles P-1 … (DR-2026-07-13); the P1.0 migration (071).
- **Authority:** None for bare P1; `gaps.priority` is DERIVED.
- **Not:** no ruled replacement; cite each with its space (the column, the ledger entry or the decision record).
- **Status:** OWNER DECISION NEEDED; open: section 7 item 33

### R-n
- **Means:** No default. Spaces: research-contract rules (`governance/research-contract.yaml`); RULINGS (`workplan/pipeline-state-graph/RULINGS.md`); spec-page render rules (`workplan/2026-10-30-ramp-spec-pages/reports/spec-page-design-requirements-2026-10-29.md`); owner rulings of 2026-08-18 and 2026-08-23 (DR-2026-08-19, DR-2026-08-24); audit items in code comments; schema representations (`architecture/schema-reconciliation.md`); project_rule R-NNNN and room ids R-ENT (architecture specs).
- **Authority:** None.
- **Not:** bare "R17" — `governance/owner-browser.yaml:603` — cite with its file (`workplan/pipeline-state-graph/RULINGS.md` or `governance/research-contract.yaml`). Collisions: R5, R6, R7, R8, R11, R17 each name more than one rule.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 31

### REQ-n
- **Means:** A requirement of the bidirectional-pipeline suite, numbered in "## 3. Requirement table: REQ-001 to REQ-100 and HS-A01 to HS-A18" of `workplan/2026-11-12-bidirectional-pipeline/01-handshake-ledger.md` (line 164); cited in `governance/pipeline-contract.yaml` `references:` lines (e.g. `:103`) and the task files.
- **Authority:** None; the file is an agonist draft (its line 3).
- **Not:** cite with the file ("HS-1 REQ-018", as `REMEDIATION-WORKPLAN.md` does). Collisions: none found with another space.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 34

### rule N, §N
- **Means:** Unqualified, a `CLAUDE.md` rule (§2) or section.
- **Authority:** `CLAUDE.md`.
- **Not:** Project Instructions standing rule #N — the highest `governance/project-instructions-v*.md` — name the file; "rule #7 fields" — gap-driven-mining skill — name the gap columns; Standing Rule 2 — `schemas/temporal.py` — no ruled replacement; earlier `CLAUDE.md` numbering (§2(b), rule 4b) in frozen ledger entries — historical.
- **Status:** CLAUDE.md; open: section 7 item 53

### T-n, Tn
- **Means:** An unqualified Tn is a level of the evidence ladder; register `governance/tier-system.md` §1.
- **Authority:** Ninth entry ("tier refers to a hierarchy, which is used in evidence tier typically") and its ACTION (1).
- **Not:** held tension [Tn] — `governance/held-tensions.md` — name the document; task T-n — `workplan/2026-10-23-pipeline-resolution-workplan.md` (glossed in `governance/owner-browser.yaml:120`) — name the workplan; task T-NNN — `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md` §3 — name the workplan; throughline T-NN — `architecture/d0139-amendment-2.md` — that document's own word; temporal validator check T-01 … — `governance/time-model.md` — historical; pre-Stage-A decision T-0n — `governance/pre-stage-a-decisions.md` — superseded; workplan throughlines T1–T5 — superseded; "tooling T1" — `governance/stage-map.yaml:71` — name the plan; the probe "T2" — `CLAUDE.md:150` — a command label in a brief; payload labels T0, T1 … — decision records. Collisions: Tn as tier, held tension, task and throughline; T-001 and T-01; T-NN matches the item-code pattern.
- **Status:** RULED (reading unratified)

### TERM-n
- **Means:** A `terms` row's id, `terms.term_id` (the register is the table).
- **Authority:** Table `terms`; `scripts/db.py` `def next_term_id`.
- **Not:** a written form — its `form_id` (see **form**). Collisions: width: stored ids carry three digits (`select min(length(term_id)), max(length(term_id)) from terms`), while `next_term_id` formats four (`{…:04d}`, fallback "TERM-0001") and a decision record's example passes "TERM-0012" (`decisions/DR-2026-08-19-research-restart-operative-instrument.md:851`), so TERM-012 and TERM-0012 can name one concept or two.
- **Status:** DERIVED

### TRIPLE-n
- **Means:** An `identity_need_icf` row named in a ledger review entry as the token `TRIPLE-<id>`, where `<id>` is `identity_need_icf.triple_id` (`scripts/db.py:2413`); `review-identity-need-icf` refuses a review heading that does not name the token.
- **Authority:** Table `identity_need_icf`; `scripts/db.py` `review-identity-need-icf`.
- **Not:** no colliding space found; T-n is a different space.
- **Status:** DERIVED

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
- `PCS` — a retired population code with conflicting expansions (post-concussion syndrome, post-COVID syndromes), crosswalked to COM by `scripts/migrations/data_20260913060346_2026-09-13-derivation-handshake.sql:25-34`, `:81`; no `base_taxonomy_identity` row holds it; a token of a deferred entry of `governance/retired-vocabulary.yaml` (`:865`), whose crosswalk still reads `{NEU,PCS}->BRAIN`. Never file by the string.

---

## 7. Owner decisions needed

Each item names its entries in bold. Each recommendation is the recorder's, marked "Recommendation", and is not a ruling. Per the eleventh entry, a hyphenated relationship term is proposed first, written `X-by-Y` for a crossing on the model of the owner's "parameter-by-lens"; a new word is proposed only where no relationship is named, and no ruled word ("minimum", "tier", "gate") is reused for another sense. Nothing here answers an [OPEN] item. The ledger's own open questions come first.

1. **code** — What orders the items within a category, and who judges it. Senses: none stated; the twelfth entry makes the number a position and leaves the ordering open. Carriers: PS:9688, PS:9691. Also named by **position**. Recommendation: name the order by its relationship, "item-by-category order", and, under `CLAUDE.md` rule 8, derive it or name its judge before any code is generated.
2. **code** — Who assigns a category's letter, and how a clash is settled. Senses: none stated (second entry, second [OPEN]; third entry's [OPEN]). Carriers: PS:9552, PS:9566. Also named by **category**. Recommendation: a "category-by-letter" assignment by a named judge, recorded with its warrant; no prior-version letter carries over.
3. **code** — What event counts as the website being "finally live". Senses: the owner's launch against a deploy of a preview (twelfth entry). Carriers: PS:9691. Also named by **live**. Recommendation: the owner names the launch event; until then every code is a position.
4. **lens** — The thirteenth entry's [OPEN], whole: "a name for the other senses of "lens" the sweep found: the adversarial review angles L1 to L8 and S1 to S3 held in `adversarial_findings.lens`, and the render lens of the run-pipeline skill" (PS:9705). The skill's render line (`.claude/skills/run-pipeline/SKILL.md:434`) reads "an audience lens and a disability lens (population, ICF, access need)"; whether that line is the [OPEN]'s render lens is the recorder's reading, unratified, and the render half stays open with the adversarial half. Also the methodological-viewpoint sense under **lens**. Carriers: `.claude/agents/antagonist.md:53`, `.claude/skills/run-pipeline/SKILL.md:464`. Also named by **adversarial_findings.lens values (L-n, S-n)**. Recommendation: "adversarial-lens", the thirteenth entry's own recommendation, for the angles; for the render lens, ask the owner which line is meant.
5. **specification and determination** — What the determination engine computes for a parameter where its question has no quantity. Senses: the first entry's second [OPEN], which the sixth entry leaves standing with "a parameter with no quantity" no longer in question. Carriers: PS:9534, PS:9610. Recommendation: ask whether the [OPEN] still has a subject; if not, record it closed.
6. **tier** — Design-mode "Tier 0/1/2". Senses: D-0003 and the skills that use it against Item V's reservation of "Tier N" for the evidence ladder; the ninth entry's [OPEN]. Carriers: `governance/legal-regulatory.md:53`, `governance/population-taxonomy.md:143`, `governance/evidence-methodology.md:406`, `skills/voice-style_SKILL.md:228`; PS:9651. Also named by **design scale** (with its scale-directness sense, `governance/evidence-architecture.md:86`) and **mode**. Recommendation: until answered, "design-mode tier" (ninth entry ACTION 2); if renamed, the schema's own column name `design_scale` with the Mode names for display; for scale-directness, "scale-by-population directness".
7. **element** — item and element. Senses: the owner's item (a ramp); OR-14 and OR-14b's element (a ramp whose page derives from its parameters); delegated resolution OD-49's element (a building component); `term_relations.kind` `element has parameter`, `element has provision` (`term_relations` empty on 2026-12-07); a page or render-contract element (E0 to E16). Carriers: PS:4651 (OR-14), PS:612, `.claude/skills/run-pipeline/SKILL.md:420`; the first entry's reading 1 [ASSUMPTION]. Also named by **item**. Recommendation: ask whether every item is an element term; if so, name its links "item-by-parameter" and "item-by-provision", otherwise keep `element has …`; "render-contract element" for E0 to E16.
8. **cell** — Names for the other crossings once called "cell", and for the identity, need and ICF triple. Senses: slug × jurisdiction × language coverage; a base cell; a source × parameter reading; the triple (schema: `identity_need_icf.triple_id`; CLI: "Propose one triple", `scripts/db.py:2391`; ledger: "a table of judged triples", PS:8153); the unit a search covers; a page content unit. Carriers: `decisions/DR-2026-07-24-lang-jur-map-roles.md:67`, `.claude/skills/multilingual-research/SKILL.md:60`, `governance/functional-taxonomy.md:400`, PS:5191, `scripts/migrations/142_deferred_acts_standing_by_cell.sql:19`, `scripts/migrations/165_identity_need_icf.sql:12`, `governance/audience-priority.md:108`. Also named by **pending** and **state**, which use the schema's "triple". Recommendation: "slug-by-jurisdiction-by-language", "concept-by-language-by-jurisdiction-by-form", "source-by-parameter" (already in migration 103's header), "search-by-target"; for the triple, the owner chooses between the schema's "triple" and "identity-by-need-by-ICF" (the table `identity_need_icf` keeps its name either way); the page content unit needs the owner's word.
9. **specification and determination** — determination as a noun. Senses: the answer, computed in its state and marker and adjudicated in its contextual choice (`CLAUDE.md` §6, owner 2026-09-09 and 2026-12-14; `determination_gates`, `v_determination_provenance`, `v_open_determination_gates`) and the owner's act (PS:7212) against "a stage's tools carry the stage's own name" (PS:7226, whose reading as a noun rule is an [ASSUMPTION]). Recommendation: keep "determination" for the act and its computed answer, and "specification" for the stage, the table, the umbrella and the item page; rename stage tools only if the owner confirms. No relationship is named, so no hyphenated term.
10. **claim** — bare "claim", and the sixth entry's "qualitative claim". Senses: `figure_role = 'claim'`; `claim_type` (its own entry); `adversarial_findings.claim_attacked`; Co-1 and T1 claim types; "qualitative claim"; "every claim row" in the render; a design claim (PS:7218). Carriers: `governance/evidence-architecture.md:41`, `.claude/skills/run-pipeline/SKILL.md:441`, PS:9615. Also named by **verdict**. Recommendation: never write bare "claim" in data-model prose; ask whether "qualitative claim" means any extraction with a qualitative `claim_type` or only a provision's statement (since the entry of 2026-12-09, an extraction naming the provision's term).
11. **item** — `<stage>-item` (evidence-item, judgment-item). Senses: the owner's ruling of 2026-08-27 ("just call them whatever their stage is and add -item", PS:1495; decided in D-0168 and D-0169, both ACTIVE) against the owner's 2026-12-07 item (the page subject). Whether the fifth entry supersedes the earlier ruling is its reading 1 [ASSUMPTION]. Carriers: PS:1495, `scripts/db.py`. Also named by **extraction**. Recommendation: ask the owner; meanwhile write "source" and "extraction", the nouns D-0168 equates them with.
12. **anchor** — the mining sense. Senses: evidence grounding a determination against a confirmed source that citation mining or a supersession check starts from. Carriers: `.claude/skills/run-pipeline/SKILL.md:143`, `scripts/db.py:1753`, `supersession_check.anchor_tier`. Recommendation: keep "anchor" for grounding (the owner's 2026-07-20 word); call the seed "citation-mining-source" and "supersession-check-source"; no column renamed.
13. **floor** — floor as a figure. Senses: the owner's "best, most common and floor" (read by the recorder as the code floor); the owner's later "minimum"; a source's "at least" figure. Carriers: PS:6761, `governance/mission-and-epistemics.md:46`, `:66`, `governance/owner-browser.yaml:359-360`, `:781`. Also named by **minimum**. Recommendation: "minimum" for the figure (the owner's word); name the column or the source's "at least" statement for a source's `>=` figure; "floor" only in compounds that name their thing.
14. **minimum** — The code stratum of the minimum. Senses: T6 only (PS:6947); T4 to T6 (PS:6976); T4 as the "code side" (PS:8791, OD-94 referred); a set `evidence_type='code'` cannot clear (PS:9383); `tier >= 4` (PS:9229). Recommendation: membership fixed once in `governance/tier-system.md` by owner answer, as "code-stratum minimum"; until then a query states which set it uses.
15. **grey** — which stored fact makes a basis grey. Senses: `evidence_type = 'grey'`, `source_type = 'grey'`, `grey_flag`, `metadata_quality = 'GREY'`; tier-system §5 says "grey (any tier, T3 grey included)". Recommendation: the owner names one column as the warning-sign trigger, read as "grey-basis" from that column only.
16. **unverified** — OD-99. Senses: could not be retrieved (owner 2026-10-21, "Owner statements 2026-10-21 (third)", PS:4540) against retrieved but identity or edition unconfirmed. Carriers: PS:8846. OD-99 was answered on 2026-12-06 (a retrieved but UNVERIFIED source takes ⚠; not yet built). Recommendation as written before that answer: if both take the warning sign, keep "unverified"; if only the first, name the second by its column.
17. **evidence** — where admission sits. Senses: `CLAUDE.md` §3 (evidence holds what was admitted) against the owner's 2026-11-28 statement that judgment determines admissibility; and the base-registry admission (`base_jurisdictions.admission_ref`). Carriers: `CLAUDE.md:260`, PS:9107-9109, `scripts/db.py:2599`. Also named by **admission**. Recommendation: the owner says which stage admits; name the two acts by the table or column that records each (**admission** is a ruled word, entry above), and the base act by `base_jurisdictions.admission_ref`.
18. **independent** — Senses: root independence; the ICCT verdict; an independent adversarial pass (OQ-1 open); the review angle `L3-independence`; a use-mode. Carriers: `governance/functional-taxonomy.md:349`. Recommendation: "root-independent", "variable-independent", "model-independent pass".
19. **catalogue** — Senses: a permitted external vocabulary file (`terms.catalogue`) against the active parameter list a reading is made against (`source_scans.mode`, `catalogue_version`); the base stage's registries in general. Carriers: `scripts/db.py:9422`, `:2443`, `.claude/skills/run-pipeline/SKILL.md:62`. Recommendation: "parameter-by-version list" for the reading sense in prose; keep "catalogue" for the vocabulary file; no column renamed.
20. **tombstone** — Senses: a superseded source (`scripts/db.py:13569`), a retired lead (`scripts/db.py:4829`), an empty kept table (migration 062), a writer-retired column kept and NULLed forward (migration 063, PS:841), a never-reissued identifier (migration 082). Recommendation: no relationship is named, so no hyphenated term; retire the metaphor and describe the thing in the sentence.
21. **jurisdiction code** — What the `jurisdiction` columns the blocking check does not gate must hold, and the `colloquial` row. Senses: the database keys no `jurisdiction` column to `base_jurisdictions` (its only foreign key is `parent_code`); the check `jurisdiction_db_vocabulary` exempts `source_locators.jurisdiction` (free text) and `lang_jur_map.jurisdiction` (candidates, a scope decision, PS:3710-3716) and only reports `term_aliases.jurisdiction`, where one row holds `colloquial` with `usage_type` NULL although `term_aliases.usage_type` admits `colloquial`. Carriers: PS:3718-3720, PS:5167, `scripts/audit/jurisdiction_db_vocabulary.py`. Recommendation: the owner says whether those columns hold only `base_jurisdictions` codes; for the row, the existing `usage_type` column takes the label and the jurisdiction cell is emptied; no new column.
22. **category** — category and OD-69. Senses: the owner's 2026-11-17 words, "the overall class of a parameter eg circulation for all the ones that deal with ramps and stairs and corridors and doors" (PS:7739), resolved under delegation as "a concept's topic area; the list is not fixed; held as rows extended by data with a warrant" and confirmed in the owner's ratification of 2026-11-19 (PS:8016-8018), which puts the category over parameters; against the 2026-12-07 example, "ramps are an item that can be found under the circulation category", which puts it over items; `terms.domain` holds the topic areas (first entry reading 2 [ASSUMPTION]); T-135 is held. Carriers: PS:7739, PS:7764, PS:8016-8018, PS:9091, PS:9102, `dbcore.NON_QUANTITY_DOMAINS`. Also named by **domain**. Recommendation: ask the owner whether a category groups parameters, items or both; until then "domain" names the column and "category" only the owner's sense.
23. **enforcement level** — Senses: the v2.3 1–5 spectrum; DR-2026-05-09 (level 3 a pre-commit hook); DR-2026-07-25 (level 3 non-blocking CI); the contract's `enforcement_level`. Carriers: `governance/pipeline-contract.yaml:10`, `schemas/pipeline_contract.py:68`, `governance/check-registry.yaml:797`. Recommendation: the registry `level:` alone names enforcement; where the spectrum is meant, write "enforcement-spectrum level N (architecture v2.3)".
24. **mining** — Senses: citation mining executed; extraction; gap-driven mining. Carriers: `governance/research-contract.yaml:322`, `governance/pipeline-operations.md:12`. Recommendation: never bare; "citation-mining", "gap-mining", and "extraction" for reading figures.
25. **register** — Senses: owner decision register, retired-vocabulary register, decision register (archived), base concept register, claim-strength register map, prose voice, linguistic register. Carriers: `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-WORKPLAN.md`, `governance/retired-vocabulary.yaml`, `governance/evidence-architecture.md:180`. Recommendation: never bare; "owner-decision register", "retired-vocabulary register"; the column `term_aliases.usage_type` for a form's register; ask the owner for the prose sense.
26. **pair** — Senses: a language and a jurisdiction; a source and a parameter; a jurisdiction and a standard; two parameters; an evidence type and a scope; an identity and a need. Carriers: run-pipeline, jurisdiction-tracker and connection-discovery skills; `schemas/tier_derivation.py`; delegated resolution OD-73. Recommendation: "language-by-jurisdiction", "source-by-parameter", "jurisdiction-by-standard", "parameter-by-parameter", "evidence_type-by-scope", "identity-by-need"; drop bare "pair".
27. **profile** — Senses: identity codes under the retired Layer 2; one person's axis values (superseded); audience emphasis (`weighting_profile`); evidence make-up. Carriers: `governance/functional-taxonomy.md:209`, `governance/evidence-methodology.md:158`. Recommendation: name the table `weighting_profile` for audience emphasis (no new word; "audience" is retired for that sense, in its own entry); "evidence-by-parameter-by-disability-lens make-up" for the last; retire bare "profile".
28. **freshness window** — Senses: Co-1 re-verification at one period against another. Carriers: `governance/time-model.md:117`, `governance/legal-regulatory.md:57`. Recommendation: the owner picks one figure and the other file points at the one that holds it (rule 5); no new word.
29. **umbrella** — Closed 2026-12-14: RULED (see **umbrella**; "Owner answer 2026-11-21 (second)"; RULE 2026-07-23).
30. **OD-n, OQ-n** — Senses: the DR-2026-08-19 §9 series; OD-A … OD-G; the 2026-11-12 register. Carriers: `governance/pipeline-contract.yaml:7`, `:183`, `:348`, `:396`. Recommendation: the REMEDIATION-WORKPLAN §8 register is the default; cite an older one as "OD-n (2026-08-19)".
31. **R-n** — Senses: the registers listed in the entry. Carriers: `governance/owner-browser.yaml:603`, `schemas/tier_derivation.py:7`, `schemas/evidence_state.py:11`. Recommendation: no bare R-n; cite "research-contract R17", "RULINGS R17", "render-rule R17".
32. **C-n (C7, C07)** — Senses: selftest, test_db_integrity, decision_capture, render contract, components, criteria, new item codes. Carriers: `governance/pipeline-operations.md:116`, `governance/retired-vocabulary.yaml:197`, `CLAUDE.md:114`. Recommendation: cite "selftest C7", "test_db_integrity C07", "decision_capture C9"; reserve bare `X-NN` for the owner's new item codes once the scheme is built.
33. **P1–P3, P1+P2+P3** — Senses: gap priority, jurisdiction ranking, integrity mode, contract principle, the P1.0 migration. Recommendation: "gap-priority P1", "jurisdiction-ranking P1+P2+P3", "integrity-mode P1".
34. **document-local series (F-n, I-n, B-n, G-n, RC-n, CO-n)** — Senses: each document's own numbering, including the workplan id spaces **CLM-n, LED-n** (pipeline-state-graph atoms), **OI-n** (open items) and **REQ-n** (requirements), which occur outside their documents. Recommendation: cite with the document ("DR-2026-09-26 F5", "pipeline-state-graph LED-001", "HS-1 REQ-018"); no new word.
35. **reader-lens** — Which roles beyond the owner's list ("person with disability, advocate, architect, etc."). Senses: the 2026-12-04 pilot's reading 3 (designer or architect, disabled reader, advocate, therapist, policymaker) is the recorder's; `governance/audience-priority.md:24` and `governance/evidence-architecture.md:163` hold other sets. Also named by **audience**. Recommendation: the owner confirms the list; it is then held in one place and pointed at.
36. **provision** — OD-31's clause sense. Senses: "a provision under a disability heading that names no one" (PS:6040), a clause of an instrument, beside the sixth entry's qualitative or spatial provision. Recommendation: ask whether OD-31's wording stands; if not, "clause" there, which the corpus already uses for a code's numbered text.
37. **adjudicate** — Senses: judgment supplies what evidence cannot determine (owner 2026-11-28); judgment adjudicates harvested concepts (`term_adjudications`); determining the best-supported figure (decision record DR-2026-07-21), which is computing a determination, placed by the owner at specification (PS:9483); settling escalated items (D-0188, owner-decided). The owner's answer 3 of 2026-12-14 ("a contextual adjudication") keeps the decision record's sense, at specification (OD-136). Recommendation: "figure-by-evidence adjudication" at specification and "term adjudication" at judgment.
38. **corpus** — Senses: the prior-version corpus; the admitted sources; the whole repository. Carriers: PS:2639, PS:4454, `CLAUDE.md` §7. Recommendation: never bare; "prior-version corpus" (PS:2639) for the first; ask the owner for the second.
39. **glossary** — Senses: the book's Glossary (PS:94); the ICF listing (`db.py icf-glossary`); the `glossary:` block of `governance/owner-browser.yaml`; this file. Carriers: PS:94, PS:8404, `scripts/db.py:2776`, `governance/owner-browser.yaml:36`, `architecture/navigation-modes.md:101`. Recommendation: "the book's Glossary" for the first, "ICF glossary" for the second, "owner-browser glossary" for the third, "`governance/glossary.md`" for this file.
40. **instrument** — Senses: the operative decision record; a code or standard a pass reads; the `term_aliases.attestation` value; a held tension's device; a screening query; a workplan apparatus. Carriers: `CLAUDE.md:21-22`, PS:5097, `governance/held-tensions.md:104`, `governance/mining-screens.yaml:8`, `governance/owner-browser.yaml:989`. Recommendation: "the operative instrument (DR-2026-08-19)" for the first; "standard" or "code" for the second; the column value by name; ask the owner for the others.
41. **lead** — Senses: a `source_locators` row; a `research_code_leads` row; a research lead met while working; a lead that records where to look. Carriers: `scripts/db.py:3146`, `:1855`, `CLAUDE.md:275`, `governance/research-contract.yaml:310`. Recommendation: name the table each time ("a `source_locators` row", "a `research_code_leads` row"); no new word.
42. **live** — Senses: the website live; a live owner statement; a row not retired; present in the database; in force; running; still present; the live schema or repo; the live surface. Carriers: PS:9691, `CLAUDE.md:83`, `:315`, `:451`, `:471`, `:475`, the `v_scan_ledger` DDL. Recommendation: the owner's "live" for the website once item 3 is answered; keep "live" for "not retired" (the schema's own `v_live_lens_links`) and for "now, as against a record"; plain words ("in force", "running") elsewhere.
43. **locator** — Senses: page and line; a clause, section or page (R3); a DOI or URL (R10); a clue-store entry; the locator columns. Carriers: PS:5132, PS:5134, `governance/research-contract.yaml:96-101`, `:211-215`. Recommendation: the owner says whether "locator" means only page and line; if so, call R10's "source-by-URL re-retrieval", with no table renamed.
44. **method** — Senses: the owner's "quantitative method" for executing an item; the `*_method` columns, some free text. Carriers: PS:9602. Recommendation: ask whether a quantitative method is a parameter's and a spatial strategy a provision's; name a stored method by its column.
45. **phase** — Senses: a stage (the owner's "judgment phase"); a research-contract rule's timing; a search phase (Co-1 first); a dated schema-remediation step; a workplan phase; and the adherence log's "stage N". Carriers: PS:9108, `governance/research-contract.yaml:51`, `governance/pipeline-contract.yaml:151`, `:342`. Also named by **stage**. Recommendation: "stage" for the pipeline sense (ruled); "workplan-phase" for plans; the contract's own `phase:` field by name; ask the owner for the rest.
46. **standard** — Senses: a published standard as a source; `standard_eb`; the ledger file; the book's subject. Recommendation: name the column or the file; "the ledger" for `references/project-standards.md` (the `gaps.resolution_kind` usage).
47. **provisional** — Whether OD-10's "'provisional' = thin evidence" is the owner's later definition of thin. Carriers: PS:5981, `governance/tier-system.md:80`. Also named by **thin**. A code-only cell is not `provisional`: it is `stated` (OD-96, "Owner answer 2026-12-14 (seventh)"). Recommendation: ask the owner; until then gloss `provisional` only with OD-10's words.
48. **stated** — What `specifications.state = 'stated'`, and `'pending'`, mean beyond the `CHECK`. Senses: one ruled, a code-only (T4–T6) cell is `stated` at its tier's marker (OD-96, "Owner answer 2026-12-14 (seventh)"); a cell on grey sources alone is `pending`, its specification not rendered (OD-97, "Owner answers 2026-12-15 (sixth)"); no other sense is ruled; `governance/evidence-methodology.md` glosses both, a file this glossary lists as stale for the states, and `governance/tier-system.md:105` sends a grey-only basis to `pending` against tier-system §5. Also named by **pending**. Recommendation: the owner gives each meaning in words, as OD-10 did for `provisional`.
49. **proxy** — Whether every PROXY match grade makes a value thin. Senses: `evidence_population_match.match_grade = 'PROXY'`; `specifications.rests_on_proxy_inference`; the owner's thin. Carriers: `governance/tier-system.md:80`. Also named by **thin**. Recommendation: ask the owner, as tier-system §5 already lists it among the unruled questions.
50. **A-n (document number)** — Senses: the CO-0007 Stage A steps used as document numbers; ratification action A6; IDEAL-GRAPH action A30; access-need codes; prior-version item codes. Carriers: `governance/legal-regulatory.md:2`, `governance/adversarial-use-framework.md:73`, `decisions/RATIFICATION-RECORD-2026-07-13.md:12`. Recommendation: cite governance documents by path; no new word.
51. **page** — Names for unit senses with no ruled replacement, together with **session** and **batch**. Senses: a section or facet of the spec page (`architecture/navigation-modes.md`, `architecture/page-templates.md`); the ramp test page (PS:9483); a workplan sitting, a recheck counter and a recheck record called a session (`governance/repo-strategy-revision-co.md:28`, `.claude/skills/doctrine-recheck/SKILL.md:47`, `schemas/doctrine_recheck.py:112`); a language-family search group and a scan work unit called a batch (multilingual-research skill, `governance/owner-browser.yaml`). Recommendation: "page-section" for the first; ask the owner whether the ramp page is a test page or a draft item page; "workplan-step", "recheck-interval" (counted in sessions) and "recheck record"; "language-family search group" and "scan work unit" in full, no new word.
52. **check** — Registry words with senses that have no ruled replacement, together with **battery**, **gate** and **basis**. Senses: a contract `check:` field; the Mode-3 mechanical battery; `gates: true` in `governance/owner-browser.yaml`; a ledger-status gate; the Project Instructions evidence verification gate; "Doctrinal basis:" headers. Carriers: `governance/pipeline-contract.yaml`, `governance/project-instructions-v10_14.md:146`, `governance/adversarial-use-framework.md:5`. Recommendation: name the field or the file ("contract `check:` field", "owner-browser `gates:` field"); "doctrinal-authority line" for the header label if the owner wants one.
53. **identity** — Senses with no ruled replacement in several entries: a source's bibliographic identity (`CLAUDE.md:260`) and a concept's neutral id (PS:5441), under **identity**; runtime and data layers (`architecture/project-architecture-guidebook-v2.3.md:14`, `:24`), under **layer**; a pipeline model, under **model**; a T2 source as "synthesis" (`CLAUDE.md:370`), under **synthesis**; a person's own functional needs (`governance/mission-and-epistemics.md:62`), under **access need**; Standing Rule 2 (`schemas/temporal.py`), under **rule N, §N**. Recommendation: name the column for a source's bibliographic identity and for a concept's neutral id (**identity** is ruled for the disability identity, so it is not reused); "runtime layer" and "data store" for v2.3; the evidence-tier label is doctrine and the owner's alone: no rename is proposed here; "person-by-need" for Person Mode needs; cite Standing Rule 2 with its file.
54. **ledger** — "ledgered" onto a row (`scripts/db.py:1889`). Senses: recording a ledger pointer on a row. Recommendation: "ledger-pointer recorded", with the column named.
55. **pass** — Senses with no ruled replacement, together with **covered** and **marker**. Senses: a citation-mining run; a Co-1/T2/Co-2 search run first (R1); a specifications pass (OR-14b); re-reading a figure (`extraction_follow_ups`); a style round; "covered" for an adversarial pass with a row per angle and for a full reading of a source for a parameter (`.claude/skills/run-pipeline/SKILL.md:464`, `:179`); glyphs for jurisdiction presence and display, build-state and lived-experience markers (`architecture/page-templates.md:145`). Recommendation: "citation-mining run", "determination run", "figure-by-source re-read" (the table `extraction_follow_ups`), "style round"; name the table for an adversarial pass's angles (**covered** is ruled, and is not reused for them) and "source-by-parameter full reading"; "jurisdiction-presence glyph"; ask the owner for the display markers.
56. **mode** — Senses with no ruled replacement, together with **regulatory stratum**. Senses: INLINE / BATCH, integrity Mode 1–3, matcher and script modes; navigation modes (`architecture/navigation-modes.md`); reading modes and audience lenses (`architecture/page-templates.md:98`); claim-generality and matrix strata. Recommendation: name each by its file's own phrase ("integrity-protocol mode", "navigation mode"); "matrix row" is the corpus's word for the matrix sense if the owner agrees; no new word otherwise.
57. **state** — Senses with no ruled replacement, together with **backfill**, **scope** and **status**. Senses: launch state, collaborator state (`governance/time-model.md`, `governance/co1-operational.md`); a retrieval made now for an old source, a back-fill reading, populating NULLs (`scripts/research/retrieval_log.py:2396`, `source_scans`, migration headers); "in scope" for not superseded and "out-of-scope" as a block (`v_scan_ledger`); a document's **Status:** line. Recommendation: "launch-state", "collaborator-state"; describe a retrieval made now for an old source; for a NULL fill, describe it; "not superseded" in full; a document Status vocabulary only by owner ruling.
58. **provision** — Which terms a provision row may name, and whether a statement is filed once. Senses: `db.py add-extraction --provision-term-id` accepts any `terms` row: an active parameter's term (a figure's subject filed again as a provision), a term with a live declination (an element a batch declined, such as a ramp), or any other; and the sentence an existing figure row quotes can be filed again under a provision term. The sixth entry ("parameter is quantitative; provision is qualitative or spatial") reads either as the two never sharing a term or as one thing having a measured side and a placement side. Carriers: the entry of 2026-12-09; `scripts/db.py` `insert_extraction`; `scratchpad/session_2026-12-07-glossary-conflicting-terms-sweep/sweep/PROVISION-COLUMN-NOTES.md` (decision 8, and the repair section's F5). Recommendation: a `terms` row takes one role, "parameter-term" or "provision-term", never both; a term declined as an element may be a provision-term (a declination says it is not a quantity, and the sixth entry says a provision is never declined for lacking one), a term declined as a lens or a method may not; a sentence is filed once, under its parameter where it states a number and under its provision where it does not (a "statement-by-subject" rule), and is two rows only where it states both. Nothing is built until the owner answers.
