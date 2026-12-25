"""Readers E and F (138 figures the first list had missed): their corrections in their words, on the adjudicated copy. Resumable: repair2_ids.json.
A figure a reader found right is marked on that report; a corrected one waits, preliminary, for the other reader's look (mark.py)."""
import sqlite3
from lib import *
r = Run("repair2_ids"); X = "source_value_extractions"
c = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]); c.row_factory = sqlite3.Row
one = lambda i: c.execute(f"select * from {X} where extraction_id=?", (i,)).fetchone()
rows = {(p, x["id"]): x for p in "EF" for x in json.load(open(f"{W}/read_{p}_out.json"))["rows"]}
am = lambda k, i, f, v, why: r(k, "amend-extraction", "--extraction-id", i, "--field", f, "--value", v, "--reason", why)
COND = ((3057, 222), (3058, 2858))   # the clear width that is measured so only while the rail stands out no further
for (p, i), x in rows.items():
    for f in x.get("faults") or []:
        if f["field"] == "setting": r(f"set{i}", "correct-cell", "--table", X, "--row", i, "--set", "setting=" + f["correct"], "--reason", "Second reader: " + f["problem"][:400])
r("set3084", "correct-cell", "--table", X, "--row", 3084, "--set", "setting=" + one(3084)["setting"].replace("living room, bedroom", "any habitable room"), "--reason", "The clause says habitable room, as for 3081 to 3083 (second reader).")
for i, frm in COND: 
    r(f"edge{i}", "relate-extraction", "--from", frm, "--to-extraction", i, "--relation", "condition_on", "--stated", "named", "--quote", one(i)["claim_text"])
    am(f"role{i}", i, "figure_role", "condition", "Second reader: " + next(f["problem"] for f in rows["E", i]["faults"] if f["field"] == "role")[:400])
am("role3970", 3970, "figure_role", "claim", "Second reader: the regulation asks for the 90 cm itself, a lower minimum for its own case.")
r("short4229", "relate-extraction", "--from", 4229, "--relation", "insufficient", "--to-label", "hearing devices as a shield against noise", "--to-kind", "unnamed", "--stated", "unnamed", "--quote", one(4229)["claim_text"])
r("harm4229", "correct-cell", "--table", X, "--row", 4229, "--set", "harm_finding=1", "--reason", "Second reader: the text says that noise is worse for people with a hearing disability, straight after 'Lärm stresst!'.")
for i, why in ((2742, "it is the length of all ramps of a path added up, and the subject is one flight"), (2744, "it is the length of all ramps of a path added up, and the subject is one flight"), (3088, "the figure stands in a drawing that is not held"), (3089, "the figure stands in a drawing that is not held"), (4229, "the harm mark is new and is to be read again")):
    am(f"st{i}", i, "extraction_status", "preliminary", f"Second reader: {why}.")
r("gap", "amend-gap", "--gap-id", "GAP-968", "--append-note", "ALSO, 2026-12-25 (work/read_E_out.json, read_F_out.json): 2742 and 2744 (9 m and 15 m) are the total length of all ramps of a path, landings left out, and need a parameter of their own; 3088 and 3089 (900 and 225 mm, Figure 6.2b of REF-01178) stand in a drawing whose page picture is not held: save PDF page 17, then read them.")
for (p, i), x in rows.items():
    if x["ok"]: am(f"ok{i}", i, "extraction_status", "verified", f"Read against the source by a second instance and found right (scratchpad/{S}/work/read_{p}_out.json).")
r.end()
