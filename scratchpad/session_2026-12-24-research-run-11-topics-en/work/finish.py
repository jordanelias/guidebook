"""After the second migration's name is known (argument: its path): what was done with each finding, and the pass closed. Resumable: finish_ids.json."""
from lib import *
r = Run("finish_ids")
RIGHT = {920: "The verb takes no note at admission; it was written after it.", 921: "The verb takes no note at admission; it was written after it.", 922: "The number was guessed before the source was admitted; the call was made again with the right one.", 923: "The older form was typed first and the call made again.", 924: "The gaps were filed as distinct from the others.", 925: "The corrected text was written as the successor of the first."}
for g, why in RIGHT.items(): r(f"close{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-FIXED", "--resolution-kind", "reason", "--resolution-ref", "A right refusal. " + why)
r("close928", "close-gap", "--gap-id", "GAP-928", "--status", "CLOSED-DUPLICATE", "--resolution-kind", "duplicate", "--resolution-ref", "GAP-528")
for f, d in json.load(open(W + "/qc_dispositions.json")).items():
    r("d" + f, "dispose-adversarial-finding", "--finding-id", f, "--disposition", d["disposition"], *(["--ref", sys.argv[1]] if d["disposition"] == "REPAIRED" else []), "--reason", d["reason"])
r("d757", "dispose-adversarial-finding", "--finding-id", 757, "--disposition", "PROVISIONAL-DISPUTED", "--reason", "A question for the owner, OD-181, put in the session record: tier 2 or tier 5 for a professional body's position statement that cites no study. Held at tier 5, the more cautious reading, until he answers.")
r("close", "close-adversarial-pass", "--pass-id", 35)
r.end()
