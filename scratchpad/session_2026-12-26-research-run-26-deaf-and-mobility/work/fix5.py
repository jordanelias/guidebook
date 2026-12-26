"""Settings of two lift rows in the reader's words (lifts_out.json). Resumable: fix5_ids.json."""
from lib import *
r = Run("fix5_ids")
for x in json.load(open(W + "/lifts_out.json"))["rows"]:
    for z in x.get("faults", []) or []: r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + z["correct"], "--reason", "lifts_out.json, the second reader.")
r.end()
