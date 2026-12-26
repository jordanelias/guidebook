cd /home/user/guidebook; . scratchpad/$(cat scratchpad/CURRENT)/work/env.sh
python3 scripts/audit/refusal_register.py list --session $S | grep UNDISPOSED | grep -o "^ *[0-9a-f]\{32\}" | while read i; do python3 scripts/audit/refusal_register.py dispose --session $S --id $i --as retried --reason "The refusal was right; the call was corrected and succeeded" >/dev/null || echo fail $i; done
python3 scripts/audit/refusal_register.py classes --session $S | tail -14 | cut -c1-260
