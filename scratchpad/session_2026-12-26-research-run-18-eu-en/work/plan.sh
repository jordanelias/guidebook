export GUIDEBOOK_DB_PATH=/tmp/claude-0/s/045808152633/scratchpad/guidebook.db
P() { local s=$1 k=$2; shift 2; python3 scripts/db.py log-search --session $(cat scratchpad/CURRENT) --language EN --jurisdiction EU --engine WebSearch --depth-method scoping --slug $s --target-evidence-type $k "$@" | tail -c 80; }
JM=jurisdiction-matrix-accessibility-standards
