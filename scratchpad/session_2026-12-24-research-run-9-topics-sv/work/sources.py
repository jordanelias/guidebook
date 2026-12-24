"""The two admissions of this run: candidate, source, links, lead leftovers. Resumable: source_ids.json."""
from lib import *
r = Run("source_ids"); ex = json.load(open(W + "/search_ids.json"))
GE, AC = "accessible-circulation-geometry", "acoustics-speech-intelligibility-disability"
C = ["--url-accessed", "2026-12-24", "--verification-status", "VERIFIED", "--verification-method", "direct-render", "--lang-detected", "SV", "--lang-detection-method", "native_title_verified", "--metadata-quality", "AUTHOR-TITLE-ONLY", "--jurisdiction", "SWE", "--scope", "intrinsic"]
HU = "https://www.kristinehamn.se/contentassets/3d30cab0cc164cbc8c2153edb04f2d71/dorrbredd.pdf"
MU = "https://spsm.se/globalassets/funktionsnedsattning/dov-eller-nedsatt-horsel/ljudmiljo/minska-bullret.pdf"
m = r("M", "add-source", *C, "--evidence-type", "grey", "--source-type", "report", "--year", 2012, "--title", "Minska bullret! Hur man skapar en god ljudmiljö anpassad för barn med hörselnedsättning", "--author", "Wallsten|Lena-Marie", "--author", "Scheutz|Anna-Karin", "--author", "Holmberg|Sören", "--pages", 14, "--url", MU, "--slug", AC, "--local-ref-id", "SE-09", "--grey-reason", "Report by two special educators and a hearing engineer of a public hearing clinic on their own rooms; no review by anyone outside is stated.")
h = r("H", "add-source", *C, "--evidence-type", "national_fw", "--source-type", "guideline", "--year", 2018, "--title", "Tillgängliga dörrar - Handisams fördjupningsblad", "--author", "corp|Handisam", "--institution", "Handisam", "--pages", 6, "--url", HU, "--slug", GE, "--local-ref-id", "SE-09")
for k, src, s, slug, ti, u, t, red in (("H", h, "s2", GE, "Tillgängliga dörrar, Handisams fördjupningsblad", HU, 5, "Sheet of six pages of the national agency for disability policy on the width of doors and the floor a wheelchair user needs to open, pass and close them. Undated; a copy scanned by a municipality in 2018. Read whole, drawings included."),
 ("M", m, "s6", AC, "Minska bullret! (Hörselhabiliteringen barn och ungdom, Stockholm, 2012)", MU, 3, "Report of a hearing clinic for children in Stockholm on how three of its rooms were made less noisy, with its own measurements before and after. Read whole.")):
    if not src: continue
    c = r(k + ".c", "add-candidate", "--exec-id", ex[s]["exec_id"], "--found-under-slug", slug, "--disposition", "PENDING-VERIFICATION", "--suggested-slug", slug, "--title", ti, "--locator", u, "--locator-status", "RESOLVED", "--tier-guess", t, "--notes", "Retrieved.", "--surfaced-in", ex[s]["art"], "--surfaced-quote", u)
    if c:
        r(k + ".r", "resolve-candidate", "--candidate-id", c["candidate_id"], "--disposition", "ADMITTED", "--admitted-ref-id", src["ref_id"], "--redescription", red)
        r(k + ".l", "link-admission", "--exec-id", ex[s]["exec_id"], "--ref-id", src["ref_id"], "--reason", "This search listed the document; it was retrieved, read whole and admitted in the same session.")
if h:
    import hand
    hand.hand("add-source-undated", "evidence_sources", "ref_id", h["ref_id"], "pub_year", None, "The sheet carries no year. add-source demands one, so it was given the year of the scan (2018) and emptied here; a year the source does not state is not written.")
r.end(); print({k: (v.get("ref_id"), v.get("candidate_id")) for k, v in r.d.items()})
