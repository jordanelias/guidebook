# Governance folder audit — auditor's synthesis

Auditor: Opus, 2026-12-02, read-only against HEAD `9d95514` (`git log --oneline -1`). Inputs: the five reader notes in
this folder (`notes-A-config.md` … `notes-E-process.md`), CLAUDE.md, and independent re-checks listed in §a.2. No file
other than this one was modified. No `run_checks.py` suite was run; where a check's outcome is stated it was computed
by reading its code and reproducing its logic, never by running the registry.

**Every figure below is re-derivable.** Each one carries its command or names the query; re-run it, do not trust the
figure (CLAUDE.md rule 7a). `Q "<sql>"` means
`python3 -c "import sqlite3,sys;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);print(c.execute(sys.argv[1]).fetchall())" "<sql>"`.
`PS:n` means `references/project-standards.md` line n (append-only; find again by the quoted phrase, since lines drift).

---

## a. Verdict, and what was and was not verified

**Verdict: `governance/` is a working Layer-1 configuration store tangled with a frozen pre-pivot design archive, and
roughly half its files should leave the folder; the machine-read files are sound in place but carry several false
statements, and the doctrine files contradict the owner's 2026-11-14 rulings in at least a dozen places that an owner-planned
task (T-120) already owns.** The folder mixes four kinds of thing with no visible boundary: machine-read config (11
files, all keep-in-place), live doctrine (about 12 files, owner-gated), dead Stage-A/armature design records and change
orders (about 15 files, archivable), and redirect stubs and generated artefacts that cause defects (8 files, deletable).
The most consequential defects are not in prose but in coupling: two blocking gates and every jurisdiction writer
parse literal sentences out of `jurisdiction-philosophy.md` and `tier-system.md`; a blocking gate (`doctrine_recheck`)
cannot fail; a generator names a redirect stub as the live Project Instructions; and an advisory gate
(`retired_vocabulary`) is already red on `main` because of a dead exemption. A rebuild can be done in five PRs, of
which the first two are agent work today and the rest wait on owner answers listed in §j.

### a.1 Scope

All 53 files (`ls governance | wc -l`) were read in full by the five readers. The auditor re-opened every file cited in
§a.2 at the cited line, ran read-only DB queries, reproduced two checks' logic in Python, and opened the rulings named
in §a.2. The auditor did **not** re-read every doctrine file end to end, did not re-verify line numbers for passages
the readers quoted but that are not in §a.2 (these are marked "[reader X]" in §c–§g), and did not resolve the owner's
own words for licensing (legal-regulatory §4) or the R5 waiver.

### a.2 Verification log (40 findings re-checked)

Tally: **35 CONFIRMED, 2 CONFIRMED-with-correction, 3 REFUTED (or materially overstated)**; items not in this table
that the document relies on are labelled [UNVERIFIED] or "[reader X]" where they appear.

| # | Finding (reader) | Result | What was looked at |
|---|---|---|---|
| V1 | `doctrine_recheck` is BLOCKING and cannot go red on its own subject (B) | CONFIRMED, and worse | `check-registry.yaml:642-652` (`level: blocking`, `--cross-ref`); `scripts/doctrine_recheck.py:134` every pass-2.3 finding is WARNING; `:259` `--cross-ref` skips pass 2.4 (the only ERROR source, `:176`, `:199`); `:302` exits 1 only on ERROR. **New:** its WARNINGs are false positives. The inventory regex reads only the first 1000 characters (`:63-65`), so `tier-system.md` (OPERATIVE), `evidence-methodology.md` and `co1-operational.md` (status pushed past 1000 chars by the D-0157 banner), `armature_v4.md` and `repo-strategy.md` drop out, and references to them are reported "unresolved" although every file exists. Reproduce with the inventory script in notes-B header. |
| V2 | `citation_mining_session` is advisory; CLAUDE.md and `.ignore` call it blocking (A) | CONFIRMED | `check-registry.yaml:404` `level: advisory`; `CLAUDE.md:149` "which is blocking"; `.ignore:71-72` "the BLOCKING citation_mining_session check" |
| V3 | committed `context-map.yaml` is stale on `main` (A) | CONFIRMED | `python3 scripts/generate/context_map.py --stdout \| diff governance/context-map.yaml -` differs in `db_fingerprint`, `newest_workplan` and many table counts |
| V4 | generator names stub `v10_9` as live PI (A, E) | CONFIRMED | `scripts/generate/context_map.py:220-221` plain `sorted(...)[-1:]`; `context-map.yaml:104-105` `project-instructions-v10_9.md`; CLAUDE.md §7 requires `sort -V` |
| V5 | `sessions` shown `hidden_from_ripgrep: false` (A) | CONFIRMED | `context_map.py:274` compares `name == d.strip("/")`; `.ignore` entry is `sessions/**`; `context-map.yaml:79-82` vs `:22` |
| V6 | `pipeline-contract.yaml` `ratified: false` contradicts OD-17 (A) | CONFIRMED-with-correction | `pipeline-contract.yaml:3-7`; `PS:7986-7987` "OD-17: the corrected contract is ratified … ANSWERED BY THE OWNER", but `PS:7983` records it as an [ASSUMPTION] and "the owner has not been shown the contract diff", and the owner's own condition at `PS:6066` was "once I have read the corrected contract". This is an owner question (§j Q3), not an agent fix. |
| V7 | `dbcore` parses `tier-system.md:57` as the only home of `code_currency_status` (C) | CONFIRMED | `scripts/dbcore.py:390-398` regex `` `code_currency_status` enum:([^\n]*) ``; `tier-system.md:57` |
| V8 | `jurisdiction-philosophy.md` §4.1 row is parsed by a blocking gate and every jurisdiction writer (C) | CONFIRMED | `scripts/audit/jurisdiction_db_vocabulary.py:28,66` (regex); `check-registry.yaml` `jurisdiction_db_vocabulary` `level: blocking`; `scripts/dbcore.py:1725-1772` loads `rejected_spellings()` for write-time refusal; `scripts/tests/test_db_amend_writers.py:1525-1630` (J12). Row: `jurisdiction-philosophy.md:99`. These are "the two checks" (gate + writer refusal; a third reader is the test). |
| V9 | `doctrine-deltas.json` `current` is stale; attestations pin the stale sha; check 7 mis-orders the live sha (A, B) | CONFIRMED | `doctrine-deltas.json:4` `0f2f525`; `git hash-object governance/mission-and-epistemics.md \| cut -c1-7` gives `2518e1b`; `git log --format='%h %ad' --date=short -- governance/mission-and-epistemics.md` shows 183a6d6, 498057c, f23947e after the last state; `grep -ho '"doctrine_sha": *"[0-9a-f]*"' attestations/*.json \| sort \| uniq -c`; `adherence_log_audit.py:486-487` "doctrine_sha not in manifest: treat as pre-oldest" |
| V10 | R2 hook "Depth 2-3 via citation-miner" contradicts the skill (A) | CONFIRMED | `research-contract.yaml:79-80`, `:89-94`; `skills/citation-miner_SKILL.md:7`, `:337`, `:347`; the text is live in `.claude/settings.json` (`grep -c "Depth 2-3" .claude/settings.json`) |
| V11 | R10 hook's "scheduled url-verification cron" does not exist (A) | CONFIRMED | `research-contract.yaml:217-218`; `ls .github/workflows` holds only `ci.yml`; `grep -n schedule .github/workflows/*.yml` empty |
| V12 | contract footer names table `best_practice_synthesis` (A) | CONFIRMED | `research-contract.yaml:351`; `Q "select name from sqlite_master where name='best_practice_synthesis'"` empty |
| V13 | `figure-role-stated` "eight rows … UNGRADED" is false (A) | CONFIRMED | `pipeline-contract.yaml:228-230`; `Q "select count(*),sum(figure_role is null) from source_value_extractions"` gives no null rows |
| V14 | `reproducibility-invariant` "7 core invariants" is false (A, E) | CONFIRMED | `pipeline-contract.yaml:358`; `scripts/audit/migration_reproducibility.py:51` "The invariants are DERIVED, not listed" |
| V15 | `stage-map.yaml` "STILL OWED: the 20 views" false; owner-ruled `views:` key absent (A) | CONFIRMED | `stage-map.yaml:34`; `Q "select count(*) from sqlite_master where type='view'"`; top-level keys are version/judged_by/judged_on/judged_against/tables/disputed; ruling `PS:4760-4761` (OW-1, OW-2), ACTION `PS:4779` |
| V16 | retired-vocabulary RV-001 "four lens columns", RV-019 "1,478 rows", deferred "162 rows" false (A) | CONFIRMED | `retired-vocabulary.yaml:174-175`, `:572`, `:834`; `Q "select count(*) from evidence_source_authors"`; `Q "select count(*) from decisions"`; CLAUDE.md §6 (three lenses, migration 138) |
| V17 | dead exemptions in retired-vocabulary (A, E) | CONFIRMED-with-correction | The audit (`retired_vocabulary_audit.py:188-221`) checks only exempt paths with no glob character. Computed with the same rule: exactly one dead path today, `skills/reasoning-doc-citations_SKILL.md` (RV-012…RV-016). The `working/**` and `scripts/migrate/**` entries reader A lists are globs and are not reported. Because `:313-321` returns 1 on any dead exemption, **the advisory `retired_vocabulary` check is already red on `main`.** |
| V18 | the seven PI stubs have one code caller and 14 exact-path exemptions (E) | CONFIRMED | `git grep -n "project-instructions-v10_[0-9]" -- scripts schemas .github .claude skills tests CLAUDE.md ':!scripts/migrations'` empty; only the glob at `context_map.py:221`; RV-003/RV-004 exact paths (`retired-vocabulary.yaml:236-242`, `:283-289`) become DEAD on deletion |
| V19 | DR-2026-07-12 "redirect stub" for PI files was an execution choice, not ratified policy (E) | CONFIRMED | `decisions/DR-2026-07-12-versioning-and-archive-consolidation.md:26` (stub policy is item 4, handoffs only, and was DEFERRED at `:54`); `:44` A1 is an execution note |
| V20 | PI v10_14 has been edited in place (E) | CONFIRMED | `git log --format='%h %ad' --date=short -- governance/project-instructions-v10_14.md` (183a6d6, 410e678, f440b3b; shallow clone, so possibly more) vs `retired-vocabulary.yaml:252-261` "deliberately NOT edited" |
| V21 | owner-browser marker gloss contradicts the 2026-11-14 table; OR-5b lacks `answered` (A) | CONFIRMED | `owner-browser.yaml:110-111`; `tier-system.md:63-72`; one decision without `answered`/`resolved_under_delegation` (Appendix §B one-liner of notes-A) vs `PS:6174` "OR-5b STATUS: ANSWERED BY THE OWNER, PARTLY" |
| V22 | `tier-system.md:81` "Until T-117 lands …" is false (C) | CONFIRMED | `ls scripts/migrations \| grep 168` → `168_marker_table.sql`; live CHECK `marker IN ('●','◐','○','⚠')` (read `sqlite_master` for `specifications`); `schemas/tier_derivation.py:102-116` |
| V23 | `evidence-architecture.md` has no §0 although the ledger homes U1–U4, U6 there (C) | CONFIRMED | `grep -c '^## 0' governance/evidence-architecture.md` → 0; `PS:7866` "Where a home does not yet carry the text … the entries quoted govern"; `PS:7870` "Home: `governance/evidence-architecture.md` §0" |
| V24 | evidence-architecture renders every regulatory-stratum cell ○ against `band()` (◐ for T3/T4) (C) | CONFIRMED | `evidence-architecture.md:21`, `:82`; `schemas/tier_derivation.py:112-113` |
| V25 | `pre-stage-a-decisions.md:42` evidence_type list differs from TIER_MAP (B) | CONFIRMED | `schemas/tier_derivation.py:55-66` keys `standard_eb`, `national_fw`, `grey`; the doc spells `standard_evidence_based`, `national_framework`, omits `grey` |
| V26 | `schemas/temporal.py` keys `sr_meta` at tier 3 (C) | CONFIRMED | `schemas/temporal.py:410` `(3, "sr_meta")`; TIER_MAP gives `sr_meta` → 2 |
| V27 | co1-operational says a single axis is `provisional`; evidence-methodology says `stated` (C) | CONFIRMED | `co1-operational.md:247`; `evidence-methodology.md:134` "Co-1 alone is sufficient for `stated`" |
| V28 | freshness windows disagree (C) | CONFIRMED | `legal-regulatory.md:57` vs `time-model.md:116-120` |
| V29 | the D-0157 banner is byte-identical in two files (C) | CONFIRMED | `cmp <(sed -n 3,17p governance/evidence-methodology.md) <(sed -n 3,17p governance/co1-operational.md)` identical; counts at `:6` false against `Q "select verification_status,count(*) from evidence_sources group by 1"` |
| V30 | D-0140 ratified 2026-10-29; ACTION (12) waits on the owner's word; DB row still PROPOSED (E) | CONFIRMED | `PS:4735`, `PS:4763`, `PS:4779` "(12) … only on the owner's word"; `Q "select decision_id,status from decisions where decision_id='D-0140'"` |
| V31 | `functional-taxonomy.md` §9.1 owner directive is sole home (D) | CONFIRMED (in governance) | `git grep -n -i "infinite surface"` hits only `functional-taxonomy.md:414,422` and the atoms/ATOMS.tsv copies |
| V32 | §3.3 ICD-11 negative commitment and §5.6 non-DOI intake are sole-home (D) | REFUTED (partly) | negative commitment also at `decisions/DR-2026-07-21-two-layer-functional-taxonomy.md:54`; the non-DOI intake procedure is operative in `skills/citation-miner_SKILL.md:191-204` |
| V33 | `pipeline-contract.yaml` is "un-editable above its tail" because atoms cite it by line (A) | REFUTED (overstated) | `workplan/pipeline-state-graph/build_graph.py:96-99` "Quote first, line second … a hit away from it appends `MOVED` … and does not fail"; only rewording or deleting a quoted passage fails, and the only registered runner is `test_state_graph_instrument` (advisory, `check-registry.yaml:1105-1113`). The real coupling is wider and softer: atoms quote governance files across the folder (`python3 -c "import json,glob;print(sum(1 for f in glob.glob('workplan/pipeline-state-graph/atoms/*.jsonl') for l in open(f) if l.strip() and json.loads(l).get('source','').startswith('governance/')))"`). |
| V34 | editing R4's `anchor:` requires regenerating the SessionStart hook (D) | REFUTED | `scripts/generate/research_contract_hook.py:55-77`: the payload is built from `hook`, `also_hook`, phase headings and `footer` only; `anchor:` and `resolution:` edits do not change `.claude/settings.json` |
| V35 | registry kinds `docs`/`code` are undefined (A) | CONFIRMED, low consequence | `python3 -c "import yaml,collections;r=yaml.safe_load(open('governance/check-registry.yaml'));k=set(r['kinds']);print(collections.Counter(x for c in r['checks'] for x in c['kinds'] if x not in k))"`; every such check also declares `governance` or `schema`, so selection is unaffected; `run_checks.py:543` refuses `--kinds docs` with exit 2 |
| V36 | `adherence_log_audit.py` `DOCTRINE_PATH` is unread (B) | CONFIRMED | `grep -n "DOCTRINE_PATH\b" scripts/audit/adherence_log_audit.py` → definition only (`:77`) |
| V37 | `audit_adversarial_use` blocking gate; its version-review reader globs a directory that does not exist (B, C) | CONFIRMED | `scripts/audit_adversarial_use.py:48,87`; `ls data/temporal` fails; registered with `--catalog-only` |
| V38 | `matrix_consistency.py` holds a transcribed copy of the §3 matrix (C) | CONFIRMED | `scripts/audit/matrix_consistency.py:17-19` "transcribed. If doctrine changes, change BOTH" |
| V39 | the `adherence-log` criterion's string is checked by nothing (A, E) | CONFIRMED | `pipeline-contract.yaml:341-345`; `grep -n ADHERENCE-LOG scripts/audit/adherence_log_audit.py` empty |
| V40 | `scripts/migrate_db.py:4` docstring cites the concurrent-write proposal (E) | CONFIRMED | `git grep -n concurrent-write-architecture -- scripts` |

Also confirmed in passing: `held-tensions.md:20,22,380,382,387` mislabel three files' statuses (grep "PROPOSED\|CANONICAL");
`population-taxonomy.md:2` SUPERSEDED vs `:171` CANONICAL; `doctrine-recheck.md:21,317` still state the abolished
25-session trigger against `PS:8961`; GAP-276 and GAP-279 are OPEN (`Q "select gap_id,status from gaps where gap_id in ('GAP-276','GAP-279')"`);
`weighting_profile` holds no carer row (`Q "select audience,use_pattern from weighting_profile"` — note the column is
`audience`, not `role` as notes-B writes).

**An additional coupling no reader named.** `scripts/audit/schema_reference_audit.py:27,30` (BLOCKING) scans
`governance/` including `.md` files for SQL identifiers. A doctrine rewrite that writes, for example, a `FROM` clause
naming a dropped table fails a blocking gate; moving a file out of `governance/` into `_archived/` or `decisions/`
removes it from that scan.

---

## b. Inventory (all 53 files)

Legend. *Readers that break on move* = code, checks, skills, `.claude` or CLAUDE.md that name the path (derived by
`git grep -l -F <name> -- scripts schemas .github .claude skills tests CLAUDE.md ':!scripts/migrations'`, plus the
glob readers `doctrine_recheck.py:62` over `governance/*.md`, `context_map.py:221` over `project-instructions-v*.md`,
and `retired-vocabulary.yaml` exact `exempt_paths`). Prose callers in `decisions/`, `references/`, `architecture/`,
`workplan/` are not listed; they are frozen or are swept per §i. *Decider*: "agent" = CLAUDE.md §8 code/evidence
removal; "owner" = content or doctrine.

| File | Subject | Type | Stated status | Actual status | Readers that break on move | Disposition | Decider |
|---|---|---|---|---|---|---|---|
| check-registry.yaml | check inventory, kinds, deps | config (code) | none | live; stale notes | run_checks.py, ci.yml, preflight.sh, ensure-deps.sh, ~12 audits, context_map.py | keep in place; trim notes | agent |
| context-map.yaml | generated repo map | generated | "GENERATED" | stale on main (V3); 3 wrong pointers (V4, V5) | context_map.py `--check`; `context_map_fresh` | delete committed file; generate on demand | agent |
| owner-browser.yaml | owner phone-page glossary + prompts | data (code) | ratified null | live; marker gloss wrong (V21) | owner_browser_build.py:44-50; test_db_amend_writers.py | move to `scripts/generate/`; trim answered prompts | agent (glossary wording: owner) |
| pipeline-contract.yaml | stage ids, criteria, re-entry | config + doctrine | ACCEPTED, ratified false | live; false counts (V13, V14); stale anchors | 15+ scripts/tests, claude_md_spine (blocking), skills/run-pipeline | keep; fix counts and anchors | agent (counts); owner (OD-17, judgment anchor) |
| stage-map.yaml | table → stage | judged data | judged_on | live; "20 views" false; OW-1 unexecuted (V15) | owner_browser_build.py, test_scan_contract.py, build_graph.py, walkability.py | keep; fix; execute OW-1 | agent (owner already ruled) |
| research-contract.yaml | R1–R17 SessionStart rules | doctrine (code-read) | OPERATIVE | live; R2/R10/footer false (V10–V12) | research_contract_hook.py (blocking sync), research_batch_dod.py, skill_vocabulary_audit.py, 2 skills | keep; correct hook text and `--write` | agent (R10, footer); owner (R2 depth, R5) |
| research-contract-baseline.json | debt ratchet | data (code) | captured_at 2026-10-02 | live | research_batch_dod.py (blocking ratchet vs origin/main), observation_verbatim_audit.py, `.claude/commands/batch-done.md` | keep in place | agent |
| retired-vocabulary.yaml | retired-token register | config (code) + doctrine header | OPERATIVE | live; red on main (V17); false notes (V16) | retired_vocabulary_audit.py; `.ignore` prose | keep; prune exemptions | agent (RV-010/011 wording applies rule 0) |
| schema-reference-exemptions.yaml | exemptions for blocking audit | config (code) | none | live, every entry has a subject [reader A] | schema_reference_audit.py:31 | keep (optional move beside reader) | agent |
| mining-screens.yaml | title-regex screens | research-tool data | none | live | mining_screen.py:32 | move to `scripts/research/` | agent |
| doctrine-deltas.json | doctrine version manifest for check 7 | data (code) | "current" | false (V9) | adherence_log_audit.py:78; attestation.schema.json:62 (text) | derive SHAs from git or delete with check 7 | owner (Q11) |
| mission-and-epistemics.md | mission, commitments, Test | doctrine | CANONICAL | live; overtaken by U1–U8 (GAP-276) | context_map.py:217, run_checks.py selftest C4 (path string only), doctrine_recheck inventory, CLAUDE.md §9 | keep; amend via T-120 | owner |
| mission-PROVISIONAL.md | superseded mission draft | superseded doctrine | PROVISIONAL | superseded, no banner | none in code | archive | owner nod (Q13) |
| grounds.md | public "how this project thinks" | render source / doctrine | RATIFIED | live; markers, "eight" questions, PMP lines false [reader B] | none | keep; amend | owner |
| held-tensions.md | nine tensions register | doctrine | RATIFIED | live; statuses of other files wrong; axes/situations/PMP instruments dead | none | keep; trim; drop status table | owner |
| audience-priority.md | four audiences | doctrine | CANONICAL | live; "24/46/49" false | doctrine_recheck inventory | keep; trim; absorb role layer | owner |
| pre-stage-a-decisions.md | T-03, T-04, D-03 decisions | decision record | CANONICAL | partly overtaken (V25) | doctrine_recheck inventory | move to `decisions/` (attestation needed) or archive | owner nod (Q13) |
| adversarial-use-framework.md | misuse vectors V-01–V-09 | protocol + catalogue copy | CANONICAL | live; V-09 premise false; §4–§6 unbuilt | schemas/adversarial_use.py, audit_adversarial_use.py (docstrings) | keep as scope + pointer to `data/adversarial_use/catalog.yaml` | owner (V-09, DG-NON) |
| doctrine-recheck.md | recheck cadence and passes | protocol | CANONICAL | mostly dead; only pass 2.3 runs (V1) | doctrine_recheck.py, schemas/doctrine_recheck.py, schemas/enums.py (docstrings); contract criterion `doctrine-recheck` | trim to the one pass, or delete with the criterion | owner (OD-107) |
| decision-protocol.md | categories, delegation, §2.4 DG-NON list | protocol / doctrine | CANONICAL | live (§2.4 load-bearing for ledger) | db.py refusal messages (4), schemas/doctrine_recheck.py:29, CLAUDE.md §9 | keep; keep §2.4 numbering; add delegated-resolution pointer | owner (§2.4) |
| tier-system.md | ladder, markers, currency enum | doctrine | OPERATIVE | live; L81 false (V22); §1 column pre-U1 | **dbcore.py:390-398 parses L57**; ~12 code files cite sections; 4 skills | keep in place; keep L57 shape | owner (§1); agent (L81 delete) |
| evidence-architecture.md | evidence-architecture entry point | doctrine + index + build log | CANONICAL | live; §0 missing (V23); ○ contradiction (V24) | matrix_consistency.py, assess_cell.py, db.py, CLAUDE.md §9 | keep; add §0 via T-120; trim | owner |
| evidence-methodology.md | state machine, convergence | doctrine + phase record | CANONICAL (past 1000 chars) | §2–§3 live; rest history | schemas/* docstrings; validate_evidence_state.py (blocking, docstring); retired-vocab RV-012–016 exact paths | keep §2–§3; archive rest | owner |
| co1-operational.md | Co-1 definition, honesty constraint | doctrine + phase record | CANONICAL (past 1000 chars) | core live; §1 pre-D-0178; L247 wrong (V27) | skills/voice-style_SKILL.md; schemas/enums.py docstring; RV-012–016 exact paths | keep core; trim | owner |
| legal-regulatory.md | licence, disclaimer, counsel queue | doctrine | CANONICAL | live; "24 jurisdictions" ×6, windows wrong (V28) | doctrine_recheck inventory | keep; trim | owner |
| jurisdiction-philosophy.md | jurisdiction scope, UK/GB | doctrine + validator spec | CANONICAL | §1.1, §3.3, §4.1 row live; rest dead | **jurisdiction_db_vocabulary.py (blocking) + dbcore writers parse :99**; validate_jurisdiction.py, db.py:9568 | keep §1, §3.3, §4.1 row byte-shape; delete rest | owner (§2 wording); agent (dead spec §4.2, §5) |
| time-model.md | five temporal axes | unbuilt spec | CANONICAL | no data, validator or converter | schemas/temporal.py, schemas/enums.py (docstrings) | archive after windows decision | owner (Q9) |
| conceptual-model.md | A3 entity model | historical record | SIGNED OFF | not the data model | CLAUDE.md §9; pipeline-contract.yaml:287 anchor (prose); research-contract.yaml:120 anchor (prose) | archive after repointing | agent (CLAUDE.md §9 edit is a sentence fix) |
| functional-taxonomy.md | two-layer axes model | superseded doctrine with live remnants | RATIFIED | axes dropped (migration 109) | CLAUDE.md §9; research-contract.yaml:120 anchor; RV-010/011 exact paths | lift §9.1, §0.5, §3.3 then archive | owner (R35 reserves it) |
| population-taxonomy.md | A7 code set | superseded doctrine | SUPERSEDED / CANONICAL | rewrite owed since DR-2026-07-23 | none in code | rewrite short or delete | owner (Q4) |
| armature_v3_review.md | Sonnet tri-lens critique | review | critique | frozen | none | archive | agent |
| armature_v4.md | person-profile armature draft | pre-decision draft | PRE-DECISION | §4.5 role layer cited as doctrinal basis | doctrine_recheck (via evidence-architecture.md:5 basis) | lift §4.5, then archive | owner (Q5) |
| armature_v4_resolutions.md | agent resolutions Q1–Q37 | agent proposals | "Authoritative" | non-binding (`PS:5769`) | none | archive | agent |
| armature_v4_integration.md | Stage A/B/C plan | planning record | none | dead | none | archive (or delete) | agent |
| pre-decision-multimodal-access-armature.md | armature v1 | superseded draft | PRE-DECISION | superseded twice | none | archive (or delete) | agent |
| pipeline-operations.md | five operations; prose-vs-state rule | definitional | PROPOSED | partly false (rows 4, 5; "0 rows") | none (migration 119 comment only) | fold §1–§2, §5 into contract/evidence-architecture; archive | owner (Q15 naming rule) |
| repo-strategy.md | one repo, `main` | decision | Decision committed | live substance; text stale | RV none; none in code | rewrite under ACTION (12) | owner (Q6) |
| repo-strategy-revision-co.md | change order D-0140 | change order | PROPOSED | ratified 2026-10-29 | RV-008 exact path | archive after ACTION (12) | owner (Q6) |
| migration-survival.md | pre-pivot artefact classification | register | CANONICAL | dormant | doctrine_recheck inventory; RV-012–016 exact paths [reader E] | archive | owner nod (Q13) |
| migration-based-writes-adopted-2026-05-11.md | Option B migrations | decision record | Adopted | substance live in CLAUDE.md §4; text contradicts it | none | archive | agent |
| concurrent-write-architecture-proposal-2026-05-11.md | options A/B/C | proposal | awaiting owner | decided same day | migrate_db.py:4 docstring | archive; repoint docstring | agent |
| citation-mining-protocol-memo-2026-05-11.md | P1.6/P1.7 memo | memo | pending | overtaken | none | delete | agent |
| workplan-adoption.md | workplan v3 adoption; sit-with waiver | decision record | DECIDED | dead plan | none | archive | agent |
| pi-revision-co.md | PI change order | change order | PROPOSAL | superseded by PI v10.8 | none | archive | agent |
| project-instructions-v10_14.md | claude.ai PI | instructions copy | live per CLAUDE.md §7 | edited in place (V20); contradicts doctrine | context_map.py glob; CLAUDE.md §7 bullet | archive or replace with v10_15 | owner (Q2) |
| project-instructions-v10_7 … v10_13.md (7 files) | redirect stubs | stubs | ARCHIVED (moved) | cause V4 | context_map.py glob; RV-003/004 exact paths | delete | agent |
| userPreferences-v6.2-deltas.md | `<adherence_logging>` | instructions copy | reference copy | superseded by v6.3 (not in repo) | pipeline-contract.yaml:344 `references:` (prose) | merge or delete | owner (Q7) |

---

## c. Conflict register

Severity: **H** = changes a machine result or is injected into every session or misstates a ruled answer to the owner;
**M** = doctrine text that contradicts a ruling but is not machine-read; **L** = wording or pointer.
"Wins" applies rule 0 (a live owner ruling supersedes the paper it touches).

| # | Sev | Quote A (file:line) | Quote B (file:line) | Governing source (wins) | Fix |
|---|---|---|---|---|---|
| C1 | H | `research-contract.yaml:79-80` "Depth 2-3 via citation-miner" (injected at SessionStart) | `skills/citation-miner_SKILL.md:7` "Depth-1 only", `:337` "hard constraint" | the skill as operative procedure; the ledger RULE cited in R2's anchor names direction (backward and forward), not depth [UNVERIFIED that no ruling sets depth 2-3] | edit R2 `hook` to "Depth-1 per pass (citation-miner §6)"; delete the (b) resolution; `research_contract_hook.py --write` in the same commit. Owner confirms (Q14). |
| C2 | H | `research-contract.yaml:217-218` "the scheduled url-verification cron … pushes a DB blob to main" | `.github/workflows/` holds only `ci.yml`, no `schedule:` | the repository | delete the clause; `--write` |
| C3 | H | `research-contract.yaml:351` "Never author best_practice_synthesis below the Opus floor" | no such table (V12); CLAUDE.md §6 "authors judged synthesis text" | CLAUDE.md §6 (DR-2026-06-10; owner 2026-07-25) | reword to "judged synthesis text"; `--write` |
| C4 | H | `doctrine-deltas.json:4` `"current": "0f2f525"` | `git hash-object governance/mission-and-epistemics.md` | git | derive states from `git log -- governance/mission-and-epistemics.md`, keep only judged `material` scopes, or delete with check 7 (Q11) |
| C5 | H | `context-map.yaml:104-105` live PI `v10_9` | CLAUDE.md §7 `sort -V`; v10_14 | CLAUDE.md §7 | delete stubs and committed map (§i PR-1) |
| C6 | H | `owner-browser.yaml:110-111` "● confirmed. ◐ policy or standards only. ○ grey, thin, or unverified …" (shown to the owner) | `tier-system.md:63-72`; CLAUDE.md §6 (owner 2026-11-14) | 2026-11-14 marker table | rewrite gloss to tier-system §5; same for OR-22b context `:807` [reader A] |
| C7 | H | `doctrine_recheck` registered `level: blocking` (`check-registry.yaml:651`) | it cannot exit non-zero under `--cross-ref` (V1) | CLAUDE.md §5(a) | re-level advisory or delete the check and contract criterion `doctrine-recheck` (agent; §8). Do not conflate with OD-107 (owner). |
| C8 | H | `pipeline-contract.yaml:3` `ratified: false`, `:7` "Ratifying … is owner decision OD-17" | `PS:7986` "OD-17: the corrected contract is ratified" with `PS:7983` [ASSUMPTION … not been shown the contract diff]; `pipeline-contract.yaml:396-397` "OD-17 ratified the contract" | the owner's own condition, `PS:6066` "once I have read the corrected contract" | owner question Q3; until answered, replace the header comment with a pointer to `PS:7983-7987` and leave `ratified: false` |
| C9 | M | `evidence-architecture.md:21`, `:82` T4–6-only cells render ○ | `tier-system.md:68`; `schemas/tier_derivation.py:112-113` (T3/T4 → ◐) | owner 2026-11-14 (U7, OD-57) | T-120 (owner PR) |
| C10 | M | `jurisdiction-philosophy.md:42` "A code value does NOT establish best practice" [reader C] | `PS:7870` U6 "if the only values are from code then code determines the ideal/best" [quoted via reader C; U-entry at `PS:7864ff` confirmed] | U6 | delete §2.1–2.2 (copies of tier-system) or owner rewords |
| C11 | M | `mission-and-epistemics.md:136` "● (confirmed), ◐ (policy/standards only) or ○ (grey …)" | `tier-system.md:63-72` | 2026-11-14 | T-120 item 2a |
| C12 | M | `co1-operational.md:247` "Either alone … (provisional state per T-04)" | `evidence-methodology.md:134` "Co-1 alone is sufficient for `stated`" | evidence-methodology §2.2 (and OR-6c "Co-1 and T1 are same value", `PS:6176` [reader C]) | point L247 to §2.2 |
| C13 | M | `legal-regulatory.md:57` windows T1–3 10 y, Co-1 7 y, T4–5 5 y, T6 2 y | `time-model.md:116-120` T1 7 y, Co-1 5 y; `schemas/temporal.py:405-413` | none read by code beyond `schemas/temporal.py` (which has no reader, [reader C]) | owner Q9; delete L57 figures, point to the single home |
| C14 | M | `time-model.md:120` and `schemas/temporal.py:410` SR/meta at tier 3 | `schemas/tier_derivation.py` `("sr_meta", …): 2`; tier-system §2 | owner 2026-05-25 "t2>t3 this is enshrined" (`PS:17` [reader B]) | archive time-model; tooling PR deletes unread classes in `temporal.py` after a caller sweep |
| C15 | M | `pre-stage-a-decisions.md:42` evidence_type list | `schemas/tier_derivation.py:55-66` | TIER_MAP (rule 8) | replace list with pointer, or move file to `decisions/` frozen |
| C16 | M | `retired-vocabulary.yaml:613-616`, `:634-635` replacement "the specific functional axis" | owner 2026-08-24 "I don't want axis to be used" (`PS:810` [reader D]); CLAUDE.md §6 | owner ruling | replace with "the specific ICF code or access need, by code and name, or the self-identified profile" |
| C17 | M | `retired-vocabulary.yaml:174-175` "four lens columns" | CLAUDE.md §6; migration 138 | owner 2026-11-16 | "three lens columns" |
| C18 | M | `held-tensions.md:121-122`, `:333-345` axes as a content layer; `:156-157` `situations`; `:388` PMP "OPERATIVE" [reader B] | migrations 107, 109 (`Q "select name from sqlite_master where name in ('situations','axes','spec_value_probes')"` empty) | owner rulings R-AXIS, R-ITEM | owner rewrite |
| C19 | M | `held-tensions.md:20,380` population-taxonomy "CANONICAL"; `:22,387` posture DR "PROPOSED"; `:382` functional-taxonomy "PROPOSED" | `population-taxonomy.md:2` SUPERSEDED; DR posture RATIFIED [reader B]; `functional-taxonomy.md:3` RATIFIED | the files themselves | delete the status table (rule 8: a curated list of other files' statuses) |
| C20 | M | audiences: `audience-priority.md` four audiences; `held-tensions.md` T5 and `grounds.md:154` five incl. carer; `grounds.md:124` five chairs incl. advocate | owner 2026-10-30 "the four audiences" (`PS:4841` [reader B]); `weighting_profile` no carer row | owner 2026-10-30 | owner Q5 |
| C21 | M | `adversarial-use-framework.md:99-103` V-09 "proxies IntD … through DEM … and NDV" | `PS:574`, `PS:578` "ID … first-class", "Do NOT apply the retired IntD-proxy" [reader B]; `Q "select description from base_taxonomy_identity where identity_code='ID'"` | DR-2026-07-23 | owner Q10 (retiring a vector is DG-NON, `decision-protocol.md:83`) |
| C22 | M | `doctrine-recheck.md:21` "Two remain"; `:317` 25-session counter | `PS:8961` "'every 25 sessions' was abolished" | owner approval 2026-11-26 (B5) | delete §1.1; leave §1.2 per OD-107 (open) |
| C23 | M | `population-taxonomy.md:47`, `armature_v4.md:220` IntD proxied | DR-2026-07-23 | DR-2026-07-23 | archive / rewrite |
| C24 | M | `functional-taxonomy.md:225-234` four mapping-confidence levels | live CHECK three levels (`Q "select sql from sqlite_master where name='identity_icf_map'"`) | the CHECK (rule 8) | archive; owner Q4 for "minimal" |
| C25 | M | `legal-regulatory.md` "24 jurisdictions" (`grep -c "24 jurisdictions\|24 covered\|24/46/49" governance/legal-regulatory.md`) incl. disclaimer text | OD-04 (`PS:5947`), `jurisdiction-philosophy.md` §1.1 | OD-04 | owner approves disclaimer wording (Q12) |
| C26 | M | `pipeline-operations.md:12` "No column … may use 'mining' unqualified" (PROPOSED) | live columns `gaps.mining_addressability`, `search_executions.mining_direction`, `.mined_ref_id` [reader E] | unratified rule loses to schema | owner Q15 |
| C27 | M | `migration-based-writes-adopted-2026-05-11.md:33-38` db.py "DEPRECATED"; hand-SQL example `:44-47` | CLAUDE.md §4 write path (db.py on a scratch copy; "Do not hand-write SQL") | CLAUDE.md §4 | archive |
| C28 | M | `repo-strategy.md:36,50`, `repo-strategy-revision-co.md:65` direct push, branch protection disabled | CLAUDE.md rules 9, 10 (PR workflow) | CLAUDE.md | ACTION (12) rewrite (Q6) |
| C29 | M | PI v10_14 rule #2 "only Opus" [reader E, `:104`] | CLAUDE.md §6 "Opus-class-or-above (… Fable included)" | owner 2026-07-25 | Q2 |
| C30 | M | `retired-vocabulary.yaml:252-261` PI "deliberately NOT edited" | git log (V20) | — | Q2 decides whether the convention survives |
| C31 | L | CLAUDE.md:149 and `.ignore:71-72` call `citation_mining_session` blocking | `check-registry.yaml:404` advisory | the registry | fix both sentences (CLAUDE.md: "fix the sentence", account in commit) |
| C32 | L | CLAUDE.md §7 hidden list omits `references/audits/` | `.ignore` includes it | `.ignore` (rule: CLAUDE.md is what to correct) | add it to CLAUDE.md §7 |
| C33 | L | CLAUDE.md:543 "Entity model, ICF frame → conceptual-model.md, functional-taxonomy.md" | live ICF frame is schema (`Q "select name from sqlite_master where name like '%icf%'"`); spine is `pipeline-contract.yaml` `stages:` | schema + contract | repoint the row (§h) |
| C34 | L | `stage-map.yaml:34` "the 20 views" | V15 | live schema | replace with the count query |
| C35 | L | `pipeline-contract.yaml:287-288` anchor "conceptual-model.md:91 ('BPC synthesis produces specifications')" | owner spine 2026-08-27 (`pipeline-contract.yaml:11-17`); `bpc_source_slug` absent | spine | anchor to the spine quotation, not a line number |
| C36 | L | `jurisdiction_db_vocabulary.py:5-6` "says on line 116" | rule is at `jurisdiction-philosophy.md:86,99` | file | quote-anchor the docstring |
| C37 | L | `scripts/assess/assess_cell.py:642` "evidence-architecture.md section 6.2" [reader C] | boundary criterion is §5.5 | file | fix comment (tooling PR) |
| C38 | L | `check-registry.yaml` kinds `docs`, `code` (V35); `render` kind paths `site/**`, `specs/**`, `index.html` absent | `kinds:` keys; owner 2026-08-27 render "no committed file is one" | registry/ruling | drop tokens; delete or repoint `render` kind |
| C39 | L | evidence-architecture, evidence-methodology `[NEW — DR-gated]` tags [reader C] | `decisions/RATIFICATION-RECORD-2026-07-13.md:11` "in full" | ratification | drop tags |

---

## d. Superseded and outdated register

| Passage | Superseded by (file:line) | Action |
|---|---|---|
| mission-and-epistemics commitment 2 (`:42`, `:46`), Test 3 (`:177`), marker line (`:136`), `:149` "specifies the evidence-based value" [reader B] | Unification U1, U2, U5, U6, U7 `PS:7864-7880`; GAP-276 OPEN | T-120 (owner PR) |
| tier-system §1 "What it can anchor" column (eligibility framing) | U1 [ASSUMPTION reading, `PS:7870`], U6; tier-system's own §8 | owner (Q1, folded into T-120) |
| tier-system `:81` "Until T-117 lands" | migration 168 (V22) | delete (agent) |
| tier-system §6–§7 cite `skills/guidebook-auditor_SKILL.md` and `data_20260525070000_…sql`, both absent [reader C] | — | delete (agent) |
| evidence-architecture `:21`, `:82`, `:121`, `:177`; evidence-methodology `:96`, `:144`, `:289` (○ for regulatory stratum) | U7, OD-57, OD-111 (`PS:~9030` [reader C]) | T-120 |
| evidence-architecture `:112` `[BUILD STATE 2026-08-15]` clause conditioned on zero extractions | its own condition (`Q "select count(*) from source_value_extractions"` non-zero) | delete (agent: the clause voids itself) |
| evidence-architecture `:165` `v_code_floor` | never existed (`git grep -l -E "VIEW (IF NOT EXISTS )?v_code_floor" -- scripts/migrations` empty) | delete pointer |
| evidence-methodology §2.5 `not_applicable` (`:174-181`) | owner 2026-10-29 (`PS:4641-4642` SUPERSEDES pair) | keep quote findable (supersession_backpointer_audit reads it) until the schema question (Q8) |
| jurisdiction-philosophy §2.1 `:42-44` | U2, U6 | delete §2.1–2.2 (copies) |
| jurisdiction-philosophy §2.3 BPC coverage spec, `:61` ≥9 languages | OD-13 (`PS:5990` [reader C]); BPC frozen | delete; `PS:7610` pair anchors on `:61`, so delete only with an appended ledger note or keep the line |
| jurisdiction-philosophy §4.2, §5 converter | absent script and directory | delete (agent) |
| doctrine-recheck §1.1, `:26`, `:317` | `PS:8961` (B5 approved) | delete |
| doctrine-recheck §1.2 stage-transition trigger | dropped by 183a6d6, OD-107 REFERRED BACK (`PS:8960-8970`) | owner Q8 |
| decision-protocol `:47` "the project owner decides" (no delegated-resolution clause) | grant 2026-11-25 `PS:8488-8496`; D-0188 `PS:2862-2871` [reader B] | add pointer to ledger convention (owner) |
| decision-protocol `:78` omits Co-2 | owner 2026-11-26 "Co-2 is co-primary with tier 2" (`PS:8654` [reader B]) | owner C1 sweep |
| held-tensions axes, situations, PMP, item codes (C18) | migrations 107, 109 | owner |
| population-taxonomy §1–§2 | DR-2026-07-23 (`decisions/DR-2026-07-23-population-schema-replace.md:1-10`, rewrite owed `:84`) | owner rewrite |
| functional-taxonomy Layer 1, §4, §6, §8, §9.2–9.8 | migration 109; R35 (`workplan/pipeline-state-graph/RULINGS.md:248`) | archive after lift |
| armature family two-marker text, Tier 1/Tier 2 modes | R-MARK; Item V (`evidence-architecture.md:190-199`); OD-108 `PS:8972-8987` | archive |
| conceptual-model entity model | spine 2026-08-27 (D-0167) | archive |
| migration-survival classifications | 2026-08-12 clearance; DR-2026-08-19 | archive |
| repo-strategy-revision-co status PROPOSED | `PS:4735`, `PS:4763` | archive after ACTION (12) |
| pi-revision-co | `workplan/_superseded/pi-revision-co-paste-ready.md:3` [reader E] | archive |
| PI v10_14 rules #2, #6, #8, #9, #10, `audit.yml` lines [reader E] | CLAUDE.md §6, §7, §9; migration 107 | owner Q2 |
| research-contract R12 resolution "db.py:2383", `jurisdictional_values` "0 rows" [reader A] | table dropped | move narrative to DR; one-line pointer |
| owner-browser `words` "T-1 to T-8, D-1 to D-8" [reader A] | 2026-11-12 plan numbering | trim |
| check-registry notes: `:234` "CLAUDE.md guardrail 1", `:587` `data/sources/`, `:797` `audit.yml`/"Day-7 gate", `:1063` `research-contract.yml`, `:1090` items feed graph [reader A; `:797` confirmed] | CLAUDE.md, schema | fix notes (agent) |

---

## e. Duplication map (rule 5: one home, the rest point)

| Topic | Single home | Copies to turn into pointers or delete |
|---|---|---|
| Stage ids / spine | `pipeline-contract.yaml` `stages:` | CLAUDE.md SPINE (checked rendering — keep); `conceptual-model.md` entity spine (archive) |
| Tier ladder | `tier-system.md` §1 | mission `:88-97`; evidence-methodology §1.1–1.2; evidence-architecture §2; co1-operational §1.3, §3.5; jurisdiction-philosophy §2.1–2.2; `PS:17` (append-only, leave); CLAUDE.md §6 one-liner (keep) |
| (evidence_type, scope) → tier | `schemas/tier_derivation.py` TIER_MAP | tier-system §1 "Typical evidence_type" column; pre-stage-a `:42`; `scripts/workflows/anchor-correctness-sweep.js:65` DOCTRINE string [UNVERIFIED which version it holds] |
| Markers | `tier-system.md` §5 + `band()` + `specifications.marker` CHECK | mission `:136`; grounds `:57-66`; held-tensions `:57`; owner-browser `:111`; evidence-architecture ○ sentences; armature family |
| Best / most common / minimum | to be `evidence-architecture.md` §0 (T-120); until then the ledger U-entries `PS:7864ff` | tier-system §3/§8 framing; jurisdiction-philosophy §2.1; evidence-methodology §1.6 |
| State machine | `specifications.state` CHECK + evidence-methodology §2 | mission `:113-118`; pre-stage-a `:79-84` (differs); co1-operational `:247` (wrong) |
| Mode × stratum matrix | `schemas/directness.py` | evidence-architecture §3 parentheses; `matrix_consistency.py` EXPECTED (transcribed copy, V38) — have the check print the table from code, delete one copy |
| Code-currency vocabulary | `tier-system.md:57` (parsed) | jurisdiction-philosophy §3.1–3.2 + `references/standards-registry.md`; time-model §2 `SupersedenceLink` — owner Q9 |
| Jurisdiction scope | `jurisdiction-philosophy.md` §1.1 (OD-04) | legal-regulatory "24" ×6; co1-operational `:300`; audience-priority `:86` |
| Co-1 voice patterns | `skills/voice-style_SKILL.md` §8.1 | co1-operational §3.1, §3.5, §5.1; evidence-methodology §3.4 |
| D-0157 banner | the DR | evidence-methodology `:3-17`, co1-operational `:3-17` (identical, V29) — **retired-vocabulary exempts both files for it (RV-012–016)**, so remove banner and exemptions together |
| CRPD 4.3 partial-honouring text | mission §Operational reality | pre-stage-a D-03; mission-PROVISIONAL §3; grounds `:29-37` (plain-language rendering, legitimately separate) |
| Standing questions (T1–T9) | held-tensions §2 (recommended) | grounds `:109-146` (wording diverged) — owner names the seed home |
| Adversarial vectors | `data/adversarial_use/catalog.yaml` (validated) | adversarial-use-framework §2 (diverged on L20, Tier names) |
| Model-routing notation | `schemas/doctrine_recheck.py:30-33` regex | decision-protocol §4 (differs: `legacy`, `200`) |
| Doctrine version | git | `doctrine-deltas.json` states (V9); `context-map.yaml:100` |
| Check inventory | `check-registry.yaml` | `context-map.yaml` `checks:` (generated, unread); PI v10_14 hook counts |
| Role layer (five roles, carer) | none ruled | armature_v4 §4.5; resolutions Q25/Q26; pre-decision; held-tensions T5 — owner Q5 |
| Mapping-confidence vocabulary | `identity_icf_map.mapping_confidence` CHECK | functional-taxonomy §3.2; armature_v4 §4.2; resolutions Q12 |
| Population codes | `base_taxonomy_identity` + `life_stage_modifiers` | population-taxonomy §1; functional-taxonomy §1/§4; armature_v4 §5.3; resolutions Q10 |
| Re-entry skim carrier | — | `pipeline-contract.yaml:177-183` and `:267-273` are text-identical edges to two stages [judgment: two edges may be legitimate; verify `scripts/audit/graph/extract_contract.py` before merging] |

---

## f. Hand-typed volatile facts that are false now (rule 7/7a)

| Where | Text | Replace with the command |
|---|---|---|
| `pipeline-contract.yaml:229-230` | "the eight rows that predate the migration" | `Q "select count(*) from source_value_extractions where figure_role is null"` |
| `pipeline-contract.yaml:358` | "the 7 core invariants" | delete the number; "every table (derived, `migration_reproducibility.py`)" |
| `stage-map.yaml:34` | "the 20 views" | `Q "select count(*) from sqlite_master where type='view'"` |
| `stage-map.yaml:37` | "Five such views currently have no reader" [UNVERIFIED after migration 164] | the reader-sweep command, or delete |
| `retired-vocabulary.yaml:572` | "(1,478 rows)" | `Q "select count(*) from evidence_source_authors"` |
| `retired-vocabulary.yaml:177-178` | "all 67 tables and all 18 views" | `Q "select type,count(*) from sqlite_master where type in ('table','view') group by 1"` |
| `retired-vocabulary.yaml:834` | "all 162 rows" | `Q "select count(*) from decisions"` |
| `doctrine-deltas.json:4` | `"current": "0f2f525"` | `git hash-object governance/mission-and-epistemics.md \| cut -c1-7` (or drop the field: no code reads it, `adherence_log_audit.py:429-431`) |
| `context-map.yaml` (whole file) | committed counts and pointers | `python3 scripts/generate/context_map.py --stdout` |
| `evidence-methodology.md:6`, `co1-operational.md:6` | "`VERIFIED` (752) and `UNVERIFIED` (111)" | `Q "select verification_status,count(*) from evidence_sources group by 1"` |
| `evidence-methodology.md:487` | "584 sources + 81 unverified" | same query, or delete as history |
| `conceptual-model.md:19-25` | "73" specs, "531" sources, "191" connections, "64" slugs, "161" gaps | `Q "select (select count(*) from specifications),(select count(*) from evidence_sources),(select count(*) from connections),(select count(*) from slugs),(select count(*) from gaps)"` — moot if archived |
| `audience-priority.md:86`, `legal-regulatory.md:59` | "24/46/49" | `Q "select count(*) from base_jurisdictions"` is the wrong measure (superset); point to OD-04 scope list in jurisdiction-philosophy §1.1 |
| `pipeline-operations.md:63-65` | "… are all 0 rows" | the five-count query above |
| `pipeline-operations.md:108` | "the 16 `loc_*` columns" [reader E] | the `PRAGMA`/regex command in notes-E §1(5) |
| `functional-taxonomy.md:430` | "(79 slugs)" | `Q "select count(*) from slugs"` — moot if archived |
| `migration-based-writes-adopted-2026-05-11.md:82-90` | "six tables", "the other 55 tables" | delete (archive) |
| `tier-system.md:59` | "NZS 4121:2001 is 24 years old" | state the edition year only |
| `grounds.md:38-41` | language coverage sentence [reader B] | `Q "select upper(language),count(*) from search_executions group by 1 order by 2 desc"`, or stamp with date |
| `grounds.md:176,180` | "the eight standing questions" | `grep -c '^### T[0-9]' governance/held-tensions.md` (structural; fix to the held-tensions count) |
| `check-registry.yaml:196,207,218,844` | `min_items: 1000`, `50`, `20`, `10` [reader A] | rule 7a threshold shape; replace with `1` plus derived reasoning, or record the floor's basis (agent) |
| `owner-browser.yaml:676` | "1,163 rows" [UNVERIFIED current] | `python3 scripts/audit/alias_provenance_audit.py` |
| `research-contract-baseline.json:3` | `captured_at: "2026-10-02"` (file changed 2026-10-30 per reader A) | drop the field; `git log -1 --format=%ad -- governance/research-contract-baseline.json` |
| CLAUDE.md:149 | "`citation_mining_session`, which is blocking" | `python3 -c "import yaml;print([c['level'] for c in yaml.safe_load(open('governance/check-registry.yaml'))['checks'] if c['id']=='citation_mining_session'])"` |

---

## g. Sole-home register (move before archiving)

| Live content | Only home now | Move to | Status of evidence |
|---|---|---|---|
| Owner directive 2026-07-21: lived experience is a standing openness, never a completeness gate ("an infinite surface") | `functional-taxonomy.md:409-424` | `held-tensions.md` T9 (or mission §Epistemic commitments) — owner | CONFIRMED (V31) |
| §0.5 irreducibility principle, full text | `functional-taxonomy.md:58-115` (summarized in RATIFICATION-RECORD-2026-07-21 and held-tensions T9) | held-tensions T9 | [reader D] |
| Diagnosis-optional membership; ICD-11 negative commitment; naming defers to community | `functional-taxonomy.md:236-250` (also `decisions/DR-2026-07-21-two-layer-functional-taxonomy.md:54`, a DR superseded "as to the code scheme" only) | short population/lens rules file (Q4) | partly REFUTED as sole home (V32); still the only operative-text home |
| Non-DOI intake path | `functional-taxonomy.md:356-362` | already operative in `skills/citation-miner_SKILL.md:191-204` — no move needed beyond a pointer | REFUTED as sole home (V32) |
| Population-specific design demands (squat/sitting WC, floor-level living, post-exertional malaise as harm, MCAS contested legitimacy) | `functional-taxonomy.md` §2.1/§4 | owner decides: research leads (gaps rows via `db.py`) or doctrine | [reader D] |
| Role layer: five roles, carer distinct, "role does not change the underlying data" | `armature_v4.md:117-131` (cited as doctrinal basis by `evidence-architecture.md:5,29`) | `audience-priority.md` (Q5) | [reader D]; basis citation CONFIRMED by inventory script |
| `<adherence_logging>` block format | `userPreferences-v6.2-deltas.md` (cited by `pipeline-contract.yaml:344`) | the contract criterion text, or retire the criterion (Q7) | CONFIRMED (V39) |
| Repo decision "one repo, `main`" | `repo-strategy.md` (+ ledger `PS:4763`) | stays; rewritten under ACTION (12) | CONFIRMED (V30) |
| Five-operation table; "a state written as prose in a value column is forbidden" | `pipeline-operations.md` §1–2, §5 (migration 119 cites §5) | `pipeline-contract.yaml` stage descriptions / evidence-architecture | [reader E] |
| Freshness windows | `time-model.md` §4.3 (conflicts with legal-regulatory) | single home per Q9, or nowhere (no code reads them) | [reader C] |
| "Lowest-barrier code" definition; claude.ai `<bootstrap>`/PAT handling | `project-instructions-v10_14.md` | per Q2 | [reader E] |
| Mission sit-with waiver 2026-04-26 | `workplan-adoption.md:141-162` | none needed (historical; `_archived/` preserves) | [reader E] |
| Resolutions Q21 (CRPD spatial scope), Q31 (ISO 24495-1) | `armature_v4_resolutions.md` (`git grep -l "ISO 24495"` shows only armature files and scratch) | nowhere unless the owner rules (agent proposals, `PS:5769`) | CONFIRMED for Q31 |
| `code_currency_status` vocabulary | `tier-system.md:57` (parsed by dbcore) | stays; never archive tier-system | CONFIRMED (V7) |
| UK-not-GB rejected spelling | `jurisdiction-philosophy.md:99` (parsed) | stays, byte-shape intact | CONFIRMED (V8) |

---

## h. Target layout

Principle: `governance/` holds the owner's doctrine and the Layer-1 config that code reads by that path. Tool data
moves beside its only reader; history goes to `_archived/governance/` (reader-facing content, CLAUDE.md §8) or is
deleted where git suffices; decision records go to `decisions/`. **No index file is added**: CLAUDE.md §9 is already
the newcomer's map and is loaded every turn, so it is what gets corrected (adding a README would be a second home).

```
governance/
  # doctrine (owner-gated; human-read)
  mission-and-epistemics.md      mission, commitments, the Test — the one home of doctrine
  audience-priority.md           the four audiences and their use patterns (+ role layer if Q5 says so)
  held-tensions.md               the nine held tensions and the standing questions (seed home)
  grounds.md                     plain-language public rendering of the above (render source)
  tier-system.md                 ladder, markers, code-currency enum (line 57 is machine-read)
  evidence-architecture.md       §0 best/most-common/minimum, directness, modes, G-items, register map
  evidence-methodology.md        state machine and convergence only (§2–§3)
  co1-operational.md             Co-1 warrant, honesty constraint, attribution
  jurisdiction-philosophy.md     scope (OD-04), UK/GB (row machine-read)
  legal-regulatory.md            licence, disclaimer, counsel queue
  decision-protocol.md           categories, delegation, §2.4 owner-only list
  adversarial-use-framework.md   scope and pointer to data/adversarial_use/catalog.yaml
  population-taxonomy.md         short rules file, or deleted (Q4)
  repo-strategy.md               one repo, main (after ACTION 12)
  # Layer-1 config read by code at this path
  pipeline-contract.yaml         stage ids and criteria (single home of the spine)
  research-contract.yaml         R1–R17 → SessionStart hook
  research-contract-baseline.json  ratchet (path compared against origin/main)
  check-registry.yaml            the check inventory
  stage-map.yaml                 table → stage (+ views: per OW-1)
  retired-vocabulary.yaml        retired-token register
  schema-reference-exemptions.yaml  (optional later move beside its reader)
  doctrine-deltas.json           only if Q11 keeps check 7, with SHAs derived

scripts/generate/owner-browser.yaml   moved beside owner_browser_build.py
scripts/research/mining-screens.yaml  moved beside mining_screen.py
decisions/DR-2026-04-26-pre-stage-a-decisions.md   (if Q13 says move; attestation required)
_archived/governance/   mission-PROVISIONAL, workplan-adoption, migration-survival, migration-based-writes-…,
                        concurrent-write-…, pi-revision-co, repo-strategy-revision-co, conceptual-model,
                        functional-taxonomy, armature_v3_review, armature_v4, armature_v4_resolutions,
                        armature_v4_integration, pre-decision-multimodal-access-armature, time-model,
                        pipeline-operations, userPreferences-v6.2-deltas, project-instructions-v10_14 (per Q2)
deleted (git is the archive): context-map.yaml (generate on demand), project-instructions-v10_7…v10_13 stubs,
                        citation-mining-protocol-memo-2026-05-11.md, doctrine-recheck.md (if Q8 retires it)
```

Naming convention for files that stay: lower-case words joined by hyphens; no version numbers or dates in a living
file's name (git carries them); YAML for anything code reads; one status line on line 2 of every Markdown file in the
form `**Status:** <OPERATIVE|RATIFIED|SUPERSEDED> — <ruling pointer>`, placed above any banner so a header-window reader
sees it. (If `doctrine_recheck` survives, either change its regex to that one vocabulary or retire it; today it keys on
the word CANONICAL in the first 1000 characters, V1.)

What a newcomer reads first: CLAUDE.md §9's table, corrected to — Doctrine: `mission-and-epistemics.md`; Tiers and
markers: `tier-system.md`, `evidence-architecture.md`; Stages: `pipeline-contract.yaml` `stages:` and `stage-map.yaml`;
Lens and population frame: the schema (`base_taxonomy_identity`, `base_icf`, `access_needs`) plus
`population-taxonomy.md` if Q4 keeps it; Decision process: `decision-protocol.md`. The row "Entity model, ICF frame"
(CLAUDE.md:543) is replaced, because both targets are archived.

---

## i. Migration plan (ordered PRs)

Rule 10 is about research rows vs tooling; none of these PRs carries research rows. The split below keeps tooling
(scripts/registry/config read by code) apart from content (doctrine prose), so each can be reverted alone. Every PR
runs, once, when ready: `scripts/preflight.sh` and `python3 scripts/run_checks.py --changed-from origin/main --explain`;
any PR that moves, renames or deletes a path also runs `python3 scripts/run_checks.py --selftest` (CLAUDE.md §1, rule 4).
Rollback for every PR: `git revert -m 1 <merge-sha>` (moves revert as moves). Attestations (rule 2) are needed only
where a PR writes under `decisions/`, `sessions/` or `references/connection-reasoning/`
(`scripts/audit/adherence_log_audit.py:81`).

### PR-1 — tooling hygiene (agent, now; no owner sign-off)

Edits:
1. Delete `governance/project-instructions-v10_7.md` … `v10_13.md`. Same commit: remove the 14 exact paths from RV-003
   (`retired-vocabulary.yaml:236-242`) and RV-004 (`:283-289`) and rewrite their comment blocks (`:230-235`, `:277-282`).
2. `scripts/generate/context_map.py:220-221`: version-aware sort (`key=lambda n: [int(x) for x in re.findall(r'\d+', n)]`);
   `:274`: strip `/**` before comparing; `:138`, `:294` replace "CLAUDE.md §0 rule 4" with "CLAUDE.md rule 3"; `:18-19`
   drop the quotation CLAUDE.md no longer contains. Then **either** delete `governance/context-map.yaml` and the
   `context_map_fresh` registry entry (`check-registry.yaml:1303-1317`) and the sentence at
   `skills/integrity-protocol_SKILL.md:36` (recommended: nothing reads the file, V3) **or** regenerate it.
3. `retired-vocabulary.yaml`: remove `skills/reasoning-doc-citations_SKILL.md` from RV-012…RV-016 (V17); replace the
   false figures in §f; fix RV-001 "four" → "three"; RV-010/RV-011 replacement text per C16 (applies the 2026-08-24
   ruling, rule 0); fix stale CLAUDE.md section pointers (`:229`, `:612`, `:660`, `:849` [reader A]).
4. `check-registry.yaml`: drop `docs`/`code` kind tokens; delete or repoint the `render` kind; fix notes at `:234`,
   `:587`, `:797`, `:1063`, `:1090`; correct `no_floor` reasons of `validate_cross_refs` and `doctrine_recheck`;
   **re-level `doctrine_recheck` to advisory** (C7) and fix its regex window or note the false positives.
5. `pipeline-contract.yaml`: delete "eight rows" and "7 core invariants" (§f); replace the `ratified` header comment
   with a pointer to `PS:7983-7987` (leave `ratified: false`, Q3); anchor `:287` by quotation of the spine; change
   `adherence-log` nothing yet (Q7).
6. `stage-map.yaml`: fix `:34`; add the `views:` key (OW-1, `PS:4760`) — this is a larger step; if it is, split it to
   its own PR and register `walkability.py` after it (OW-2, `PS:4761`).
7. `research-contract.yaml`: R10 drop the cron clause; footer "judged synthesis text"; then
   `python3 scripts/generate/research_contract_hook.py --write` (regenerates `.claude/settings.json`; R2 waits on Q14).
   Do not insert any SessionStart hook at index 0 (CLAUDE.md §7).
8. Docstrings/comments: `scripts/migrate_db.py:4` → CLAUDE.md §4; `jurisdiction_db_vocabulary.py:5-6` quote-anchor;
   `assess_cell.py:642` §5.5; delete unread `DOCTRINE_PATH` (`adherence_log_audit.py:77`).
9. CLAUDE.md sentence fixes (rule: fix the sentence, account in the commit): `:149` citation_mining_session level; §7
   hidden list adds `references/audits/`; `.ignore:71-72`.

Verify: `python3 scripts/run_checks.py --selftest`; `python3 scripts/run_checks.py --changed-from origin/main --explain`;
targeted re-reads: `python3 scripts/generate/research_contract_hook.py --check`,
`python3 scripts/audit/retired_vocabulary_audit.py` (expect no DEAD EXEMPTIONS line),
`python3 scripts/generate/context_map.py --stdout | grep -A1 live_project_instructions` (expect v10_14).

### PR-2 — moves of non-doctrine history and tool data (agent, now)

Edits:
1. `git mv` to `_archived/governance/`: `armature_v3_review.md`, `armature_v4_resolutions.md`,
   `armature_v4_integration.md`, `pre-decision-multimodal-access-armature.md`, `migration-based-writes-adopted-2026-05-11.md`,
   `concurrent-write-architecture-proposal-2026-05-11.md`, `pi-revision-co.md`, `workplan-adoption.md`.
   Delete `citation-mining-protocol-memo-2026-05-11.md`.
   Callers: `evidence-architecture.md:216` (armature_v3_review pointer → `_archived/` path);
   `migration-survival.md:125-126` (moves in PR-4 anyway); `mission-PROVISIONAL.md:6` → `_archived/governance/workplan-adoption.md`.
   Retired-vocabulary: grep every moved path in `exempt_paths` first
   (`git grep -n -F '<path>' governance/retired-vocabulary.yaml`) and remove hits; `_archived/**` is globally exempt (`:86`).
2. `git mv governance/mining-screens.yaml scripts/research/mining-screens.yaml`; edit `mining_screen.py:10,32,167`.
3. `git mv governance/owner-browser.yaml scripts/generate/owner-browser.yaml`; edit `owner_browser_build.py:44-50`
   (it joins `REPO/"governance"` for both owner-browser and stage-map — split the two paths) and
   `scripts/tests/test_db_amend_writers.py`; fix the marker gloss (C6) and OR-5b `answered` in the same PR.
4. Keep `research-contract-baseline.json` and `schema-reference-exemptions.yaml` in place (ratchet path compared
   against `origin/main`; a move needs two PRs for no reader benefit).

Note: moving files out of `governance/**` changes their work-kind from `governance` to `tooling`
(`check-registry.yaml:8-16`), which changes which checks a diff selects; this is intended.
Verify: selftest; `--changed-from origin/main`; `python3 scripts/doctrine_recheck.py --cross-ref` (expect no new
WARNING); `python3 workplan/pipeline-state-graph/build_graph.py --check` (atoms citing a moved file will report the quote
not found — record the result; atoms are an advisory instrument the owner scheduled to retire, `owner-browser.yaml:986`;
re-pointing atom sources is a sed over `atoms/*.jsonl` `source` fields).

### PR-3 — T-120 (owner PR; already planned)

`workplan/2026-11-12-bidirectional-pipeline/tasks/T-120-doctrine-amendments-and-deletions.md` amends mission,
evidence-architecture (§0), tier-system, adversarial-use-framework and re-quotes atoms; its own rule is that the owner
merges it. **This audit's doctrine trims for those four files belong inside T-120 or after it, never before** (Q1).
Add a `doctrine-deltas.json` state (or apply Q11) in the same PR. Verify additionally:
`python3 scripts/audit/supersession_backpointer_audit.py` (quote-anchored pairs such as `PS:4641`, `PS:7610` must stay
findable); `python3 scripts/audit/schema_reference_audit.py` (blocking; scans governance `.md`).

### PR-4 — owner-gated archive and lift (after Q4, Q5, Q6, Q13)

1. Lift sole-home passages (§g) into held-tensions / audience-priority / a short population-taxonomy, then archive
   `functional-taxonomy.md`, `armature_v4.md`, `conceptual-model.md`, `mission-PROVISIONAL.md`, `migration-survival.md`.
   Callers: CLAUDE.md:543 row; `research-contract.yaml:120` R4 `anchor:` (no hook regeneration needed, V34);
   `pipeline-contract.yaml:136` (ENT-02 anchor); `evidence-architecture.md:5,29,163,165,196-197` (armature_v4 basis —
   this changes the doctrine_recheck subject, harmless); `held-tensions.md` pointers; `architecture/schema-spec.md:860`;
   `retired-vocabulary.yaml:611,616,632` (RV-010/011 exact paths) and RV-012…RV-016 for migration-survival
   (`:408,434,463,489,519` [reader E]).
2. ACTION (12): rewrite `repo-strategy.md` from the change order §3.1–3.4 with live paths; archive
   `repo-strategy-revision-co.md`; remove RV-008 exact path (`retired-vocabulary.yaml:332`).
3. If Q13 says move: `git mv governance/pre-stage-a-decisions.md decisions/DR-2026-04-26-pre-stage-a-decisions.md`;
   add `attestations/<slug>.json` against `schemas/attestation.schema.json`; repoint `co1-operational.md:21`,
   `evidence-methodology.md:21`, `audience-priority.md:171`. (`decisions/**` is globally exempt in retired-vocabulary.)
Verify: selftest; `--changed-from origin/main`; `python3 scripts/audit/retired_vocabulary_audit.py`;
`python3 scripts/audit/adherence_log_audit.py --check presence --base origin/main` and `--check schema` (registry ids
`attestation_presence`, `attestation_schema`, both blocking).

### PR-5 — owner-gated doctrine trims not covered by T-120 (after Q8–Q12)

held-tensions (status table, axes/situations/PMP), grounds (markers, count, chairs, present tense), audience-priority
("24/46/49", Tier-as-mode), co1-operational (§1 per D-0178/OR-5/OD-51, `:247`, banner + RV exemptions), evidence-methodology
(archive §1, §4–§8; keep §2–§3; banner + RV exemptions), legal-regulatory ("24", Tier-as-mode, `:57`), jurisdiction-philosophy
(delete §2, §2.3, §3.1–3.2, §4.2, §5; keep `:99` byte-shape — `jurisdiction_db_vocabulary` exits non-zero on zero matches),
time-model archive (after Q9), doctrine-recheck (after Q8), decision-protocol (delegation pointer; §2.4 numbering frozen),
adversarial-use-framework (after Q10), PI v10_14 and userPreferences deltas (after Q2, Q7; also delete the
`live_project_instructions` field and CLAUDE.md §7 PI bullet if the surface is retired).
Verify: as PR-3, plus `python3 scripts/audit/jurisdiction_db_vocabulary.py` and a write-path smoke on a scratch copy
(`cp data/guidebook.db $SCRATCH; GUIDEBOOK_DB_PATH=$SCRATCH python3 scripts/db.py <a jurisdiction verb with GB>` must refuse).

---

## j. Consolidated owner questions (ranked by what each blocks)

| # | Question (one-sentence answer wanted) | Blocks | Recommended default | Cost of the wrong default |
|---|---|---|---|---|
| Q1 | Run T-120 first as the one doctrine PR you review, with this audit's trims of mission, evidence-architecture, tier-system and adversarial-use folded into it? | PR-3, PR-5 for four files; every marker/best fix in C9–C11 | Yes | Two PRs editing the same doctrine collide and atoms are re-quoted twice |
| Q2 | Is the claude.ai project surface (PI v10_14, userPreferences, bootstrap) still in use? | PI v10_14, userPreferences, CLAUDE.md §7 bullet, context_map field, RV-003/004 residue | Retired: archive v10_14 | If still used, archiving removes the paste source; recoverable from `_archived/` |
| Q3 | OD-17: do you ratify the corrected pipeline contract, having read it (your 2026-11-12 condition), or should `ratified: false` stand? | pipeline-contract header; judgment-stage anchor edit | Leave false until you have read it | Low either way; a false `true` misstates an owner act |
| Q4 | Which functional-taxonomy passages stay as doctrine (§0.5, §9.1, §3.3, the population design demands), and is population-taxonomy a short rules file or deleted? | PR-4 archive of functional-taxonomy and population-taxonomy; RV-010/011 | Lift §9.1 and §0.5 into held-tensions T9, §3.3 into a short population-taxonomy; demands become gaps rows | Losing your only recorded 2026-07-21 directive |
| Q5 | Audience model: four audiences with carers "by extension", or a fifth carer role (armature_v4 §4.5)? Advocate a chair or a use pattern? | archive of armature_v4; held-tensions T5; grounds | Four audiences (your words, `PS:4841`); role table moved as non-binding note | Mis-weighting a whole audience in render |
| Q6 | ACTION (12): may the change order be applied to repo-strategy.md now, dropping the direct-push sentences? | PR-4 item 2; RV-008 | Yes | Low |
| Q7 | Is the per-stage `[ADHERENCE-LOG]` block still required, or only the attestation JSON? | userPreferences deltas; contract criterion `adherence-log` | Only the JSON; retire the criterion | Low; the criterion is checked by nothing (V39) |
| Q8 | OD-107: keep the stage-transition doctrine recheck dropped, and may doctrine-recheck.md shrink to a pointer (or go)? | doctrine-recheck.md; skill; contract criterion | Keep dropped; delete file and criterion | Low; nothing runs it |
| Q9 | Which single record holds a standard's currency (tier-system §4 enum, standards-registry, or a supersession link), and are freshness windows doctrine? | time-model archive; legal-regulatory `:57`; jurisdiction-philosophy §3 | tier-system §4 (already machine-read); windows not doctrine | Three vocabularies keep drifting |
| Q10 | Retire V-09 (IntD proxy) and mark the release gate §4–§6 "not built"? | adversarial-use-framework trim | Yes to both | Low pre-launch |
| Q11 | Keep check 7 (re-attestation) with SHAs derived from git, or delete it and doctrine-deltas.json? | doctrine-deltas.json; 84+ attestations' grounding | Delete (advisory, depends on an undefined "Day-7 gate") | Losing a materiality signal no one acts on |
| Q12 | Licensing and disclaimer: did you choose CC BY-SA 4.0 personally; may "24 jurisdictions" become the OD-04 scope; is the volume/v10.0 release model still the product? | legal-regulatory trim | OD-04 scope; volume model deferred | A legal text stating a false scope |
| Q13 | May mission-PROVISIONAL and migration-survival be archived, and pre-stage-a-decisions move to `decisions/`? | PR-4 | Yes (wording unchanged) | Low |
| Q14 | Citation-mining depth: is it depth-1 (skill) or depth 2-3 (R2 hook)? | R2 hook text injected every session | Depth-1 | Every session told to do work the skill forbids |
| Q15 | Is "no unqualified 'mining'" doctrine (three live columns violate it), and should pipeline-operations' definitions fold into the contract? | pipeline-operations archive | Not doctrine; fold the five-operation table and §5 rule | Low |
| Q16 | Co-1 definition: restate tier-system's Co-1 row and co1-operational §1 from D-0178, OR-5/OR-5b, OD-51, OR-6c? | co1-operational trim | Yes | Venue-warranted Co-1 admissions |
| Q17 | Is the owner-browser glossary ratified, or covered by the 2026-11-25 Opus grant? | owner-browser gloss edits | Treat as unratified copy; correct to rulings | Low |

Not to be written until you rule (recorded, not asked again): the single order of authority (C4, `PS:8665`); OD-96,
OD-99, OD-100 (code-only and unverified cells); OD-65; BAR "Supplementary only"; a fourth mapping-confidence level.

---

## k. Risks and what this audit could not see

1. **Shallow clone.** `git rev-parse --is-shallow-repository` is true; older commit SHAs (doctrine-deltas states,
   `population-taxonomy §4`'s history) could not be resolved.
2. **Atoms.** The state-graph atoms quote governance text heavily (V33 command). Archiving or rewording breaks quote
   lookups in the advisory `test_state_graph_instrument` and in `build_graph.py --check`; the instrument's retirement
   (`owner-browser.yaml:986`) vs OW-2's ruling to keep `walkability.py` (`PS:4761`) is unresolved and decides whether atoms
   are maintained or deleted.
3. **Ledger line pointers.** Many ledger entries cite governance files by line (`PS:1325` → `conceptual-model.md:92`,
   now blank; `PS:8834`, `PS:8843`, `PS:8868`, `PS:8978` → tier-system lines [reader C]). The ledger is append-only, so
   every edit above those lines silently invalidates them; only an appended note can record the drift.
4. **Blocking gates over prose.** `jurisdiction_db_vocabulary` (and every jurisdiction writer) and `dbcore.code_currency_vocabulary()`
   change behaviour if one sentence changes shape; `schema_reference_audit` (blocking) scans governance `.md`. A doctrine
   rewrite is therefore never prose-only. Long-term fix (tooling, agent): move both vocabularies into CHECK constraints
   or a base table and read them from the schema (rule 8).
5. **Owner-only content** dominates the remaining work; no agent PR can make the doctrine files consistent with the
   2026-11-14 rulings without Q1.
6. **Not verified:** reader claims about owner wording for licensing (legal-regulatory §4), R5's waiver confirmation,
   `anchor-correctness-sweep.js`'s copied ladder, `grounds.md` feature claims, whether `audit_adversarial_use --catalog-only`
   has any other silent-zero path, and whether the two text-identical skim carriers in `pipeline-contract.yaml` are
   a defect or two intended edges.
7. **Prose callers outside `governance/`** (`architecture/`, `references/`, `workplan/`, DRs) were sampled by the readers,
   not exhaustively; rule 4 says prose callers are not swept by any check. Before each move run
   `git grep -n -F '<basename>'` (sees through `.ignore`) and decide per hit.
8. **Advisory checks already red on `main`** (`retired_vocabulary`, V17; `context_map_fresh`, V3) mean a green-looking
   diff-scoped run after these PRs must be compared against their state on `main`, not read as "fixed by this PR".
