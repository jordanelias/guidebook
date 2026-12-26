"""Disposes the critic's findings as the adjudicator decided (qc_dispositions.json) and closes the pass. Argument: the repair migration. Resumable: finish_ids.json."""
from lib import *
r = Run("finish_ids")
for f, d in json.load(open(W + "/qc_dispositions.json")).items():
    r("d" + f, "dispose-adversarial-finding", "--finding-id", f, "--disposition", d["disposition"], *(["--ref", "scripts/migrations/" + os.path.basename(sys.argv[1])] if d["disposition"] == "REPAIRED" else ["--reason", d["reason"]]))
r("close", "close-adversarial-pass", "--pass-id", sys.argv[2])
r.end()
