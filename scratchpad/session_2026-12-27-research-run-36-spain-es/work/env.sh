export GUIDEBOOK_DB_PATH=/tmp/claude-0/s/454846901495/scratchpad/g.db S=session_2026-12-27-research-run-36-spain-es W=scratchpad/session_2026-12-27-research-run-36-spain-es/work Q=/tmp/claude-0/s/454846901495/scratchpad
emit() { python3 scripts/research/emit_batch_sql.py --scratch $GUIDEBOOK_DB_PATH --canonical data/guidebook.db --out $Q/$1.sql | tail -2 >&2; python3 scripts/emit_data_migration.py --session $S.md --summary "$2" --input $Q/$1.sql | tail -1; }
CO="Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Ub36iPpafqGa8V77Larrwt"
TT=transcripts/harness_58ef10fc/subagents/2026-12-27T00-28-36_other_a21982c8.jsonl
