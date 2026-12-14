# Glossary

Status: DRAFT, not ratified.

What a word means in this project. `CLAUDE.md` holds process and rules; this file holds words only. It wins over nothing: where it and the owner's words differ, the owner's words win, and where it states a reading it says so.

## How to read this file

**Authority order.** A later owner statement over an earlier, without exception, the entries of 2026-12-07 included; then the live schema (a `CHECK` list is a vocabulary); then `CLAUDE.md`; then everything else. In the ledger the owner's quoted words are the ruling. An entry's numbered readings, its [ASSUMPTION] marks and its ACTION lines are the recorder's and unratified, and every [OPEN] stays open. A delegated resolution is not the owner's words and is cited as one.

**Status words.**
- **RULED** — the owner's quoted words or an owner ruling fix the sense: an owner statement, answer, ruling or ratification in the ledger, a `decisions` row the owner decided, or a decision record the owner directed or ratified. A delegated resolution counts only where the owner ratified it, and is cited as one. The authority is cited.
- **RULED (reading unratified)** — the sense follows the recorder's reading of the owner's words, not the words alone.
- **DERIVED** — an object the machine reads and enforces fixes it: a table, column, `CHECK`, foreign key or view of `data/guidebook.db`, or a registry, schema file or constant that a script or check enforces. The object is cited.
- **CLAUDE.md** — only `CLAUDE.md` (authority 4) fixes it; no owner ruling, ledger entry, decision record or enforced object does.
- **OWNER DECISION NEEDED** — live senses stand and no authority picks one; section 7 carries the question.

A Status may add the standing of one part (`; the columns: DERIVED`) and, once, `; open: section 7 item(s) N` naming every section 7 item that names the entry. Every OWNER DECISION NEEDED entry and every open part has such an item.

**Naming.** "it is better to use a hyphenated term where the relationship is clearly demarcated rather than invent/assign a new word" (the eleventh entry). A relationship is named by its parts joined with hyphens; anything else by its table, column or file. This file coins no word.

**Citations.** The ledger is `references/project-standards.md`. Its entries are cited by heading, in italics after the word "ledger", cut short with "…"; find one with `grep -n -F`. "The first entry" to "the thirteenth entry" are the owner's statements of 2026-12-07 on usage: the first is ledger *Owner statement 2026-12-07 — how the owner uses page, item, category, specifications, lens, approach and parameter*, and the others carry their ordinal (`grep -n '^## Owner statements\? 2026-12-07 (' references/project-standards.md`). "The entry of 2026-12-09" is ledger *Owner statement 2026-12-09 — a provision's content is evidence…*. "The ledger", unqualified, is always that file (the `gaps.resolution_kind` value `ledger`; the owner holds no fixed meaning for it: "I don't know? i was using your terminology"). A `D-NNNN` is a row of `decisions`; an OD-n or OR-n is a question answered in the ledger. No line number is cited: lines drift and no check reads them.

**Stale carriers.** A file that uses a word in a stale sense is named here only where it is on the live instruction surface (a skill, a command, an agent, the research contract, the owner browser, a page template, a marker table), by file and never edited from here. Every other sense, with its `file:line` as read on 2026-12-07, is in Part 1 of `merge-F1.md` to `merge-F4.md` under `scratchpad/session_2026-12-07-glossary-conflicting-terms-sweep/sweep/`.

**Commands** (re-run; no count is typed in this file):
- a query, written below as "query": `python3 -c "import sqlite3,sys;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);print(*c.execute(sys.argv[1]),sep='\n')" "<sql>"`
- a column's vocabulary: `python3 -c "import sqlite3,sys;sys.path.insert(0,'scripts');import dbcore;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);print(sorted(dbcore.check_values(c,'<table>','<column>')))"`
- entries by status word: `grep -oE '^- \*\*Status:\*\* (RULED \(reading unratified\)|RULED|DERIVED|CLAUDE\.md|OWNER DECISION NEEDED)' governance/glossary.md | sort | uniq -c`
- entries with an item in section 7, then the items: `grep -c '^- \*\*Status:\*\*.*section 7 item' governance/glossary.md`; `sed -n '/^## 7\./,$p' governance/glossary.md | grep -cE '^[0-9]+\. \*\*'`
- Status and section 7 agree both ways: `python3 scratchpad/session_2026-12-07-glossary-conflicting-terms-sweep/sweep/agree_check.py` (nothing under any heading)
- every cited ledger heading exists: `grep -oE '[Ll]edger \*[^*]+\*' governance/glossary.md | sed -E 's/^.edger \*//; s/(…)?\*$//' | sort -u | while IFS= read -r t; do grep -qF -- "## $t" references/project-standards.md || echo "MISSING: $t"; done` (prints nothing)
- no line number is cited: `grep -cE 'PS:[0-9]|\.(md|py|yaml|sql|json):[0-9]' governance/glossary.md` (prints 0)

---

## 1. The owner's example words

### page
- **Means:** A page of the website about one item: "the website has a page on ramps"; "each item just needs to discuss how to execute the item whether it be a quantitative method or a spatial strategy or whatever the hell". It claims no authority: the project "does not claim with own authority that something is the correct way to design but instead simply showcases the best/ideal value/approach/datum for the parameter in whatever context it's in" (owner, 2026-11-14). That governs the owner's earlier "specification in book and item pages now are the same idea in that it tells you the correct way to design something" (2026-10-30).
- **Authority:** First and sixth entries; ledger *Owner statement 2026-11-14 (last) — the project is radically transparent…*; ledger *Owner rulings 2026-10-30 — best practice, the specification page and rendering…*, as limited by the former.
- **Not:** a page of a source (`term_aliases.source_page`); a section of a page. The ramp page of the 2026-12 pilot is "provisional only", a test case.
- **Status:** RULED

### item
- **Means:** The thing a page is about: "ramps are an item that can be found under the circulation category". It carries a code. That it is OR-14's "element (a ramp)", and never a container findings are filed into, is the recorder's reading. "Element" itself has no single sense: a building component whose row points at its term (delegated resolution OD-49), and the "element" of the `term_relations` kinds `element has parameter` and `element has provision`.
- **Authority:** First, fourth, sixth and twelfth entries; `CLAUDE.md` §6 (no `items` table; an item is derived from specifications); ledger *Owner rulings 2026-10-29 (second)…*; ledger *Delegated resolution 2026-11-13 — OD-49…*.
- **Not:** the prior-version Part-4 item and its layer (retired; `CLAUDE.md` §7); a `<stage>-item` such as evidence-item (owner ruling 2026-08-27; D-0168, D-0169); a page element or render-contract element (`skills/run-pipeline_SKILL.md`).
- **Status:** RULED; whether an item is an element, and whether `<stage>-item` survives: OWNER DECISION NEEDED, open: section 7 items 5, 6

### category
- **Means:** What an item sits under: "the circulation category"; "each specification category can have a label". No table or column holds an item's category. That the label is one letter, and that the category is `terms.domain` (a column with no `CHECK`, as is `conflicts.domain`), are the recorder's readings.
- **Authority:** First, second, third and twelfth entries. Earlier owner words put the category over parameters: "the overall class of a parameter eg circulation for all the ones that deal with ramps and stairs and corridors and doors etc." (ledger *Owner answers 2026-11-17 — OD-68…*); "this is why we have categories for parameters too" (ledger *Owner statements 2026-11-28 (third)…*).
- **Not:** a prior-version item-code letter (none carries over: third entry); a column named `category` or `domain` (write `<table>.<column>`).
- **Status:** RULED; the columns: DERIVED; whether it groups parameters or items, and whether `terms.domain` is its home: OWNER DECISION NEEDED, open: section 7 items 1, 8

### specifications (the umbrella)
- **Means:** "the items and categories are under the umbrella of specifications". That it names a section or body of the book is the recorder's reading.
- **Authority:** First and fourth entries.
- **Not:** the specification stage or the table `specifications`.
- **Status:** RULED

### reader-lens
- **Means:** "reader-lens for who is reading": the lenses "for navigating the page: person with disability, advocate, architect, etc." Stored in no column.
- **Authority:** Thirteenth and first entries; "Advocate is a reader role." (ledger *Owner statements 2026-12-02 and 2026-12-04 — the ramp render pilot…*).
- **Not:** bare "lens"; "audience lens" (the owner's word of 2026-10-30, renamed by the thirteenth entry; still in `skills/run-pipeline_SKILL.md` and `architecture/page-templates.md`); "audience" as another thing (that it is the reader-lens is the recorder's reading); four audiences without advocate (`governance/audience-priority.md`); a `role` column.
- **Status:** RULED; which roles beyond the owner's list: OWNER DECISION NEEDED, open: section 7 item 17

### disability-lens
- **Means:** "disability-lens for identity/access needs/icf". In the schema: `identity_code` (disability identity, into `base_taxonomy_identity`), `needs_code` (access need: what the environment must do for a person) and `icf_code` (a real ICF code, into `base_icf`), on every table that attaches a determination or an extraction to a group of disabled people. How many must be stated is the table's own `CHECK` (query `select sql from sqlite_master where name='specifications'`).
- **Authority:** Thirteenth entry; owner ruling 2026-08-28 as relaxed by D-0182 (`CLAUDE.md` §6); ledger *Owner instruction 2026-11-16 — the medical taxonomy…*; D-0184 (a column, not a traversal; decided by a session).
- **Not:** "approach", "mode" or "model" for these (the owner's earlier words, renamed by the thirteenth entry; "approach" keeps its plain sense, as in "value/approach/datum"); a medical lens (deleted 2026-11-16); exactly one lens per row (superseded by D-0182); bare "lens columns" (`CLAUDE.md` §6); an `AX-*` code; `adversarial_findings.lens`.
- **Status:** RULED; the columns: DERIVED

### parameter
- **Means:** A measured quantity with a kind (a ramp's slope): one `base_parameters` row pointing at its name in `terms`. The owner: "you can reserve the term parameter for quantitative so long as we ensure that the term provision is being used for qualitative/spatial?" It ends in a question mark; reading it as a condition the owner sets is the recorder's. The kind is not recorded for every parameter (query `select status, quantity_kind is null, count(*) from base_parameters group by 1,2`).
- **Authority:** Sixth entry, which governs the owner's own first-entry example ("its parameters, whether they be quantitative slope values for ramps or how to place and install hearing loops"); owner ruling 2026-08-26, the judgment object is the canonical parameter (`CLAUDE.md` §6); delegated resolution OD-24 for the kinds.
- **Not:** a practice, a placement or a spatial strategy (a provision); a spelling variant (a form).
- **Status:** RULED

### provision
- **Means:** The qualitative or spatial counterpart of a parameter ("the term provision is being used for qualitative/spatial"): how to place, locate or install something, or whether it is present (a hearing loop). Never a parameter, and never declined for lacking a quantity. What a source says about one is evidence; the owner's whole statement was "...it's evidence? just add a column if need be?", a question. The recorder's reading, unratified and built by migration 170 before any ratification, keeps it as an extraction that names the provision's term (`source_value_extractions.provision_term_id`) and no parameter. "The owner named neither the column nor the constraint": the table, the nullable `parameter_id`, the exactly-one `CHECK` and the `claim_type` restriction are the recorder's assumptions. Ledger *Recording 2026-12-09 — what the provision column supersedes*, also the recorder's, narrows the premise of the owner's ruling of 2026-08-26 and relaxes migration 073's `NOT NULL` on that reading.
- **Authority:** Sixth entry; the entry of 2026-12-09; ledger *Owner answer 2026-11-14 — OD-56…* (a presence-only provision); schema `term_relations.kind`.
- **Not:** "practice" as a category noun (that replacement is the recorder's ACTION on the sixth entry); a clause of an instrument (OD-31's wording); a rung of a ranking ("tiers of provision", `skills/prose-style-checker_SKILL.md`).
- **Status:** RULED (reading unratified); the column: DERIVED from migration 170, which carries the unratified reading; open: section 7 item 19

### code
- **Means:** The owner's item label: "each specification category can have a label, and each specification item within that category has a number assigned to it. so a ramp can have a code like C-04 if C is for circulation category and it is the fourth item in the category". The number "is the item's position in its category, and it will not be permanent until website is finally live". That a code is therefore not stored, keyed on or cited in a durable record before launch is the recorder's ACTION.
- **Authority:** Second, third and twelfth entries.
- **Not:** a prior-version code such as E-08 (section 5); a column named `code` or ending `_code` (name the column); a statutory code (`evidence_type = 'code'`); a jurisdiction or language code.
- **Status:** RULED; the column sense: DERIVED; the order, the letter and what counts as "finally live": OWNER DECISION NEEDED, open: section 7 item 1

### session
- **Means:** "session should be referring to a Claude chat session like this". Its identifier is the stem `session_YYYY-MM-DD-<slug>` (bare in the database, with `.md` in pointers); the running one is named by `scratchpad/CURRENT`. That existing stems and `created_by_session` columns name such sessions is the recorder's reading.
- **Authority:** Seventh entry; `CLAUDE.md` §7.
- **Not:** a batch, a branch, a pull request or a workplan step; a numbered `session_NNN.md` (`skills/session-consolidator_SKILL.md`: use the stem); a count of "working sessions" (`skills/doctrine-recheck_SKILL.md`); `current_session()` in `scripts/run_checks.py`, which returns the previous session.
- **Status:** RULED

### cell
- **Means:** "cell is supposed to be the intersection of a column and a row in a table".
- **Authority:** Eighth entry; `CLAUDE.md` rule 5 and §4.
- **Not:** the unit a determination is keyed on, or its "cell states": write "parameter-by-disability-lens". Still written in `governance/research-contract.yaml` rule R4, whose hook text is injected into every session ("a cell is parameter_id (base_parameters) x at least one of the three lens columns"), in `skills/run-pipeline_SKILL.md` (and the verb `db.py cell-status`), in `governance/owner-browser.yaml` and in the doctrine files under `governance/`. Any other crossing once called a cell is named by its relationship or its table.
- **Status:** RULED

### tier
- **Means:** "tier refers to a hierarchy, which is used in evidence tier typically": a level in a hierarchy. Unqualified ("tier", "T1" to "T6", "the ladder"), a level of the evidence ladder of `governance/tier-system.md` §1; that default is the recorder's reading of "typically". A source's tier is computed from its judged `evidence_type` and `scope` by `derive_tier` (`schemas/tier_derivation.py`), never set by hand.
- **Authority:** Ninth entry; OD-70 (ledger *Owner answers 2026-11-17 — OD-68…*).
- **Not:** a level of another ranking: qualify it ("design-mode tier", "model tier", the economics tiers of `skills/economics-researcher_SKILL.md`). The old ladder (T2 as NGO or DPO guidance) is retired; `governance/research-contract.yaml` rule R1 and `skills/multilingual-research_SKILL.md` still carry it. `skills/bibliography-compiler_SKILL.md` calls tier and evidence type "orthogonal": retired by OD-70.
- **Status:** RULED; the unqualified default as the evidence ladder: RULED (reading unratified); design-mode Tier 0/1/2: open: section 7 item 4

---

## 2. Pipeline and data-model words

### base
- **Means:** The base stage: the vocabularies and registries every other stage points into, standing where the owner would otherwise ask for a topic ("base is the substitute for me asking for a research topic directly"). It grounds itself.
- **Authority:** D-0167; `CLAUDE.md` preamble and §3; ledger *Owner statements 2026-11-06 (seventh) — the base grounds itself…*.
- **Not:** `extraction_relations.input_role = 'base'` (name the column value).
- **Status:** RULED

### table words (term, form, slug, gap, pass, reading, root and others)
- **Means:** Each names a row or column of its table and nothing else. A term is a `terms` row, a canonical concept; a form is a `term_aliases` row, one written form of a concept in a language and a jurisdiction; a slug is a `slugs` row, a research topic that guides searches, not what is extracted; a gap is a `gaps` row, an issue filed with its resolution; a pass is an `adversarial_passes` row; a reading is a `source_scans` row; a root is `source_value_extractions.root_ref_id` (in the corpus) or `root_id` (into `external_root_registry` only); coverage is what the `v_coverage_*` views derive from logged searches. `weighting_profile.tier_weights` holds audience foregrounding, not tier weights: never compute from it. `evidence_sources.superseded_by_ref_id` is the same work entered twice, not replacement by better evidence (a `supersession_check` outcome).
- **Authority:** The schema; ledger *Owner statements 2026-11-06 (sixth) — a concept is an equivalence class of forms…*; ledger *Owner instruction 2026-11-20 — issues are filed in the `gaps` table…*; ledger *Recording 2026-10-14 — the root registry…*.
- **Not:** a shared alias read as a link between concepts; a verbatim phrase from a source (an `observed_terms` row); the ledger's "Readings" (the recorder's interpretations); a "Co-1 pass" (a search run first); an inline `[GAP: …]` note.
- **Status:** DERIVED

### column words (status, state, kind, role, scope, outcome, verdict, confidence and the like)
- **Means:** A column name several tables share takes its meaning from its own table's `CHECK` or DDL comment, and differs by table in case as well as in sense. Write `<table>.<column>` and read its vocabulary with the header's command. A language code is ISO 639-1 and its stored case differs by table.
- **Authority:** Each column's `CHECK`. `gaps.status` is a pattern `CHECK` the vocabulary command cannot list (query `select status, count(*) from gaps group by 1`).
- **Not:** one vocabulary across tables; a list typed in a skill or a help text. `evidence_sources.scope` is the study-design value that, with the evidence type, derives the tier: a source's claimed coverage is never written there.
- **Status:** DERIVED

### cross-stage
- **Means:** Two senses, told apart by form. A cross-stage view joins two stages on the shared reference ID: the pointer of rule 5, the most protected object in the schema. `cross-stage` in `governance/stage-map.yaml` marks a table several stages write and read; it is not a stage.
- **Authority:** `CLAUDE.md` §3; `governance/stage-map.yaml`; delegated resolution OD-11, corrected in ledger *Owner ratification 2026-11-19…*.
- **Not:** the bare word; `cross_stage:`, the contract block (keep the underscore).
- **Status:** CLAUDE.md; the marker: RULED

### crossing
- **Means:** Judgment's output: the link from harvested terms and extractions to the disability-lens columns (harvest at evidence, adjudicate at judgment; owner, 2026-08-27). For code values the owner said on 2026-11-14, in this order, that assigning lenses by context "should be done in evidence stage"; then "at the moment of recording the row is when you will have best idea of context"; then, asked which was meant, "yes lens in judgment". The last governs: the crossing stays judgment's output. That the first statement is therefore only timing (a code value's lens is judged in the call that records it), and supersedes nothing of the 2026-08-27 ruling, is the recorder's reading.
- **Authority:** `CLAUDE.md` §6; ledger *Owner instruction 2026-11-14 (sixteenth set)…*; ledger *Owner statement 2026-11-14 (sixteenth set, later)…*; ledger *Owner answer 2026-11-14 (sixteenth set, last) — the lens stays in the judgment stage*; D-0184 (decided by a session), which measured and rejected a stored crossing map.
- **Not:** a stored map between disability-lenses; the lens moved to the evidence stage.
- **Status:** RULED; the timing for code values: RULED (reading unratified)

### evidence
- **Means:** The evidence stage: what was found and admitted, its identity and its verification (`CLAUDE.md` §3). The owner: "Evidence is the recording of our research, and Judgment is the vetting of it to show saliency"; and "Where evidence is unable to determine for itself, the judgment phase will adjudicate the missing domains/values/relationships/etc and thereby determine admissible". So no single sense governs "admission" or "adjudicate". In the schema an admission is a source admitted to evidence (`search_admissions`, `v_source_admission`; research-contract R17), and judgment adjudicates harvested concepts (`term_adjudications`). Working out which figure is best supported is a determination, placed at specification ("Do not compute until specification stage").
- **Authority:** `CLAUDE.md` §3 and §6; ledger *Owner statement 2026-11-28 (sixth) — what evidence and judgment are*; ledger *Owner statement 2026-11-28 (fifth)…*; those schema objects.
- **Not:** "evidence item" for an extracted figure (D-0168: the evidence item is the source); "evidence-state" for a determination's state; a code admitted to a base registry (`base_jurisdictions.admission_ref`); "adjudicate" for a verdict on a design.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 9

### extraction
- **Means:** A `source_value_extractions` row: what one source asserts for one parameter, or about one provision, recorded at judgment. It names a `parameter_id` or a `provision_term_id`, exactly one: the recorder's design, unratified (see **provision**). The `CHECK`s bar `numerical`, `range` and a unit on a provision row but not a value: a qualitative provision row must carry a `claimed_value`, as every row that is not `absent` does.
- **Authority:** `CLAUDE.md` §3; schema `source_value_extractions` and the `CHECK`s of migration 170; the entry of 2026-12-09; D-0168.
- **Not:** an evidence-stage row; "mining" for reading figures from a source.
- **Status:** DERIVED; open: section 7 item 6

### fixed by hand
- **Means:** "fixed by hand is qualitative or for failed writes, the latter of which needs logging for future correction to tool": a correction made outside a writer, for a qualitative cell or a failed write (correct content a writer cannot take for a reason other than the rule it enforces). A hand fix of a failed write is logged as a gap, in the data migration's header and in the session's `refusals.jsonl`; a bibliographic value is hand-written only from a logged payload, with `retrieval_log.py --verify-authors` re-run (ACTION (4) of the OD-129 answer, which supersedes ACTION (3) of the OD-123 answer). Later: "spot repairs can touch canonical database though? we just have to log what we spot repaired to pass on for future tool correction". That a spot repair is made on the scratch database and reaches the canonical one only through a data migration, and is logged in `spot-repairs.jsonl` and a gap, is the recorder's.
- **Authority:** Ledger *Owner answer 2026-12-02 — OD-123…*; ledger *Owner answer 2026-12-02 — OD-129…*; ledger *Owner statement 2026-12-07 — spot repairs may reach the canonical database…*.
- **Not:** a refusal (a writer enforcing its rule is never fixed by hand). `CLAUDE.md` rule 3 ("Never write `data/guidebook.db` directly"), rule 10 and §4 ("Do not hand-write SQL against a table the CLI can reach") are stale to the extent these statements reach.
- **Status:** RULED; the migration route and the logging: RULED (reading unratified)

### layer
- **Means:** One of the owner's project layers, Layer 0 upward.
- **Authority:** Owner ruling 2026-09-09 (`CLAUDE.md` §3).
- **Not:** the retired `layer-N` table bucketing, taxonomy layers or item layer; "Level N".
- **Status:** RULED

### lens
- **Means:** Not a name on its own. Write **reader-lens** (who is reading) or **disability-lens** (identity, access need or ICF code).
- **Authority:** Thirteenth entry (its reading 3 and ACTION 1).
- **Not:** the adversarial review angles of `adversarial_findings.lens` (so called in `.claude/agents/antagonist.md` and `skills/run-pipeline_SKILL.md`): cite the column; "parameter-by-lens".
- **Status:** RULED; the thirteenth entry's [OPEN] (the adversarial angles, the render lens): OWNER DECISION NEEDED, open: section 7 item 2

### parameter-by-disability-lens
- **Means:** "parameter-by-lens is fine by me", written in full under the thirteenth entry: a parameter crossed with at least one disability-lens column, the unit a determination is keyed on and the key of a `specifications` row.
- **Authority:** Tenth entry; thirteenth entry, whose reading 3 gives the full form; schema `specifications`.
- **Not:** "cell"; "specification" for the unit; "parameter-by-lens"; a parameter crossed with a population or an outcome (`skills/supersession-audit_SKILL.md`: retired key).
- **Status:** RULED (reading unratified)

### persistence
- **Means:** "tracking where they can be found for reference which is our version of persistence": the retrieval-log manifest line, not the file. A large retrieved file is not committed; an artefact a search-execution or admission gate must find is.
- **Authority:** Ledger *Owner statement 2026-11-06 (fifth) — log where a large source was retrieved from…*; `CLAUDE.md` §5(c).
- **Not:** committing every retrieved payload.
- **Status:** RULED

### population
- **Means:** Retired as the name of the identity disability-lens: write "identity".
- **Authority:** Owner ruling 2026-08-28, ""Population" is retired vocabulary" (`CLAUDE.md` §6).
- **Not:** the identity lens ("population codes" in `skills/voice-style_SKILL.md` and other skills; "(population, ICF, access need)" in `skills/run-pipeline_SKILL.md`). Two senses stand: the design-scale value `population`, and a study's participants (`evidence_population_match.study_population`).
- **Status:** RULED

### render and surface
- **Means:** The render stage: book surfaces read from the database when rendered; no committed file is one. "Surface" is always qualified: book surfaces are rendered output, the reading surface is the files a session reads.
- **Authority:** Owner 2026-08-27 (`CLAUDE.md` §3); `CLAUDE.md` §7.
- **Not:** committed generated files.
- **Status:** RULED; the reading surface: CLAUDE.md

### source
- **Means:** An admitted document: one `evidence_sources` row carrying its reference ID. A place to look for evidence is a research target.
- **Authority:** D-0172; D-0168.
- **Not:** `source_locators` (the clue store); `source_type`, `evidence_type` and `co1_source_type` are three columns.
- **Status:** RULED

### specification and determination
- **Means:** Specification names the specification stage, and `specifications` the table whose row records the determination for one parameter-by-disability-lens. Determination is an act: "determination means to determine the ideal within the context of all evidence factors and consequently what to choose and how to grade quality of evidence for it". Its result is computed, not written (`CLAUDE.md` §6), and is never described as the project deciding how to design: the 2026-11-14 statement quoted under **page** governs the earlier "it tells you the correct way to design something".
- **Authority:** D-0167; schema `specifications`; ledger *Owner statement 2026-11-14 (last) — what "determination" means*; ledger *Owner statement 2026-11-14 (last) — the project is radically transparent…*.
- **Not:** a record per item and population that rolls up into an item (`governance/conceptual-model.md` §2.1: retired); a determination a model writes (`skills/cross-population-conflict-mapper_SKILL.md`); the umbrella (section 1).
- **Status:** RULED; whether "determination" stays the noun, and what the engine computes without a quantity: OWNER DECISION NEEDED, open: section 7 items 3, 7

### stage
- **Means:** One of the pipeline stages of `governance/pipeline-contract.yaml` `stages:`, rendered as the SPINE line of `CLAUDE.md` §3. Synthesis is the stage that says what the judgments say together.
- **Authority:** D-0167; owner 2026-08-27 (`CLAUDE.md` §3); the blocking check `claude_md_spine`.
- **Not:** "collection" (retired by D-0167: the stage is evidence); a workplan phase.
- **Status:** RULED

### substrate
- **Means:** "reserve the word substrate for construction elements."
- **Authority:** Owner ruling 2026-08-27 (`grep -n -F 'reserve the word substrate' references/project-standards.md`).
- **Not:** a pipeline layer, a data store or a table.
- **Status:** RULED

---

## 3. Evidence words

The ladder, the markers and the anchoring rule are held in `governance/tier-system.md` (§1, §5, §8) and are not restated here.

### anchor
- **Means:** To ground a determination in evidence: "all evidence tiers can be used to anchor a best practice claim, but the strength of the claim is weighted by their tier".
- **Authority:** Owner directive 2026-07-20 (`decisions/DR-2026-07-20-weighted-strength-anchor-model.md`); `governance/tier-system.md` §8.
- **Not:** the source citation mining or a supersession check starts from ("anchor" in `skills/citation-miner_SKILL.md` and `skills/supersession-audit_SKILL.md`): name the source or the column.
- **Status:** RULED

### axis
- **Means:** Plain English only. Never the name or code of a vocabulary layer.
- **Authority:** Owner 2026-08-18 (`CLAUDE.md` rule 0); owner ruling 2026-09-13 ("'AX-' for ICF should never ever exist anywhere").
- **Not:** `axes`, `AX-*`, `axis_code`, "Axis 1".
- **Status:** RULED

### best practice
- **Means:** "best practice is the best/most forgiving/etc of all values/approaches for a given term"; "my definition of best practice IS the same as ideal IS the same as most accommodating". An output of the determination, never a label on an input. "if the only values are from code then code determines the ideal/best"; "does the research prove that the more accommodating value leads to worse results? if so, research wins. if no, code wins".
- **Authority:** Ledger *Owner statement 2026-11-14 — what "best practice" is…*; ledger *Owner statement 2026-11-14 (later still)…*; ledger *Owner statement 2026-11-14 (last) — where the only values are code…*; ledger *Owner answer 2026-11-14 (last) — the most accommodating value stands…*.
- **Not:** the most common value; a rung below "Ideal" (`skills/prose-style-checker_SKILL.md`: retired); a field `best_practice_synthesis` (`skills/multilingual-research_SKILL.md`: no such object).
- **Status:** RULED

### Co-1, Co-2 and co-production
- **Means:** Co-1 is the level of the ladder co-primary with T1; its warrant is co-production: disabled people produced the evidence and stay credited. A source is Co-1 only where its record names the co-production. Co-2 (OT professional-body practice guidelines) is co-primary with T2.
- **Authority:** `CLAUDE.md` §6 and opening item 3; D-0178; `governance/tier-system.md` §1; ledger *Owner statements 2026-11-26 — one unified ecosystem…* (Co-2).
- **Not:** Co-1 by venue or issuer alone; Co-1 counted as T1 (co-primary, not identical); a tier classified by hand; the project's own "clinical reasoning (Co-2)" (`skills/functional-deficit-researcher_SKILL.md`: an inference, and thin).
- **Status:** RULED

### convergence, divergence and most common practice
- **Means:** "convergence just means values coming together", from any tiers. Where they come together is most common practice (the mode): "convergence is not evidence of best practice but most common practice"; it raises no marker. The tolerance was set at 2% ("let's drop it down to 2% and apply everywhere"); the owner then said "just ignore the 2% and convergence because it doesn't matter enough", and that the 2% survives as the working tolerance is the recorder's reading. Divergent: two or more sets of values that each converge, on different values; that this is settled (OD-66 (d), left "not answered", then closed by default) is also the recorder's.
- **Authority:** Ledger *Owner statement 2026-11-14 — convergence means values coming together*; ledger *Owner answers 2026-11-14 (fifteenth set)…*; ledger *Owner instruction 2026-11-14 (sixteenth set)…*.
- **Not:** agreement that "carries higher confidence"; codes agreeing as best practice; any disagreement between two tiers as divergence.
- **Status:** RULED (reading unratified), for the 2% and for divergent; convergence and most common practice themselves: RULED

### covered
- **Means:** "covered means that the source that has been listed in the database has been read and had information extracted from it then verified".
- **Authority:** Ledger *Owner rulings 2026-10-30 — best practice, the specification page and rendering…*.
- **Not:** search coverage; an adversarial pass with a row for every angle.
- **Status:** RULED

### design scale and mode
- **Means:** Whom a determination is for: `specifications.design_scale`, whose values are its `CHECK`. "Universal Mode", "Population Mode" and "Person Mode" are their display names. "The mode" of a set of figures is the statistical mode.
- **Authority:** Schema; OD-48 (ledger *Referral 2026-11-13 — OD-48…*, answered in ledger *Owner ratification 2026-11-19…*); `decisions/DR-2026-07-12-evidence-architecture-unification.md` (the Mode names); ledger *Owner statement 2026-11-14 (after "acceptable")…*.
- **Not:** "Tier 0/1/2" for the scales (D-0003; `skills/cross-population-conflict-mapper_SKILL.md` writes "Universal Mode or Tier 1"); Mode P and Mode S (retired); "all three modes" for the disability-lenses; a skill's INLINE or BATCH mode.
- **Status:** DERIVED; the Mode names and the statistical mode: RULED; design-mode Tier 0/1/2: open: section 7 item 4

### freshness window
- **Means:** No governing sense: Co-1 re-verification has one period in `governance/time-model.md` and another in `governance/legal-regulatory.md`, both marked CANONICAL.
- **Authority:** None; tier doctrine needs the owner (`CLAUDE.md` §8).
- **Not:** either figure quoted as the rule.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 15

### grey
- **Means:** Grey-literature basis; its marker is `governance/tier-system.md` §5. `derive_tier` computes the tier of `evidence_type = 'grey'`.
- **Authority:** `governance/tier-system.md` §5; ledger *Owner correction 2026-11-14 (last) — the warning triangle replaces the circle…*.
- **Not:** a quasi-tier beside the ladder; ○ for grey.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 11

### insufficient
- **Means:** A finding that a code is insufficient supplies no value and is first-class evidence: the `extraction_relations.relation` value `insufficient`.
- **Authority:** Ledger *Owner ruling 2026-09-13 — a finding that a CODE is insufficient…*.
- **Not:** a finding that is itself weak.
- **Status:** RULED

### marker
- **Means:** The evidence glyph a shown value carries; it grades confidence, and agreement between values does not raise it. The mapping from tier and basis to glyph is held only in `governance/tier-system.md` §5 and restated in `CLAUDE.md` §6; read it there. The schema holds it in the `CHECK` on `specifications.marker` and in `band()` of `schemas/tier_derivation.py`.
- **Authority:** Ledger *Owner answers 2026-11-14 (fourteenth set)…*; ledger *Owner answers 2026-11-14 (fifteenth set)…*; ledger *Owner correction 2026-11-14 (last) — the warning triangle replaces the circle…*.
- **Not:** any other mapping. These still carry one: `skills/evidence-auditor_SKILL.md` (○ for grey, thin and unverified; T3 at ●), `skills/run-pipeline_SKILL.md` (an UNVERIFIED source "shown ○"), `governance/owner-browser.yaml` ("○ (grey, thin or unverified)"), `governance/mission-and-epistemics.md` (Citation discipline), `governance/evidence-architecture.md` (a T4-only basis at ○), `architecture/page-templates.md` and `architecture/navigation-modes.md` (glyphs as states, and as jurisdiction presence). `governance/tier-system.md` §5's last line ("Until T-117 lands") is stale: migration 168 landed it. "Band" for a marker: write "marker".
- **Status:** RULED

### minimum
- **Means:** "minimum is code stratum unless there is no code data": the least accommodating value in the parameter's accessibility direction, over the code stratum, or over all identified values where there is no code data. "the minimum is a factual data point", shown beside the mode, the median and the maximum; it may be the numerically highest figure.
- **Authority:** Ledger *Owner answer 2026-11-14 — the minimum is the code stratum's lowest value…*; ledger *Owner statement 2026-11-14 (after the three terms)…*; ledger *Owner statement 2026-11-14 (last) — the figures run in the parameter's accessibility direction…*.
- **Not:** the numerically lowest figure (withdrawn); "floor" for this figure (the owner's earlier word that day, "we have best, most common, and floor"; the later statements say "minimum", and "floor" stands only in compounds that name their thing, such as `code_floor_only` or the model floor); a source's own "at least" figure; the rung "Minimum" of `skills/prose-style-checker_SKILL.md`.
- **Status:** RULED; the code stratum's membership: OWNER DECISION NEEDED, open: section 7 item 10

### regulatory stratum
- **Means:** The tiers `CLAUDE.md` §6 names "the regulatory stratum, walled off from full-strength anchoring". Grey literature that states a code's value belongs there ("If T3-grey is the same value as T6, I think T3-grey is not T3 but T6"). A value whose basis lies only there is flagged `regulatory_stratum_only`, and `code_floor_only` where the basis is T6 alone.
- **Authority:** Ledger *Owner ruling 2026-09-13 — grey literature that states a code's value is regulatory stratum…*; `governance/tier-system.md` §1, §5, §8; schema `specifications`.
- **Not:** the scale STRONG / MODERATE / EMERGING / ABSENT of `skills/evidence-auditor_SKILL.md` (retired); the "code stratum" of the minimum.
- **Status:** RULED; the columns: DERIVED; open: section 7 item 10

### T2 and T3
- **Means:** Levels of the ladder, defined in `governance/tier-system.md` §1; `derive_tier` computes which evidence types and scopes reach each. A disability organization's publication that restates a norm's values is T2 (the owner's answer, whole: "T2"); that it is filed `standard_eb` with scope `national` is the recorder's reading. A disability-led lived-experience publication is Co-1.
- **Authority:** OD-70; `governance/tier-system.md` §1; ledger *Owner answer 2026-12-07 — a disability organisation's restatement of a norm is T2*.
- **Not:** T2 by issuer alone, as "disability-led NGO/advocacy" (`skills/multilingual-research_SKILL.md`; `governance/research-contract.yaml` R1); "grey primary" alone for T3 (`CLAUDE.md` §6 is narrower than the tier system's §1).
- **Status:** RULED

### thin
- **Means:** "I think thin is when the evidence doesn't directly concern someone but is conjecture": a basis that does not directly concern the people the value is shown for, the project's own inferences included. Its marker is `governance/tier-system.md` §5.
- **Authority:** Ledger *Owner statement 2026-11-14 (last) — thin means…*; ledger *Owner statement 2026-11-14 (last) — the project's own inferences…*.
- **Not:** few sources ("thin base", "THIN-BASE" in `skills/evidence-auditor_SKILL.md`, `skills/gap-driven-mining_SKILL.md`, `skills/multilingual-research_SKILL.md`: retired); a clinician's vetted professional judgment; a `PROXY` match grade (`evidence_population_match.match_grade`) or `specifications.rests_on_proxy_inference` read as thin, or as each other: they are two schema objects.
- **Status:** RULED; open: section 7 item 13

### umbrella
- **Means:** No governing sense for keying rows on an umbrella identity: `CLAUDE.md` §6 says "never population umbrellas", and the owner's answer of 2026-11-21 is read by the recorder to allow a need keyed on an umbrella identity beside its members.
- **Authority:** Ledger *Owner answer 2026-11-21 (second)…*; `CLAUDE.md` §6.
- **Not:** a WHO ICF block (the owner's "classification umbrellas"); the umbrella of specifications.
- **Status:** OWNER DECISION NEEDED; open: section 7 item 16

### universal and ALL
- **Means:** As a design scale, a determination for everyone, `design_scale = 'universal'`, held once; as an adjective, inclusion of persons with disabilities. ALL is not an identity.
- **Authority:** OD-48 (ledger *Owner ratification 2026-11-19…*); OD-31 (ledger *Owner answers 2026-11-12 (fourth set)…*); `CLAUDE.md` §9.
- **Not:** universal design as code compliance, "the floor" (`governance/mission-and-epistemics.md` commitment 5: stale against OD-48); ALL as an identity a figure reaches, or as an umbrella identity (`.claude/commands/batch-done.md` counts it as one). The `base_taxonomy_identity` row `ALL` still stands in the data (query `select * from base_taxonomy_identity where identity_code='ALL'`).
- **Status:** RULED

### verified and unverified
- **Means:** Depends on the column. `evidence_sources.verification_status = 'VERIFIED'`: the document was obtained and its recorded metadata read from it. `source_value_extractions.extraction_status = 'verified'`: the figure was checked against a recorded full-scope reading. The two are independent. For the warning sign, unverified is a source that could not be retrieved (`verification_status = 'UNVERIFIED'`).
- **Authority:** D-0157; OR-11a (ledger *Owner rulings 2026-10-29 (second)…*); ledger *Owner statements 2026-10-21 (third) — an unretrievable source cannot be top tier…*; ledger *Owner statement 2026-11-14 (last) — grey, thin and unverified sources are kept…*.
- **Not:** existence only; ○ for unverified; `VERIFIED-1` and its kin (retired); `reviewed`, another value.
- **Status:** RULED; the columns: DERIVED; the retrieved-but-unconfirmed sense: OWNER DECISION NEEDED, open: section 7 item 12

---

## 4. States and codes

### jurisdiction code
- **Means:** A code in `base_jurisdictions.jurisdiction_code`: upper case, UK not GB; `INT` is a work spanning jurisdictions. The `CHECK` that refuses GB holds on `base_jurisdictions` only; no other `jurisdiction` column is keyed to it. The blocking check `jurisdiction_db_vocabulary` holds most of them: it does not read `source_locators.jurisdiction`, does not test `lang_jur_map` for undeclared codes, and only reports one in `term_aliases`.
- **Authority:** The `CHECK` of `base_jurisdictions`; `scripts/audit/jurisdiction_db_vocabulary.py`; ledger *Owner ruling 2026-09-18 — UK is canonical…*.
- **Not:** GB; `MULTI` (the ruled code is `INT`); the jurisdiction set as a typed number (derive it from `v_research_scope`).
- **Status:** RULED; the `base_jurisdictions` codes and the audited columns: DERIVED; what the exempt and report-only columns hold: OWNER DECISION NEEDED, open: section 7 item 18

### state
- **Means:** On `specifications`, the state of a parameter-by-disability-lens (its values are the `CHECK`; `CLAUDE.md` §6 lists them). There the owner selected "Strength: 'provisional' = thin evidence; a re-read is a reading's own status" (OD-10); no ruling gives `stated` or `pending` a meaning beyond the `CHECK`. On `identity_need_icf`, the owner's review state of a triple, in the same words with other meanings (`stated`: accepted; `provisional`: accepted with a review note). No determination row is stored where there is no figure (delegated resolution OD-08). Whether a `specifications` row is live: query `select state, retired_at is null, count(*) from specifications group by 1,2`.
- **Authority:** The two `CHECK`s; OD-10 (ledger *Owner answers 2026-11-12 (second set)…*); tenth entry (that the owner named the unit and left its states is the recorder's reading); ledger *Delegated resolution 2026-11-12 — OD-08…*.
- **Not:** "cell state"; "State:" for covered, or "provisional is a stage" (`skills/run-pipeline_SKILL.md`); `provisional` as a re-read owed; `slugs.status` or `extraction_relations.stated` (name the column); a gloss of `stated`, such as those of `governance/mission-and-epistemics.md`; a grey-only basis as `pending` (`governance/tier-system.md` §8: stale against its §5).
- **Status:** DERIVED; `provisional` on `specifications.state`: RULED; what `stated` and `pending` mean, and whether OD-10's thin is the later thin: OWNER DECISION NEEDED, open: section 7 items 13, 14

---

## 5. Item codes and other ids

### [A-Z]-NN (item codes)
- **Means:** A code of this shape met in the repository (E-08) is prior-version item content: never a container to file into, never a new code. The owner's new scheme is **code** (section 1): "we don't need to have the old letters"; "I just want the scheme". No code of the new scheme is minted, stored or cited before the owner settles what **code** leaves unsaid.
- **Authority:** `CLAUDE.md` §7; second, third and twelfth entries.
- **Not:** an entity type (ENT-NN); an access-need code such as `A-SIZE`; a page address (`architecture/page-templates.md` still routes by item code).
- **Status:** RULED

Every other id is cited with the table or document that numbers it, never bare ("research-contract R17", "selftest C7"): R-n, C-n, P-n and T-n each number several things. The id spaces and their collisions are in the sweep's `merge-F4.md`.

---

## 6. Words with no ruled sense

These have several live senses and no authority picks one. Under the naming rule above none is written bare: name the table, column, file or relationship meant. Their senses are in the sweep's registers.

catalogue · claim · corpus · enforcement level · glossary · independent · instrument ("that instrument" in `CLAUDE.md` is `decisions/DR-2026-08-19-research-restart-operative-instrument.md`) · lead · locator · method · mining (reading figures from a source is extraction) · pair · phase (a pipeline stage is a "stage") · profile · register · standard · tombstone.

Process words that `CLAUDE.md` or the check registry define (batch, derived, gate, model; check, battery, level, kind, basis) are read there (`CLAUDE.md` §1, rules 8 and 10; `governance/check-registry.yaml`) and never restated here. A batch is not a session; an SQL `CHECK` is not a check; a model of disability is a disability-lens.

Retired tokens are registered in `governance/retired-vocabulary.yaml`; read the entry there.

---

## 7. Owner decisions needed

Each item names its entries in bold. Nothing here answers an item and no word is proposed; an interim usage is stated only where the ledger gives one.

1. **code** — The twelfth entry leaves unsaid what orders the items within a **category** and who judges it; who assigns a category's letter and how a clash is settled; and what event counts as the website being "finally live". Until then a code is a position, and none is stored.
2. **lens** — The thirteenth entry's [OPEN]: a name for "the adversarial review angles L1 to L8 and S1 to S3 held in `adversarial_findings.lens`, and the render lens of the run-pipeline skill". Until then the column is cited.
3. **specification and determination** — The first entry's second [OPEN]: what the determination engine computes where a question has no quantity.
4. **tier** — The ninth entry's [OPEN]: do the design-mode "Tier 0/1/2" of D-0003, and the skills that use them, keep the word or take the names of **design scale and mode**? Until then, "design-mode tier".
5. **item** — Is every item an element term, so that its page is reached through `term_relations` (`element has parameter`, `element has provision`)? The first entry's reading 1 assumes so.
6. **item** — The owner ruled on 2026-08-27 "just call them whatever their stage is and add -item" (D-0168, D-0169), and on 2026-12-07 used "item" for what a page is about, adding "it supersedes all." Does the example retire evidence-item and judgment-item? Until then, "source" and "**extraction**".
7. **specification and determination** — The owner defined "determination" as an act and, the same day, said "the pipeline stage tools should match the actual name of the stage". Do the stage's tools and objects (`determination_gates`, `v_determination_provenance`) take the stage's name?
8. **category** — Does a category group parameters (owner, 2026-11-17 and 2026-11-28), items (2026-12-07), or both, and is `terms.domain` its home?
9. **evidence** — Which stage admits a source: evidence (`CLAUDE.md` §3, "what was admitted") or judgment (the owner's second statement in that entry)? What "admission" names follows the answer.
10. **minimum** — Which tiers are the "code stratum": T6 only, or the whole **regulatory stratum**? The ledger holds both.
11. **grey** — Which stored fact makes a basis grey for the warning sign: `evidence_type`, `source_type`, `grey_flag` or `metadata_quality`?
12. **verified and unverified** — OD-99, referred back to the owner (ledger *Delegated resolutions 2026-11-27…*): does a source that was retrieved, but whose identity or edition is unconfirmed, take the warning sign as an unretrievable one does?
13. **state** — Two items `governance/tier-system.md` §5 lists as not yet ruled: is OD-10's "'provisional' = thin evidence" the owner's later **thin**, and does every `PROXY` match grade make a value thin?
14. **state** — What `stated` and `pending` on `specifications.state` mean in words, as OD-10 gave for `provisional`.
15. **freshness window** — Which Co-1 re-verification period holds.
16. **umbrella** — Does "never population umbrellas" bar a need keyed on an umbrella identity beside its members?
17. **reader-lens** — Which roles it holds beyond the owner's "person with disability, advocate, architect, etc."
18. **jurisdiction code** — Must `source_locators.jurisdiction`, `lang_jur_map.jurisdiction` and `term_aliases.jurisdiction` hold only `base_jurisdictions` codes, and where does the `term_aliases` row whose jurisdiction reads `colloquial` belong? The ruling of 2026-09-18 left both for a ruling.
19. **provision** — The provision column and its exactly-one rule are the recorder's design, built before ratification. Does it stand; may a provision row name any `terms` row, an active parameter's term included; and may one sentence be filed under both a parameter and a provision? Nothing further is built on it until the owner answers.
