"""The faults of the last reading before the critic: only one drinking fountain and one bottle station at each place is bound (3.8.2.8 (10) and (11)). Resumable: fix3_ids.json."""
from lib import *
import sqlite3
r = Run("fix3_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
r("x6612", "retire-extraction", "--extraction-id", 6612, "--reason", "Last reading: the term is a part that is worked; the clause is on where the station stands. Written anew.")
for i in (6264, 6265, 6266, 6267, 6611, 6259, 6260, 6261, 6262, 6263, 6610):
    s, = c.execute("select setting from source_value_extractions where extraction_id=?", (i,)).fetchone()
    for a in ("station for filling water bottles", "drinking fountain"):
        if s.startswith(a): n = a + ", at least one at each place that has any," + s[len(a):]
    r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + n, "--reason", "Last reading: by 3.8.2.8 (10) and (11) only one of them at each place must follow the rule.")
r.end()
