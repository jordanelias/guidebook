"""The phrases of the two sources; each alias type judged on its own line. Resumable: term2_ids.json."""
from lib import *
import sqlite3
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
P = dict(c.execute("select 'P'||parameter_id, term_id from base_parameters")); REF = dict(A="REF-01264", B="REF-01265")
L = [("A", "b10", "guida naturale", "TERM-217", "SYNONYM", "The wall, railing or edge that a blind person follows."),
 ("A", "a24", "percorsi L.V.E", "TERM-010", "NARROWER", "One system of tactile paving; the term is any."),
 ("A", "a21", "strisce bianche di attraversamento", "TERM-533", "-", "The painted stripes of a crossing; no term held names them."),
 ("A", "b18", "codice di pericolo valicabile", "TERM-010", "NARROWER", "The warning tile of that system."),
 ("A", "b20", "semaforo acustico a chiamata", "TERM-336", "NARROWER", "A sound signal that has to be asked for."),
 ("A", "b4", "scivoli", "TERM-579", "BROADER", "Any ramp that lets wheels down, not only at a kerb."),
 ("A", "b1", "pendenza trasversale", "P34", "SYNONYM", "The slope at right angles to the way."),
 ("A", "b6", "isola spartitraffico", "TERM-197", "BROADER", "Any island that parts the traffic, with or without room to stop on foot."),
 ("A", "b26", "Panchine", "TERM-052", "BROADER", "Any bench; the term is seats along a route to rest on."),
 ("A", "b32", "Toret", "TERM-555", "-", "The name of one kind of fountain in Turin."),
 ("A", "a3", "tende parasole", "P11", "-", "An awning, which hangs over the way; no name of a height."),
 ("A", "a32", "manutenzione delle piastrelle L.V.E.", "TERM-540", "NARROWER", "The upkeep of one system of tactile paving."),
 ("A", "e10", "MAPPA TATTILE VISIVA", "TERM-222", "SYNONYM", "A plan to be read by touch and by sight."),
 ("A", "d5", "annuncio vocale", "TERM-219", "BROADER", "Any spoken announcement, not only of a floor in a lift."),
 ("A", "e6", "segnale di allarme", "TERM-417", "BROADER", "Any alarm; the term is the call for help in a toilet."),
 ("A", "f12", "spazio doccia", "P103", "SYNONYM", "The floor given to the shower, by its size."),
 ("A", "f15", "wc ergonomico", "TERM-432", "-", "A higher toilet open at the front sold for disabled people; the text says it does not suit them."),
 ("A", "f26", "porta-rotoli", "TERM-424", "SYNONYM", "What holds the toilet paper."),
 ("A", "f8", "sostegni verticali e orizzontali", "TERM-008", "SYNONYM", "The rails to hold on to in a toilet."),
 ("A", "f28", "pomello", "TERM-004", "-", "A knob, the opposite of the lever."),
 ("A", "d2", "touch screen", "TERM-471", "-", "The opposite of a control that can be felt."),
 ("B", "s23", "Alzate chiuse", "TERM-135", "SYNONYM", "Risers that are filled in."),
 ("B", "s23", "sporgenza", "P33", "BROADER", "Any projection; here the one of the tread."),
 ("B", "s26", "Pedata", "P70", "SYNONYM", "The depth of a step, given as p."),
 ("B", "s57", "corrimano", "TERM-134", "SYNONYM", "The rail held by the hand."),
 ("B", "s64", "pianerottoli", "TERM-562", "SYNONYM", "The level places of a stair."),
 ("B", "s44", "ringhiere con aste verticali", "TERM-411", "NARROWER", "One kind of guard, with upright bars."),
 ("B", "s12", "Altezza luce", "P11", "SYNONYM", "The free height over the stair."),
 ("B", "s6", "dislivelli", "TERM-090", "SYNONYM", "Differences of level."),
 ("B", "s63", "alzate", "P71", "BROADER", "The risers themselves, here with their height."),
 ("B", "s65", "inclinazione", "P3", "BROADER", "Any slope; here that of a ramp."),
 ("B", "s39", "scale a sbalzo", "TERM-547", "-", "A kind of stair, open below; no name of its lower side."),
 ("B", "s50", "corrimano", "P32", "-", "")]
for f, tag, ph, term, ty, why in L:
    if not why or tag not in CTX[f]: continue
    _, q, loc = CTX[f][tag]; term = P.get(term, term)
    if ph not in q: print("NOT IN QUOTE", f, tag, ph); continue
    o = r(f"{f} {tag} {ph}.obs", "observe-term", "--ref-id", REF[f], "--surface-form", ph, "--language", "IT", "--locator", loc, "--context-quote", q)
    if o and r(f"{f} {tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{f} {tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
r.end()
