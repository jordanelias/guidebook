"""For each parameter: figures by lens code, tier and state of the answer. cells.py PARAM ..."""
import sqlite3,sys,os
c=sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro",uri=True)
for p in map(int,sys.argv[1:]):
    print('##',p,c.execute("select canonical_en,accessibility_direction,direction_ref_id,definition from base_parameters join terms using(term_id) where parameter_id=?",(p,)).fetchone())
    print('conflicts',c.execute("select count(*) from conflicts where parameter_id=?",(p,)).fetchone(), 'gates', c.execute("select gate_id,verdict,substr(detail,1,90),coalesce(identity_code,'')||coalesce(icf_code,'')||coalesce(needs_code,''),resolved_at from determination_gates where parameter_id=?",(p,)).fetchall() if p not in(9,) else '')
    for col in('identity_code','icf_code','needs_code'):
        for r in c.execute(f"""select l.{col}, count(distinct x.extraction_id) n, count(distinct x.ref_id) refs, group_concat(distinct 'T'||s.tier||s.evidence_type) ,
          (select max(state||' '||coalesce(value_min,'')||'/'||coalesce(value_max,'')||marker) from specifications z where z.parameter_id=x.parameter_id and z.{col}=l.{col} and retired_at is null)
          from source_value_extractions x join v_live_lens_links l using(extraction_id) join evidence_sources s using(ref_id) where x.parameter_id=? and x.retired_at is null and l.{col} is not null and x.figure_role in('claim','derived') group by 1 order by n desc""",(p,)): print('  ',r)
