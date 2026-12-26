"""The one fault of the third reading. Resumable: fix3_ids.json."""
import sqlite3
from lib import *
r = Run("fix3_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
for k, z in c.execute("select link_id,coalesce(icf_code,needs_code) from v_live_lens_links where extraction_id=10231 and (icf_code='d465' or needs_code='A-EFFORT')").fetchall(): r(f"d{z}", "retire-lens-link", "--link-id", k, "--reason", "The third reader: the reason belongs to the next sentence, on landings")
r.end()
