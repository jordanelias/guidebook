import sys, json, urllib.parse
sys.path.insert(0,'scripts/research')
from retrieval_log import fetch
S='session_2026-12-07-visual-aids-wayfinding-3'
def cr(q, rows=3):
    u='https://api.crossref.org/works?rows=%d&query.bibliographic=%s&select=DOI,title,author,issued,container-title,type'%(rows,urllib.parse.quote(q))
    p=fetch(u,session=S,purpose='crossref lookup: '+q[:80])
    for it in (p or {}).get('message',{}).get('items',[]):
        print(it['DOI'], '|', (it.get('title') or [''])[0][:90], '|', [a.get('family') for a in it.get('author',[])][:4], it.get('issued',{}).get('date-parts'))
if __name__=='__main__':
    for q in sys.argv[1:]: print('##',q); cr(q)
