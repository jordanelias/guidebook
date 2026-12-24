import sys,sqlite3,json,io,contextlib
sys.path[:0]=['/home/user/guidebook','/home/user/guidebook/scripts','/home/user/guidebook/scripts/assess']
import assess_cell as A
A.SESSION='session_x';A.STAMP='2026-12-24 00:00'
def run(db,out,patch=None):
  c=sqlite3.connect(db)
  if patch: c.executescript(patch)
  res={}
  cells=[('identity_code',r) for r in c.execute("select distinct x.parameter_id,k.identity_code from v_live_lens_links k join source_value_extractions x using(extraction_id) where k.identity_code is not null and x.parameter_id is not null and x.retired_at is null")]
  cells+=[('icf_code',r) for r in c.execute("select distinct x.parameter_id,k.icf_code from v_live_lens_links k join source_value_extractions x using(extraction_id) where k.icf_code is not null and x.parameter_id is not null and x.retired_at is null")]
  cells+=[('needs_code',r) for r in c.execute("select distinct x.parameter_id,k.needs_code from v_live_lens_links k join source_value_extractions x using(extraction_id) where k.needs_code is not null and x.parameter_id is not null and x.retired_at is null")]
  for col,(p,code) in cells:
    lens={k:None for k in ('identity_code','icf_code','needs_code')}; lens[col]=code
    try:
      with contextlib.redirect_stdout(io.StringIO()): d=A.determine(c,p,lens,None,'')
      r={k:(d[k] if isinstance(d,dict) else None) for k in d if k in('state','tier_basis','governing_refs','supporting','rests_on_proxy_inference','marker','value','value_min','value_max','value_text','evidence_marker')} if isinstance(d,dict) else repr(d)[:3000]
    except Exception as e: r=type(e).__name__+': '+str(e)[:200]
    res[f'{p}|{code}']=r
  json.dump(res,open(out,'w'),default=str,ensure_ascii=False)
  return res
if __name__=='__main__':
  r=run(sys.argv[1],sys.argv[2]); print(len(r)); 
  for k in list(r)[:3]: print(k,str(r[k])[:1500])
