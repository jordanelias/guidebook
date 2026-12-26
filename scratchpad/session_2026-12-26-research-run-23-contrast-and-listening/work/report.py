import json,sys
best=''
def walk(o):
    global best
    if isinstance(o,str):
        if 'json adversarial-findings' in o and '## What held' in o and len(o)>len(best): best=o
    elif isinstance(o,dict): [walk(v) for v in o.values()]
    elif isinstance(o,list): [walk(v) for v in o]
for l in open(sys.argv[1],encoding='utf8'): walk(json.loads(l))
S=open('scratchpad/CURRENT').read().strip(); open(f'scratchpad/{S}/critic-report.md','w').write(best); print(len(best))
