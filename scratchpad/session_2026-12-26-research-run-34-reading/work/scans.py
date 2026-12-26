"""Clause inventories and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
r = Run("scan_ids"); sp = lambda s: re.sub(r"\s+", " ", re.sub("\u00ad\\s*", "", s)).strip()
FI = {"REF-01269": ("c0c043b0b5fec5b5", "Read whole on 2026-12-26, 118 pages; eight pages with drawings were looked at as images (37, 38, 41, 45, 75, 76, 78 and 84), pages 8 and 72 are blank. Not recorded: the outer sizes of the aids and of the people (pages 10 to 15), the holes in the wall a door takes, the ICF checklist, the list of literature. The page of contact details is left out of the clause list."),
 "REF-01268": ("e1df6b51cc65193c", "Read whole on 2026-12-26, 21 pages; the photographs were not looked at, their captions were read. Not recorded: how councils and local branches work with a municipality, what the building authority checks.")}
for ref, (f, note) in FI.items():
    b = open(f"{R}/retrieval-log/{S}/{f}-full-text.txt", "rb").read(); raw = b.decode(); m = list(re.finditer(r"(?m)^\[(?:PDF page |PAGE )([^\s\]]+)(?: of \d+)?\]()$", raw)); cl = []
    for x, y in zip(m, m[1:] + [None]):
        t = sp(raw[x.end():y.start() if y else len(raw)])
        if t and not (ref == "REF-01269" and x[1] == "118"): cl.append(dict(locator_scheme="section", loc_section=f"page {x[1]}", clause_text=t))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0)
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", note)
r.end()
