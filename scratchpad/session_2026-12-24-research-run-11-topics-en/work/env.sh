export GUIDEBOOK_DB_PATH=/tmp/claude-0/s/320780702313/scratchpad/g.db S=$(cat scratchpad/CURRENT); export W=scratchpad/$S/work
P() { python3 scripts/db.py log-search --session $S --language EN --engine WebSearch --depth-method scoping "$@" | tail -c 300; }
