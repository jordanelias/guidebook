"""The phrases of the two Belgian sources; each alias type judged on its own line. Resumable: term2_ids.json."""
from lib import *
import sqlite3
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
P = dict(c.execute("select 'P'||parameter_id, term_id from base_parameters"))
L = [("V", "a3", "draaicirkel", "P5", "SYNONYM", "The circle, given by its diameter, that a wheelchair needs to turn."),
 ("U", "c1", "minimale vrije breedte", "P4", "BROADER", "The free width of any way, here of a pavement; the term is the width of a way people move along."),
 ("V", "a1", "voetgangersweg", "TERM-048", "BROADER", "A way for people on foot outdoors; the term is the route through a building."),
 ("V", "a1", "vrije hoogte", "P11", "SYNONYM", "The free height above a way."),
 ("V", "a5", "stoepranden", "P49", "BROADER", "The kerbs themselves; the term is their height."),
 ("V", "a11", "stoepranden die door de fabrikant gekwalificeerd worden als \"modellen speciaal voor gehandicapten\"", "TERM-579", "NARROWER", "Ready-made sloping kerbs at a crossing, one way of making it passable for wheels."),
 ("V", "a6", "maximale hellingspercentage", "P3", "-", "A greatest value, not a name of the slope."),
 ("V", "a6c", "dwarshelling", "P34", "SYNONYM", "The slope at right angles to the way."),
 ("U", "t3", "dwarse helling", "P34", "SYNONYM", "The slope at right angles to the way."),
 ("U", "t4", "overlangse helling", "P66", "SYNONYM", "The slope in the direction of the way."),
 ("U", "t2", "hoogte van de boordsteen", "P49", "SYNONYM", "How high the kerb stands."),
 ("U", "c4r", "rustpunt", "TERM-092", "BROADER", "A place to rest at the end of a slope; the word alone may name any place to rest."),
 ("V", "a17b", "overloop", "TERM-092", "BROADER", "The level part at the end of a slope; the word also names the landing of a stair."),
 ("U", "c5b", "hoogteverschil", "TERM-090", "SYNONYM", "The height between two levels."),
 ("U", "c9e", "voegen", "P39", "-", "The joints themselves between tiles; the term is the width of openings."),
 ("U", "c9h", "roosters", "TERM-138", "SYNONYM", "Gratings on which people walk."),
 ("V", "b6", "Gidslijnen", "TERM-217", "SYNONYM", "The handbook defines them as natural continuous elements such as fronts of buildings and kerbs."),
 ("V", "b7", "Geleidelijnen", "TERM-010", "NARROWER", "Lines of ribbed tiles that guide; the term takes in tiles that warn too."),
 ("U", "d3", "waarschuwingsmarkering", "TERM-010", "NARROWER", "The studded tiles that warn; the term takes in lines that guide too."),
 ("U", "d3", "noppentegels", "TERM-010", "NARROWER", "Tiles with studs, laid to warn."),
 ("V", "b7", "reliëftegels", "TERM-010", "NARROWER", "Tiles with ribs, laid to guide."),
 ("V", "b11", "rubberen tegels", "TERM-010", "NARROWER", "Soft tiles that tell of a change of direction or a place to wait."),
 ("U", "d3c", "veiligheidsmarkering", "TERM-450", "NARROWER", "The white line along the edge of a platform, seen by its contrast."),
 ("V", "b2", "drukknop", "TERM-167", "NARROWER", "The push button of a traffic light, one kind of control."),
 ("V", "a18", "verkeerslichten", "TERM-336", "BROADER", "Traffic lights in general; the term is the crossing with a light and a sound."),
 ("T", "d9b", "geluidssignaal", "TERM-336", "NARROWER", "The sound that says when to cross."),
 ("T", "d9d", "trillingen", "TERM-026", "BROADER", "The vibrations themselves; the term is a signal given by them."),
 ("T", "d7b", "paaltjes", "TERM-338", "BROADER", "Bollards anywhere; the term is the one that marks a crossing."),
 ("T", "e4d", "andreaskruis", "TERM-534", "NARROWER", "X-shaped railings that steer people on foot, one kind of barrier beside or across a way."),
 ("V", "b4c", "stok", "TERM-246", "-", "The white cane itself; the term is the object that a cane finds."),
 ("V", "a15", "wachthuisjes", "TERM-464", "NARROWER", "Shelters at stops for public transport."),
 ("V", "b3", "pictogrammen", "TERM-019", "SYNONYM", "Simple pictures as signs."),
 ("I", "i5", "extra trapleuning", "TERM-134", "NARROWER", "A second rail along a stair."),
 ("I", "i6", "traplift", "TERM-481", "NARROWER", "A lift that runs along a stair; the term takes in platform lifts."),
 ("I", "i2", "thermostatische zelfsluitende mengkraan", "TERM-023", "NARROWER", "A tap that keeps the water at the temperature set and shuts itself off."),
 ("I", "i4", "verzorgingskussens", "TERM-289", "NARROWER", "Cushions on which a person is cared for lying down; the term is the bench."),
 ("I", "i11", "routeverlichting", "TERM-214", "SYNONYM", "Lights that show the way."),
 ("I", "i15", "ruimte om te snoezelen", "TERM-012", "SYNONYM", "A room for gentle sights, sounds and touch."),
 ("I", "i17", "toegangscontrole", "TERM-360", "BROADER", "Control of who goes in or out, by whatever means."),
 ("I", "i7", "akoestische isolatie", "P45", "BROADER", "Keeping sound in or out of a room; the term is its measure.")]
for n, w in ((684, "The circle a wheelchair needs to turn; the Brussels handbook (REF-01255) uses the word so itself"), (1496, "The free height above a way; the Brussels handbook (REF-01255) uses the phrase itself")):
    r(f"t{n}", "correct-cell", "--table", "term_aliases", "--row", n, "--set", "alias_type=SYNONYM", "--reason", w)
for f, tag, ph, term, ty, why in L:
    _, q, loc = CTX[f][tag]; term = P.get(term, term)
    if ph not in q: print("NOT IN QUOTE", tag, ph); continue
    o = r(f"{f} {tag} {ph}.obs", "observe-term", "--ref-id", "REF-01256" if f == "I" else "REF-01255", "--surface-form", ph, "--language", "NL", "--locator", loc, "--context-quote", q)
    if o and r(f"{f} {tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{f} {tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
r.end()
