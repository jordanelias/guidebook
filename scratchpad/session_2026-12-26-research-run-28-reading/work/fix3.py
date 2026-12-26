"""The faults of the second reading. Resumable: fix3_ids.json."""
import sqlite3
from lib import *
r = Run("fix3_ids"); WHY = "Second reading of the changed rows, run 28: "; c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
r("g9231", "retire-extraction", "--extraction-id", 9231, "--reason", WHY + "a louder telephone is no sound system for a room; written again under volume controls")
r("g9199", "retire-extraction", "--extraction-id", 9199, "--reason", WHY + "the words are about finding a control by touch, not about a display; written again there")
for l, in c.execute("select link_id from v_live_lens_links where extraction_id=9225").fetchall(): r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", WHY + "the passage is about reading while seated, not about reaching")
r("nl", "add-lens-link", "--extraction-id", 9225, "--identity", "MOB", "--basis", "named_in_text", "--basis-text", "iemand die neerzit")
r.end()
