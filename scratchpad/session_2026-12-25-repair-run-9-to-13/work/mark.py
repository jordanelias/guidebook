"""After the last look (again_E_out.json, again_F_out.json): marks what the reader found right as it stands; a setting still incomplete takes that reader's words and stays preliminary, the rest is printed. Resumable: mark_ids.json."""
from lib import *
r = Run("mark_ids")
for p in "EF":
    for x in json.load(open(f"{W}/again_{p}_out.json"))["rows"]:
        if x["ok"]: r(f"m{x['id']}", "amend-extraction", "--extraction-id", x["id"], "--field", "extraction_status", "--value", "verified", "--reason", f"Read as it stands, after correction, by an instance that wrote neither the figure nor the correction (scratchpad/{S}/work/again_{p}_out.json).")
        else:
            for f in x.get("faults") or []:
                if f["field"] == "setting": r(f"again{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", "Last reader: " + f["problem"][:400])
                else: print(x["id"], f)
r.end()
