"""Two admissions. Resumable: source_ids.json."""
from lib import *
r = Run("source_ids"); ex = json.load(open(W + "/search_ids.json")); A = "jurisdiction-matrix-accessibility-standards"; WHO = "Claude, author instance of run 33"
C = ["--url-accessed", "2026-12-26", "--verification-status", "VERIFIED", "--metadata-quality", "COMPLETE", "--jurisdiction", "DNK", "--slug", A]
UT = "https://blind.dk/tibs/tilgaengelighed-i-natur-og-bebyggede-miljoe/"; UL = "https://vbn.aau.dk/ws/files/295223969/SHTI229_0296.pdf"
TT = "Tilgængelighed i natur og bebyggede miljø"; TL = "Standard Lavatories for Wheeled Mobility Device Users"
t = r("T", "add-source", *C, "--verification-method", "direct-render", "--lang-detected", "DA", "--lang-detection-method", "native_title_verified", "--doi-resolution-outcome", "NO-MATCH", "--evidence-type", "standard_eb", "--scope", "national", "--source-type", "guideline", "--year", 2021, "--title", TT, "--book-title", "TiBS: Tilgængelighed for blinde og svagsynede", "--author", "corp|Dansk Blindesamfund", "--publisher", "Dansk Blindesamfund", "--url", UT, "--local-ref-id", "DK-301")
l = r("L", "add-source", *C, "--verification-method", "tool", "--verified-by-tool", "crossref", "--lang-detected", "EN", "--lang-detection-method", "native_title_verified", "--doi-resolution-outcome", "RESOLVED", "--evidence-type", "grey", "--source-type", "conference_paper", "--grey-flag", 1, "--grey-reason", "A conference paper that does not say it was reviewed by others", "--year", 2016, "--title", TL, "--author", "Ahosseini|Alborz", "--doi", "10.3233/978-1-61499-684-2-296", "--pages", "296-298", "--publisher", "IOS Press", "--url", UL, "--local-ref-id", "DK-302")
r.end(); print(t and t.get("ref_id"), l and l.get("ref_id"))
