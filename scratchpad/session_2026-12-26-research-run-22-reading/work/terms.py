"""New terms, quantities and phrases of the three sources; each alias type judged on its own line. Resumable: term2_ids.json; term_ids.json for load.py."""
from lib import *
F, U, X = ("FI", "REF-01017", "FI"), ("U", "REF-01240", "EN"), ("A", "REF-01241", "EN")
A = [ # source, tag, phrase, term, alias type (- none), why
 (F, "w1", "kulkuväylä", "TERM-048", "SYNONYM", "The way on which people move to and in a building."),
 (F, "w2", "kulkuväylän kaltevuus", "TERM-199", "SYNONYM", "The slope of a way that is not a ramp."),
 (F, "r1", "luiskan", "TERM-089", "SYNONYM", "The ramp itself, in the genitive."),
 (F, "r1", "suojareuna", "TERM-119", "BROADER", "The kerb along the open side of a ramp; the term is its height."),
 (F, "r3", "luiskan kaltevuus", "TERM-001", "SYNONYM", "The slope of a ramp."),
 (F, "r4", "välitasanne", "TERM-092", "SYNONYM", "The level landing between two runs."),
 (F, "r4", "yhtäjaksoisen luiskan korkeusero", "TERM-095", "SYNONYM", "The height an unbroken ramp climbs."),
 (F, "pa1", "autopaikkoja", "TERM-027", "BROADER", "Parking bays of any kind; here those kept for disabled people."),
 (F, "d1", "oven vapaan leveyden", "TERM-021", "SYNONYM", "The clear width of a door."),
 (F, "t2", "kynnys", "TERM-107", "BROADER", "The threshold itself; the term is its height."),
 (F, "i2", "kääntymistila", "TERM-003", "SYNONYM", "The space in which a wheelchair turns, by its diameter."),
 (F, "l1", "hissi", "TERM-014", "BROADER", "Any lift, not only one that disabled people can use."),
 (F, "l3", "hissin korin", "TERM-356", "BROADER", "The lift car; the term is its size."),
 (F, "c6", "turvahälytysyhteys", "TERM-417", "BROADER", "A safety alarm line to the guards from any room; here from the toilet."),
 (F, "h4", "henkilöiden nostoon tarkoitetulla, itsenäisesti käytettävissä olevalla laitteella", "TERM-384", "-", "Describes the lifting device by its use; it is not a name of a way into a pool."),
 (F, "a1", "induktiosilmukka", "TERM-006", "SYNONYM", "The hearing loop."),
 (F, "a1", "äänensiirtojärjestelmä", "TERM-399", "SYNONYM", "A system that carries the wanted sound to the listener."),
 (F, "a2", "pyörätuolipaikkoja", "TERM-364", "SYNONYM", "Places for wheelchairs in the seating."),
 (F, "g1", "majoitustilan", "TERM-455", "BROADER", "Any guest room; here one that suits a disabled person."),
 (U, "u3", "voice-only security systems", "TERM-360", "NARROWER", "Entry systems that work by voice alone."),
 (U, "u11", "shake-awake alarms", "TERM-026", "NARROWER", "The kind of felt alert that wakes a sleeper."),
 (U, "u11", "flashing door-knockers and phone-ringers", "TERM-169", "SYNONYM", "Lights that tell of a visitor or a call."),
 (U, "u11", "two-way light-switches", "TERM-284", "NARROWER", "One light worked from two places."),
 (U, "u6", "Wallpaper patterns", "TERM-153", "NARROWER", "Patterns on walls; the term holds floors, grilles and fabrics too."),
 (X, "a2", "visual or vibrating alerts", "TERM-128", "-", "Two kinds of alert in one phrase; each is held under its own term."),
 (X, "a9", "Visual alarm signals", "TERM-013", "SYNONYM", "The alarm that is seen."),
 (X, "a9", "Vibrating or tactile alerts", "TERM-026", "SYNONYM", "The alert that is felt."),
 (X, "a7", "smoke alarm", "TERM-321", "-", "The term held is the height at which a smoke alarm hangs; the phrase names the alarm itself.")]
M = [ # key, source, tag, phrase, english name, rationale, definition, distinct from, domain, why no parameter (or the quantity)
 ("gender", F, "c2", "käyttäjän ja avustajan sukupuoli", "room usable by disabled person and helper of any gender", "No term says that a toilet or changing room is open to a disabled person with a helper of another gender.", "A toilet or changing room lies or is arranged so that a disabled person and their helper can use it together whatever the gender of either.", ["TERM-496", "TERM-355", "TERM-455"], "bathroom", "A provision, present or absent; it is not one quantity."),
 ("wash", F, "h1", "pukuhuone-, pesu-, sauna- ja uima-allastiloista", "changing rooms, saunas and pools usable by disabled people", "The terms held are one shower room and the way into a pool; this is the whole set of rooms where people undress, wash, bathe and swim.", "Changing rooms, washing rooms, saunas and pools of which a part suits disabled people.", ["TERM-496", "TERM-384", "TERM-058"], "bathroom", "A provision, present or absent; its floor space and rails are recorded under quantities held."),
 ("backwall", F, "c5", "etäisyydelle takaseinästä", "distance of the toilet from the wall behind it", "The term held is the distance from the wall to the front edge of the bowl; this is the gap left behind the toilet.", "Distance between a toilet and the wall behind it.", ["TERM-178", "TERM-255", "TERM-182"], "bathroom", None),
 ("turnint", F, "i2", "vähintään 15 metrin välein kääntymistila", "interval between turning spaces", "The term held is the interval between places where two wheelchairs pass; here one wheelchair turns round.", "Length of a way after which a space wide enough to turn a wheelchair is provided.", ["TERM-188", "TERM-003", "TERM-412"], "circulation", None),
 ("corner", U, "u8", "rounded and sloped corners", "rounded and sloped corners", "The term held is a corner cut so that a wheelchair can turn; here it is shaped so that people see who comes.", "Corners of walls inside a building shaped so that a person sees who is coming from the other side.", ["TERM-249"], "circulation", "A provision, present or absent; the source gives no measure."),
 ("windows", U, "u9", "windows and mirrors throughout the interior", "windows and mirrors throughout the interior", "The terms held are glass in a door, a mirror in a lift and the view within one room; this is the view from room to room.", "Glass and mirrors inside a building through which a person sees people in other rooms or round a corner.", ["TERM-361", "TERM-285", "TERM-301"], "sensory", "A provision, present or absent; the source gives no measure."),
 ("floor", U, "u10", "flooring with enough “give”", "flooring with enough “give”", "The term held is the finished surface of a floor; this is whether the floor carries a stamp of the foot to another person.", "A floor that yields enough for a stamp of the foot to be felt by another person, who is so called.", ["TERM-137"], "sensory", "A property the source gives no measure for.")]
def main():
    r = Run("term2_ids"); t = {}
    def obs(s, tag, ph):
        _, q, loc = CTX[s[0]][tag]
        if ph not in q: raise SystemExit(f"{ph} not in {tag}: {q}")
        return r(f"{s[0]} {tag} {ph}.obs", "observe-term", "--ref-id", s[1], "--surface-form", ph, "--language", s[2], "--locator", loc, "--context-quote", q)
    for k, s, tag, ph, en, why, d, dis, dom, nop in M:
        o = obs(s, tag, ph)
        if not o: continue
        n = r(k, "add-term", "--from-observation", o["observation_id"], "--canonical-en", en, "--rationale", why, "--definition", d, "--domain", dom, "--attestation", "other_source", *[y for x in dis for y in ("--distinct-from", x)])
        if not n: continue
        if nop: t[k] = n["term_id"]; r(k + ".d", "decline-parameter", "--term-id", n["term_id"], "--reason", nop)
        else:
            p = r(k + ".p", "add-parameter", "--term-id", n["term_id"], "--quantity-kind", "length", "--quantity-kind-quote", CTX[s[0]][tag][1], "--quantity-kind-source-url", "https://opendata.finlex.fi/finlex/avoindata/v1/akn/fi/act/statute-consolidated/2017/241/fin@", "--quantity-kind-source-clause", CTX[s[0]][tag][2], "--quantity-kind-ref-id", s[1])
            if p: t["P:" + k] = str(p["parameter_id"])
    json.dump(t, open(W + "/term_ids.json", "w"))
    for s, tag, ph, term, ty, why in A:
        o = obs(s, tag, ph)
        if o and r(f"{tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
            r(f"{tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
    r.end(); print(t)
CTX = json.load(open(W + "/ctx.json")); main()
