# load.sh DB BACKFILL_DIR SESSION : every session folder in date order, then the converted hand-fix logs
export GUIDEBOOK_DB_PATH=$1
for f in $(ls -d scratchpad/session_*/refusals.jsonl scratchpad/session_*/issues.jsonl 2>/dev/null | xargs -n1 dirname | sort -u) $(ls -d $2/session_*); do
  python3 scripts/db.py load-issues --folder $f --session $3 | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['session'],d['occurrences_added'],len(d['gaps_opened']),d['handfixes_added'],d['read'],len(d['problems']))"
done
