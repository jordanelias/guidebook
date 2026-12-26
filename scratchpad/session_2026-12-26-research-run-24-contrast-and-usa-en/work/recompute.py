"""The six answers on ramp slope and visual contrast worked out again, so that they account for every figure held (check K02).
Four older figures, locked by the old answers, are marked read in full and verified in between. The questions on the answers live on the quantity and its groups and stand untouched.
recompute.py open  keeps the answers as they stand (answers_before.json) and retires them; recompute.py close FILE  works them out again and compares. Not resumable."""
import sqlite3
from lib import *
from datetime import datetime, timezone
DB = os.environ["GUIDEBOOK_DB_PATH"]; Q = os.environ["Q"]; os.chdir(R); r = Run("recompute_ids")
con = lambda: sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
COLS = "state,marker,tier_basis,value_min,value_max,value_unit,value_note,value_notations,has_unverified_sources,all_sources_disqualified,regulatory_stratum_only,code_floor_only,rests_on_proxy_inference,derivation_paths,falsification_condition,functional_basis,design_scale,confidence_dimensions_present,confidence_dimensions_absent,confidence_synthesis_basis,gap_register_id,derivation_rationale,cultural_claim_anchor".split(",")
def snap():
    c = con(); o = {}
    for i, p, a, b, n, *v in c.execute(f"select specification_id,parameter_id,identity_code,icf_code,needs_code,{','.join(COLS)} from specifications where retired_at is null and parameter_id in (3,8)"):
        g = {role: sorted(x[0] for x in c.execute("select extraction_id from specification_extraction_links where specification_id=? and role=?", (i, role))) for role in ("governing", "conditioning")}
        src = sorted(x[0] for x in c.execute("select ref_id from specification_source_links where specification_id=? and role='governing'", (i,)))
        q = c.execute("select * from convergence_assessment where convergence_id=(select convergence_id from specifications where specification_id=?)", (i,)); names = [z[0] for z in q.description]; row = q.fetchone() or []
        cv = {n: z for n, z in zip(names, row) if n not in ("convergence_id", "specification_id") and not n.startswith(("created", "updated"))}
        o[f"{p}|{a or b or n}"] = dict(zip(COLS, v), id=i, figures=g, sources=src, convergence=cv)
    return o
BF = W + "/answers_before.json"
if sys.argv[1] == "open": json.dump(snap(), open(BF, "w"), ensure_ascii=False)
before = json.load(open(BF)); st = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
gaps0 = {x[0] for x in con().execute("select gap_id from gaps")}
OUT = {i: "read_1" for i in (11, 15, 380, 391)}
SLUG = {3: "stair-ramp-threshold-biomechanics-accessibility", 8: "luminance-contrast-lrv-evidence-base"}
for k, v in before.items(): r(f"rs{v['id']}", "retire-specification", "--specification-id", v["id"], "--reason", "Figures of a study read whole (REF-00530 on contrast, REF-00985 on slope) were added to this quantity; the answer is worked out again so that it accounts for every figure held")
if sys.argv[1] == "open": r.end(); sys.exit()
for i, w in ((380, "abstract and section 6"), (391, "abstract and section 6")):
    r(f"m{i}", "amend-extraction", "--extraction-id", i, "--field", "extraction_method", "--value", "full-read", "--reason", f"Read against the full text on 2026-12-26 ({w}); it had been taken from the abstract only.")
    r(f"v{i}", "amend-extraction", "--extraction-id", i, "--field", "extraction_status", "--value", "verified", "--reason", f"Read against the source by an instance that had not written it: scratchpad/{S}/work/{OUT[i]}_out.json")
for k in before:
    p, code = k.split("|"); l = "identity" if code.isupper() and "-" not in code else "needs" if "-" in code else "icf"
    x = subprocess.run(["python3", "scripts/assess/assess_cell.py", "--db", DB, "--emit-sql", f"{Q}/r_{p}_{code}.sql", "--parameter-id", p, "--slug", SLUG[int(p)], "--" + l, code, "--session", S, "--stamp", st, "--report-json", f"{W}/engine_{p}_{code}.json"], capture_output=True, text=True)
    if x.returncode: print(k, "REFUSED", (x.stderr or x.stdout)[-600:])
from hand import hand
for k in ("3|MOB", "3|A-EFFORT"):
    i, u = con().execute("select specification_id, has_unverified_sources from specifications where retired_at is null and parameter_id=3 and coalesce(identity_code,icf_code,needs_code)=?", (k[2:],)).fetchone()
    if u and not before[k]["has_unverified_sources"]: hand("engine-flags-unverified-beyond-basis", "specifications", "specification_id", i, "has_unverified_sources", 0, "The answer was worked out again and the engine set the flag again, though no source the answer rests on is unverified (GAP-1144); it stood emptied by hand on the answer before. Solution: the engine to read the governing sources only.")
after = snap(); r.end(); lines = []
for k in before:
    a = json.loads(json.dumps(after.get(k))); b = before[k]
    if not a: lines.append(f"{k}: NO ANSWER NOW"); continue
    d = {f: (b[f], a[f]) for f in COLS + ["figures", "sources", "convergence"] if b[f] != a[f]}
    lines.append(f"{k} ({b['id']} -> {a['id']}): shown {a['value_min']} {a['value_max']} {a['value_unit']} {a['marker']} {a['state']}; " + ("the same in every cell" if not d else "DIFFERS " + json.dumps(d, ensure_ascii=False)))
lines.append("new gaps: " + ", ".join(sorted({x[0] for x in con().execute("select gap_id from gaps")} - gaps0)))
open(sys.argv[2], "w", encoding="utf8").write("\n".join(lines) + "\n"); print("\n".join(l[:900] for l in lines))
