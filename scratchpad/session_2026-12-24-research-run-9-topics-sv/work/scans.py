"""Population grades, clause inventories (one clause a page) and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
import quotes
A, H, M = "REF-00987", "REF-01176", "REF-01175"
SEC = {A: [(1, "Title pages"), (7, "28 CFR 35.151"), (19, "28 CFR 36 subpart D"), (35, "Contents"), (41, "1"), (54, "2"), (108, "3"), (121, "4"), (153, "5"), (163, "6"), (190, "7"), (206, "8"), (223, "9"), (228, "10"), (257, "Index and list of figures")],
 H: [(1, "Dörrbredd och entreér"), (2, "Manöverutrymme för person i rullstol"), (3, "Ytan som behövs för att ÖPPNA dörren"), (4, "Ytan som behövs för att PASSERA dörren"), (5, "Ytan som behövs vid ett MANÖVERDON"), (6, "Ytan som behövs vid exempelvis entredörrar")],
 M: [(1, "Titelsida"), (2, "Innehållsförteckning"), (3, "1 Inledning"), (4, "3 Genomförande"), (5, "4 Resultat"), (9, "4.10 Ljus"), (11, "Bilaga 1"), (12, "Bilaga 2"), (14, "Litteraturförteckning")]}
NOTE = {A: "Read whole, 279 pages, chapters 1 to 10, the regulations printed before them and the index; this ends the keyword readings of scans 7, 9, 22, 106 to 109, 115, 123, 124, 134 and 137 and settles the figures they had only skimmed. The figures of the document are drawings with no text layer and were not looked at: by 104.3 they are for information only, and the clause beside each gives its measures. Counts and percentages of how many elements must comply are not measures and have no rows. Standards it takes in by reference (ANSI A156, ASME A17.1 and A18.1, NFPA 72, ASTM, the International Building Code) are not held.",
 H: "Read whole, 6 pages. The drawings of figures 4 to 8 were read on page renders; two of the three examples of figure 5 and the measures of figures 6 and 8 stand only there. A figure 15 is named on p. 2 and is not in this file: the sheet is part of a longer guide. No year is printed.",
 M: "Read whole, 14 pages. Annex 1 lists shops and prices and has no rows; the photographs show furniture. Figures it takes from Swedish standards and from a book are recorded as reported."}
PM = [(A, "MOB", "No study population: a federal rule. It says that its measures rest on adult dimensions and anthropometrics (section 102) and names no study.", "PROXY", "Nobody was tested for this document."),
 (A, "BLIND", "No study population: a federal rule.", "PROXY", "Nobody was tested for this document."),
 (A, "DEAF", "No study population: a federal rule.", "PROXY", "Nobody was tested for this document."),
 (H, "MOB", "No study population: guidance of the national agency for disability policy, drawn for a person in a wheelchair of 0.7 by 1.3 metres.", "PROXY", "It names no trial and no users who were asked."),
 (M, "DEAF", "No people studied: three rooms of a hearing clinic for children and young people in Stockholm, measured before and after changes by two special educators and a hearing engineer who work there.", "PROXY", "The rooms serve children with hearing loss, but how the children heard in them was not tested.")]
if __name__ == "__main__":
    r = Run("scan_ids"); h = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
    for ref, pop, st, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
    for ref, k in quotes.F.items():
        f = f"{R}/retrieval-log/{k}-full-text.txt"
        L = [dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= p][-1], loc_paragraph=f"PDF p. {p}", clause_text=t) for p, t in quotes.P[ref].items() if len(re.sub(r"\W", "", t)) > 60]
        json.dump(L, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(L))
        r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", h(f), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
    r.end()
