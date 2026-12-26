"""The faults of the readings of the adjudicated rows (qc_read1, qc_read2), settings in the readers' words. Resumable: fix4_ids.json."""
from lib import *
r = Run("fix4_ids")
for n in ("qc_read1", "qc_read2"):
    for x in json.load(open(f"{W}/{n}_out.json"))["rows"]:
        for f in x.get("faults") or []:
            if f["field"] == "setting": r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", "Reading of the adjudicated rows: " + f["problem"][:400])
for i, v in ((6089, "NS 11001-1:2009"), (6090, "Byggforsk 879.201"), (6091, "Byggforsk 879.201")): r(f"e{i}", "amend-extraction", "--extraction-id", i, "--field", "echo_of", "--value", v, "--reason", "Reading of the adjudicated rows: the submission says that its points 1 to 4 agree with earlier recommendations and names them; this is the one whose words are quoted in the papers it attaches.")
r.end()
