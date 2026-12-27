"""Three new provisions met in the two sources. Resumable: newterm_ids.json."""
from lib import *
r = Run("newterm_ids"); out = {}
H, B = "REF-01270", "REF-01271"
for k, ref, ph, q, loc, en, d, why, dec, dis in (
 ("shunt", H, "cykelshunts", "Imidlertid kan cykelshunts give tilgængelighedsproblemer", "5.7.10, p. 56", "bypass for cyclists at a junction with signals", "A lane by which cyclists who turn right pass outside the signals of a junction, by how people on foot cross it.", "TERM-340 is a crossing carried on over a cycle path beside the road; TERM-336 is the signal itself; TERM-332 is a way kept apart from vehicles.", "Whether there is one and how it is crossed; the sources give no quantity of its own.", ["TERM-340", "TERM-336", "TERM-332"]),
 ("buscross", B, "cykelstier ved busstoppesteder", "krydsning af trafikerede cykelstier ved busstoppesteder er særdeles udfordrende", "5.2, p. 63", "crossing of a cycle track at a bus stop", "The place where people who get on or off a bus cross a cycle track that runs between footway and bus, with or without an island to wait on.", "TERM-340 is a street crossing carried on across a cycle path; TERM-533 is a place to cross a road without a marked crossing; TERM-197 is an island in the middle of a road.", "How safe it is, not a quantity that a source sets.", ["TERM-340", "TERM-533", "TERM-197"]),
 ("water", H, "vandkunst", "Et kunstværk eller vandkunst kan fungere som retningsgivende element", "5.15.7, p. 83", "water feature in a public place", "A fountain, basin or other water in a square or street, by whether a person who does not see it is kept from falling in, and may find the way by its sound.", "TERM-272 is any sound that tells where one is; TERM-237 is a way kept free of things.", "Its edge and the ground round it; the one depth given stands in a gap.", ["TERM-272", "TERM-237"])):
    quote = q if k != "buscross" else None
    o = r("o" + k, "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", "DA", "--locator", loc, "--context-quote", q)
    n = o and r("t" + k, "add-term", "--from-observation", o["observation_id"], "--canonical-en", en, "--rationale", why, "--definition", d, "--domain", "building", "--attestation", "other_source", *[y for x in dis for y in ("--distinct-from", x)])
    if n: r("d" + k, "decline-parameter", "--term-id", n["term_id"], "--reason", dec); out["T:" + k] = n["term_id"]
json.dump(out, open(W + "/term_ids.json", "w")); print(out); r.end()
