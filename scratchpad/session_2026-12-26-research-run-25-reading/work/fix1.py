"""The second readers' faults, applied: settings, roles and echoes copied from the reader's answer; the rest judged on its own line. Resumable: fix1_ids.json."""
from lib import *
r = Run("fix1_ids"); T = "source_value_extractions"
GONE = {8058: "written again with the harm mark", 8063: "written again with the harm mark and the example that belongs to it", 8065: "its value broke off before it said what the sounds are to be; written again"}
SKIP = set()   # (id, field) answered in reader-faults.md
exec(open(W + "/fix1_more.py").read()) if os.path.exists(W + "/fix1_more.py") else None
for n in ("read_A", "read_J", "read_P", "read_P2"):
    if not os.path.exists(f"{W}/{n}_out.json"): continue
    for x in json.load(open(f"{W}/{n}_out.json"))["rows"]:
        i, w = x["id"], f"{n}_out.json, the second reader."
        if i in GONE: r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", f"{n}_out.json: {GONE[i]}."); continue
        for z in x.get("faults", []) or []:
            k, v = z["field"], z["correct"]
            if (i, k) in SKIP: continue
            v = OVER.get((i, k), v) if "OVER" in globals() else v
            if k == "setting": r(f"s{i}", "correct-cell", "--table", T, "--row", i, "--set", "setting=" + v, "--reason", w)
            elif k == "role": r(f"r{i}", "amend-extraction", "--extraction-id", i, "--field", "figure_role", "--value", v, "--reason", w)
            elif k == "echo_of": r(f"e{i}", "amend-extraction", "--extraction-id", i, "--field", "echo_of", "--value", v, "--reason", w)
            elif k in ("groups",): pass
            else: print("BY HAND", i, k, str(v)[:200])
for i in (8040, 8044, 8045, 8055): r(f"g{i}", "add-lens-link", "--extraction-id", i, "--needs", "A-TACTILE", "--basis", "context", "--basis-text", "tactile arrow", "--basis-reason", "The arrow is there to be felt")
r.end()
