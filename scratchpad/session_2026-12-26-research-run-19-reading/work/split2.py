import json,subprocess,sys,re,sqlite3,os
W='scratchpad/session_2026-12-26-research-run-19-reading/work/'
ids=set()
for k in json.load(open(W+'fix1_ids.json')):
    m=re.match(r'(?:s|a|rl|l)(\d{4})',k)
    if m: ids.add(int(m[1]))
for f in ('FT','FL','FN'): ids|={v['extraction_id'] for v in json.load(open(f'{W}row_ids_{f}.json')).values() if v.get('figure_role')}
c=sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro",uri=True)
by={}
for i,r in c.execute(f"select extraction_id,ref_id from source_value_extractions where retired_at is null and extraction_id in ({','.join(map(str,ids))}) order by loc_section,1"): by.setdefault(r,[]).append(i)
N=by['REF-01234']; P={'again_T':by['REF-01233'],'again_L':by['REF-01235'],'again_N1':N[:len(N)//2],'again_N2':N[len(N)//2:]}
for n,i in P.items(): subprocess.run([sys.executable,W+'export.py',n,*map(str,i)],check=True)
