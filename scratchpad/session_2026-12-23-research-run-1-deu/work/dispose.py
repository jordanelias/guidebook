"""Dispose of this session's writer refusals: retried, parked on a gap, or waived. Run again after the migration for the parked ones."""
import json,subprocess
S='session_2026-12-23-research-run-1-deu';R='/home/user/guidebook/scratchpad/'+S+'/'
post=json.load(open(R+'work/post_ids.json'));gid=lambda k:post[k]['gap_id'];n={}
rs=[json.loads(l) for l in open(R+'refusals.jsonl')]
done={r['refusal_id'] for r in rs if 'sentence' not in r}
for r in rs:
    if 'sentence' not in r or r['refusal_id'] in done: continue
    s=r['sentence']
    if 'TERM-086 holds' in s: a=['parked','--gap-id',gid('gap alias')]
    elif "5 Minuten" in s: a=['parked','--gap-id',gid('gap units')]
    elif 'REF-00966' in s: a=['waived','--reason','The work is already held as lead REF-00966, so no second lead is written.']
    else: a=['retried']
    p=subprocess.run(['python3','scripts/audit/refusal_register.py','dispose','--session',S,'--id',r['refusal_id'],'--as',*a],capture_output=True,text=True)
    k=(a[0],p.returncode);n[k]=n.get(k,0)+1
    if p.returncode and n[k]==1: print((p.stderr or p.stdout)[-200:])
print(n)
