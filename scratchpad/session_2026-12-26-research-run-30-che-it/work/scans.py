"""Clause inventories and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
r = Run("scan_ids"); sp = lambda s: re.sub(r"\s+", " ", s).strip()
FI = {"REF-01041": ("session_2026-12-02-ccr-ca753641-j4c63c/3e2df7474d16d47d", "Read whole again on 2026-12-26, 4 pages, against all quantities and provisions held; the file is unchanged since 2 December. Every figure for disabled people is recorded now. Not recorded: that people reach buildings, places to stay, parking and rubbish places unaided (paragraphs 48, 49, 51, 54, 55), which gives no provision or measure; access for rescue vehicles; guards of glass."),
 "REF-01260": (S + "/ce3cb098983da4fb", "Read whole on 2026-12-26, 5 pages. No measures. Not recorded: demands on the law, permits, the right to sue, money, inspection, training of staff, sign language interpreters for public services and drills for rescue, which are not the building."),
 "REF-01261": (S + "/eb125976130e84c4", "Read whole on 2026-12-26, 28 slides; those with drawings (13 to 26) were opened as images. The file name calls it a summary of the norm SIA 500; the slides name that norm for buildings and SN 640 075 for roads and do not say which one each measure comes from. It disagrees with itself: worktop between sink and hob 0.25 to 0.9 m in the text, 50 to 90 cm in the drawing. No year is printed: the file was made on 23 January 2020.")}
for ref, (f, note) in FI.items():
    b = open(f"{R}/retrieval-log/{f}-full-text.txt", "rb").read(); raw = b.decode(); m = list(re.finditer(r"(?m)^\[PDF page (\d+) of \d+\]()$", raw)); cl = []
    for x, y in zip(m, m[1:] + [None]):
        t = sp(raw[x.end():y.start() if y else len(raw)])
        if t: cl.append(dict(locator_scheme="section", loc_section=f"PDF page {x[1]}", clause_text=t))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0)
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", note)
r("year", "correct-cell", "--table", "evidence_sources", "--row", "REF-01261", "--set", "pub_year_note=No year is printed; 2020 is the year in which the file was made (23 January 2020, by the file's own record).", "--reason", "So that nobody takes 2020 for a printed year")
r.end()
