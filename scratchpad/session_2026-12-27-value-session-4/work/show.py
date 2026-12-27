"""Every live figure of a parameter, one block each. show.py PARAM [--full] [ID ...]"""
import sqlite3,sys,os
c=sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro",uri=True);c.row_factory=sqlite3.Row
p=int(sys.argv[1]); ids=[int(x) for x in sys.argv[2:] if x.isdigit()]
for x in c.execute("select x.*,s.tier,s.evidence_type,s.jurisdiction j,s.pub_title,s.pub_year,s.verification_status vs,s.superseded_by_ref_id sup from source_value_extractions x join evidence_sources s using(ref_id) where parameter_id=? and retired_at is null order by s.tier, ref_id, extraction_id",(p,)):
    if ids and x['extraction_id'] not in ids: continue
    i=x['extraction_id']; L=[(l[0] or l[1] or l[2])+('*' if l[3]=='context' and not l[4] else '') for l in c.execute("select identity_code,icf_code,needs_code,basis,connection_ref_id from v_live_lens_links where extraction_id=?",(i,))]
    R=[f"{r[0]}>{r[1] or r[2]}" for r in c.execute("select relation,to_extraction_id,to_label from extraction_relations where from_extraction_id=? and withdrawn_reason is null",(i,))]+[f"{r[1]}>{r[0]}>me" for r in c.execute("select relation,from_extraction_id from extraction_relations where to_extraction_id=? and withdrawn_reason is null",(i,))]
    t=c.execute("select translated_text from v_translations_current where source_table='source_value_extractions' and source_column='claim_text' and source_row_key=? and target_language='EN'",(str(i),)).fetchone()
    print(f"[{i}] {x['ref_id']} T{x['tier']} {x['evidence_type']} {x['j']} {x['pub_year']} {'' if x['vs']=='VERIFIED' else x['vs']}{' SUP' if x['sup'] else ''} | {x['comparator']} {x['claimed_value']} {x['claimed_unit']} | {x['figure_role']}/{x['claim_type']}/{x['extraction_status'][:5]}{' HARM' if x['harm_finding'] else ''} root={x['root_type']},{x['root_ref_id']},{x['echo_of']}\n   {x['pub_title'][:60]} || {x['setting']}\n   \"{(t[0] if t else x['claim_text'])[:int(os.environ.get("N","420"))]}\"\n   {' '.join(L)} {R or ''}")
