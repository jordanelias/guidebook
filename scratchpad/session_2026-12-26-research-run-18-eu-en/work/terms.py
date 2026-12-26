"""New terms (an evacuation lift or refuge; the hoisting power of a lift) and phrases of the three sources; each alias type judged on its own line. Resumable: term2_ids.json; term_ids.json for load.py."""
from lib import *
C, F, K = "REF-01229", "REF-01230", "REF-01069"
A = [ # file, ref, tag, phrase, language, term, alias type (- none), why
 ("C", C, "pRamp", "ramps", "EN", "TERM-089", "SYNONYM", "The same thing, in the plural."),
 ("C", C, "sK1", "handrail", "EN", "TERM-134", "SYNONYM", "The rail along a stair that is held for support."),
 ("C", C, "opA", "door handles", "EN", "TERM-004", "BROADER", "Any handle of a door, not only a lever."),
 ("C", C, "lN", "gratings", "EN", "TERM-138", "SYNONYM", "The grid in a floor, the concept held."),
 ("C", C, "uRear", "revolving door", "EN", "TERM-129", "SYNONYM", "The same door."),
 ("C", C, "liD1", "staircase lift", "EN", "TERM-481", "NARROWER", "A lift that runs along a stair; the term holds lifting platforms in general."),
 ("C", C, "oT", "detectable markings", "EN", "TERM-010", "BROADER", "Any mark a cane or foot finds, edges included, not only paving made for it."),
 ("C", C, "pAmp", "amplified auditory information", "EN", "TERM-273", "BROADER", "Sound made louder, by whatever means; the term is the system in a room."),
 ("F", F, "alarm", "Visual alarms", "EN", "TERM-013", "BROADER", "Any alarm to be seen; the term is the alarm for fire."),
 ("F", F, "iec", "Induction loops", "EN", "TERM-006", "SYNONYM", "The same device by its technical name."),
 ("F", F, "als", "assistive listening systems", "EN", "TERM-399", "SYNONYM", "The term's own name."),
 ("F", F, "hotel", "vibration pads", "EN", "TERM-026", "NARROWER", "One device that alerts by vibration."),
 ("F", F, "sti", "speech transmission index", "EN", "TERM-050", "NARROWER", "One measure of how well speech is understood."),
 ("K", K, "ref5", "Reflexionsgrad", "DE", "TERM-244", "SYNONYM", "The share of light that a surface throws back."),
 ("K", K, "st4", "Stufenkantenmarkierung", "DE", "TERM-381", "SYNONYM", "The mark by which the edge of a step stands out."),
 ("K", K, "tube", "Handläufe", "DE", "TERM-134", "SYNONYM", "Handrails, the concept held."),
 ("K", K, "indir", "Indirektes Licht", "DE", "TERM-280", "SYNONYM", "Light whose source is not seen."),
 ("K", K, "gui", "Leitsystem", "DE", "TERM-010", "-", "Here a continuous system for touch and sight, of which paving is a part; the word alone names other systems too."),
 ("K", K, "gls", "Schiebetüren", "DE", "TERM-250", "SYNONYM", "Sliding doors, the concept held."),
 ("K", K, "sans", "Serifenschriften", "DE", "TERM-225", "-", "Names the letters to be avoided, not the plain ones."),
 ("K", K, "und", "Unterlaufen", "DE", "TERM-547", "-", "The act of walking under a stair, not the space below it.")]
def main():
    r = Run("term2_ids"); t = {}
    def obs(f, ref, tag, ph, lang):
        _, q, loc = CTX[f][tag]; q = q.split('; ')[0] if ' = ' in q else q
        if ph not in q: raise SystemExit(f"{ph} not in {tag}: {q}")
        return r(f"{tag} {ph}.obs", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", lang, "--locator", loc, "--context-quote", q)
    o = obs("C", C, "evL", "Evacuation lifts", "EN")
    if o:
        n = r("evac", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "evacuation lift", "--rationale", "No term is about getting out of a building in an emergency for people who cannot take the stairs.", "--definition", "A lift that may be used to leave a building in an emergency, or a place of refuge in which people who cannot take the stairs wait for help.", "--domain", "circulation", "--attestation", "other_source", "--distinct-from", "TERM-014")
        if n: t["evac"] = n["term_id"]; r("evac.d", "decline-parameter", "--term-id", n["term_id"], "--reason", "A provision, present or absent; it is not one quantity.")
    o = r("hoist.obs", "observe-term", "--ref-id", C, "--surface-form", "hoisting power", "--language", "EN", "--locator", "2.3 Vertical movement, lifts, PDF p. 17", "--context-quote", "The floor area and the hoisting power of a lift must be at least adequate to take a person in a wheelchair and whoever accompanies him.")
    if o:
        n = r("hoist", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "hoisting power", "--rationale", "No term is about the weight a lift can raise; what a heavy power wheelchair needs depends on it.", "--definition", "Load that a lift or a staircase lift can raise, given as a force.", "--domain", "circulation", "--attestation", "other_source")
        if n:
            t["hoist"] = n["term_id"]; r("hoist.d", "decline-parameter", "--term-id", n["term_id"], "--reason", "The kind of quantity 'force' is what a person must apply to work a thing; the load a lift raises is another kind, which the registry does not hold. The figures are kept in words.")
    json.dump(t, open(W + "/term_ids.json", "w"))
    for f, ref, tag, ph, lang, term, ty, why in A:
        o = obs(f, ref, tag, ph, lang)
        if o and r(f"{tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING", "--term-id", term, "--rationale", why) and ty != "-":
            r(f"{tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
    r.end(); print(t)
CTX = json.load(open(W + "/ctx.json")); main()
