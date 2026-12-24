"""Population grades, clause inventories (one clause a page; REF-01106 by section) and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
import quotes
A, G, T = "REF-01106", "REF-01161", "REF-01162"
SEC = {G: [(1, "Title page"), (2, "Forord"), (5, "Sammendrag"), (11, "1"), (12, "2"), (23, "3.1"), (35, "3.2"), (49, "3.3"), (61, "4"), (71, "5"), (72, "7"), (73, "Vedlegg A"), (78, "Vedlegg B"), (87, "Vedlegg C"), (98, "Vedlegg D"), (103, "Vedlegg E"), (110, "Vedlegg F"), (111, "Om laboratoriet")],
 T: [(1, "Title page"), (3, "Forord"), (5, "Sammendrag"), (9, "Summary"), (13, "1"), (16, "2"), (18, "3"), (23, "4"), (27, "5"), (37, "6"), (38, "7"), (43, "Referanser"), (47, "Om TØI")]}
NOTE = {G: "Read whole, 111 pages, tables of appendices B to F included. The charts of chapter 3 were not looked at on page renders: their data stand in tables B-8 to D-5. Two tables of the report disagree with each other and with table D-4; see the gap. Appendices E and F list the rules of European and Nordic countries as they stood in 2013 and 2014, second hand; no figure was taken from them, and the rules are named as leads.",
 T: "Read whole, 48 pages; the charts of chapters 4 and 5 were looked at on page renders and repeat the text or break it down by degree of hearing loss; page 47 has no text layer and is a back page. Answers on face masks, digital meetings, television and willingness to pay concern no building or are economics, and have no rows.",
 A: "Read whole from the XML of the article, tables 1 to 7 and the reference list included; this ends the partial readings 157 and 159. The figures were not looked at: figure 2 is the plan of the hospital, figure 7 the blurred photograph."}
PM = [(G, "MOB", "38 tests of turning, 45 of a door and 21 of a ramp in Norway in 2014. Whoever drove their own wheelchair or rollator was a disabled person living at home; the chairs pushed or steered by an attendant were driven by laboratory staff with staff without disabilities seated in them. Two powered types were lent to experienced wheelchair users who did not own one. No powered chair was tested on the long ramp.", "PARTIAL", "Disabled people using their own devices, but few of each kind (two of some), only people able to live at home and to work a door by hand, and no disabled person among those tested with an attendant."),
 (T, "DEAF", "307 members of the association of hard-of-hearing people in Norway who answered of 10,000 asked, mean age 67, nearly all with hearing aids, and two women interviewed; for some answers 702 residents mostly of blocks of flats, 113 with a hearing loss.", "PARTIAL", "Hard-of-hearing people who hear with aids; Deaf people who sign are not described. The report itself says that so few answered that the result need not be representative."),
 (A, "BLIND", "Twelve doctors and interns with a visual impairment, aged 21 to 37, at one massage hospital in Beijing; seven walked every route. Eighteen were interviewed before.", "PARTIAL", "Blind and low-vision people, but few, young, educated, and in a building most of them know well.")]
if __name__ == "__main__":
    r = Run("scan_ids"); cl = quotes.n; h = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
    for ref, pop, st, g, m in PM: r(f"pm {ref}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
    for ref, k in quotes.F.items():
        f = f"{R}/retrieval-log/{S}/{k}-full-text.txt"
        if ref == A:
            x = open(f, encoding="utf8").read(); hd = [m for m in re.finditer(r"^(\d(?:\.\d){0,2})\. [A-Z].*$|^References$|^Figure 1 .*$", x, re.M)]
            L = [dict(locator_scheme="section", loc_section=(m[1] or m[0][:10]), clause_text=cl(x[m.start(): (hd[i + 1].start() if i + 1 < len(hd) else len(x))])) for i, m in enumerate(hd)]
            L = [dict(locator_scheme="section", loc_section="Abstract", clause_text=cl(x[:hd[0].start()]))] + L
        else: L = [dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= p][-1], loc_paragraph=f"PDF p. {p}", clause_text=t) for p, t in quotes.P[ref].items() if len(re.sub(r"\W", "", t)) > 10]
        json.dump(L, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(L))
        r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", h(f), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
    r.end()
