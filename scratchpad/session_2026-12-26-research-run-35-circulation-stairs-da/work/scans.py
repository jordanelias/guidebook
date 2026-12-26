"""Clause inventories and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
r = Run("scan_ids"); sp = lambda s: re.sub(r"\s+", " ", re.sub("\u00ad\\s*", "", s)).strip()
N2 = " Read again on the same day for the quantity minted from it, the width of a street crossing."
FI = {"REF-01270": ("e1ebf8c5bfa8b8fc", "Read whole on 2026-12-26, 92 pages. The drawings of pages 40, 42, 64, 67, 70 to 73, 75, 76, 79 and 81 were looked at; they hold no measure that the text beside them lacks, but for the drawing 5.47 after DS/ISO 21542 (page 75). The other drawings and the photographs were not looked at. Not recorded: how a project is started, planning, laws quoted without a measure, the table of groups by section (pages 87 to 91), the address page.", ("92",)),
 "REF-01271": ("83ba686fdfdc7e28", "Read whole on 2026-12-26, 145 pages; pages 3, 68 and 144 are blank. The bar charts of appendix 4 were not looked at; the tables hold their figures. Not recorded: how the survey was made, the definitions of low vision, how many people see badly in Denmark, the answers one by one (appendix 3) and the standard deviations (appendix 6). The letter with addresses of the authors is left out of the clause list.", ("80", "81"))}
for ref, (f, note, skip) in FI.items():
    b = open(f"{R}/retrieval-log/{S}/{f}-full-text.txt", "rb").read(); raw = b.decode(); m = list(re.finditer(r"(?m)^\[(?:PDF page |PAGE )([^\s\]]+)(?: of \d+)?\]()$", raw)); cl = []
    for x, y in zip(m, m[1:] + [None]):
        t = sp(raw[x.end():y.start() if y else len(raw)])
        if t and x[1] not in skip: cl.append(dict(locator_scheme="section", loc_section=f"page {x[1]}", clause_text=t))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0)
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", note)

for ref, (f, note, skip) in FI.items():   # the catalogue has one quantity more (162)
    b = open(f"{R}/retrieval-log/{S}/{f}-full-text.txt", "rb").read()
    r(ref + ".2", "record-scan", "--ref-id", ref, "--mode", "targeted", "--target-parameter-id", 162, "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--notes", "Read for the quantity minted in this run, the width of a street crossing" + ("." if ref == "REF-01270" else ": the report names no width."))
r.end()
