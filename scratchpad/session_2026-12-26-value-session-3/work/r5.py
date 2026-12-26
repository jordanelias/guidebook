"""Room beside a door for blind people, worked out again: a finding was added to the measure after it (check K02). Resumable: r5_ids.json."""
import sqlite3
from lib import *
from datetime import datetime, timezone
r = Run("r5_ids"); DB = os.environ["GUIDEBOOK_DB_PATH"]; os.chdir(R)
for s in (291, 292, 293): r(f"rs{s}", "retire-specification", "--specification-id", s, "--reason", "A finding was added to this measure after the critic; worked out again so that the answer accounts for it")
for l, c in (("identity", "BLIND"), ("needs", "A-NOSIGHT"), ("icf", "b210")):
    x = subprocess.run(["python3", "scripts/assess/assess_cell.py", "--db", DB, "--emit-sql", f"{os.environ['Q']}/y_{c}.sql", "--parameter-id", "30", "--slug", "threshold-door-hardware", "--" + l, c, "--session", S, "--stamp", datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")], capture_output=True, text=True)
    if x.returncode: print(c, (x.stderr or x.stdout)[-300:])
r.end(); print(sqlite3.connect(DB).execute("select specification_id,coalesce(identity_code,icf_code,needs_code),state,marker,value_min,value_max from specifications where parameter_id=30 and retired_at is null").fetchall())
