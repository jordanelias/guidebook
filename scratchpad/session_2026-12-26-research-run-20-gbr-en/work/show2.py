"""Faults by kind: settings (row, corrected text), the others, the missing."""
import json,sys,os
W=os.path.dirname(os.path.abspath(__file__)); k=sys.argv[1]
for n in sys.argv[2:]:
    if not os.path.exists(f'{W}/{n}_out.json'): print('NONE',n); continue
    d=json.load(open(f'{W}/{n}_out.json')); q={x['id']:x for x in json.load(open(f'{W}/{n}.json'))['rows']}
    if set(q)!={x['id'] for x in d['rows']}: print('IDS',n)
    if k=='m':
        print('##',n)
        for m in d['missing']: print('-',m['clause'],'p',m['page'],'|',m['quote'][:260],'|',m['what'][:170])
    for x in d['rows']:
        for f in x.get('faults') or []:
            if k=='s' and f['field']=='setting': print(x['id'],'|',str(f['correct'])[:330])
            if k=='o' and f['field']!='setting': print(x['id'],f['field'],'|',q[x['id']]['subject'],'|',q[x['id']]['claimed_value'][:60],'|',f['problem'][:260],'=>',str(f['correct'])[:260])
