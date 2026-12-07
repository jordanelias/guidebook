import sys,json,urllib.parse
sys.path.insert(0,'scripts/research')
from retrieval_log import fetch
S='session_2026-12-06-acoustics-research'
def oa(q,filt='',n=10):
    u="https://api.openalex.org/works?search="+urllib.parse.quote(q)+(("&filter="+filt) if filt else "")+f"&per-page={n}&select=id,doi,title,publication_year,language,type,authorships,primary_location,abstract_inverted_index"
    d=fetch(u,session=S,purpose="room acoustics search: "+q)
    out=[]
    for w in (d or {}).get('results',[]):
        ab=bool(w.get('abstract_inverted_index'))
        au=", ".join((a['author']['display_name'] or '') for a in w['authorships'][:3])
        print(w.get('publication_year'),w.get('language'),w.get('doi'),'|',(w.get('title') or '')[:110],'|',au,'| abs' if ab else '')
    return u
if __name__=='__main__':
    print(oa(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else ''))
