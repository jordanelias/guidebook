"""One reading packet per source: every row of the audited sessions beside its original, translation, links and relations."""
import sqlite3, pathlib, sys
OUT=pathlib.Path(sys.argv[1])   # not committed: this script prints them again
W=pathlib.Path(__file__).resolve().parents[1]; ROOT=W.parents[1]
c=sqlite3.connect(f'file:{ROOT}/data/guidebook.db?mode=ro',uri=True); c.row_factory=sqlite3.Row
S="created_by_session like 'session_2026-12-2%'"
def nn(r,skip=()): return {k:r[k] for k in r.keys() if r[k] is not None and k not in skip and not k.startswith(('created','updated'))}
def tr(t,col,key):
    return [f"[{x['translation_id']} {x['status']}{' SUPERSEDED by '+str(x['superseded_by_translation_id']) if x['superseded_by_translation_id'] else ''} rev={x['reviewed_by_name']}] {x['translated_text']}" for x in c.execute("select * from translations where source_table=? and source_column=? and source_row_key=?",(t,col,str(key)))]
P={r[0]:(r[1],r[2],r[3]) for r in c.execute("select p.parameter_id,t.canonical_en,p.accessibility_direction,p.status from base_parameters p join terms t using(term_id)")}
T={r[0]:r[1] for r in c.execute("select term_id,canonical_en from terms")}
for ref in ('REF-01119','REF-01120','REF-01121','REF-01126','REF-01127','REF-01128','REF-01133','REF-01134','REF-01135'):
    o=[f'# {ref}',str(nn(c.execute("select * from evidence_sources where ref_id=?",(ref,)).fetchone()))]
    for t in ('evidence_source_authors','evidence_population_match','source_scans','source_slug_links','search_admissions'):
        o.append(f'## {t}'); o+= [str(nn(r)) for r in c.execute(f"select * from {t} where ref_id=?",(ref,))]
    o.append('## extractions')
    for x in c.execute(f"select * from source_value_extractions where ref_id=? and {S} order by extraction_id",(ref,)):
        i=x['extraction_id']; subj=f"param {x['parameter_id']} {P.get(x['parameter_id'])}" if x['parameter_id'] else f"provision {x['provision_term_id']} {T.get(x['provision_term_id'])}"
        if x['retired_at']:
            o.append(f"\n### {i} RETIRED: {x['retirement_reason']} | {subj} | {x['comparator']} {x['claimed_value']} {x['claimed_unit']} | {(x['claim_text'] or '')[:120]}"); continue
        o.append(f"\n### {i} | {subj}")
        o.append(str(nn(x,('extraction_id','ref_id','parameter_id','provision_term_id'))))
        if x['clause_id']:
            o.append('CLAUSE '+str(nn(c.execute('select * from source_clauses where clause_id=?',(x['clause_id'],)).fetchone())))
        o+=['EN claim_text '+s for s in tr('source_value_extractions','claim_text',i)]
        o+=['EN other '+str(dict(r)) for r in c.execute("select source_column,translation_id,translated_text from translations where source_table='source_value_extractions' and source_column<>'claim_text' and source_row_key=?",(str(i),))]
        g={}
        for l in c.execute("select * from extraction_lens_links where extraction_id=? and retired_at is null",(i,)):
            g.setdefault((l['basis'],l['basis_text'],l['basis_reason'],l['connection_ref_id']),[]).append(f"{l['link_id']}:{l['identity_code'] or l['icf_code'] or l['needs_code']}")
        o+=[f"LINKS {' '.join(v)} | {k[0]} | {k[1]!r}{' | why: '+k[2] if k[2] else ''}{' | connection_ref '+k[3] if k[3] else ''}" for k,v in g.items()]
        n=c.execute("select count(*) from extraction_lens_links where extraction_id=? and retired_at is not null",(i,)).fetchone()[0]
        if n:o.append(f'({n} retired links)')
        o+=['REL '+str(nn(l)) for l in c.execute("select * from extraction_relations where from_extraction_id=? or to_extraction_id=?",(i,i))]
    o.append('\n## observed terms, adjudications, aliases')
    for x in c.execute("select * from observed_terms where ref_id=? order by observation_id",(ref,)):
        o.append(f"OBS {nn(x,('ref_id',))}")
        o+=[f"   ADJ {nn(a)} -> {T.get(a['term_id'])}" for a in c.execute("select * from term_adjudications where observation_id=?",(x['observation_id'],))]
        o+=[f"   ALIAS {nn(a)}" for a in c.execute("select * from term_aliases where observation_id=?",(x['observation_id'],))]
        o+=['   EN '+s for col in ('surface_form','context_quote') for s in tr('observed_terms',col,x['observation_id'])]
    o.append('\n## clauses (no extraction points at them)')
    for x in c.execute("select k.* from source_clauses k join source_scans s using(scan_id) where s.ref_id=? and k.clause_id not in (select clause_id from source_value_extractions where clause_id is not null)",(ref,)): o.append(str(nn(x)))
    (OUT/f'{ref}.txt').write_text('\n'.join(o))
o=[]
for x in c.execute("select * from base_parameters order by parameter_id"): o.append(str(nn(x))+' | TERM '+str(nn(c.execute('select * from terms where term_id=?',(x['term_id'],)).fetchone())))
(OUT/'parameters.txt').write_text('\n'.join(o))
o=[]
for t in ('conflicts','connections','gaps','terms','parameter_declinations','search_executions','search_candidates','research_code_leads','citation_mining','source_locators','term_aliases'):
    o.append(f'## {t}')
    for r in c.execute(f"select * from {t} where {S}"):
        if t=='gaps' and r['category']=='SW': continue
        o.append(str(nn(r)))
(OUT/'other_rows.txt').write_text('\n'.join(o))
