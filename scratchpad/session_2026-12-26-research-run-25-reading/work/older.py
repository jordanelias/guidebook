"""The four older rows of the Japanese order checked against the whole text. 22 and 23 stand under live answers and take only what may change now. Resumable: older_ids.json."""
from lib import *
r = Run("older_ids"); BJ = "buildings in Japan used by the general public or mainly by old or disabled people, of 2000 square metres or more, new, extended or changed in use"
for i, s in ((246, f"rise between landings on a ramp higher than 75 cm that replaces a stair or stands beside one, on the accessible route of a building; {BJ}"),
             (247, f"rise between landings on a ramp steeper than 1:20 and higher than 75 cm on a path on the plot of a building, on its accessible route; where the lie of the land makes it hard, only from the place where cars set people down; {BJ}")):
    r(f"s{i}", "amend-extraction", "--extraction-id", i, "--field", "setting", "--value", s, "--reason", "Empty; read against the whole order on 2026-12-26.")
    r(f"m{i}", "amend-extraction", "--extraction-id", i, "--field", "extraction_method", "--value", "full-read", "--reason", "Checked against the whole order on 2026-12-26; it had been skimmed only.")
    for f, c in (("--icf", "d465"), ("--needs", "A-EFFORT")):
        r(f"{i}.{c}", "add-lens-link", "--extraction-id", i, f, c, "--basis", "context", "--basis-text", "高さ七十五センチメートル以内ごとに", "--basis-reason", "A landing lets a person who pushes a wheelchair uphill stop and rest", "--connection-ref", "REF-01161")
r.end()
