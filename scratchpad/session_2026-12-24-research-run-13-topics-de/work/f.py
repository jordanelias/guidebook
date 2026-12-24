"""Fetch one search URL (written literally on the command line, so the ledger witnesses it) through retrieval_log.fetch."""
import sys, os, json
R="/home/user/guidebook"; sys.path.insert(0, R+"/scripts/research"); sys.path.insert(0, R+"/scripts"); os.chdir(R)
import retrieval_log as rl
S=open("scratchpad/CURRENT").read().strip()
rl.fetch(sys.argv[1], S, purpose=sys.argv[2], ref_id=sys.argv[3] if len(sys.argv)>3 else None, timeout=60)
rec=rl._manifest_records(S)[-1]; print({k:rec.get(k) for k in("artefact","status","bytes")})
