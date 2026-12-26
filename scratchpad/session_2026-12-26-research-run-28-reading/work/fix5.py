"""The faults of the last reading. 9115 was faulted a third time and stays preliminary. Resumable: fix5_ids.json."""
import sqlite3
from lib import *
r = Run("fix5_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); WHY = "Last reading before the critic, run 28: "
for x in json.load(open(W + "/last_out.json"))["rows"]:
    for z in x.get("faults", []):
        if z["field"] == "setting": r(f"set{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + z["correct"], "--reason", WHY + z["problem"])
for l, in c.execute("select link_id from v_live_lens_links where extraction_id=9234").fetchall(): r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", WHY + "amplification makes the sound louder with or without a hearing aid")
for f, v in (("--identity", "DEAF"), ("--icf", "b230")): r("nl" + v, "add-lens-link", "--extraction-id", 9234, f, v, "--basis", "context", "--basis-text", "slechthorenden", "--basis-reason", "Louder speech is easier to hear for a person who is hard of hearing")
r.end()
