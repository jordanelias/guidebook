"""The fault of the last reading: the groups of row 11463. Resumable: fix3_ids.json."""
import sqlite3
from lib import *
r = Run("fix3_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
r.d.setdefault("old", [x[0] for x in c.execute("select link_id from v_live_lens_links where extraction_id=11463")])
for l in r.d["old"]: r(f"r{l}", "retire-lens-link", "--link-id", l, "--reason", "Its reason says that the passage is about finding the way; it is about leaving a building in danger")
for f, v in (("--identity", "ID"), ("--icf", "b164"), ("--needs", "A-PLAIN")):
    r("a" + v, "add-lens-link", "--extraction-id", 11463, f, v, "--basis", "context", "--basis-text", "personas con discapacidad intelectual o del desarrollo", "--basis-reason", "The guide is made by the movement of people with intellectual or developmental disabilities, whose teams judge the place", "--connection-ref", "REF-01273")
r.end()
