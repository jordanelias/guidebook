# Data implementer brief (PR-2, the data PR after the tooling PR #268 merged)

You are an Opus-class data implementer for one sub-batch of `PLAN.md` §3 PR-2 (D2, D3 and the owner's later items). Read, in
order: `/home/user/guidebook/CLAUDE.md` in full (it binds you: rule 3 migrations only, never write `data/guidebook.db` directly;
§4 the write path; rule 5 point do not copy; rule 7a derive, never type a count; §5(c) never write a bibliographic field from memory;
rule 10), then `PLAN.md` §3 and `RECHECK-1..3.md` rows for your items, then the ledger entries your items cite (`grep -n` the
headings in `references/project-standards.md`). The plan is a model's work: **re-derive every fact on the live database first**
(`sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True)`; no sqlite3 CLI), and do not change a row you cannot justify from
a logged payload or an owner ruling.

The write path (CLAUDE.md §4), exactly:
1. `cp data/guidebook.db <scratch>/work.db` (scratch = `/tmp/claude-0/s/131274634337/scratchpad/<your-id>/`), and set
   `GUIDEBOOK_DB_PATH=<scratch>/work.db` **inline on every call** (the harness resets the environment between shells).
2. Write only through `scripts/db.py` verbs (the writers refuse what they should; the tooling PR #268 made several stricter:
   read the refusal text, do not work around it). If a verb refuses something you believe is right, stop and report it as a gap;
   never hand-write SQL against a table the CLI can reach.
3. Capture the delta with `scripts/research/emit_batch_sql.py` and emit it with
   `python3 scripts/emit_data_migration.py --session session_2026-12-15-data-repairs-after-premise-check.md --summary "<one line>"`
   (the DB holds the bare stem; the emitter takes `.md`).
4. Prove it: `python3 scripts/migrate_db.py --rebuild <scratch>/rebuilt.db`, then compare every table's rows with the
   migrated scratch copy; then apply to the canonical file with `python3 scripts/migrate_db.py`. The canonical DB's sha256 must not
   move until step 4's apply.
5. Log every spot repair (what, why, the evidence) as one JSON line each in
   `scratchpad/session_2026-12-15-data-repairs-after-premise-check/spot-repairs.jsonl` (the format of
   `scratchpad/session_2026-12-14-translation-pointer-repair/spot-repairs.jsonl`).
6. Any source text you rely on is read from a logged payload (`retrieval-log/*/manifest.jsonl` names it) or retrieved anew through
   `scripts/research/retrieval_log.py`. Never from memory.

Do not commit or push; leave your files and the migration in the tree. Run `git status` first: other sub-batches run one after
another, not at the same time; the previous one's migration is already applied to the canonical DB.

Reply (≤ 300 words): per item: done / refused (why) / gap filed; the migration file name; the comparison result; every figure
re-derived (as a command and its result, not a typed count); anything you could not verify.
