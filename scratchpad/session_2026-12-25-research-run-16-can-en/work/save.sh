# Copies the transcripts, masks them, and stages this session's records. The mask runs last before staging.
cd /home/user/guidebook; S=$(cat scratchpad/CURRENT); python3 scripts/preserve_transcripts.py >/dev/null; python3 scratchpad/$S/work/mask.py | grep -v "invalid 0"
git add transcripts/harness_b6d416ad* scratchpad/$S retrieval-log/$S/*.json retrieval-log/$S/*.txt retrieval-log/$S/*.png retrieval-log/$S/manifest.jsonl
