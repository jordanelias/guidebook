"""Turn the four older hand-fix logs into the shape db.py load-issues reads. Before and after values are read by replaying
the committed migrations to the point before and after each repair, never typed. Usage: convert.py OUT_DIR"""
import json,re,sqlite3,sys,subprocess
from pathlib import Path
sys.path.insert(0,'scripts'); import migrate_db as m
OUT=Path(sys.argv[1])
A='session_2026-12-06-acoustics-research'; W='session_2026-12-07-visual-aids-wayfinding-spot-repair'
T='session_2026-12-14-translation-pointer-repair'; L='session_2026-12-16-lrv-repairs'
out={s:{'issues':{}, 'fixes':[]} for s in (A,W,T,L)}
def issue(s,key,ts,tool,msg): out[s]['issues'].setdefault(key,{'issue_key':key,'ts':ts,'session':s,'tool':tool,'message':msg,'command':None,'held_back':None}); return key
def fix(s,key,table,rk,col,b,a,stmt,reason): out[s]['fixes'].append({'issue_key':key,'model':None,'table':table,'row_key':rk,'column':col,'before':b,'after':a,'statement':stmt,'reason':reason,'recheck':None})
def rows(s): return [json.loads(l) for l in open(f'scratchpad/{s}/spot-repairs.jsonl')]
# --- translation pointers
for r in rows(T):
    g=re.search(r"(UPDATE translations SET source_row_key='(\d+)' WHERE translation_id=(\d+) AND source_row_key='(\d+)')",r['writer_command'])
    if g: fix(T,issue(T,'translation-not-repointable',r['timestamp_utc'],'scripts/db.py','No db.py verb re-points a translation whose source row was renumbered (GAP-428)'),'translations','translation_id='+g[3],'source_row_key',g[4],g[2],g[1],r['defect'])
for r in rows(W):
    g=re.search(r"(UPDATE adversarial_passes SET subject_commit='(\w+)' WHERE pass_id=(\d+))",r['writer_command'])
    if g: fix(W,issue(W,'adversarial-pass-not-amendable',r['timestamp_utc'],'scripts/db.py','No db.py verb amends a recorded adversarial pass'),'adversarial_passes','pass_id='+g[3],'subject_commit',re.search(r'before=(\w+)',r['result'])[1],g[2],g[1],r['defect'])
# --- acoustics: before from the log's own JSON, after from the statement as parsed by SQLite
md=open(f'scratchpad/{A}/spot-repairs.md').read()
sql=[x for x in m._split_statements('\n'.join(l for l in open(f'scratchpad/{A}/repair-handsql.sql') if not l.startswith('--')))if x.strip()]
con=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True); con.row_factory=sqlite3.Row
KEY={'evidence_source_authors':('doi-less-source-uncorrectable','correct-source refuses a source with no DOI, so its author cell cannot be corrected'),
 'evidence_sources':('doi-less-source-uncorrectable','correct-source refuses a source with no DOI, so its author cell cannot be corrected'),
 'evidence_population_match':('population-match-text-not-amendable','amend-population-match writes nothing at an unchanged grade, so a wrong study population or note cannot be corrected'),
 'source_value_extractions':('extraction-quote-not-amendable','No verb corrects the quote or locator of a figure in place'),
 'extraction_relations':('relation-not-amendable','No verb corrects a recorded relation between figures')}
for sr,t,pk,rid,js in re.findall(r"`(SR-\d+) (\w+)\.(\w+)=([^`]+)`: (\{.*\})",md):
    before=json.loads(js); st=[x for x in sql if x.startswith(f'UPDATE "{t}"') and f'"{pk}" = \'{rid}\'' in x]
    if not st: continue
    ids=con.execute(f'select * from "{t}" where "{pk}"=?',(rid,)).fetchone()
    mem=sqlite3.connect(':memory:'); mem.execute(f'create table "{t}" ({",".join(chr(34)+c+chr(34) for c in {pk,*before})})'); mem.execute(f'insert into "{t}" ("{pk}") values (?)',(rid,)); mem.execute(st[0]); mem.row_factory=sqlite3.Row
    aft=mem.execute(f'select * from "{t}"').fetchone(); defect=re.search(rf"## {sr} .*?Defect as stated:\*\* (.*?)\n",md,re.S)[1]
    k=issue(A,KEY[t][0],'2026-12-07T01:19:00Z','scripts/db.py',KEY[t][1])
    for c in before:
        if c.startswith('updated_') or c not in st[0] or before[c]==aft[c]: continue
        fix(A,k,t,f'{pk}={rid}',c,before[c],aft[c],f'{sr}: {st[0][:60]}... (repair-handsql.sql)',defect)
# --- lrv repairs: replay each statement on the state before the session's migrations
plan=m.build_plan(); cut=next(i for i,p in enumerate(plan) if p[0]=='data' and '20261216215322' in str(p[-1]))
db=OUT/'replay.db'; db.unlink(missing_ok=True); c=sqlite3.connect(db,isolation_level=None)
for p in plan[:cut]:
    st,uv=m._prepare_body(p[-1].read_text(encoding='utf-8'))
    if p[0]=='schema': m._apply_atomically(c,st,label=p[-1].name,user_version=uv if 'baseline' in p[-1].name else p[1],fk_blocking=False)
    else: m._apply_one_data_migration(c,p[2],p[-1],None)
# rows the same session wrote through verbs first (REF-01117, REF-01118) come from its own first migration
end=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True)
KL={'source_locators':('source-locator-not-amendable','No verb amends the text cells of source_locators; update-locator changes status only'),'source_slug_links':('slug-link-rationale-write-once','No verb replaces the relevance note of a source-to-slug link'),
 'observed_terms':('observed-term-locator-not-amendable','No verb amends the locator of an observed term'),'search_execution_forms':('search-form-not-addable','No verb adds a fired form to a logged search'),
 'source_scans':('scan-note-not-amendable','No verb amends the notes of a recorded reading'),'search_executions':('logged-search-field-write-once','amend-search cannot correct the jurisdiction, or set the mining direction, of a logged search')}
c.execute('PRAGMA foreign_keys=OFF'); miss=[]
for n,r in enumerate(rows(L),1):
    args=r['args'] if isinstance(r['args'],list) else __import__('ast').literal_eval(r['args']); s=r['statement']; t=re.search(r'(?:UPDATE|INTO) (\w+)',s)[1]
    k=issue(L,KL[t][0],'2026-12-16T21:53:00Z','scripts/db.py',KL[t][1])
    if s.startswith('INSERT'):
        c.execute(s,args); fix(L,k,t,f'exec_id={args[0]}, form_id={args[1]}','form_id',None,args[1],s,r['reason']); continue
    wh=s.rsplit(' WHERE ',1)[1]; wa=args[len(args)-wh.count('?'):]; c.row_factory=sqlite3.Row
    b=c.execute(f'select * from {t} where {wh}',wa).fetchone()
    if b is None: miss.append(n); continue
    b=dict(b); c.execute(s,args); a=dict(c.execute(f'select * from {t} where {wh}',wa).fetchone())
    rk=wh
    for v in wa: rk=rk.replace('?',str(v),1)
    ch=[x for x in b if b[x]!=a[x] and not x.startswith('updated_')]
    if not ch: miss.append((n,'no change'))
    for x in ch: fix(L,k,t,rk.replace("'",''),x,b[x],a[x],s,r['reason'])
for n,cols in ((24,['locator']),(27,['tier_claimed','notes']),(28,['tier_claimed','authors'])):
    assert n in miss; r=rows(L)[n-1]; t=re.search(r'UPDATE (\w+)',r['statement'])[1]; wh=r['statement'].rsplit(' WHERE ',1)[1]
    now=end.execute(f"select {','.join(cols)} from {t} where {wh}").fetchone()
    for col,v in zip(cols,now): fix(L,KL[t][0],t,wh.replace("'",''),col,None,v,r['statement'],r['reason']); out[L]['fixes'][-1]['recheck']='The row was first written in the same session, so the value it replaced is not on record.'
print('not replayed, logged without a before value:',miss)
# ids were renumbered when two sessions shipped: point at the row main holds, found by a value only that row has
for s in (A,W):
    keys={}
    for x in out[s]['fixes']:
        hit=end.execute(f"select * from {x['table']} where {x['column']} is ?",(x['after'],)); pk=hit.description[0][0]; h=hit.fetchall()
        if len(h)==1 and x['after']: keys[(x['table'],x['row_key'])]=f'{x["row_key"].split("=")[0]}={h[0][[d[0] for d in hit.description].index(x["row_key"].split("=")[0])]}'
    for x in out[s]['fixes']:
        new=keys[(x['table'],x['row_key'])]
        if new!=x['row_key']: x['recheck']=f"Logged as {x['row_key']}; the row was renumbered when the session's rows were shipped."; x['row_key']=new
for s,d in out.items():
    f=OUT/s; f.mkdir(parents=True,exist_ok=True)
    (f/'issues.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in d['issues'].values())); (f/'spot-repairs.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in d['fixes']))
    ok=0; bad=[]
    for x in d['fixes']:
        w=' AND '.join(f'{p.split("=",1)[0].strip()}=\'{p.split("=",1)[1].strip()}\'' for p in re.split(r' AND |, ',x['row_key']))
        now=end.execute(f"select {x['column']} from {x['table']} where {w}").fetchone()
        if now and str(now[0])==str(x['after']): ok+=1
        else: bad.append((x['row_key'],x['column']))
    print(s,len(d['issues']),'issues',len(d['fixes']),'fixes; after value is what main holds:',ok,'not:',bad[:14])
db.unlink()
