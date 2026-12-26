import sys,pymupdf
d=pymupdf.open(sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3])
print("#####",sys.argv[1][-22:],len(d),"pages",sum(len(p.get_text()) for p in d),"chars",d.metadata.get("title"),d.metadata.get("creationDate"))
for i in range(a,min(b,len(d))): print(f"[p{i+1}]"," ".join(d[i].get_text().split()))
