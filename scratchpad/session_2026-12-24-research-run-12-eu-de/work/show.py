import json,sys
W=sys.argv[1]
for n in sys.argv[2:]:
    d=json.load(open(f'{W}/review_part_{n}_out.json')); print('=== part',n,d['checked'])
    for f in d['faults']: print(f.get('id'),f.get('key'),f['field'],'|',f['problem'][:210],'=>',str(f['correct'])[:300])
    print('MISSING')
    for m in d['missing']: print(m['clause'],m['page'],'|',m['quote'][:150],'|',m['what'][:110])
