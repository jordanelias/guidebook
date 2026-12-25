"""Takes the two corrections of the third reading (again_3). Resumable: fix3_ids.json."""
from lib import *
r = Run("fix3_ids"); rows_ = json.load(open(W + "/row_ids.json"))
f = [y["faults"][0] for y in json.load(open(f"{W}/again_3_out.json"))["rows"] if y["id"] == 5029][0]
r("s5029", "correct-cell", "--table", "source_value_extractions", "--row", 5029, "--set", "setting=" + f["correct"], "--reason", "Third reader (again_3_out.json): " + f["problem"][:300])
r("out", "retire-extraction", "--extraction-id", 5036, "--reason", f"Third reader: the clause is about lamp posts that show a change of direction, not about finding an object with a cane. Written anew as {rows_['b.lamp2']['extraction_id']}.")
r.end()
