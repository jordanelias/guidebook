"""After the full checks: the answers for blind people worked out again over the list of figures as it now stands, and one derived flag mended by hand."""
from lib import *
from hand import hand
from datetime import datetime, timezone
Q = os.environ["Q"]; DB = os.environ["GUIDEBOOK_DB_PATH"]; os.chdir(R); r = Run("f1_ids")
for i in (10, 12, 14): r(f"rs{i}", "retire-specification", "--specification-id", i, "--reason", "A figure for wheelchair users was put back under door width after this answer was worked out; it is worked out again so that it accounts for every figure held. The value does not change")
st = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
for l, c in (("identity", "BLIND"), ("needs", "A-NOSIGHT"), ("icf", "b210")):
    x = subprocess.run(["python3", "scripts/assess/assess_cell.py", "--db", DB, "--emit-sql", f"{Q}/f_{c}.sql", "--parameter-id", "9", "--slug", "threshold-door-hardware", "--" + l, c, "--session", S, "--stamp", st, "--report-json", f"{W}/engine_9_{c}.json"], capture_output=True, text=True); print(c, x.returncode, (x.stdout or x.stderr).split("\n")[0][:160])
for i in (18, 20): hand("engine-flags-unverified-beyond-basis", "specifications", "specification_id", i, "has_unverified_sources", 0, "No source the answer rests on is unverified; the engine counted sources it had set aside. The blocking check validate_verification_consistency says the flag is stale. Solution: the engine to read the governing sources only.")
r.end()
