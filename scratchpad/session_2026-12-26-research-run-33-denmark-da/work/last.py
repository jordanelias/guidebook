"""The two questions beside room at a door, put right on table C-4 after the last reader. Resumable: last_ids.json."""
import sqlite3
from lib import *
r = Run("last_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); d = dict(c.execute("select gate_id, detail from determination_gates where gate_id in (30,60)"))
a = d[60].replace("had some trouble with 450 or 500 mm and none with 350 to 400.", "had some trouble with 450 or 500 mm and none with 350 to 400; four, three in wheelchairs and one with a rollator, had it the other way round. No clear line can be drawn between these widths."); assert a != d[60]
b = d[30].replace("one found the door hard to close with 250 mm beside it and two had trouble getting through with 50 mm.", "one found the door hard to close with 250 mm beside it; with 50 mm five had trouble and two of them could not get through."); assert b != d[30]
r("q60", "resolve-determination-gate", "--gate-id", 60, "--rationale", "It named the people who did worse with the most room and not the four who did better with it; written again with both (table C-4 of the test)")
r("n60", "raise-determination-gate", "--verdict", "QUESTION", "--parameter-id", 30, "--identity", "MOB", "--icf", "d465", "--needs", "A-REACH", "--detail", a)
r("q30", "resolve-determination-gate", "--gate-id", 30, "--rationale", "It said that two people had trouble with 50 mm; the table of the test shows five, two of whom could not get through")
r("n30", "raise-determination-gate", "--verdict", "QUESTION", "--parameter-id", 30, "--icf", "d450", "--detail", b)
r.end()
