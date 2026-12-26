"""The phrases of the guide; each alias type judged on its own line. Resumable: term2_ids.json."""
from lib import *
import sqlite3
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
P = dict(c.execute("select 'P'||parameter_id, term_id from base_parameters")); REF = dict(A="REF-01266", B="REF-01266", C="REF-01267")
L = [("A", "t7", "opmærksomhedsfelt", "TERM-010", "NARROWER", "The field that warns; the term is any paving to be felt."),
 ("A", "w8", "anlagte ledelinje", "TERM-010", "NARROWER", "The line made to guide; the term is any paving to be felt."),
 ("A", "w3", "naturlig ledelinje", "TERM-217", "SYNONYM", "A wall, edge or course of stones that is there anyway and is followed."),
 ("A", "u2", "kantstenslysning", "P49", "SYNONYM", "How far a kerb stands up."),
 ("A", "t12", "håndlister", "TERM-134", "SYNONYM", "The rails held by the hand."),
 ("A", "t16", "stokkeværn", "P78", "BROADER", "The low bar a cane meets; the term is its height."),
 ("A", "t9", "Trinforkanter", "TERM-381", "BROADER", "The front edges of steps themselves; the term is their contrast."),
 ("A", "t9", "lysrefleksionsværdi (LRV)", "P8", "BROADER", "The value of one surface; the term is the difference of two."),
 ("A", "t5", "gitterriste", "TERM-138", "SYNONYM", "Open metal gratings on which one walks."),
 ("A", "g5", "Frihøjden", "P11", "SYNONYM", "The free height over a way."),
 ("A", "t17", "fri højde", "P11", "SYNONYM", "The free height, here under a stair."),
 ("A", "p5", "Stibomme", "TERM-534", "SYNONYM", "Bars across a path."),
 ("A", "v8", "Lydgiver", "TERM-336", "-", "The loudspeaker, a part of the signal and not the crossing."),
 ("A", "v1", "rundkørsel", "TERM-602", "SYNONYM", "A junction where traffic goes round an island."),
 ("A", "v4", "Fodgængerovergange", "TERM-436", "BROADER", "Any crossing for people on foot, at whatever angle."),
 ("A", "p11", "stilladser", "TERM-420", "-", "The scaffolding itself, not the way round it."),
 ("A", "g1", "Brosten", "TERM-194", "-", "The opposite of an even surface."),
 ("A", "l4", "Luminansspring", "TERM-170", "SYNONYM", "The step from bright to dark."),
 ("A", "k3", "kombinerede cykel- og gangstier", "TERM-332", "-", "The opposite: cyclists and people on foot on one path."),
 ("A", "s4", "stødtrin", "TERM-135", "BROADER", "The riser itself; the term is that it is filled in."),
 ("A", "t15", "Undersiden af fritstående og ikke afskærmede trapper", "TERM-547", "NARROWER", "The underside of stairs that stand free."),
 ("B", "e2", "skraberist", "TERM-138", "NARROWER", "A grating at an entrance for shoes."),
 ("B", "e10", "Glas", "TERM-253", "-", "The glass, not the mark on it."),
 ("B", "e17", "Porttelefoner", "TERM-360", "NARROWER", "The telephone at a door, one kind of entry system."),
 ("B", "d5", "åbningskraft", "P6", "NARROWER", "The force to open a door; the term is that for any fitting."),
 ("B", "d6", "automatiske skydedøre", "TERM-130", "NARROWER", "Sliding doors that a drive opens."),
 ("B", "d10", "karrusellen", "TERM-129", "SYNONYM", "The revolving door."),
 ("B", "d13", "vægtstangshåndtag", "TERM-004", "SYNONYM", "A handle that works as a lever."),
 ("B", "f7", "syntetisk tale", "TERM-219", "BROADER", "Any speech made by a machine."),
 ("B", "f9", "Easy-touch knapper", "TERM-479", "NARROWER", "Buttons that answer to the lightest touch."),
 ("B", "o7", "baggrundsstøj", "P14", "SYNONYM", "The noise in the background."),
 ("B", "o29", "Efterklangstiden", "P7", "SYNONYM", "The time in which sound dies away."),
 ("B", "o14", "stærkt mønstret gulvbelægning", "TERM-153", "NARROWER", "A strong pattern, on a floor."),
 ("B", "r3", "hjulværn", "P36", "BROADER", "The edge that holds the wheel; the term is its height."),
 ("B", "m1", "rulletrapper", "TERM-418", "NARROWER", "Escalators; the term takes in moving walkways."),
 ("B", "t1", "vindel- og spindeltrapper", "TERM-198", "NARROWER", "Stairs that wind."),
 ("B", "h23", "lufteplads til hunde", "TERM-517", "SYNONYM", "The place where dogs relieve themselves."),
 ("B", "h7", "Stikdåser", "P25", "-", "Sockets; no name of a height."),
 ("B", "l3", "lux", "TERM-213", "-", "The unit, not a name of the thing."),
 ("B", "z1", "følbar piktogram", "TERM-499", "NARROWER", "A sign to be felt, as a picture."),
 ("C", "p1", "maneuvering area", "P48", "SYNONYM", "The free floor in which a device turns."),
 ("C", "p4", "door width", "P151", "BROADER", "May be the leaf or the opening; the paper does not say.")]
for f, tag, ph, term, ty, why in L:
    _, q, loc = CTX[f][tag]; term = P.get(term, term)
    if ph not in q: print("NOT IN QUOTE", f, tag, ph); continue
    o = r(f"{f} {tag} {ph}.obs", "observe-term", "--ref-id", REF[f], "--surface-form", ph, "--language", "EN" if f == "C" else "DA", "--locator", loc, "--context-quote", q)
    if o and r(f"{f} {tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{f} {tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
r.end()
