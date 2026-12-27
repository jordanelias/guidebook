from lib import *
"""The fault of the second round. Resumable: fix2_ids.json."""
r = Run("fix2_ids")
for y in json.load(open(f"{W}/q1_out.json"))["rows"]:
    if y["ok"] is False:
        for f in y["faults"]: print(f["correct"]); r(f"s{y['id']}", "correct-cell", "--table", "source_value_extractions", "--row", y["id"], "--set", "setting=" + f["correct"], "--reason", "The second reader: " + f["problem"][:300])
r.end()
