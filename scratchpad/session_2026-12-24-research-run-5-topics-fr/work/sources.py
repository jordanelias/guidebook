"""The two admissions of this run and the credits of the co-creation. Resumable: source_ids.json."""
from lib import *
r = Run("source_ids"); C = ["--url-accessed", "2026-12-24", "--verification-status", "VERIFIED", "--verification-method", "direct-render", "--lang-detected", "FR", "--lang-detection-method", "native_title_verified", "--metadata-quality", "AUTHOR-TITLE-ONLY"]
A = None  # held already as REF-01060; its credits are added below
B = r("B", "add-source", *C, "--jurisdiction", "FRA", "--source-type", "guideline", "--evidence-type", "standard_eb", "--scope", "national", "--year", 2023, "--title", "Memento - Construction Maison Individuelle pour personne à mobilité réduite", "--author", "corp|APF France handicap 31 - Groupe accessibilité", "--institution", "APF France handicap 31", "--pages", 20, "--url", "https://haute-garonne.apf-francehandicap.org/sites/default/files/documents/M%C3%A9mento%20construction%20maison%20individuelle%20pour%20PSH_0.pdf", "--slug", "accessible-circulation-geometry", "--local-ref-id", "FR-02")
r.end(); print(A, B)
con = lambda *n: [y for x in n for y in ("--contributor", x)]
r("Ac", "correct-source", "--ref-id", "REF-01060", *con("corp|Inclusive Design Research Centre", "corp|Fondation Rick Hansen", "corp|Centre Paul Menton"))
r.end()
