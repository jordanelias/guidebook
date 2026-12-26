"""The faults of the second round of readings (again_T, again_L, again_N1, again_N2), and four rows on bottle filling with the fault found in 6611. Rows written anew stand in rows_GT, rows_GL, rows_GN. Resumable: fix2_ids.json."""
from lib import *
r = Run("fix2_ids"); ctx = json.load(open(W + "/ctx.json")); d = json.load(open(W + "/term_ids.json"))
q, loc = ctx["T"]["ts4"][1:]
o = r("landing.o", "observe-term", "--ref-id", "REF-01233", "--surface-form", "mellomrepos", "--language", "NO", "--locator", loc, "--context-quote", q)
n = o and r("landing", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "stair landing", "--rationale", "The terms held are the platform between two runs of a ramp and the height between two landings; this is the landing of a stair itself.", "--definition", "A level platform at the head, the foot or between the flights of a stair, by how it is made and placed.", "--domain", "circulation", "--attestation", "other_source", "--distinct-from", "TERM-092", "--distinct-from", "TERM-439")
if n: d["landing"] = n["term_id"]; r("landing.d", "decline-parameter", "--term-id", n["term_id"], "--reason", "A provision; its length and the height between two landings have entries of their own."); json.dump(d, open(W + "/term_ids.json", "w"))
f = json.load(open(W + "/term2_ids.json"))["tr5 Repos.al"]["form_id"]
r("repos", "correct-cell", "--table", "term_aliases", "--row", f, "--set", "alias_type=BROADER", "--reason", "Second round of readings: the word names the landing of a stair as well as of a ramp; the term is the landing of a ramp.")
X = {6027: "The term is a landing of a ramp; the clause is on stairs.", 6532: "The term is a kind of letters; the clause is on information that is easy to read.", 6527: "The groups rested on the height, not on being seen.", 6540: "The mark of harm was missing.", 6466: "Filed as a height of reach; one looks through a viewer.", 6579: "Filed as a height of reach; one looks through a viewer.", 6603: "The term is the floor before a machine; the clause is on a door.", 6621: "The term is a part that is worked; the clause is on where the thing stands.", 6515: "The figure stands in sentence (7).", 6516: "The figure stands in sentence (7)."}
for i, y in X.items(): r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", "Second round of readings: " + y + " Written anew.")
for n in ("again_T", "again_L", "again_N1", "again_N2"):
    for x in json.load(open(f"{W}/{n}_out.json"))["rows"]:
        for f in x.get("faults") or []:
            if f["field"] == "setting" and x["id"] not in X: r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", "Second round of readings: " + f["problem"][:400])
B = "station for filling water bottles on a barrier-free storey of buildings that must be barrier-free in Nova Scotia, also where the standard CSA B651 is followed for the rest"
for i, e in ((6264, "; clear floor in front, one side"), (6265, "; clear floor in front, the other side"), (6266, ""), (6267, "; height at which it is worked, above the floor")): r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + B + e, "--reason", "Table 3.8.3.1, note 3: these stations must follow the regulations even where the standard is used for the rest.")
r.end()
