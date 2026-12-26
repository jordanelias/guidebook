"""Two faults of the reading qc_rows, applied. Resumable: fix6_ids.json."""
from lib import *
r = Run("fix6_ids"); w = "qc_rows_out.json, the second reader."
s = next(z["correct"] for x in json.load(open(W + "/qc_rows_out.json"))["rows"] if x["id"] == 8417 for z in x["faults"])
r("s8417", "correct-cell", "--table", "source_value_extractions", "--row", 8417, "--set", "setting=" + s, "--reason", w)
r("d8199", "amend-extraction", "--extraction-id", 8199, "--field", "device_class", "--value", "mixed", "--reason", w)
r.end()
