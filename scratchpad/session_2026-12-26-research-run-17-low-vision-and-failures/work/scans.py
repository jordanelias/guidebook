"""Population grades, clause inventories and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
B, V, N = "REF-01223", "REF-01224", "REF-01083"
F = {B: f"{S}/e299effc1aad41d6-full-text.txt", V: f"{S}/0a3f639e8fa8b085-full-text.txt", N: "session_2026-12-07-visual-aids-wayfinding-3/2837906ff0b1b8c1-full-text.txt"}
sp = lambda s: re.sub(r"\s+", " ", re.sub("\xad\\s*", "", s)).strip()
SEC = {B: [(1, "Front matter"), (5, "Introduction"), (11, "Inclusive design"), (15, "The nature of sight loss"), (27, "Site, Street and Surroundings"), (39, "External Design"), (45, "Lighting"), (59, "Interior Decoration"), (67, "Signs and Notices"), (75, "Using other senses"), (81, "Building Services"), (91, "Building Management"), (95, "Dedication")],
 V: [(1, "1 Introduction"), (2, "2 General Comments"), (6, "3 General Issues"), (11, "4 Comments on Specific Provisions"), (13, "5 Issues Requiring Further Work")]}
NOTE = {B: "Read whole, 96 pages, on 2026-12-26, with the drawings of p. 30. Pages 2 and 94 carry no words (a coloured page and a photograph). Pages 5 to 22 are on sight loss itself; rows are written from them only where they bear on buildings. The lux table of p. 55 has one row, since no unit holds lux.",
 V: "Read whole, 15 pages, on 2026-12-26. The text layer is a scan read by machine; its bullets are garbled, its words are not. Matters of law, procedure and the availability of standards in braille are left out.",
 N: "Section 12-6 read whole on 2026-12-26, subsections (1) to (6), subsection (5) on dwellings included. The source is this one paragraph; the saved page also holds paragraphs 12-1 to 12-5 and 12-7 to 12-18, which are not this source and were not read. They are staged as a lead."}
PM = [(B, "BLIND", "No study population: handbook of the British institute of blind people, resting on its own experience.", "PROXY", "Written for people with sight loss by an organisation that serves them; it reports no trial and no number of people asked."),
 (B, "MOB", "No study population: handbook on people with sight loss.", "PROXY", "Wheelchair users and people who walk with difficulty are named beside people with sight loss; none is said to have been asked."),
 (B, "LMB", "No study population: handbook on people with sight loss.", "PROXY", "People with limited dexterity are named for keys and buttons; none is said to have been asked."),
 (B, "DEAF", "No study population: handbook on people with sight loss.", "PROXY", "Hearing is treated as something that many older people with sight loss lack too."),
 (B, "DEAFBLIND", "No study population: handbook on people with sight loss.", "PROXY", "Two short passages; the handbook sends the reader to organisations of deafblind people."),
 (B, "LPA", "No study population: handbook on people with sight loss.", "PROXY", "One remark on lift controls names people of restricted height."),
 (V, "BLIND", "No study population: statement of the largest Australian provider of services to people who are blind or have low vision.", "PROXY", "It rests on the organisation's work with its clients and on the blind people in its own ranks; it counts nobody.")]
r = Run("scan_ids")
for ref, pop, st, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
for ref, k in F.items():
    raw = open(f"{R}/retrieval-log/{k}", encoding="utf8").read()
    if ref == N:
        t = raw[raw.rindex("§ 12-6. Kommunikasjonsvei"):raw.rindex("§ 12-7. Krav til utforming av rom")].replace("🔗 Del paragraf", ""); C = []
        for x in re.split(r"\n(?=\(\d\))", t)[1:]:
            n = x[1]; parts = re.split(r"\n(?=[a-h]\.\n)", x)
            for i, y in enumerate(parts): C.append(dict(locator_scheme="clause", loc_paragraph="12-6", loc_subclause=n + (y[0] if i else ""), clause_text=sp(y)))
    else:
        p = re.split(r"\[PDF page (\d+) of \d+\]\n", raw); PG = {int(p[i]): sp(p[i + 1]) for i in range(1, len(p), 2)}
        C = [dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= q][-1], loc_paragraph=f"PDF p. {q}", clause_text=t) for q, t in PG.items() if len(re.sub(r"\W", "", t)) > 60]
    json.dump(C, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(C))
    r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(open(f"{R}/retrieval-log/{k}", "rb").read()).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
r.end()
