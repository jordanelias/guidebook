"""gaps: the register entries that were right refusals or doubles, closed. dispose <migration>: what was done with each finding, and the pass closed. Resumable: finish_ids.json."""
from lib import *
r = Run("finish_ids")
if sys.argv[1] == "gaps":
    for g, why in {958: "The path of the transcript was empty; the call was made again with the right one.", 959: "The numeral was written once in the right column.", 961: "The form was written first and the name then taken from it."}.items():
        r(f"close{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-FIXED", "--resolution-kind", "reason", "--resolution-ref", "A right refusal. " + why)
    r("close960", "close-gap", "--gap-id", "GAP-960", "--status", "CLOSED-DUPLICATE", "--resolution-kind", "duplicate", "--resolution-ref", "GAP-964")
else:
    for f, d in json.load(open(W + "/qc_dispositions.json")).items():
        r("d" + f, "dispose-adversarial-finding", "--finding-id", f, "--disposition", d["disposition"], *(["--ref", sys.argv[2]] if d["disposition"] == "REPAIRED" else []), "--reason", d["reason"])
    r("close", "close-adversarial-pass", "--pass-id", 37)
r.end()
