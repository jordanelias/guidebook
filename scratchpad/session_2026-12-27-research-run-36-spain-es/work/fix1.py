"""The faults the second readers found. Resumable: fix1_ids.json."""
from lib import *
r = Run("fix1_ids"); X = "source_value_extractions"; bad = {}
for n in ("p1", "p2", "p3"):
    for y in json.load(open(f"{W}/{n}_out.json"))["rows"]:
        if y["ok"] is False: bad[y["id"]] = y["faults"]
again = {11391: ("A", "a11"), 11403: ("B", "b9"), 11443: ("B", "b47"), 11466: ("C", "c20")}
for i, (f, t) in again.items():
    p = f"{W}/row_ids_{f}.json"; d = json.load(open(p)); assert t not in d or d[t]["extraction_id"] == i or f"x{i}" in r.d, (t, i)
    if f"x{i}" not in r.d and r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", "A second reader found a fault that is not mended in place (value, subject, quote or role); written again"):
        for q in [z for z in d if z == t or z.startswith(t + ".")]: d["withdrawn " + q] = d.pop(q)
        json.dump(d, open(p, "w"), ensure_ascii=False, indent=0)
for i, fs in bad.items():
    for f in fs:
        if i in again: continue
        if f["field"] == "setting": r(f"s{i}", "correct-cell", "--table", X, "--row", i, "--set", "setting=" + f["correct"], "--reason", "The second reader: " + f["problem"][:300])
r("w", "amend-extraction", "--extraction-id", 11448, "--field", "source_section", "--value", "¿A quiénes beneficia la accesibilidad cognitiva?, p. 14", "--reason", "The second reader: the subheading")
for i in (11452, 11453):
    r(f"e{i}", "amend-extraction", "--extraction-id", i, "--field", "echo_of", "--value", "Belinchón y cols., 2014", "--reason", "The second reader: page 18 introduces this list of principles as that study's")
r("rr", "amend-extraction", "--extraction-id", 11452, "--field", "root_ref_id", "--clear", "--reason", "The principle comes from the study named, not from the guide")
r("rt", "amend-extraction", "--extraction-id", 11452, "--field", "root_type", "--value", "untraced", "--reason", "The second reader: the work named is a study, not read here")
r.end()
