"""Results in one saved result list (brave html, openalex json, dnb xml, europepmc json): results(path) -> [(title, locator, text)]."""
import sys,re,html,json
strip=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s))).strip()
def results(p):
    t=open(p,encoding='utf8',errors='replace').read(); out=[]
    if p.endswith('.json'):
        j=json.loads(t)
        if 'meta' in j:
            n=j['meta']['count']
            for w in j['results']: out.append((w['title'] or '(no title)', w['doi'] or w['id'], f"{w['publication_year']} {w['language']} {w['type']} {(w.get('open_access')or{}).get('oa_url')}"))
        else:
            n=j['hitCount']
            for w in j['resultList']['result']: out.append((w.get('title'), w.get('doi') or 'PMID '+str(w.get('pmid')), f"{w.get('pubYear')} {w.get('journalTitle')} {w.get('language')}"))
        return n,out
    if 'numberOfRecords' in t:
        n=int(re.search(r'numberOfRecords>(\d+)',t).group(1))
        for r in re.findall(r'<recordData>.*?</recordData>',t,re.S):
            ti=strip(re.search(r'<dc:title[^>]*>(.*?)</dc:title>',r,re.S).group(1)); ids=[strip(x) for x in re.findall(r'<dc:identifier[^>]*>(.*?)</dc:',r,re.S)]
            out.append((ti, next((i for i in ids if i.startswith('http')), ids[0] if ids else ''), ' | '.join(strip(x) for x in re.findall(r'<dc:(?:creator|date|format)[^>]*>(.*?)</dc:',r,re.S))))
        return n,out
    st=t.find('web:{type:"search"'); s=t[st:]
    for m in re.finditer(r'\{title:"((?:[^"\\]|\\.)*)",url:"((?:[^"\\]|\\.)*)"(.*?)type:"search_result".*?meta_url:\{scheme:"(\w+)",netloc:"([^"]*)".*?path:"((?:[^"\\]|\\.)*)"',s,re.S):
        d=re.search(r'description:"((?:[^"\\]|\\.)*)"',m.group(3)); un=lambda x: html.unescape(re.sub('<[^>]+>','',json.loads('"'+x.replace('\\x','\\u00')+'"')))
        path=un(m.group(6)).replace('›','/').replace(' ','')
        url=un(m.group(2)); out.append((un(m.group(1)), url if url.startswith('http') else m.group(5)+' '+re.sub(r'\s+',' ',un(m.group(6))).strip(), un(d.group(1)) if d else ''))
    return len(out),out
if __name__=='__main__':
    for p in sys.argv[1:]:
        n,o=results(p); print('==',p.split('/')[-1],'found',n,'listed',len(o))
        for i,x in enumerate(o): print(i,'|',x[0][:130],'|',x[1][:220],'|',x[2][:330])
