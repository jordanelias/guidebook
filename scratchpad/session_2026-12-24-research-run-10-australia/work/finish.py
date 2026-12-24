"""After the second migration's name is known (argument: its path): what was done with each finding, and the pass closed. Resumable: finish_ids.json."""
from lib import *
r = Run("finish_ids")
RIGHT = {904: "The older form was typed first and the call made again.", 905: "The code was linked to the figure already.", 906: "The gap was filed as distinct from the other.", 907: "The variable naming the database was empty; the call was made again without it.", 908: "The text had been reviewed already."}
for g, why in RIGHT.items(): r(f"close{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-FIXED", "--resolution-kind", "reason", "--resolution-ref", "A right refusal. " + why)
r("close909", "close-gap", "--gap-id", "GAP-909", "--status", "CLOSED-DUPLICATE", "--resolution-kind", "duplicate", "--resolution-ref", "GAP-912")
for f, d in json.load(open(W + "/qc_dispositions.json")).items():
    r("d" + f, "dispose-adversarial-finding", "--finding-id", f, "--disposition", d["disposition"], *(["--ref", sys.argv[1]] if d["disposition"] == "REPAIRED" else []), "--reason", d["reason"])
r("d734", "dispose-adversarial-finding", "--finding-id", 734, "--disposition", "OWNER-RULED", "--ref", 'references/project-standards.md :: "OD-51: yes, on retrieved proof of authorship (the adjudication\'s recommended default, ratified)"', "--reason", "The third author's university page, retrieved in this run, says that he has been a power wheelchair user since 1983; the paper says that wheelchair users were in the core team and names two organisations of disabled people as partners.")
r("close", "close-adversarial-pass", "--pass-id", 34)
r.end()
