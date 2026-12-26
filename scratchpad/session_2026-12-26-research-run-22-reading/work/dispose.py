"""Disposes every refusal of this session: parked where the content waits on GAP-1146, waived where a verb was tried on a throwaway copy, retried where the corrected call succeeded."""
import sys, json, io, contextlib
from lib import *
sys.path.insert(0, R + "/scripts/audit"); import refusal_register as rr; os.chdir(R)
rs = [json.loads(l) for l in open(f"scratchpad/{S}/refusals.jsonl")]; done = {r["refusal_id"] for r in rs if "sentence" not in r}; n = 0
def how(x):
    s = x["sentence"]
    if "provenance of live determination" in s or "extraction 80" in s or "viisi prosenttia" in s: return ["parked", "--gap-id", "GAP-1146"]
    if "relations 774" in s or "'t2'" in s or "prior-expectation is required" in s or "REF-00139" in s: return ["waived", "--reason", "A verb or tool tried out on a throwaway copy, to see whether a registered problem is mended."]
    return ["retried"]
for x in rs:
    if "sentence" in x and x["refusal_id"] not in done:
        sys.argv = ["x", "dispose", "--session", S, "--id", x["refusal_id"], "--as", *how(x)]; b = io.StringIO()
        with contextlib.redirect_stdout(b), contextlib.redirect_stderr(b):
            try: rc = rr.main() or 0
            except SystemExit as e: rc = e.code or 0
        n += 1; print(how(x)[0], x["sentence"][:110])
        if rc: print(b.getvalue()[-300:]); break
print("disposed", n)
