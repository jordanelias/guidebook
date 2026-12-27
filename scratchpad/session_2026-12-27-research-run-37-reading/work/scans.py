"""Clause inventories and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
r = Run("scan_ids"); sp = lambda s: re.sub(r"\s+", " ", re.sub("\u00ad\\s*", "", s)).strip()
FI = {"REF-01274": ("b702f34ca1162fdb", "Read whole on 2026-12-27, 167 pages; the last is empty. The digital copy has lost some signs (before 5 m, 2 mm, 10 mm and between the limits of heights) and the formula for steps on page 36; drawings are not in it. Pages 25 to 29 repeat pages 53 to 57. Not recorded: how the eye and light work (chapter 2, annex 1), what the law was in 2003, the lighting tables of other bodies in annex 2, the inside of trains, buses, ships and aircraft, household goods and table ware, card and cash formats, menus on screens, and what a chapter says again after another (the settings name the differences).", ("167",)),
 "REF-01275": ("86111410c893f159", "Read whole on 2026-12-27, 13 pages; the tables of pages 6 and 7 were looked at as pictures. Not recorded: a second width of 200 cm for the passage of the toilet door, printed beside one of 90 cm, which cannot be told from a slip; thickness of grab bars and their distance from the middle of the seat; what the confederation does; lists of laws; projects for pupils.", ()),
 "REF-01276": ("b8a5930a99a339a5", "Read whole on 2026-12-27, 16 pages, version of 29 June 2018. Table 1 repeats demands of the building code (REF-01027) and was not recorded here: they belong to that code, which is held whole and still owes a full reading. Not recorded: loads of platforms, noise, ventilation, structure, ownership and planning law.", ())}
for ref, (f, note, skip) in FI.items():
    b = open(f"{R}/retrieval-log/{S}/{f}-full-text.txt", "rb").read(); raw = b.decode(); m = list(re.finditer(r"(?m)^\[(?:PDF page |PAGE )([^\s\]]+)(?: of \d+)?\]()$", raw)); cl = []
    for x, y in zip(m, m[1:] + [None]):
        t = sp(raw[x.end():y.start() if y else len(raw)])
        if t and x[1] not in skip: cl.append(dict(locator_scheme="section", loc_section=f"page {x[1]}", clause_text=t))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0)
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", note)
r.end()
