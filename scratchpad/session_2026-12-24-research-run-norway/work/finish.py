"""After the second migration (argument: its path): right refusals closed in the register, and what was done with each finding. Resumable: finish_ids.json."""
from lib import *
r = Run("finish_ids")
RIGHT = {833: "The page renders were written; only the printing was cut off by the author's own shell command.", 834: "The form was given its type first, and the alias was then written.", 835: "The call used a type that does not exist; the phrases were typed anew or judged again.", 837: "Another matter; the gap was filed with --distinct-from.", 838: "Nothing in the machinery failed; the search was logged, and its plan stood on the ledger before it was fired.", 839: "The candidate was moved by naming the search, which is the way the writer asks for."}
for g, why in RIGHT.items(): r(f"close{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-FIXED", "--resolution-kind", "reason", "--resolution-ref", "A right refusal or no fault. " + why)
for f, d in json.load(open(W + "/qc_dispositions.json")).items():
    r("d" + f, "dispose-adversarial-finding", "--finding-id", f, "--disposition", d["disposition"], *(["--ref", sys.argv[1]] if d["disposition"] == "REPAIRED" else []), "--reason", d["reason"])
r("close", "close-adversarial-pass", "--pass-id", 29)
r.end()
