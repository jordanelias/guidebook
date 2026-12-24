"""What the engine answers for every single-lens cell where the sources in REFS (comma list) hold a figure, with the rows of BEFORE (a database file) and this branch's (after),
as stored and with a placeholder direction where none is recorded. Throwaway copies only. S = a temporary folder."""
import os,sqlite3,shutil,subprocess,concurrent.futures as cf
S=os.environ['S']; F={'identity_code':'--identity','needs_code':'--needs','icf_code':'--icf'}; env={k:v for k,v in os.environ.items() if k!='GUIDEBOOK_DB_PATH'}
REFS=os.environ.get('REFS','REF-01133').split(','); IN=','.join('?'*len(REFS))
c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True)
cells=sorted({(p,k,l) for k in F for p,l in c.execute(f"select distinct x.parameter_id,l.{k} from source_value_extractions x join v_live_lens_links l on l.extraction_id=x.extraction_id where x.ref_id in ({IN}) and x.retired_at is null and x.parameter_id is not null and l.{k} is not null",REFS)})
for f,src in(('b',os.environ['BEFORE']),('a','data/guidebook.db')):
  for d in '01':
    shutil.copy(src,f'{S}/{f}{d}.db')
    if d=='1':
      x=sqlite3.connect(f'{S}/{f}1.db'); x.execute("update base_parameters set accessibility_direction='higher_is_better',direction_rationale='placeholder for a comparison' where accessibility_direction is null"); x.commit(); x.close()
def slug(p): return sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True).execute("select s.slug from source_slug_links s join source_value_extractions x on x.ref_id=s.ref_id where x.parameter_id=? order by 1 limit 1",(p,)).fetchone()[0]
def run(j):
  i,f,(p,k,l)=j; t=f'{S}/y{i}{f}.db'; shutil.copy(f'{S}/{f}.db',t)
  q=subprocess.run(['python3','scripts/assess/assess_cell.py','--db',t,'--emit-sql',t+'.sql','--parameter-id',str(p),'--slug',slug(p),F[k],l,'--session','session_x','--stamp','2026-12-24 00:00:00'],capture_output=True,text=True,env=env)
  r=sqlite3.connect(t).execute("select state,marker,value_min,value_max,value_unit,regulatory_stratum_only from specifications where created_by_session='session_x'").fetchone()
  for z in(t,t+'.sql'):
    if os.path.exists(z): os.remove(z)
  import re
  return r or 'refused, naming '+', '.join(sorted(set(re.findall(r'OD-\d+',q.stderr+q.stdout))))
js=[(i,f,x) for i,x in enumerate(cells) for f in('b0','a0','b1','a1')]
with cf.ThreadPoolExecutor(3) as e: r=list(e.map(run,js))
print('parameter\tlens\tcode\tbefore\tafter\tbefore, direction supplied\tafter, direction supplied\tdiffers')
for i,x in enumerate(cells):
  v=r[4*i:4*i+4]; print(*x,*v,('today' if v[0]!=v[1] else 'once a direction is recorded' if v[2]!=v[3] else 'no'),sep='\t')
