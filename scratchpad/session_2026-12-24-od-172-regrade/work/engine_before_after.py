import sqlite3,shutil,subprocess,os,json,sys
S=os.environ['S']; can='/home/user/guidebook/data/guidebook.db'
c=sqlite3.connect(f'file:{can}?mode=ro',uri=True)
cells=set()
for col in('identity_code','needs_code','icf_code'):
  for p,l in c.execute(f"""select distinct x.parameter_id,l.{col} from source_value_extractions x join v_live_lens_links l on l.extraction_id=x.extraction_id
   where x.ref_id in ('REF-01126','REF-01133') and x.retired_at is null and x.parameter_id is not null and l.{col} is not null"""): cells.add((p,col,l))
print(len(cells))
flag={'identity_code':'--identity','needs_code':'--needs','icf_code':'--icf'}
env={k:v for k,v in os.environ.items() if k!='GUIDEBOOK_DB_PATH'}
def run(src,p,col,l):
  t=S+'/t.db'; shutil.copy(src,t)
  if os.path.exists(S+'/r.json'): os.remove(S+'/r.json')
  q=subprocess.run(['python3','scripts/assess/assess_cell.py','--db',t,'--emit-sql',S+'/t.sql','--parameter-id',str(p),'--slug',slug(p),flag[col],l,'--session','session_2026-12-24-od-172-regrade','--stamp','2026-12-24 00:00:00','--report-json',S+'/r.json'],capture_output=True,text=True,env=env)
  d=sqlite3.connect(t); d.row_factory=sqlite3.Row
  r=d.execute("select * from specifications where created_by_session='session_2026-12-24-od-172-regrade' order by specification_id desc limit 1").fetchone()
  d.close()
  if r is None: return ('REFUSED',(q.stderr or q.stdout).strip().replace('\n',' ')[:330])
  skip={'derivation_sha','specification_id','convergence_id'}
  return {k:r[k] for k in r.keys() if k not in skip}
def slug(p):
  r=c.execute("select s.slug from source_slug_links s join source_value_extractions x on x.ref_id=s.ref_id where x.parameter_id=? order by 1 limit 1",(p,)).fetchone(); return r[0]
out=[]
for cell in sorted(cells):
  a=run(can,*cell); b=run(S+'/w.db',*cell); out.append((cell,a,b))
json.dump(out,open(S+'/cells.json','w'),ensure_ascii=False,indent=1)
ref=sum(isinstance(a,tuple) for _,a,_ in out)
print('cells',len(out),'refused before',ref,'refused after',sum(isinstance(b,tuple) for *_,b in out),'differ',sum(a!=b for _,a,b in out))
