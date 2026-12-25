"""Takes the last readers' corrections word for word (again_1_out.json, again_2_out.json). What it changes stays preliminary: the adjudicator reads it. Resumable: fix2_ids.json."""
import sqlite3
from lib import *
r = Run("fix2_ids"); rows_ = json.load(open(W + "/row_ids.json")); g = lambda k: rows_[k]["extraction_id"]
for old, new in (("e.plh", "e.plh2"), ("e.plv", "e.plv2")): r("out " + old, "retire-extraction", "--extraction-id", g(old), "--reason", f"Last reader: about the height of platforms above the rail, not about a way beside a stair. Written anew as {g(new)}.")
for p in "12":
    for x in json.load(open(f"{W}/again_{p}_out.json"))["rows"]:
        for f in x.get("faults") or []:
            if f["field"] == "setting": r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", f"Last reader (again_{p}_out.json): " + f["problem"][:300])
for k, in sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]).execute("select link_id from extraction_lens_links where extraction_id=? and retired_at is null and coalesce(identity_code, icf_code, needs_code) in ('DEAF','b230','A-NOSOUND')", (g("q.ctl"),)).fetchall(): r(f"rl{k}", "retire-lens-link", "--link-id", k, "--reason", "The light marks where the button is; it does not stand in for a sound (last reader).")
r.end()
