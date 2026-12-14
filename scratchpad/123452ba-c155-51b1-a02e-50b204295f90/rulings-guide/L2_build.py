import json,re,sys
sys.path.insert(0,'.')
exec(open('scratchpad/123452ba-c155-51b1-a02e-50b204295f90/rulings-guide/L2_entries.py').read())
P='references/project-standards.md'
lines=open(P,encoding='utf-8').read().split('\n')
norm=lambda s:re.sub(r'\s+',' ',s).strip()
def raw(a,b,n=9): return norm(' '.join(lines[a-1:a-1+n]))
def stripq(a,n=9): return norm(' '.join(re.sub(r'^\s*>\s?','',l) for l in lines[a-1:a-1+n]))
bad=0;rawbad=[]
out=open('scratchpad/123452ba-c155-51b1-a02e-50b204295f90/rulings-guide/collect-L2.jsonl','w',encoding='utf-8')
for d,ln,q,k,t,i,c,s in E:
    nq=norm(q)
    ok_raw = nq in raw(ln,0)
    ok_strip = nq in stripq(ln)
    first_on_line = norm(q)[:25] in norm(lines[ln-1]) or norm(q)[:25] in stripq(ln,1)
    if not (ok_raw or ok_strip): print("FAIL",ln,q[:60]); bad+=1; continue
    if not ok_raw: rawbad.append(ln)
    if not first_on_line: print("LINE?",ln,q[:50])
    assert len(c.split())<=25,(ln,len(c.split()))
    out.write(json.dumps({"date":d,"src":f"references/project-standards.md:{ln}","quote":q,"kind":k,"tags":t,"id":i,"context":c,"supersedes":s},ensure_ascii=False)+"\n")
print(len(E),"entries",bad,"fail; blockquote-marker-only:",rawbad)
