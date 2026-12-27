"""Clause inventories and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
r = Run("scan_ids"); sp = lambda s: re.sub(r"\s+", " ", re.sub("\u00ad\\s*", "", s)).strip()
FI = {"REF-00986": ("c72710dd26e98115", "Read whole on 2026-12-27, 9 pages, from the copy of the university of Delft (CC BY); table 3 is a picture and was read on the page. The row of 2026-09-16 that said the study states no slope rested on the abstract alone and was wrong. Not recorded: how the model works, the forces muscle by muscle, the weight relief lift and desk work, which no provision of a building bears on.", ()),
 "REF-01272": ("320a3d263fa4b99d", "Read whole on 2026-12-27, 23 pages. Not recorded: what bears on no building, street or sign (web pages, forms, contracts, voting procedure, proof of disability, court papers, hiring, penalties, funding), and the principles that are only named.", ()),
 "REF-01273": ("5e18e04953c2c435", "Read whole on 2026-12-27, 121 pages; pages 1, 12, 63, 78 and 79 hold hardly a word. The photographs of pages 60, 61 and 114 were looked at; they hold no measure. Not recorded: how a report is laid out, the model contracts and questionnaires, counts of people in Spain, laws only listed.", ("8",))}
for ref, (f, note, skip) in FI.items():
    b = open(f"{R}/retrieval-log/{S}/{f}-full-text.txt", "rb").read(); raw = b.decode(); m = list(re.finditer(r"(?m)^\[(?:PDF page |PAGE )([^\s\]]+)(?: of \d+)?\]()$", raw)); cl = []
    for x, y in zip(m, m[1:] + [None]):
        t = sp(raw[x.end():y.start() if y else len(raw)])
        if t and x[1] not in skip: cl.append(dict(locator_scheme="section", loc_section=f"page {x[1]}", clause_text=t))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0)
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", note)
r.end()
