"""Fetch one search URL (written literally on the command line, so the ledger witnesses it) through retrieval_log.fetch and print its results."""
import sys, os, re, html, json, urllib.parse
R="/home/user/guidebook"; sys.path.insert(0, R+"/scripts/research"); sys.path.insert(0, R+"/scripts"); os.chdir(R)
import retrieval_log as rl
S=open("scratchpad/CURRENT").read().strip()
url=sys.argv[1]; purpose=sys.argv[2] if len(sys.argv)>2 else "search"; ref=sys.argv[3] if len(sys.argv)>3 else None
enc=urllib.parse.quote(url, safe=":/?&=+%#,()*!;@$'~[]\"").replace('"','%22')
j=rl.fetch(enc, S, purpose=purpose, ref_id=ref, timeout=120)
rec=[r for r in rl._manifest_records(S)][-1]
print({k:rec.get(k) for k in("artefact","status","bytes","content_type","url")})
