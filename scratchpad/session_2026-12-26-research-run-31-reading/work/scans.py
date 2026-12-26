"""Clause inventories and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
r = Run("scan_ids"); sp = lambda s: re.sub(r"\s+", " ", s).strip()
FI = {"REF-01262": (S + "/80d22fee15ebc056", "Read whole on 2026-12-26, 5 pages. No measures. Not recorded: demands on the law, deadlines, competences, money, monitoring, refunds, training of staff, groups travelling together, shuttle services, buying tickets online and formats for screen readers, which are not the building or the stop."),
 "REF-01263": (S + "/7897b543773c822c", "Read whole on 2026-12-26: section 4 of the handbook, 72 pages, printed 446 to 517; the drawings on pages 453, 457, 462, 468, 471, 473, 476 and 477 were looked at as images. The other sections of the handbook were not read; toilets (clause 3.12) and escape (2.9, 2.10) stand there. Not recorded: electrical, hot water plant, gas, vehicle barriers, networks, roofs, window cleaning, ladders. The clause on ramps is printed as 4.2.10 and stands between 4.3.9 and 4.3.11."),
 "REF-00522": ("session_2026-12-06-visual-aids-wayfinding/d819eebdb5637c99", "Read whole on 2026-12-26: article, its two tables and its list of references; the supplement (the 16 studies of streets, the quality of each study) is not held. This ends the partial reading of 2026-12-06. The two figures are pictures and were not seen. The review names no measure of its own.")}
for ref, (f, note) in FI.items():
    b = open(f"{R}/retrieval-log/{f}-full-text.txt", "rb").read(); raw = b.decode(); m = list(re.finditer(r"(?m)^\[PDF page (\d+) of \d+\]()$", raw)); cl = []
    if m:
        for x, y in zip(m, m[1:] + [None]):
            t = sp(raw[x.end():y.start() if y else len(raw)])
            if t: cl.append(dict(locator_scheme="section", loc_section=f"page {int(x[1]) + (445 if ref == 'REF-01263' else 0)}", clause_text=t))
    else:
        cl = [dict(locator_scheme="section", loc_section=f"line {i}", clause_text=sp(t)) for i, t in enumerate(raw.split("\n"), 1) if len(sp(t)) > 200 and i < 420]
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0)
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", note)
r.end()
