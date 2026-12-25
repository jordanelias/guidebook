#!/bin/bash
# Writes the whole run again on a fresh scratch copy of the database, in order.
cd /home/user/guidebook; . scratchpad/$(cat scratchpad/CURRENT)/work/env.sh
cp data/guidebook.db "$GUIDEBOOK_DB_PATH"; rm -f "${W:?}"/{search,source,term,scan,row,post}_ids.json
python3 $W/searches.py | grep fails | sort | uniq -c | tail -2; for f in sources terms scans load_rows post export; do python3 $W/$f.py | cut -c1-500; done
