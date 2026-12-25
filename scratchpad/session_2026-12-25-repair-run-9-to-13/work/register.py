"""The register: problems met, solutions, and the rows that still owe work. Resumable: register_ids.json."""
from lib import *
r = Run("register_ids"); SHA = "9ef5168afe264052ebbfee2b038f22bdacc17e37"; T = "2026-12-25T00:"
L = R + f"/scratchpad/{S}/issues.jsonl"
if not os.path.exists(L):
    for k, t, tool, m, h in (
        ("figures-stamped-verified-unread", "10:00Z", "scratchpad loaders, scripts/db.py add-extraction", "Figures were marked verified as they were written, by a loading script each run copied from the last (adversarial findings 697 and 716); what the adjudicators of runs 4 to 9 wrote, and 32 rows older than the routine, stood so with no second reading: 180 figures, listed in work/unread.json", "every one has been read since (work/read_A_out.json to read_D_out.json)"),
        ("corrected-title-stays-flagged", "15:00Z", "scripts/audit/metadata_integrity_audit.py", "metadata_integrity_audit fails for every source whose field was corrected: it read CORRECTED as an open flag", ""),
        ("path-read-as-research", "16:00Z", "scripts/audit/research_protocol_audit.py", "research_protocol_audit asked GAP-084 for research fields because its text names a file under scripts/research", ""),
        ("claimed-value-names-the-example", "40:00Z", "scripts/db.py amend-extraction", "The words of five qualitative values said more than their quote, or joined two things; no verb changes them", ""),
        ("manifest-ref-id-wrong-source", "41:00Z", "scripts/research/retrieval_log.py", "artefacts_for_source does not list the text of REF-00997 (1d4ebe3dd57422e2.doc) or the abstract of REF-00999 (0a736cf776b60f68.xml): both are saved, neither line names its source", "")):
        open(L, "a").write(json.dumps({"issue_key": k, "ts": T + t, "session": S, "tool": tool, "message": m, "command": "", "held_back": h}) + "\n")
r("refile", "add-gap", "--category", "EG", "--priority", "P3", "--section", "source_value_extractions of REF-00977, 00987, 00993, 00998, 01000, 01001, 01162", "--description",
  "ROWS A SECOND READER FOUND FILED UNDER A SUBJECT THEY DO NOT STATE, set back to preliminary on 2026-12-25 and to be filed anew when their source is read whole: 36 and 456 (what a standard covers, or how far it suffices; no gradient), 39 and 41 (ramps as such; no gradient), 42 and 43 (slope of gravel park trails: parameter 66, path slope along its length; 43 is a harm), 2701 and 2710 (conditions of the ADA Standards, with no held figure that depends on them). Withdrawn: 1974 (tired by company at home, no measure of noise). REF-01162 also says that hard-of-hearing people are less troubled by footsteps from above, which 1976 no longer carries: a matter of impact sound. READ: scratchpad/session_2026-12-25-repair-run-9-to-13/work/read_B_out.json, read_C_out.json, read_D_out.json.")
r.d.pop("load", None); r("load", "load-issues", "--folder", f"scratchpad/{S}")
import sqlite3
c = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"])
g = lambda k: c.execute("select gap_id from gap_occurrences where issue_key=? and occurred_in_session=?", (k, S)).fetchone()[0]
for x in ["GAP-" + n for n in "528 668 893 894 896 911 912 915 926 929 948 949 963 965 966 967".split()] + [g(k) for k in ("figures-stamped-verified-unread", "corrected-title-stays-flagged", "path-read-as-research")]:
    r("close" + x, "close-gap", "--gap-id", x, "--status", "CLOSED-FIXED", "--resolution-kind", "commit", "--resolution-ref", SHA)
r.end(); print(r.d["load"], r.d["refile"])
