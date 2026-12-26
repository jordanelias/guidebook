"""Corrections of the third reading (read_C_out.json, read_D_out.json). Resumable: c6_ids.json."""
import sqlite3
from lib import *
r = Run("c6_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); X = "source_value_extractions"
OUT = "Second reader (scratchpad/session_2026-12-26-value-session-3/work/read_C_out.json): "
AG = "against the way it swings (the door opens towards the person)"
for e, s in c.execute(f"select extraction_id, setting from {X} where retired_at is null and ref_id='REF-01161' and (setting like '%45 tests%' or setting like '%towards the side to which%')").fetchall():
    n = s.replace("45 tests", "45 test persons, seven of them with a rollator").replace("closing the door after going through towards the side to which it opens", "closing the door after going through " + AG).replace("going through towards the side to which the door opens", "going through " + AG)
    r(f"s{e}", "correct-cell", "--table", X, "--row", e, "--set", "setting=" + n, "--reason", OUT + "45 is the number of people, not of tests" + ("; the direction was reversed" if "towards the side" in s else ""))
r.end()
p = W + "/questions.json"; d = json.load(open(p))
for k, a, b in (("q3", "In an American test every wheelchair user got to the top of a ramp of 1:20, and almost half could not get to the top of one of 1:12.", "In an American test almost half the wheelchair users could not get to the top of a ramp of 1:12; those who failed were asked back to gentler ramps, and the three who still failed at 1:16 all got to the top at 1:20."), ("q9", "took the greatest effort or failed more often (27", "took the greatest effort or failed more often than at a door of 825 mm (27")):
    if b not in d[k]["text"]: assert a in d[k]["text"]; d[k]["text"] = d[k]["text"].replace(a, b)
json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
