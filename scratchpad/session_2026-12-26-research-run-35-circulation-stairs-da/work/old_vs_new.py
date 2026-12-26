"""Which quotes of the 2017 edition (REF-01072) stand word for word in the 2023 text. Prints for reading only; writes nothing to the database."""
import sqlite3,re,pymupdf,glob,sys,json
S=open('scratchpad/CURRENT').read().strip()
c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);c.row_factory=sqlite3.Row
d=pymupdf.open(f'retrieval-log/{S}/e1ebf8c5bfa8b8fc.pdf')
n=lambda s:re.sub(r'[\W_]+','',s.replace('\u00ad','')).lower()
pg=[n(p.get_text()) for p in d]
tr=dict(c.execute("select source_row_key,translated_text from translations where source_table='source_value_extractions' and source_column='claim_text' and superseded_by_translation_id is null"))
for x in c.execute("select x.*,t.canonical_en s,coalesce(p.term_id,x.provision_term_id) tm from source_value_extractions x left join base_parameters p using(parameter_id) left join terms t on t.term_id=coalesce(p.term_id,x.provision_term_id) where ref_id='REF-01072' and x.retired_at is null order by x.extraction_id"):
    hit=[i+1 for i,t in enumerate(pg) if n(x['claim_text']) in t]
    L=' '.join(a[0] for a in c.execute("select coalesce(identity_code,icf_code,needs_code) from v_live_lens_links where extraction_id=?",(x['extraction_id'],)))
    print(f"{x['extraction_id']} {'P%s'%x['parameter_id'] if x['parameter_id'] else x['tm'].replace('TERM-','T')} {x['s']} | {'SAME p'+str(hit) if hit else 'CHANGED'} | {'' if not x['parameter_id'] else str(x['claimed_value'])+' '+str(x['claimed_unit'])+' '+str(x['comparator'])} | {'' if x['figure_role']=='claim' else x['figure_role']} {x['echo_of'] or ''} | {x['setting']} | {x['claim_text'] if not hit else x['claim_text'][:160]} [{L}]")
