"""Three provisions and a quantity the second readers showed to be missing. Resumable: newterm2_ids.json."""
from lib import *
r = Run("newterm2_ids"); p = W + "/term_ids.json"; out = json.load(open(p)); H, B = "REF-01270", "REF-01271"
for k, ref, ph, q, loc, en, d, why, dec, dis in (
 ("chances", H, "Krydsningsmuligheder", "Krydsningsmuligheder etableres med passende mellemrum ved alle naturlige overgange", "5.6, p. 47", "places to cross a street at suitable intervals", "Whether and how often there is a place where disabled people can cross a street.", "TERM-545 is the one across from another; TERM-533 is one kind of place to cross; TERM-048 is a way inside a building.", "The source gives no distance.", ["TERM-545", "TERM-533", "TERM-048", "TERM-065"]),
 ("street", B, "det udendørs trafikale miljø", "forskellige fysiske elementer i det udendørs trafikale miljø blev vægtet", "1.1, p. 18", "town streets as a whole", "The streets, footways and crossings of a town taken together, by whether disabled people can go about in them on their own.", "TERM-048 is a way inside a building; TERM-237, TERM-332 and TERM-604 are single features of a street.", "It gathers many elements; no quantity of its own.", ["TERM-048", "TERM-237", "TERM-332", "TERM-604"]),
 ("inform", B, "orienteres om udformningen af nye og ombyggede anlæg", "personer med synshandicap orienteres om udformningen af nye og ombyggede anlæg", "6.2, p. 73", "word to disabled people of changes in a place they know", "Disabled people are told beforehand how a new or rebuilt street or building is laid out.", "TERM-322 is taking part in its planning; TERM-601 is a notice of what works now.", "Whether it is done; no quantity.", ["TERM-322", "TERM-601"]),
 ("cross", H, "fodgængerfelterne minimum 3,5 meter brede", "anbefales det, at udføre fodgængerfelterne minimum 3,5 meter brede", "5.7.6, p. 52", "street crossing width", "Width of a marked street crossing, measured along the road.", "TERM-196 is a kind of crossing, not its width; P90 is the width of the lowered kerb; P155 is a distance from a button.", None, ["TERM-196"])):
    o = r("o" + k, "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", "DA", "--locator", loc, "--context-quote", q)
    n = o and r("t" + k, "add-term", "--from-observation", o["observation_id"], "--canonical-en", en, "--rationale", why, "--definition", d, "--domain", "building", "--attestation", "other_source", *[y for x in dis for y in ("--distinct-from", x)])
    if not n: continue
    out["T:" + k] = n["term_id"]
    if dec: r("d" + k, "decline-parameter", "--term-id", n["term_id"], "--reason", dec)
    else:
        a = r("p" + k, "add-parameter", "--term-id", n["term_id"], "--quantity-kind", "length", "--quantity-kind-quote", q, "--quantity-kind-source-url", "https://albertslund.dk/media/4n5lhfp5/vejdirektoratet_2023c_faerdselsarealer-for-alle-universelt-design-og-tilgaengelighed_haandbog.pdf", "--quantity-kind-source-page", "52", "--quantity-kind-ref-id", H)
        if a: out["P:" + k] = str(a["parameter_id"])
json.dump(out, open(p, "w")); print(out); r.end()
