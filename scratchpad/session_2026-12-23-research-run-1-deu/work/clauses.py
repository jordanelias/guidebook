"""Split the three derived texts into clause inventories for record-scan --clauses. Run once; output is the JSON beside it."""
import re,json,sys
D='/home/user/guidebook/retrieval-log/session_2026-12-23-research-run-1-deu/'
W=sys.argv[1]
def pages(f):
    t=open(D+f,encoding='utf8').read()
    p=re.split(r'\[PDF page (\d+) of \d+\]\n',t)[1:]
    return [(int(p[i]),p[i+1]) for i in range(0,len(p),2)]
def cl(s):
    s=re.sub(r'\u00ad\s*\n?','',s); return re.sub(r'\s+',' ',s).strip()
out=[]
part,para=None,None
for n,t in pages('efd0b35345a96a8b-full-text.txt'):
    if n==1:
        out.append(dict(locator_scheme='section',loc_section='Titelblatt',loc_note='S. 1',clause_text=cl(t))); part='Hauptteil'; continue
    t=re.sub(r'^.*?ASR V3a\.2\n','',t,count=1,flags=re.S)
    marks=[]
    for m in re.finditer(r'^(Anhang A[\d.]+): *\n|^(\d(?:\.\d)?) *\n(?=[A-ZEDVT])|^\((\d+)\) *\n',t,flags=re.M): marks.append((m.start(),m))
    cuts=[(0,None)]+marks
    for i,(a,m) in enumerate(cuts):
        b=cuts[i+1][0] if i+1<len(cuts) else len(t)
        cont=m is None
        if m:
            if m.group(1): part,para,sec=m.group(1),None,None
            elif m.group(2) and part=='Hauptteil': para=None;sec=m.group(2)
            elif m.group(3): para='('+m.group(3)+')'
        x=cl(t[a:b])
        if len(re.sub(r'\W','',x))<4: continue
        r=dict(locator_scheme='section',loc_part=part,clause_text=x,loc_note=f'S. {n}'+(', continued from the page before' if cont else ''))
        if part=='Hauptteil' and sec: r['loc_section']=sec
        if para: r['loc_paragraph']=para
        out.append(r)
json.dump(out,open(W+'/clauses_REF-01120.json','w'),ensure_ascii=False,indent=0);print('ASR',len(out))
out=[];sec='Titel'
S3={6:'1',8:'2',11:'3',13:'4',17:'5'}
for n,t in pages('fe522f4c73909344-full-text.txt'):
    sec=S3.get(n,sec); x=cl(t)
    if len(x)>4: out.append(dict(locator_scheme='page',loc_section=sec,loc_note=f'S. {n}',clause_text=x))
json.dump(out,open(W+'/clauses_REF-01119.json','w'),ensure_ascii=False,indent=0);print('DSB',len(out))
out=[];ch='Titel und Vorwort';sub=None
H=re.compile(r'^(Barriere (\d+): .*|(\d(?:\.\d)?) [A-ZÄÖÜ].*|1[01](?:\.\d)? [A-ZÄÖÜ].*|Literaturverzeichnis *|Items für die Barriere.*|Weitere Beispiele, wo.*|Theoretische Grundlage.*|Vorschläge von Autist:innen.*|Vorschläge von Lehrkräften.*)$',re.M)
for n,t in pages('4fe69f2d19d4a600-full-text.txt'):
    ms=list(H.finditer(t)) if n!=4 else []
    cuts=[(0,None)]+[(m.start(),m) for m in ms]
    for i,(a,m) in enumerate(cuts):
        b=cuts[i+1][0] if i+1<len(cuts) else len(t)
        if m:
            h=m.group(0)
            if h.startswith('Barriere'): ch='6, Barriere '+m.group(2);sub='Beschreibung'
            elif h.startswith('Items'): sub='Items'
            elif h.startswith('Weitere'): sub='Weitere Beispiele'
            elif h.startswith('Theoretische'): sub='Theoretische Grundlage'
            elif 'Autist' in h and h.startswith('Vorschl'): sub='Vorschläge von Autist:innen'
            elif h.startswith('Vorschl'): sub='Vorschläge von Lehrkräften'
            elif h.startswith('Lit'): ch='Literaturverzeichnis';sub=None
            else: ch=h.split()[0];sub=None
        x=cl(t[a:b])
        if len(re.sub(r'\W|\d','',x))<4: continue
        r=dict(locator_scheme='page',loc_section=ch,loc_note=f'S. {2*n-2} f. (PDF page {n})' if n>1 else 'Umschlag (PDF page 1)',clause_text=x)
        if sub: r['loc_subsection']=sub
        out.append(r)
json.dump(out,open(W+'/clauses_REF-01121.json','w'),ensure_ascii=False,indent=0);print('schAUT',len(out))
