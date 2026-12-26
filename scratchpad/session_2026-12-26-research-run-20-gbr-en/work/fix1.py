"""The second readers' faults of the first reading, applied row by row; a setting is taken in the reader's own words from the answer file. Rows whose subject, words or relation were wrong are withdrawn and stand anew in rows_F.txt. Resumable: fix1_ids.json."""
import sqlite3
from lib import *
r = Run("fix1_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
X = {6677: "The relation named a flight too long, which the source ties to strength and not to falling.", 6731: "The figure is the gap between a rail and its support; the subject is the gap between rail and wall. Held in the gap on measures without a quantity.", 6739: "The words carried the mark of a footnote, and the subject was the floor before a machine.", 6756: "The words carried the mark of a footnote.", 6759: "The subject means that the main entrance is the accessible one; the clause asks that the entrance be found.",
 6806: "The subject is a fire door in a home; the clause is on doors in general.", 6813: "The height is for people who stand; the groups were those of the lower counter.", 6842: "The subject is a device that stops a closing door; this one keeps the door open.", 6851: "The subject is braille, which the source does not name.", 6856: "The subject is the size of a mirror; the figure is the height of its lower edge.", 6871: "One row held a duty and the harm it avoids.",
 6885: "The subject is floor space for a helper; the sentence is on a toilet for all sexes.", 6892: "The subject is a room kept free of stored things; the clause is on the number of large cubicles.", 6913: "The subject is letters and symbols; the clause is on fittings and rails.", 6919: "The words say that the standard seat falls short for some people: a finding of harm.", 6922: "The subject is pipes behind a toilet; the clause is on the flush control.", 6923: "The subject is pipes behind a toilet; the clause is on the flush control.", 6932: "The subject is the arc of a door leaf; the clause says where the door stands.", 6934: "The figure runs from the front of the pan to the basin, not from the middle line of the toilet. Held in the gap on measures without a quantity.", 6937: "The subject is letters and symbols; the clause is on a grab rail.",
 6949: "The rails stand at a basin; the subject is rails at a toilet or urinal. Held in the gap on measures without a quantity.", 6951: "The figure is the height of the upper edge of a mirror; the subject is its size. Held in the gap on measures without a quantity.", 6963: "On the page the 1400 mm mark the clothes hook; the rail is marked at its lower end only.", 7022: "The subject is the length or width of the bench; the figure is its height.", 7038: "The subject is a light that goes on by itself; the clause forbids a light on a timer.", 7039: "The sentence says what goes wrong with a light on a timer: a finding of harm.", 7061: "The words broke off before the number.", 7073: "The subject is the counter at an entrance; the length of a bar counter is held in the gap on measures without a quantity.", 7080: "The degree sign was cut off.",
 7103: "The subject is a help call in a toilet; the clause covers every emergency cord.", 7111: "The subject is switching the lights of a room; the clause is on socket outlets.", 7153: "The figure is the gap between a rail and its support; the subject is the gap between rail and wall. Held in the gap on measures without a quantity.", 7156: "The subject means that the main entrance is the accessible one; the clause asks for one accessible entrance of any kind.", 7237: "The subject is a door that can be unlocked from outside; the sentence is on doors that ease the way in, and reports what helps."}
ctx = {v["extraction_id"]: k for k, v in json.load(open(W + "/row_ids_C.json")).items() if v.get("figure_role")}
for t, y in (("un12.1", "The figure is the height of the lower edge of a mirror; the subject is its size."), ("un12.2", "The figure is the height of the upper edge of a mirror; the subject is its size. Held in the gap on measures without a quantity.")): X[json.load(open(W + "/row_ids_C.json"))[t]["extraction_id"]] = y
for i, y in X.items(): r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", "Second reading: " + y + ("" if "gap on measures" in y else " Written anew."))
def am(i, f, v, y): r(f"a{i}{f}", "amend-extraction", "--extraction-id", i, "--field", f, "--value", v, "--reason", "Second reading: " + y)
for i in (6642, 6690, 6707, 6763, 6870, 6896, 7197): am(i, "figure_role", "finding", "the sentence says how things are; it asks for nothing.")
for i in (6666, 6667): am(i, "comparator", "=", "the clause gives the size and does not say that it is the least.")
for i in (6929, 6930): am(i, "comparator", ">=", "the drawings the clause points to say that it is the least.")
for n in range(1, 9):
    for x in json.load(open(f"{W}/read_{n}_out.json"))["rows"]:
        if x["id"] in X: continue
        for f in x.get("faults") or []:
            if f["field"] == "setting": r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", f"Second reading ({W[21:]}/read_{n}_out.json): " + f["problem"])
            if f["field"] == "where": r(f"w{x['id']}", "amend-extraction", "--extraction-id", x["id"], "--field", "source_section", "--value", f["correct"], "--reason", "Second reading: " + f["problem"])
FL = {"i": "--identity", "f": "--icf", "n": "--needs"}
def relens(i, *new):
    """The row's links become exactly these: (codes, basis, words, reason)."""
    if f"g{i}" in r.d: return
    want = {}
    for codes, b, words, why in new:
        for kind, v in zip("ifn", codes.split()):
            if v != "-": want[v] = (kind, b, words, why)
    have = {next(x for x in l[1:4] if x): l for l in c.execute("select link_id,identity_code,icf_code,needs_code,basis,basis_text,coalesce(basis_reason,'') from v_live_lens_links where extraction_id=? order by link_id", (i,))}
    def add(v): k, b, words, why = want[v]; r(f"g{i}+{v}", "add-lens-link", "--extraction-id", i, FL[k], v, "--basis", b, "--basis-text", words, *(["--basis-reason", why] if b == "context" else []))
    def ret(v): r(f"g{i}-{v}", "retire-lens-link", "--link-id", have[v][0], "--reason", "Second reading: the words did not warrant this group for this figure, or another ground does.")
    for v in want:
        if v not in have: add(v)
    for v, l in have.items():
        if v not in want: ret(v)
        elif (l[4], l[5]) != want[v][1:3]: ret(v); add(v)
    if not any(k.startswith(f"g{i}+") or k.startswith(f"g{i}-") for k, _ in r.fails): r.d[f"g{i}"] = {}; json.dump(r.d, open(r.p, "w"), ensure_ascii=False, indent=0)
N, C = "named_in_text", "context"; TY = "typically concerns wheelchair users"; SEE = "What stands out in lightness or colour, and light itself, is for people who see badly"; HAND = "A part that needs no grip or force is for people with little use of their hands"; TR = "A person moves over from a wheelchair"
for i in (6662, 6663): relens(i, ("MOB d450 A-STABLE", C, "risk of tripping", "People who walk with difficulty use it"), ("- d465 A-REACH", C, "reasonably smooth", "Small wheels are stopped by a rough or loose surface"))
relens(6723, ("MOB d450 A-STABLE", C, "handrail", "A support to hold is for people who walk unsteadily or transfer"), ("LPA - A-SIZE", N, "those of short stature", ""))
relens(6755, ("MOB d470 A-EFFORT", C, "alight from the vehicle", "A short way matters to people who tire or walk with difficulty"))
relens(6764, ("DEAF b230 A-NOSOUND", N, "hearing, vision, speech or mobility impairment", ""), ("BLIND b210 A-NOSIGHT", N, "hearing, vision, speech or mobility impairment", ""), ("MOB d465 A-REACH", N, "wheelchair users", ""), ("- - A-NOSPEECH", N, "hearing, vision, speech or mobility impairment", ""))
relens(6774, ("MOB d465 A-REACH", C, "visibility", "A person who sits in a wheelchair sees and is seen through the lower part"), ("LPA - A-SIZE", C, "visibility", "The reason given names people of all heights"))
relens(6797, ("LMB d440 A-PRECISION", C, "closed fist", HAND))
relens(6863, ("MOB d450 A-STABLE", C, "stairs suitable for ambulant disabled people", "People who walk with difficulty use it"), ("BLIND b210 -", C, "single steps", "A person who sees badly may miss a single step and fall"))
relens(6894, ("MOB d530 A-SELFCARE", N, "wheelchair users", ""))
relens(6900, ("- d350 A-NOSPEECH", N, "People with difficulty communicating", ""))
for i in (6907, 6908): relens(i, ("MOB d530 A-SELFCARE", N, "reachable from a wheelchair", ""))
relens(6909, ("DEAF b230 A-NOSOUND", C, "Visual and audible indicators", "A sign to be seen serves people who do not hear it"), ("BLIND b210 A-NOSIGHT", C, "Visual and audible indicators", "A sign to be heard serves people who do not see it"))
relens(6916, ("MOB d465 A-REACH", C, "belongings on the floor", "A person in a wheelchair or who walks with difficulty cannot well pick things up from the floor"))
relens(6943, ("MOB d530 A-SELFCARE", C, "WC 480 mm", TR + ", or sits down and rises with difficulty"))
relens(6952, ("MOB d465 A-REACH", N, "wheel chair users and ambulant disabled people", "")) if False else relens(6952, ("MOB d465 A-REACH", C, "wheel chair users and ambulant disabled people", "The drawing names them as the people the basin and its fittings are for"))
relens(6964, ("MOB d530 A-SELFCARE", C, "Height of toilet seat", "Disabled people who walk sit down and rise with difficulty"))
relens(6965, ("MOB d530 -", C, "Cubicle for ambulant disabled people", "The drawing is of the cubicle made for them"))
relens(6972, ("MOB d530 A-STABLE", N, "To support a person who is standing", ""))
relens(6992, ("MOB d465 -", C, "wheelchair turning space", "The floor on which a wheelchair stands and turns"))
relens(6998, ("MOB d420 A-SELFCARE", C, "transfer seat", TR))
relens(7028, ("MOB d540 A-SELFCARE", C, "side safety rails", "They keep a person who lies on the bench from falling"))
relens(7030, ("LMB d440 A-PRECISION", C, "easily operated push button", HAND))
relens(7063, ("MOB d920 A-REACH", N, "wheelchair spaces", ""), ("DEAF d315 A-NOSOUND", N, "those who need to be near lip readers or sign interpreters", ""), ("BLIND b210 -", N, "difficulty hearing or seeing on one side", ""))
relens(7064, ("MOB d920 A-REACH", N, "wheelchair spaces", ""), ("DEAF d315 A-NOSOUND", N, "those who need to be near lip readers or sign interpreters", ""), ("BLIND b210 -", N, "difficulty hearing or seeing on one side", ""))
relens(7081, ("LMB d440 A-PRECISION", C, "easy to grip and operate", HAND))
relens(7083, ("LMB d445 A-REACH", C, "without using both hands simultaneously", "A person may have the use of one hand only"))
relens(7104, ("MOB d465 A-REACH", C, "a person sitting or standing", "A person who sits in a wheelchair must be able to read it"))
relens(7109, ("BLIND b210 A-NOSIGHT", C, "visually contrasting with its background", SEE))
r.end()
