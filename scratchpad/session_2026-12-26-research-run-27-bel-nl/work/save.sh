cd /home/user/guidebook; S=$(cat scratchpad/CURRENT); python3 scripts/preserve_transcripts.py >/dev/null; python3 scratchpad/$S/work/mask.py | grep -v "invalid 0"
git add transcripts/harness_f443a764* scratchpad/$S retrieval-log/$S
