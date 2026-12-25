Q=/tmp/claude-0/s/296359638485/scratchpad
export GUIDEBOOK_DB_PATH=$Q/guidebook.db S=$(cat scratchpad/CURRENT); export W=scratchpad/$S/work
emit() { python3 scripts/research/emit_batch_sql.py --scratch $GUIDEBOOK_DB_PATH --canonical data/guidebook.db --out $Q/$1.sql | tail -2 >&2; python3 scripts/emit_data_migration.py --session $S.md --summary "$2" --input $Q/$1.sql | tail -1; }
CO="Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Ub36iP8rjcV2Qb31LPcshU"
