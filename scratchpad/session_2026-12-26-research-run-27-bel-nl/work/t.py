import sys,glob,re
import fitz
d=fitz.open(glob.glob(f"/home/user/guidebook/retrieval-log/session_2026-12-26-research-run-27-bel-nl/{sys.argv[1]}*.pdf")[0]);a,b=map(int,sys.argv[2].split('-'))
for i in range(a-1,min(b,len(d))): print(f'[p{i+1}]',re.sub(r'\s*\n\s*','\n',d[i].get_text().replace('\xad','')))
