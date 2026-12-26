"""The settings the readers of the adjudicated rows found short, in the readers's own words. Resumable: fix3_ids.json."""
from lib import *
r = Run("fix3_ids")
for n, x in [(n, x) for n in ("qc_read", "last") for x in json.load(open(f"{W}/{n}_out.json"))["rows"]]:
    for f in x.get("faults") or []:
        if f["field"] == "setting": r(f"s{x["id"]}" + (".last" if n == "last" else ""), "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", "Reading of the adjudicated rows: a condition or exception was missing. The words are the reader's.")
r.end()
