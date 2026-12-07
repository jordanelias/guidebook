import sys
sys.path.insert(0,'scripts/research')
from retrieval_log import fetch
S='session_2026-12-07-visual-aids-wayfinding-4'
for u in sys.argv[1:]:
    try: fetch(u,session=S,purpose='wayfinding batch 3 retrieval',timeout=90)
    except Exception as e: print('ERR',u,e)
