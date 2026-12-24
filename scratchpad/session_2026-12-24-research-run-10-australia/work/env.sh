export GUIDEBOOK_DB_PATH=/tmp/claude-0/s/481281223026/scratchpad/s.db S=$(cat scratchpad/CURRENT); export W=scratchpad/$S/work
P() { python3 scripts/db.py log-search --session $S --language EN --jurisdiction AUS --engine WebSearch --depth-method scoping "$@" | tail -c 300; }
