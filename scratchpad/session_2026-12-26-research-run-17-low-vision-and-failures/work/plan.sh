export GUIDEBOOK_DB_PATH=/tmp/claude-0/s/985100864692/scratchpad/scratch.db
P() { local s=$1 k=$2; shift 2; python3 scripts/db.py log-search --session $(cat scratchpad/CURRENT) --language EN --engine WebSearch --depth-method scoping --slug $s --target-evidence-type $k "$@" | tail -c 80; }
VI=visual-impairment-built-environment; FA=accessible-design-failures-poor-performance
