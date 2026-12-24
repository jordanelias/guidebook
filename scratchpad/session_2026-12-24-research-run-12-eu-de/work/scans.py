"""Population grades, clause inventories (one clause a page) and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
from quotes import *
SEC = {SG: [(1, "Title and contents"), (8, "Introduction"), (9, "Chapter 1"), (18, "Chapter 2"), (23, "Chapter 3"), (29, "Chapter 4"), (61, "Chapter 5"), (86, "Chapter 6"), (94, "Chapter 7"), (102, "Chapter 8"), (108, "Chapter 9"), (116, "Composition of the Code Review Committee")],
 EU: [(1, "Deckblatt"), (2, "Artikel 1 bis 12"), (9, "Anhang, Inhaltsverzeichnis"), (12, "Anhang, Abschnitte 1 bis 3"), (17, "Anhang, 4.2.1 Infrastruktur"), (26, "Anhang, 4.2.2 Fahrzeuge"), (41, "Anhang, 4.3 bis 4.8"), (49, "Anhang, Abschnitt 5"), (56, "Anhang, Abschnitt 6"), (60, "Anhang, Abschnitt 7"), (68, "Anlagen A bis P")], HG: [(1, "Positionspapier")]}
NOTE = {SG: "Read whole, 116 pages, on 2026-12-24; this ends the keyword readings (scans 1, 45, 112 to 114, 125, 126, 135, 138) and settles the figures they had only skimmed. The drawings of pages 14, 15, 42 and 69 were looked at; the numbers of the other drawings were read in the text layer. Figures on children's fittings and nursing rooms (chapter 6) concern parents and children and are not recorded. Scales the project has no unit for (lux, kN, kg, counts, areas, shares) and measures with no parameter are named in a gap.",
 EU: "Read whole, 87 pages, on 2026-12-24, in the consolidated German text of 28 September 2023. The figures for trains (4.2.2, 5.3.2, Annexes F, G) were read and are not recorded: a train is not a building. Those for stations and for ramps and lifts that stand on platforms are. Named in a gap.",
 HG: "Read whole, 5 pages, on 2026-12-24. It gives no measure."}
PM = [(SG, p, "No study population: a code of the building authority of Singapore. Its review committee had members of the Disabled People's Association, the Handicaps Welfare Association, the Muscular Dystrophy Association, the Singapore Association of the Visually Handicapped, SPD and the Singapore Association of Occupational Therapists.", "PROXY", "Nobody was tested for this document.") for p in ("BLIND", "DEAF", "LMB", "ID")] + [
 (EU, p, "No study population: a regulation of the European Commission.", "PROXY", "Nobody was tested for this document.") for p in ("MOB", "BLIND", "DEAF", "LPA", "ID")] + [
 (HG, p, "No study population: three national associations of blind and partially sighted people and a university state their position.", "PROXY", n) for p, n in (("BLIND", "Written by associations of blind and partially sighted people; it reports no survey and does not name its writers."), ("DEAF", "Deaf people are named by the sense only; no organisation of theirs took part."), ("LMB", "Named among those affected; no organisation of theirs took part."), ("ID", "Named among those affected; no organisation of theirs took part."))]
if __name__ == "__main__":
    r = Run("scan_ids"); h = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
    for ref, pop, st, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
    for ref, k in F.items():
        C = [dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= p][-1], loc_paragraph=f"PDF p. {p}", clause_text=t) for p, t in RAW[ref].items() if len(re.sub(r"\W", "", t)) > 60]
        json.dump(C, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(C))
        r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", h(f"{R}/retrieval-log/{k}"), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
    r.end()
