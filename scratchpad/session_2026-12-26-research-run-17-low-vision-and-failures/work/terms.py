"""One new term, and phrases of the three sources that name a held term; each alias type judged on its own line. Resumable: term2_ids.json; term_ids.json holds the new term for load.py."""
from lib import *
import importlib
A = [ # file, ref, tag, phrase, language, term, alias type (- none), why
 ("B", "REF-01223", "xfall", "crossfall", "EN", "TERM-117", "SYNONYM", "Crossfall is the slope across the line of travel, the concept held."),
 ("B", "REF-01223", "blis", "blister paving", "EN", "TERM-010", "NARROWER", "One of the kinds of tactile paving, laid at crossings."),
 ("B", "REF-01223", "revol", "revolving door", "EN", "TERM-129", "SYNONYM", "The same door."),
 ("D", "REF-01223", "loop", "Induction loop systems", "EN", "TERM-006", "SYNONYM", "The same device by its technical name."),
 ("C", "REF-01223", "sens", "Sensor lighting", "EN", "TERM-269", "SYNONYM", "Light that a sensor switches on when somebody moves."),
 ("C", "REF-01223", "upl", "uplighter", "EN", "TERM-280", "NARROWER", "One kind of indirect lighting: a lamp that throws its light up at the ceiling."),
 ("D", "REF-01223", "esc", "escalator", "EN", "TERM-418", "NARROWER", "The term holds escalators and moving walkways."),
 ("D", "REF-01223", "trav", "travelator", "EN", "TERM-418", "NARROWER", "The term holds escalators and moving walkways."),
 ("D", "REF-01223", "chime", "pull cord", "EN", "TERM-417", "BROADER", "A pull cord may also switch a light; here it is the one that calls for help."),
 ("D", "REF-01223", "pager", "vibrating pager", "EN", "TERM-026", "NARROWER", "One device that alerts by vibration."),
 ("V", "REF-01224", "exem", "TGSIs", "EN", "TERM-010", "SYNONYM", "Australian short form of tactile ground surface indicators."),
 ("V", "REF-01224", "exem", "luminance contrast", "EN", "TERM-011", "SYNONYM", "The difference in lightness between a strip or tile and what is beside it."),
 ("V", "REF-01224", "exem", "contrast strips on stair nosings", "EN", "TERM-381", "NARROWER", "One way to make the edge of a step stand out."),
 ("V", "REF-01224", "toilh", "accessible sanitary facilities", "EN", "TERM-009", "SYNONYM", "Australian name of the accessible toilet or bathroom."),
 ("V", "REF-01224", "glall", "glazed surfaces", "EN", "TERM-296", "BROADER", "Any glass surface; the term held is on how much of a room is glass."),
 ("N", "REF-01083", "safe", "Kommunikasjonsveier", "NO", "TERM-048", "SYNONYM", "The regulation's word for the ways through a building."),
 ("N", "REF-01083", "wd15", "fri bredde", "NO", "TERM-002", "BROADER", "Clear width of anything; here of a corridor or access balcony."),
 ("N", "REF-01083", "level", "Nivåforskjeller", "NO", "TERM-090", "SYNONYM", "Differences of level, the concept held."),
 ("N", "REF-01083", "zone", "ledelinje", "NO", "TERM-010", "BROADER", "A guiding line, which may be seen or felt; the clause does not say which."),
 ("N", "REF-01083", "glare", "Blendende motlys", "NO", "TERM-195", "-", "Names the glare to be avoided, not the lighting without it.")]
def main():
    r = Run("term2_ids"); t = Run("term_ids")
    def obs(f, ref, tag, ph, lang):
        sys.argv = ["load.py", f, ref, "-1"]; blk, q, loc = CTX[f][tag]
        if ph not in q: raise SystemExit(f"{ph} not in {tag}: {q}")
        return r(f"{tag} {ph}.obs", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", lang, "--locator", loc, "--context-quote", q)
    o = obs("B", "REF-01223", "under", "underside of stairs", "EN")
    if o:
        n = r("under", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "underside of stairs", "--rationale", "No term is about the space below a stair, where a person who does not see walks into the sloping flight.", "--definition", "The sloping lower side of a stair, by whether people are kept from walking under it.", "--domain", "circulation", "--attestation", "other_source", "--distinct-from", "TERM-198", "--distinct-from", "TERM-135")
        if n: r("under.d", "decline-parameter", "--term-id", n["term_id"], "--reason", "A provision, present or absent or described by how it is made; it is not one quantity."); json.dump({"under": n["term_id"]}, open(W + "/term_ids.json", "w"))
    for f, ref, tag, ph, lang, term, ty, why in A:
        o = obs(f, ref, tag, ph, lang)
        if o and r(f"{tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING", "--term-id", term, "--rationale", why) and ty != "-":
            r(f"{tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
    r.end()
CTX = json.load(open(W + "/ctx.json")); main()
