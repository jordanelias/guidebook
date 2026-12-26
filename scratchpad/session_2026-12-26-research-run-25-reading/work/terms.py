"""Terms and quantities the reading found, and the phrases of the sources; each alias type judged on its own line. Resumable: term2_ids.json; term_ids.json for load.py."""
from lib import *
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); RF = {"P": "REF-01248", "P2": "REF-01248", "J": "REF-00990", "A": "REF-01249"}
U = "https://www.access-board.gov/prowag/complete.html"
def obs(f, tag, ph):
    _, q, loc = CTX[f][tag]
    if ph not in q: raise SystemExit(f"{ph} not in {tag}: {q}")
    return r(f"{f} {tag} {ph}.obs", "observe-term", "--ref-id", RF[f], "--surface-form", ph, "--language", "JA" if f == "J" else "EN", "--locator", loc, "--context-quote", q)
ids = json.load(open(W + "/term_ids.json")) if os.path.exists(W + "/term_ids.json") else {}
def new(k, f, tag, ph, en, why, d, dom, dist, dec=None, par=None):
    o = obs(f, tag, ph)
    n = o and r(k, "add-term", "--from-observation", o["observation_id"], "--canonical-en", en, "--rationale", why, "--definition", d, "--domain", dom, "--attestation", "other_source", *[y for t in dist for y in ("--distinct-from", t)])
    if not n: return
    if dec: ids["V:" + k] = n["term_id"]; r(k + ".d", "decline-parameter", "--term-id", n["term_id"], "--reason", dec)
    if par:
        q, cl = par; p = r(k + ".p", "add-parameter", "--term-id", n["term_id"], "--quantity-kind", "time" if k == "walk" else "length", "--quantity-kind-quote", q, "--quantity-kind-source-url", U, "--quantity-kind-source-clause", cl, "--quantity-kind-ref-id", "REF-01248")
        if p: ids["P:" + k] = p["parameter_id"]
NO = "No term held names it: those on crossings hold the crossing with sound and light, the arrow to be felt and the time given to cross."
new("tone", "A", "a5", "pushbutton locator tones", "pushbutton locator tones", NO, "A sound that a push button at a street crossing repeats, by which a person who does not see finds the button.", "wayfinding", ["TERM-336", "TERM-151"], dec="A sound and how it is made, not a quantity; how far it is heard and how loud it is are quantities of their own.")
new("count", "A", "a22", "audible countdown", "audible countdown", NO, "A voice at a street crossing that counts down the seconds left to cross.", "wayfinding", ["TERM-336", "TERM-342"], dec="Whether there is such a voice and what it does, not a quantity.")
new("zone", "P2", "q10", "passenger loading zone", "passenger loading zone", "Held are the size of the place where the vehicle stops and of the strip beside it; none is that there is such a place and how many.", "A place at a street or entrance where people get in and out of vehicles, by whether one is made for disabled people.", "circulation", ["TERM-403", "TERM-359"], dec="Whether there is such a place, not a quantity; its measures are held as quantities of their own.")
new("ramp", "P2", "q69", "curb ramp", "curb ramp", "Held are the width of a dropped kerb, the slope of its sides and the height of kerbs; none is the dropped kerb itself.", "A place where a kerb is lowered or a slope built up to it so that wheels cross, by where there is one.", "circulation", ["TERM-335", "TERM-538", "TERM-089"], dec="Whether and where there is one, not a quantity; its measures are held as quantities of their own.")
new("line", "P", "p56", "edge of the farthest associated crosswalk line", "farthest associated crosswalk line", "No quantity held is a distance of a push button from the crossing that it serves.", "Distance between a push button at a street crossing and the side of the dropped kerb or the outer line of the crossing.", "reach", [], par=("Pedestrian push buttons shall be located no greater than 5 feet from the side of a curb ramp run or the edge of the farthest associated crosswalk line from the center of the intersection.", "R307.4"))
new("kerb", "P", "p56", "from the edge of the curb or pavement", "from the edge of the curb or pavement", "No quantity held is a distance of a push button from the road.", "Distance between a push button at a street crossing and the edge of the kerb or road.", "reach", [], par=("Pedestrian push buttons shall be located between 1.5 and 10 feet from the edge of the curb or pavement.", "R307.4"))
new("apart", "P", "p65", "separation between pedestrian push buttons", "separation between pedestrian push buttons", "No quantity held is a distance between two push buttons.", "Distance between two push buttons on one street corner.", "wayfinding", [], par=("Where two pedestrian push buttons are provided on the same corner, they shall be 10 feet or more apart.", "R307.4.1"))
new("heard", "A", "a5", "loud enough to be heard", "loud enough to be heard", "No quantity held is a distance over which a sound is heard.", "Distance from its source over which the sound that leads to a push button at a street crossing is heard.", "acoustic", [], par=("shall be audible 6 to 12 feet from the push button , or to the building line, whichever is less", "R307.8.2"))
new("walk", "P", "p50", "walk interval", "walk interval", "The term held, time given to cross a street, is the whole time and was declined because it was given as a walking speed; this is its first part, and it is given in seconds.", "Time for which a signal at a street crossing says walk, before the time left to finish crossing begins.", "wayfinding", ["TERM-342"], par=("The walk interval shall be 7 seconds minimum.", "R306.2"))
r("dom", "amend-term", "--term-id", r.d["heard"]["term_id"], "--field", "domain", "--replacement", "acoustic", "--reason", "The domain is spelled acoustic for every other term")
json.dump(ids, open(W + "/term_ids.json", "w")); r.end(); print(ids)
