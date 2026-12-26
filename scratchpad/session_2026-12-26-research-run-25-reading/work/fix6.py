"""The last reader's faults. Resumable: fix6_ids.json."""
from lib import *
r = Run("fix6_ids"); w = "last_out.json, the last reader."
r("x", "retire-extraction", "--extraction-id", 8106, "--reason", "last_out.json: filed under the heading before its own; written again.")
r("s8070", "correct-cell", "--table", "source_value_extractions", "--row", 8070, "--set", "setting=" + next(z["correct"] for x in json.load(open(W + "/last_out.json"))["rows"] if x["id"] == 8070 for z in x["faults"]), "--reason", w)
r.end()
