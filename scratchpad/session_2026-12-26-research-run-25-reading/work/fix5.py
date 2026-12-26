"""The reader of the corrected rows, applied in the reader's words. Resumable: fix5_ids.json."""
from lib import *
r = Run("fix5_ids"); w = "again_1_out.json, the reader of the corrected rows."
r("root", "amend-extraction", "--extraction-id", 8041, "--field", "root_type", "--value", "untraced", "--reason", w)
for x in json.load(open(W + "/again_1_out.json"))["rows"]:
    for z in x.get("faults", []) or []:
        i, k, v = x["id"], z["field"], z["correct"]
        if k == "setting": r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + v, "--reason", w)
        if k == "role": r(f"r{i}", "amend-extraction", "--extraction-id", i, "--field", "figure_role", "--value", v, "--reason", w)
        if k == "echo_of": r(f"e{i}", "amend-extraction", "--extraction-id", i, "--field", "echo_of", "--clear", "--reason", w)
r.end()
