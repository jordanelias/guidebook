# commit.sh "message": stages this run's files, lists them with sizes, checks addresses, commits and pushes. T=1 adds transcripts
cd /home/user/guidebook && . scratchpad/$(cat scratchpad/CURRENT)/work/env.sh; D=retrieval-log/$S; shopt -s nullglob
git add scratchpad/$S scripts/migrations data/guidebook.db; for f in $D/*.json $D/manifest.jsonl $D/*-full-text.txt sessions/$S.md attestations/sessions_$S.json $(cat $W/extra_files 2>/dev/null); do [ -f $f ] && git add $f; done; [ -n "$T" ] && git add transcripts
git diff --cached --name-only | while read f; do [ -f "$f" ] && stat -c '%s %n' "$f"; done | sort -rn | head -${N:-12}; git diff --cached --name-only | wc -l
python3 scripts/audit/personal_address_audit.py --base origin/main | tail -3; [ ${PIPESTATUS[0]} = 0 ] || exit 1
git commit -qm "governance: $1 [$(date -u '+%Y-%m-%d %H:%M')]

$CO" && git push -q -u origin HEAD 2>&1 | tail -2; git status --short | head -5; git log --oneline | head -1
