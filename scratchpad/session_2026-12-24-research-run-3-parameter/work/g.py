"""Fetch documents (not searches) through retrieval_log.fetch, in parallel. args: url ..."""
import sys, os
from concurrent.futures import ThreadPoolExecutor
R="/home/user/guidebook"; sys.path.insert(0, R+"/scripts/research"); sys.path.insert(0, R+"/scripts"); os.chdir(R)
import retrieval_log as rl
S=open("scratchpad/CURRENT").read().strip()
def one(u): rl.fetch(u,S,purpose="document lead for ramp slope, DE",timeout=100)
with ThreadPoolExecutor(6) as e: list(e.map(one, sys.argv[1:]))
for r in rl._manifest_records(S):
    if r.get("url") in sys.argv[1:]: print(r.get("artefact"), r.get("status"), r.get("bytes"), r.get("content_type"), r["url"][:110])
