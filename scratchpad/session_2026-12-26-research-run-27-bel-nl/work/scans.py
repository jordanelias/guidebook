"""Clause inventories and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
r = Run("scan_ids"); D = f"{R}/retrieval-log/{S}/"; sp = lambda s: re.sub(r"\s+", " ", s).strip()
PP = r"(?m)^\[PDF page (\d+) of \d+\]()$"
FI = {"REF-00995": ("d1c5bac99a304245", r"(?m)^(Artikel \d+(?:/\d+)?\.)()$", "Read whole on 2026-12-26 in the text that the Flemish law service serves as valid on that day, with the report to the government that stands before it. It holds for buildings open to the public above 150 square metres, in the parts built, altered or extended with a permit; flats and rooms only in larger blocks and only in the shared parts; small buildings only for their entrance; protected monuments not at all; article 33 lets the authority allow departures. The report breaks off in the middle of its text on article 19 in this copy and on the live page; its drawings are left out there. Not recorded: articles on permits, advice and dates, and the measures before finishing."),
 "REF-01252": ("58932d61036b1786", PP, "Read whole on 2026-12-26, 88 pages; the drawings of pages 5, 35 and 37 were opened as images. Its first part (homes that can be adapted later) repeats the measures of the second (adapted homes) as measures to be reached after the change; only what differs is recorded from it. The lists for checking (pages 41 to 84) turn the same measures into questions; pages 41 to 67 were read line by line, 68 to 84 for what differs from the sheets. Two places disagree: a bedroom cupboard is 100 cm wide in the sheet and 90 cm in the list. Not recorded: size of the cloakroom by number of bedrooms, place of the shower in a home still to be adapted."),
 "REF-01253": ("577baa38f49dd79a", PP, "Read whole on 2026-12-26, 7 pages, both drawings opened as images. A short edition: it says itself that its advice on finishes, materials and detail is left out.")}
for ref, (f, pat, note) in FI.items():
    b = open(D + f + "-full-text.txt", "rb").read(); raw = b.decode(); m = list(re.finditer(pat, raw)); cl = []; seen = set()
    for x, y in zip(m, m[1:] + [None]):
        loc = x[1].rstrip(".") if ref == "REF-00995" else f"PDF page {x[1]}"
        t = sp(raw[x.start() if ref == "REF-00995" else x.end():y.start() if y else len(raw)])
        if t and loc not in seen: seen.add(loc); cl.append(dict(locator_scheme="section", loc_section=loc, clause_text=t))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(cl))
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", note)
r.end()
