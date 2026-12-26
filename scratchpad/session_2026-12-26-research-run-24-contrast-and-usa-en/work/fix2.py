"""The third reader's faults, applied. Resumable: fix2_ids.json."""
from lib import *
r = Run("fix2_ids")
for x in json.load(open(W + "/again_1_out.json"))["rows"]:
    for z in x.get("faults", []):
        w = "again_1_out.json, the reader of the corrected rows."
        if z["field"] == "comparator": r(f"c{x['id']}", "amend-extraction", "--extraction-id", x["id"], "--field", "comparator", "--value", z["correct"], "--reason", w)
        if z["field"] == "setting": r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + z["correct"], "--reason", w)
r.end()
