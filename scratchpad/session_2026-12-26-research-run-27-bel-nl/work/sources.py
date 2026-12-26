"""Two admissions, each through the search that listed it. Resumable: source_ids.json."""
from lib import *
r = Run("source_ids"); ex = json.load(open(W + "/search_ids.json")); J = "jurisdiction-matrix-accessibility-standards"
C = ["--url-accessed", "2026-12-26", "--verification-status", "VERIFIED", "--verification-method", "direct-render", "--lang-detected", "NL", "--lang-detection-method", "native_title_verified", "--jurisdiction", "BEL", "--evidence-type", "national_fw", "--source-type", "guideline", "--slug", J]
UH = "https://admin.be.brussels/sites/default/files/2025-12/2025_r%C3%A9f%C3%A9rentiel-logement-adapt%C3%A9_BAT_NL_OK_0.pdf"; UC = "https://assets.vlaanderen.be/image/upload/v1717076048/Normenfiche_Changing_Places_compact_mrt23_i6jg8x.pdf"
TH = "Gemeenschappelijk referentiekader voor aangepaste en aanpasbare woningen in het Brussels Hoofdstedelijk Gewest"; TC = "Expertisefiche changing places: compacte versie. Sanitaire ruimte voor liggende verzorging"
h = r("H", "add-source", *C, "--metadata-quality", "COMPLETE", "--year", 2025, "--title", TH, "--author", "Martin|Julie", "--author", "Herman|Stéphanie", "--publisher", "Brussel Huisvesting", "--pages", 88, "--url", UH, "--local-ref-id", "BE-301")
c = r("C", "add-source", *C, "--metadata-quality", "COMPLETE", "--year", 2025, "--title", TC, "--author", "corp|Toegankelijk Vlaanderen", "--pages", 7, "--url", UC, "--local-ref-id", "BE-302")
NH = "Read whole on 2026-12-26: the common frame of reference of the Brussels region for homes for people who use a wheelchair all the time, and for homes that can be made so later. Written by two staff of AccessAndGo-ABP, read by two other associations, approved by three public housing bodies; four wheelchair users are named as its group of users, without a word on what they did."
NC = "Read whole on 2026-12-26: advice of Inter, the Flemish agency for accessibility, on a toilet room with an adult changing bench and a hoist. It binds nobody and names no study and no user who was asked."
for z, k, t, u, n in ((h, "H", TH, UH, NH), (c, "C", TC, UC, NC)):
    if not z: continue
    e = ex["a5"]
    d = r("k" + k, "add-candidate", "--exec-id", e["exec_id"], "--found-under-slug", J, "--suggested-slug", J, "--disposition", "ADMITTED", "--title", t, "--locator", u, "--locator-status", "RESOLVED", "--tier-guess", 5, "--notes", n, "--surfaced-in", e["art"], "--surfaced-quote", u)
    if d: r("c" + k, "resolve-candidate", "--candidate-id", d["candidate_id"], "--disposition", "ADMITTED", "--redescription", n, "--admitted-ref-id", z["ref_id"]); r("l" + k, "link-admission", "--exec-id", e["exec_id"], "--ref-id", z["ref_id"], "--reason", "This search listed it; it was fetched, read and admitted in the same run.")
if h:
    r("uH", "correct-source", "--ref-id", h["ref_id"], *[y for x in ("Bistuer|Henri", "Ngoyagoye|Imelda", "Desimpel|Sonja", "Van Walleghem|Paul") for y in ("--contributor", x)])
r("lD", "link-source-slug", "--ref-id", "REF-00995", "--slug", J, "--rationale", "The accessibility rule of the Flemish region for all buildings open to the public, read whole.", "--local-ref-id", "BE-303")
r("bX", "amend-source", "--ref-id", "REF-01002", "--field", "processing_blocked_reason", "--replacement", "no-full-text", "--reason", "The article has no DOI and its text could not be had by seven routes in September 2026 (GAP-026); its record page at TRID was asked again on 2026-12-26 and gave no answer. Its two figures stay as skimmed from the abstract.")
r.end(); print(h and h.get("ref_id"), c and c.get("ref_id"))
