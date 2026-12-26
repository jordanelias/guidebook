"""Clause inventories and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
r = Run("scan_ids"); D = f"{R}/retrieval-log/{S}/"; sp = lambda s: re.sub(r"\s+", " ", s).strip()
b = open(D + "4d6b11cb3f952fa1-full-text.txt", "rb").read(); raw = b.decode(); m = list(re.finditer(r"(?m)^\[PDF page (\d+) of \d+\]()$", raw)); cl = []
for x, y in zip(m, m[1:] + [None]):
    t = sp(raw[x.end():y.start() if y else len(raw)])
    if t and "NO TEXT LAYER" not in t[:80]: cl.append(dict(locator_scheme="section", loc_section=f"PDF page {x[1]}", clause_text=t))
json.dump(cl, open(f"{W}/clauses_REF-01254.json", "w"), ensure_ascii=False, indent=0); print(len(cl))
r("REF-01254", "record-scan", "--ref-id", "REF-01254", "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_REF-01254.json", "--notes", "Read whole on 2026-12-26, 165 pages, of which nine are blank. The drawings of pages 55 and 73 and the tables of pages 127 and 131 were opened as images; the other drawings were not, and repeat measures of the text where they were looked at. The printed page is one less than the page of the file. The guide says in general that it rests on the knowledge of the collective, on examples and on ISO 21542, and never which measure comes from where. It repeats its general measures on nearly every sheet: they are recorded once, where they are given, and again only where a sheet differs. Places where it disagrees with itself: free width of the way to an entrance 150 cm or 120 cm; round furniture 120 cm or 90 cm; room beside a shower seat 135 cm, 125 cm, 145 cm and once 35 cm; tap hole of a washbasin at most 50 cm or 30 cm from the front; rail in a wardrobe 110 to 1130 cm in the text and 110 to 130 cm in the list. Not recorded: the share of adapted rooms of each kind beyond the first, load of rails and seats, size of washbasins, fire resistance.")
o = f"{D}3dde0590360c1041.json"
r("REF-01004", "record-scan", "--ref-id", "REF-01004", "--mode", "catalogue", "--text-scope", "abstract", "--file-sha256", hashlib.sha256(open(o, "rb").read()).hexdigest(), "--method", "full-read", "--notes", "Only the abstract, as OpenAlex keeps it, was read on 2026-12-26; the article is closed.")
r.end()
