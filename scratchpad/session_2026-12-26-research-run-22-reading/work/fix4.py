import sqlite3
from lib import *
r = Run("fix4_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
r("e671", "amend-extraction", "--extraction-id", 671, "--field", "echo_of", "--clear", "--reason", "again_C_out.json: the table names no standard beside the formula, and its result differs from that of DIN 18041.")
r("c671", "amend-extraction", "--extraction-id", 671, "--field", "comparator", "--value", "<=", "--reason", "again_C_out.json: the page image (p0017) prints the sign for at most.")
i = c.execute("select relation_id from extraction_relations where from_extraction_id=7600").fetchone()[0]
r("r7600", "correct-cell", "--table", "extraction_relations", "--row", i, "--set", "quote=National Building Code of Canada (NBC) and National Fire Code (NFC) do not mandate universal inclusion of visual or vibrating alerts", "--set", "stated=named", "--reason", "again_C_out.json: the sentence names both codes.")
r.end()
