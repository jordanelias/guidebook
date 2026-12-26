"""Second round: 'signalled' said too little where the report says 'controlled', which takes in zebra crossings (PDF p. 20). Each row looked at; rows on buttons, lights and sounds keep 'signalled'. Resumable: fix2_ids.json."""
from lib import *
import sqlite3
r = Run("fix2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
G = "controlled crossings (signals or zebra)"; O = "a controlled crossing (signals or zebra)"
X = {7376: ("there is no signalled crossing", "there is no controlled crossing (signals or zebra)"), 7387: ("a street crossing, signalled or not", "a street crossing, controlled by signals or a zebra or not"), 7394: ("signalled crossings, sometimes", G + ", sometimes"),
 7419: ("a crossing, signalled or not", "a crossing, controlled by signals or a zebra or not"), 7421: ("signalled crossings", G), 7424: ("signalled crossings", G), 7446: ("signalled crossings", G), 7447: ("signalled crossings", G), 7448: ("a signalled crossing", O), 7452: ("signalled crossings", G), 7473: ("signalled crossings", G), 7477: ("signalled crossings", G)}
for i, (a, b) in X.items():
    s = c.execute("select setting from source_value_extractions where extraction_id=?", (i,)).fetchone()[0]
    if f"s{i}" in r.d: continue
    assert s.count(a) == 1, (i, s)
    r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + s.replace(a, b), "--reason", "Second round of readings (work/again_1_out.json): the report says 'controlled', which takes in zebra crossings (PDF p. 20).")
r.end()
