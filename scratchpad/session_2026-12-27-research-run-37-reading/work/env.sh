export GUIDEBOOK_DB_PATH=/tmp/claude-0/s/706230114446/scratchpad/g.db S=session_2026-12-27-research-run-37-reading W=scratchpad/session_2026-12-27-research-run-37-reading/work Q=/tmp/claude-0/s/706230114446/scratchpad
emit() { python3 scripts/research/emit_batch_sql.py --scratch $GUIDEBOOK_DB_PATH --canonical data/guidebook.db --out $Q/$1.sql | tail -2 >&2; python3 scripts/emit_data_migration.py --session $S.md --summary "$2" --input $Q/$1.sql | tail -1; }
CO="Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Ub36iNmmyYVny7S99ZmpPz"
T=transcripts/harness_4b0c4587/subagents/2026-12-27T02-19-22_adversarial_a090b69a.jsonl
