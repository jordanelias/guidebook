"""Phrases of the three Spanish sources; each alias type judged on its own line. Resumable: term2_ids.json."""
from lib import *
import sqlite3
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
P = dict(c.execute("select 'P'||parameter_id, term_id from base_parameters")); REF = dict(O="REF-01274", E="REF-01275", D="REF-01276")
L = [("O", "o13", "ancho mínimo de paso libre de obstáculos", "P4", "SYNONYM", "The clear width of a way."),
 ("O", "o15", "altura mínima de paso libre de obstáculos", "P11", "SYNONYM", "The free height above a way."),
 ("O", "o47", "gálibo vertical", "P11", "SYNONYM", "The free height above a way, here under a stair."),
 ("O", "o17", "pendiente longitudinal", "P66", "BROADER", "Slope in the direction of travel of anything; the term is that of a path."),
 ("O", "o18", "altura máxima de los bordillos", "P49", "NARROWER", "The height of a kerb; the term covers other raised edges too."),
 ("O", "o19", "escalones aislados", "TERM-090", "NARROWER", "One kind of level difference."),
 ("O", "o35", "franja señalizadora", "TERM-010", "NARROWER", "The strip that warns or marks a place; the term covers guide strips too."),
 ("O", "o57", "franja-guía de dirección", "TERM-010", "NARROWER", "The strip that is followed; the term covers warning strips too."),
 ("O", "o34", "isletas", "TERM-197", "SYNONYM", "The islands in the middle of a road where people wait."),
 ("O", "o38", "doble pasamanos continuo", "TERM-134", "NARROWER", "A handrail of two bars without a break."),
 ("O", "o41", "altura máxima de la tabica", "P71", "SYNONYM", "The height of one step."),
 ("O", "o44", "bocel", "P33", "SYNONYM", "The front edge of a tread that stands out over the riser."),
 ("O", "o45", "escaleras sin contrahuella", "TERM-135", "-", "Stairs with open risers, the opposite of the term."),
 ("O", "o49", "peldaños enrasados", "TERM-418", "-", "The level steps at the ends of an escalator, one feature of it."),
 ("O", "i4", "mecanismo de retorno de cierre automático", "TERM-132", "SYNONYM", "What closes a door by itself."),
 ("O", "i8", "torniquetes", "TERM-136", "SYNONYM", "Turnstiles."),
 ("O", "i8", "puertas giratorias", "TERM-129", "SYNONYM", "Revolving doors."),
 ("O", "i11", "plano del edificio por plantas, en relieve", "TERM-222", "NARROWER", "A raised plan; the term covers models too."),
 ("O", "i14", "mostrador de atención", "TERM-226", "SYNONYM", "The counter at which a visitor is received."),
 ("O", "i15", "esquinas ochavadas", "TERM-249", "SYNONYM", "Corners cut off aslant."),
 ("O", "i38", "perros-guía", "TERM-590", "-", "The dogs themselves, not the place kept for them."),
 ("O", "i56", "monomando", "TERM-191", "SYNONYM", "A tap worked by one lever."),
 ("O", "s12", "señal táctil", "TERM-499", "SYNONYM", "A sign to be read by touch."),
 ("O", "s18", "señalización sonora", "TERM-272", "BROADER", "Any audible signal; the term is one that tells where one is."),
 ("E", "e1", "Itinerario accesible", "TERM-048", "SYNONYM", "The route through a building that disabled people can use."),
 ("E", "e2", "Espacios para el giro", "P5", "SYNONYM", "The free floor on which a wheelchair turns."),
 ("E", "e8", "Mostradores", "TERM-226", "BROADER", "Counters of any kind."),
 ("E", "e23", "Altura libre inferior", "P28", "SYNONYM", "The free height under a basin for knees and feet."),
 ("E", "e28", "barras auxiliares", "TERM-008", "SYNONYM", "The bars beside a toilet."),
 ("E", "e36", "Asiento de ducha abatible", "TERM-254", "SYNONYM", "A shower seat that folds away."),
 ("E", "e40", "sistema de solicitud de ayuda", "TERM-417", "SYNONYM", "What calls for help in a toilet room."),
 ("D", "d1", "desniveles", "TERM-090", "SYNONYM", "Differences of level."),
 ("D", "d7", "mesetas intermedias", "TERM-092", "SYNONYM", "Level places between two runs of a ramp."),
 ("D", "d7", "mesetas de cambio de dirección", "TERM-092", "NARROWER", "Those where the ramp turns."),
 ("D", "d12", "espacios de giro", "P5", "SYNONYM", "The free floor on which a wheelchair turns."),
 ("D", "d16", "estrechamientos puntuales", "P4", "NARROWER", "Narrow places at single points of a way."),
 ("D", "d18", "zonas de refugio", "TERM-554", "SYNONYM", "Safe places to wait in case of fire."),
 ("D", "d20", "plataforma elevadora inclinada", "TERM-481", "NARROWER", "The platform that runs along a stair."),
 ("D", "d22", "orugas motorizadas", "TERM-140", "NARROWER", "A stair-climbing aid, one of the ways round a stair."),
 ("D", "d23", "sillas de evacuación manuales", "TERM-591", "NARROWER", "Chairs; the term covers mats too."),
 ("D", "d24", "tapices móviles", "TERM-418", "NARROWER", "Moving walkways; the term covers escalators too."),
 ("D", "d42", "espacio de transferencia al inodoro", "P48", "NARROWER", "Free floor from which one moves over to the toilet."),
 ("D", "d44", "barra vertical de sujeción y apoyo", "TERM-008", "NARROWER", "An upright grab bar.")]
for f, tag, ph, term, ty, why in L:
    if tag not in CTX[f]: print("NO TAG", f, tag); continue
    _, q, loc = CTX[f][tag]; term = P.get(term, term)
    if ph not in q: print("NOT IN QUOTE", f, tag, ph); continue
    o = r(f"{f} {tag} {ph}.obs", "observe-term", "--ref-id", REF[f], "--surface-form", ph, "--language", "ES", "--locator", loc, "--context-quote", q)
    if o and r(f"{f} {tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{f} {tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
r.end()
