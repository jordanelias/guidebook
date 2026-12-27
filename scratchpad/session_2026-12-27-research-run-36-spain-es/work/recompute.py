"""The answers on ramp slope that new figures reach worked out again, so that they account for every figure held (check K02).
recompute.py open BEFORE.json   keeps the answers that new or changed figures reach and retires them (then their locked figures can be put right);
recompute.py close BEFORE.json OUT.txt   works them out again and compares. The questions on the answers live on the quantity and its groups and stand untouched."""
import sqlite3
from lib import *
from datetime import datetime, timezone
DB = os.environ["GUIDEBOOK_DB_PATH"]; Q = os.environ["Q"]; os.chdir(R); r = Run("recompute_ids"); BF = W + "/" + sys.argv[2]
con = lambda: sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
COLS = "state,marker,tier_basis,value_min,value_max,value_unit,value_note,value_notations,has_unverified_sources,all_sources_disqualified,regulatory_stratum_only,code_floor_only,rests_on_proxy_inference,derivation_paths,falsification_condition,functional_basis,design_scale,confidence_dimensions_present,confidence_dimensions_absent,confidence_synthesis_basis,gap_register_id,derivation_rationale,cultural_claim_anchor".split(",")
WHICH = os.environ.get("WHICH", "parameter_id=3")  # every live answer of a quantity must account for every figure held (check K02), whatever its group
def snap():
    c = con(); o = {}
    for i, p, a, b, n, *v in c.execute(f"select specification_id,parameter_id,identity_code,icf_code,needs_code,{','.join(COLS)} from specifications where retired_at is null and {WHICH}"):
        g = {role: sorted(x[0] for x in c.execute("select extraction_id from specification_extraction_links where specification_id=? and role=?", (i, role))) for role in ("governing", "conditioning")}
        src = sorted(x[0] for x in c.execute("select ref_id from specification_source_links where specification_id=? and role='governing'", (i,)))
        q = c.execute("select * from convergence_assessment where convergence_id=(select convergence_id from specifications where specification_id=?)", (i,)); names = [z[0] for z in q.description]; row = q.fetchone() or []
        o[f"{p}|{a or b or n}"] = dict(zip(COLS, v), id=i, figures=g, sources=src, convergence={n: z for n, z in zip(names, row) if n not in ("convergence_id", "specification_id") and not n.startswith(("created", "updated"))})
    return o
if sys.argv[1] == "open":
    json.dump(snap(), open(BF, "w"), ensure_ascii=False)
    for k, v in json.load(open(BF)).items(): r(f"rs{v['id']}", "retire-specification", "--specification-id", v["id"], "--reason", "A study of the load on the shoulders of people who push a wheelchair (REF-00986) was read whole for the first time: it tested slopes of 6 and 12 percent, where the row held said that it states none. That row is withdrawn and the answer worked out again so that it accounts for every figure held")
    r.end(); sys.exit()
before = json.load(open(BF)); st = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M"); gaps0 = {x[0] for x in con().execute("select gap_id from gaps")}
SLUG = {3: "stair-ramp-threshold-biomechanics-accessibility", 34: "accessible-circulation-geometry", 66: "accessible-circulation-geometry", 77: "visual-impairment-built-environment", 78: "visual-impairment-built-environment", 8: "visual-impairment-built-environment"}
for k in before:
    p, code = k.split("|"); l = "identity" if code.isupper() and "-" not in code else "needs" if "-" in code else "icf"
    x = subprocess.run(["python3", "scripts/assess/assess_cell.py", "--db", DB, "--emit-sql", f"{Q}/r_{p}_{code}.sql", "--parameter-id", p, "--slug", SLUG[int(p)], "--" + l, code, "--session", S, "--stamp", st, "--report-json", f"{W}/engine_{p}_{code}.json"], capture_output=True, text=True)
    if x.returncode: print(k, "REFUSED", (x.stderr or x.stdout)[-600:])
from hand import hand
for k in before:
    p, code = k.split("|"); z = con().execute("select specification_id, has_unverified_sources from specifications where retired_at is null and parameter_id=? and coalesce(identity_code,icf_code,needs_code)=?", (p, code)).fetchone()
    if z and z[1] and not before[k]["has_unverified_sources"]: hand("engine-flags-unverified-beyond-basis", "specifications", "specification_id", z[0], "has_unverified_sources", 0, "The answer was worked out again and the engine set the flag again, though no source that governs the value is unverified (GAP-1144); it stood emptied by hand on the answer before. Solution: the engine to read the governing sources only.")
after = snap(); r.end(); lines = []
for k in before:
    a = json.loads(json.dumps(after.get(k))); b = before[k]
    if not a: lines.append(f"{k}: NO ANSWER NOW"); continue
    d = {f: (b[f], a[f]) for f in COLS + ["figures", "sources", "convergence"] if b[f] != a[f]}
    lines.append(f"{k} ({b['id']} -> {a['id']}): shown {a['value_min']} {a['value_max']} {a['value_unit']} {a['marker']} {a['state']}; " + ("the same in every cell" if not d else "DIFFERS " + json.dumps(d, ensure_ascii=False)))
lines.append("new gaps: " + ", ".join(sorted({x[0] for x in con().execute("select gap_id from gaps")} - gaps0)))
open(W + "/" + sys.argv[3], "w", encoding="utf8").write("\n".join(lines) + "\n"); print("\n".join(l[:900] for l in lines))
