"""The faults of the reading again_1, applied. Resumable: fix3_ids.json."""
import re
s = open(__file__.replace("fix3", "fix1"), encoding="utf8").read()
from lib import *
import sqlite3
r = Run("fix3_ids"); T = "source_value_extractions"; w = "again_1_out.json, the second reader."
exec(s[s.index("def links"):s.index("GONE =")]); exec(s[s.index("def re_"):s.index("HOLD, SLIP")])
for x in json.load(open(f"{W}/again_1_out.json"))["rows"]:
    for z in x.get("faults", []) or []:
        if z["field"] == "setting": r(f"s{x['id']}", "correct-cell", "--table", T, "--row", x["id"], "--set", "setting=" + z["correct"], "--reason", w)
r("x8150", "retire-extraction", "--extraction-id", 8150, "--reason", "Its place named item 1 and the words stand in item 2; written again")
re_(8408, ["d510", "A-SELFCARE", "MOB"], "problems experienced by wheelchair users", "The guide is for homes of wheelchair users, some of whom do not feel heat or cannot draw back quickly", ["d420"])
r.end()
