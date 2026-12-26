"""The four ramp lengths filed under colour temperature, and the three slopes tied to them, withdrawn; rows_L.txt writes them again under ramp run length. Resumable: fix0_ids.json."""
from lib import *
r = Run("fix0_ids"); H = json.load(open(W + "/row_ids_H.json")); WHY = "Filed under the wrong quantity: a length of a ramp under colour temperature, a number misread by the author (issue loader-wrong-parameter-number); written again under ramp run length"
for t in ("e22.1", "e23.1", "e24.1"): r(t, "retire-extraction", "--extraction-id", H[t]["extraction_id"], "--reason", "Tied by a condition to a length filed under the wrong quantity (issue loader-wrong-parameter-number); written again with the right one")
for t in ("e20.2", "e22.2", "e23.2", "e24.2"): r(t, "retire-extraction", "--extraction-id", H[t]["extraction_id"], "--reason", WHY)
r.end()
