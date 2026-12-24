"""After the second migration (argument: its path): right refusals closed in the register, and what was done with each finding. Resumable: finish_ids.json."""
from lib import *
r = Run("finish_ids")
RIGHT = {866: "The call used a kind that does not exist; the letter was filed as one.", 867: "The link stood already; the links that were wrong were withdrawn first."}
for g, why in RIGHT.items(): r(f"close{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-FIXED", "--resolution-kind", "reason", "--resolution-ref", "A right refusal. " + why)
for f, d in json.load(open(W + "/qc_dispositions.json")).items():
    r("d" + f, "dispose-adversarial-finding", "--finding-id", f, "--disposition", d["disposition"], *(["--ref", sys.argv[1]] if d["disposition"] == "REPAIRED" else []), "--reason", d["reason"])
r("close", "close-adversarial-pass", "--pass-id", 31)
r.end()
