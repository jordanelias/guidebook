"""The second reader's corrections of older rows, copied from its answer. Resumable: b3_ids.json."""
from lib import *
r = Run("b3_ids"); OUT = "scratchpad/session_2026-12-26-value-session-2/work/read_D_out.json"
for x in json.load(open(R + "/" + OUT))["rows"]:
    if x["ok"] is False:
        for f in x["faults"]:
            if f["field"] == "setting": r(f"d{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", f"Second reader ({OUT}): " + f["problem"])
            elif f["field"] == "comparator": r(f"c{x['id']}", "amend-extraction", "--extraction-id", x["id"], "--field", "comparator", "--value", f["correct"], "--reason", f"Second reader ({OUT}): " + f["problem"])
r.end()
