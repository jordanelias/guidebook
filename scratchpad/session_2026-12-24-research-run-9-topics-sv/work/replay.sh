# Builds the scratch copy again from the canonical database and this folder.
cp data/guidebook.db $GUIDEBOOK_DB_PATH; rm -f $W/*_ids.json scratchpad/$S/spot-repairs.jsonl; . $W/replay_searches.sh | grep -E 'fails|exec_id'
for f in sources terms scans load_rows post; do python3 $W/$f.py | grep -v '^{' ; done
