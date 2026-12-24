import re,sqlite3,qc_rows,qc_rows_b
D='/home/user/guidebook/retrieval-log/session_2026-12-24-research-run-4-can-fr/'
n=lambda s:re.sub(r'[\W_]+','',s.replace('\xad',''))
def pages(f): return {int(a):n(b) for a,b in zip(*[iter(re.split(r'\[PDF page (\d+) of \d+\]',open(D+f).read())[1:])]*2)}
A=pages('ecf9d5598a07a766-full-text.txt');B=pages('28320bc5294a8658-full-text.txt')
bad=0
for r in qc_rows.Q:
    if n(r[2]) not in A[r[4][3]] or (r[3] and n(r[3]) not in n(r[2])): print('A',r[0],r[2][:60]); bad+=1
for r in qc_rows.N:
    if n(r[4]) not in A[r[5][3]] or r[2] not in r[4]: print('N',r[0]);bad+=1
for r in qc_rows_b.X:
    p=int(re.search(r'PDF p. (\d+)',r[4])[1])
    if n(r[2]) not in B[p] or n(r[3]) not in n(r[2]): print('B',r[0],p,[k for k,v in B.items() if n(r[2]) in v]); bad+=1
c=sqlite3.connect('file:/tmp/claude-0/s/392703684045/scratchpad/g2.db?mode=ro',uri=True)
icf={x for x, in c.execute('select icf_code from base_icf')}; print({i for r in qc_rows_b.X for i in r[6]}-icf)
print(len(qc_rows.Q),len(qc_rows.N),len(qc_rows_b.X),'bad',bad)
