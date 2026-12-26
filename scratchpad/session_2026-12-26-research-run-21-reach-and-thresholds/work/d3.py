"""Data step D3 (OD-191): marks verified each statement on a provision that a second reader of runs 17 to 20 found right as it stands now.
Names only a report that found the row right and whose packet equals the row in every compared cell; the verb compares again. A row that
any report faults as it stands now is left. Resumable: d3_ids.json."""
import glob, sqlite3, collections
from lib import *
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); c.row_factory = sqlite3.Row
sys.path.insert(0, R + "/scripts"); import db; os.chdir(R)
rows = {x["extraction_id"]: x for x in c.execute("select x.*, t.canonical_en subj from source_value_extractions x join terms t on t.term_id=x.provision_term_id where x.retired_at is null and x.extraction_status='preliminary'")}
seen = collections.defaultdict(list)
for n in (17, 18, 19, 20):
    for f in sorted(glob.glob(f"scratchpad/session_2026-12-26-research-run-{n}-*/**/*.json", recursive=True)):
        d = json.load(open(f, encoding="utf8"))
        if not (isinstance(d, dict) and isinstance(d.get("packet"), str) and isinstance(d.get("rows"), list)): continue
        pk = {x["id"]: x for x in json.load(open(d["packet"], encoding="utf8"))["rows"]}
        for a in d["rows"]:
            if a["id"] in rows:
                x, p = rows[a["id"]], pk.get(a["id"], {})
                same = p.get("quote") == x["claim_text"] and p.get("subject") == x["subj"] and all(k in p and p[k] == x[k] for k in db._READ_CELLS)
                seen[a["id"]].append((a["ok"], same, f))
r = Run("d3_ids"); n = collections.Counter(); left = {}
for i, v in sorted(seen.items()):
    good = [f for ok, same, f in v if ok is True and same]
    late = lambda f: (f.split("/")[-1].startswith(("again", "qc")) * 1 + f.split("/")[-1].startswith("qc") * 1, f)    # rounds: read, again (1..), qc
    if v and any(ok is not True and same for ok, same, f in v) and not (good and max(late(f) for f in good) > max(late(f) for ok, same, f in v if ok is not True and same)): n["faulted as it stands"] += 1; left[i] = "faulted as it stands"; continue
    if not good: n["changed since read, or packet lacks a cell"] += 1; left[i] = "changed since read"; continue
    if "--go" in sys.argv: r(i, "amend-extraction", "--extraction-id", i, "--field", "extraction_status", "--value", "verified", "--reason", f"Second reader found it right: {max(good, key=late)}"); n["called"] += 1
    else: n["would call"] += 1
print(len(rows), "preliminary statements;", len(seen), "with a second reading;", dict(n)); json.dump(left, open(W + "/d3_left.json", "w"), indent=0); r.end()
from export import one
diff = 0
for i, v in seen.items():
    if i in left: continue
    f = max((f for ok, same, f in v if ok is True and same), key=late); p = {x["id"]: x for x in json.load(open(json.load(open(f))["packet"]))["rows"]}[i]; now = one(i)
    a, b = (sorted(str(g).split(" ")[0] for g in q["groups"]) for q in (p, now))
    if a != b or (p.get("english") or None) != (now["english"] or None): diff += 1; print("GROUPS OR ENGLISH CHANGED SINCE READ", i, f[-30:], a, b)
print("changed", diff)
if "--show" in sys.argv:
    for i in left: print(i, rows[i]["ref_id"], [(ok, same, f.split("run-")[1][:2] + f.split("/")[-1]) for ok, same, f in seen[i]], [z.get("faults") or z.get("why") for ok, same, f in seen[i] if ok is not True and same for z in json.load(open(f))["rows"] if z["id"] == i])
