"""The faults the second readers found. Resumable: fix1_ids.json."""
from lib import *
import sqlite3
r = Run("fix1_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); X = "source_value_extractions"
FUR = {84: "; room for other furniture and treatment equipment comes on top (page 40)", 86: "; room for other furniture and treatment equipment comes on top (page 40)", 91: "; room for cupboards, other furniture and equipment comes on top (page 74)"}
new = {}
for n in ("p1", "p2", "p3", "p4", "p5"):
    for x in json.load(open(f"{W}/{n}_out.json"))["rows"]:
        for f in x.get("faults", []):
            if f["field"] == "setting": new[x["id"]] = f["correct"]
            if f["field"] in ("comparator",) or f["field"] == "measured": r(f"m{x['id']}", "amend-extraction", "--extraction-id", x["id"], "--field", "comparator" if f["field"] == "comparator" else "device_class", "--value", f["correct"].replace("device_class", "").strip(" =:") or "=", "--reason", "The second reader: " + f["problem"][:240])
for i, p, s in c.execute(f"select extraction_id, parameter_id, setting from {X} where created_by_session=? and ref_id='REF-01269' and parameter_id in (84,86,91)", (S,)).fetchall():
    t = new.get(i, s)
    if "comes on top" not in t: new[i] = t + FUR[p]
for i, t in new.items(): r(f"s{i}", "correct-cell", "--table", X, "--row", i, "--set", "setting=" + t, "--reason", "The second reader found a condition of the source left out or wrong")
r("role10890", "amend-extraction", "--extraction-id", 10890, "--field", "figure_role", "--value", "finding", "--reason", "The second reader: the caption reports an effect and asks for nothing")
r("x10884", "retire-extraction", "--extraction-id", 10884, "--reason", "The stored words broke off in mid-phrase, before the firm and even surface. Written again")
def link(i, flag, code, basis, text, why, ref="REF-01269"):
    r(f"l{i}{code}", "add-lens-link", "--extraction-id", i, flag, code, "--basis", basis, "--basis-text", text, *(["--basis-reason", why, "--connection-ref", ref] if basis == "context" else []))
def drop(i, code):
    x = c.execute("select link_id from v_live_lens_links where extraction_id=? and coalesce(identity_code,icf_code,needs_code)=?", (i, code)).fetchone()
    if x: r(f"d{i}{code}", "retire-lens-link", "--link-id", x[0], "--reason", "The second reader: the words given do not warrant this group for this row")
W1 = "It is the door of a person who walks with a rollator"; W2 = "The door serves people who walk with a rollator and people moved in a wheelchair"
link(10690, "--identity", "MOB", "named_in_text", "rollator", "")
for i in (10692, 10693, 10694): link(i, "--identity", "MOB", "context", "rollator", W1 if i == 10692 else W2)
link(10695, "--identity", "MOB", "named_in_text", "kørestol", "")
drop(10699, "d420"); link(10699, "--icf", "d465", "context", "seng", "A person lying in a bed on wheels is turned in through the door")
link(10718, "--needs", "A-REACH", "named_in_text", "lettere at nå vandhanen", "")
drop(10720, "d420"); drop(10721, "d420"); link(10721, "--icf", "d460", "context", "elevatoren", "The lift takes the person from one storey to another")
for i in (10788, 10789): link(i, "--icf", "d420", "context", "Forflytning fra seng til stol med rollator", "The person moves over from bed to chair")
if "l10796d420" not in r.d: drop(10796, "MOB"); drop(10796, "d420")
link(10796, "--identity", "MOB", "context", "kan ikke selv rejse sig igen", "The person cannot get up from the floor unaided"); link(10796, "--icf", "d420", "context", "kan ikke selv rejse sig igen", "The person is raised from the floor by others")
for i in range(10823, 10830): link(i, "--icf", "d510", "context", "brusebad", "The room holds shower and washbasin")
link(10852, "--icf", "d465", "context", "kørestol", "The wheelchair is brought up to the toilet"); link(10852, "--needs", "A-REACH", "context", "kørestol", "The wheelchair is brought up to the toilet")
r.end()
