"""gaps: the register entries that were right refusals or doubles, closed. dispose <migration>: what was done with each finding, and the pass closed. Resumable: finish_ids.json."""
from lib import *
r = Run("finish_ids")
if sys.argv[1] == "gaps":
    for g, why in {940: "The gaps were filed as distinct from the others.", 942: "A trial call of the quality control; the finding was disposed with the real path.", 943: "The link was withdrawn and written again on the right ground.", 944: "A note was added to the gap instead.", 945: "The English of the row that took its place was reviewed."}.items():
        r(f"close{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-FIXED", "--resolution-kind", "reason", "--resolution-ref", "A right refusal. " + why)
    for g, o in ((938, 946), (941, 947), (950, 734)): r(f"close{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-DUPLICATE", "--resolution-kind", "duplicate", "--resolution-ref", f"GAP-{o}")
else:
    for f, d in json.load(open(W + "/qc_dispositions.json")).items():
        r("d" + f, "dispose-adversarial-finding", "--finding-id", f, "--disposition", d["disposition"], *(["--ref", sys.argv[2]] if d["disposition"] == "REPAIRED" else []), "--reason", d["reason"])
    r("close", "close-adversarial-pass", "--pass-id", 36)
r.end()
