"""What was done with each finding of pass 38 (qc_dispositions.json, numbered as in critic-report.md). Argument: the repairing migration. Resumable: dispose_ids.json."""
from lib import *
r = Run("dispose_ids"); d = {x["n"]: x for x in json.load(open(W + "/qc_dispositions.json"))}
for n in range(1, 12):
    x = d[n]; r(f"d{n}", "dispose-adversarial-finding", "--finding-id", 807 + n, "--disposition", x["disposition"], *(["--ref", sys.argv[1]] if x["disposition"] == "REPAIRED" else ["--reason", x["reason"]]))
r("d13", "dispose-adversarial-finding", "--finding-id", 824, "--disposition", "OWNER-RULED", "--ref", 'references/project-standards.md :: "GAP-368: Yes, you can correct in place."')
r("close", "close-adversarial-pass", "--pass-id", 38)
r.end()
