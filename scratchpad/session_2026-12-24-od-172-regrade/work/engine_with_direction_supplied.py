import os,sqlite3,shutil,subprocess,json,collections,concurrent.futures as cf
S=os.environ['S']; o=json.load(open(S+'/cells.json')); F={'identity_code':'--identity','needs_code':'--needs','icf_code':'--icf'}
cells=[c for c,a,b in o if isinstance(a,dict) and 'no accessibility_direction' in (a.get('value_note') or '')]
env={k:v for k,v in os.environ.items() if k!='GUIDEBOOK_DB_PATH'}; env['GUIDEBOOK_REFUSALS']='0'
subprocess.run(f'git show 1bac8cb^:data/guidebook.db > {S}/b0.db; git show 1bac8cb:data/guidebook.db > {S}/a0.db',shell=True)
for f in('b0','a0'):
  d=sqlite3.connect(f'{S}/{f}.db'); d.execute("update base_parameters set accessibility_direction='higher_is_better',direction_rationale='placeholder for a comparison' where accessibility_direction is null"); d.commit(); d.close()
slug=lambda p: sqlite3.connect(S+'/b0.db').execute("select s.slug from source_slug_links s join source_value_extractions x on x.ref_id=s.ref_id where x.parameter_id=? order by 1 limit 1",(p,)).fetchone()[0]
def run(i,f,c):
  t=f'{S}/x{i}{f}.db'; shutil.copy(f'{S}/{f}.db',t)
  q=subprocess.run(['python3','scripts/assess/assess_cell.py','--db',t,'--emit-sql',t+'.sql','--parameter-id',str(c[0]),'--slug',slug(c[0]),F[c[1]],c[2],'--session','session_x','--stamp','2026-12-24 00:00:00'],capture_output=True,text=True,env=env)
  r=sqlite3.connect(t).execute("select state,marker from specifications where created_by_session='session_x'").fetchone(); os.remove(t); os.path.exists(t+'.sql') and os.remove(t+'.sql')
  return r or ('refused',q.stderr[-80:])
with cf.ThreadPoolExecutor(3) as e:
  r=list(e.map(lambda ic:(run(ic[0],'b0',ic[1]),run(ic[0],'a0',ic[1])),enumerate(cells)))
print(len(cells),collections.Counter(r))
