"""The questions a reader sees (questions.json), the gaps, the engine once for each cell. Resumable: c4_ids.json; a cell already answered is refused by the engine."""
import sqlite3
from lib import *
from hand import hand
from datetime import datetime, timezone
r = Run("c4_ids"); DB = os.environ["GUIDEBOOK_DB_PATH"]; Q = os.environ["Q"]; os.chdir(R); con = sqlite3.connect(DB)
d2 = con.execute("select detail from determination_gates where gate_id=2").fetchone()[0]
r("g2", "resolve-determination-gate", "--gate-id", 2, "--rationale", "It speaks of a study of wheelchair users and reached the answer for people who walk as well; written again for getting about with equipment, unchanged otherwise. The study is still not read (GAP-016)")
r("g2n", "raise-determination-gate", "--parameter-id", 3, "--identity", "MOB", "--icf", "d465", "--verdict", "UNLINKED", "--trigger-ref-id", "REF-01002", "--detail", d2)
QS = json.load(open(W + "/questions.json"))
for k, x in QS.items():
    for g in x.get("replaces", []): r(f"{k}.r{g}", "resolve-determination-gate", "--gate-id", g, "--rationale", "A source read since is named in the question that takes its place")
    for n, cell in enumerate(x["cells"]):
        w = cell.split(); r(f"{k}.{n}", "raise-determination-gate", "--verdict", "QUESTION", "--parameter-id", x["p"], *sum((["--" + w[i], w[i + 1]] for i in range(0, len(w), 2)), []), "--detail", x["text"])
def gap(k, *a): r(k, "add-gap", "--category", "EG", "--priority", "P2", *a)
gap("gR", "--parameter", 30, "--icf", "d450", "--description", "How much room a person with a rollator needs beside the handle of a door is not answered. A Belgian guide gives 500 mm for people with an assistive device; the Norwegian testers say that 500 mm leaves no room for a rollator beside the door and that room to turn it at an angle is what counts, without a figure. Owed: a study that measures it.", "--distinct-from", "GAP-1150")
gap("gS", "--parameter", 66, "--icf", "d450", "--description", "How steep a gentle path may be for a person who walks with difficulty is not known: the one test held, in Norway with nine rollator users, began at 1:20. The figure shown, 2 percent, is asked for by a Belgian guide with people who use a stick, crutches or a frame in mind, but its reason is the danger of steps. Owed: a study of people who walk with an aid on gentle slopes outdoors.", "--distinct-from", "GAP-712", "GAP-713")
gap("gC", "--parameter", 34, "--icf", "d450", "--description", "What a slope to the side does to a person who walks with a stick, a frame or a rollator is not known from any test held; the studies held are of wheelchairs. Owed: such a study.")
gap("gB", "--parameter", 34, "--identity", "BLIND", "--description", "Two findings about slope to the side pull apart for people who see little: a British handbook says that more than 1:50 may lead a blind person off the way, and people in a Scottish study said that they can use the fall towards the road to keep their direction. No figure is held for how much fall can be felt. Owed: a test of both.")
gap("gK", "--parameter", 8, "--icf", "d450", "--description", "No figure for contrast is held for people who walk with difficulty, only sentences that ask for contrast at ramps, steps and edges. No answer is shown for them. Owed: whether they need another contrast than people who see little.", "--distinct-from", "GAP-1169")
if r.fails: r.end(); sys.exit("stopped before the engine")
for s, in con.execute("select specification_id from specifications where parameter_id=3 and retired_at is null and created_by_session<>?", (S,)).fetchall():
    r(f"rs{s}", "retire-specification", "--specification-id", s, "--reason", "Two findings on people with rollators were added and the ties of others named; worked out again with them")
RAMP, WAY, DOOR = "stair-ramp-threshold-biomechanics-accessibility", "accessible-circulation-geometry", "threshold-door-hardware"
SEE, MOVE = "identity BLIND|needs A-NOSIGHT|icf b210", "identity MOB|needs A-REACH|icf d465"
CELLS = [(3, RAMP, MOVE + "|needs A-EFFORT|icf d450"), (30, DOOR, MOVE + "|icf d450|" + SEE), (66, WAY, MOVE + "|needs A-EFFORT|icf d450|" + SEE), (34, WAY, MOVE + "|needs A-EFFORT|icf d450|" + SEE), (77, WAY, SEE), (78, WAY, SEE)]
st = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
for p, slug, cs in CELLS:
    for l, c in (x.split() for x in cs.split("|")):
        x = subprocess.run(["python3", "scripts/assess/assess_cell.py", "--db", DB, "--emit-sql", f"{Q}/v_{p}_{c}.sql", "--parameter-id", str(p), "--slug", slug, "--" + l, c, "--session", S, "--stamp", st, "--report-json", f"{Q}/engine_{p}_{c}.json"], capture_output=True, text=True)
        if x.returncode: print(p, c, "REFUSED", (x.stderr or x.stdout)[-400:])
con = sqlite3.connect(DB)
for (i,) in con.execute("select specification_id from specifications s where retired_at is null and has_unverified_sources=1 and not exists (select 1 from specification_source_links l join evidence_sources e using(ref_id) where l.specification_id=s.specification_id and l.role='governing' and e.verification_status='UNVERIFIED')").fetchall():
    hand("engine-flags-unverified-beyond-basis", "specifications", "specification_id", i, "has_unverified_sources", 0, "The answer was worked out again and the engine set the flag again, though no source the answer rests on is unverified (GAP-1144); the blocking check validate_verification_consistency refuses it. Solution: the engine to read the governing sources only.")
r.end()
for x in con.execute("select specification_id,parameter_id,coalesce(identity_code,icf_code,needs_code),state,marker,value_min,value_max,value_unit,has_unverified_sources from specifications where retired_at is null and parameter_id in (3,30,34,66,77,78) order by 2,1"): print(x)
print("thin", con.execute("select count(*) from gaps where created_by_session=? and description like 'Thin lens%'", (S,)).fetchone())
