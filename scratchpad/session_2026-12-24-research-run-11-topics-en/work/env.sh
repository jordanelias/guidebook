export GUIDEBOOK_DB_PATH=/tmp/claude-0/s/320780702313/scratchpad/g.db S=$(cat scratchpad/CURRENT); export W=scratchpad/$S/work
P() { python3 scripts/db.py log-search --session $S --language EN --engine WebSearch --depth-method scoping "$@" | tail -c 300; }
emit() { python3 scripts/research/emit_batch_sql.py --scratch $GUIDEBOOK_DB_PATH --canonical data/guidebook.db --out $Q/$1.sql | tail -2 >&2; python3 scripts/emit_data_migration.py --session $S.md --summary "$2" --input $Q/$1.sql | tail -1; }
Q=/tmp/claude-0/s/320780702313/scratchpad
CO="Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Ub36iNCjchgfA54ihnmE4F"
