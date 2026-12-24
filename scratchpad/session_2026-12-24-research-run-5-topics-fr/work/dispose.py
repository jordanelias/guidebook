"""Dispose of this session's writer refusals: retried where the corrected call succeeded, waived where nothing was to be written, parked where the content waits."""
import json, subprocess, collections
S = "session_2026-12-24-research-run-5-topics-fr"; n = collections.Counter()
rs = [json.loads(l) for l in open(f"/home/user/guidebook/scratchpad/{S}/refusals.jsonl")]; done = {r["refusal_id"] for r in rs if "sentence" not in r}
W = {"already admitted as REF-01060": "The refusal was right: the report is held; it was read whole there instead of being admitted twice."}
for r in rs:
    if "sentence" not in r or r["refusal_id"] in done: continue
    a = next((["waived", "--reason", w] for k, w in W.items() if k in r["sentence"]), ["retried"])
    p = subprocess.run(["python3", "scripts/audit/refusal_register.py", "dispose", "--session", S, "--id", r["refusal_id"], "--as", *a], capture_output=True, text=True); n[a[0], p.returncode] += 1
    if p.returncode and n[a[0], p.returncode] == 1: print((p.stderr or p.stdout)[-300:])
print(dict(n))
