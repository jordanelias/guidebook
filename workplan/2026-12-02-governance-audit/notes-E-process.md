# Governance audit — reader E notes (process, repo strategy, migrations, instructions, memos)

Reader: group E. Read in full, every line: the 11 substantive files plus the 7 PI stubs (18 files).
Read-only: nothing in the repo was edited except this file. The DB was opened `mode=ro`.

**Volatile figures (rule 7a).** Every count below comes with the command that produced it on 2026-12-02. Re-run
the command; do not trust the figure. Shared shorthand:
`Q() { python3 -c "import sqlite3,sys;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);print(c.execute(sys.argv[1]).fetchall())" "$1"; }`

Reader commands used for every file (item 2):
`git grep -n -F '<name>' -- scripts schemas .github .claude skills tests references architecture decisions attestations governance CLAUDE.md`,
plus `git grep` over `workplan/` and `sessions/` for prose readers, plus the DB's `decisions.decision_artifacts`
(`Q "select decision_id,status,decision_artifacts from decisions where decision_artifacts like '%<name>%'"`).
No check reads `decisions.decision_artifacts` (`git grep -l decision_artifacts -- scripts | grep -v migrations`
returns nothing), so a stale path held there breaks no gate.

---

## 1. governance/pipeline-operations.md (120 lines)

**(1) Type.** A definitional document with **Status: PROPOSED** (`:3` "**Status:** PROPOSED · **Date:** 2026-08-02 · **Scope:** definitional"). It defines five operations (search execution, citation mining, gap-driven mining, data extraction, synthesis), the naming rule "No column, check, or skill may use 'mining' unqualified" (`:12`), and the prose-vs-state rule (§5). Two notes dated 2026-11-19 were appended (`:118`, `:120`).

**(2) Readers.**
- `scripts/migrations/119_typed_harm_and_absence.sql:2` cites "pipeline-operations.md section 5" in a comment. The migration is immutable, so a move leaves a stale comment and breaks nothing.
- `decisions/DR-2026-08-12-specification-rename-and-replay-order.md:9`: prose.
- Workplans (prose): `workplan/2026-08-02-architecture-decision-and-execution-plan.md:90`, `workplan/2026-08-11-remediation-and-pipeline-anatomy.md` (5 places), `workplan/2026-11-12-bidirectional-pipeline/OPEN-DECISIONS-ADJUDICATION-3.md:275,322` (item 68 asks for an edit to this file).
- No code reads it and no check reads it. Deleting or moving it breaks nothing mechanical.

**(3) Stated vs actual status.** It is still PROPOSED. Nothing ratifies the "mining unqualified" rule: `git grep -n pipeline-operations -- references/project-standards.md` returns no hits. The live schema breaks that rule in three columns: `gaps.mining_addressability`, `search_executions.mining_direction` and `search_executions.mined_ref_id`. To list them, run `PRAGMA table_info` over every table and grep for `mining|mined`. The file's own closing note (`:120`) says "The rule change itself is an open point for the owner: OD-17 ratified the contract before it was made."

**(4) Outdated passages.**
- `:28` row 5: "Synthesis … `specifications` + `convergence_assessment`". The owner's spine of 2026-08-27 supersedes it. That spine is the CLAUDE.md §3 SPINE line, rendered from `governance/pipeline-contract.yaml` `stages:`, and in it specification is a separate stage from synthesis. The file admits this in `:118` and then says at `:120` "this note binds no reader". The table row is still wrong, and the fix is still owed (adjudication item 68).
- `:28` row 4: the output tables are named as "`source_value_extractions`, `spec_value_probes`, `jurisdictional_values`, `economics_entries`". Migration 107 dropped `spec_value_probes` and `jurisdictional_values` (`scripts/migrations/107_drop_item_layer_cluster.sql:40,49`). `Q "select name from sqlite_master where name in ('spec_value_probes','jurisdictional_values')"` returns `[]`.
- `:57` "PI rule #2, DR-2026-06-10" is used as the authority for the Opus-class floor. PI rule #2 (`project-instructions-v10_14.md:104`) says "only Opus" and does not include Fable. The authority is DR-2026-06-10 together with the owner's 2026-07-25 statement (CLAUDE.md §6).
- `:91` "Unresolved (⚑8 in the current plan)": no current plan is named. The DR-2026-08-19 instrument supersedes the 2026-08 plan this points to. [UNVERIFIED] whether ⚑8 was ever resolved; `git grep -n '⚑8'` would settle it.

**(5) Hand-typed volatile facts.**
- `:63-65`: "every row below predates the 2026-08-12 evidence-stage clearance, after which `search_executions`, `evidence_sources`, `gaps`, `source_value_extractions` and `specifications` are all **0 rows**." The trailing clause reads as present tense and is **false now**. To see that each table is non-empty, run `Q "select (select count(*) from search_executions),(select count(*) from evidence_sources),(select count(*) from gaps),(select count(*) from source_value_extractions),(select count(*) from specifications)"`.
- `:71-75`: a table of 08-02 counts, stamped as vintage. This is the rule-7 fallback form. Rule 7a prefers the command.
- `:50` "a source may serve up to 7 slugs". The live maximum is lower: `Q "select max(n) from (select count(distinct slug) n from source_slug_links group by ref_id)"`. The figure is hand-typed and not derived.
- `:108` "the 16 `loc_*` columns". The live table has 15: `python3 -c "import sqlite3,re;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);print(len(set(re.findall(r'\bloc_\w+',c.execute(\"select sql from sqlite_master where name='source_value_extractions'\").fetchone()[0]))))"`. **Wrong today.**
- `:86-88`: "NULL in 146 of 183 rows … 80 sources" is a historical incident. That is acceptable as narrative.

**(6) Contradictions.** Row 5 contradicts the pipeline-contract `stages:`, which the file acknowledges. The "mining unqualified" rule contradicts the live schema (item 3). `:52` "R10 governs the boundary: no re-retrieval, no admission" is consistent with CLAUDE.md §5(c).

**(7) Sole record?** It is the **sole home** of two still-useful definitions:
- the five-operation table, separating discovery, extraction and synthesis (§1–2)
- the rule "a state written as prose in a value column is forbidden" (§5, the `C07` incident).

Migration 119 cites §5 as its basis. No ruling makes either definition binding. The ⚑8 logging-home question (§4) may also have no other home [UNVERIFIED].

**(8) Disposition. Keep but trim, or merge.** Steps:
- Delete §3, the 08-02 snapshot, including the false "0 rows" clause.
- Fix row 4: drop the dropped tables.
- Fix row 5: split it into synthesis (`convergence_assessment`) and specification (`specifications`), as item 68 asks. This is a doc edit, not tooling.
- Replace "16" and "7" with the commands that compute them.
- Fold the two 2026-11-19 notes into the corrected row.

A cleaner option is to merge §1–2 and §5 into `governance/pipeline-contract.yaml` stage descriptions or `evidence-architecture.md`, and delete the file. **Owner sign-off needed:** whether the "mining unqualified" rule is doctrine. If it is, three live columns violate it. If not, delete the rule sentence.

---

## 2. governance/repo-strategy.md (79 lines)

**(1) Type.** An adopted decision (CO-0007 Stage 0.8, `:4` "**Status:** Decision committed", 2026-04-26): "Continue in `jordanelias/guidebook` `main`. No new repo. No new branch." (`:11`). Final decision deferred to B1.

**(2) Readers.**
- `governance/repo-strategy-revision-co.md` (`:4,28,45,95,120`) is its change order.
- `governance/migration-survival.md:4,127` and `governance/workplan-adoption.md:79,97`.
- `architecture/schema-spec.md:954,979,1000`.
- `references/project-standards.md:4763,4779` (ruling 2026-10-29 third, item 12).
- DB `decisions` D-0140 (via its change order).
- No code reader. Deleting it breaks no gate. It does break the ledger's ACTION (12): "apply the Change Order to governance/repo-strategy.md only on the owner's word".

**(3) Stated vs actual.** Decided, then revised by the change order D-0140. The owner ratified D-0140 on **2026-10-29** (`references/project-standards.md:4735` owner quote "Ratify it (active)"; `:4763` item 12). The follow-on edit to this file is **explicitly held for the owner's word** (`:4763` "That follow-on edit is not made by this ruling"; `:4779` ACTION (12) "with its two stale paths corrected"). The DB still shows `D-0140 PROPOSED PENDING` (`Q "select decision_id,status,review_status from decisions where decision_id='D-0140'"`). Per `:4763`, it "stays PROPOSED until the table has a verb". The substance (one repo, `main`) matches practice.

**(4) Outdated passages.**
- `:8-13` "Final repo decision deferred to B1" and the `:54-65` "Trigger for revisit" table. B1 selected SQLite (D-0138), and the ruling of 2026-10-29 settles this.
- `:30` "B1 … is 26–40 sessions away". Stage-plan language that the DR-2026-08-19 instrument superseded.
- `:36,50` "branch protection DISABLED … Direct-push workflow continues through Stage A". The working practice is now PR-based: CLAUDE.md rule 9 says "Open the PR last", and rule 10 says "a tooling-only PR, merged to main first". `references/project-standards.md:431,474` also states "All three jobs must pass before any PR merges to main (branch protection)", which contradicts `:478` in the same ledger.
- `:46-49` "Existing `references/`, `parts/`, `skills/`, `sessions/` continue as before" is a Stage-0 snapshot.

**(5) Hand-typed volatile facts.** `:32` "The 2,259-commit history" and the SHAs. These are historical and dated to the decision, so acceptable as a record.

**(6) Contradictions.** Direct-push vs CLAUDE.md rules 9 and 10 (PR workflow). The two change orders say "No new branch", yet session branches are routine (CLAUDE.md §7 mentions `git merge origin/main` on "your branch"). Not a real conflict, because the decision meant no long-lived rebuild branch, but the text reads as forbidding branches.

**(7) Sole record?** Yes. It is the sole narrative record of the live repo decision ("one repo, main") and the target of a ratified, pending ACTION (12). It cannot be deleted without moving that decision.

**(8) Disposition. Keep, rewritten in place under ACTION (12)** once the owner gives the word. Apply §3.1–3.4 of the change order with `data/guidebook.db` and `scripts/migrations/` substituted. Drop the direct-push bullets, or reconcile them with rules 9 and 10. Then archive the change order. Alternatively, collapse both files into a five-line section of a single "repository and write path" doc (see disposition 5). **Owner sign-off required** (repo strategy, and ACTION 12 waits on the owner's word).

---

## 3. governance/repo-strategy-revision-co.md (125 lines)

**(1) Type.** A change-order proposal of record (`:2` "**Status:** PROPOSED — pending project-owner application", 2026-05-02). It carries an outcome banner (`:9-22`, added 2026-08-05) noting that `data/db/guidebook.db` never existed.

**(2) Readers.**
- `governance/retired-vocabulary.yaml:332`: RV-008 `exempt_paths` names this file. Deleting or moving it leaves a **dead exemption**, which `scripts/audit/retired_vocabulary_audit.py` `dead_exemptions()` (`:188-221`) reports. The check `retired_vocabulary` is advisory, so the result is a red advisory, not a block. **Edit needed:** remove `governance/repo-strategy-revision-co.md` from RV-008.
- `architecture/schema-spec.md:974,979,988,1000,1019`.
- `decisions/DR-2026-07-12-website-architecture-lock.md:30,41`.
- `references/project-standards.md:4763`.
- DB D-0140 `decision_artifacts`.

**(3) Stated vs actual.** Still says PROPOSED. **Ratified 2026-10-29** (`project-standards.md:4735,4763`). The file has no SUPERSEDES/ratified banner saying so: `grep -n -i ratif governance/repo-strategy-revision-co.md` returns nothing. Its own §4 (`:95`) says that on application it "moves to `governance/applied-cos/`". That directory does not exist (`ls governance/applied-cos` fails).

**(4) Outdated passages.**
- `:55,62,90` `data/db/guidebook.db`: retired as RV-008. Live path: `data/guidebook.db`.
- `:63` "Migration tooling commits to `scripts/migrate/`", which is missing. Live path: `scripts/migrations/`. The ledger (`:4763`) flags both.
- `:62` "B2 selects between these patterns" (rebuild vs versioned blob). In practice the DB is a committed blob plus migrations (CLAUDE.md §4).
- `:65` "Direct-push workflow continues through Stage B and into Stage C". Contradicts CLAUDE.md rules 9 and 10.
- `:6` "D-0140 PENDING" vs ratified.

**(5) Hand-typed volatile facts.** None beyond dated history.

**(6) Contradictions.** With CLAUDE.md §4 (the DB path), with rules 9 and 10, and with its own ratified status.

**(7) Sole record?** The ratified decision's substance is also recorded in the ledger `:4763`. Once ACTION (12) is applied to `repo-strategy.md`, this file is recoverable from git history.

**(8) Disposition. Archive to `_archived/governance/` after ACTION (12) is applied**, or immediately, with a one-line ratified note. The same change must remove the RV-008 exemption `governance/retired-vocabulary.yaml:332`, or repoint it to `_archived/...`. Note that `_archived/` is hidden only from ripgrep, so the retired-vocabulary audit may still scan it; check `exempt_paths` defaults before choosing. Needs the owner's word, because it is coupled to ACTION 12.

---

## 4. governance/migration-survival.md (319 lines)

**(1) Type.** An adopted register (`:3` "**Status:** CANONICAL — adopted by project owner 2026-05-02 01:37"; D-0116 and D-0120 in the DB, both ACTIVE). It classifies pre-pivot (pre-2026-04) artefact categories into SURVIVES_AS_IS / …_WITH_REDERIVATION / CONDITIONALLY / SUPERSEDED / OPEN for "Stage C".

**(2) Readers.**
- `governance/retired-vocabulary.yaml:408,434,463,489,519`: `exempt_paths` for RV-012 `UNVERIFIED-1`, RV-013 `VERIFIED-1`, RV-014 `VERIFIED-2`, RV-015 `UNVERIFIED-2` and RV-016 `VERIFIED-WITH-CORRECTION`. Deleting or moving the file leaves **five dead exemptions**, which the advisory `retired_vocabulary` check reports. **Edit needed:** remove those five lines.
- `architecture/schema-spec.md:300,862` (a B2 migration phase that reads this register's classification, never built).
- `architecture/storage-derivation.md:311,327`.
- `governance/repo-strategy-revision-co.md:102`.
- `references/audits/process-audit_2026-04-30.md:53,180`.
- DB `decisions` D-0116, D-0120 and D-0122 `decision_artifacts`.
- No code reader.

**(3) Stated vs actual.** CANONICAL in name, dead in fact. The "Stage C" migration it governs never happened in this form. The corpus was cleared on 2026-08-12 (CLAUDE.md, `pipeline-operations.md:63-64`), the item layer was dropped (migration 107 `drop_item_layer_cluster`), and work restarted under `decisions/DR-2026-08-19-research-restart-operative-instrument.md`. Its §8 validator `scripts/validate_migration.py` was never written (`ls` fails). Its §9 thread "CS-MIG" has no reader: `git grep -n CS-MIG -- scripts governance/*.yaml` returns nothing. Several categories it classifies no longer exist:
- `data/decisions/decision_register.yaml` (`:134`), now the `decisions` table
- `data/spec_db/*.yaml` (`:182`), missing
- `gap_register.md` (`:188`), moved to `_archived/` per DR-2026-07-12 and to the `gaps` table
- Part 4 items and Appendix A (`:91-92`), dropped.

**(4) Outdated passages.** Essentially all of §4–§9:
- `:79` "584 sources; 86% verified … 84 sources UNVERIFIED-1". The verification vocabulary is retired: `evidence_sources.verification_status` CHECK is `('VERIFIED','UNVERIFIED')` only (read `sqlite_master` for `evidence_sources`). RV-012 is the register entry.
- `:150` "workplan/critical-workplan_2026-04-30.md | OPEN".
- `:195` the PI row, "D-01-F model identity 4.6→4.7".
- `:21` "Stage C is currently estimated at 140–200 sessions".
- `:243` "B1 storage-form selection" forward-dependency. Resolved, since D-0138 is ACTIVE in the DB, but never reclassified, contrary to `:252` "when the dependency lands, the corresponding row updates".

**(5) Hand-typed volatile facts.** Throughout. Examples: `:78` "~300 BPC consensus-finding entries across 95 BPCs"; `:80` "64 slugs × ~14 languages"; `:134` "128 records as of 2026-05-02". The DB now holds a different count: `Q "select count(*) from decisions"`. Also `:156` "64 session files" and `:188` "162 entries (4 P1 / 129 P2 / 29 P3)". All are stale and none carries a command.

**(6) Contradictions.** With CLAUDE.md §7, which says the item layer is gone and `[A-Z]-NN` codes are prior-version content. With the DR-2026-08-19 instrument (what to do now). Status CANONICAL contradicts the actual dormancy.

**(7) Sole record?** It is the sole record of a *classification of the pre-pivot corpus*, which the 2026-08-12 clearance and the restart instrument overtook. No live decision depends on it. It is recoverable from git history and from `_archived/` if moved.

**(8) Disposition. Archive to `_archived/governance/`**, with a SUPERSEDES/retired note naming the 2026-08-12 clearance and the DR-2026-08-19 restart. In the same change, remove the five `exempt_paths` entries in `governance/retired-vocabulary.yaml` (RV-012..016). **Owner sign-off advisable:** it is an owner-adopted CANONICAL record (D-0120), and §3.2 of the rules treats doctrine and trajectory as owner-gated. The DB rows D-0116 and D-0120 would need a status change, which needs a `decisions` verb that does not exist (`project-standards.md:4763` "until the table has a verb").

---

## 5. governance/migration-based-writes-adopted-2026-05-11.md (112 lines)

**(1) Type.** An adopted decision (`:5` "**Status:** Adopted"): Option B, migration-based data writes. Resolves GAP-290.

**(2) Readers.** `decisions/DR-2026-07-12-website-architecture-lock.md:7,25` (prose; cites it as "Status: **Adopted**"). No code or check reader. Moving it breaks nothing mechanical.

**(3) Stated vs actual.** Adopted and in force. CLAUDE.md rule 3 and §4 are the live statement ("Migrations only: `scripts/emit_data_migration.py` → `scripts/migrate_db.py`"). It is enforced by `migration_reproducibility`, which is blocking (`governance/check-registry.yaml:250-258`).

**(4) Outdated passages.**
- `:33-38` "Old way (DEPRECATED …) `python3 scripts/db.py add-source` … wrote directly to data/guidebook.db" and `:67-71` "Transition: existing `scripts/db.py` commands still work … Single-agent sessions … can continue using `db.py`". **The live write path supersedes this:** CLAUDE.md §4, "scratch copy → `scripts/db.py` subcommands → `scripts/research/emit_batch_sql.py` → `emit_data_migration.py` → `migrate_db.py`". There, `db.py` is the *sanctioned* writer against a scratch copy, the opposite of deprecated. The hand-SQL example (`:44-47` `INSERT INTO evidence_sources …`) contradicts CLAUDE.md §4: "Do not hand-write SQL against a table the CLI can reach."
- `:82` "Compare `PRAGMA user_version` and `COUNT(*)` **on six tables**" and `:85-90`, the scope caveat "the other 55 tables". The check now derives its invariants over every table: `scripts/audit/migration_reproducibility.py:51` reads "The invariants are DERIVED, not listed. This was six hardcoded table names". So both "six" and "55" are false. CLAUDE.md rule 3 is the correct current wording: it "compares row COUNTS only".
- `:88` "CLAUDE.md §0 rule 4" is now CLAUDE.md §2 rule 3.
- `:98-101` "Open follow-up: Refactor `scripts/db.py` write-helpers to emit migrations". This was done another way (`emit_batch_sql.py`).
- `:94` "~18 violations in the bootstrap snapshot, all from legacy `bpc_metadata` and `spec_value_probes`". Both tables are gone (`Q "select name from sqlite_master where name in ('bpc_metadata','spec_value_probes')"` returns `[]`).
- `:26` the bootstrap data migration `data_20260511000000_…` has moved to `_archived/scripts/migrations/` (a `git grep` hit). A baseline (`057_baseline_2026-08-12.sql`) replaced the history.

**(5) Hand-typed volatile facts.** "six tables", "55 tables" and "~18 violations": all false or unverifiable now.

**(6) Contradictions.** With CLAUDE.md §4 (db.py sanctioned, no hand SQL) and with the derived-invariant check.

**(7) Sole record?** No. CLAUDE.md rule 3 and §4, the migration scripts, and DR-2026-05-28-migration-ledger-and-reproducibility-reconciliation all carry the live decision. This file holds only the 2026-05-11 *rationale* (why Option B over A and C), which is recoverable from git.

**(8) Disposition. Archive** together with file 6, as the historical decision pair. If a live "write path" doc is wanted in `governance/`, write it as a few lines that point at CLAUDE.md §4, not as a copy (rule 5). Repoint the `DR-2026-07-12-website-architecture-lock.md` prose reference only if desired; it is frozen prose. No owner sign-off needed, because the decision's substance stays live elsewhere.

---

## 6. governance/concurrent-write-architecture-proposal-2026-05-11.md (127 lines)

**(1) Type.** A proposal (`:5` "**Status:** Proposal — awaiting owner decision"), with options A (lock file), B (migrations) and C (hosted DB) and open questions for the owner.

**(2) Readers.**
- **`scripts/migrate_db.py:4`** (docstring): "Spec: architecture/sqlite-data-layer.md §7 (schema) + governance/concurrent-write-architecture-proposal-2026-05-11.md (data)." A move needs this docstring repointed. It is a comment, so no runtime break, but under rule 4 it counts as a caller.
- `governance/migration-based-writes-adopted-2026-05-11.md:9`.

**(3) Stated vs actual.** Decided the same day by file 5 (Option B adopted). The status header was never updated. Option A was never adopted: `sessions/CURRENT_WRITER.txt` is absent. Phase 1's "binary DB becomes a build artifact in `.gitignore`" (`:113`) was **not** done; the DB is committed (CLAUDE.md §4). Phase 2 (hosted DB) was not taken. A different owner track retired Postgres, Directus and Meilisearch (DR-2026-07-12-website-architecture-lock).

**(4) Outdated passages.**
- `:22,29-30,81,113` `scripts/migrations/session_2026_05_11g_data.json` and `session_2026_05_11g_replay.py`. Both moved to `_archived/scripts/migrations/`.
- `:120` `scripts/migrations/run.py`: never existed; the runner is `scripts/migrate_db.py`.
- `:62` an `audit.yml` mention, already marked with `<!-- [RETIRED-VOCAB-OK] -->`.

**(5) Hand-typed volatile facts.** Incident timeline only; historical.

**(6) Contradictions.** Status "awaiting owner decision" contradicts file 5 "Adopted".

**(7) Sole record?** No. It holds the incident narrative of the GAP-290 clobber, which is historical.

**(8) Disposition. Archive** (together with file 5) and repoint `scripts/migrate_db.py:4`. The docstring should cite CLAUDE.md §4 or the archived path. Its open questions (`:123-127`) are moot. No owner sign-off needed.

---

## 7. governance/citation-mining-protocol-memo-2026-05-11.md (86 lines)

**(1) Type.** A memo (`:4` "**Status:** for owner review, decisions pending") proposing hooks P1.6 and P1.7, skill updates and a UNIQUE constraint. It carries a SUPERSEDED-READING note dated 2026-09-18 (`:35-40`).

**(2) Readers.** **None** in the scoped tree: `git grep -n -F citation-mining-protocol-memo -- scripts schemas .github .claude skills tests references architecture decisions attestations governance` returns nothing. The only hits are a scratchpad dossier (`scratchpad/session_2026-11-12-pipeline-bidirectional-audit/dossier/43-owner-acts-elsewhere.md:134`) and archived data. Deleting it breaks nothing.

**(3) Stated vs actual.** Never formally decided; its proposals were overtaken piecemeal.
- P1.6 was implemented as `scripts/audit/citation_mining_completeness.py`, registered as `citation_mining_session` (`governance/check-registry.yaml:392-399`) and a second entry at `:422`. Its acceptance rule follows the **owner ruling of 2026-09-18** (`references/project-standards.md:3731` "EXECUTED IS `mined`"), not the memo.
- P1.7 (BPC prose regex) is moot. `references/bpc/` is frozen prose (hidden by `.ignore`), and there is no BPC authoring.
- The UNIQUE `(slug, local_ref_id)` on `source_slug_links` (`:67-70`) was **not** built. The live PK is `(ref_id, slug)` (read `sqlite_master` for `source_slug_links`). A separate check `source_slug_links_duplicates` exists (`check-registry.yaml:275`).
- RULE 124 lives on in `governance/research-contract.yaml:81` as R2.

**(4) Outdated passages.**
- `:8` "zero rows across 661 evidence_sources": a 2026-05 vintage.
- `:25` "Hook additions to `hook-workplan-guidebook.md`": that file does not exist anywhere (CLAUDE.md-era PI `v10_14.md:77` calls it "phantom").
- `:63` `multilingual-search_SKILL.md` and `literature-review-planner_SKILL.md`: neither exists in `skills/`.
- `:59` "PI standing rule #7".
- `:72` "PI v10.6 considered".

**(5) Hand-typed volatile facts.** "661", "163 Tier 1-2", "386 Tier 1-3", "19 local_ref_ids" (`:8,10,21`). All vintage, none labelled as a command.

**(6) Contradictions.** None with live doctrine. The 2026-09-18 note reconciles it.

**(7) Sole record?** No. Every live item has a better home: the R2 contract, the check registry, the 2026-09-18 ruling in the ledger, and `db.py is-mined` (`scripts/db.py:1742`).

**(8) Disposition. Delete**, or archive if the owner prefers to keep memos. Git history preserves it. No reader to sweep. No owner sign-off needed: it is a memo, not doctrine.

---

## 8. governance/workplan-adoption.md (162 lines)

**(1) Type.** An adopted decision record (`:126` "DECIDED", 2026-04-26, CO-0007 Stage 0.9): adopts workplan v3 plus amendments with the C2 cut-list. Includes the **mission sit-with waiver record** (`:141-162`).

**(2) Readers.**
- `governance/mission-PROVISIONAL.md:6`: "WAIVED 2026-04-26 03:35 UTC by project owner (recorded in `governance/workplan-adoption.md`)". This is another group's file.
- `governance/migration-survival.md:128`.
- No code reader. A move needs the `mission-PROVISIONAL.md:6` pointer updated, if that file survives.

**(3) Stated vs actual.** The operative plan it names (`workplan/_superseded/workplan-co0007-v3.md` plus amendments) has been superseded several times:
- by `audits/bpc-rewrite-workplan-2026-05-11.md` (PI v10.8 rule #6), which is itself missing from `audits/`
- now by `decisions/DR-2026-08-19-research-restart-operative-instrument.md` (CLAUDE.md §9 "What to do now").

The Stage 0/A/B/C apparatus is dead.

**(4) Outdated passages.**
- All of it as operative text: `:16` "the operative plan from this commit forward"; `:41-58` the C2 renderer cut-list (none of those renderers exist; render is DB-read per CLAUDE.md §3); `:62-71` the session budgets.
- `:81` cites `workplan/co0007-stage-0_9-adoption-package.md`, which is missing.

**(5) Hand-typed volatile facts.** "584 sources / 81 unverified", "220–336 sessions" and similar. Historical.

**(6) Contradictions.** Its "operative plan" contradicts CLAUDE.md §9.

**(7) Sole record?** It is the **sole record of the 2026-04-26 owner waiver of the mission sit-with** (`:141-162`). That is historical, with no live effect, since mission-and-epistemics.md is canonical. It is recoverable from git or `_archived/`.

**(8) Disposition. Archive** to `_archived/governance/`, with the group handling `mission-PROVISIONAL.md` repointing its `:6` reference or archiving that file alongside. No owner sign-off needed beyond what the trajectory doc owners decide. It is a closed stage-gate record.

---

## 9. governance/pi-revision-co.md (157 lines)

**(1) Type.** A change-order proposal (`:3` "**Status:** PROPOSAL — project-owner-applied; not auto-applied"; `:153` "Application | PENDING"). DB D-0117 and D-0128 are ACTIVE (issuance and paste-ready respectively).

**(2) Readers.**
- `governance/repo-strategy-revision-co.md:30` (pattern citation).
- `workplan/_superseded/pi-revision-co-paste-ready.md` (companion).
- DB D-0117 and D-0128 `decision_artifacts`.
- No code reader.

**(3) Stated vs actual.** Overtaken. `workplan/_superseded/pi-revision-co-paste-ready.md:3` reads "This workplan is replaced by `governance/project-instructions-v10_8.md` (ADOPTED 2026-05-11) … The paste-ready patches in this file are obsolete". Against the latest PI v10_14:
- **PI-CO-02** (drop the "4.6" version pins) is effectively in: `grep -n -E '4\.6|4\.7' governance/project-instructions-v10_14.md` returns nothing.
- **PI-CO-03** (drop the `co0007-audit-2.md` reference) is in: there are no `audit-2` hits.
- **PI-CO-01** (add `references/connections/_index.md` to a start-protocol read list) was **not** applied as proposed. v10_14 has no start-protocol read list; `<reference_files>` (`:45-55`) does not name `_index.md`. It is now also moot: `scripts/validate_cross_refs.py:7` resolves CON-IDs "via SQLite connections table (was: _index.md)". The decision row records no application.

**(4) Outdated passages.** `:79` and `:132` `workplan/workplan-co0007-v3.md`, now `workplan/_superseded/…`. `:26` "references/project-standards.md line 451": a line-number pointer, and line 451 no longer says that [UNVERIFIED in detail; line numbers drift by construction].

**(5) Hand-typed volatile facts.** "8K tokens" (`:33`). Trivial.

**(6) Contradictions.** Its status "PENDING" vs the v10.8+ supersession.

**(7) Sole record?** No.

**(8) Disposition. Archive** (or delete). It is superseded by v10.8 per its own companion's banner. No owner sign-off needed. Note: D-0117 and D-0128 remain ACTIVE with no "applied" follow-up. That status hygiene waits on a `decisions` verb.

---

## 10. governance/project-instructions-v10_14.md (217 lines)

**(1) Type.** A repo-side copy of the claude.ai project instructions (`:2` "V10.14 · Revised 2026-05-20"). Per CLAUDE.md §7, "the numerically highest … is live and legitimately lags doctrine". It is for the claude.ai surface (`:24` "Surface: claude.ai chat with Code Interpreter"). CLAUDE.md §7 also says "Don't run `scripts/bootstrap.sh` — PAT-gated, for the claude.ai surface".

**(2) Readers.**
- **`scripts/generate/context_map.py:220-221`** (glob `project-instructions-v*.md`, field `live_project_instructions`).
- `governance/retired-vocabulary.yaml:225-231,244-261,276-281` (the RV-003/RV-004 comments say v10_14 is deliberately *not* exempt).
- `CLAUDE.md:466-467`.
- `decisions/PI-update-needed.md:4,18`.
- `references/project-standards.md:656` (says rule #11(a) is superseded; "read this ledger, not the PI").
- The 7 stubs (`:8` each).
- DRs from 2026-05-23 and 2026-06-10 cite "PI v10.14 standing rule #…" (`decisions/DR-2026-05-23-pre-rehab-banner-cohort-definition.md:5,101`, `decisions/DR-2026-06-10-*.md:6`).

**(3) Stated vs actual. It is neither a faithful deployed snapshot nor current doctrine.**
- `retired-vocabulary.yaml:252-261` says it is "the DEPLOYED PI … deliberately NOT edited. The numbered PI files are snapshots, so correcting one in place breaks the convention". Yet agents have **edited it in place** at least three times: `git log --format='%h %ad %s' --date=short -- governance/project-instructions-v10_14.md` shows commits on 2026-10-16, 10-21, 11-06 (`410e678`: `workplan-orchestrator` → `run-pipeline`, `:60`) and 11-26 (`183a6d6`: workplan path at `:112`). So the repo copy no longer equals what the owner pasted in May (per `decisions/PI-update-needed.md:3`, "v10.14 (deployed by owner)"), and nothing says whether the owner re-pasted it.
- `references/project-standards.md:656` (rule 0) says to read the ledger, not the PI.

**(4) Outdated or superseded passages.** Verified against the tree and DB with `ls` and `sqlite_master`:
- `:3` "Preferences: `userPreferences-v6.3.md`": in neither the repo nor `_archived/`. `:100` says "they live in `userPreferences-v6.1.md`" and `:162` says "Per `userPreferences-v6.2.md`". Three preference versions inside one file.
- `:24` surface "claude.ai chat with Code Interpreter" vs the Claude Code workflow CLAUDE.md governs (rules 9 and 10, harness hooks).
- `:52,54` `references/bpc-reasoning/`, `references/keyword-compendiums/`: missing.
- `:64-66` skills `progressive-measurement`, `reasoning-doc-citations`: missing from `skills/`. `:71` `scripts/validate_bpc.py`: missing.
- `:80-81` `<hooks_status>`: ".github/workflows/audit.yml — 3 blocking checks". `audit.yml` was retired 2026-08-01 (RV-003). `ci.yml` "6 jobs … db_integrity (35 checks)" is a hand count; the registry is now the inventory (CLAUDE.md §8 "Adding a check means editing `governance/check-registry.yaml`"). `grep -c 'audit.yml' governance/project-instructions-v10_14.md` gives 5, the residue RV-003 reports.
- `:84-85` `scripts/audit/pmp_audit.py`, `reasoning_doc_citations_audit.py`: missing.
- `:112` rule #6, "Operative plan: `audits/bpc-rewrite-workplan-2026-05-11.md`": the file is missing. The live answer is DR-2026-08-19 (CLAUDE.md §9).
- `:104` rule #2, "Sonnet does NOT write … only Opus". Superseded by CLAUDE.md §6 "Opus-class-or-above floor (DR-2026-06-10; owner 2026-07-25: Fable included)". `best_practice_synthesis` / BPC fields are retired.
- `:114,148` rule #6/#10 predicate `verification_status ∈ {VERIFIED, UNVERIFIED-1}`: `UNVERIFIED-1` is retired (RV-012). The live CHECK is `('VERIFIED','UNVERIFIED')`, so the predicate as written matches only `VERIFIED`. `UNVERIFIED-CLOSED` and `CLOSED-DELETED` (`:148`, `:102` rule #1 "mark `CLOSED-DELETED`") are not in the vocabulary.
- `:124-130` rule #8 PMP requires writes to `spec_value_probes` and `items.pmp_*`. Both were dropped by migration 107 (`scripts/migrations/107_drop_item_layer_cluster.sql:40,80`).
- `:132-146` rule #9, the 9-step rule over "BPC reasoning documents" and "≥3 jurisdictions": the BPC layer is frozen, and `scripts/validate_reasoning.py` is missing.
- `:106` rule #3 "item codes … toc-editor … Change Order": the item layer is gone (CLAUDE.md §7).
- `:162-174` rule #11: (a) is marked superseded in place. The CI bullets still name `audit.yml` jobs `attestation_schema`, `attestation_evidence` and `attestation_verdict`, which now live in `check-registry.yaml` (`attestation_verdict` at `:799`). "doctrine-SHA token validation (Level 4 blocking from day one)" is abolished (`project-standards.md:650-656`).
- `:208-216` commit convention: consistent with CLAUDE.md rule 1.

**(5) Hand-typed volatile facts.** `:80` "6 jobs", "35 checks"; `:81` "3 blocking checks"; `:144` "19 languages × 46 jurisdictions"; `:112` "~43 sessions".

**(6) Contradictions.**
- With CLAUDE.md §6 (synthesis floor), §7 (item layer gone; `audit.yml` gone) and §9 ("What to do now" = DR-2026-08-19, not the BPC-rewrite workplan).
- With the live schema (dropped tables; retired vocabulary).
- With `retired-vocabulary.yaml` (the "never edited" claim vs the edit history).
- With itself (three preference versions).

**(7) Sole record?** Possibly of three things: the claude.ai-surface rules (`<bootstrap>`, PAT handling, `<override_clauses>`), the terminology block (DD, RFO, "Lowest-barrier code") and rule #4 (research-log CHECK/LOG). "Lowest-barrier code" has no other live home (`git grep -n -i 'lowest-barrier' -- governance references/project-standards.md skills` returns only the PI). Whether the definition is still wanted is an owner question. Its doctrine content is otherwise superseded.

**(8) Disposition. Owner decision required (trajectory and surface).** Options:
- (a) If the claude.ai surface is retired, archive v10_14, delete the stubs, drop the `live_project_instructions` field from `context_map.py` and the PI bullet from CLAUDE.md §7, and fix RV-003/RV-004 comments.
- (b) If the surface is still used, author a v10_15 that points at CLAUDE.md and the ledger instead of restating rules (the owner pastes it), and archive v10_14.

Do not keep editing v10_14 in place. That contradicts the convention recorded in `retired-vocabulary.yaml:252-261`.

---

## 11. governance/userPreferences-v6.2-deltas.md (66 lines)

**(1) Type.** An instructions copy, as deltas (`:3` "repo-side reference copy. Live deployment: paste into claude.ai project settings"). It adds `<adherence_logging>` (the `[ADHERENCE-LOG]` block format, the verdicts CLEAN / DEVIATION-LOGGED / NON-COMPLIANT / REVERT, and the falsifiability anchors).

**(2) Readers.**
- **`governance/pipeline-contract.yaml:344`**: cross_stage `adherence-log` has `references: 'PI rule #11; userPreferences-v6.2-deltas.md <adherence_logging>'` and `check: scripts/audit/adherence_log_audit.py`. A move or deletion needs this `references:` repointed. `scripts/audit/pipeline_contract_audit.py` does not resolve `references:` strings as paths (`grep -n references scripts/audit/pipeline_contract_audit.py` shows only selftest fixtures), so no check breaks. The pointer is prose.
- `governance/project-instructions-v10_14.md:162`, which names `userPreferences-v6.2.md`, not this file.

**(3) Stated vs actual.** Superseded by v6.3 (per PI v10_14 `:3`), which has no repo copy. Whether `<adherence_logging>` survived into v6.3 is [UNVERIFIED]; it is not in the repo. The verdict enum also lives in `schemas/attestation.schema.json` and `skills/integrity-protocol_SKILL.md` (`git grep -l DEVIATION-LOGGED`). The `[ADHERENCE-LOG — stage N]` *chat block format* lives only here and in `pipeline-contract.yaml:342-343`.

**(4) Outdated passages.** `:52` (commits) "per PI standing rule" is fine. `:23` "between `<audit_trail>` and `<token_reporting>`" are claude.ai-preference anchors not visible in the repo. `:60-66` deployment steps are claude.ai-only.

**(5) Hand-typed volatile facts.** "≤10 lines", "≥20 chars", "≥30 chars" are format rules, not volatile facts.

**(6) Contradictions.** File name v6.2 vs the PI's v6.3 and v6.1 mentions.

**(7) Sole record?** **Yes, partly.** It is the only repo text of the `<adherence_logging>` stage-block format that `pipeline-contract.yaml:342-344` cites as the definition of a cross-stage criterion. Deleting it without moving that text orphans a contract criterion's reference.

**(8) Disposition. Merge.** Move the `<adherence_logging>` definition into `skills/integrity-protocol_SKILL.md` or the pipeline-contract criterion itself, repoint `pipeline-contract.yaml:344`, then delete or archive this file. **Owner question:** is per-stage `[ADHERENCE-LOG]` emission still required in Claude Code sessions, or only the attestation JSON (CLAUDE.md rule 2)? If the latter, the criterion itself should be retired, not repointed.

---

## 12–18. The seven stubs: governance/project-instructions-v10_7.md … v10_13.md (9 lines each)

**(1) Type.** Redirect stubs. Each reads "ARCHIVED (moved) … now lives at `_archived/governance/project-instructions-v10_N.md` … The current, live Project Instructions are `governance/project-instructions-v10_14.md`." They were created 2026-07-21 under DR-2026-07-12 item 1 (`decisions/DR-2026-07-12-versioning-and-archive-consolidation.md:44` "Redirect stubs left at the seven old paths"). All seven archived originals exist (`ls _archived/governance/ | grep project-instr`).

**(2) Readers.**
- **`scripts/generate/context_map.py:220-221`**: `sorted(p.name for p in (REPO/"governance").glob("project-instructions-v*.md"))[-1:]`. This is a **plain lexical sort**, so `v10_9` sorts after `v10_14`. **Live defect:** `governance/context-map.yaml:104-105` currently records `live_project_instructions: - project-instructions-v10_9.md`, which is a stub. CLAUDE.md §7 warns "plain `sort` picks the wrong one", and the generator does exactly that. The stubs cause the bug.
- **`governance/retired-vocabulary.yaml:236-242`** (RV-003 `exempt_paths`) and **`:283-289`** (RV-004 `exempt_paths`): 14 entries. The stubs contain neither token (`grep -c audit.yml governance/project-instructions-v10_7.md` gives 0), so these exemptions **already exempt nothing**.
- `governance/context-map.yaml:105` (generated).
- Prose (frozen records; not callers that break): `decisions/DR-2026-07-12-versioning-and-archive-consolidation.md:7,14,44`, `decisions/PI-update-needed.md:15-17`, `decisions/DR-2026-05-13-evidence-verification-methodology.md:212`, `workplan/_superseded/pi-revision-co-paste-ready.md:3`, `workplan/_superseded/pi-update-co0008.md`, `workplan/adherence-attestation-build-2026-05-17.md`, `workplan/consolidation-execution-plan-2026-07-21.md`, and many `transcripts/`.
- No `.claude`, skill, test or workflow reader. `scripts/validate_cross_refs.py` does not scan `governance/`. No check enforces that a cited path exists in `decisions/` or `workplan/` prose. Rule-4 note: the CLAUDE.md §7 PI bullet's command `ls governance/project-instructions-v*.md | sort -V | tail -1` still works with only v10_14 present.

**(3) Stated vs actual.** They do what they say. The only mechanical consumer they serve produces a wrong answer because of them.

**(4)–(6).** No volatile facts. Contradiction: their existence makes `context_map.py` contradict CLAUDE.md §7.

**(7) Sole record?** No. The originals are in `_archived/governance/`, and git history has the moves.

**(8) Disposition. Delete all seven.** Rationale: rule 8, "deleting is as cheap as adding"; the content is in `_archived/`; and the frozen prose that cites the old paths can follow `_archived/` by name. DR-2026-07-12's "redirect stub" policy (`:26` item 4) was ratified for *handoffs*. For PI it was an execution choice (A1, `:44`), not a ruling, so a commit note suffices. [Flag: if the auditor reads A1 as ratified, a one-line owner nod is needed.]

**Exactly what deleting the seven stubs requires:**
1. **`governance/retired-vocabulary.yaml`**: remove the 14 `exempt_paths` lines (RV-003 `:236-242`, RV-004 `:283-289`). Otherwise `retired_vocabulary_audit.py`'s `dead_exemptions()` reports 14 dead exemptions and the advisory `retired_vocabulary` check goes red. Also rewrite the comment blocks at `:230-235` and `:277-282` ("Historical PI snapshots … When a v10_15 ships, add v10_14 to this list"), which describe the stub list.
2. **`governance/context-map.yaml`**: regenerate with `python3 scripts/generate/context_map.py` (never hand-edit; `:1` "GENERATED … Do not edit"). Otherwise the advisory `context_map_fresh` (`check-registry.yaml:1303-1317`) goes red, because the fresh generation will then say `project-instructions-v10_14.md`, which is correct.
3. **`scripts/generate/context_map.py:220-221`**: no edit is *required*, since with one file left the lexical sort is harmless. **Recommended anyway:** fix it to a version-aware sort, or delete the `live_project_instructions` field if v10_14 is also retired (file 10 option a). Otherwise the bug returns when v10_15 ships beside v10_14.
4. **No other check or code** needs an edit. Checked: `git grep -n project-instructions -- scripts schemas .github .claude skills tests` returns only `context_map.py:221` (and the immutable `057_baseline` INSERT text).
5. CLAUDE.md §7 PI bullet: no edit required.

---

## Cross-file conflicts seen from this group

1. **Ratified but unapplied change order.** D-0140 was ratified 2026-10-29 (`project-standards.md:4735,4763`). `repo-strategy.md` is unamended, `repo-strategy-revision-co.md` still says PROPOSED, and the DB row says PROPOSED. Three homes disagree. The ledger is the live one (rule 0).
2. **The PI is said to be "never edited in place" yet is edited in place.** `retired-vocabulary.yaml:252-261` vs the git log of `project-instructions-v10_14.md` (commits 410e678, 183a6d6 and others). CLAUDE.md §7 says the PI "legitimately lags doctrine", while agents keep partially un-lagging it.
3. **`context_map.py` uses a plain sort; CLAUDE.md §7 forbids it.** The generated `context-map.yaml:105` names a stub (`v10_9`) as the live PI.
4. **Write path.** `migration-based-writes-adopted…:33-38,67-71` ("db.py DEPRECATED"; hand SQL example) vs CLAUDE.md §4 (db.py is the sanctioned writer; no hand SQL). Its "six tables" is also false vs `migration_reproducibility.py:51` (derived over every table).
5. **Branch and push model.** `repo-strategy.md:36,50` and `repo-strategy-revision-co.md:65` (direct push, branch protection disabled) vs CLAUDE.md rules 9 and 10 (PR workflow). The ledger contradicts itself on this point (`project-standards.md:431,474` "branch protection … required" vs `:478` "DISABLED during Phase A").
6. **Synthesis model floor.** PI v10_14 rule #2 ("only Opus") vs CLAUDE.md §6 and `pipeline-operations.md:57` ("Opus-class-or-above, Fable included"). `pipeline-operations.md` cites PI rule #2 as the authority for a rule the PI does not state.
7. **Five-operation table.** `pipeline-operations.md:28` row 5 vs the pipeline-contract `stages:` (synthesis ≠ specification). Adjudication item 68 is owed, with no task.
8. **Preferences version.** PI v10_14 names v6.3 (`:3`), v6.1 (`:100`) and v6.2 (`:162`). The repo holds only v6.2 deltas, and `pipeline-contract.yaml:344` cites them.
9. **Stale CANONICAL statuses.** `migration-survival.md` CANONICAL (D-0120 ACTIVE) governs a "Stage C" overtaken by the 2026-08-12 clearance and the DR-2026-08-19 restart. Nothing marks it dormant.
10. **Retired-vocabulary exemptions coupled to this group.** RV-008 (`repo-strategy-revision-co.md`), RV-012..016 (`migration-survival.md`) and RV-003/004 (the 7 stubs). Any move in this group must edit `retired-vocabulary.yaml` in the same change. Out-of-group, noticed in passing: RV-012 exempts `skills/reasoning-doc-citations_SKILL.md` (`retired-vocabulary.yaml:420`), which does not exist, so it is already a dead exemption.
11. **The "mining unqualified" rule** (`pipeline-operations.md:12`, PROPOSED) vs live columns `gaps.mining_addressability`, `search_executions.mining_direction` and `search_executions.mined_ref_id`.

## Questions only the owner can answer

1. **ACTION (12), repo strategy.** Give the word to apply D-0140's §3.1–3.4 to `governance/repo-strategy.md` (with `data/guidebook.db` and `scripts/migrations/` substituted), then archive the change order? And should the direct-push / branch-protection-disabled sentences survive, given the PR workflow in CLAUDE.md rules 9 and 10?
2. **Is the claude.ai project surface still in use?** If not, PI v10_14, the bootstrap, the userPreferences deltas, `decisions/PI-update-needed.md` and the CLAUDE.md §7 PI bullet can all be retired. If yes, will you paste a v10_15 that points at CLAUDE.md and the ledger rather than restating rules (current v10_14 rules #2, #6, #8, #9 and #10 contradict live doctrine and schema)?
3. **Adherence logging.** Is the per-stage `[ADHERENCE-LOG]` block still required, or only the attestation JSON (CLAUDE.md rule 2)? This decides whether `pipeline-contract.yaml:342-344` is repointed or retired, and with it the fate of `userPreferences-v6.2-deltas.md`.
4. **`migration-survival.md` (D-0116, D-0120, CANONICAL).** May it be marked retired, overtaken by the 2026-08-12 clearance and the DR-2026-08-19 restart, and archived?
5. **`pipeline-operations.md`.** Is the "no unqualified 'mining'" naming rule doctrine? If yes, three live columns violate it. If no, delete the sentence. Also: the PROPOSED status, ratify or fold its definitions into the pipeline contract?
6. **DR-2026-07-12 A1 redirect stubs.** Do you count A1 as binding for PI files, or may the seven stubs be deleted on evidence (rule 8)?
