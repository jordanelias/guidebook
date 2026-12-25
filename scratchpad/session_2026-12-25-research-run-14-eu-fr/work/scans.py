"""Population grades, clause inventories (one clause a page) and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
from quotes import *
SEC = {PT: [(1, "Preâmbulo"), (3, "Artigos 1.º a 26.º"), (7, "Anexo, capítulo 1"), (8, "Anexo, capítulos 1 e 2"), (9, "Anexo, capítulo 2"), (15, "Anexo, capítulos 2 e 3"), (16, "Anexo, capítulo 3"), (17, "Anexo, capítulos 3 e 4"), (18, "Anexo, capítulo 4")],
 DF: [(1, "Front matter and executive summary"), (7, "About the TSI-PRM"), (8, "Part 1: infrastructure and rolling stock"), (13, "Part 2: infrastructure"), (23, "Part 3: rolling stock"), (39, "Monitoring and other considerations"), (42, "Document credits")],
 GF: [(1, "Page de titre et table"), (4, "1. Champ d’application du présent guide"), (6, "2. Clarifications de la STI PMR"), (36, "3. Évaluation de la conformité"), (40, "4. Mise en œuvre"), (41, "5. Spécifications et normes applicables")]}
NOTE = {PT: "Read whole, 20 pages, on 2026-12-25; this ends the partial readings (scans 13, 18, 25, 139 to 141) and settles the figures they had only skimmed. The drawings of pages 11 to 13 and 17 to 19 were looked at (page images of this session): the numbers stand in the text layer, what they measure only in the drawings. Three measures of the drawings that no parameter holds are named in a gap. A consolidated text of July 2019, on the site of the municipality of Avis, marks changes to eight articles of the decree and none to its technical annex; Law 44/2026, a fifth change, could not be opened.",
 DF: "Read whole, 42 pages, on 2026-12-25. What it asks for inside trains (part 3, and the parts of part 1 that concern trains only) was read and is not recorded: a train is not a building. What stands on a platform is.",
 GF: "Read whole, 44 pages, on 2026-12-25, pages 24 to 32 on trains more quickly than the rest. What it says of trains (2.5) is not recorded: a train is not a building. The sentences it quotes from the regulation in coloured boxes are recorded with the regulation (REF-01192), not here."}
PM = [(PT, p, "No study population: a decree-law of the Portuguese government.", "PROXY", "Nobody was tested for this document; it names the orders of engineers and architects and the municipalities as heard, and no organisation of disabled people.") for p in ("MOB", "BLIND", "DEAF", "LMB", "LPA")] + [
 (DF, p, "No study population: the European umbrella organisation of disabled people's organisations states what it asks for.", "PROXY", "The paper was prepared with input from members and a group of experts; it reports no survey or trial.") for p in ("MOB", "BLIND", "DEAF", "LMB", "LPA", "ID", "NDV")] + [
 (GF, p, "No study population: guidance of the European Railway Agency.", "PROXY", "Nobody was tested for this document.") for p in ("MOB", "BLIND", "DEAF", "ID")]
if __name__ == "__main__":
    r = Run("scan_ids"); h = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
    for ref, pop, st, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
    for ref, k in F.items():
        C = [dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= p][-1], loc_paragraph=f"PDF p. {p}", clause_text=t) for p, t in RAW[ref].items() if len(re.sub(r"\W", "", t)) > 60]
        json.dump(C, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(C))
        r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", h(f"{R}/retrieval-log/{k}"), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
    r.end()
