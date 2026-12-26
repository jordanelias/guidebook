cd /home/user/guidebook; S=$(cat scratchpad/CURRENT); python3 scripts/preserve_transcripts.py >/dev/null; python3 scratchpad/$S/work/mask.py | grep -v "invalid 0"
git add transcripts/harness_49ba19c3* scratchpad/$S; git add $(ls retrieval-log/$S/*.json retrieval-log/$S/*.txt retrieval-log/$S/manifest.jsonl)
