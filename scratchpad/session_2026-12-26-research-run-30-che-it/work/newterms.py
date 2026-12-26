"""One provision and one quantity that no term held. Resumable: newterm_ids.json."""
from lib import *
CTX = json.load(open(W + "/ctx.json")); r = Run("newterm_ids"); out = {}
UN = "https://www.inclusione-andicap-ticino.ch/wp-content/uploads/2020/01/norma-sia-500-in-sintesi.pdf"
for k, f, ref, tag, ph, en, de, why in (
 ("escape", "P", "REF-01260", "f3", "vie di fuga senza barriere", "escape route without barriers", "A way out of a building in danger that a disabled person can use, without steps or other barriers.", "Held are an evacuation lift (TERM-549), a refuge to wait in (TERM-554) and a chair to be carried in (TERM-591); none is the way out itself."),
 ("radius", "N", "REF-01261", "b1", "raggio di curvatura", "radius of a curve in a way", "Radius of the bend of a way or ramp where it changes direction.", "Held are the space for a full turn on the spot (TERM-003) and the width of a way (TERM-002); neither is how wide the bend is drawn.")):
    _, q, loc = CTX[f][tag]
    o = r(k + ".o", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", "IT", "--locator", loc, "--context-quote", q)
    n = o and r(k + ".t", "add-term", "--from-observation", o["observation_id"], "--canonical-en", en, "--rationale", why, "--definition", de, "--domain", "building", "--attestation", "other_source")
    if not n: continue
    if k == "escape": out["T:escape"] = n["term_id"]; r(k + ".d", "decline-parameter", "--term-id", n["term_id"], "--reason", "Whether there is one and how it is made, not one quantity.")
    else:
        p = r(k + ".p", "add-parameter", "--term-id", n["term_id"], "--quantity-kind", "length", "--quantity-kind-quote", "il raggio di curvatura deve essere di 1.90 m", "--quantity-kind-source-url", UN, "--quantity-kind-source-page", "15", "--quantity-kind-ref-id", ref)
        if p: out["P:radius"] = p["parameter_id"]
json.dump(out, open(W + "/term_ids.json", "w")); print(out); r.end()
