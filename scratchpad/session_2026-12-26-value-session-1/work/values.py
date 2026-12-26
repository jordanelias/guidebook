"""The determinations: the engine once for each cell, then the questions that stand against them. Not resumable: a cell already answered is refused by the engine."""
from lib import *
Q = os.environ["Q"]; DB = os.environ["GUIDEBOOK_DB_PATH"]; os.chdir(R)
CELLS = [(9, "threshold-door-hardware", [("identity", "MOB"), ("identity", "BLIND"), ("needs", "A-REACH"), ("needs", "A-NOSIGHT"), ("icf", "d465"), ("icf", "b210")]),
         (8, "luminance-contrast-lrv-evidence-base", [("identity", "BLIND"), ("needs", "A-NOSIGHT"), ("icf", "b210")]),
         (3, "stair-ramp-threshold-biomechanics-accessibility", [("identity", "MOB"), ("needs", "A-REACH"), ("needs", "A-EFFORT"), ("icf", "d465")])]
r = Run("gates_ids")
r("old", "resolve-determination-gate", "--gate-id", 1, "--rationale", "It was raised against an answer that has since been withdrawn (specification 8), which rested on rules alone. The answer now rests on figures that organisations of disabled people state, and the study it names is listed with the answer, set aside because only its summary was read. That reading is still owed (GAP-016); a new question in plain words takes the place of this one and holds the answer at provisional as before.")
r("new", "raise-determination-gate", "--parameter-id", 3, "--identity", "MOB", "--verdict", "UNLINKED", "--trigger-ref-id", "REF-01002", "--detail", "An American study of 2009 asked wheelchair users how hard slopes felt. Its summary says that a ramp should be no steeper than 7 percent over a distance of up to 20 feet (6 m). Only the summary could be had, so the study is not counted, and the answer stays provisional until it is read. Seven percent is steeper than the figure shown.")
from datetime import datetime, timezone
st = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
for p, slug, cells in CELLS:
    for l, code in cells:
        x = subprocess.run(["python3", "scripts/assess/assess_cell.py", "--db", DB, "--emit-sql", f"{Q}/v_{p}_{code}.sql", "--parameter-id", str(p), "--slug", slug, "--" + l, code, "--session", S, "--stamp", st, "--report-json", f"{W}/engine_{p}_{code}.json"], capture_output=True, text=True)
        print(p, code, x.returncode, (x.stdout or x.stderr).split("\n")[0][:200])
def ask(k, *a): r(k, "raise-determination-gate", "--verdict", "QUESTION", *a)
ask("door_mob", "--parameter-id", 9, "--identity", "MOB", "--icf", "d465", "--needs", "A-REACH", "--detail", "Some rules ask for wider doors than this: 900 mm in German workplaces, Korea and European railway stations, 1000 mm for outside doors of public buildings in England and Ireland, 1160 mm in Norwegian buildings for many people, 1200 mm for sports wheelchairs in Korean sports buildings. No source held says that a wider door serves disabled people worse. The figure shown is the widest that research asks for, not the widest found. The study behind it also has people in its own tables whose chair is wider than 860 mm (the widest 1008 mm).")
ask("door_blind", "--parameter-id", 9, "--identity", "BLIND", "--icf", "b210", "--needs", "A-NOSIGHT", "--detail", "This figure is for outside doors, and for a person walking with a guide dog or a sighted guide. Nothing held gives the clear opening of a door inside a building for them.")
ask("contrast", "--parameter-id", 8, "--detail", "This figure holds for lettering and for small shiny controls. The same handbook asks for less where things are larger: 30 points for walls, floors, doors and handrails (40 where they shine), and 60 for step edges, marks on glass, and switches. It does not say where it takes the figures from.")
ask("ramp", "--parameter-id", 3, "--identity", "MOB", "--icf", "d465", "--detail", "A Danish handbook on streets recommends a gentler ramp, 1:25 (4 percent), and allows 1:20; Singapore asks for 1:24 where a ramp is longer than 15 m. No source held says that a gentler slope serves wheelchair users worse. The figure shown is the gentlest that disabled people's organisations ask for, not the gentlest found.")
r.end()
