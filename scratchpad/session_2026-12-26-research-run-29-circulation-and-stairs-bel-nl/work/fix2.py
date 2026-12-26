"""The faults of the second reading round, in the reader's words. Resumable: fix2_ids.json."""
from lib import *
r = Run("fix2_ids"); WHY = "Second reading of run 29, second round: "
for x in json.load(open(W + "/again_1_out.json"))["rows"]:
    for z in ([] if x["ok"] else x["faults"]):
        if z["field"] == "setting": r(f"set{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + z["correct"], "--reason", WHY + z["problem"])
        if z["field"] == "role": r(f"role{x['id']}", "amend-extraction", "--extraction-id", x["id"], "--field", "figure_role", "--value", z["correct"], "--reason", WHY + z["problem"])
r.end()
