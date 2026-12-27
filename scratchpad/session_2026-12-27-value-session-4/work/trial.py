"""What the engine would answer, on a throwaway copy. trial.py 'PARAM slug lens code' ..."""
import subprocess,sys,os,shutil,sqlite3
Q=os.environ['Q']; t=Q+'/trial.db'; shutil.copy(os.environ['GUIDEBOOK_DB_PATH'],t); S=os.environ['S']
for a in sys.argv[1:]:
    p,slug,*cs=a.split(); args=[]
    for c in cs: l,k=c.split('='); args+=['--'+l,k]
    x=subprocess.run(['python3','scripts/assess/assess_cell.py','--db',t,'--emit-sql',Q+'/t.sql','--parameter-id',p,'--slug',slug,*args,'--session',S,'--stamp','2026-12-27 02:00','--report-json',Q+'/t.json'],capture_output=True,text=True)
    print('####',a, '' if not x.returncode else 'REFUSED '+(x.stderr or x.stdout)[-400:])
    if not x.returncode:
        c=sqlite3.connect(t); c.row_factory=sqlite3.Row
        z=c.execute('select * from specifications order by specification_id desc limit 1').fetchone()
        print({k:z[k] for k in('state','marker','value_min','value_max','value_unit','tier_basis','regulatory_stratum_only','has_unverified_sources','derivation_rationale')}); print('NOTE',z['value_note'])
        print([(r[0],r[1]) for r in c.execute("select role,group_concat(extraction_id) from specification_extraction_links where specification_id=? and role<>'excluded' group by 1",(z['specification_id'],))])
        print([(r[0],r[1]) for r in c.execute("select substr(exclusion_reason,1,110),group_concat(extraction_id) from specification_extraction_links where specification_id=? and role='excluded' and exclusion_reason not like 'not stated in this%' group by 1",(z['specification_id'],))])
