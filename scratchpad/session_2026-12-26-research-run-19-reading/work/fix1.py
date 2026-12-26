"""The second readers' faults of the first reading, applied row by row; a setting is taken in the reader's own words. Rows whose subject, words, quote or groups were wrong are withdrawn and stand anew in rows_FT, rows_FL and rows_FN. Resumable: fix1_ids.json."""
from lib import *
r = Run("fix1_ids"); ctx = json.load(open(W + "/ctx.json")); d = json.load(open(W + "/term_ids.json"))
def term(k, f, tag, ref, form, lang, name, why, de, dom, dec, *dis):
    _, q, loc = ctx[f][tag]; o = r(k + ".o", "observe-term", "--ref-id", ref, "--surface-form", form, "--language", lang, "--locator", loc, "--context-quote", q)
    n = o and r(k, "add-term", "--from-observation", o["observation_id"], "--canonical-en", name, "--rationale", why, "--definition", de, "--domain", dom, "--attestation", "other_source", *[y for t in dis for y in ("--distinct-from", t)])
    if n: d[k] = n["term_id"]; r(k + ".d", "decline-parameter", "--term-id", n["term_id"], "--reason", dec)
term("waste", "FT", "wa2", "REF-01233", "Felles avfallssystem", "NO", "shared waste system", "The term held is a bin beside a toilet; this is where the people of a building throw their waste.", "The place or device in which all who live or work in a building throw their waste, by whether disabled people can reach and use it.", "housing", "A provision; the height of its opening is recorded as a height of reach.")
term("door", "FT", "do0b", "REF-01233", "Dør, port og lignende", "NO", "doors and gates", "The terms held are on kinds of door and their parts; none is on a door as such.", "Any door or gate, by whether people see it, understand it and can use it.", "circulation", "The thing itself; its width, force and floor space have entries of their own.")
term("soap", "FN", "sh11b", "REF-01234", "recessed soap holders", "EN", "soap holders", "The term held is a dispenser at a washbasin; this is the place for soap in a shower.", "The place for soap in a shower, by whether a seated person can reach it.", "bathroom", "A provision, present or absent; it is not one quantity.", "TERM-428")
json.dump(d, open(W + "/term_ids.json", "w"))
X = {5942: "The value was cut off within the unit.", 6005: "The term is a bin beside a toilet; the clause is on the waste system of a building.", 6006: "The term is on light; the clause names none.", 6016: "Filed as the height of a shower seat by a slip of the number; it is the distance from a corner.", 6028: "The term is light outdoors; the clause is on a stairwell.", 6049: "The term is on the same place on every floor; the clause asks for a mark of the storey.", 6050: "The groups rested on another sentence.", 6077: "People who do not hear were left out, and the ground for blind people was another sentence.", 6081: "The clause names no lever.", 6083: "The groups rested on another sentence, and the setting named washbasins.",
 6100: "The quote of the relation belonged to the sentence before.", 6104: "A figure was kept in words.", 6107: "The quote of the relation belonged to the sentence before.", 6108: "The quote of the relation belonged to another sentence.", 6110: "The quote of the relation belonged to the statement before.", 6112: "The quote of the relation belonged to the statement before.", 6117: "The quote of the relation belonged to another statement.", 6118: "The quote of the relation belonged to another statement.", 6114: "",
 6189: "The term is a way in without a step; the clause is on the join of a ramp with the ground.", 6257: "The groups were those of the plan's place, not of its colours.", 6315: "The term is pipes behind a toilet.", 6316: "The term is pipes behind a toilet.", 6336: "The term is pipes behind a toilet.", 6355: "The term is a mirror in a lift.", 6379: "The term is a shelf beside a toilet.", 6392: "The quote ended before the figure.", 6395: "The groups rested on the floor of the bath.", 6396: "The groups rested on the floor of the bath.", 6419: "The value was cut short.", 6467: "The groups rested on the lock and on the lower viewer.", 6503: "The term is a handle in the shape of a D.", 6504: "The term is a handle in the shape of a D.", 6506: "The term is a way in without a step; the clause does not ask for one.", 6517: "The value was cut short.", 6520: "The value was cut short."}
import sqlite3
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
a2 = json.load(open(W + "/row_ids_L.json"))["a2.2"]["extraction_id"]; X.pop(6114); X[a2] = "The quote of the relation belonged to the sentence before."
for i, y in X.items(): r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", "Second reading: " + y + " Written anew.")
def am(i, f, v, y): r(f"a{i}{f}", "amend-extraction", "--extraction-id", i, "--field", f, "--value", v, "--reason", "Second reading: " + y)
for i in (6103, 6123): am(i, "figure_role", "finding", "the sentence says how the rails are; it asks for nothing.")
for i in (6243, 6244): am(i, "comparator", "=", "the clause gives the size and does not say that it is the least.")
for n in ("T1", "T2", "L", "N1", "N2", "N3", "N4"):
    for x in json.load(open(f"{W}/read_{n}_out.json"))["rows"]:
        for f in x.get("faults") or []:
            if f["field"] == "setting" and x["id"] not in X: r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"].rstrip(": "), "--reason", "Second reading: " + f["problem"][:400])
def links(i): return {(l[1] or l[2] or l[3]): l[0] for l in c.execute("select link_id,identity_code,icf_code,needs_code from v_live_lens_links where extraction_id=?", (i,))}
def drop(i, *codes):
    for k in codes:
        l = links(i).get(k)
        if l: r(f"rl{i}{k}", "retire-lens-link", "--link-id", l, "--reason", "Second reading: the passage of this row does not concern this group.")
def add(i, codes, tx, y):
    for f, k in zip(("--identity", "--icf", "--needs"), codes.split()): r(f"l{i}{k}", "add-lens-link", "--extraction-id", i, f, k, "--basis", "context", "--basis-text", tx, "--basis-reason", y)
drop(6149, "BLIND", "b210", "A-NOSIGHT"); drop(6157, "COM"); drop(6465, "MOB", "d465", "A-REACH"); drop(6466, "LMB", "d445", "A-PRECISION")
for (i,) in c.execute("select extraction_id from v_live_lens_links where identity_code='COM' and extraction_id between 5939 and 6522").fetchall(): drop(i, "COM")
add(6285, "BLIND b210 A-NOSIGHT", "visually contrasting", "What stands out in lightness or colour is for people who see badly")
for i in (6436, 6500): add(i, "LMB d445 A-PRECISION", "lever handles", "A part that needs no grip or force is for people with little use of their hands")
add(6470, "LMB d445 A-PRECISION", "operable with one hand", "A part worked with one hand is for people with little use of their hands")
r.end()
