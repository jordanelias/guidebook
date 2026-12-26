"""The figures written again tied to the condition of the test; the gap on the guide completed. Resumable: fix2_ids.json."""
from lib import *
r = Run("fix2_ids"); B = json.load(open(W + "/row_ids_B.json")); C = json.load(open(W + "/row_ids_B2.json")); P = json.load(open(W + "/post_ids.json"))
for k in ("c1", "c2"):
    r("co " + k, "relate-extraction", "--from", C[k]["extraction_id"], "--relation", "condition_on", "--stated", "named", "--to-extraction", B["b1"]["extraction_id"], "--quote", "In the complex environment, a large reverberant room (dimensions 15 × 8.5 × 2.8 m) with a reverberation time (T 30 ) of approximately 0.5 s was simulated")
r("g1", "amend-gap", "--gap-id", P["g1"]["gap_id"], "--append-note", "Also without a row: the part of a window that opens at least 800 mm above the floor, with safety glass below that; a sign that the rings of a hob are still hot; clear markings on an oven; an arrow of 900 mm beside the front door in the drawing of p. 6, which does not say what it measures (the text gives 1000 mm for the handle).")
r.end()
