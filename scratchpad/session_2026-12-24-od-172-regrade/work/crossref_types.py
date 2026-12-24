import sqlite3,glob,json,re,os
c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True)
want={r[1].lower():r for r in c.execute("select ref_id,doi,source_type,evidence_type from evidence_sources where evidence_type<>'grey' and superseded_by_ref_id is null and doi is not null")}
found={}
def walk(o,f):
  if isinstance(o,dict):
    d=o.get('DOI') or o.get('doi')
    if isinstance(d,str):
      d=d.lower().replace('https://doi.org/','')
      if d in want:
        t=o.get('type'); ct=o.get('container-title') or (((o.get('primary_location') or {}).get('source') or {}).get('display_name') if isinstance(o.get('primary_location'),dict) else None) or o.get('journal_name') or (o.get('journalInfo') or {}).get('journal',{}).get('title') if isinstance(o.get('journalInfo') or {},dict) else None
        if t or ct: found.setdefault(d,set()).add((str(t),str(ct)[:90]))
    for v in o.values(): walk(v,f)
  elif isinstance(o,list):
    for v in o: walk(v,f)
for f in glob.glob('retrieval-log/*/*.json'):
  try: walk(json.load(open(f)),f)
  except Exception: pass
for d,r in sorted(want.items(),key=lambda x:x[1]): print(r[0],r[3],r[2],d,sorted(found.get(d,[('NOT FOUND','')]))[:4])
