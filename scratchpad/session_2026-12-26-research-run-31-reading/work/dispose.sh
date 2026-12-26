# Every refusal kept in this session's register that is not yet disposed: the corrected call succeeded, save the text tool's.
. scratchpad/$(cat scratchpad/CURRENT)/work/env.sh
python3 scripts/audit/refusal_register.py list --session $S | grep UNDISPOSED | grep -E '^[0-9a-f]{32}' | while read k v rest; do
 if [ "$v" = full_text ]; then python3 scripts/audit/refusal_register.py dispose --session $S --id $k --as waived --reason "The tool takes no page range; the text of the cut was derived with its own function and logged (issue full-text-takes-no-page-range)"
 else python3 scripts/audit/refusal_register.py dispose --session $S --id $k --as retried; fi; done | tail -2
python3 scripts/audit/refusal_register.py classes --session $S | tail -14 | cut -c1-260
