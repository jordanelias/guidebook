"""Population grades, clause inventories (one clause a page) and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
cl = lambda s: re.sub(r"\s+", " ", s.replace("\u00ad", "")).strip()
F = {"REF-01147": f"{R}/retrieval-log/{S}/623448d55bcdd3e3-full-text.txt", "REF-01060": f"{R}/retrieval-log/{S}/0c1239350d1e01db-full-text.txt", "REF-01104": f"{R}/retrieval-log/session_2026-12-16-research-run-3-lrv-contrast/31f9211e4d57cc24-full-text.txt"}
SEC = {"REF-01147": [(1,"Titre et sommaire"),(4,"1"),(5,"2"),(6,"3"),(9,"4"),(14,"5"),(16,"6"),(18,"7"),(19,"8"),(20,"Le groupe accessibilité")],
 "REF-01060": [(1,"Titre et table des matières"),(4,"1"),(6,"2"),(10,"3"),(20,"4"),(34,"5"),(44,"6"),(54,"7"),(58,"8")]}
NOTE = {"REF-01147": "Read whole, 20 pages; the drawings of pages 6 and 8 to 13 were looked at on page renders and agree with their captions. Numbers that stand only in a drawing (heights beside the toilet on page 13, 0.40 m beside a door on page 10) were not recorded. The chapters on public money and prices (pages 16, 17 and 19) are economic and were not recorded.",
 "REF-01060": "Read whole for the first time against the whole list; the reading of 2026-12-06 had looked at three passages. The two files, from the repository and from the institute's site, are the same byte for byte. Its reference list was read for leads. The chapter on headphones was read and holds nothing on a building.",
 "REF-01104": "Read whole, line by line, from the filed text of the article, reference list included; this ends the partial readings 155 and 158. The two supplementary files were not read. The review states no level of light, contrast or colour temperature and says so."}
r = Run("scan_ids")
PM = [("REF-01147", "MOB", "None: advice of the accessibility group of a branch of the association APF France handicap, for people of reduced mobility who have a house built.", None, "PROXY", "Guidance by an association of disabled people, without participants. It does not say who the members of the group are, nor that a measure was tried; several dimensions are those of the French rules, and the drawings come from a guide of the state on public buildings."),
 ("REF-01060", "DEAF", "212 students registered with a university's disability service answered a survey and 27 of them were interviewed; 25 people with lived experience of disability took part in a co-creation. About one in two students had an attention or anxiety disorder; how many were deaf or hard of hearing is not told.", 264, "PARTIAL", "Disabled people, but not a deaf or hard-of-hearing sample: the report widens the subject on purpose to people whom noise hinders in other ways."),
 ("REF-01060", "ADHD", "The same: 212 students surveyed, 27 interviewed, 25 people in the co-creation. Attention disorders and generalised or social anxiety are each given for about half of the students.", 264, "PARTIAL", "A large part of the sample, and answers are not told by group. Students of one Canadian university."),
 ("REF-01060", "BLIND", "The 25 people of the co-creation include blind people, whose words are quoted; their number is not told.", 25, "PARTIAL", "Single voices, which the report says are not meant to stand for a group.")]
for ref, pop, st, n, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, *(["--sample-size", n] if n else []), "--match-grade", g, "--mismatch-note", m)
for ref, f in F.items():
    t = open(f, encoding="utf8").read(); L = []
    if ref in SEC:
        p = re.split(r"\[PDF page (\d+) of \d+\]\n", t)[1:]
        for i in range(0, len(p), 2):
            if len(re.sub(r"\W", "", p[i + 1])) > 10: L.append(dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= int(p[i])][-1], loc_paragraph=f"PDF p. {p[i]}", clause_text=cl(p[i + 1])))
    else:
        ls = t.split("\n"); a = ls.index("Abstract"); z = ls.index("Supplemental Material"); head = "Abstract"
        for n in range(a, z):
            x = cl(ls[n])
            if len(x) < 70: head = x or head
            else: L.append(dict(locator_scheme="line", loc_section=head, loc_paragraph=f"line {n + 1} of the filed text", clause_text=x))
    json.dump(L, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(L))
    r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(open(f, "rb").read()).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
r.end()
