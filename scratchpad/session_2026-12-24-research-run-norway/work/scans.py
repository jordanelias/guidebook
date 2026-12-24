"""Population grades, clause inventories (one clause a page) and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
cl = lambda s: re.sub(r"\s+", " ", s.replace("\u00ad", "")).strip()
F = {"REF-01156": f"{R}/retrieval-log/{S}/00950201a9d5d0aa-full-text.txt", "REF-01155": f"{R}/retrieval-log/{S}/70c7d9400c74757e-full-text.txt", "REF-01105": f"{R}/retrieval-log/session_2026-12-16-research-run-3-lrv-contrast/857495d89c2c4c1a-full-text.txt"}
SEC = {"REF-01156": [(1,"Tittel"),(2,"1"),(3,"2"),(4,"3"),(6,"4"),(7,"5"),(8,"Nettsteder og publikasjoner")],
 "REF-01155": [(1,"Bygg, boliger, hoteller"),(2,"Innvendig forhold"),(3,"Kultur"),(4,"Nettsider")],
 "REF-01105": [(1,"Abstract"),(2,"1"),(5,"2"),(6,"3"),(17,"4"),(19,"5"),(20,"6")]}
NOTE = {"REF-01156": "Read whole, 8 pages, with the drawings of pages 4 and 6 and the photographs of pages 5 to 7 looked at on page renders. From the drawings only the distance between the support rails, the door and the height of the washbasin were recorded; the others repeat the text or are listed in a gap. Page 2 quotes the building rules as they stood in 2012, since replaced by TEK17.",
 "REF-01155": "Read whole, 4 pages, against the association's own web page of the same date, which says the same. Advice on interpreters at cultural events, media and web sites (pages 3 and 4) concerns no building, except where the interpreter stands on a stage.",
 "REF-01105": "Read whole, line by line, from the filed text of the article, tables and reference list included; this ends the partial readings 156 and 160. The figures were not looked at on a page render: figure 2 is the standards' guidance on switches, whose measures the text does not give."}
r = Run("scan_ids")
PM = [("REF-01156", "MOB", "Members of Norges Handikapforbund who use manual and powered wheelchairs, on whose experience the booklet says its details rest; how many, and how they were asked, is not told.", "PARTIAL", "Disabled people of the group served, but no study: the booklet reports their experience without telling whose, and joins it to the building rules and the national standard."),
 ("REF-01155", "DEAF", "None: a checklist by the national association of deaf people, for those who plan buildings, meetings and cultural events.", "PROXY", "Guidance by an association of deaf people, without participants. It gives almost no reasons and no measures.")]
for ref, pop, st, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
for ref, f in F.items():
    p = re.split(r"\[PDF page (\d+) of \d+\]\n", open(f, encoding="utf8").read())[1:]; L = []
    for i in range(0, len(p), 2):
        if len(re.sub(r"\W", "", p[i + 1])) > 10: L.append(dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= int(p[i])][-1], loc_paragraph=f"PDF p. {p[i]}", clause_text=cl(p[i + 1])))
    json.dump(L, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(L))
    r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(open(f, "rb").read()).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
r.end()
