"""Clause inventories and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
r = Run("scan_ids"); sp = lambda s: re.sub(r"\s+", " ", s).strip()
FI = {"REF-01264": (S + "/23f5cbe1243ee104", "Read whole on 2026-12-26, 189 pages. Page numbers are the printed ones. The photographs were not looked at; their captions were read. Not recorded: laws and plans as such, vehicles and their loudspeakers, the LETIsmart device, money, staff, guided tours, models and copies of works of art, braille cell sizes, history of the white cane, rules for passers-by who meet a guide dog, how to choose lamps. The chapter on toilets for people with a movement disability (pages 136 to 154) is by an association of people with a stoma."),
 "REF-01265": (S + "/50bcbacbee2578b1", "Read whole on 2026-12-26, 24 pages. Page 7 (a drawing of which rule holds where) and page 11 were looked at as images; page 23 is empty. Tables 1 to 7 set the document's own advice beside SIA 500, planning directives on homes for older people and SN 640 075: each column is a row of its own here. Not recorded: law, fire protection, work places, formulas of step length, slope of a stair in degrees, slip classes, ramps for prams, emergency light in lux.")}
for ref, (f, note) in FI.items():
    b = open(f"{R}/retrieval-log/{f}-full-text.txt", "rb").read(); raw = b.decode(); m = list(re.finditer(r"(?m)^\[PDF page (\d+) of \d+\]()$", raw)); cl = []
    for x, y in zip(m, m[1:] + [None]):
        t = sp(raw[x.end():y.start() if y else len(raw)])
        if t: cl.append(dict(locator_scheme="section", loc_section=f"page {x[1]}", clause_text=t))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0)
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", note)
r.end()
