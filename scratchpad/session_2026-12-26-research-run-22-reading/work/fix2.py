from lib import *
r = Run("fix2_ids"); d = {x["id"]: x for x in json.load(open(W + "/read_D_out.json"))["rows"]}
for i in (2240, 2241, 1382):
    for z in d[i]["faults"]:
        if z["field"] == "setting": r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + z["correct"], "--reason", "read_D_out.json: the reader's words.")
w = "read_D_out.json: the booklet gives the seat height as its own and says only that its demands agree in the main with NS 11001-1; it does not take the figure from it."
r("e1725", "amend-extraction", "--extraction-id", 1725, "--field", "echo_of", "--clear", "--reason", w)
r("r1725", "amend-extraction", "--extraction-id", 1725, "--field", "root_ref_id", "--value", "REF-01156", "--reason", w)
r("t671", "amend-extraction", "--extraction-id", 671, "--field", "root_type", "--value", "untraced", "--reason", "read_D_out.json: the table names no standard, and at 50 cubic metres the formula gives about 0.30 s, not the 0.35 s the text reckons from DIN 18041: that the formula is the standard's is not shown.")
r.end()
