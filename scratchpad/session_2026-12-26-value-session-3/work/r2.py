"""After the reading of the repairs: the questions said again, the answers worked out once more. Resumable: r2_ids.json."""
import sqlite3
from lib import *
from datetime import datetime, timezone
r = Run("r2_ids"); DB = os.environ["GUIDEBOOK_DB_PATH"]; Q = os.environ["Q"]; os.chdir(R); con = sqlite3.connect(DB); QS = json.load(open(W + "/questions.json")); old = json.load(open(W + "/c4_ids.json"))
for k in ("q30", "q34", "q34b", "q66b", "q78"):
    x = QS[k]
    for n, cell in enumerate(x["cells"]):
        g = old[f"{k}.{n}"]["gate_id"]; r(f"r{g}", "resolve-determination-gate", "--gate-id", g, "--rationale", "The critic of value session 3 showed that it left something out; a question said rightly takes its place")
        w = cell.split(); r(f"{k}.{n}", "raise-determination-gate", "--verdict", "QUESTION", "--parameter-id", x["p"], *sum((["--" + w[i], w[i + 1]] for i in range(0, len(w), 2)), []), "--detail", x["text"])
if r.fails: r.end(); sys.exit("stopped before the engine")
SEE = "identity BLIND|needs A-NOSIGHT|icf b210"; st = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
for p, slug, cs in ((30, "threshold-door-hardware", "identity MOB|needs A-REACH|icf d465|icf d450"), (66, "accessible-circulation-geometry", SEE), (34, "accessible-circulation-geometry", SEE)):
    for l, c in (x.split() for x in cs.split("|")):
        x = subprocess.run(["python3", "scripts/assess/assess_cell.py", "--db", DB, "--emit-sql", f"{Q}/w_{p}_{c}.sql", "--parameter-id", str(p), "--slug", slug, "--" + l, c, "--session", S, "--stamp", st], capture_output=True, text=True)
        if x.returncode: print(p, c, "REFUSED", (x.stderr or x.stdout)[-400:])
r.end()
for x in sqlite3.connect(DB).execute("select specification_id,parameter_id,coalesce(identity_code,icf_code,needs_code),state,marker,value_min,value_max,value_unit,has_unverified_sources from specifications where retired_at is null and parameter_id in (30,34,66,78) order by 2,1"): print(x)
print("thin", sqlite3.connect(DB).execute("select count(*) from gaps where created_by_session=? and description like 'Thin lens%'", (S,)).fetchone())
