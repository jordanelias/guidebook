"""Two new terms and the phrases of the three sources; each alias type judged on its own line. Resumable: term2_ids.json; term_ids.json for load.py."""
from lib import *
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); G, A, X = ("G", "REF-01247"), ("A", "REF-00530"), ("W", "REF-00985")
def obs(s, tag, ph):
    _, q, loc = CTX[s[0]][tag]
    if ph not in q: raise SystemExit(f"{ph} not in {tag}: {q}")
    return r(f"{s[0]} {tag} {ph}.obs", "observe-term", "--ref-id", s[1], "--surface-form", ph, "--language", "EN", "--locator", loc, "--context-quote", q)
ids = {}
def new(k, s, loc, ph, q, why, d, dom, dist, dec):
    o = r(k + ".obs", "observe-term", "--ref-id", s, "--surface-form", ph, "--language", "EN", "--locator", loc, "--context-quote", q)
    n = o and r(k, "add-term", "--from-observation", o["observation_id"], "--canonical-en", ph, "--rationale", why, "--definition", d, "--domain", dom, "--attestation", "other_source", *[y for t in dist for y in ("--distinct-from", t)])
    if n: ids[k] = n["term_id"]; r(k + ".d", "decline-parameter", "--term-id", n["term_id"], "--reason", dec)
new("nodes", "REF-01247", "3.1.2 p. 64", "conversation nodes", "These conversation nodes can be relatively small for standing conversations".replace("These", "").strip(),
    "The terms held are the alcove for equipment, the seat at a resting place and the quiet place outdoors; none is a place beside a way where people stop to talk or sign.", "Place beside a route, or inside a larger space, where a few people can stop and talk or sign out of the way of others.", "circulation", ["TERM-215", "TERM-535", "TERM-052"], "A place and how it is laid out, not a quantity.")
new("visual", "REF-01247", "1.3.5 p. 40", "Visual connection between floors".split(" between")[0], "Visual connection between floors is a critical consideration for deaf individuals",
    "The terms held are the view of one room from inside it, how much of a room is glass, and the pane in a door; none is that people see from one room, floor or place into another.", "That people in one room, on one floor or outdoors see people and what goes on in another, through openings, glass or open space.", "wayfinding", ["TERM-301", "TERM-296", "TERM-569", "TERM-149"], "What people can see from where they are, not a quantity.")
if ids: json.dump(ids, open(W + "/term_ids.json", "w"))
L = [(G, "g1", "Primary corridors", "TERM-048", "NARROWER", "A main corridor is one kind of circulation route."),
 (G, "g2", "Sidewalks and paths", "TERM-048", "NARROWER", "Ways for people on foot outdoors."),
 (G, "g9", "hold opens", "TERM-132", "-", "The device that keeps a door open; the opposite of what a door closer does."),
 (G, "g10", "corners", "TERM-568", "BROADER", "Any corner; the rounded one is called eased or soft in the text."),
 (G, "g14", "Wider landings", "TERM-562", "NARROWER", "Landings of a stair, the wider ones."),
 (G, "g16", "automatic sliding doors", "TERM-130", "NARROWER", "A power-operated door that slides."),
 (G, "g17", "Airlocks and vestibules", "TERM-329", "-", "The room between two entrance doors of a public building; the term held is of homes."),
 (G, "g18", "Curbs", "TERM-172", "BROADER", "The kerb itself; the term is its height."),
 (G, "g20", "Textured warning strips", "TERM-010", "SYNONYM", "Tactile paving that warns."),
 (G, "g26", "Reflective surfaces", "TERM-569", "BROADER", "Any surface that mirrors, mirrors among them."),
 (G, "g28", "Floor surfaces that allow for some degree of noticable vibration", "TERM-570", "SYNONYM", "A floor through which a stamp is felt."),
 (G, "g30", "Mechanical vibrations", "TERM-157", "NARROWER", "Shaking that comes from equipment."),
 (G, "g31", "strobes", "TERM-013", "SYNONYM", "The flashing light of an alarm."),
 (G, "g32", "Shaking devices", "TERM-026", "SYNONYM", "Devices that shake a bed or chair to alert a person."),
 (G, "g35", "Round tables", "TERM-306", "SYNONYM", "The term, in the plural."),
 (G, "g37", "“horseshoe” seating arrangement", "TERM-303", "SYNONYM", "Seats set in a horseshoe."),
 (G, "g38", "written text (CART)", "TERM-025", "SYNONYM", "What is said, shown as text while it is said."),
 (G, "g42", "backgrounds to sign language", "TERM-298", "SYNONYM", "What is behind a person who signs."),
 (G, "g43", "Glare on surfaces", "TERM-139", "-", "The fault that a surface of low reflection avoids, not the surface."),
 (G, "g48", "adjustable shades", "TERM-163", "NARROWER", "Shades at a window that the user sets."),
 (G, "g55", "reverberation", "TERM-007", "BROADER", "The echo of sound in a room; the term is its duration."),
 (G, "g53", "background noise", "TERM-096", "SYNONYM", "Noise in a room apart from what one wants to hear."),
 (G, "g58", "Electromagnetic (EM) fields", "TERM-398", "BROADER", "Fields of any device; the term is the disturbance they cause in hearing aids."),
 (G, "g61", "Horizontal Datum", "TERM-217", "SYNONYM", "A line along a way, here followed by the eye and not by cane or foot."),
 (G, "g64", "Glass elevators", "TERM-014", "NARROWER", "Lifts with glass walls."),
 (A, "a4", "contrast provided", "TERM-011", "BROADER", "Contrast on a scale that the passage does not name; the term is a difference of reflectance values."),
 (A, "a14", "size of the door frame", "TERM-563", "-", "The size of the frame, named to say what was drawn."),
 (X, "w1", "slopes", "TERM-001", "SYNONYM", "The steepness of the way up to a building."),
 (X, "w1", "plateau", "TERM-092", "SYNONYM", "A level place between two stretches of slope."),
 (X, "w9", "up-slope propulsion", "TERM-093", "NARROWER", "Pushing a wheelchair up a slope.")]
for s, tag, ph, term, ty, why in L:
    o = obs(s, tag, ph)
    if o and r(f"{s[0]} {tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{s[0]} {tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
r.end(); print(ids)
