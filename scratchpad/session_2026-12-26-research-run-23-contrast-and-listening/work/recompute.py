"""The two answers on visual contrast worked out again, so that they account for every figure held (check K02).
Not resumable: run on a copy of the state before it. Argument: the file for the comparison."""
import sqlite3
from lib import *
from datetime import datetime, timezone
DB = os.environ["GUIDEBOOK_DB_PATH"]; Q = os.environ["Q"]; os.chdir(R); r = Run("recompute_ids")
con = lambda: sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
COLS = "state,marker,tier_basis,value_min,value_max,value_unit,value_note,value_notations,has_unverified_sources,all_sources_disqualified,regulatory_stratum_only,code_floor_only,rests_on_proxy_inference,derivation_paths,falsification_condition,functional_basis,design_scale,confidence_dimensions_present,confidence_dimensions_absent,confidence_synthesis_basis,gap_register_id,derivation_rationale,cultural_claim_anchor".split(",")
def snap():
    c = con(); o = {}
    for i, p, a, b, n, *v in c.execute(f"select specification_id,parameter_id,identity_code,icf_code,needs_code,{','.join(COLS)} from specifications where retired_at is null and parameter_id in (8)"):
        g = {role: sorted(x[0] for x in c.execute("select extraction_id from specification_extraction_links where specification_id=? and role=?", (i, role))) for role in ("governing", "conditioning")}
        src = sorted(x[0] for x in c.execute("select ref_id from specification_source_links where specification_id=? and role='governing'", (i,)))
        q = c.execute("select * from convergence_assessment where convergence_id=(select convergence_id from specifications where specification_id=?)", (i,)); names = [z[0] for z in q.description]; row = q.fetchone() or []
        cv = {n: z for n, z in zip(names, row) if n not in ("convergence_id", "specification_id") and not n.startswith(("created", "updated"))}
        o[f"{p}|{a or b or n}"] = dict(zip(COLS, v), id=i, figures=g, sources=src, convergence=cv)
    return o
before = snap(); st = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
gaps0 = {x[0] for x in con().execute("select gap_id from gaps")}
SLUG = {8: "luminance-contrast-lrv-evidence-base"}
for k, v in before.items(): r(f"rs{v['id']}", "retire-specification", "--specification-id", v["id"], "--reason", "Findings of a test with people with low vision (REF-01244) were added to this quantity; the answer is worked out again so that it accounts for every figure held")
for k in before:
    p, code = k.split("|"); l = "identity" if code.isupper() and "-" not in code else "needs" if "-" in code else "icf"
    x = subprocess.run(["python3", "scripts/assess/assess_cell.py", "--db", DB, "--emit-sql", f"{Q}/r_{p}_{code}.sql", "--parameter-id", p, "--slug", SLUG[int(p)], "--" + l, code, "--session", S, "--stamp", st, "--report-json", f"{W}/engine_{p}_{code}.json"], capture_output=True, text=True)
    if x.returncode: print(k, "REFUSED", (x.stderr or x.stdout)[-600:])
after = snap(); r.end(); lines = []
for k in before:
    a = after.get(k); b = before[k]
    if not a: lines.append(f"{k}: NO ANSWER NOW"); continue
    d = {f: (b[f], a[f]) for f in COLS + ["figures", "sources", "convergence"] if b[f] != a[f]}
    lines.append(f"{k} ({b['id']} -> {a['id']}): shown {a['value_min']} {a['value_max']} {a['value_unit']} {a['marker']} {a['state']}; " + ("the same in every cell" if not d else "DIFFERS " + json.dumps(d, ensure_ascii=False)))
lines.append("new gaps: " + ", ".join(sorted({x[0] for x in con().execute("select gap_id from gaps")} - gaps0)))
open(sys.argv[1], "w", encoding="utf8").write("\n".join(lines) + "\n"); print("\n".join(l[:900] for l in lines))
