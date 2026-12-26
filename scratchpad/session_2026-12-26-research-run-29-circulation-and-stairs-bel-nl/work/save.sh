# Stages the session's records without any retrieved file over 500 kB, then lists what is staged with its size, largest first.
cd /home/user/guidebook; S=$(cat scratchpad/CURRENT); python3 scripts/preserve_transcripts.py >/dev/null; python3 scratchpad/$S/work/mask.py | grep -v "invalid 0"
[ -d retrieval-log/$S ] && find retrieval-log/$S -type f -size +500k | while read f; do grep -qxF "/$f" .git/info/exclude || echo "/$f" >> .git/info/exclude; done
git add transcripts/harness_4f4e88a6* scratchpad/$S; [ -d retrieval-log/$S ] && git add retrieval-log/$S
git diff --cached --name-only -z | xargs -0 -r stat -c '%s %n' 2>/dev/null | sort -rn | head -${1:-25}
