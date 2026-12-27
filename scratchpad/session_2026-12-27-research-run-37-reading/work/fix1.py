"""The faults the second readers found. Resumable: fix1_ids.json."""
import sqlite3
from lib import *
r = Run("fix1_ids"); X = "source_value_extractions"; c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); WHY = "The second reader: "
again = {11603: ("O", "o68"), 11665: ("O", "i50"), 11691: ("O", "s10"), 11651: ("O", "i38"), 11776: ("E", "e45"), 11800: ("D", "d17")}
for i, (f, t) in again.items():
    p = f"{W}/row_ids_{f}.json"; d = json.load(open(p)); assert t not in d or d[t]["extraction_id"] == i or f"x{i}" in r.d, (t, i, d.get(t))
    if f"x{i}" not in r.d and r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", "A second reader found a fault that is not mended in place (subject, quote or role); written again"):
        for q in [z for z in d if z == t or z.startswith(t + ".")]: d["withdrawn " + q] = d.pop(q)
        json.dump(d, open(p, "w"), ensure_ascii=False, indent=0)
for n in range(1, 7):
    for y in json.load(open(f"{W}/p{n}_out.json"))["rows"]:
        for f in y.get("faults", []) if y["ok"] is False and y["id"] not in again else []:
            if f["field"] == "setting": r(f"s{y['id']}", "correct-cell", "--table", X, "--row", y["id"], "--set", "setting=" + f["correct"], "--reason", WHY + f["problem"][:300])
for i in (11743, 11757, 11765, 11766):
    r(f"e{i}", "amend-extraction", "--extraction-id", i, "--field", "echo_of", "--value", "Código Técnico de la Edificación DB-SUA", "--reason", WHY + "the same figure stands in the building code held, annex A")
    r(f"r{i}", "amend-extraction", "--extraction-id", i, "--field", "root_ref_id", "--value", "REF-01027", "--reason", WHY + "the same figure stands in the building code held, annex A")
r("t11648", "record-translation", "--source-table", X, "--source-column", "claim_text", "--source-row-id", 11648, "--supersedes", 7148, "--target-language", "EN", "--stage", "judgment", "--text", "they must be marked by using a rough texture on their handle, or handles of a model clearly different from that of the rest of the premises", "--translator-kind", "model", "--translator-name", "Claude, second reader p3 of run 37")
def links(i, drop, add):
    k = f"old{i}"
    if k not in r.d: r.d[k] = [[l, a or b or n] for l, a, b, n in c.execute("select link_id,identity_code,icf_code,needs_code from v_live_lens_links where extraction_id=?", (i,))]
    for l, code in r.d[k]:
        if code in drop: r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", WHY + drop[code])
    for fl, v, w, why, ref in add: r(f"al{i}{v}", "add-lens-link", "--extraction-id", i, fl, v, "--basis", "context", "--basis-text", w, "--basis-reason", why, "--connection-ref", ref)
links(11708, {"A-NOSIGHT": "the figure is the height of printed numbers, which are read by sight"}, [])
SIT = "The guide is by the confederation of people with physical and organic disabilities; the height of a seat bears on sitting down and standing up"
links(11774, dict.fromkeys(("MOB", "d465", "A-REACH"), "the height of a chair's seat makes no room for a wheelchair"), [("--identity", "MOB", "personas con discapacidad física y orgánica", SIT, "REF-01275"), ("--icf", "d410", "personas con discapacidad física y orgánica", SIT, "REF-01275"), ("--needs", "A-SIZE", "personas con discapacidad física y orgánica", SIT, "REF-01275")])
EV = "The annex is about wheelchair users and people with reduced mobility; the chair carries people who cannot go down a stair themselves"
links(11806, dict.fromkeys(("MOB", "d450", "A-STABLE"), "the passage is about people who cannot walk down, not about people who walk"), [("--identity", "MOB", "personas con movilidad reducida", EV, "REF-01276"), ("--icf", "d465", "personas con movilidad reducida", EV, "REF-01276")])
r.end()
