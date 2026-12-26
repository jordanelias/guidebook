"""The third reader's own words for the scope of the Norwegian rows. Resumable: fix5_ids.json."""
from lib import *
r = Run("fix5_ids")
for x in json.load(open(W + "/again_3_out.json"))["rows"]:
    for f in x.get("faults") or []: r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", "Third reading: two conditions of the exempted small dwelling were missing; the reader's words.")
r.end()
