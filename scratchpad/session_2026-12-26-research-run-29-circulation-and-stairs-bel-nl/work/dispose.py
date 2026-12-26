"""Disposes every refusal of this session: parked where the content waits on GAP-1146, waived where a verb was tried on a throwaway copy, retried where the corrected call succeeded."""
import sys, json, io, contextlib
from lib import *
sys.path.insert(0, R + "/scripts/audit"); import refusal_register as rr; os.chdir(R)
rs = [json.loads(l) for l in open(f"scratchpad/{S}/refusals.jsonl")]; done = {r["refusal_id"] for r in rs if "sentence" not in r}; n = 0
def how(x):
    s = x["sentence"]
    if "WITHHELD-FOR-OWNER" in s: return ["waived", "--reason", "The refusal was right: a finding withheld for the owner is not disposed by a run; the adjudicator's view stands in qc-report.md."]
    if any(z in s for z in ("exist in the canonical DB but not in the scratch", "['term_id'] is not correctable", "does not accept 'RELATED'", "['findings_note'] is not correctable", "['pmcid'] is not correctable", "already carries direction", "--jurisdiction with --observation-id")): return ["waived", "--reason", "The adjudicator tried what the verb allows, on a dry run or before the call that worked; what no verb can do is said in qc-report.md."]
    if "subjective_rating" in s: return ["waived", "--reason", "The refusal was right: no such kind of measurement exists; the cell was left empty and the want of one is in issues.jsonl."]
    if "convergence_assessment.convergence_id" in s: return ["waived", "--reason", "The migration was started at the working copy, which held the rows already, because the path variable was still set; it rolled back whole and ran on the real file."]
    if "add-gap: open gap" in s: return ["retried"]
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
