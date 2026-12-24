"""The two admissions of this run: the candidate each search surfaced, the source, the link between them, its full text. Resumable: source_ids.json."""
from lib import *
r = Run("source_ids"); ex = json.load(open(W + "/search_ids.json"))
C = ["--url-accessed", "2026-12-24", "--verification-status", "VERIFIED", "--verification-method", "direct-render", "--lang-detected", "SV", "--lang-detection-method", "native_title_verified", "--metadata-quality", "AUTHOR-TITLE-ONLY", "--jurisdiction", "SWE", "--evidence-type", "standard_eb", "--scope", "national"]
FU = "https://www.regeringen.se/contentassets/a1c8dc33b2a34db5aa56a88c1622d24f/forbundet-for-delaktighet-och-jamlikhet.pdf"
SU = "https://www.srf.nu/media/nbqlvs0w/inventering-av-overgangsstallen-2014_januari-2015.pdf"
def cand(k, s, found, slug, title, url, note): return r(k, "add-candidate", "--exec-id", ex[s]["exec_id"], "--found-under-slug", found, "--disposition", "PENDING-VERIFICATION", "--suggested-slug", slug, "--title", title, "--locator", url, "--locator-status", "RESOLVED", "--tier-guess", 2, "--notes", note, "--surfaced-in", ex[s]["art"], "--surfaced-quote", url)
V, B = "visitability-residential-accessibility-minimum-standards", "visual-impairment-built-environment"
cf = cand("cF", "s1", "accessible-circulation-geometry", V, "Remissvar gällande Modernare byggregler, SOU 2019:68 (Förbundet FÖR delaktighet och jämlikhet, 2020)", FU, "Hearing answer of 33 pages of a federation of disabled people to a proposal to thin out the building rules for dwellings. Retrieved.")
cs = cand("cS", "s2", B, B, "Inventering av övergångsställen (Synskadades Riksförbund, 2015)", SU, "The association's own survey of 318 street crossings, with its requirements. Retrieved.")
f = r("F", "add-source", *C, "--source-type", "letter", "--year", 2020, "--title", "REMISSVAR gällande ”Modernare byggregler – förutsägbart, flexibelt och förenklat, SOU2019:68", "--author", "corp|Förbundet FÖR delaktighet och jämlikhet", "--institution", "Förbundet FÖR delaktighet och jämlikhet", "--pages", 33, "--url", FU, "--slug", V, "--local-ref-id", "SE-01")
s = r("S", "add-source", *C, "--source-type", "report", "--year", 2015, "--title", "Inventering av övergångsställen Rapport om SRF:s undersökning av 318 övergångsställen 2014", *[y for a in ("Ståhl|Mikael", "Kjöller|Jeanet", "Bäcke|Bengt", "Pettersson|Jimmy") for y in ("--author", a)], "--institution", "Synskadades Riksförbund (SRF)", "--pages", 16, "--url", SU, "--slug", B, "--local-ref-id", "SE-01")
RD = {"F": "Answer of 2020 to the government, by a federation whose members are citizens with disabilities, drawn up with members who are accessibility experts. It sets the least sizes of the Swedish housing standard beside those proposed and goes through eight drawn flats bed by bed and cupboard by cupboard. Read whole.", "S": "In autumn 2014, 23 local groups and districts of the association looked at 318 crossings in at least 24 municipalities against the association's own requirements. The report itself warns that several questions could be read in more than one way. Read whole."}
for k, c, x, src in (("F", cf, "s1", f), ("S", cs, "s2", s)):
    if c and src:
        ref = src["ref_id"]
        r(k + ".r", "resolve-candidate", "--candidate-id", c["candidate_id"], "--disposition", "ADMITTED", "--admitted-ref-id", ref, "--redescription", RD[k])
        r(k + ".l", "link-admission", "--exec-id", ex[x]["exec_id"], "--ref-id", ref, "--reason", "This search listed the document; it was retrieved, read whole and admitted in the same session.")
r.end(); print({k: (v.get("ref_id"), v.get("candidate_id")) for k, v in r.d.items()})
