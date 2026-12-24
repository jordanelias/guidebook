#!/bin/bash
# Rebuild this run's rows on a fresh scratch copy, in the order the work was done. GUIDEBOOK_DB_PATH must name the copy.
W=$(dirname "$0"); N=$(python3 -c "import sys;sys.path.insert(0,'$W');import rows;print(len(rows.X)-1)")
python3 $W/searches.py && python3 $W/sources.py && python3 $W/terms.py && python3 $W/scans.py && python3 $W/load_rows.py 0 $N && python3 $W/refile.py && python3 $W/load_rows.py && python3 $W/cand.py && python3 $W/post.py
