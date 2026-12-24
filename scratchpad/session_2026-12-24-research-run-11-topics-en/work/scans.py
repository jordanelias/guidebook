"""Population grades, clause inventories (one clause a page) and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
from quotes import *
SEC = {KR: [(1, "제1호"), (2, "제4호"), (3, "제4호 내지 제6호"), (4, "제6호 및 제7호"), (5, "제7호"), (6, "제7호 및 제8호"), (7, "제8호 및 제9호"), (8, "제9호 및 제10호"), (9, "제10호 내지 제12호"), (10, "제12호 및 제13호"), (11, "제13호"), (15, "제14호 및 제15호"), (16, "제15호 및 제16호"), (17, "제16호 내지 제18호"), (18, "제18호 내지 제20호"), (19, "제20호 및 제21호"), (20, "제22호"), (21, "제27호 내지 제29호"), (22, "비고")],
 BA: [(1, "Context"), (2, "Section A and Section B, 4"), (3, "Section B, 4 and 5, Appendix")],
 HE: [(1, "Cover pages"), (4, "Abstract"), (5, "Introduction"), (6, "Methods and materials"), (11, "Results"), (12, "Discussion"), (15, "Conclusions"), (16, "References"), (19, "Table I"), (20, "Table II"), (21, "Table III"), (23, "Table IV"), (25, "Table V"), (27, "Figures 1 to 3")]}
NOTE = {KR: "Read whole, 22 pages, on 2026-12-24; this ends the keyword readings (scans 12, 14, 17, 42, 116 to 118, 127, 128) and settles the figures they had only skimmed. The ministry's law service gives the same file, byte for byte, as Annex 1 of the rule in force since 2 July 2026 (Ordinance 1166 of 1 April 2026); the annex itself was last changed on 11 December 2023. The note at its end makes every item worded 'may' a recommendation; the rows say so. The drawings it refers to are not in the text. Scales the project has no unit for (angle, light, speed, girth, counts) are named in a gap.",
 BA: "Read whole, 3 pages, on 2026-12-24. The audit tool it links to was not opened.",
 HE: "Read whole, 29 pages, on 2026-12-24, in the accepted manuscript; the journal's own version was not seen. The counts of figures 1 to 3 (pp. 27 to 29) stand only in the drawings, which were looked at as pictures."}
PM = [(KR, p, "No study population: a ministerial rule.", "PROXY", "Nobody was tested for this document.") for p in ("MOB", "BLIND", "DEAF", "LMB", "LPA")] + [
 (BA, "DEAF", "No study population: drawn up from a survey and consultation of teachers of deaf children, educational audiologists, acousticians and others.", "PROXY", "Written about deaf children and young people; none was tested, and deaf people are not named among those consulted."),
 (HE, "MOB", "Thirty people aged 60 to 93 in Denmark, all with limited movement of spine or legs: ten using a manual or powered wheelchair, ten a rollator, ten no aid; 21 women, 9 men; able to think and remember well, no severe loss of sight or hearing.", "PARTIAL", "Older people only, few, and chosen on purpose; the paper does not say how many wheelchairs were powered.")]
if __name__ == "__main__":
    r = Run("scan_ids"); h = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
    for ref, pop, st, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
    for ref, k in F.items():
        C = [dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= p][-1], loc_paragraph=f"PDF p. {p}", clause_text=t) for p, t in P[ref].items() if len(re.sub(r"\W", "", t)) > 60]
        json.dump(C, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(C))
        r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", h(f"{R}/retrieval-log/{k}"), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
    r.end()
