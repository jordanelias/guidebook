"""Which live figures marked verified have no second reading on record, and writes them out for readers.
A reading counts when an instance that had not written the row read it against the source: the adjudicator of runs 4 to 9
read every row the run's own loader wrote (qc-report.md of each), so what is left there is what the adjudicator wrote;
of runs 10 to 13 the figures no reader's file names are printed, and went to readers E and F (critic, finding 5); runs 1 to 3 were
read whole by session_2026-12-24-qc-adjudication, whose own rows this script does not look at: E and F have them too (finding 6);
of the rows older than the routine, those whose method a routine run amended after its full reading were read by that run."""
import json, sqlite3, glob, sys
R = "scratchpad/session_2026-12-24-research-run-"
c = sqlite3.connect("file:data/guidebook.db?mode=ro", uri=True); c.row_factory = sqlite3.Row
V = "select extraction_id from source_value_extractions where retired_at is null and extraction_status='verified' and "
out = {}
for r in ("4-can-fr", "norway", "5-topics-fr", "7-topics-no", "8-sweden", "9-topics-sv"):
    ver = {x[0] for x in c.execute(V + "created_by_session=?", ("session_2026-12-24-research-run-" + r,))}
    ran = {v.get("extraction_id") for v in json.load(open(f"{R}{r}/work/row_ids.json")).values() if isinstance(v, dict)}
    out[r] = sorted(ver - ran)
def ids(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("id", "extraction_id") and isinstance(v, int): yield v
            else: yield from ids(v)
    elif isinstance(o, list):
        for v in o:
            if isinstance(v, int): yield v
            else: yield from ids(v)
for r in ("10-australia", "11-topics-en", "12-eu-de", "13-topics-de"):
    ver = {x[0] for x in c.execute(V + "created_by_session=?", ("session_2026-12-24-research-run-" + r,))}
    seen = set()
    for f in glob.glob(f"{R}{r}/work/review_part_*.json") + glob.glob(f"{R}{r}/work/qc_rows.json"): seen |= set(ids(json.load(open(f))))
    out[r + " (by id, for information)"] = sorted(ver - seen)
out["before the routine"] = [x[0] for x in c.execute(V + "created_by_session < 'session_2026-12-23' and coalesce(updated_by_session,'') not glob 'session_2026-12-2[34]-research-run*'")]
for k, v in out.items(): print(k, len(v), v)
json.dump(out, open(sys.argv[1], "w"))
