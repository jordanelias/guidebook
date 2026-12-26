"""The kind of door, or of edge, that each more accommodating figure holds for, tied to it; the length of a landing as a least value. Resumable: fix4_ids.json."""
from lib import *
r = Run("fix4_ids"); N = json.load(open(W + "/row_ids_N.json")); H = json.load(open(W + "/row_ids_H.json")); C = json.load(open(W + "/ctx.json"))["N"]
for k, h in (("n1", "h2.1"), ("n2", "h17"), ("n3", "h51"), ("n4", "h37.2")):
    r(k, "relate-extraction", "--from", H[h]["extraction_id"], "--to-extraction", N[k]["extraction_id"], "--relation", "condition_on", "--stated", "inferred", "--quote", C[k][1])
r("cmp8712", "amend-extraction", "--extraction-id", 8712, "--field", "comparator", "--value", ">=", "--reason", "The report to the rule gives 150 cm as the least length (reading of run 27, work/end_out.json)")
r.end()
