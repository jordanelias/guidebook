import json,subprocess,sys
W='scratchpad/session_2026-12-26-research-run-19-reading/work/'
g=lambda f:[v['extraction_id'] for k,v in json.load(open(f'{W}row_ids_{f}.json')).items() if v.get('figure_role')]
T,L,N=g('T'),g('L'),g('N1')+g('N2')+g('N3')
k=lambda a,n:[a[len(a)*i//n:len(a)*(i+1)//n] for i in range(n)]
P=dict(zip(('read_T1','read_T2'),k(T,2)))|{'read_L':L}|dict(zip(('read_N1','read_N2','read_N3','read_N4'),k(N,4)))
for n,i in P.items(): subprocess.run([sys.executable,W+'export.py',n,*map(str,i)],check=True)
