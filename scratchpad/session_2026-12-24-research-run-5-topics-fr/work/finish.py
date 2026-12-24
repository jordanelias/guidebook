"""After the second migration (argument: its path): right refusals closed in the register, and what was done with each finding. The one withheld for the owner (579, OD-178) gets no disposition. Resumable: finish_ids.json."""
from lib import *
r = Run("finish_ids")
RIGHT = {807: "The report was held already (REF-01060) and was read whole there.", 808: "The new term was written once the call said how it differs from TERM-210.", 810: "The edge was written as inferred.", 811: "Another matter; the gap was filed with --distinct-from.", 812: "The path was empty in the call; the pass was recorded with the right one.", 813: "The call lacked two arguments; it was made again."}
for g, why in RIGHT.items(): r(f"close{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-FIXED", "--resolution-kind", "reason", "--resolution-ref", "A right refusal. " + why)
for g, d in ((809, "GAP-815"), (817, "GAP-528")): r(f"close{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-FIXED", "--resolution-kind", "duplicate", "--resolution-ref", d)
for f, d in json.load(open(W + "/qc_dispositions.json")).items():
    if f != "579": r("d" + f, "dispose-adversarial-finding", "--finding-id", f, "--disposition", d["disposition"], *(["--ref", sys.argv[1]] if d["disposition"] == "REPAIRED" else []), "--reason", d["reason"])
r("close", "close-adversarial-pass", "--pass-id", 27)
r.end()
