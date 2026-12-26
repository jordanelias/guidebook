"""The second reader's corrections of older rows, copied from its answer. Resumable: a7_ids.json."""
from lib import *
r = Run("a7_ids"); OUT = "scratchpad/session_2026-12-26-value-session-2/work/read_A_out.json"
for x in json.load(open(R + "/" + OUT))["rows"]:
    if x["ok"] is False and x["id"] < 8420:
        for f in x["faults"]:
            if f["field"] == "setting": r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", f"Second reader ({OUT}): " + f["problem"])
            elif f["field"] == "comparator": r(f"c{x['id']}", "amend-extraction", "--extraction-id", x["id"], "--field", "comparator", "--value", f["correct"], "--reason", f"Second reader ({OUT}): " + f["problem"])
r.end()
