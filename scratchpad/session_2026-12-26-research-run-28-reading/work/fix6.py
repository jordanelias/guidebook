"""The faults of the reading after the adjudicator, in the reader's words. Resumable: fix6_ids.json."""
import sqlite3
from lib import *
r = Run("fix6_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); WHY = "Reading of run 28 after the adjudicator: "
for x in json.load(open(W + "/qc_rows_out.json"))["rows"]:
    for z in x.get("faults", []):
        if z["field"] == "setting": r(f"set{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + z["correct"], "--reason", WHY + z["problem"])
for i, old, f, new, a in ((8771, "d445", "--icf", "d465", ["--basis", "context", "--basis-text", "rolstoelgebruiker", "--basis-reason", "A person who sits looks at a screen from a lower eye level than one who stands"]),
    (8793, "A-REACH", "--needs", "A-EFFORT", ["--basis", "context", "--basis-text", "rolstoelgebruiker", "--basis-reason", "A long way from the car costs a person in a wheelchair effort"]),
    (9235, "A-TACTILE", "--needs", "A-NOSIGHT", ["--basis", "named_in_text", "--basis-text", "personen met een visuele beperking"])):
    for l, in c.execute("select link_id from v_live_lens_links where extraction_id=? and coalesce(icf_code,needs_code)=?", (i, old)).fetchall(): r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", WHY + "the reason or words given do not carry this group")
    r(f"nl{i}", "add-lens-link", "--extraction-id", i, f, new, *a)
r.end()
