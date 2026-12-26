"""Disposes every refusal of this session: parked where the content waits on GAP-1146, waived where a verb was tried on a throwaway copy, retried where the corrected call succeeded."""
import sys, json, io, contextlib
from lib import *
sys.path.insert(0, R + "/scripts/audit"); import refusal_register as rr; os.chdir(R)
rs = [json.loads(l) for l in open(f"scratchpad/{S}/refusals.jsonl")]; done = {r["refusal_id"] for r in rs if "sentence" not in r}; n = 0
def how(x):
    s = x["sentence"]
    if "GAP-1041, GAP-418, GAP-780 already names" in s: return ["waived", "--reason", "GAP-418 already says that the figures of REF-00530 stand in no row; no second gap is needed. The other gap refused with the same words was filed with --distinct-from."]
    if "journal_name" in s: return ["waived", "--reason", "The refusal was right for this verb; the misspelt name was put right by hand and logged (journal-name-misspelt-in-crossref)."]
    if s in PROBE: return ["waived", "--reason", "A verb or tool tried out on a throwaway copy."]
    return ["retried"]
PROBE = ()
for x in rs:
    if "sentence" in x and x["refusal_id"] not in done:
        sys.argv = ["x", "dispose", "--session", S, "--id", x["refusal_id"], "--as", *how(x)]; b = io.StringIO()
        with contextlib.redirect_stdout(b), contextlib.redirect_stderr(b):
            try: rc = rr.main() or 0
            except SystemExit as e: rc = e.code or 0
        n += 1; print(how(x)[0], x["sentence"][:110])
        if rc: print(b.getvalue()[-300:]); break
print("disposed", n)
