# commit.sh "message": stages this run's files, lists them with sizes, checks addresses, commits and pushes
cd /home/user/guidebook && . scratchpad/$(cat scratchpad/CURRENT)/work/env.sh; D=retrieval-log/$S
git add scratchpad/$S scripts/migrations data/guidebook.db $D/*.json $D/manifest.jsonl $D/*-full-text.txt $D/320c52fd418334c7.html $D/e3b0c44298fc1c14.txt 2>&1 | tail -2; for f in sessions/$S.md attestations/sessions_$S.json; do [ -f $f ] && git add $f; done; [ -n "$T" ] && git add transcripts
git diff --cached --name-only | while read f; do [ -f "$f" ] && stat -c '%s %n' "$f"; done | sort -rn | head -${N:-12}; git diff --cached --name-only | wc -l
python3 scripts/audit/personal_address_audit.py --base origin/main | tail -3 || exit 1
git commit -qm "governance: $1 [$(date -u '+%Y-%m-%d %H:%M')]

$CO" && git push -q -u origin HEAD 2>&1 | tail -2; git status --short | head -5; git log --oneline | head -1
