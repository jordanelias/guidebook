import sys, json
sys.path.insert(0,'scripts/research')
from retrieval_log import fetch
S='session_2026-12-07-visual-aids-wayfinding-3'
for doi in sys.argv[1:]:
    p=fetch('https://api.crossref.org/works/'+doi,session=S,purpose='crossref work record for admission: '+doi)
    if not p: print('FAIL',doi); continue
    m=p['message']
    print('##',doi,'|',m['title'][0],'|',m.get('container-title'),'| vol',m.get('volume'),'iss',m.get('issue'),'pp',m.get('page'),'|',m.get('issued'))
    print('   ', ' ; '.join('%s|%s'%(a.get('family') or a.get('name'),a.get('given','')) for a in m.get('author',[])))
