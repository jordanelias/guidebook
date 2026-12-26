import json,subprocess,sys,os,re
sys.path.insert(0,'/tmp/claude-0/s/210257203485/scratchpad')
from ctx import txt
S='session_2026-12-26-directions-from-sources'; dry=sys.argv[1:]
n=lambda s:re.sub(r'[\s\u00ad-]+','',s.replace('’',"'"))
for d in json.load(open(f'scratchpad/{S}/directions.json')):
    if dry:
        T=n(''.join(txt(r[4:])[1] for r in {d['ref_id'],*re.findall(r'REF-\d+',d['rationale'])}))
        R=d['rationale'].replace('’','\u2019')
        for q in re.findall(r"(?<!\w)'(.+?)'(?=[ ;.,(])",R): print(d['parameter_id'],'ok ' if n(q) in T else 'MISSING',q[:70])
    r=subprocess.run(['python3','scripts/db.py','set-parameter-direction','--parameter-id',str(d['parameter_id']),'--direction',d['direction'],'--rationale',d['rationale'],'--ref-id',d['ref_id'],'--session',S,*dry],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stdout+r.stderr)
    print(d['parameter_id'],'written' if not dry else 'dry run ok')
