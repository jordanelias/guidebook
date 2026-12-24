"""After the second migration (argument: its path): right refusals closed in the register, and what was done with each finding. Resumable: finish_ids.json."""
from lib import *
r = Run("finish_ids")
RIGHT = {850: "The file was named and the text derived.", 851: "The author's call left out the value; the corrected call succeeded.", 853: "The call used a kind that does not exist; the row was written with one that does.", 854: "The call used a wrong flag name; the corrected calls succeeded."}
for g, why in RIGHT.items(): r(f"close{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-FIXED", "--resolution-kind", "reason", "--resolution-ref", "A right refusal. " + why)
for f, d in json.load(open(W + "/qc_dispositions.json")).items():
    r("d" + f, "dispose-adversarial-finding", "--finding-id", f, "--disposition", d["disposition"], *(["--ref", sys.argv[1]] if d["disposition"] == "REPAIRED" else []), "--reason", d["reason"])
r("close", "close-adversarial-pass", "--pass-id", 30)
r.end()
