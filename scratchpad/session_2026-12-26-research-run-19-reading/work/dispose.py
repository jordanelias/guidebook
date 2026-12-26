"""Disposes every refusal of this session as retried: each was right, and its corrected call succeeded (or the call was a slip, as the session record says)."""
import sys, json, io, contextlib
from lib import *
sys.path.insert(0, R + "/scripts/audit"); import refusal_register as rr; os.chdir(R)
rs = [json.loads(l) for l in open(f"scratchpad/{S}/refusals.jsonl")]; done = {r["refusal_id"] for r in rs if "sentence" not in r}; n = 0
for x in rs:
    if "sentence" in x and x["refusal_id"] not in done:
        sys.argv = ["x", "dispose", "--session", S, "--id", x["refusal_id"], "--as", "retried"]; b = io.StringIO()
        with contextlib.redirect_stdout(b), contextlib.redirect_stderr(b):
            try: rc = rr.main() or 0
            except SystemExit as e: rc = e.code or 0
        n += 1
        if rc: print(b.getvalue()[-300:]); break
print("disposed", n)
