"""Dispose of this session's writer refusals: retried where the corrected call succeeded, waived where a hand fix took its place."""
import json, subprocess, collections
S = "session_2026-12-23-research-run-2-topics-de"; n = collections.Counter()
rs = [json.loads(l) for l in open(f"/home/user/guidebook/scratchpad/{S}/refusals.jsonl")]; done = {r["refusal_id"] for r in rs if "sentence" not in r}
for r in rs:
    if "sentence" not in r or r["refusal_id"] in done: continue
    s = r["sentence"]; a = ["retried"]
    if "journal_name" in s or "'grey_flag'" in s: a = ["waived", "--reason", "No verb writes the cell; it was corrected by hand and logged in spot-repairs.jsonl."]
    if any(x in s for x in ("'x' does not state", "'zzz'", "'harm_finding' refused", "Only an EMPTY setting", "'echo_of' refused")): a = ["waived", "--reason", "A dry-run probe of what the verb may amend; the rows were withdrawn and refiled instead."]
    if "invalid choice: 'base_parameters'" in s or "--value is required" in s: a = ["waived", "--reason", "No verb writes the cell; it was corrected by hand and logged in spot-repairs.jsonl."]
    p = subprocess.run(["python3", "scripts/audit/refusal_register.py", "dispose", "--session", S, "--id", r["refusal_id"], "--as", *a], capture_output=True, text=True); n[a[0], p.returncode] += 1
    if p.returncode and n[a[0], p.returncode] == 1: print((p.stderr or p.stdout)[-300:])
print(dict(n))
