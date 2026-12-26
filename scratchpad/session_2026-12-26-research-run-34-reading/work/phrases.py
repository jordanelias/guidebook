"""The phrases of the guide; each alias type judged on its own line. Resumable: term2_ids.json."""
from lib import *
import sqlite3
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
P = dict(c.execute("select 'P'||parameter_id, term_id from base_parameters")); REF = dict(A="REF-01269", B="REF-01269", C="REF-01269", D="REF-01268")
L = [("A", "d1", "fri passagebredde", "P9", "BROADER", "The free width of any passage, here at a door."),
 ("A", "d5", "frie passagebredde i døråbning", "P9", "SYNONYM", "The clear width of a doorway."),
 ("A", "d7", "gangbredde", "P4", "SYNONYM", "The width of a corridor."),
 ("A", "d8", "friareal", "P48", "SYNONYM", "The free floor in which one moves."),
 ("A", "d4", "skydedør", "TERM-250", "SYNONYM", "A sliding door."),
 ("A", "d6", "asymmetrisk dobbeltdør", "TERM-387", "NARROWER", "A double door with leaves of unlike width."),
 ("A", "g1", "gennemgående uden dørtrin", "TERM-022", "SYNONYM", "Floors that run through a door with no sill."),
 ("A", "g3", "Fuger mellem fliser", "TERM-137", "-", "The joints, a part of the floor."),
 ("A", "w2", "loftlift", "TERM-474", "NARROWER", "A hoist that runs on rails at the ceiling."),
 ("A", "l1", "skjult cisterne", "TERM-405", "-", "A cistern hidden in the wall, not the pipes behind a toilet."),
 ("A", "l2", "sædet på toilettet", "TERM-432", "SYNONYM", "The seat of the toilet."),
 ("A", "l4", "gulvstående toilet", "TERM-292", "SYNONYM", "A toilet that stands on the floor."),
 ("A", "l5", "væghængt toilet", "TERM-307", "SYNONYM", "A toilet that hangs from the wall."),
 ("B", "v1", "fri passagebredde", "P4", "BROADER", "The free width of any passage, here a corridor or room."),
 ("B", "v2", "vending med kørestol", "P5", "NARROWER", "Turning a wheelchair, here with helpers."),
 ("B", "x2", "manøvreareal", "P48", "SYNONYM", "The floor on which one moves about at a bed or chair."),
 ("B", "x3", "forflytning", "P104", "-", "The act of moving over, not the height at which it is done.") if False else ("B", "x1", "manøvre- og passageareal", "P48", "SYNONYM", "The floor to move and pass on at a bed."),
 ("C", "y1", "friplads", "P48", "SYNONYM", "The free floor beside or before a fitting."),
 ("C", "y3", "Bruseområdet", "P103", "BROADER", "The shower area itself; the term is its size."),
 ("C", "y4", "kant ved brusenichen", "TERM-189", "-", "The edge that a level shower does not have."),
 ("C", "r1", "Mindstekrav til areal", "P91", "-", "A least floor area, said of bedrooms and bathrooms alike."),
 ("D", "h1", "handicapparkeringspladser", "TERM-027", "SYNONYM", "Parking bays for disabled people."),
 ("D", "h2", "nedsænket kantsten", "P90", "BROADER", "The lowered kerb itself; the term is its width."),
 ("D", "h8", "Adgangsveje", "P4", "BROADER", "The ways to a building themselves; the term is a width."),
 ("D", "h10", "opmærksomhedsfelter", "TERM-010", "NARROWER", "The fields that warn; the term is any paving to be felt."),
 ("D", "h11", "belægning med ujævn overflade", "TERM-194", "-", "The opposite of an even surface."),
 ("D", "h16", "skraberist", "TERM-138", "NARROWER", "A grating at an entrance for shoes."),
 ("D", "h16", "hulstørrelsen", "P39", "SYNONYM", "The clear size of the holes of a grating."),
 ("D", "h17", "vandret flade", "TERM-204", "SYNONYM", "The level floor before a panel or door."),
 ("D", "h20", "wayfinding", "TERM-028", "SYNONYM", "Finding the way."),
 ("D", "h23", "skranke i to højder", "TERM-226", "NARROWER", "A counter in two heights."),
 ("D", "h24", "Brugerinvolveringen", "TERM-322", "SYNONYM", "The people who will use a building take part in its planning.")]
for f, tag, ph, term, ty, why in L:
    _, q, loc = CTX[f][tag]; term = P.get(term, term)
    if ph not in q: print("NOT IN QUOTE", f, tag, ph); continue
    o = r(f"{f} {tag} {ph}.obs", "observe-term", "--ref-id", REF[f], "--surface-form", ph, "--language", "DA", "--locator", loc, "--context-quote", q)
    if o and r(f"{f} {tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{f} {tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
r.end()
