import sqlite3,re,sys,shutil,json
base=sqlite3.connect('/tmp/claude-0/s/212761998410/scratchpad/base.db'); mine=sqlite3.connect('/home/user/guidebook/data/guidebook.db'); main=sqlite3.connect('/tmp/claude-0/s/212761998410/scratchpad/main.db')
shutil.copy('/tmp/claude-0/s/212761998410/scratchpad/main.db','/tmp/claude-0/s/212761998410/scratchpad/merged.db'); M=sqlite3.connect('/tmp/claude-0/s/212761998410/scratchpad/merged.db'); M.execute('pragma foreign_keys=off')
def num(v): 
    m=re.search(r'(\d+)$',str(v)); return int(m.group(1)) if m else None
def mx(c,sql,f=num): 
    vals=[f(r[0]) for r in c.execute(sql)]; vals=[v for v in vals if v is not None]; return max(vals) if vals else 0
spaces={ # name:(sql for max, format)
 'REF':("select ref_id from evidence_sources union select ref_id from source_locators",lambda n:'REF-%05d'%n),
 'exec':("select exec_id from search_executions",None),'extraction':("select extraction_id from source_value_extractions",None),
 'obs':("select observation_id from observed_terms",None),'adj':("select adjudication_id from term_adjudications",None),
 'scan':("select scan_id from source_scans",None),'cand':("select candidate_id from search_candidates",None),
 'gap':("select gap_id from gaps where gap_id glob 'GAP-[0-9]*'",lambda n:'GAP-%03d'%n),'rel':("select relation_id from extraction_relations",None),
 'tr':("select translation_id from translations",None),'link':("select link_id from extraction_lens_links",None),
 'auth':("select id from evidence_source_authors",None),
 'TERM':("select term_id from terms",lambda n:'TERM-%03d'%n),'param':("select parameter_id from base_parameters",None),
 'form':("select form_id from term_aliases",None),'pass':("select pass_id from adversarial_passes",None),'finding':("select finding_id from adversarial_findings",None),
 'lead':("select lead_id from research_code_leads",None)}
shift={k:mx(main,v[0])-mx(base,v[0]) for k,v in spaces.items()}
bmax={k:mx(base,v[0]) for k,v in spaces.items()}
print('shift',shift,'basemax',bmax)
colspace={'ref_id':'REF','global_ref_id':'REF','mined_ref_id':'REF','resolved_ref_id':'REF','root_ref_id':'REF','direction_ref_id':'REF','superseded_by_ref_id':'REF',
 'exec_id':'exec','extraction_id':'extraction','from_extraction_id':'extraction','to_extraction_id':'extraction','observation_id':'obs','adjudication_id':'adj','scan_id':'scan','candidate_id':'cand','gap_id':'gap','relation_id':'rel','translation_id':'tr','superseded_by_translation_id':'tr','link_id':'link','term_id':'TERM','parameter_id':'param','target_parameter_id':'param','form_id':'form','pass_id':'pass','finding_id':'finding','lead_id':'lead'}
def fmt(sp,n,orig):
    f=spaces[sp][1]
    if f:
        if sp=='gap': return 'GAP-%03d'%n if len(re.search(r'\d+$',str(orig)).group())<=3 else 'GAP-%d'%n
        return f(n)
    return n if isinstance(orig,int) else str(n)
def rm(sp,v):
    if v is None: return v
    n=num(v)
    if n is None or n<=bmax[sp] or shift[sp]==0: return v
    return fmt(sp,n+shift[sp],v)
def prose(s):
    if not isinstance(s,str): return s
    def ref(m):
        n=int(m.group(1)); return 'REF-%05d'%(n+shift['REF']) if n>bmax['REF'] and shift['REF'] else m.group(0)
    s=re.sub(r'REF-(\d{5})',ref,s)
    def gap(m):
        n=int(m.group(1)); return 'GAP-%03d'%(n+shift['gap']) if n>bmax['gap'] and shift['gap'] else m.group(0)
    s=re.sub(r'GAP-(\d{3})\b',gap,s)
    def term(m):
        n=int(m.group(1)); return 'TERM-%03d'%(n+shift['TERM']) if n>bmax['TERM'] and shift['TERM'] else m.group(0)
    s=re.sub(r'TERM-(\d{3})\b',term,s)
    for word,sp in (('parameter','param'),('pass','pass'),('extraction','extraction'),('extractions','extraction'),('exec','exec'),('candidate','cand'),('observation','obs'),('scan','scan')):
        def f(m,sp=sp):
            n=int(m.group(2)); return m.group(1)+str(n+shift[sp]) if n>bmax[sp] and shift[sp] else m.group(0)
        s=re.sub(r'\b('+word+r' )(\d+)\b',f,s)
    return s
def tr_row(t,cols,row):
    out=[]
    for c,v in zip(cols,row):
        sp=colspace.get(c)
        if t=='evidence_source_authors' and c=='id': sp='auth'
        if sp: v=rm(sp,v)
        if t=='adversarial_findings' and c=='subject_key':
            tbl=dict(zip(cols,row)).get('subject_table'); spx={'source_value_extractions':'extraction','search_executions':'exec','observed_terms':'obs','source_scans':'scan','extraction_lens_links':'link','translations':'tr','term_aliases':'form','evidence_source_authors':'auth','base_parameters':'param','search_admissions':'exec'}.get(tbl)
            if spx and v is not None and str(v).isdigit(): v=str(rm(spx,int(v)))
            elif isinstance(v,str): v=prose(v)
            out.append(v); continue
        if t=='translations' and c=='source_row_id': v=rm('extraction',v) if dict(zip(cols,row)).get('source_table')=='source_value_extractions' else prose(v)
        elif isinstance(v,str) and not sp: v=prose(v)
        out.append(v)
    return out
skip={'data_migrations','sqlite_sequence'}
conflicts=[];ins=0;upd=0
for (t,) in mine.execute("select name from sqlite_master where type='table'"):
    if t in skip: continue
    cols=[r[1] for r in mine.execute(f'pragma table_info("{t}")')]; pk=[r[1] for r in mine.execute(f'pragma table_info("{t}")') if r[5]]
    if not pk: 
        pk=cols
    bi={tuple(r) for r in base.execute(f'select * from "{t}"')}
    mrows=[r for r in mine.execute(f'select * from "{t}"') if tuple(r) not in bi]
    if not mrows: continue
    pki=[cols.index(c) for c in pk]
    bpk={tuple(r[i] for i in pki):tuple(r) for r in base.execute(f'select * from "{t}"')}
    npk={tuple(r[i] for i in pki):tuple(r) for r in main.execute(f'select * from "{t}"')}
    ph=",".join("?"*len(cols)); colsql=",".join('"%s"'%c for c in cols)
    for r in mrows:
        key=tuple(r[i] for i in pki)
        if key in bpk: # modified base row
            if npk.get(key)!=bpk[key]:
                conflicts.append((t,key,'changed on both sides')); continue
            new=tr_row(t,cols,r)
            sets=",".join('"%s"=?'%c for c in cols if c not in pk)
            M.execute(f'update "{t}" set {sets} where '+" and ".join('"%s"=?'%c for c in pk),[new[i] for i,c in enumerate(cols) if c not in pk]+[new[i] for i in pki]); upd+=1
        else:
            new=tr_row(t,cols,r)
            M.execute(f'insert into "{t}" ({colsql}) values ({ph})',new); ins+=1
M.commit()
print('inserted',ins,'updated',upd,'conflicts',conflicts)
fk=M.execute('pragma foreign_key_check').fetchall(); print('fk violations',len(fk),fk[:5])
json.dump({k:[shift[k],bmax[k]] for k in shift},open('/tmp/claude-0/s/212761998410/scratchpad/id-shifts.json','w'))
