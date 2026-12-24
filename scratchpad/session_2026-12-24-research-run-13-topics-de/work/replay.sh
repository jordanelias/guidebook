#!/bin/bash
# Writes the whole run again on a fresh scratch copy of the database, in order. Files cleared: the loaders' own records of this folder and the hand-fix log they write.
cd /home/user/guidebook; . scratchpad/$(cat scratchpad/CURRENT)/work/env.sh
cp data/guidebook.db $GUIDEBOOK_DB_PATH; rm -f "${W:?}"/{search,source,term,scan,row,post,verify}_ids.json "${W:?}"/../spot-repairs.jsonl
python3 $W/searches.py && python3 $W/sources.py && python3 $W/terms.py && python3 $W/scans.py && python3 $W/load_rows.py && python3 $W/post.py
