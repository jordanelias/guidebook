"""Phrases of the sources; each alias type judged on its own line. Resumable: term2_ids.json."""
from lib import *
import sqlite3
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
P = dict(c.execute("select 'P'||parameter_id, term_id from base_parameters")); REF = dict(A="REF-00986", B="REF-01272", C="REF-01273")
L = [("A", "a1", "incline", "P3", "BROADER", "A slope of any kind; the term is how steep a ramp is."),
 ("A", "a5", "short but steep ramps", "TERM-089", "NARROWER", "One kind of ramp."),
 ("B", "b2", "accesibilidad cognitiva", "TERM-086", "SYNONYM", "That information and surroundings can be used by people who understand with difficulty."),
 ("B", "b4", "Señalización accesible", "TERM-028", "NARROWER", "The signs, one part of what helps people find their way."),
 ("B", "b5", "pictogramas para la señalización", "TERM-019", "SYNONYM", "Pictograms on signs, set apart from those a person uses to speak."),
 ("B", "b11", "estímulos sensoriales", "TERM-073", "BROADER", "Stimuli of any kind; the term is the conditions of a place."),
 ("B", "b18", "lectura fácil", "TERM-086", "NARROWER", "Texts written by the rules of easy reading, one part of the term."),
 ("B", "b18", "lenguaje claro", "TERM-086", "NARROWER", "Clear language, one part of the term."),
 ("B", "b18", "lenguaje sencillo", "TERM-086", "NARROWER", "Simple language, the least the regulation asks for."),
 ("B", "b20", "Código Técnico de la Edificación", "TERM-075", "NARROWER", "The Spanish building code, one of such standards."),
 ("B", "b26", "recursos táctiles", "TERM-499", "BROADER", "Anything to be felt, not signs alone."),
 ("B", "b36", "comunicación aumentativa y alternativa", "TERM-051", "SYNONYM", "Means that add to speech or take its place, as article 3 defines it."),
 ("B", "b49", "itinerario peatonal accesible", "TERM-237", "-", "A whole route that meets a list of conditions; the term is only that nothing stands on a footway."),
 ("C", "c2", "rampa", "TERM-089", "SYNONYM", "A sloped way in place of steps."),
 ("C", "c4", "personas con dificultades de comprensión", "TERM-521", "-", "The people themselves, not the trial."),
 ("C", "c7", "sobrecarga de estímulos", "TERM-020", "SYNONYM", "More stimuli than a person can bear."),
 ("C", "c14", "evaluadoras y evaluadores de entornos", "TERM-521", "-", "Those who judge a place, not the trial itself."),
 ("C", "c17", "Evacuación en caso de emergencia", "TERM-598", "BROADER", "Leaving a building in danger; the term is the way out without barriers."),
 ("C", "c18", "Acceso al entorno", "TERM-552", "BROADER", "Coming into any surroundings, not a building alone."),
 ("C", "c31", "puerta principal", "TERM-462", "SYNONYM", "The door that most people use."),
 ("C", "c33", "puerta de entrada al edificio", "TERM-552", "NARROWER", "The door, one part of the entrance area."),
 ("C", "c38", "una pantalla donde se suceden varios mensajes", "TERM-484", "-", "The screen itself, not how long a message stays on it."),
 ("C", "c36", "icono", "TERM-019", "BROADER", "Any icon; the term is one on a sign.")]
r("c2288", "correct-cell", "--table", "term_aliases", "--row", 2288, "--set", "alias_type=NARROWER", "--reason", "Easy reading is one part of the term, as REF-01272 uses it")
r("c1122", "correct-cell", "--table", "term_aliases", "--row", 1122, "--set", "alias_type=SYNONYM", "--reason", "The Spanish name of the thing itself, as REF-01272 defines it")
for f, tag, ph, term, ty, why in L:
    if tag not in CTX[f]: print("NO TAG", f, tag); continue
    _, q, loc = CTX[f][tag]; term = P.get(term, term)
    if ph not in q: print("NOT IN QUOTE", f, tag, ph); continue
    o = r(f"{f} {tag} {ph}.obs", "observe-term", "--ref-id", REF[f], "--surface-form", ph, "--language", "EN" if f == "A" else "ES", "--locator", loc, "--context-quote", q)
    if o and r(f"{f} {tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{f} {tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
r.end()
