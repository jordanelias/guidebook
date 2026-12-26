"""Terms the reading found, and the phrases of the sources; each alias type judged on its own line. Resumable: term2_ids.json; term_ids.json for load.py."""
from lib import *
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); RF = {"P": "REF-01251", "P2": "REF-01251", "P3": "REF-01251", "J": "REF-00991", "B": "REF-01250"}
def obs(f, tag, ph):
    _, q, loc = CTX[f][tag]
    if ph not in q: raise SystemExit(f"{ph} not in {tag}: {q}")
    return r(f"{f} {tag} {ph}.obs", "observe-term", "--ref-id", RF[f], "--surface-form", ph, "--language", "JA" if f == "J" else "EN", "--locator", loc, "--context-quote", q)
ids = json.load(open(W + "/term_ids.json")) if os.path.exists(W + "/term_ids.json") else {}
def new(k, f, tag, ph, en, why, d, dom, dist, dec):
    o = obs(f, tag, ph)
    n = o and r(k, "add-term", "--from-observation", o["observation_id"], "--canonical-en", en, "--rationale", why, "--definition", d, "--domain", dom, "--attestation", "other_source", *[y for t in dist for y in ("--distinct-from", t)])
    if n: ids["V:" + k] = n["term_id"]; r(k + ".d", "decline-parameter", "--term-id", n["term_id"], "--reason", dec)
new("kick", "P2", "p25", "Kick plates", "kick plates", "Held is the strip on the wall of a corridor; none is the plate on a door.", "A plate on the lower part of a door that takes the knocks of a wheelchair.", "circulation", ["TERM-442"], "Whether there is such a plate and what it is made of; one source gives its height, 350 mm, which stands in the setting of its row.")
new("board", "P2", "p93", "pullout board", "pullout board", "Held are the free worktop beside a cooker and worktops whose height can be changed; none is a board drawn out below the worktop.", "A board below a kitchen worktop that is drawn out so that a person who sits can work at it.", "furniture", ["TERM-346", "TERM-265"], "Whether there is such a board, not a quantity.")
new("cup", "P2", "p96", "Cupboard doors", "cupboard doors", "Held are the cupboard built into the wall and storage reached from a wheelchair; none is the door of a cupboard.", "The doors of a cupboard, by how far they swing open and whether people walk into them.", "furniture", ["TERM-264", "TERM-349"], "How such doors open; the angle has no unit held here and stands in the words of the rows.")
if "s1" in CTX.get("P3", {}): new("trap", "P3", "s1", "S trap waste", "S trap waste", "Held are the valves and pipes against which a back comes to rest; none is the waste pipe that takes the room beside a toilet.", "The waste pipe of a toilet, by whether it leaves room beside the toilet for a frame or a wheelchair.", "bathroom", ["TERM-405"], "Which way the pipe runs, not a quantity.")
json.dump(ids, open(W + "/term_ids.json", "w"))
L = [("J", "j3", "車椅子のすれ違いに支障がない場所", "TERM-188", "BROADER", "The place where two wheelchairs pass; the term is the distance from one to the next."),
 ("J", "j5", "点状ブロック等", "TERM-010", "NARROWER", "Paving with dots that warns; the term takes in paving with lines that guides."),
 ("J", "j8", "突出物", "TERM-242", "BROADER", "The object that stands out; the term is how far it does."),
 ("J", "j11", "蹴上げの寸法", "TERM-207", "SYNONYM", "The height of a step."),
 ("J", "j12", "踏面の寸法", "TERM-206", "SYNONYM", "The depth of a step."),
 ("J", "j16", "段鼻の突き出し", "TERM-116", "SYNONYM", "The projection of the nosing of a step."),
 ("J", "j18", "回り階段", "TERM-198", "NARROWER", "A winding stair, one kind of stair."),
 ("J", "j30", "籠の奥行き", "TERM-356", "NARROWER", "The depth of the lift car."),
 ("J", "j34", "籠の幅", "TERM-356", "NARROWER", "The width of the lift car."),
 ("J", "j42", "車椅子使用者用便房", "TERM-009", "NARROWER", "A toilet cubicle for wheelchair users."),
 ("J", "j45", "受け口の高さ", "TERM-490", "SYNONYM", "The height of the rim of a urinal, as the clause uses it."),
 ("J", "j48", "車椅子使用者用客室", "TERM-455", "SYNONYM", "The guest room of a hotel for wheelchair users."),
 ("J", "j60", "車椅子使用者用駐車施設", "TERM-027", "SYNONYM", "The parking bay for wheelchair users."),
 ("J", "j62", "案内板", "TERM-463", "SYNONYM", "A board that shows where things lie in a building."),
 ("J", "j64", "視覚障害者移動等円滑化経路", "TERM-048", "NARROWER", "The way to the information of a building made for blind people."),
 ("P", "p8", "Resting areas", "TERM-092", "BROADER", "Any level place to rest; the term is the landing between two runs of a ramp."),
 ("P", "p12", "cross-fall gradient", "TERM-401", "-", "Here the slope of a platform away from a house; the words name a slope across a way, which is another term."),
 ("P", "p14", "raised kerb", "TERM-119", "BROADER", "The kerb along the open side of a ramp; the term is its height."),
 ("P", "p27", "clear opening width", "TERM-021", "SYNONYM", "The width left to pass through when a door stands open."),
 ("P", "p35", "spy hole viewers", "TERM-363", "SYNONYM", "The spyhole in a door."),
 ("P", "p39", "delayed self-closing mechanism", "TERM-132", "NARROWER", "A device that closes a door by itself after a wait."),
 ("P", "p40", "Rising butt hinges", "TERM-252", "NARROWER", "A hinge by which a door falls shut behind a person."),
 ("P", "p44", "clear circulation space", "TERM-168", "SYNONYM", "Free floor on which a wheelchair moves in a room."),
 ("P", "p56", "drop-down rail", "TERM-008", "NARROWER", "A support rail that folds up out of the way."),
 ("P", "p61", "toilet roll holder", "TERM-424", "SYNONYM", "Where the toilet paper hangs."),
 ("P", "p73", "level access shower", "TERM-189", "SYNONYM", "A shower with no edge to step over."),
 ("P", "p88", "knee recess", "TERM-183", "BROADER", "The free space for the knees below a worktop; the term is its width."),
 ("P", "p117", "solid wall or panel below a window", "TERM-186", "-", "The wall itself in a sentence about its height; the term is that height."),
 ("B", "b1", "reverberation time", "TERM-007", "SYNONYM", "The time in which sound dies away in a room."),
 ("B", "b3", "SNR", "TERM-374", "SYNONYM", "The abbreviation that the paper gives for signal-to-noise ratio.")]
for f, tag, ph, term, ty, why in L:
    o = obs(f, tag, ph)
    if o and r(f"{f} {tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{f} {tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
r.end(); print(ids)
