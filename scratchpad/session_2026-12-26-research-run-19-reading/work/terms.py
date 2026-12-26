"""New terms and phrases of the three sources; each alias type judged on its own line. Resumable: term2_ids.json; term_ids.json for load.py."""
from lib import *
T, N, X = "REF-01233", "REF-01234", "REF-01235"
A = [ # file, ref, tag, phrase, language, term, alias type (- none), why
 ("T", T, "li1", "heis", "NO", "TERM-014", "BROADER", "Any lift, not only one that disabled people can use."),
 ("T", T, "li4", "Løfteplattformer", "NO", "TERM-481", "SYNONYM", "Lifting platforms, the concept held."),
 ("T", T, "en1", "Inngangspartier", "NO", "TERM-552", "SYNONYM", "The entrance area of a building."),
 ("T", T, "ha3", "garderobene", "NO", "TERM-158", "-", "Cloakrooms; the term is a place to store things."),
 ("T", T, "ba2", "trinnfri dusjsone", "NO", "TERM-189", "SYNONYM", "A shower area without a step, the concept held."),
 ("T", T, "ba3", "festemulighet for ettermontering", "NO", "TERM-270", "SYNONYM", "A wall to which fittings can be fixed later."),
 ("T", T, "bb2", "håndstøtte", "NO", "TERM-008", "SYNONYM", "The rail to hold beside a toilet."),
 ("T", T, "tr1", "håndløper", "NO", "TERM-134", "SYNONYM", "The rail along a stair that is held for support."),
 ("T", T, "tr0", "Trapper", "NO", "TERM-198", "SYNONYM", "Stairs, in the plural."),
 ("T", T, "tr3", "opptrinn", "NO", "TERM-207", "BROADER", "The upright face of a step; the term is its height."),
 ("T", T, "tr4", "Inntrinn", "NO", "TERM-206", "BROADER", "The tread of a step; the term is its depth."),
 ("T", T, "tr5", "Repos", "NO", "TERM-092", "SYNONYM", "The level landing of a stair."),
 ("T", T, "tu3", "farefelt", "NO", "TERM-010", "NARROWER", "The field that warns of a drop; the term holds every surface to be felt underfoot."),
 ("T", T, "ra1", "Rekkverk", "NO", "TERM-411", "BROADER", "Any railing that keeps people from falling; the term is one beside a ramp, stair or path."),
 ("T", T, "rm1", "Rampe", "NO", "TERM-089", "SYNONYM", "The same thing."),
 ("T", T, "gl1", "glassmarkør", "NO", "TERM-253", "SYNONYM", "The mark that makes glass visible."),
 ("T", T, "sg5", "termostat", "NO", "TERM-023", "BROADER", "Any thermostat; here the one of a shower tap."),
 ("T", T, "sg7", "stikkontakter", "NO", "TERM-268", "BROADER", "Socket outlets at any height."),
 ("L", X, "own1", "Armstøtter", "NO", "TERM-008", "SYNONYM", "The rail to hold beside a toilet."),
 ("L", X, "own1", "Senteravstand", "NO", "TERM-179", "BROADER", "Distance between centres, of any two things; here of the two rails."),
 ("L", X, "n3", "HC-toaletter", "NO", "TERM-009", "SYNONYM", "Toilets for disabled people."),
 ("L", X, "n1", "setehøyden", "NO", "TERM-177", "BROADER", "The height of any seat; here of the toilet."),
 ("N1", N, "pdo", "power door operators", "EN", "TERM-130", "SYNONYM", "The device that opens the door by power."),
 ("N1", N, "wc0", "universal washroom", "EN", "TERM-009", "NARROWER", "A toilet room of its own for one person and a helper; the term holds barrier-free washrooms in general."),
 ("N1", N, "lz1", "access aisle", "EN", "TERM-359", "SYNONYM", "The strip beside a parked car in which a wheelchair stands; the term is its width or length."),
 ("N1", N, "cr3", "detectable warning surface", "EN", "TERM-010", "NARROWER", "The kind that warns; the term holds every surface to be felt underfoot."),
 ("N1", N, "dr6", "cane-detectable guard", "EN", "TERM-246", "NARROWER", "One object made to be found with a cane."),
 ("N1", N, "sn5", "tactile, graphical or textual information", "EN", "TERM-463", "-", "Says how the plan informs; it is not a name of the plan."),
 ("N2", N, "lv3", "rim height", "EN", "TERM-365", "BROADER", "The height of any rim; here of the washbasin."),
 ("N2", N, "ls3", "toe space", "EN", "TERM-111", "BROADER", "The space for the toes, of which the term is the height."),
 ("N2", N, "wc3", "back support", "EN", "TERM-293", "BROADER", "Any support for the back; here at the toilet."),
 ("N3", N, "sl7", "door viewers", "EN", "TERM-363", "SYNONYM", "The spyhole in a door."),
 ("N3", N, "ad6", "reinforcement to accommodate the future installation of grab bars", "EN", "TERM-270", "SYNONYM", "A wall made strong enough for later rails.")]
M = [ # key, file, tag, phrase, english name, rationale, definition, distinct from, why no parameter
 ("fount", "N2", "df1", "Drinking fountains", "drinking fountains", "No term names the thing that gives drinking water in a public building.", "A fitting in a public building or place from which a person drinks water, by whether disabled people can use it.", [], "A fitting; its spout, floor and knee space are recorded under the heights and spaces held."),
 ("seat", "N1", "sea2", "adaptable seat", "adaptable seat", "The terms held are the place for a wheelchair and the companion's seat; this is a fixed seat a person moves over to.", "A seat in a row beside an aisle, whose armrest moves away, so that a person who walks with difficulty or leaves a wheelchair can sit down from the side.", ["TERM-385", "TERM-364"], "A provision, present or absent; it is not one quantity."),
 ("tub", "N3", "ad6", "bathtub", "bathtub", "The terms held are a seat in a bath, screens round one and the rail above its rim, not the bath.", "A bath in which a person sits or lies, by its size and by how a disabled person gets in and works it.", ["TERM-475", "TERM-489", "TERM-445"], "The thing itself, with several measures; the space beside it and its rails are recorded under quantities held."),
 ("tty", "N2", "te4", "teletypewriter telephone", "teletypewriter telephone", "No term names a telephone by which one writes and reads.", "A telephone with keys and a display, by which deaf people and people who do not speak write to each other over the line.", ["TERM-458"], "A provision, present or absent; it is not one quantity.")]
def main():
    r = Run("term2_ids"); t = {}
    def obs(f, ref, tag, ph, lang):
        _, q, loc = CTX[f][tag]
        if ph not in q: raise SystemExit(f"{ph} not in {tag}: {q}")
        return r(f"{tag} {ph}.obs", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", lang, "--locator", loc, "--context-quote", q)
    for k, f, tag, ph, en, why, d, dis, nop in M:
        o = obs(f, N, tag, ph, "EN")
        if o:
            n = r(k, "add-term", "--from-observation", o["observation_id"], "--canonical-en", en, "--rationale", why, "--definition", d, "--domain", {"seat": "furniture", "tub": "bathroom", "fount": "general", "tty": "communication"}[k], "--attestation", "other_source", *[y for x in dis for y in ("--distinct-from", x)])
            if n: t[k] = n["term_id"]; r(k + ".d", "decline-parameter", "--term-id", n["term_id"], "--reason", nop)
    json.dump(t, open(W + "/term_ids.json", "w"))
    for f, ref, tag, ph, lang, term, ty, why in A:
        o = obs(f, ref, tag, ph, lang)
        if o and r(f"{tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
            r(f"{tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
    r.end(); print(t)
CTX = json.load(open(W + "/ctx.json")); main()
