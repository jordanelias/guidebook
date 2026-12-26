"""Two more provisions, for rows the readers found filed under a name that does not fit. Resumable: newterm_ids.json."""
from lib import *
r = Run("newterm_ids"); out = json.load(open(W + "/term_ids.json"))
for k, ph, q, loc, en, d, why, dec, dis in (
 ("mirror", "Spejle", "Spejle opsættes, så man kan komme helt tæt på.", "Toilets, recommendation; page toiletter-i-andre-bygninger-end-beboelsesbygninger", "mirror at a washbasin", "A mirror at a washbasin or in a bathroom, by whether a person can come close to it and see their face in it without being dazzled.", "TERM-361 is a mirror inside a lift car, TERM-454 one that covers the wall or leans forward.", "Whether one can come close and is not dazzled, not a quantity; heights of mirrors have their own.", ["TERM-361", "TERM-454"]),
 ("store", "hylder, der kan trækkes ud", "Underskabe bør forsynes med hylder, der kan trækkes ud, så det er nemmere at finde det bagerste i skabet.", "Layout of the kitchen, recommendation; page koekken", "cupboard whose contents are easy to find", "A cupboard or wardrobe fitted, by pull-out shelves, light or order, so that a person who sees little finds what is in it.", "TERM-349 is storage reached from a wheelchair; TERM-587 is how cupboard doors swing.", "Not a quantity.", ["TERM-349", "TERM-587"])):
    o = r("o" + k, "observe-term", "--ref-id", "REF-01266", "--surface-form", ph, "--language", "DA", "--locator", loc, "--context-quote", q)
    n = o and r("t" + k, "add-term", "--from-observation", o["observation_id"], "--canonical-en", en, "--rationale", why, "--definition", d, "--domain", "building", "--attestation", "other_source", *[y for x in dis for y in ("--distinct-from", x)])
    if n: r("d" + k, "decline-parameter", "--term-id", n["term_id"], "--reason", dec); out["T:" + k] = n["term_id"]
json.dump(out, open(W + "/term_ids.json", "w")); print(out); r.end()
