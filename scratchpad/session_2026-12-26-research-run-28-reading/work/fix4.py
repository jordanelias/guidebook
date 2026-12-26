"""Settings in the words of the second reading. Resumable: fix4_ids.json."""
from lib import *
r = Run("fix4_ids")
for x in json.load(open(W + "/again_1_out.json"))["rows"]:
    for z in x.get("faults", []):
        if z["field"] == "setting": r(f"set{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + z["correct"], "--reason", "Second reading of the changed rows, run 28: " + z["problem"])
r.end()
