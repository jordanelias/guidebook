"""Two provisions that no term held. Resumable: newterm_ids.json."""
from lib import *
CTX = json.load(open(W + "/ctx.json")); r = Run("newterm_ids"); out = {}
for k, tag, ph, en, de, dom, why, dist in (
 ("pad", "i10", "bepolstering", "padding on walls, floors and furniture", "Soft covering of walls, floors, doors, furniture or heaters, so that a person who knocks or throws themselves against them is not hurt.", "building", "Held are durable materials that are easy to clean (TERM-236) and rounded corners (TERM-568); none is a soft covering against injury.", ["TERM-236"]),
 ("fence", "i16", "omheining", "fence round a garden or play area", "A fence round an outdoor place of a home, so that a person who runs off can stay outside there safely.", "building", "Held are a guard along a drop (TERM-411) and a barrier across a path (TERM-534); none is a fence that closes off a garden.", ["TERM-411", "TERM-534"])):
    _, q, loc = CTX["I"][tag]
    o = r(k + ".o", "observe-term", "--ref-id", "REF-01256", "--surface-form", ph, "--language", "NL", "--locator", loc, "--context-quote", q)
    n = o and r(k + ".t", "add-term", "--from-observation", o["observation_id"], "--canonical-en", en, "--rationale", why, "--definition", de, "--domain", dom, "--attestation", "other_source", *[y for x in dist for y in ("--distinct-from", x)])
    if not n: continue
    out["N:" + k] = n["term_id"]; r(k + ".d", "decline-parameter", "--term-id", n["term_id"], "--reason", "Whether there is one and how it is made, not one quantity.")
json.dump(out, open(W + "/term_ids.json", "w")); print(out); r.end()
