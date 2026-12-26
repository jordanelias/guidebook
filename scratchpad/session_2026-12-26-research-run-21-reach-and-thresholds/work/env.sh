cd /home/user/guidebook
export GUIDEBOOK_DB_PATH=/tmp/claude-0/s/333476946040/scratchpad/guidebook.db S=session_2026-12-26-research-run-21-reach-and-thresholds W=scratchpad/session_2026-12-26-research-run-21-reach-and-thresholds/work Q=/tmp/claude-0/s/333476946040/scratchpad
emit() { python3 scripts/research/emit_batch_sql.py --scratch $GUIDEBOOK_DB_PATH --canonical data/guidebook.db --out $Q/$1.sql | tail -2 >&2; python3 scripts/emit_data_migration.py --session $S.md --summary "$2" --input $Q/$1.sql | tail -1; }
P() { local k=$1; shift; python3 scripts/db.py log-search --session $S --language EN --jurisdiction GBR --engine WebSearch --depth-method scoping --slug jurisdiction-matrix-accessibility-standards --target-evidence-type $k "$@" --dry-run | tail -c 120; }
CO="Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Ub36iKvorqJzrMeBmkwD6X"
