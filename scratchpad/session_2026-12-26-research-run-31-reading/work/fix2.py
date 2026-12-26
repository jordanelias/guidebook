"""The faults of the second reading. Resumable: fix2_ids.json."""
import sqlite3
from lib import *
r = Run("fix2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
for n in ("k1", "k2"):
    for x in json.load(open(f"{W}/{n}_out.json"))["rows"]:
        for f in x.get("faults", []) if x["ok"] is False else []:
            if f["field"] == "setting": r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", "The second reader found the condition incomplete or wrong")
for i in (9792, 9793):
    if f"s{i}" not in r.d:
        s, = c.execute("select setting from source_value_extractions where extraction_id=?", (i,)).fetchone()
        r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + s + "; only where any part of the thing is less than 2.0 m above the ground", "--reason", "The second reader: the clause asks for guarding only there")
if "a9875" not in r.d:
    for k, in c.execute("select link_id from v_live_lens_links where extraction_id=9875 and identity_code='BLIND'").fetchall(): r("d9875", "retire-lens-link", "--link-id", k, "--reason", "The reason belongs to the next row")
    r("a9875", "add-lens-link", "--extraction-id", 9875, "--identity", "BLIND", "--basis", "context", "--basis-text", "people with VI", "--basis-reason", "A person who sees little finds no direction to go by")
for i, w in ((9946, "Filed under an edge that is followed; the sentence is about corridors"), (9947, "Filed under a line on the floor; the source does not say where the arrows are"), (9950, "Filed under contrast of furniture; the sentence is about surfaces"), (9953, "Filed under contrast of furniture; the sentence is about contrast at large")): r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", w + ". Written again")
r.end()
