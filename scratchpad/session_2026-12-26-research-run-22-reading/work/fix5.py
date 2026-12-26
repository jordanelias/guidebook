import sqlite3
from lib import *
r = Run("fix5_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); ids = [671]
for x in json.load(open(W + "/again_F_out.json"))["rows"]:
    for z in x.get("faults", []):
        if z["field"] != "setting": print("OTHER", x["id"], z); continue
        r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + z["correct"], "--reason", "again_F_out.json: the reader's words."); ids.append(x["id"])
for i in (7558, 7559):
    s = c.execute("select setting from source_value_extractions where extraction_id=?", (i,)).fetchone()[0]
    r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + s.replace("that must have a lift and has homes", "that has homes"), "--reason", "again_F_out.json: section 9, paragraph 3 does not itself say that the building must have a lift."); ids.append(i)
r.end(); print(*sorted(set(ids)))
