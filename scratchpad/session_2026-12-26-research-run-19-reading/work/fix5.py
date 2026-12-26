"""Two settings the final reading found short, in the reader's words. Resumable: fix5_ids.json."""
from lib import *
r = Run("fix5_ids")
for x in json.load(open(W + "/final_out.json"))["rows"]:
    for f in x.get("faults") or []: r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", "Final reading: " + f["problem"][:400])
r.end()
