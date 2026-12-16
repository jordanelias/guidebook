# Pipeline stress test and IO trace — session_2026-12-15-code-efficiency-review

All runs on a scratch copy of the repository (`git archive HEAD`, fresh `git init`) and scratch copies of
the database. Canonical `data/guidebook.db` sha256 prefix `a8a99c79d294f0b3` before and after every step.
Scripts: `/tmp/claude-0/s/164524295602/scratchpad/stress/` (not committed; regenerate from this description).

## 1. IO trace (sitecustomize audit hook: open, sqlite3.connect, subprocess, socket, os/shutil file ops)
- `run_checks.py --all`: 166,154 events. Sockets 0. Reads outside the repo, /tmp and the standard library: none.
- Working tree afterwards: `git status` clean apart from `__pycache__` and the gitignored `data/audit_graph.db`
  (graph_audit's throwaway). Every read-write sqlite connect went to a `/tmp` scratch copy, except two.
- Two tests opened the canonical database read-write: `test_db_integrity.py` and `test_directness_2_2.py`.
  `readonly_db_open_audit` reported 37 of 37 read-only because it drops a whole file from scope once the file
  writes SQL anywhere (its own comment states this). FIXED: both now open `mode=ro` (commit 34c41c6).
- `db.py` fuzz (below): no file written outside the database, no socket.
- Residual: `test_directness_2_2.py` defaults `GUIDEBOOK_DB_PATH` to `/tmp/work14.db`; unset, its live smoke
  assertion is skipped (40 of 41 assertions examined). The registry runs it with the variable set.

## 2. Gate mutation test (14 planted defects, one scratch database each; 12 DB-reading checks per defect)
Baseline reds (unmutated): verified_scan_integrity, metadata_integrity, code_value_identity (pre-existing);
adversarial_pass_audit exits 2 for lack of `--session` (my invocation, ignore).
| defect | caught by |
|---|---|
| tier=9 | test_db_integrity; deep only (not the count check) |
| source deleted, authors orphaned (FK off) | test_db_integrity, both reproducibility checks |
| English gloss in `claimed_unit` | **deep reproducibility only** — no integrity check reads it |
| 8 sources flipped to VERIFIED with no trail | test_db_integrity |
| ledger `content_sha` tampered | **deep only** |
| search execution deleted | reproducibility (counts), deep; not test_db_integrity |
| correction appended to a note | **deep only** |
| duplicate DOI | test_db_integrity |
| retired determination un-retired | test_db_integrity |
| row deleted from `base_units` | reproducibility, deep |
| `pub_title` rewritten | **deep only** |
| hand-typed determination value, `derivation_sha='0000'` | **deep only** (validate_evidence_state green) |
| extraction pointing at a ref_id that does not exist (FK off) | test_db_integrity |
| `pub_title` NULL | test_db_integrity |
Reading: an UPDATE that leaves counts unchanged is invisible to every blocking gate. Only
`migration_reproducibility_deep`, which is advisory, sees it (CLAUDE.md rule 3 says as much). Rule 2 (English
into `claimed_unit`) and "no model types a value" have no gate of their own.

## 3. Migration chain
- `migrate_db.py --rebuild`: rc 0; `migration_reproducibility` PASS (65 rows examined).
- Idempotence: applying the runner twice to a rebuilt database applied 0 migrations the second time; every
  table hash identical before and after.
- Write path end to end: three `add-source` rows in a scratch copy, `emit_batch_sql` (6 inserts), `emit_data_migration`,
  `migrate_db` onto a canonical copy: row sets identical to the scratch result for `evidence_sources` and
  `evidence_source_authors`; second application a no-op. The ledger row carries `applied_by_session` NULL
  (`emit_data_migration --session` does not reach it; `migrate_db --session` does).
- Concurrency: eight simultaneous `add-source` writers on one database. Two committed (REF-01087, REF-01088);
  six were refused with "REFUSING: REF-0108x already exists. R9: cross-file the existing ref_id". No duplicate,
  `integrity_check` ok, `foreign_key_check` empty. The refusal text is wrong for a race (the id was computed
  before the other writer committed); the data is safe. Workflow is single-writer, so low priority.

## 4. Boundary-input fuzz: every one of the 99 `db.py` verbs, 12 values each, required arguments only (1,188 cases)
Values: empty, blank, 70,000 characters, SQL metacharacters, NUL, non-ASCII, -1, 0, 13 digits, NULL, a path, a
delimited list. No timeouts. Exit codes: 992 refusals, 36 argparse, 160 accepted.
- Crash (traceback instead of a named refusal): `add-locator` with no locator field raises a bare
  `sqlite3.IntegrityError` from the table's CHECK. Data is safe (the CHECK holds); the message is not a refusal.
- Accepted junk (rows written): `add-gap` accepts an empty or blank `--description` (reproduced: GAP-433 with
  description ''); `register-root`, `update-code-lead`, `amend-search`, `adjudicate-term` and others accept
  70,000-character and path-shaped text (no length bound).
- `--session` shape is not validated by most writers. `dbcore.is_session_stem` is called only by `close-gap` and one
  other writer. Reproduced: `amend-search --session '../../etc/passwd'` stored that string in
  `updated_by_session`; `update-code-lead --session 'x y z'` likewise. CLAUDE.md section 7: a wrong form "scopes
  a gate to nothing and it passes green". In the live database 58 rows already carry a non-stem session stamp
  (`data_migrations` 37, `adversarial_findings` 4, `base_quantity_kinds` 6, `base_units` 11); all four tables are
  written by migrations or by hand, not shown to be CLI-written.
