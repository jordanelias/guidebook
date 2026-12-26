"""Fetch through the retrieval log: f.py URL PURPOSE [REF]. Prints status, size, the saved file and the title or first words."""
import sys, json, re
sys.path.insert(0, "/home/user/guidebook/scripts/research"); import retrieval_log as rl
S = open("/home/user/guidebook/scratchpad/CURRENT").read().strip()
import inspect
if len(sys.argv) < 2: print(inspect.signature(rl.fetch)); print(inspect.getdoc(rl.fetch)); sys.exit()
print(rl.fetch(sys.argv[1], session=S, purpose=sys.argv[2], ref_id=sys.argv[3] if len(sys.argv) > 3 else None))
