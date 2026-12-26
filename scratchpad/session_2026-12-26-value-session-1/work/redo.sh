. scratchpad/session_2026-12-26-value-session-1/work/env.sh
cp $Q/before_values.db $GUIDEBOOK_DB_PATH; rm -f $W/d7_ids.json $W/d8_ids.json $W/gates_ids.json
python3 $W/d6.py; python3 $W/d7.py; python3 $W/d8.py; python3 $W/verify.py read_D8; python3 $W/values.py
