"""The two faults of the last reading, in its reader's words; the titles reviewed. Resumable: fix3_ids.json."""
from lib import *
r = Run("fix3_ids")
d = json.load(open(W + "/last_out.json"))
for x in d["rows"]:
    for z in x.get("faults", []): r(f"set{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + z["correct"], "--reason", f"Last reading of run 27: {z['problem']}")
for t in d["titles"]: r(f"t{t['id']}", "review-translation", "--translation-id", t["id"], "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "Claude, last reading instance of run 27", "--reason", f"Read against the title page of the source: scratchpad/{S}/work/last_out.json")
r.end()
