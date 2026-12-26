"""Corrections of the fourth packet (read_E_out.json). Resumable: c8_ids.json."""
import sqlite3
from lib import *
r = Run("c8_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); X = "source_value_extractions"
OUT = "Second reader (scratchpad/session_2026-12-26-value-session-3/work/read_E_out.json): "
for e in (1871, 1876):
    s = c.execute(f"select setting from {X} where extraction_id=?", (e,)).fetchone()[0]
    if "against the way it swings" not in s: r(f"s{e}", "correct-cell", "--table", X, "--row", e, "--set", "setting=" + s + "; going through against the way it swings (the door opens towards the person)", "--reason", OUT + "the direction was left out")
r("n1963d465", "add-lens-link", "--extraction-id", 1963, "--icf", "d465", "--basis", "heading", "--basis-text", "rullator")
r.end()
