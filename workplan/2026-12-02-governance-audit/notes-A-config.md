# Governance audit, reader A: machine-read configuration and generated files

Reader: Opus subagent, 2026-12-02. Read-only. Every file below was read in full (check-registry.yaml 1–1497,
context-map.yaml 1–2015 with the per-check block collapsed after line 1399 because it repeats the registry,
owner-browser.yaml 1–1202, pipeline-contract.yaml 1–397, stage-map.yaml 1–164, research-contract.yaml 1–353,
research-contract-baseline.json, retired-vocabulary.yaml 1–1004, schema-reference-exemptions.yaml,
mining-screens.yaml, doctrine-deltas.json).

Live state used for verification, all re-derivable (rule 7a; do not quote these, re-run):
- schema version: `python3 -c "import sqlite3;print(sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True).execute('pragma user_version').fetchone())"` (168 at reading).
- the repository is a shallow clone (`git rev-parse --is-shallow-repository` → true), so old commit SHAs cannot be resolved here.
- "Ran" below means a read-only script run in this session. No `run_checks.py` suite was run. `python3 scripts/generate/context_map.py --stdout` (writes nothing) was run once, to diff the committed map.

Dispositions use the brief's five verbs. "Breaks" lists what a move or deletion would break.

---

## 1. governance/check-registry.yaml

**(1) What it is.** Config read by code. It is the single inventory of checks, batteries, kinds (path → work-kind
classification), the `no_floor` vocabulary, and the dependency list (CLAUDE.md §1: "`batteries:` is the one home of
the dependency list"). Derive the check count with `python3 -c "import yaml;print(len(yaml.safe_load(open('governance/check-registry.yaml'))['checks']))"`
(89 at reading). Roughly a third of the file's lines are narrative comments (128–174, 487–504, 877–901 and others).

**(2) Readers.** `git grep -l -F check-registry -- scripts schemas .github .claude skills tests`:
- `scripts/run_checks.py` (the only invoker: kinds, batteries, checks, `no_floor_kinds`, quarantine via `--list`).
- `.claude/hooks/ensure-deps.sh` (reads `batteries:*.deps`).
- `.github/workflows/ci.yml`, `scripts/preflight.sh`.
- `scripts/audit/pipeline_contract_audit.py` (reads `checks` and `quarantine`, line 77), `derived_not_curated_audit.py`,
  `retired_vocabulary_audit.py`, `skill_vocabulary_audit.py`, `research_tooling_separation.py`,
  `provenance_artefact_audit.py`, `migration_reproducibility.py`.
- `scripts/generate/context_map.py` (copies every check into context-map.yaml, see §2).
- `scripts/ci_helpers/repo_files.py`, `scripts/dbcore.py`, `scripts/validate_schema.py`,
  `scripts/validate_verification_consistency.py`, `scripts/research/retrieval_log.py`, `scripts/research/page_image.py`,
  `scripts/tests/test_db_integrity.py`, `scripts/tests/test_state_graph_instrument.py`, `.claude/agents/repo-sweep.md`,
  `.claude/commands/orient.md:14`.
- Also `workplan/pipeline-state-graph/build_graph.py:10`.
If it is moved or deleted, the runner, CI, preflight, ensure-deps and about eleven audits all break at once.
**Keep in place.**

**(3) Stated vs actual status.** The file has no status header. Each check's `level:` is its only status. At reading,
57 were advisory, 30 blocking and 2 informational (derive:
`python3 -c "import yaml,collections;print(collections.Counter(c['level'] for c in yaml.safe_load(open('governance/check-registry.yaml'))['checks']))"`).
- **CLAUDE.md is stale against the registry, not the other way round.** CLAUDE.md rule 7a says `citation_mining_session` "is blocking".
  The registry has `level: advisory` (check-registry.yaml:404), and its own note concedes it at :416 ("which mattered more while it was
  blocking, and still misreports now it is not"). `.ignore` also says "LATEST-RESEARCH is read by the BLOCKING citation_mining_session
  check". That is two prose callers restating a checked fact that is now false.

**(4) Hand-typed volatile facts (rule 7/7a).**
- `min_items: 1000` (:196), `50` (:207), `20` (:218), `10` (:844, research_contract_sync). Rule 7a names a `min_items`
  threshold as a hard-coded shape. Each is currently met (`git ls-files '*.md' | wc -l` → 1875, `*.json` 673, yaml 48), so none is false
  today. They are still exactly the shape rule 7a describes, and the other floors in the file are 1 "never the count" (:1060–1061).
- :50–56 "Eleven of the 33 had gone false … It was four": a dated narrative, flagged as such. It is history, not state.
- :895–896 (run_checks.py, not this file) "51 of 57 checks", "29 checks": a hard count in the C7 comment of the reader.
- :501 "examines 83 leads": quoted as history from git.
- :1104 "~27s", :1092 "~2s": timing claims [UNVERIFIED].
- :1241 `/tmp/work14.db` live-smoke leg: a scratch path baked into a note.

**(5) Contradictions.**
- **Kinds used but not defined.** `always` (8 checks), `docs` (3: claude_skills_loadable :508, claude_md_spine :516,
  skill_vocabulary_audit :668), and `code` (schema_reference_audit :528) are not keys of `kinds:` (:2–44). `always` is a runner
  special case (run_checks.py:209). `docs` and `code` are tokens no path can ever classify to, so they select nothing: these are dead
  tokens on live entries. Derive with the python one-liner in §A of the Appendix.
- **The `render` kind is dead.** Its paths are `parts/** site/** specs/** index.html assets/**` (:28–35). `site`, `specs` and
  `index.html` do not exist, and no check lists `render` among its kinds. Its description, "Generated product surfaces … always derived"
  (:29), contradicts the owner's 2026-08-27 ruling, quoted in CLAUDE.md §3: "no committed file is one".
- **A non-standard basis.** `author_fidelity` has `basis: DR-2026-08-19 §7 adversarial pass, lens L1 (2026-08-19)` (:639). run_checks.py's
  C7 (:900–903) admits only a criterion id, `hygiene` or `unattributed`. The value passes C7 only because it contains no `/`
  (run_checks.py:932). It is a fourth form the stated rule does not allow.
- **`validate_cross_refs` and `doctrine_recheck`** both carry `no_floor: not-instrumented` (:231, :654) while saying in the same
  sentence that "SINCE 2026-11-16 (T-075) it prints EXAMINED as the SUM". The reason is now contradicted by the entry itself. Both also
  cite "CLAUDE.md guardrail 1" (:234), but CLAUDE.md has no guardrails (`grep -n guardrail CLAUDE.md` → none).
- **validate_jurisdiction note (:587–589).** It names "`standards-registry.md` and `data/sources/`". `data/sources` does not exist.
- **graph_audit note (:1090–1092).** It says "items/connections/sources feed the graph". The item layer was dropped (CLAUDE.md §7), and
  `connections` holds 0 rows.
- **attestation_evidence note (:797).** "Level-2 shakedown per audit.yml's original comment; flip to blocking once the Day-7 gate is met."
  `audit.yml` is retired token RV-003, and "Day-7 gate" is defined nowhere a reader can find [UNVERIFIED that it is defined anywhere].
- **metadata_integrity_audit note (:1063).** "Advisory, as it was in research-contract.yml" (retired token RV-004).
- **context_map_fresh (:1303–1317)** sits in battery `render` with `basis: hygiene`. The context map is not a render surface.
- **The quarantine entry (:1491–1497)** points at `_archived/scripts/validate_db.py`. CLAUDE.md §8: "Git history is the archive for CODE.
  Do not copy scripts to `_archived/`." The archived script still exists (`ls _archived/scripts/validate_db.py`).

**(6) Retired or superseded entries.**
- Quarantine `validate_db` (:1492), retired 2026-08-15. It is history and is listed only so `--list` prints it.
- The comment block :487–504 records the deleted `validate_schema` entry. That is history in a config file, and git log is its home
  (CLAUDE.md: "Correction histories do not live here").
- The research-battery comment :128–174 has a dated "CORRECTED 2026-09-18" sub-block, also history.

**(7) Dead entries.** The kinds `docs` and `code` (above). The `render` kind and its three missing paths. Every script path in `cmd:` exists
(verified by script: no MISSING). The quarantine row is dead code kept alive by the file.

**(8) Disposition: keep in place, but trim.**
- Remove the `docs` and `code` tokens, or define them.
- Delete the `render` kind, or repoint it.
- Normalize `author_fidelity`'s basis to `unattributed` or to a criterion id.
- Re-level `validate_cross_refs` and `doctrine_recheck` to `min_items: 1`, or rewrite their reasons.
- Strip the narrative comment blocks (:45–69 can shrink to a pointer, and :128–174, :487–504 and :877–901 belong in git history or a DR).
- Fix the stale notes (:234, :587, :797, :1063, :1090).
- Delete the quarantine entry and `_archived/scripts/validate_db.py` per §8 (it breaks only `--list` output and
  pipeline_contract_audit's quarantine loop, which iterates an empty list fine) [UNVERIFIED that no criterion cites validate_db].

---

## 2. governance/context-map.yaml (GENERATED)

**(1) What it is.** A generated file. Generator: `scripts/generate/context_map.py`. Its header (:1–33) says "regenerate it, do not edit it"
and "DETERMINISM IS THE CONTRACT … which is what makes --check meaningful". It is **committed and checked** by `context_map_fresh`, which
is **advisory** (check-registry.yaml:1314). The file repeats the registry's check list (context-map.yaml:1298–end) and the DB's
table list, FKs and writers.

**(2) Readers.** No code reads it except its own generator's `--check`. Mentions are prose only: `skills/integrity-protocol_SKILL.md:36`,
and comments in migrations 072, 073 and 164. CLAUDE.md does not mention it. Deleting the committed file breaks only `context_map_fresh`
(the registry entry has to go with it) and the skill sentence.

**(3) Stated vs actual.** It claims to be fresh by construction. **It is stale on main now.** A `--stdout` diff against the committed file
shows `db_fingerprint d6ab2fb2afb1` → `8148f6796146`, `adversarial_findings 207`→`222`, `adversarial_passes 10`→`11`,
`base_parameters 10`→`11`, `data_migrations 490`→`498`, `gaps 390`→`392`, `search_executions 203`→`208` and more, plus
`newest_workplan`. Re-derive with `python3 scripts/generate/context_map.py --stdout | diff governance/context-map.yaml -`.
This is §5(b) in action: an advisory freshness gate lets a "derived" file sit wrong.

**(4) Volatile facts.** All are generated. The defects are **generator bugs** that make the committed values false:
- **`pointers.live_project_instructions: project-instructions-v10_9.md` (:104–105) is false.** The live PI is v10_14
  (`ls governance/project-instructions-v*.md | sort -V | tail -1`). The generator uses a plain `sorted()` (context_map.py:220–221),
  which is exactly the trap CLAUDE.md §7 warns against ("plain `sort` picks the wrong one").
- **`directories.sessions.hidden_from_ripgrep: false` (:79–82) is false.** `search_visibility` in the same file lists `sessions/**`
  (:22). Cause: context_map.py:274 compares `name == d.strip("/")`, and `"sessions/**".strip("/")` is `"sessions/**"`.
- **`writers._note` (:562–567) cites "CLAUDE.md §0 rule 4"** for the never-write-the-DB rule (generator :138, :294). CLAUDE.md has no
  §0. The rule is rule 3.
- **The generator header says "CLAUDE.md … says of itself 'a derived map, not a source of truth'"** (context_map.py:18–19). The current
  CLAUDE.md contains no such sentence [verified by reading CLAUDE.md in full].
- **`newest_workplan`** globs only `workplan/2*.md` files, so dated plan *directories*, such as `workplan/2026-11-12-bidirectional-pipeline/`,
  are invisible to it (context_map.py:218–219).
- **`search_visibility.hidden_from_ripgrep`** includes `references/audits/` (:19). CLAUDE.md §7's list omits it. Under CLAUDE.md:5 this is
  CLAUDE.md's error to correct.

**(5) Contradictions.**
- **`pointers.doctrine_sha: 2518e1b` (:100)** is the live blob of mission-and-epistemics.md. doctrine-deltas.json says
  `"current": "0f2f525"` (see §11). There are two "current doctrine" values in governance, and they disagree.
- **`checks:` (:1298–end)** is a second copy of the registry's id, level, battery, kinds and cmd. It is generated, so it is not a curated dual
  home, but nothing reads it.

**(6)/(7) Retired or dead.**
- `directories.parts` (:63–66) is described as "retired: only _MOVED.md stubs remain". That is still true (3 files).
- `tables_with_no_writer_at_all: reasoning_doc_citations` (:559–560) is an orphan table.
- `v_item_provenance` (:188) is still a live view (`select name from sqlite_master where name='v_item_provenance'`). By name it is
  item-layer residue. Its body is now keyed on parameter_id, so it is a naming finding, not a broken view.

**(8) Disposition: delete the committed file (and the `context_map_fresh` entry); keep the generator, run with `--stdout` on demand.**
Evidence:
- Nothing reads the file.
- It is stale on main under an advisory gate.
- Three of its pointer values are wrong because of generator bugs.
- Its whole content is derivable on demand.
- Committing it adds a "readable and wrong" surface, which is the generator's own stated reason to exist (context_map.py:10–16).

If the owner prefers to keep it, then:
- fix the sort (`sort -V` semantics), the `**` strip and the §0 citation;
- make `context_map_fresh` blocking, or regenerate it in the same PR as every migration.

Breaks: `context_map_fresh` (remove it), and the skill sentence at `skills/integrity-protocol_SKILL.md:36`.

---

## 3. governance/owner-browser.yaml

**(1) What it is.** A data file: judged content read by code. Its header (:3) says "READ BY scripts/generate/owner_browser_build.py and nothing
else". It holds a per-table glossary, a `words` glossary, 43 decision prompts (OR-*, OW-*, OT-*) and 7 queue SQL lists for the
owner's phone page.

**(2) Readers.** `scripts/generate/owner_browser_build.py:50` (`load("owner-browser.yaml")`), plus prose mentions in the gap rows of data
migrations. Moving the file breaks the build's `load()` (path is hard-coded at :44–45). Deleting it disables the owner page.

**(3) Stated vs actual.**
- `ratified_by: null`, `ratified_on: null` (:33–34), "the owner has not ratified them" (:9–10). Nothing in the ledger found by this reader
  ratifies the glossary [UNVERIFIED: the 2026-11-25 grant, "authority granted to opus to approve and ratify", at project-standards.md:8501
  might be read to cover it].
- **OR-5b has no `answered:` key (:281–303), so the page shows it as open.** Ledger `references/project-standards.md:6174`:
  "OR-5b STATUS: ANSWERED BY THE OWNER, PARTLY (the test is named; its three edges above are open)". It is stale. Every other decision
  carries `answered` or `resolved_under_delegation` (derive with the one-liner in Appendix §B).

**(4) Volatile facts.**
- OR-17b (:676): "the stored aliases are 1,163 rows (the audit counts them)". This is a hand-typed count beside the command that
  supersedes it [UNVERIFIED current value: run `python3 scripts/audit/alias_provenance_audit.py`].
- OR-5b (:289) and OR-23b (:851) carry "As of 2026-10-29 …" with a re-derive SELECT. That is compliant with rule 7a's fallback. Re-run
  today, `verification_status` shows 8 UNVERIFIED against the "six" stated (:851), so the dated figure has moved, as its own line warns.
- `words` "T-1 to T-8, D-1 to D-8 … the 2026-10-23 resolution workplan" (:116–117) is dated vocabulary. The project has since moved to
  the T-0xx and T-1xx numbering of the 2026-11-12 plan.

**(5) Contradictions.**
- **The marker definition contradicts operative doctrine.** `words` → marker (:110–111) reads "● confirmed. ◐ policy or standards only.
  ○ grey, thin, or unverified because the source could not be retrieved." Owner 2026-11-14, governance/tier-system.md:63–70 and
  CLAUDE.md §6 give: ● T1/T2/Co-1/Co-2; ◐ T3/T4; ○ T5/T6; ⚠ in place of the circle for grey, unverified or thin. The page teaches the
  owner the superseded semantics. OR-22b's context (:807) repeats it: "A regulation-only determination reads ○ (grey, thin or unverified)".
- **The glossary misses live tables.** `base_jurisdictions`, `base_quantity_kinds` and `base_units` have no gloss (script: "table no gloss").
  The header (:13–14) says the build prints this, so the page is currently flagging its own gap.
- OR-1c context (:171) mentions "a medical condition, deleted by the owner on 2026-11-16", which is correctly annotated. OK.

**(6) Superseded.** OR-5 (:258–280) is superseded in substance by the ledger, as are OR-6 by OR-6c, OR-22 by OR-22b and OR-23 by OR-23b.
All are marked answered, and they are kept as history. The file is accreting a closed-question archive: 42 of 43 decisions are answered.

**(7) Dead.** None of the queue SQL errors against the live DB (all seven ran). At reading, `open_follow_ups` and `catalogue_names` return 0
rows.

**(8) Disposition: move out of governance/ to sit beside its only reader, for example `scripts/generate/owner-browser.yaml`, and trim.**
- Fix the marker gloss and OR-22b's context to tier-system §5.
- Add `answered:` to OR-5b, with the partly-answered state.
- Add the three missing glosses.
- Archive answered prompts (closed OR/OW/OT entries) to `_archived/`, or drop them, since the ledger is their record.

Breaks on move: `owner_browser_build.py:44–50` (`os.path.join(REPO,"governance",name)`) and the header's self-description. It is doctrine-free
data: a UI copy deck, not governance.

---

## 4. governance/pipeline-contract.yaml

**(1) What it is.** Config read by code, carrying doctrine. It is the single home of the stage ids (CLAUDE.md §3), the per-stage
criteria with `check:` pointers, the re-entry carriers, the cross-stage criteria, and `translation.default_stage`.

**(2) Readers.**
- Code: `schemas/pipeline_contract.py`, `scripts/run_checks.py` (C7, :911–919), `scripts/audit/pipeline_contract_audit.py`,
  `claude_md_spine.py`, `adversarial_pass_audit.py`, `research_batch_dod.py`, `skill_vocabulary_audit.py`, `graph/extract_contract.py`,
  `scripts/db.py`, `scripts/dbcore.py` (translation default), `scripts/generate/owner_browser_build.py`, `scripts/tests/test_pipeline_contract.py`,
  `test_state_graph_instrument.py`, `test_db_amend_writers.py`, `test_translations.py`, and `skills/run-pipeline_SKILL.md`.
- **Line-number citers.** `workplan/pipeline-state-graph/atoms/*.jsonl` cite this file by line number (atoms-contracts.jsonl: 19 hits;
  build_graph.py `--check` verifies each quote within three lines of its cited line). The file says so itself at :380 and :391:
  "Appended at the end: hand-written atoms cite the lines above by number." **The file has become un-editable above its tail**: every
  correction must be appended as a comment rather than made in place. That is the direct cause of the dangling notes at :383–397.

Moving the file breaks all of the above and the `claude_md_spine` blocking gate. **Keep in place.**

**(3) Stated vs actual status.**
- **`ratified: false` (:3) and the comment at :4–7 ("Ratifying the corrected contract is owner decision OD-17") are false.** Ledger
  `references/project-standards.md:7986–7987`: "OD-17: the corrected contract is ratified … OD-17 STATUS: ANSWERED BY THE OWNER"
  (2026-11-19). The file's own tail (:396–397) says "OD-17 ratified the contract before it was made". The header and the tail contradict
  each other inside one file. Caveat for the auditor: the ledger at :7983 records "[ASSUMPTION: 'all' includes OD-17 … the owner has not
  been shown the contract diff in this session]".
- `status: ACCEPTED` matches the DR.
- Of the header's listed preconditions (:5–7), "the ci.yml doctrine-gate mismatch" is moot: the doctrine gate was abolished 2026-08-19
  (:347–350, in this same file).

**(4) Volatile facts.**
- **`figure-role-stated` (:229–230):** "the eight rows that predate the migration are reported UNGRADED". Live:
  `select count(*), sum(figure_role is null) from source_value_extractions` → 215 and 0. **False now.**
- **`reproducibility-invariant` (:358):** "reproduces the 7 core invariants". `scripts/audit/migration_reproducibility.py:51` says "The
  invariants are DERIVED, not listed. This was six hardcoded table names". **The count is false or meaningless.**
- `base-parameter-vocabulary` references (:48) "DR-2026-08-19:127 (42 of 93 names …)" is a cited historical measurement. Acceptable.
- `discovery-provenance` (:147–170) is a 23-line criterion carrying migration history ("RETIRED 2026-09-28 (phase 2b) … migration 100 in
  the same PR is the unrelated GAP-053 fix"). That is narrative in a criterion field.

**(5) Contradictions.**
- **The judgment `anchor:` (:185)** says "the 4-state determination machine + convergence + directness". It is superseded by the appended
  note (:383–391): convergence belongs to synthesis and the machine to specification. The note says the anchor "is read through this note
  until the governance text edit … is made", and the correction (:392–397) says that edit "has NO task". The anchor is known wrong and
  is left wrong.
- **Duplicate re-entry carrier.** `evidence-from-specification-skim` (:177–183) and `judgment-from-specification-skim` (:267–273) are
  byte-identical apart from the id: same table, column, value, text and REQ refs. That is a dual home inside one file (rule 5).
- **`base-schema-validates` (:26–30).** The criterion is "Every base vocabulary validates against its declared schema", with
  `check: scripts/validate_schema.py`. The registered run of that file is `--cross-check` (check-registry.yaml:534–546), which
  "reconciles research_code_leads against _archived/data/jurisdictional_values" (check-registry.yaml:497–499). The named enforcer checks
  something other than the criterion. (`column_vocabulary_audit` also claims this basis, :1300.)
- **`adherence-log` (:341–345)** requires "`[ADHERENCE-LOG — stage N: <name>]`" with numbered stages. The stages are named ids, not
  numbers, and `grep -n ADHERENCE-LOG scripts/audit/adherence_log_audit.py` returns nothing, so the named enforcer does not check the
  stated string. Its reference `governance/userPreferences-v6.2-deltas.md` exists.
- **`discovery-provenance` (:154–155)** says "`derivation_chain` and `search_queries_used` stay unreachable and are named for retirement".
  Both columns are still live on `evidence_sources` (PRAGMA). They are named, not retired.
- `specification` criterion `governing-refs-nonempty` (:294–296) is consistent with the schema: `specifications.governing_refs` exists and
  is frozen history.
- Anchors use retired framings: `evidence` anchor "EvidenceSource corpus (ENT-02)" (:136, entity code), and `research` anchor "workplan
  phase B" (:105, an unidentifiable plan) [UNVERIFIED which plan].

**(6) Superseded.**
- The OD-17 header (see 3).
- The judgment anchor (see 5).
- `register-invariants` (:324–333) is "UNENFORCED", with its check deleted. The criterion is kept as an owed item.

**(7) Dead or unenforced.** Five criteria have `check: null`: base-direction-from-source, convergence-independence, comparator-recorded,
opus-routing and register-invariants. Derive with
`python3 -c "import yaml;c=yaml.safe_load(open('governance/pipeline-contract.yaml'));print([x['id'] for s in c['stages'] for x in s.get('criteria',[]) if not x.get('check')])"`.

**(8) Disposition: keep in place, but repair in one tooling PR that also rewrites the atoms' line citations.**
- Set `ratified: true` (citing the ledger at :7986), or record the [ASSUMPTION] as an owner question.
- Fix the judgment anchor and delete the two appended notes.
- Merge the duplicate skim carrier.
- Delete "eight rows" and "7 core invariants".
- Move migration narrative out of the criterion text.

The structural defect is the line-number coupling to `workplan/pipeline-state-graph/atoms/*`. Either retire those atoms (that instrument was
"scheduled to retire at the end of the simplification plan": owner-browser.yaml:986) or make them cite by quote, not by line.

---

## 5. governance/stage-map.yaml

**(1) What it is.** Judged data read by code. It maps table → stage id (`judged_by` :42, `judged_on` :43). It holds 64 table keys, which
equals the live table set (script: missing ∅, extra ∅).

**(2) Readers.**
- `scripts/generate/owner_browser_build.py:50`.
- `scripts/tests/test_scan_contract.py:1944, :2280` (a registered test).
- `workplan/pipeline-state-graph/build_graph.py:166, :703–705` (its `--check` is not registered).
- `workplan/pipeline-state-graph/walkability.py:3, :25`.

Moving it breaks the owner build, test_scan_contract (two loads) and both instrument scripts.

**(3) Stated vs actual.**
- Header :19–26: the falsifier is `build_graph.py --check`, and "no registered check reads this file until step 4.4 registers its
  successor". `test_scan_contract` does read it, so the statement is partly stale.
- **An owner ACTION is unexecuted.** Ledger `references/project-standards.md:4760` (OW-1, 2026-10-29 third) says "`governance/stage-map.yaml`
  gains a `views:` key", and ACTION (9)–(10) at :4779 adds "Map views to stages … Register walkability.py as the stage-pair gate once views
  are mapped". The file has no `views:` key, and the registry has no walkability entry.

**(4) Volatile facts.**
- **":34 'STILL OWED: the 20 views'"**: there are 30 live views (`select count(*) from sqlite_master where type='view'`). False.
- ":37 'Five such views currently have no reader at all'": migration 164 (`164_drop_unread_views.sql`) dropped unread views since
  [UNVERIFIED current figure; likely false].
- ":6 '~89 lines'", ":14–16 '26 tables … 17 of 89 objects'": quoted measurements from a spec. They are history.
- The dated change log in comments (:44–92) is history in a config file. git log is its home.

**(5) Contradictions.**
- `cross-stage` and `infrastructure` are used as values (:127, :158, :100–101, :115–116) but are not pipeline-contract stage ids. The
  header defines them (:28–32), and build_graph's check "stage ids … that the contract does not define" (:705) must special-case them
  [UNVERIFIED how].
- `weighting_profile: render` (:159). The render stage is otherwise empty of tables, because the owner ruled render is read from the DB.
- `disputed: {}` (:164) is an empty block kept for a convention.

**(6)/(7)** No dead table keys.

**(8) Disposition: keep, trim, and execute OW-1.**
- Delete the change-log comments (git holds them).
- Fix ":34 20 views".
- Add the `views:` key per the owner's ACTION.

Location: either keep it in governance/ as Layer-1 config, or move it beside the contract. A move breaks four readers. Recommend keeping it in
place.

---

## 6. governance/research-contract.yaml

**(1) What it is.** Doctrine in YAML, read by code. It holds R1–R17 plus a footer. `status: OPERATIVE` (:44). It is the source for the
SessionStart hook payload in `.claude/settings.json`.

**(2) Readers.**
- `scripts/generate/research_contract_hook.py` (generates the hook; `--check` is registered **blocking** as `research_contract_sync`,
  check-registry.yaml:832–844).
- `scripts/audit/research_batch_dod.py` (enforcer cross-reference).

Moving it breaks both readers, the blocking gate, and the hook's regeneration. CLAUDE.md §7 also warns that the hook reader indexes
`SessionStart[0]` by position. **Keep in place.**

**(3) Stated vs actual.** OPERATIVE, adopted by DR-2026-07-25. Under rule 0, the following later rulings supersede text in it:
- **R4 hook (:119) "Cross slug x EVERY lens"** conflicts with OR-8 (answered 2026-10-29 second, owner-browser.yaml:391–410 and the ledger),
  which judges exhaustion **per parameter**, not per slug. R4's own later sentence says "THE KEY IS RULED: a cell is parameter_id … x … lens",
  so the hook contradicts itself within one line. CLAUDE.md §6 adds: "Do not read `slug × population` as any part of the answer".
- **R2 hook (:79–80) "Depth 2-3 via citation-miner"** contradicts the citation-miner skill: `skills/citation-miner_SKILL.md:7` "Depth-1
  only", and :337 "## 6. Depth-1 Rule (hard constraint)". R2's `resolution:` (:89–94) claims depth 2-3 is citation-miner's traversal target.
  That claim is false against the live skill. **This text is injected into every session.**
- **R10 hook (:217–218)** "the scheduled url-verification cron … pushes a DB blob to main". There is no scheduled workflow
  (`.github/workflows/` holds only `ci.yml`, which has no `schedule:`). False.
- **The footer (:352)** reads "Never author best_practice_synthesis below the Opus floor". No `best_practice_synthesis` table exists; only
  the view `v_best_practice` does. The term "best practice" was the subject of the 2026-11-14 supersession sweep
  (`references/project-standards.md:6718`, :7956–7958).

**(4) Volatile facts.**
- R12 resolution (:255) "db.py:2383 refuses …" is a line-number pointer into db.py, almost certainly drifted [UNVERIFIED]. (:257) "The
  table now holds 0 rows" refers to `jurisdictional_values`, which no longer exists in the DB (sqlite_master has no match), and (:260) cites
  "83 archived leads".
- R5 (:149) "A deliberate, narrow loosening, for the owner to confirm": an owner question left open since 2026-10-02 [UNVERIFIED whether
  it was answered].

**(5) Contradictions.**
- The R2, R4, R10 and footer items above.
- R1 (:62–73) says T2 here means "disability-led NGO/advocacy publication". That is a different meaning of T2 from tier-system.md's "T2
  synthesis" (CLAUDE.md §6). It is a same-symbol, two-meanings hazard in text injected into every session.

**(6) Superseded.** The R4 slug framing (OR-8). R2's depth claim (the skill). R12's 2026-09-02 narrative (now history).

**(7) Dead.** The R10 cron sentence and the footer's table name.

**(8) Disposition: keep in place, but trim.**
- Correct R2, R4 and R10 and the footer, under rule 0 and against the live skill and schema.
- Move every `resolution:` narrative into the DRs it cites (DR-2026-08-01 is the resolutions record), and leave one-line pointers.

Each edit regenerates `.claude/settings.json` through `research_contract_hook.py --write`, because the sync gate is blocking.

---

## 7. governance/research-contract-baseline.json

**(1) What it is.** Data read by code: a ratchet of inherited debt counts per rule.

**(2) Readers.**
- `scripts/audit/research_batch_dod.py:161` (`BASELINE_PATH`; `--check-baseline origin/main` is registered **blocking** as
  `research_contract_baseline_ratchet`, check-registry.yaml:819–831).
- `scripts/audit/observation_verbatim_audit.py:51`.
- `.claude/commands/batch-done.md:61`.

Moving it breaks two readers and the blocking ratchet, and the ratchet compares against `origin/main` **at this path**, so a move needs a
two-step migration.

**(3) Stated vs actual.** `captured_at: "2026-10-02"` (:3), but the file was last changed on 2026-10-30 (commit 64fbc17, R16-adjudicate
11 → 8). The capture date is stale.

**(4) Volatile facts.** The counts are hand-written by design. That is a ratchet, the sanctioned shape. Whether each is still at its floor is
[UNVERIFIED: run `python3 scripts/audit/research_batch_dod.py --all`].

**(5) Contradictions.** The file mixes research-contract rule keys (R*) with two non-contract keys (`observation-quote-missing`,
`observation-quote-unscoped`) owned by a different enforcer (`observation_verbatim_audit.py`), so one baseline file serves two audits.

**(8) Disposition: keep in place** (the ratchet's path is load-bearing). Either drop `captured_at` or update it on each change. Optionally
move it beside its enforcer later, in a two-PR sequence. It is tooling data, not doctrine.

---

## 8. governance/retired-vocabulary.yaml

**(1) What it is.** Config read by code. Its header (:1–76) carries doctrine: an admission test plus a mention-vs-use rule. It holds 27
active entries (derive: `python3 -c "import yaml;print(len(yaml.safe_load(open('governance/retired-vocabulary.yaml'))['entries']))"`),
global exemptions, `deferred:` and `rejected:`.

**(2) Readers.**
- `scripts/audit/retired_vocabulary_audit.py`, registered twice, both advisory: `retired_vocabulary` with `kinds: always`, and
  `retired_vocabulary_audit_selftest`.
- `scripts/generate/context_map.py`, indirectly via the registry.
- `.ignore` cites it as its authority ("Every entry is already on the global `exempt_paths` list in governance/retired-vocabulary.yaml").
- The contract criterion `base-retired-vocabulary-not-taught` (pipeline-contract.yaml:79–83) names it.

Moving it breaks the audit's path constant and those two prose callers.

**(3) Stated vs actual.** "STATUS: OPERATIVE … advisory" (:3–5) matches the registry.

**(4) Volatile facts (each in a `note:`, which the file declares as "DATED MEASUREMENTS" at :75–76; still, these figures are undated and
now false):**
- RV-019 (:572): "`evidence_source_authors` (1,478 rows)". Live: 142 (`select count(*) from evidence_source_authors`).
- RV-001 (:177–178): "all 67 tables and all 18 views" is dated 2026-08-05. Live: 64 tables and 30 views.
- Deferred SUPERSEDED (:834): "'[]' on all 162 rows". Live `decisions` holds 188 [`select count(*) from decisions`].

**(5) Contradictions with rulings and schema.**
- **RV-001 replacement (:174–175) "the four lens columns (LED-132)".** The owner deleted the medical lens on 2026-11-16 (CLAUDE.md §6:
  "the owner deleted the fourth"). It is now three. False.
- **RV-010 (:613–616) and RV-011 (:634–635)**: `retired_by: "DR-2026-07-22-work-from-axes"`, with replacements "the specific functional
  axis". CLAUDE.md rule 0: "on 2026-08-18 the owner ruled `axes` a bad coined term, marked 'do not relitigate'". The replacement text
  teaches the retired framing. CLAUDE.md §6 requires "the ICF/access-need frame with codes AND names, never bare axis codes".
- **RV-002 note (:204–214)** says `validate_db.py` "is quarantined … until the script is fixed or retired (an owner decision)", and that
  `migrate_evidence_sources_v2.py` "belongs in _archived/ … but archiving is owner-gated". Both are stale. validate_db was retired
  2026-08-15 (check-registry.yaml:1497). Both scripts already sit in `_archived/scripts/`. CLAUDE.md §8: removing code is not owner-gated,
  and code is not archived.
- **Header :60–62** says "`check-registry.yaml`'s header may say which four lists it replaced". The registry header says no such thing.
  The exemption's warrant is gone.
- **Rejected `E-01 .. E-20` (:979–986)** reasons that "`E-08` is … Corridor Clear Width, a live `items.item_code` (correct spelling)". The
  item layer is dropped (CLAUDE.md §7), and E-08 is now prior-version content, never a live key. The rejection's premise is false, so the
  question needs re-asking: the token may now meet admission tests 2 and 4 on the live surface.
- **Rejected "two-marker scheme" (:998–1004)** says "already recorded in CLAUDE.md §6". CLAUDE.md §6 now records a four-symbol scheme
  (● ◐ ○ ⚠) and no two-marker drift note. The pointer is stale.
- Pointers to CLAUDE.md sections that no longer exist: "CLAUDE.md §0 and §7 narrate the fold" (:229), "§10" (:612), "§4 names the old
  name once" (:660), and "§9-2" (:849).

**(6) Superseded and obsolete entries.**
- RV-003/RV-004 exemption lists (:236–242, :283–289) name PI snapshots v10_7 to v10_13. None of them contains `audit.yml` or
  `research-contract.yml` (literal check), so all 14 exemptions are dead. v10_14, the live PI, still names `audit.yml` 5 times
  (`git grep -c -F audit.yml governance/project-instructions-v10_14.md`). The "owner-gated residue" (:251–263) is still true.

**(7) Dead entries.** This was a scripted literal check of each per-entry `exempt_path`: does the file exist, and does it contain the token?
- **Paths that no longer exist:**
  - `skills/reasoning-doc-citations_SKILL.md` (RV-012 to RV-016).
  - `working/evidence-migration/**` and `working/pilot/**` (RV-020).
  - The global `scripts/migrate/**` and `scripts/db/**` (:156–157; both directories are gone, moved to `_archived/scripts/`).
- **Files exempted that no longer contain the token** (the exemption is inert): CLAUDE.md under RV-002, RV-003, RV-004, RV-008, RV-009,
  RV-012 to RV-017, RV-010, RV-011 and RV-020; `governance/check-registry.yaml` under RV-002 and RV-012 to RV-016;
  `scripts/audit/db_path_env_audit.py` under RV-009; `scripts/db.py` under RV-022 and RV-023; and most of the RV-014 to RV-016 lists.
  Full list: run the script in Appendix §C.
- **Caveat:** phrase entries match case-insensitively (`retired_vocabulary_audit.py:108`). `governance/functional-taxonomy.md` does hold
  RV-011 in another case (`grep -ci` → 2), so that one exemption is live.
- RV-024 has an empty `exempt_paths:` (:748).

**(8) Disposition: keep (it is the enforcer's config), but prune hard.**
- Delete every dead or inert exemption.
- Fix RV-001, RV-010 and RV-011 (rule 0: axes; medical lens) and RV-002.
- Re-open the E-0x rejection.
- Move the dated incident narratives (:362–386, :913–935, the RV-023 and RV-025 notes) to git history or a DR.

CLAUDE.md §8 asks of any check "what wrong thing reaches the guidebook", and this one is advisory, so the owner may also weigh deleting the
whole register in favour of `skill_vocabulary_audit` (which resolves tokens against the schema) [judgment for the auditor].

---

## 9. governance/schema-reference-exemptions.yaml

**(1) What it is.** Config read by code. It holds 5 exemptions for `schema_reference_audit.py` (blocking).

**(2) Readers.** `scripts/audit/schema_reference_audit.py:31` (`EXEMPTIONS = os.path.join("governance", ...)`). A move breaks that
constant only.

**(3)–(7)**
- Every entry still has a live subject:
  - `zzz_phantom` and `no_such_table`: `graph_audit.py:332, :356`.
  - `real_table`: `graph/extract_code.py:83`.
  - `evidence_sources_v1_legacy`: `test_db_integrity.py:667–740`, guarded.
  - `items`: `db.py:9387` `_item_subject`, reading `_archived/data/corpus-pre-reset-2026-08-06.db`, which exists.
- The `items` note's "the 93 item subjects the owner admitted … 2026-11-06" is a cited figure from a ruling. Acceptable.
- The header (:4–5) says a stale exemption is reported as STALE. That is a good self-falsifier.
- No contradictions found.

**(8) Disposition: keep. Move it beside its reader** (`scripts/audit/`) if the rebuild wants governance/ doctrine-only. It is pure tool
config. The move breaks one line.

---

## 10. governance/mining-screens.yaml

**(1) What it is.** Data read by a research tool: three versioned title-regex screens (`slope-strict`, `slope-loose`,
`slope-strict-plus-motion`) for citation-mining yield counts.

**(2) Readers.** `scripts/research/mining_screen.py:10, :32, :167`. No registered check reads it. Moving it breaks `SCREEN_FILE` (:32).
Recorded yields cite screens by name in free text (citation_mining notes, 3 rows matching `slope-strict` or `slope-loose`; also data
migrations batch 17 to 19 and retrieval-log payloads). Those are frozen and unaffected by a move.

**(3)–(7)**
- No status field. "Measured: REF-00979 scores 19 of 30 here and 2 of 30 under slope-strict" (:60–61) is a dated measurement about a
  persisted payload. Reproducible by design.
- The screen name lives only in free text in `citation_mining` notes (no typed column). By the owner's 2026-11-06 "one value per cell"
  ruling (CLAUDE.md §4) that is a joined-cell shape [finding for the data side, not this file].
- Domain: ramp slope only, research-instrument data. It is not governance.

**(8) Disposition: move to `scripts/research/` (beside `mining_screen.py`) or to `references/`.** It is research-instrument data, not doctrine.
The move breaks one path constant.

---

## 11. governance/doctrine-deltas.json

**(1) What it is.** Data read by code. It is a hand-curated manifest of doctrine versions of `governance/mission-and-epistemics.md`
(blob/commit SHAs), each with a materiality scope, used by adherence check 7 (re-attestation).

**(2) Readers.**
- `scripts/audit/adherence_log_audit.py:78`, used at :429–497 (`check_7_reattestation_window`). It is reached through the registered
  `attestation_evidence` check (advisory, check-registry.yaml:776–798).
- `schemas/attestation.schema.json:62` (description text).

Moving it breaks `DOCTRINE_DELTAS_PATH`.

**(3) Stated vs actual. Stale, and wrong in effect.**
- `"current": "0f2f525"` (:4). The live blob is `git hash-object governance/mission-and-epistemics.md` → `2518e1b` (context-map.yaml:100
  agrees). The doctrine file changed three times after the last state, which is dated 2026-07-21: commits f23947e and 498057c
  (2026-10-21) and 183a6d6 (2026-11-26). None has a state.
- `current` is read by no code. The audit reads only `states` (:429–431).
- **Effect:** an attestation grounded at the live doctrine blob (`2518e1b`) is not in the index, so `_grounding_order` treats it as
  order 0 ("doctrine_sha not in manifest: treat as pre-oldest", :485–486), and check 7 tells it to re-ground against deltas it already
  post-dates. The workaround in practice: 84 attestations carry `"doctrine_sha": "0f2f525"` (`grep -ho '"doctrine_sha": *"[0-9a-f]*"'
  attestations/*.json | sort | uniq -c`), so they declare grounding on a doctrine version that is no longer the file's content.
- Commits `3fb2882`, `92122f2` and `67f2b02` cannot be resolved in this shallow clone [UNVERIFIED].

**(4) Volatile facts.** The whole file is hand-typed SHAs plus "current", which is rule 8's anti-pattern. A list of a file's versions is
derivable from `git log --format=%h -- governance/mission-and-epistemics.md`; only the **materiality scope** is judgment.

**(5) Contradictions.** With context-map.yaml:100 (`doctrine_sha: 2518e1b`). The open item OI-62
(`workplan/2026-11-12-bidirectional-pipeline/OPEN-ITEMS-PLAN.md`) already says the file "takes a new state when commitment 2 … is amended",
and the 2026-11-26 commit 183a6d6 amended the doctrine file without adding one.

**(8) Disposition: keep only if check 7 is kept, and then derive the SHA list from git and keep only the judged `material` scopes.**
Otherwise delete it together with check 7. `attestation_evidence` is advisory, and its note (:797) points at an undefined "Day-7 gate".
That is the owner's or auditor's call. As committed, the file is false.

---

## Cross-file conflicts seen from this group

1. **Current doctrine version.** doctrine-deltas.json:4 `0f2f525` against context-map.yaml:100 `2518e1b` (live). 84 attestations pin the
   stale one.
2. **citation_mining_session level.** check-registry.yaml:404 advisory against CLAUDE.md rule 7a ("which is blocking") and `.ignore`
   ("the BLOCKING citation_mining_session check").
3. **Pipeline contract ratification.** pipeline-contract.yaml:3 `ratified: false` against project-standards.md:7986 (OD-17 ratified
   2026-11-19) and against pipeline-contract.yaml:396–397 itself.
4. **Marker semantics.** owner-browser.yaml:111 and :807 against tier-system.md:63–70 and CLAUDE.md §6 (2026-11-14).
5. **Citation-mining depth.** research-contract.yaml:79–80 (R2 hook, "Depth 2-3") against skills/citation-miner_SKILL.md:7, :337
   ("Depth-1 … hard constraint").
6. **Coverage key.** research-contract.yaml:119 (R4 "Cross slug x EVERY lens") against OR-8 (per parameter) and CLAUDE.md §6.
7. **Lens count.** retired-vocabulary.yaml:174–175 ("four lens columns") against CLAUDE.md §6 and migration 138 (three).
8. **"axes".** retired-vocabulary.yaml:613–616 and :634–635 teach "functional axis" against the owner's 2026-08-18 ruling (CLAUDE.md
   rule 0 proof).
9. **Live PI.** context-map.yaml:105 (v10_9, a generator sort bug) against CLAUDE.md §7 (`sort -V`, v10_14). retired-vocabulary
   RV-003/RV-004 assume v10_14 is live, and agree with CLAUDE.md.
10. **The ripgrep-hidden set.** context-map.yaml:19 lists `references/audits/` (from `.ignore`), but CLAUDE.md §7's list omits it, and
    context-map.yaml:79–82 contradicts its own :22 on `sessions`.
11. **Render.** check-registry.yaml:28–35 (`render` kind = committed files) against the owner's 2026-08-27 ruling ("no committed file is
    one"). stage-map.yaml's OW-1 `views:` key is owed but absent.
12. **Archived code.** check-registry.yaml:1495 (quarantine → `_archived/scripts/validate_db.py`) and retired-vocabulary.yaml:211–214
    ("archiving is owner-gated") against CLAUDE.md §8 ("Git history is the archive for CODE"; removal not owner-gated).
13. **Line-number coupling.** pipeline-contract.yaml is cited by line by `workplan/pipeline-state-graph/atoms/*.jsonl` and checked by
    `build_graph.py --check`. A doctrine YAML is held hostage by an instrument the owner was told would retire
    (owner-browser.yaml:986, OW-2; the ledger at :4761 instead ordered walkability registered).
14. **Where the files belong.** Of the eleven files, only pipeline-contract.yaml, research-contract.yaml and (arguably)
    retired-vocabulary.yaml's header carry doctrine. check-registry, stage-map, the baseline, both exemption and screen files,
    owner-browser and doctrine-deltas are tool data. context-map is a build artefact. The `governance` work-kind
    (check-registry.yaml:8–16) classifies all of `governance/**`, so any file moved out changes which checks a diff triggers, and changes
    `research_tooling_separation`'s classification (CLAUDE.md rule 10's "named residual").

## Questions only the owner can answer

1. **OD-17.** The ledger ratifies the corrected contract under an [ASSUMPTION] that "all" covered it, and records that the owner "has not
   been shown the contract diff" (project-standards.md:7983). Should `ratified: true` be set, or does the owner want to read the contract
   first?
2. **Is the judgment-stage `anchor:` edit approved?** It moves convergence to synthesis and the determination machine to specification
   (pipeline-contract.yaml:383–397). The file calls this "an OPEN POINT for the owner".
3. **R5's narrow loosening.** The `R5-GREY-WARRANTED:` waiver (research-contract.yaml:142–149) is marked "for the owner to confirm". Is it
   confirmed?
4. **owner-browser.yaml glossary.** Is it ratified (`ratified_on` is null)? Does the 2026-11-25 Opus grant cover it?
5. **Re-attestation.** Should check 7 (doctrine-deltas.json) survive at all? If it does, may the SHA list be derived from git, with only
   the materiality scopes judged?
6. **OW-1 and OW-2.** Should the `views:` key and the walkability registration be executed now as ruled, or has the instrument's
   retirement overtaken them?
7. **The live PI v10_14.** It still names `audit.yml`. Will a v10_15 be issued (retired-vocabulary.yaml:251–263 waits on it)?
8. **Retired-vocabulary register.** Keep the register at all (advisory, mostly dead exemptions), or rely on `skill_vocabulary_audit`'s
   derived resolution? Retiring a check is not owner-gated (§8), but the doctrine `rejected:` items (cross-population, CO-0003) are
   population-taxonomy doctrine.
9. **The research-contract R1 wording.** "T2 = disability-led NGO publication" in the R1 pass, against "T2 = synthesis" in tier-system:
   is the first meaning still the owner's?

## Appendix: re-derivation commands used

- **§A, kinds used but undefined:**
  `python3 -c "import yaml,collections;r=yaml.safe_load(open('governance/check-registry.yaml'));k=set(r['kinds']);print(collections.Counter(x for c in r['checks'] for x in c['kinds'] if x not in k))"`
- **§B, owner-browser decisions without an answer:**
  `python3 -c "import yaml;o=yaml.safe_load(open('governance/owner-browser.yaml'));print([d['id'] for d in o['decisions'] if not d.get('answered') and not d.get('resolved_under_delegation')])"`
- **§C, retired-vocabulary dead or inert exemptions:**
  `python3 -c "import yaml,glob;r=yaml.safe_load(open('governance/retired-vocabulary.yaml'));[print(e['id'],p,'DEAD' if not glob.glob(p,recursive=True) else 'INERT') for e in r['entries'] for p in (e.get('exempt_paths') or []) if not glob.glob(p,recursive=True) or ('*' not in p and e['token'] not in open(p,errors='ignore').read())]"`
  (literal and case-sensitive; re-check phrase entries with `grep -ci`).
- **Context map drift:** `python3 scripts/generate/context_map.py --stdout | diff governance/context-map.yaml -`
- **Doctrine blob:** `git hash-object governance/mission-and-epistemics.md | cut -c1-7`
