"""One new provision, met in the handbook. Resumable: newterm_ids.json."""
from lib import *
r = Run("newterm_ids"); q = "Le rotatorie, per i pedoni ciechi e ipovedenti, sono un pericolo assoluto."
o = r("o", "observe-term", "--ref-id", "REF-01264", "--surface-form", "rotatorie", "--language", "IT", "--locator", "p. 21, D", "--context-quote", q)
n = o and r("t", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "roundabout", "--rationale", "Held are crossings with signals (TERM-336), crossings at right angles (TERM-436) and unmarked places to cross (TERM-533); none is the round junction itself, whose traffic does not stop and gives no sound to go by.", "--definition", "A junction where traffic goes round an island without stopping, by whether people on foot can cross at it.", "--domain", "building", "--attestation", "other_source")
if n:
    r("d", "decline-parameter", "--term-id", n["term_id"], "--reason", "Whether people on foot can cross there and what helps them, not a quantity.")
    json.dump({"T:round": n["term_id"]}, open(W + "/term_ids.json", "w")); print(n["term_id"])
r.end()
