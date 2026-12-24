"""Population grades, clause inventories (one clause a page) and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
import quotes
E, L, K = "REF-01028", "REF-01178", "REF-01179"
SEC = {E: [(1, "Preámbulo"), (4, "Cap. I"), (5, "Cap. II y III"), (6, "Cap. III y IV"), (8, "Cap. V"), (11, "Cap. V y VI"), (14, "Cap. VI a VIII"), (15, "Cap. VIII"), (19, "Cap. IX"), (20, "Cap. X y XI"), (21, "Cap. XI"), (25, "Art. 47 y apéndice")],
 L: [(1, "Front matter"), (7, "Part 1"), (9, "Part 2"), (12, "Part 3"), (13, "Part 4"), (15, "Part 5"), (16, "Part 6")],
 K: [(1, "Abstract"), (2, "Introduction"), (4, "Literature Review"), (5, "Methodology"), (7, "Results"), (15, "Table 1"), (16, "Discussion"), (21, "Implications and Recommendations"), (22, "Conclusion"), (23, "References")]}
NOTE = {E: "Read whole, 25 pages, on 2026-12-24; this ends the keyword readings (scans 11, 16, 49, 120 to 122) and settles the figures they had only skimmed. The text is the consolidation of 3 September 2026: articles 32 and 47 as printed lose their measures on 2 January 2027, and the wording in force until then stands beside them. The drawings named (figure 2) are not in the text. The scales the project has no unit for (angle, speed, area, load) are named in a gap.",
 L: "Read whole, 21 pages, drawings included (their measures stand in the text of the file). Version 1.3 of 15 November 2023. The edition of 2025 was compared by its preview draft: the same measures. Rules on termites, damp and loads are not about disabled people and have no rows.",
 K: "Read whole, 28 pages, in the accepted manuscript held by the university's repository; the journal's own version was not seen. It gives no measure: what the twelve said and what the authors conclude are recorded in words."}
PM = [(E, "BLIND", "No study population: a ministerial order.", "PROXY", "Nobody was tested for this document."),
 (E, "DEAF", "No study population: a ministerial order.", "PROXY", "Nobody was tested for this document."),
 (L, "MOB", "No study population: a building standard for homes, made from the Silver level of the Livable Housing Design Guidelines and changed after consultation.", "PROXY", "It names older people and people with mobility limitations as those it is for; nobody was tested for it."),
 (K, "MOB", "Twelve wheelchair users in Australia, eight in manual and four in powered wheelchairs, seven women and five men, all adults; seven use a catheter. Recruited by the Physical Disability Council of NSW and Spinal Cord Injuries Australia from their members.", "EXACT", "Few people, all members of two organisations; the disabilities behind their use of a wheelchair are not told.")]
if __name__ == "__main__":
    r = Run("scan_ids"); h = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
    for ref, pop, st, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
    for ref, k in quotes.F.items():
        f = f"{R}/retrieval-log/{k}-full-text.txt"
        C = [dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= p][-1], loc_paragraph=f"PDF p. {p}", clause_text=t) for p, t in quotes.P[ref].items() if len(re.sub(r"\W", "", t)) > 60]
        json.dump(C, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(C))
        r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", h(f), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
    r.end()
