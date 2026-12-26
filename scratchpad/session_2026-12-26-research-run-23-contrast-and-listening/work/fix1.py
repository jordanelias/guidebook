"""The second reader's faults, applied. Resumable: fix1_ids.json."""
from lib import *
r = Run("fix1_ids"); why = "read_1_out.json, the second reader."
F = {x["id"]: {z["field"]: z["correct"] for z in x.get("faults", [])} for x in json.load(open(W + "/read_1_out.json"))["rows"]}
for i in (7636, 7652): r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + F[i]["setting"], "--reason", why)
for i in (7645, 7652): r(f"m{i}", "amend-extraction", "--extraction-id", i, "--field", "measurement_paradigm", "--value", F[i]["measured"], "--reason", why)
r("x7640", "retire-extraction", "--extraction-id", 7640, "--reason", "read_1_out.json: the harm mark was missing and the setting said more than the source; written again.")
r("x7651", "retire-extraction", "--extraction-id", 7651, "--reason", "read_1_out.json: the text layer prints a sign for one quarter where the page has an equals sign, and it stood in the value; written again.")
for i in (7631, 7632): r(f"a{i}", "add-lens-link", "--extraction-id", i, "--needs", "A-AT", "--basis", "context", "--basis-text", dict([(7631, "removing telecoils from hearing devices"), (7632, "Telecoil is an essential accessibility feature")])[i], "--basis-reason", "The loop reaches people through the coil in their own hearing aid")
r.end()
