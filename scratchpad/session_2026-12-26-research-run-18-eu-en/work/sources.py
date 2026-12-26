"""The two admissions of this run: the European Concept (search s8) and the federation's page (candidate 725). Resumable: source_ids.json."""
from lib import *
r = Run("source_ids"); JM, AC = "jurisdiction-matrix-accessibility-standards", "acoustics-speech-intelligibility-disability"
ex = json.load(open(W + "/search_ids.json"))
C = ["--url-accessed", "2026-12-26", "--verification-status", "VERIFIED", "--verification-method", "direct-render", "--lang-detected", "EN", "--lang-detection-method", "native_title_verified", "--metadata-quality", "GREY", "--jurisdiction", "EU"]
c = r("C", "add-source", *C, "--evidence-type", "national_fw", "--source-type", "guideline", "--year", 1996, "--title", "European Concept for Accessibility", "--author", "corp|Central Coordinating Commission for the Promotion of Accessibility (CCPT)", "--author", "Wijk|Maarten", "--pages", 24, "--url", "https://www.independentliving.org/docs3/eca96.pdf", "--slug", JM, "--local-ref-id", "EU-301")
e = r("F", "add-source", *C, "--evidence-type", "standard_eb", "--scope", "national", "--source-type", "commentary", "--year", 2024, "--title", "EU standard for hearing access in the built environment", "--author", "corp|European Federation of Hard of Hearing People (EFHOH)", "--url", "https://efhoh.org/?p=5491", "--slug", AC, "--local-ref-id", "EU-302")
if c:
    a = ex["s8"]
    k = r("cC", "add-candidate", "--exec-id", a["exec_id"], "--found-under-slug", JM, "--suggested-slug", JM, "--disposition", "PENDING-VERIFICATION", "--title", "European Concept for Accessibility (CCPT, March 1996)", "--locator", "https://www.independentliving.org/docs3/eca96.pdf", "--locator-status", "RESOLVED", "--tier-guess", 5, "--notes", "Listed first by the search; fetched and read whole, 24 pages, drawings included.", "--surfaced-in", a["art"], "--surfaced-quote", "https://www.independentliving.org/docs3/eca96.pdf")
    if k: r("cCr", "resolve-candidate", "--candidate-id", k["candidate_id"], "--disposition", "ADMITTED", "--redescription", "Read whole, 24 pages with nine pages of drawings, on 2026-12-26.", "--admitted-ref-id", c["ref_id"]); r("cCl", "link-admission", "--exec-id", a["exec_id"], "--ref-id", c["ref_id"], "--reason", "Listed first by this search.")
if e:
    r("cF", "resolve-candidate", "--candidate-id", 725, "--disposition", "ADMITTED", "--redescription", "Read whole on 2026-12-26: a page of 14 March 2024 by the federation of hard-of-hearing people on what EN 17210:2021 asks for listening systems, acoustics, alarms and light.", "--admitted-ref-id", e["ref_id"])
    r("cFl", "link-admission", "--exec-id", 552, "--ref-id", e["ref_id"], "--reason", "The lead was staged by this search and read and admitted in a later run.")
r.end(); print(c, e)
