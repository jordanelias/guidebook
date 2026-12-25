"""Population grades, clause inventories (one clause a page) and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
from quotes import *
SEC = {DA: [(1, "Front matter"), (3, "0 Forord"), (5, "1 Indledning og læsevejledning"), (10, "2 Universelt design og brugerbehov"), (20, "3 Anvisninger om udformning"), (60, "4 Tilgængelighedsrevision"), (77, "5 Aftaler"), (79, "6 Ordforklaring"), (81, "7 Litteraturhenvisning"), (82, "8 Tjeklister"), (103, "9 Skabelon for tilgængelighedsrevision")],
 VO: [(1, "Front matter"), (8, "Introduction"), (11, "La vision de la personne âgée"), (20, "L’influence de l’architecture"), (24, "La lumière et son contrôle"), (36, "Couleur et contraste"), (42, "Visibilité et orientation"), (52, "Lisibilité et signalétique"), (62, "Références")],
 ES: [(1, "I à IV"), (2, "IV et V"), (3, "V à VII"), (4, "VIII. Besoin d’harmoniser les escaliers"), (5, "VIII. Préconisations CFPSAA")]}
NOTE = {DA: "Read whole, 108 pages, on 2026-12-25; this ends the partial reading (scan 132) and settles the figures it had only skimmed. The drawings of pages 12, 21, 26, 35, 43, 45, 47, 50, 51, 53, 54 and 56 were looked at; three rows rest on words that stand only in a drawing. The checklists (pages 82 to 102) repeat the sections before them: a row is written from them only where they say something else or more. Chapter 4 is on how an audit is run.",
 VO: "Read whole, 68 pages, on 2026-12-25. Pages 11 to 19, on what people who see badly see, name difficulties and few demands; what bears on a building is recorded from the later chapters. Page numbers are those of the file, two more than the printed ones.",
 ES: "Read whole, 5 pages, on 2026-12-25, beside the older edition of the same sheet (2 pages), which has the same figures."}
PM = [(DA, p, "No study population: a handbook of the Danish road directorate.", "PROXY", "Nobody was tested for this handbook. Two members of its group came from the umbrella organisation of Danish disabled people's organisations and one from an organisation of older people.") for p in ("MOB", "BLIND", "DEAF", "LMB", "LPA", "ID", "NDV")] + [
 (VO, p, "No study population: guidance from the experience of an occupational therapist and an architect with old residents who see badly.", "PROXY", "Nobody was tested for this guide. It speaks of old people in homes; younger people who see badly are not its subject.") for p in ("BLIND", "DEM", "MOB", "DEAF")] + [
 (ES, p, "No study population: a confederation of associations of blind and partially sighted people states what it asks for.", "PROXY", "The sheet reports no survey or trial, and does not say who took part in writing it.") for p in ("BLIND", "MOB")]
if __name__ == "__main__":
    r = Run("scan_ids"); h = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
    for ref, pop, st, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
    for ref, k in F.items():
        C = [dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= p][-1], loc_paragraph=f"PDF p. {p}", clause_text=t) for p, t in RAW[ref].items() if len(re.sub(r"\W", "", t)) > 60]
        json.dump(C, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(C))
        r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", h(f"{R}/retrieval-log/{k}"), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
    r.end()
