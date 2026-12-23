"""Close the backfilled problems that need no repair, as judged in triage.json (key of the problem -> status, kind, reference).
Duplicates are closed first, while their originals are still open. Usage: triage.py SESSION TRIAGE FIX_COMMIT"""
import json,sys
sys.path.insert(0,'scripts'); import db
S,T,P=sys.argv[1],json.load(open(sys.argv[2])),sys.argv[3]
with db.connect(readonly=True) as c: G={k:g for k,g in c.execute('select issue_key,gap_id from gap_occurrences order by occurrence_id desc')}
n={}
for want in ('duplicate','commit','reason'):
    for k,(status,kind,ref) in T.items():
        if kind!=want: continue
        ref=P if ref=='PR285' else G.get(ref,ref) if kind=='duplicate' else ref
        db.close_gap(G[k],status,ref,S,resolution_kind=kind); n[status]=n.get(status,0)+1
print(n)
