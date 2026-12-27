"""Directions, the judgments that two figures are the same case, the questions a reader sees, the gaps, the engine once for each cell. Resumable: v6_ids.json."""
import sqlite3
from lib import *
from hand import hand
from datetime import datetime, timezone
r = Run("v6_ids"); DB = os.environ["GUIDEBOOK_DB_PATH"]; Q = os.environ["Q"]; os.chdir(R)
J = json.load(open(W + "/judgment.json"))
for d in J["directions"]: r(f"d{d['parameter']}", "set-parameter-direction", "--parameter-id", d["parameter"], "--direction", d["direction"], "--ref-id", d["source"], "--rationale", d["reason"])
for s in J["same_case"]: r(f"same{s['from']}", "relate-extraction", "--from", s["from"], "--relation", "same_case_as", "--to-extraction", s["to"], "--judged-reason", s["reason"], "--quote", s["quote"])
QS = json.load(open(W + "/questions.json"))
for k, x in QS.items():
    for n, cell in enumerate(x["cells"]):
        w = cell.split(); r(f"{k}.{n}", "raise-determination-gate", "--verdict", "QUESTION", "--parameter-id", x["p"], *sum((["--" + w[i], w[i + 1]] for i in range(0, len(w), 2)), []), "--detail", x["text"])
def gap(k, *a): r(k, "add-gap", "--category", "EG", "--priority", "P2", *a)
gap("g11", "--parameter", 11, "--identity", "MOB", "--description", "Two different heights are filed under one measure: the free height over a way on foot, and the height a van needs to reach a parking bay or a place where it sets people down (2.4 to 3 m; the van that many wheelchair users drive). One number for wheelchair users would mix them, so no answer is shown for them. Owed: a measure of its own for the height that vehicles need.")
gap("g12", "--parameter", 12, "--icf", "d450", "--description", "How far a person who walks with difficulty can go up a ramp before a rest is needed is not known. In the one test held nine elderly people with a rollator were among 21 people who all went at least 10 m; which of them gave up after that is not told apart. Owed: a test with people who walk with a stick, crutches or a rollator, or without an aid.")
gap("g35", "--parameter", 35, "--identity", "BLIND", "--description", "Criteria from Québec for people with a visual impairment ask for at least 2120 mm between an entrance door and the first step of an outside stair, without being excessively deep, and do not say how deep is too deep. No answer is shown for blind people. Owed: what a landing that is too deep does to a person who finds the way by its edges.")
gap("g70", "--parameter", 70, "--icf", "d450", "--description", "At what depth a stair tread becomes too deep for a person who walks with difficulty or does not see is not known; the upper limits held (355, 425 and 450 mm) come without a reason. Owed: a study of people on stairs of several depths.")
gap("g71", "--parameter", 71, "--icf", "d450", "--description", "Why a step should not be lower than 100, 125 or 150 mm, as several rules and guides ask, no source held says; it may be that a very low step is overlooked. Owed: a study of low steps with people who walk with difficulty and with people who see little.")
if r.fails: r.end(); sys.exit("stopped before the engine")
S1, S2 = "stair-ramp-threshold-biomechanics-accessibility", "accessible-circulation-geometry"
SEE, WALK, ROLL = "identity BLIND|needs A-NOSIGHT|icf b210", "identity MOB|icf d450|needs A-STABLE", "identity MOB|icf d465"
CELLS = [(11, S2, SEE + "|identity TALL|needs A-SIZE"), (12, S1, ROLL + "|needs A-EFFORT|icf d450"), (35, S1, ROLL + "|needs A-REACH"), (70, S1, WALK + "|" + SEE), (71, S1, WALK + "|" + SEE)]
st = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M"); only = [int(a) for a in sys.argv[1:]]
for p, slug, cs in CELLS:
    if only and p not in only: continue
    for l, c in (x.split() for x in cs.split("|")):
        x = subprocess.run(["python3", "scripts/assess/assess_cell.py", "--db", DB, "--emit-sql", f"{Q}/v_{p}_{c}.sql", "--parameter-id", str(p), "--slug", slug, "--" + l, c, "--session", S, "--stamp", st, "--report-json", f"{Q}/engine_{p}_{c}.json"], capture_output=True, text=True)
        if x.returncode: print(p, c, "REFUSED", (x.stderr or x.stdout)[-400:])
r.end()
con = sqlite3.connect(DB)
for x in con.execute("select specification_id,parameter_id,coalesce(identity_code,icf_code,needs_code),state,marker,value_min,value_max,value_unit,has_unverified_sources from specifications where retired_at is null and parameter_id in (11,12,35,70,71) order by 2,1"): print(x)
print("thin", con.execute("select gap_id,substr(description,1,110) from gaps where created_by_session=? and description like 'Thin lens%'", (S,)).fetchall())
