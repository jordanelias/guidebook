"""Two provisions and one quantity that no term held. Resumable: newterm_ids.json."""
from lib import *
CTX = json.load(open(W + "/ctx.json")); r = Run("newterm_ids"); G = "REF-01254"; out = {}
U = "https://assets.vlaanderen.be/image/upload/v1689243252/Cawab_ONTWERPGIDS_VOOR_TOEGANKELIJKE_GEBOUWEN_2017_tfsyjl.pdf"
for k, f, tag, ph, en, de, dom, why, dist in (
 ("dog", "H", "i8", "opvangboxen", "waiting place for an assistance dog", "Safe place or box where an assistance dog waits while its person is where the dog may not go.", "building", "Held is only the place where a dog relieves itself (TERM-517); none is the place where it waits.", ["TERM-517"]),
 ("chair", "J", "p3", "evacuatiestoel of –mat", "evacuation chair or mat", "A chair or mat with which helpers bring a person who cannot walk down a stair out of a building in danger.", "building", "Held is the lift used to leave a building (TERM-549); none is the chair or mat for a stair.", ["TERM-549"]),
 ("under", "I", "o6", "vrije ruimte", "free height under a bed or bath for a hoist", "Clear height under a bed or bath, into which the legs of a hoist slide.", "bathroom", "Held is the room for knees and feet under a table or washbasin (TERM-111); none is the room under a bed or bath for the legs of a hoist.", ["TERM-111"])):
    _, q, loc = CTX[f][tag]
    o = r(k + ".o", "observe-term", "--ref-id", G, "--surface-form", ph, "--language", "NL", "--locator", loc, "--context-quote", q)
    n = o and r(k + ".t", "add-term", "--from-observation", o["observation_id"], "--canonical-en", en, "--rationale", why, "--definition", de, "--domain", dom, "--attestation", "other_source", "--distinct-from", *dist)
    if not n: continue
    if k == "under":
        p = r(k + ".p", "add-parameter", "--term-id", n["term_id"], "--quantity-kind", "length", "--quantity-kind-quote", q, "--quantity-kind-source-url", U, "--quantity-kind-source-page", 112, "--quantity-kind-ref-id", G); out["P:under"] = p and p["parameter_id"]
    else: out["N:" + k] = n["term_id"]; r(k + ".d", "decline-parameter", "--term-id", n["term_id"], "--reason", "Whether there is one and how it is made, not one quantity.")
json.dump(out, open(W + "/term_ids.json", "w")); print(out); r.end()
