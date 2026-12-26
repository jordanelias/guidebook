import json,sys,os
W=os.path.dirname(os.path.abspath(__file__))
for n in sys.argv[1:]:
    d=json.load(open(f'{W}/{n}_out.json')); q={x['id']:x for x in json.load(open(f'{W}/{n}.json'))['rows']}
    assert set(q)=={x['id'] for x in d['rows']}, 'ids'
    print('=== part',n,len(d['rows']),'ok',sum(x['ok'] is True for x in d['rows']))
    for x in d['rows']:
        for f in x.get('faults') or []: print(x['id'],f['field'],'|',q[x['id']]['claimed_value'][:50],'|',f['problem'][:300],"=>",str(f["correct"])[:420])
        if x['ok'] is None: print(x['id'],'?',x.get('why'))
    print('MISSING')
    for m in d.get('missing',[]): print('-',m['clause'],m['page'],'|',m['quote'][:300],'|',m['what'][:200])
