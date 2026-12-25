import json,sys
W=sys.argv[1]
for n in sys.argv[2:]:
    d=json.load(open(f'{W}/read_{n}_out.json')); q={x['id']:x for x in json.load(open(f'{W}/read_{n}.json'))}
    assert set(q)=={x['id'] for x in d['rows']}, 'ids'
    print('=== part',n,len(d['rows']),'ok',sum(x['ok'] is True for x in d['rows']))
    for x in d['rows']:
        for f in x.get('faults') or []: print(x['id'],f['field'],'|',f['problem'][:260],'=>',str(f['correct'])[:420])
        if x['ok'] is None: print(x['id'],'?',x.get('why'))
    print('MISSING')
    for m in d.get('missing',[]): print(m['clause'],m['page'],'|',m['quote'][:260],'|',m['what'][:150])
