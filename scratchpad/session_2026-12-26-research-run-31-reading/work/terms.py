"""One new provision, met in the petition. Resumable: newterm_ids.json."""
from lib import *
r = Run("newterm_ids"); q = "Lo stato dei gabinetti e degli ascensori deve essere consultabile in tempo reale tramite un’applicazione e visibile direttamente alle fermate."
o = r("o", "observe-term", "--ref-id", "REF-01262", "--surface-form", "Lo stato dei gabinetti e degli ascensori", "--language", "IT", "--locator", "p. 3, demand 2", "--context-quote", q)
n = o and r("t", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "notice of whether lifts and toilets work", "--rationale", "Held are what takes the place of a closed way or facility and the signs to it (TERM-492) and the upkeep of accessible toilets (TERM-431); neither is that a person can learn before and on the way whether a lift or toilet works.", "--definition", "That a person can learn, before setting out and on the spot, whether the lifts and toilets on the way work.", "--domain", "building", "--attestation", "other_source", "--distinct-from", "TERM-492", "--distinct-from", "TERM-431")
if n:
    r("d", "decline-parameter", "--term-id", n["term_id"], "--reason", "Whether there is such a notice and how it is given, not a quantity.")
    json.dump({"T:notice": n["term_id"]}, open(W + "/term_ids.json", "w")); print(n["term_id"])
r.end()
