from lib import *
r = Run("fix7_ids"); d = {x["id"]: x for x in json.load(open(W + "/qc_rows_out.json"))["rows"]}
r("s7625", "correct-cell", "--table", "source_value_extractions", "--row", 7625, "--set", "setting=" + d[7625]["faults"][0]["correct"], "--reason", "qc_rows_out.json: the reader's words.")
for i, need, text, why, ref in ((7625, "A-EFFORT", "luiskan kaltevuus", "Concerns the effort of moving a wheelchair or of walking with difficulty over a slope", "REF-01161"), (7626, "A-REACH", "kääntymistila", "Said of the way of a person who uses a wheelchair or a walking frame with wheels", "REF-00468")):
    for f, v in (("--identity", "MOB"), ("--icf", "d465"), ("--needs", need)): r(f"l{i}{v}", "add-lens-link", "--extraction-id", i, f, v, "--basis", "context", "--basis-text", text, "--basis-reason", why, "--connection-ref", ref)
r.end()
