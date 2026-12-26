import sqlite3
from lib import *
r = Run("fix6_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
B = " (of housing, the common rooms of blocks of flats, and buildings changed to housing)"
for x in json.load(open(W + "/last_out.json"))["rows"]:
    for z in x.get("faults", []): r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + z["correct"], "--reason", "last_out.json: the reader's words.")
for i, s in c.execute("select extraction_id, setting from source_value_extractions where ref_id='REF-01017' and retired_at is null and loc_section in ('§ 8','§ 11','§ 12','§ 13') and extraction_id<>7572").fetchall():
    if B in s: r(f"b{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + s.replace(B, ""), "--reason", "last_out.json, on 7572: this section does not bind housing, so the words on housing are taken out.")
r.end()
