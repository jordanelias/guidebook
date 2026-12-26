"""The question beside the ramp answer for people who walk names the Danish handbook's gentler ramp. Resumable: questions_ids.json."""
import sqlite3
from lib import *
r = Run("questions_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); d = c.execute("select detail from determination_gates where gate_id=27").fetchone()[0]
ADD = " A Danish handbook on streets of 2023 has a gentler ramp of at most 1:25 (4 percent), in advice it gives for people with a physical impairment who use no aid among others; a ramp of up to 1:20 it wants broken by a landing every 12 m, with rails on both sides and a stair beside it if it is long. It names no test."
if r("q27", "resolve-determination-gate", "--gate-id", 27, "--rationale", "It did not name the gentler ramp that the Danish handbook (REF-01270) has for people who walk; written again with it"): r("n27", "raise-determination-gate", "--verdict", "QUESTION", "--parameter-id", 3, "--icf", "d450", "--detail", d + ADD)
r.end()
