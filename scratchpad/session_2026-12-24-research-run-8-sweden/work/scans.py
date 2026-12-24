"""Population grades, clause inventories (one clause a page) and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
import quotes
A, C, F = "REF-00992", "REF-01172", "REF-01173"
SEC = {A: [(1, "Title pages"), (3, "Contents"), (7, "Use of guidance"), (10, "The Requirements"), (13, "0"), (18, "1"), (26, "2"), (31, "3"), (40, "4"), (49, "5"), (62, "Standards referred to"), (63, "Other publications referred to"), (65, "Index")],
 C: [(1, "Title page"), (2, "Sammanfattning"), (3, "Innehållsförteckning"), (4, "1"), (6, "2"), (10, "3"), (12, "Bilaga 1"), (15, "Bilaga 2")],
 F: [(1, "Sammanfattning"), (3, "Vems intressen företräder utredningen?"), (6, "Förutsägbarheten"), (8, "Certifierade sakkunniga"), (9, "Allmänna och enskilda intressen"), (12, "Uppfyller de föreslagna nya föreskrifterna"), (15, "Genomgång av föreskriftsförslagen"), (24, "Planlösningar"), (33, "Kontaktuppgifter")]}
CUT = {(C, 1): "Kontakt:", (F, 33): "Kontaktuppgifter:"}
NOTE = {A: "Read whole, 74 pages; this ends the keyword reading of scans 6 and 8 and settles the figures they had only skimmed. The diagrams were read on page renders: 2, 4, 7, 9, 10, 11, 16 to 26. Diagrams 1, 3, 5, 6 and 13 to 15 carry nothing the text does not say, by their captions, and were not looked at. Stairs, ramps and glazing inside the building are referred to Approved Document K, which this file does not hold; single-sex toilets to Approved Document T. The number of wheelchair spaces, of accessible bedrooms and of toilets is a count, not a measure, and has no rows.",
 C: "Read whole, 16 pages, both annexes included. The document has no figure or photograph with data. The policy it quotes in annex 2 is an extract; the whole was not found in this run.",
 F: "Read whole, 33 pages. Two photographs of a toilet seat that turns (p. 13) are the maker's own; the drawn flats of the inquiry are described, not shown. The pages on rents, profits and the preliminary ruling board concern money or procedure and have no rows. Most least sizes are those of the Swedish housing standard SS 91 42 21, which the federation defends and which is not held; the rows say so. The writers' addresses on p. 33 are left out of the clauses."}
PM = [(A, "MOB", "No study population: a government document. It says that its recommendations rest on those of BS 8300, which were drawn from user trials and desk studies commissioned in 1997 and 2001.", "PROXY", "The trials are another document's and are not described here."),
 (A, "BLIND", "No study population: a government document resting on BS 8300 and, for contrast, on guidance of the University of Reading.", "PROXY", "Nobody was tested for this document."),
 (A, "DEAF", "No study population: a government document resting on BS 8300.", "PROXY", "Nobody was tested for this document."),
 (C, "BLIND", "Members of 23 local groups and districts of the Swedish association of the visually impaired, who looked at 318 street crossings in at least 24 municipalities, all in the southern half of the country, in autumn 2014.", "PARTIAL", "The people who did the survey belong to the group, but the report does not say how many they were or what each could see; what was recorded is how crossings are built, not how anyone fared on them."),
 (F, "MOB", "No study population. A federation whose members are citizens with disabilities, writing after consulting members who are accessibility experts; it speaks for people who use wheelchairs and rollators.", "PROXY", "Experience and expertise of the writers, no count and no trial.")]
if __name__ == "__main__":
    r = Run("scan_ids"); cl = quotes.n; h = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
    for ref, pop, st, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
    for ref, k in quotes.F.items():
        f = f"{R}/retrieval-log/{k}-full-text.txt"
        L = [dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= p][-1], loc_paragraph=f"PDF p. {p}", clause_text=(t.split(CUT[ref, p])[0].strip() if (ref, p) in CUT else t)) for p, t in quotes.P[ref].items() if len(re.sub(r"\W", "", t)) > 60]
        json.dump(L, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(L))
        r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", h(f), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
    r.end()
