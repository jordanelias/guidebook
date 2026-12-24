"""Population grades, clause inventories (one clause a page) and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
D = f"{R}/retrieval-log/{S}/"; cl = lambda s: re.sub(r"\s+", " ", s.replace("\u00ad", "")).strip()
F = {"REF-01139": "ecf9d5598a07a766", "REF-01140": "28320bc5294a8658", "REF-01141": "1ebc0e5b82c20e94"}
SEC = {"REF-01139": [(1,"Introduction"),(3,"Glossaire"),(9,"Fiche 1"),(14,"Fiche 2"),(19,"Fiche 3"),(24,"Fiche 4"),(29,"Fiche 5"),(35,"Fiche 6"),(40,"Fiche 7"),(45,"Fiche 8"),(50,"Références")],
 "REF-01140": [(1,"Titre, équipe et résumé"),(4,"Table des matières"),(6,"Préface et introduction"),(7,"1"),(13,"2"),(22,"3"),(43,"4"),(49,"5"),(50,"Références"),(57,"Annexe 1")], "REF-01141": [(1,"Document")]}
NOTE = {"REF-01139": "Read whole, 52 pages, of which some are blank; the drawings of sheets 1 to 6 were looked at on page renders. Every figure on a held quantity was recorded. Ratios of letterforms, the slope of a reading panel, sizes of a light signal and of a glazed panel, the distance of a stair from a route and barriers during repairs have no parameter; they are in a gap.",
 "REF-01140": "Read whole, 59 pages. It states no dimension, level or limit. What concerns services, money and relations with others states nothing on a building and was not recorded. The review of 40 studies in chapter 2 reports other authors; its statements were read and left to those studies.",
 "REF-01141": "Read whole, 2 pages. It states no dimension."}
r = Run("scan_ids")
PM = [("REF-01139", "BLIND", "None: criteria drawn from North American and European literature by two orientation and mobility specialists and a design consultant, and reviewed by a working group with one representative of users, from the association of blind and partially sighted people of Montreal, and specialists from rehabilitation centres.", None, "PROXY", "A specialists' guide for the group served. Nobody was tested, and which criteria the users' representative changed is not told."),
 ("REF-01140", "AUT", "42 autistic adults, all French-speaking and living in Quebec, aged 21 to 60, most of them women, late diagnosed and university-educated, living on their own or with little support; two autistic people were members of the research team.", 42, "EXACT", "The study population is the population served. The report says that autistic people with an intellectual disability or living in group homes are missing."),
 ("REF-01141", "ALL", "None: a practice paper of the national association of occupational therapists.", None, "PROXY", "Professional guidance without participants. It says that therapists with lived experience and expertise helped to write it, and names none of them.")]
for ref, pop, st, n, g, m in PM: r(f"pm {ref}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, *(["--sample-size", n] if n else []), "--match-grade", g, "--mismatch-note", m)
for ref, f in F.items():
    t = open(D + f + "-full-text.txt", encoding="utf8").read(); p = re.split(r"\[PDF page (\d+) of \d+\]\n", t)[1:]
    L = [dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= int(p[i])][-1], loc_paragraph=f"PDF p. {p[i]}", clause_text=cl(p[i + 1])) for i in range(0, len(p), 2) if len(re.sub(r"\W", "", p[i + 1])) > 10]
    json.dump(L, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0)
    r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(open(D + f + "-full-text.txt", "rb").read()).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
r.end()
