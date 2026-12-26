"""Two provisions the second reader found no right place for. Resumable: newterm2_ids.json."""
from lib import *
CTX = json.load(open(W + "/ctx.json")); r = Run("newterm2_ids"); out = json.load(open(W + "/term_ids.json"))
for k, tag, ph, en, de, why, dist in (
 ("access", "i17", "systeem voor toegangscontrole", "control of who goes in or out of a home", "A system that decides who may go into or out of a home, and by whom it is run.", "Held is the device by which a visitor asks to be let in (TERM-360) and the keypad (TERM-260); none is the control of who may enter or leave.", ["TERM-360", "TERM-260"]),
 ("alarm", "i18", "alarmsysteem met bewegingsdetectie", "alarm that tells a helper that a person gets up", "A sensor in a room that warns a helper when a person sits up, stands up or leaves.", "Held is the sensor that keeps a door from closing on a person (TERM-491) and the button by which a person calls for help (TERM-515); none warns a helper by itself.", ["TERM-491", "TERM-515"])):
    _, q, loc = CTX["I"][tag]
    o = r(k + ".o", "observe-term", "--ref-id", "REF-01256", "--surface-form", ph, "--language", "NL", "--locator", loc, "--context-quote", q)
    n = o and r(k + ".t", "add-term", "--from-observation", o["observation_id"], "--canonical-en", en, "--rationale", why, "--definition", de, "--domain", "building", "--attestation", "other_source", *[y for x in dist for y in ("--distinct-from", x)])
    if not n: continue
    out["N:" + k] = n["term_id"]; r(k + ".d", "decline-parameter", "--term-id", n["term_id"], "--reason", "Whether there is one and who runs it, not one quantity.")
json.dump(out, open(W + "/term_ids.json", "w")); print(out); r.end()
