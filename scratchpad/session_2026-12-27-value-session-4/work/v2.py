"""New rows: the condition of the three steeper Belgian ramps, two German landings, two sentences of the English guidance on stair treads. Resumable: v2_ids.json. `dry` first."""
from lib import *
r = Run("v2_ids"); X = "source_value_extractions"; WHO = "Claude, author instance of value session 4"; DRY = "dry" in sys.argv
def flag(k): return "--needs" if "-" in k else "--icf" if k[0].islower() else "--identity"
def row(k, ref, p, role, val, txt, setting, sec, jur, codes=(), basis=None, words=None, why=None, conn=None, unit=None, cmp=None, vaw=None, en=None, loc=()):
    a = ["add-extraction", "--ref-id", ref, "--parameter-id", p, "--claim-type", "numerical" if unit else "qualitative", "--claimed-value", val, "--claim-text", txt, "--jurisdiction", jur, "--setting", setting, "--extraction-method", "full-read", "--figure-role", role, "--root-type", "committee_assertion", "--root-ref-id", ref, "--measurement-paradigm", "stated_unmeasured", "--device-class", "not_device_scoped", "--source-section", sec, "--relation", "none", *loc]
    if unit: a += ["--claimed-unit", unit, "--comparator", cmp, "--value-as-written", vaw]
    for q in codes: a += [flag(q), q]
    if codes: a += ["--lens-basis", basis, "--lens-basis-text", words] + (["--lens-basis-reason", why, "--lens-connection-ref", conn] if basis == "context" else [])
    if DRY: rc, o, e = call([*map(str, a), "--session", S, "--dry-run"]); print(k, rc, (e or o)[-500:]); return
    x = r(k, *a)
    if x and en: r(k + ".en", "record-translation", "--source-table", X, "--source-column", "claim_text", "--source-row-id", x["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", WHO)
    return x and x["extraction_id"]
BE = "building open to the public in Belgium, new or old; advice of five associations (2017) that binds nobody; "
cond = row("cond", "REF-01254", 3, "condition", "indien 5% niet kan worden toegepast", "indien 5% niet kan worden toegepast, dan mag voor een toegangshelling met \neen groter hellingspercentage worden geopteerd, maar dan moet de lengte wel worden beperkt", BE + "the condition for a ramp of 7, 8 or 12 percent, each with a shorter greatest length", "Toegangshelling, p. 65", "BEL", en="if 5% cannot be applied, an access ramp with a greater percentage of slope may be chosen, but then the length must be limited")
G = "ramp in or at a building open to the public, Germany (standard of 2010, part 1); part 2 asks the same for homes; "
L = lambda n: ("--locator-scheme", "section", "--loc-section", n)
W1 = "How much level room a wheelchair needs to turn and stand was measured in this study"
row("de1", "REF-01040", 35, "claim", "150", "Bei längeren Rampen und bei \nRichtungsänderungen sind Zwischenpodeste mit einer nutzbaren Länge von mindestens 150 cm erforderlich.", G + "landing between two runs, where the ramp is longer than 600 cm or changes direction", "DIN 18040-1:2010-10, 4.3.8.2, printed p. 16 (PDF p. 17)", "DEU", ("MOB", "d465", "A-REACH"), "context", "Zwischenpodeste", W1, "REF-00468", "cm", ">=", "mindestens 150 cm", "For longer ramps and where the direction changes, intermediate landings with a usable length of at least 150 cm are required.", L("4.3.8.2"))
row("de2", "REF-01040", 35, "claim", "150", "Am Anfang und am Ende der Rampe ist eine Bewegungsfläche von mindestens 150 cm × 150 cm anzu-\nordnen.", G + "room to move at the foot and at the head of the ramp, as wide as long", "DIN 18040-1:2010-10, 4.3.8.2, printed p. 16 (PDF p. 17)", "DEU", ("MOB", "d465", "A-REACH"), "context", "Bewegungsfläche", W1, "REF-00468", "cm", ">=", "mindestens 150 cm × 150 cm", "At the beginning and at the end of the ramp a movement area of at least 150 cm × 150 cm is to be provided.", L("4.3.8.2"))
U = "stepped approach to a building other than a home, England; no depth is given here; the clause itself asks for 280 to 425 mm"
P31 = ("--locator-scheme", "section", "--loc-section", "1", "--loc-paragraph", "1.31")
row("uk1", "REF-00992", 70, "finding", "to place their feet square onto it", "People with \na weakness on one side or with a sight \nimpairment need the dimensions of the \ntread to be sufficient for them to be able \nto place their feet square onto it.", U, "Approved Document M Volume 2, para 1.31, printed p. 20 (PDF p. 22)", "GBR", ("BLIND", "b210", "A-NOSIGHT", "MOB", "d450", "A-STABLE"), "named_in_text", "a weakness on one side or with a sight", loc=P31)
if cond and not DRY:
    for e in (9170, 9172, 9174): r(f"c{e}", "relate-extraction", "--from", e, "--relation", "condition_on", "--to-extraction", cond, "--stated", "named", "--quote", "indien 5% niet kan worden toegepast, dan mag voor een toegangshelling met")
r.end()
