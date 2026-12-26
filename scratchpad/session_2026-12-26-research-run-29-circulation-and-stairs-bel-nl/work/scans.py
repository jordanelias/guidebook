"""Clause inventories and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
r = Run("scan_ids"); D = f"{R}/retrieval-log/{S}/"; sp = lambda s: re.sub(r"\s+", " ", s).strip()
PP = r"(?m)^\[PDF page (\d+) of \d+\]()$"
FI = {"REF-01255": ("c2d5988837e413df", "Read whole on 2026-12-26, 74 pages. The pages with drawings that carry measures (12 to 14, 21 to 24, 35, 36, 56, 57) were opened as images; so were pages 2, 26, 68 and 72, of which three are blank. Chapter 2 reports the rules of the Brussels region, chapters 3 to 7 add advice, chapter 9 sums it up in ten lines and is recorded only where it adds something. Places where it disagrees with itself: a kerb of at most 2 cm is allowed, and a wheelchair riding forward cannot take 2 cm; the white line at a stop lies 30 cm from the edge in chapter 7 and 35 cm in the list of terms; the drawing of the slope of 12 percent prints a rise of 0.6 m for 0.06 m. Not recorded: rules for zebra markings, traffic and cyclists, the making and laying of tiles, reach of a seated person and eye heights in the drawings, the layout of single crossings."),
 "REF-01256": ("85c5a2ead7c3d47d", "Read whole on 2026-12-26, 13 pages. Its first part lists aids (tent bed, weighted vest and blanket, belts for the car, time timer, apps), which are not recorded: they are not the building. The page gives no year; 2020 is the year in which the file was made.")}
for ref, (f, note) in FI.items():
    b = open(D + f + "-full-text.txt", "rb").read(); raw = b.decode(); m = list(re.finditer(PP, raw)); cl = []
    for x, y in zip(m, m[1:] + [None]):
        t = sp(raw[x.end():y.start() if y else len(raw)])
        if t and "NO TEXT LAYER" not in t[:80]: cl.append(dict(locator_scheme="section", loc_section=f"PDF page {x[1]}", clause_text=t))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(cl))
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", note)
b = open(D + "8d9b7673bf7cd511-full-text.txt", "rb").read()
r("REF-01035", "record-scan", "--ref-id", "REF-01035", "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--notes", "The whole article was read on 2026-12-26 from PubMed Central (PMC10035443), where only the abstract had been read before. It speaks of the slope of a treadmill and of no other quantity held here.")
r("year", "correct-cell", "--table", "evidence_sources", "--row", "REF-01256", "--set", "pub_year_note=The document prints no year; 2020 is the year in which the file was made (28 May 2020, by the file's own record).", "--reason", "So that nobody takes 2020 for a printed year")
b = open(D + "85c5a2ead7c3d47d-full-text.txt", "rb").read()
r("REF-01256b", "record-scan", "--ref-id", "REF-01256", "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--notes", "The same reading, recorded again after two provisions had been added that it found (control of who goes in or out; alarm for a helper).")
r("REF-01256c", "record-scan", "--ref-id", "REF-01256", "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--notes", "The same reading, recorded again after a provision for a care cushion had been added that it found.")
r.end()
