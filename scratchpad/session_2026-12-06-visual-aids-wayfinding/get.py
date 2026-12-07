import sys
sys.path.insert(0,'scripts/research')
from retrieval_log import fetch
S='session_2026-12-06-visual-aids-wayfinding'
for u in sys.argv[1:]:
    try: fetch(u,session=S,purpose='wayfinding batch retrieval',timeout=60)
    except Exception as e: print('ERR',u,e)
