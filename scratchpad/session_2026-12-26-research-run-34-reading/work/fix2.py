"""Three settings named as wrongly prefixed, the scan note, a gap. Resumable: fix2_ids.json."""
from lib import *
import sqlite3
r = Run("fix2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
for i in (10890, 10891, 10892):
    s = c.execute("select setting from source_value_extractions where extraction_id=?", (i,)).fetchone()[0]
    r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + s.replace("local plans in Denmark (2025); advice of", "buildings in Denmark (2025); advice of"), "--reason", "The second reader: the passage does not speak of local plans")
sid, n = c.execute("select scan_id, notes from source_scans where ref_id='REF-01269' and created_by_session=?", (S,)).fetchone()
r("scan", "correct-cell", "--table", "source_scans", "--row", sid, "--set", "notes=" + n + " For every area of the chapters on bedroom and bathroom, the floor for a single transfer included, the guide says that corners not used are left out and that room for other furniture and equipment comes on top (pages 40 and 74), and that the bathroom's measures assume a door that opens outwards or slides (page 38).", "--reason", "A condition of the whole source, named by the second readers")
r("ga", "add-gap", "--category", "ST", "--priority", "P3", "--section", "REF-01268", "--jurisdiction", "DNK", "--language", "DA", "--distinct-from", "GAP-1330", "GAP-430", "GAP-1343", "--description", "REF-01268 (page 9) says that people with allergy, asthma or a chronic lung disease are to be thought of when building materials and planting are chosen. No provision held is about building materials or plants that set off an allergy.")
r.end()
