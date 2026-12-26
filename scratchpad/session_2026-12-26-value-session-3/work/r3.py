"""Corrections of the reading of the repairs (read_G_out.json). Resumable: r3_ids.json."""
import sqlite3
from lib import *
r = Run("r3_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
OUT = "Second reader (scratchpad/session_2026-12-26-value-session-3/work/read_G_out.json): "
i = json.load(open(W + "/r1_ids.json"))["one"]["extraction_id"]; st = c.execute("select setting from source_value_extractions where extraction_id=?", (i,)).fetchone()[0]
A, B = "the same person had no such trouble with 45, 40 and 35 cm,", "the same person had no trouble with 45 cm and less trouble with 40 and 35 cm,"
if A in st: r("s", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + st.replace(A, B), "--reason", OUT + "table C-4 shows some trouble at 40 and 35 cm")
r("n", "add-lens-link", "--extraction-id", i, "--icf", "d445", "--basis", "heading", "--basis-text", "rullestol")
rel = json.load(open(W + "/r1_ids.json"))["same"]["relation_id"]; why, q = c.execute("select judged_reason, quote from extraction_relations where relation_id=?", (rel,)).fetchone()
A = "had trouble at 500 mm and not at 350 to 450, but"; assert A in why
r("w", "relate-extraction", "--withdraw", rel, "--withdrawn-reason", OUT + "the reason said that the person had no trouble at 350 to 450 mm; at 350 and 400 there was some, less than at 500")
r("same", "relate-extraction", "--from", 2600, "--relation", "same_case_as", "--to-extraction", 8814, "--judged-reason", why.replace(A, "had more trouble at 500 mm than at 350 to 450, but"), "--quote", q)
r.end()
p = W + "/questions.json"; d = json.load(open(p))
for k, a, b in (("q30", "the same sheet draws 1200 mm", "the Swedish sheet draws 1200 mm"), ("q34", "gives 5 percent as the most for a ramp.", "gives 5 percent as the most for a ramp over up to 6 m.")):
    if b not in d[k]["text"]: assert a in d[k]["text"]; d[k]["text"] = d[k]["text"].replace(a, b)
json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
