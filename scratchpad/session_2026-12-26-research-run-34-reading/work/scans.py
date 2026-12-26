"""Clause inventories and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
r = Run("scan_ids"); sp = lambda s: re.sub(r"\s+", " ", s).strip()
FI = {"REF-01266": ("tibs", "Read whole on 2026-12-26: the 48 pages of the part on nature and the built environment, saved one by one and read as one text. The drawings, photographs and films were not looked at; their captions were read. Of the other parts of the guide (signs, colours, sound, light, white cane) only the list of sources and the page on who made it were read. Not recorded: how a kitchen sink and lamps are to be placed one by one, colour names, how the metro and light rail work, who pays for sound signals, staff training, what stands in the national handbook on streets."),
 "REF-01267": ("630a0ce5415bf152", "Read whole on 2026-12-26: three pages with one figure, which was looked at as an image. The sizes are worked out from the largest devices on the market, and nobody tried them.")}
for ref, (f, note) in FI.items():
    b = open(f"{R}/retrieval-log/{S}/{f}-full-text.txt", "rb").read(); raw = b.decode(); m = list(re.finditer(r"(?m)^\[(?:PDF page |PAGE )([^\s\]]+)(?: of \d+)?\]()$", raw)); cl = []
    for x, y in zip(m, m[1:] + [None]):
        t = sp(raw[x.end():y.start() if y else len(raw)])
        if t: cl.append(dict(locator_scheme="section", loc_section=f"page {x[1]}", clause_text=t))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0)
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", note)
r.end()
