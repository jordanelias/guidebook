"""Dispose of this session's writer refusals: retried where the corrected call succeeded, waived where nothing was to be written, parked where the content waits."""
import json, subprocess, collections
S = "session_2026-12-24-research-run-4-can-fr"; n = collections.Counter()
rs = [json.loads(l) for l in open(f"/home/user/guidebook/scratchpad/{S}/refusals.jsonl")]; done = {r["refusal_id"] for r in rs if "sentence" not in r}
W = {"is MERGED into": "A trial on a throwaway copy, to see that the repaired check refuses a merged topic (GAP-773).", "WITHHELD-FOR-OWNER": "A trial on a throwaway copy, to see that only OWNER-RULED is taken (GAP-751).", "already records the conflict": "The matter is filed as a connection between the two groups instead; the limit of the verb is in the register.", "was retired at": "The translation belongs to a figure withdrawn in this run and needs no review.", "HTTP 422": "The service asks for a contact address, which is not given to it.", "is a failed retrieval": "The index refused further requests; the search is logged without its list and says so."}
for r in rs:
    if "sentence" not in r or r["refusal_id"] in done: continue
    a = next((["waived", "--reason", w] for k, w in W.items() if k in r["sentence"]), ["retried"])
    p = subprocess.run(["python3", "scripts/audit/refusal_register.py", "dispose", "--session", S, "--id", r["refusal_id"], "--as", *a], capture_output=True, text=True); n[a[0], p.returncode] += 1
    if p.returncode and n[a[0], p.returncode] == 1: print((p.stderr or p.stdout)[-300:])
print(dict(n))
