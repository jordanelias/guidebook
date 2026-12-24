"""Vocabulary of this run through db.py: (key, ref, phrase, locator, quote, outcome, target, extra). EX = names a held term (extra = alias type); P = new quantity; V = new provision; NO = not ours. Resumable: term_ids.json."""
from lib import *
A, B, C = "REF-01133", "REF-01134", "REF-01135"
URL = {A: "https://www.bav.admin.ch/dam/en/sd-web/60Ul4p899fkg/rollstuhlsicherheit_bahnperrons_laengsneigung.pdf", B: "https://www.bav.admin.ch/dam/en/sd-web/OxRqw4Vbi5A6/nachtrag-untersuchung-rollstuhlsicherheit-bei-bahnperrons-in-laengsneigung.pdf"}
IMG = "the statement of Inclusion Handicap is a picture in the PDF; read on the page render b00b847dba17bba0.p%04d.png (page %d)"
T = [
 ("laengsA", A, "Längsneigung", "2.2 des Pflichtenheftes, S. 3", "Für Rollstuhlfahrende ist bei Perrons in Längsneigung", "EX", "TERM-199", "SYNONYM"),
 ("gefA", A, "Gefälle", "Tabelle 12, S. 27", "Längsrichtung Gefälle Orientierung der Fahrrichtung", "EX", "TERM-199", "BROADER"),
 ("querA", A, "Quergefälle", "8.1, S. 13", "werden sie zusätzlich mit einem Quergefälle von max. 2% ausgeführt", "EX", "TERM-117", "SYNONYM"),
 ("fall", A, "Falllinie", "8.2, S. 15", "Die steilste Tangente auf einem Punkt einer schiefen Fläche wird als Falllinie bezeichnet", "NO", "The line of steepest descent, a construction of geometry that joins the slope along a surface with the slope across it; both are held.", None),
 ("rand", A, "Randaufbordung", "3, S. 7", "Solche müssten gemäss SIA 500 mit einer Randaufbordung als Absturzsicherung versehen sein", "EX", "TERM-119", "BROADER"),
 ("hoehA", A, "Höhendifferenz", "14, S. 30", "dürfen eine maximale Höhendifferenz von 50 mm nicht überschreiten", "EX", "TERM-172", "BROADER"),
 ("schub", A, "Schiebekräfte", "12, S. 25", "Tabelle 10: Maximal akzeptable Schiebekräfte", "NO", "What a helper's body can give; it is a capacity of people that a slope must be measured against, not a property of the platform.", None),
 ("haft", A, "Haftreibungskoeffizient", "10.5, S. 21", "da der Haftreibungskoeffizient wesentlich grösser ist als der Gleitreibungskoeffizient", "NO", "Friction between a wheel and a surface. The report has no attested values for wheelchair tyres and uses it only to reason about slope; no quantity of friction is held and one is not minted from a source that disclaims it.", None),
 ("manoev", A, "Manövrierräume", "6, S. 11", "Scooter benötigen gegenüber Rollstühlen wesentlich grössere Stand- und vor allem grössere Manövrierräume", "EX", "TERM-168", "SYNONYM"),
 ("wait", A, "Warteort", "3, S. 6", "Hierfür ist ein Warteort / Übernahmeort zu kennzeichnen, an welchem", "V", "marked waiting and boarding place for wheelchair users on a platform", dict(definition="A place on a railway platform, marked on the ground and by a sign, where a wheelchair user waits for staff or for the door they are to board by.", domain="circulation", why="No held term names a place on a platform set apart and marked for a wheelchair user to wait or board; TERM-016 is the person, and this is a place marked for that person.", distinct=["TERM-168", "TERM-016"], decline="A marked place is present or absent; its slope is held under path slope.")),
 ("spalt", B, "Spaltbreite", "2, S. 2", "Spaltbreite maximal (≤) 75 mm", "P", "horizontal gap between platform and vehicle", dict(definition="Horizontal distance between the edge of a platform and the floor or step of a vehicle standing at it, which a wheel, foot or cane must cross.", domain="circulation", kq="Spaltbreite maximal (≤) 75 mm", page="2", why="The held widths of openings concern the slots of a floor grating (TERM-122); this gap lies between a platform and a train and is crossed when boarding.", distinct=["TERM-122"])),
 ("niv", B, "Niveaudifferenz", "2, S. 2", "35 mm Niveaudifferenz bei (Strassen-)Gefällen von bis zu 10%", "EX", "TERM-172", "BROADER"),
 ("laengsB", B, "Längsgefälle", "1.2, S. 1", "Ein Längsgefälle von mehr als 3% kann aufgrund der Querneigung während des Manövers bereits erhebliche Schwierigkeiten", "EX", "TERM-199", "SYNONYM"),
 ("rampn", B, "Rampenneigungen", "Aktennotiz 29.06.2017, 2, S. 2/6", "dies entspricht den Werten für Rampenneigungen in Bahnhöfen", "EX", "TERM-001", "SYNONYM"),
 ("nisch", B, "Nischen", "Anhang, Stellungnahme Inclusion Handicap, S. 5/6", "Nischen erschweren das Zurechtfinden für Sehbehinderte und Blinde massgebend.", "V", "recess along a platform", dict(definition="A recess built into the length of a platform or route, for benches or for letting people pass.", domain="circulation", why="No held term names a recess in the edge of a route. TERM-188 measures how far apart passing places lie.", distinct=["TERM-168"], decline="A recess is present or absent; the statement says what its presence does to orientation.", img=(9, 10))),
 ("steig", C, "Steigungen", "1, S. 251", "Gerade Steigungen sind insbesondere für ältere und mobilitätseingeschränkte Menschen sowie Rollstuhlfahrer eine enorme Erschwernis", "EX", "TERM-199", "SYNONYM"),
]
if __name__ == "__main__":
    r = Run("term_ids")
    for key, ref, ph, loc, q, out, tgt, ex in T:
        img = ["--verbatim-exempt", IMG % ex["img"]] if isinstance(ex, dict) and "img" in ex else []
        o = r(key + ".obs", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", "DE", "--locator", loc, "--context-quote", q, *img)
        if not o: continue
        oid = o.get("observation_id") or o.get("id")
        if out == "NO": r(key + ".adj", "adjudicate-term", "--observation-id", oid, "--outcome", "NOT-OURS", "--rationale", tgt); continue
        if out == "EX":
            if r(key + ".adj", "adjudicate-term", "--observation-id", oid, "--outcome", "NAMES-EXISTING", "--term-id", tgt, "--rationale", f"The German source uses the phrase for the concept held as {tgt}" + ("." if ex == "SYNONYM" else f"; the phrase is {ex.lower()} in sense than the term.")):
                r(key + ".alias", "add-alias", "--term-id", tgt, "--observation-id", oid, "--alias-type", ex, "--attestation", "other_source")
            continue
        t = r(key + ".term", "add-term", "--from-observation", oid, "--canonical-en", tgt, "--rationale", ex["why"], "--definition", ex["definition"], "--domain", ex["domain"], "--attestation", "other_source", *[y for d in ex["distinct"] for y in ("--distinct-from", d)])
        if not t: continue
        if out == "P": r(key + ".param", "add-parameter", "--term-id", t["term_id"], "--quantity-kind", "length", "--quantity-kind-quote", ex["kq"], "--quantity-kind-source-url", URL[ref], "--quantity-kind-source-page", ex["page"], "--quantity-kind-ref-id", ref)
        else: r(key + ".decl", "decline-parameter", "--term-id", t["term_id"], "--reason", ex["decline"])
    r.end()
