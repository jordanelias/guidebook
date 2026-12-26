"""The faults of the second round of readers, in their own words. Resumable: fix2_ids.json."""
import sqlite3
from lib import *
r = Run("fix2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
r("x7274", "retire-extraction", "--extraction-id", 7274, "--reason", "Second round: the words broke off before 'if desired'. Written anew.")
r("x7328", "retire-extraction", "--extraction-id", 7328, "--reason", "Second round: on the page the mark of 800 to 1000 mm ends at the lower edge of the hand dryer and the dispensers, not at the shelf, which has no figure.")
for n in range(1, 6):
    for x in json.load(open(f"{W}/again_{n}_out.json"))["rows"]:
        for f in x.get("faults") or []:
            if x["id"] in (7274, 7328): continue
            why = f"Second round ({W[21:]}/again_{n}_out.json): " + f["problem"]
            if f["field"] == "setting": r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", why)
            elif f["field"] == "where": r(f"w{x['id']}", "amend-extraction", "--extraction-id", x["id"], "--field", "source_section", "--value", f["correct"], "--reason", why)
            else: print(x["id"], f["field"], f["correct"])
if "g7104" not in r.d:
    for l, i, f, n in c.execute("select link_id,identity_code,icf_code,needs_code from v_live_lens_links where extraction_id=7104").fetchall():
        fl, v = ("--identity", i) if i else ("--icf", f) if f else ("--needs", n)
        r(f"g7104-{v}", "retire-lens-link", "--link-id", l, "--reason", "Second round: the reason was that of a glazed door panel; here the passage is about reading a meter."); r(f"g7104+{v}", "add-lens-link", "--extraction-id", 7104, fl, v, "--basis", "context", "--basis-text", "a person sitting or standing", "--basis-reason", "A person who sits in a wheelchair must be able to read it")
    r.d["g7104"] = {}
s = json.load(open(W + "/scan_ids.json"))["scan"]["scan_id"]; o = c.execute("select notes from source_scans where scan_id=?", (s,)).fetchone()[0]
r("scan", "correct-cell", "--table", "source_scans", "--row", s, "--set", "notes=" + o + " Two labels typed by eye in the saved text are wrong: in Diagram 16 the 800 to 1000 mm belong to the hand dryer and the dispensers, not to the shelf; in Diagram 19 the 1400 mm belong to the clothes hook, and the upright rail is marked at its lower end only.", "--reason", "Found by the second readers on the page pictures.")
r.end()
