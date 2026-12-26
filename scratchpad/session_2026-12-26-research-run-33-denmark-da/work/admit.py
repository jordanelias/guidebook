"""Candidates, links to the searches, credits, topics and the English of the title. Resumable: admit_ids.json."""
from lib import *
r = Run("admit_ids"); ex = json.load(open(W + "/search_ids.json")); s = json.load(open(W + "/source_ids.json")); A = "jurisdiction-matrix-accessibility-standards"
NT = "Read whole on 2026-12-26: 48 pages of the guide TiBS of the Danish association of the blind, its part on nature and the built environment: ways, stairs, tactile paving, crossings, stations, entrances, doors, lifts, light, and the rooms of a home. Many measures. The guide has other parts (signs, colours, sound), not read."
NL = "Read whole on 2026-12-26, three pages and one figure: sizes of a toilet room worked out from the largest wheelchairs and scooters on the market. Nobody tried them. No word that others reviewed the paper."
for k, e, u, t, n, tier in (("T", "s2", "https://blind.dk/tibs/tilgaengelighed-i-natur-og-bebyggede-miljoe/boliger/", "Tilgængelighed i natur og bebyggede miljø", NT, 2), ("L", "s7", "https://vbn.aau.dk/ws/files/295223969/SHTI229_0296.pdf", "Standard Lavatories for Wheeled Mobility Device Users", NL, 3)):
    ref = s[k]["ref_id"]
    c = r("k" + k, "add-candidate", "--exec-id", ex[e]["exec_id"], "--found-under-slug", A, "--suggested-slug", A, "--disposition", "ADMITTED", "--title", t, "--locator", u, "--locator-status", "RESOLVED", "--tier-guess", tier, "--notes", n, "--surfaced-in", ex[e]["art"], "--surfaced-quote", u)
    if c: r("c" + k, "resolve-candidate", "--candidate-id", c["candidate_id"], "--disposition", "ADMITTED", "--redescription", n, "--admitted-ref-id", ref); r("l" + k, "link-admission", "--exec-id", ex[e]["exec_id"], "--ref-id", ref, "--reason", "This search listed it; it was fetched, read and admitted in the same run.")
T = s["T"]["ref_id"]
names = "Heilbrunn|John;Olesen|Torben;Bak|Jørgen;Hoff|Tina Adele;Ollendorff|Rie;Rosenberg|Thomas;Christiansen|Asger Bay;Rasmussen|Hans;Holten|Jesper;Deichmann|Jacob;Ginnerup|Søren;Møller|Mogens".split(";")
r("u", "correct-source", "--ref-id", T, *[y for x in names for y in ("--contributor", x)])
for i, (sl, why) in enumerate((("visual-impairment-built-environment", "The whole guide is by the Danish association of the blind, for blind and partially sighted people."), ("protactile-tactile-wayfinding", "It says how tactile guide lines and warning fields are to be made and where they are to lie."), ("stair-ramp-threshold-biomechanics-accessibility", "It says how stairs, ramps, rails and step edges are to be made for people who see little or nothing.")), 303):
    r("s" + sl, "link-source-slug", "--ref-id", T, "--slug", sl, "--rationale", why, "--local-ref-id", f"DK-{i}")
r("tt", "record-translation", "--source-table", "evidence_sources", "--source-column", "pub_title", "--source-row-id", T, "--target-language", "EN", "--stage", "judgment", "--text", "Accessibility in nature and the built environment", "--translator-kind", "model", "--translator-name", "Claude, author instance of run 33")
r.end()
