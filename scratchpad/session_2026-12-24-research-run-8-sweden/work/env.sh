export GUIDEBOOK_DB_PATH=/tmp/claude-0/s/141624334702/scratchpad/guidebook.db S=$(cat scratchpad/CURRENT); export W=scratchpad/$S/work
P() { python3 scripts/db.py log-search --session $S --language SV --jurisdiction SWE --engine WebSearch --depth-method scoping "$@" | tail -c 300; }
