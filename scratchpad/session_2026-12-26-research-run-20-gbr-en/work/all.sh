. scratchpad/$(cat scratchpad/CURRENT)/work/env.sh
bash $W/searches.sh | grep fails; python3 $W/cands.py; python3 $W/scans.py
for f in A B C D E; do python3 $W/load.py $f REF-01018 | cut -c1-600; done
