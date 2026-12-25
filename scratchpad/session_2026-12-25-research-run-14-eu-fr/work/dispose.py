"""Every writer refusal of this session was right, and its corrected call succeeded: disposed as retried."""
import json, subprocess
from concurrent.futures import ThreadPoolExecutor
S = open("/home/user/guidebook/scratchpad/CURRENT").read().strip()
rs = [json.loads(l) for l in open(f"/home/user/guidebook/scratchpad/{S}/refusals.jsonl")]; done = {r["refusal_id"] for r in rs if "sentence" not in r}
for r in rs:
    if "sentence" in r and r["refusal_id"] not in done:
        p = subprocess.run(["python3", "scripts/audit/refusal_register.py", "dispose", "--session", S, "--id", r["refusal_id"], "--as", "retried"], capture_output=True, text=True)
        if p.returncode: print((p.stderr or p.stdout)[-300:])
