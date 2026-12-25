#!/bin/bash
# plan.sh is a function file: P SLUG KIND --query-text 'Q' --prior-expectation 'P' --dry-run
export GUIDEBOOK_DB_PATH=/tmp/claude-0/s/296359638485/scratchpad/guidebook.db
P() { local s=$1 k=$2; shift 2; python3 scripts/db.py log-search --session $(cat scratchpad/CURRENT) --language EN --jurisdiction CAN --engine WebSearch --depth-method scoping --slug $s --target-evidence-type $k "$@" | tail -c 60; }
