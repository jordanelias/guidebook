"""The last reader's faults, applied in the reader's words. Resumable: fix3_ids.json."""
from lib import *
r = Run("fix3_ids")
for x in json.load(open(W + "/final_out.json"))["rows"]:
    for z in x.get("faults", []):
        i = x["id"]; print(i, z["field"], "|", z["correct"])
        if "--go" not in sys.argv: continue
        if z["field"] == "setting": r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + z["correct"], "--reason", "final_out.json, the last reader.")
        if z["field"] == "where": r(f"w{i}", "amend-extraction", "--extraction-id", i, "--field", "source_section", "--value", z["correct"], "--reason", "final_out.json, the last reader.")
r.end()
