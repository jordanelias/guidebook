export GUIDEBOOK_DB_PATH=/tmp/claude-0/s/509861661608/scratchpad/run22.db S=session_2026-12-26-research-run-22-reading W=scratchpad/session_2026-12-26-research-run-22-reading/work Q=/tmp/claude-0/s/509861661608/scratchpad
emit() { python3 scripts/research/emit_batch_sql.py --scratch $GUIDEBOOK_DB_PATH --canonical data/guidebook.db --out $Q/$1.sql | tail -2 >&2; python3 scripts/emit_data_migration.py --session $S.md --summary "$2" --input $Q/$1.sql | tail -1; }
CO="Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Ub36iPAWhtufdCp4uS5muq"
