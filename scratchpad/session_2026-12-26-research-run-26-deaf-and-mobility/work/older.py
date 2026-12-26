"""Rows 248 and 249 (skimmed before) checked against the whole text; the condition of the cafeteria test tied to its figures. Resumable: older_ids.json."""
from lib import *
r = Run("older_ids"); g = lambda f: json.load(open(f"{W}/row_ids_{f}.json")); B = g("B")
GJ = "the higher standard in Japan, for buildings whose owner asks to have the plan approved, so not binding on others"
for i, s in ((248, f"ramp indoors higher than 75 cm that replaces a stair or stands beside one, used by many people; not where the minister has found that wheelchair users are not hindered; {GJ}"),
             (249, f"ramp steeper than 1:20 and higher than 75 cm on a path on the plot of a building used by many people; where the lie of the land makes it hard on the way from the street, only from the place where cars set people down; not where the minister has found that wheelchair users are not hindered; {GJ}")):
    r(f"m{i}", "amend-extraction", "--extraction-id", i, "--field", "extraction_method", "--value", "full-read", "--reason", "Read again in the whole ordinance on 2026-12-26; value and words stand")
    r(f"s{i}", "amend-extraction", "--extraction-id", i, "--field", "setting", "--value", s, "--reason", "The setting was empty; the clause, its exceptions and the scope of the ordinance were read on 2026-12-26")
for k in ("b2.1", "b2.2", "b4.1", "b5"):
    r("co " + k, "relate-extraction", "--from", B[k]["extraction_id"], "--relation", "condition_on", "--to-extraction", B["b1"]["extraction_id"], "--stated", "named", "--quote", "In the complex environment, a large reverberant room (dimensions 15 × 8.5 × 2.8 m) with a reverberation time (T 30 ) of approximately 0.5 s was simulated")
r.end()
