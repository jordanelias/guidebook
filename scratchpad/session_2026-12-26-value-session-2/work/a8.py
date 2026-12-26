"""The second reader's corrections of older rows, copied from its answer. Resumable: a8_ids.json."""
from lib import *
r = Run("a8_ids"); OUT = "scratchpad/session_2026-12-26-value-session-2/work/read_B_out.json"
for x in json.load(open(R + "/" + OUT))["rows"]:
    if x["ok"] is False:
        for f in x["faults"]:
            if f["field"] == "setting": r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", f"Second reader ({OUT}): " + f["problem"])
            elif f["field"] == "comparator": r(f"c{x['id']}", "amend-extraction", "--extraction-id", x["id"], "--field", "comparator", "--value", f["correct"], "--reason", f"Second reader ({OUT}): " + f["problem"])
r("role3189", "amend-extraction", "--extraction-id", 3189, "--field", "figure_role", "--value", "claim", "--reason", f"Second reader ({OUT}): the clause itself asks for 2 cm at most, under the condition its relation names")
r.end()
