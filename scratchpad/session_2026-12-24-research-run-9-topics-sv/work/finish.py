"""After the second migration (argument: its path): right refusals closed in the register, and what was done with each finding. Resumable: finish_ids.json."""
from lib import *
r = Run("finish_ids")
RIGHT = {887: "The words stood in the text after all, and the call was made without the exemption.", 888: "The source was linked to the topic already, with its grounds.", 889: "The occurrence was recorded already.", 891: "The call lacked an argument; it was made again with it."}
SAME = {886: 892, 890: 895}
for g, why in RIGHT.items(): r(f"close{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-FIXED", "--resolution-kind", "reason", "--resolution-ref", "A right refusal. " + why)
for g, to in SAME.items(): r(f"close{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-DUPLICATE", "--resolution-kind", "duplicate", "--resolution-ref", f"GAP-{to}")
for f, d in json.load(open(W + "/qc_dispositions.json")).items():
    r("d" + f, "dispose-adversarial-finding", "--finding-id", f, "--disposition", d["disposition"], *(["--ref", sys.argv[1]] if d["disposition"] == "REPAIRED" else []), "--reason", d["reason"])
r("close", "close-adversarial-pass", "--pass-id", 33)
r.end()
