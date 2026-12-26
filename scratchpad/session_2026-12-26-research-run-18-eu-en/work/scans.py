"""Population grades, clause inventories (one entry a page or section) and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
C, F, K = "REF-01229", "REF-01230", "REF-01069"
FI = {C: "daf97867f02c67a7-full-text.txt", F: "47d0de40253e2e49-full-text.txt", K: "64a581c9dca20132-full-text.txt"}
sp = lambda s: re.sub(r"\s+", " ", re.sub("\xad\\s*", "", s)).strip()
SEC = {C: [(1, "Front matter and statement"), (3, "Introduction"), (5, "1 Principles"), (13, "2 Criteria"), (22, "Steering group since 1987")],
 K: [(1, "Front matter"), (6, "1 Grundlagen"), (15, "2 Kontrastbestimmung"), (23, "3 Handlungsfelder"), (29, "Bildnachweise"), (30, "Back matter")]}
NOTE = {C: "Read whole, 24 pages, on 2026-12-26, with the drawings of p. 14 to 22, in which nearly all measures stand; the text layer holds the legends only, cut off at the right on five pages, and the web edition of the same document holds them whole. Measures in the drawings are in millimetres, as the passages on ramps and floor levels show. The marks '+' beside heights are read as heights above the floor. On p. 11 a table sorts kinds of buildings and holds no measure.",
 F: "Read whole on 2026-12-26: one page of the federation's web site, dated 14 March 2024. It reports the standard EN 17210:2021, which is sold and was not read; it gives no figure.",
 K: "Read whole, 31 pages, on 2026-12-26, with the table of p. 16. Left out: how contrast is measured and reckoned (p. 6 to 8, 10, 11, 16 to 22), except where it changes what is asked of a building; the prefaces, the picture credits and an advertisement."}
r = Run("scan_ids")
PM = [(C, "MOB", "No study population: criteria drawn up by a European group of experts.", "PROXY", "Wheelchair users and people who walk with difficulty are drawn and named; the concept says that its criteria rest on various studies and on the group's expertise and names no study. Members came from disabled people's organisations in Denmark, Finland, Hungary and the United Kingdom, among others."),
 (C, "BLIND", "No study population: criteria drawn up by a European group of experts.", "PROXY", "Blind and partially sighted people are named; no study with them is."),
 (C, "DEAF", "No study population: criteria drawn up by a European group of experts.", "PROXY", "People who hear badly and deaf people are named; no study with them is."),
 (C, "LPA", "No study population: criteria drawn up by a European group of experts.", "PROXY", "Short people are named and drawn; people with dwarfism are not named."),
 (C, "TALL", "No study population: criteria drawn up by a European group of experts.", "PROXY", "Tall people are named and drawn; no study with them is named."),
 (C, "BAR", "No study population: criteria drawn up by a European group of experts.", "PROXY", "Stout people are named in one sentence on ways into buildings."),
 (C, "ID", "No study population: criteria drawn up by a European group of experts.", "PROXY", "People with learning difficulties are named for public transport; symbols are asked for in general."),
 (C, "DEM", "No study population: criteria drawn up by a European group of experts.", "PROXY", "Only 'those with orientation problems' are named; dementia is not."),
 (F, "DEAF", "No study population: page of the European federation of organisations of hard-of-hearing people.", "PROXY", "Written by an organisation of hard-of-hearing people about a standard; nobody is said to have been asked."),
 (K, "BLIND", "No study population: brochure of the German association of blind and partially sighted people.", "PROXY", "NOTE: a second grade beside the EXACT one of 2026-12-06, which graded whom the brochure serves and not who was studied. One example tells what users of an institute for blind people chose; how many is not said.")]
for ref, pop, st, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
for ref, f in FI.items():
    raw = open(f"{R}/retrieval-log/{S}/{f}", encoding="utf8").read()
    if ref == F:
        t = sp(raw); H = ["As Hard of Hearing you need", "Public procurement The EN", "Assistive listening When", "Acoustics On acoustics", "Alarm equipment Visual", "Other useful requirements When", "Categories: Awareness"]
        i = [t.index(h) for h in H]; N = ["Opening paragraph", "Public procurement", "Assistive listening", "Acoustics", "Alarm equipment", "Other useful requirements"]
        cl = [dict(locator_scheme="section", loc_section=n, clause_text=t[a:b].strip()) for n, a, b in zip(N, i, i[1:])]
    else:
        p = re.split(r"\[PDF page (\d+) of \d+\]\n", raw); PG = {int(p[i]): sp(p[i + 1]) for i in range(1, len(p), 2)}
        cl = [dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= q][-1], loc_paragraph=f"PDF p. {q}", clause_text=t) for q, t in PG.items() if len(re.sub(r"\W", "", t)) > 60]
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(cl))
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(open(f"{R}/retrieval-log/{S}/{f}", "rb").read()).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
r.end()
