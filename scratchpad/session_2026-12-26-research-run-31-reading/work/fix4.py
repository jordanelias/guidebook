"""The faults of the reading after the adjudication; the words on the goggles are put right in every row that has them. Resumable: fix4_ids.json."""
import sqlite3
from lib import *
r = Run("fix4_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); ids = []
A = {x["id"]: x for x in json.load(open(W + "/qc_rows_out.json"))["rows"]}
for i in (9923, 9884): r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + [f["correct"] for f in A[i]["faults"] if f["field"] == "setting"][0], "--reason", "The last reader found the condition wrong")
for i, s in c.execute("select extraction_id,setting from source_value_extractions where ref_id='REF-00522' and retired_at is null and setting like '%goggles that blur the sight%'").fetchall():
    r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + s.replace("goggles that blur the sight", "simulation goggles"), "--reason", "The last reader: the source says simulation goggles, not that they blur the sight")
r.end()
