"""The phrases of the three sources; each alias type judged on its own line. Resumable: term2_ids.json."""
from lib import *
import sqlite3
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
P = dict(c.execute("select 'P'||parameter_id, term_id from base_parameters")); REF = dict(D="REF-01041", N="REF-01261", P="REF-01260")
L = [("P", "a1", "entrata principale", "TERM-462", "SYNONYM", "The entrance that all are to use."),
 ("P", "b2", "Gli allarmi antincendio", "TERM-013", "BROADER", "Fire alarms of any kind; the term is the one that is seen."),
 ("P", "b3", "sistemi di chiamata d’emergenza", "TERM-515", "SYNONYM", "The means by which a person calls for help."),
 ("P", "d2", "impianti acustici induttivi", "TERM-006", "SYNONYM", "Sound carried by induction to hearing aids."),
 ("P", "e1", "sistemi di guida tattili", "TERM-010", "BROADER", "Guidance by touch, on the floor or elsewhere; the term is the floor surface."),
 ("P", "e1", "allarmi vibranti", "TERM-026", "SYNONYM", "Alarms that are felt as vibration."),
 ("P", "f1", "accessi senza soglie", "TERM-022", "SYNONYM", "Entrances with no edge to cross."),
 ("P", "f1", "porte automatiche", "TERM-130", "SYNONYM", "Doors moved by a drive."),
 ("P", "f1", "gabinetti privi di barriere", "TERM-009", "NARROWER", "Toilets; the term takes in bathrooms."),
 ("P", "f4", "zone di sosta", "TERM-052", "BROADER", "Places to rest, with or without a seat."),
 ("P", "g2", "aree tranquille e povere di stimoli", "TERM-074", "NARROWER", "Quiet places with few stimuli; the term takes in the way out of them too."),
 ("P", "h1", "sistemi tattili di guida al suolo", "TERM-010", "SYNONYM", "Floor surfaces that guide and are felt."),
 ("P", "h1", "informazioni in Braille", "TERM-221", "BROADER", "Anything given in braille; the term is braille on signs and buttons."),
 ("P", "h2", "informazioni acustiche negli ascensori", "TERM-219", "BROADER", "Any spoken or sounded information in a lift; the term is the voice that names the floor."),
 ("P", "k2", "porte girevoli", "TERM-129", "SYNONYM", "Doors that turn about a central axis."),
 ("N", "c2", "Pendenza massima", "P3", "-", "A greatest value, not a name of the slope."),
 ("N", "c3", "Pendenza trasversale", "P34", "SYNONYM", "The slope at right angles to the way."),
 ("N", "c4", "Dislivello", "TERM-090", "SYNONYM", "The height between two levels."),
 ("N", "c4", "pianerottolo intermedio", "TERM-092", "SYNONYM", "The level part between two lengths of ramp."),
 ("N", "d1", "pianerottolo", "TERM-092", "BROADER", "Any landing, at the ends of a ramp or on a stair too."),
 ("N", "d1", "rampa", "TERM-089", "SYNONYM", "The sloping surface that bridges a difference of level."),
 ("N", "e3", "larghezza in luce", "P4", "BROADER", "The clear width of anything, a door too."),
 ("N", "e4", "Soglie", "P24", "BROADER", "The thresholds themselves; the term is their height."),
 ("N", "a3", "antisdrucciolevole", "TERM-263", "SYNONYM", "Said of a surface that does not become slippery."),
 ("N", "a5", "superficie libera", "P48", "SYNONYM", "Floor kept clear for moving."),
 ("N", "k1", "spazio libero", "P48", "SYNONYM", "Floor kept clear for moving."),
 ("N", "i1", "locale sanitario", "TERM-009", "BROADER", "Any toilet room; on the slide the one for disabled people."),
 ("D", "b1", "niveaufri adgang", "TERM-022", "SYNONYM", "Entry without a step."),
 ("D", "b3", "Dørtrin", "P24", "BROADER", "The door sills themselves; the term is their height."),
 ("D", "b6", "fri passagebredde", "P9", "BROADER", "The clear width of any passage; here of a door."),
 ("D", "e1", "Trappens fri bredde", "P72", "SYNONYM", "The clear width of the stair."),
 ("D", "e1", "fri højde", "P11", "SYNONYM", "The free height above the stair."),
 ("D", "e2", "Trappens stigning", "P71", "SYNONYM", "The rule says in brackets that it is the vertical height of the step."),
 ("D", "a7", "belægningsskift i farve og følbarhed", "TERM-450", "NARROWER", "A change of surface that is seen and felt, here above a stair."),
 ("D", "g4", "ledelinjer", "TERM-010", "BROADER", "Any lines that guide."),
 ("D", "g4", "piktogrammer", "TERM-019", "SYNONYM", "Simple pictures as signs.")]
for n, w in ((573, "Entry without a step; the Danish building regulations (REF-01041) use the phrase themselves"), (1502, "The free height above a way or stair; the Danish building regulations (REF-01041) use the phrase themselves")):
    r(f"t{n}", "correct-cell", "--table", "term_aliases", "--row", n, "--set", "alias_type=SYNONYM", "--reason", w)
for o, ph in ((107, "reposer"), (108, "vandret repos")):
    if r(f"o{o}.adj", "adjudicate-term", "--observation-id", o, "--outcome", "NAMES-EXISTING", "--term-id", "TERM-092", "--rationale", "The level place that breaks a long or high ramp."): r(f"o{o}.al", "add-alias", "--term-id", "TERM-092", "--observation-id", o, "--alias-type", "BROADER" if o == 107 else "SYNONYM", "--attestation", "other_source")
for f, tag, ph, term, ty, why in L:
    _, q, loc = CTX[f][tag]; term = P.get(term, term)
    if ph not in q: print("NOT IN QUOTE", tag, ph); continue
    o = r(f"{f} {tag} {ph}.obs", "observe-term", "--ref-id", REF[f], "--surface-form", ph, "--language", "DA" if f == "D" else "IT", "--locator", loc, "--context-quote", q)
    if o and r(f"{f} {tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{f} {tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
r.end()
