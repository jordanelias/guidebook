"""The phrases of the sources; each alias type judged on its own line. Resumable: term2_ids.json."""
from lib import *
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); RF = {"D": "REF-00995", "H": "REF-01252", "C": "REF-01253"}
L = [("D", "d1", "vrije en vlakke draairuimte", "TERM-003", "SYNONYM", "The level free space, by its diameter, in which a wheelchair turns."),
 ("D", "d2", "vrije doorgangshoogte", "TERM-061", "SYNONYM", "The free height under which people pass."),
 ("D", "d5", "geleidelijn", "TERM-010", "NARROWER", "A line laid for blind people to follow; the term takes in paving that warns."),
 ("D", "d5b", "gidslijn", "TERM-217", "SYNONYM", "An element that is there anyway and that a blind person can follow."),
 ("D", "d7", "versmalling", "TERM-002", "-", "A stretch where the way is narrower, not the width of the way."),
 ("D", "d12", "helling van 2 % in de richting dwars op de normale looprichting", "TERM-117", "-", "The phrase holds the value; the slope across the way is what it describes."),
 ("D", "d14", "Niveauverschillen", "TERM-090", "SYNONYM", "Differences of level between two floors or grounds."),
 ("D", "d20", "tussenbordes", "TERM-092", "SYNONYM", "The level landing between two runs of a ramp."),
 ("D", "d27", "tussenbordes", "TERM-562", "BROADER", "Here the landing of a stair; the word also names that of a ramp."),
 ("D", "d24", "afrijdbeveiliging", "TERM-119", "BROADER", "The edge that stops a wheel at the open side of a ramp; the term is its height."),
 ("D", "d25", "leuning", "TERM-134", "SYNONYM", "The rail beside a ramp that a hand holds."),
 ("D", "d29", "trapleuning", "TERM-134", "NARROWER", "The rail of a stair."),
 ("D", "d28", "optrede", "TERM-207", "SYNONYM", "The height of one step; the article defines it so."),
 ("D", "d28", "aantrede", "TERM-206", "SYNONYM", "The depth of one step from nosing to nosing; the article defines it so."),
 ("D", "d33", "verticale plateauliften", "TERM-481", "SYNONYM", "Lifting platforms that go straight up."),
 ("D", "d33", "hefplateau", "TERM-357", "BROADER", "The platform itself; the term is its width and depth."),
 ("D", "d36", "vrije en vlakke doorgangsbreedte", "TERM-021", "BROADER", "The free width of any passage, a door among them; the rule uses it for corridors too."),
 ("D", "d37", "draaideur", "TERM-129", "SYNONYM", "A door that turns about its middle."),
 ("D", "d39", "vrije en vlakke wand- en vloerbreedte", "TERM-113", "SYNONYM", "The free wall and floor beside the handle of a door."),
 ("D", "d42", "aangepaste parkeerplaats", "TERM-027", "SYNONYM", "A parking place for disabled people."),
 ("D", "d43", "verlaagd gedeelte", "TERM-226", "BROADER", "The lowered part of a desk; the term is the desk."),
 ("D", "d45", "pashokjes", "TERM-565", "NARROWER", "Cubicles for trying on clothes."),
 ("D", "d46", "sanitair blok", "TERM-072", "-", "A group of toilets or showers in a building, defined for counting."),
 ("D", "d47", "aangepast toilet", "TERM-009", "NARROWER", "The toilet room for disabled people."),
 ("D", "d51", "transferzone", "TERM-168", "NARROWER", "The free floor beside a toilet or seat for moving over from a wheelchair."),
 ("D", "d55", "douchezitje", "TERM-254", "BROADER", "A seat in a shower, folding or not."),
 ("D", "d57", "slipvrij oppervlak", "TERM-263", "SYNONYM", "A floor on which one does not slip."),
 ("H", "h4", "werkgewicht van de deur", "TERM-005", "SYNONYM", "The force needed to open the door, given in kilograms-force."),
 ("H", "h6", "verticale handgreep", "TERM-472", "SYNONYM", "An upright bar as the handle of a door."),
 ("H", "h7", "overschrijdingsdiepte van de muur", "TERM-127", "SYNONYM", "How far the wall stands out in front of the closed door."),
 ("H", "h11", "contactgevoelige rand", "TERM-382", "SYNONYM", "The edge of a lift door that opens it again when touched."),
 ("H", "h12", "holle hoek", "TERM-288", "-", "The corner itself; the term is the distance from it."),
 ("H", "h15", "overzetruimte", "TERM-168", "NARROWER", "The place for a wheelchair beside a seat, for moving over to it."),
 ("H", "h21", "huislift", "TERM-014", "NARROWER", "A lift inside one home."),
 ("H", "h26", "domotica", "TERM-271", "SYNONYM", "The control of a home's fittings by electronics."),
 ("H", "h28", "toegangsruimte", "TERM-168", "NARROWER", "The strip of floor on which a wheelchair comes up to a thing without turning."),
 ("H", "h33", "Thermostatische mengkranen", "TERM-023", "SYNONYM", "Taps that keep the water at the temperature set."),
 ("H", "h36", "schuifdeur", "TERM-250", "SYNONYM", "A door that slides."),
 ("H", "h39", "antislipvloer", "TERM-263", "SYNONYM", "A floor on which one does not slip."),
 ("H", "h41", "douchebak", "TERM-370", "BROADER", "The tray or floor of a shower; the term is its size."),
 ("H", "h45", "lavabo", "TERM-365", "-", "The washbasin itself; the term is the height of its rim."),
 ("H", "h53", "drempelbrug", "TERM-089", "NARROWER", "A small loose ramp over a threshold."),
 ("H", "h59", "Japans WC", "TERM-432", "-", "A toilet that washes and dries the person; the term is the seat of any toilet."),
 ("C", "c2", "Changing places", "TERM-058", "SYNONYM", "The toilet room with an adult changing bench and a hoist."),
 ("C", "c2", "tillift", "TERM-474", "SYNONYM", "A device that lifts a person out of a wheelchair."),
 ("C", "c11", "verzorgingstafel (voor volwassenen)", "TERM-289", "SYNONYM", "The bench on which an adult is cared for lying down."),
 ("C", "c14", "plafondhoogte", "TERM-544", "SYNONYM", "The height of the ceiling.")]
r("t696", "correct-cell", "--table", "term_aliases", "--row", 696, "--set", "alias_type=NARROWER", "--reason", "The toilet room for disabled people, one kind of the bathroom the term names; the Flemish rule uses the phrase (article 30)")
for f, tag, ph, term, ty, why in L:
    _, q, loc = CTX[f][tag]
    if ph not in q: print("NOT IN QUOTE", tag, ph); continue
    o = r(f"{f} {tag} {ph}.obs", "observe-term", "--ref-id", RF[f], "--surface-form", ph, "--language", "NL", "--locator", loc, "--context-quote", q)
    if o and r(f"{f} {tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{f} {tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "instrument" if f == "D" else "other_source")
o = r("wash.obs", "observe-term", "--ref-id", "REF-01252", "--surface-form", "stopcontact dicht bij de toiletpot", "--language", "NL", "--locator", "Criteriafiche 8, p. 34", "--context-quote", "Er wordt een stopcontact dicht bij de toiletpot geplaatst om een Japans WC te kunnen installeren")
n = o and r("wash", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "socket beside the toilet", "--rationale", "Held are sockets set higher on the wall; none is the socket beside a toilet that a washing toilet needs.", "--definition", "A socket outlet beside a toilet, so that a toilet seat that washes and dries the person can be fitted.", "--domain", "bathroom", "--attestation", "other_source", "--distinct-from", "TERM-268")
if n: json.dump({"V:wash": n["term_id"]}, open(W + "/term_ids.json", "w")); r("wash.d", "decline-parameter", "--term-id", n["term_id"], "--reason", "Whether there is such a socket, not a quantity.")
r.end()
