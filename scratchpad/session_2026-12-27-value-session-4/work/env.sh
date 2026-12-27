cd /home/user/guidebook
export GUIDEBOOK_DB_PATH=/tmp/claude-0/s/416976802154/scratchpad/s.db S=session_2026-12-27-value-session-4 W=scratchpad/session_2026-12-27-value-session-4/work Q=/tmp/claude-0/s/416976802154/scratchpad
emit() { python3 scripts/research/emit_batch_sql.py --scratch $GUIDEBOOK_DB_PATH --canonical data/guidebook.db --out $Q/$1.sql | tail -2 >&2; python3 scripts/emit_data_migration.py --session $S.md --summary "$2" --input $Q/$1.sql | tail -1; }
CO="Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Ub36iN9qkVmu8tQh4t1mvh"
