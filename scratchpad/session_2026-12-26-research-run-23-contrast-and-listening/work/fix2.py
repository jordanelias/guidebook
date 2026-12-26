"""The second round's faults, applied. Resumable: fix2_ids.json."""
from lib import *
r = Run("fix2_ids"); F = {x["id"]: {z["field"]: z["correct"] for z in x.get("faults", [])} for x in json.load(open(W + "/again_1_out.json"))["rows"]}
r("s7657", "correct-cell", "--table", "source_value_extractions", "--row", 7657, "--set", "setting=" + F[7657]["setting"], "--reason", "again_1_out.json, the second reader.")
r("x7658", "retire-extraction", "--extraction-id", 7658, "--reason", "again_1_out.json: filed under speech understood, though it speaks of noise in the background, and half of the sentence was left out; written again.")
r.end()
