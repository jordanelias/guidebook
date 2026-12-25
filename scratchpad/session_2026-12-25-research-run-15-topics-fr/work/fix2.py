"""Takes the corrections of the last reading (again_1, again_2), in the reader's words. Resumable: fix2_ids.json."""
import sqlite3
from lib import *
from load_rows import G
r = Run("fix2_ids"); rows_ = json.load(open(W + "/row_ids.json")); g = lambda k: rows_[k]["extraction_id"]
db = lambda q, *a: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute(q, a).fetchall()
OUT = {g("b.sidr"): ("the value held the condition only and not what is asked for.", "b.sidr2"), g("w.gls2"): ("the words cut out changed the sense: it is the combination that is to be avoided.", "w.gls3")}
for i, (why, new) in OUT.items(): r(f"out {i}", "retire-extraction", "--extraction-id", i, "--reason", f"Last reader: {why} Written anew as {g(new)}.")
for p in "12":
    for x in json.load(open(f"{W}/again_{p}_out.json"))["rows"]:
        for f in x.get("faults") or []:
            i, why = x["id"], f"Last reader (again_{p}_out.json): " + f["problem"][:300]
            if i in OUT: continue
            if f["field"] == "setting": r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + f["correct"], "--reason", why)
            elif f["field"] in ("role", "comparator", "echo_of"): r(f"a{i}", "amend-extraction", "--extraction-id", i, "--field", {"role": "figure_role"}.get(f["field"], f["field"]), "--value", f["correct"], "--reason", why)
for i in (g("b.best"),): r(f"x{i}", "amend-extraction", "--extraction-id", i, "--field", "root_ref_id", "--clear", "--reason", "Last reader: the root is the handbook named in echo_of.")
def drop(i, grp, why):
    codes = [G[grp][0], *G[grp][1], *G[grp][2]]
    for k, a, b, c in db("select link_id, identity_code, icf_code, needs_code from extraction_lens_links where extraction_id=? and retired_at is null", i):
        if (a or b or c) in codes: r(f"rl{k}", "retire-lens-link", "--link-id", k, "--reason", "Last reader: " + why)
drop(5028, "W", "the guide line itself serves people who are blind."); drop(5051, "P", "the words name only people who see badly.")
r.end()
