"""Clause inventories, population grades and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
FI = {"REF-01242": "e3738ed8b437e8ee", "REF-01243": "b9a1ca4b23a5581c", "REF-01244": "a62cb7ae8d5158ae"}
sp = lambda s: re.sub(r"\s+", " ", s).strip()
NOTE = {"REF-01242": "Read whole on 2026-12-26, two pages, the first also as an image (the picture on it is the federation's emblem). Tier 2 as a statement of a disability organisation (OD-176, by the recorder's reading of that answer). Left out: what it asks of makers of hearing aids and of audiologists, which is not about buildings.",
 "REF-01243": "Read whole on 2026-12-26 on the page of PubMed Central. 12 older people with hearing aids, in one hall; no hearing test of theirs was at hand, 7 came a second time, and the hall was not compared with one without a loop. The figures were read from the page's tables; the pictures were not opened. Left out: what loops cost (economics), and the seats compared, whose difference the authors do not explain by a measure.",
 "REF-01244": "Read whole on 2026-12-26, seven pages. The values shown only in graphs (Figures 3, 4, 6 and 8) were not measured off them. No contrast is recommended. The ramp and the step were looked at and not walked on, so their slope and height are conditions and stand in no row."}
r = Run("scan_ids")
for ref, pop, st, g, m in [("REF-01242", "DEAF", "Nobody is said to have been asked: concluding statement of the general meeting of the European federation of organisations of hard of hearing people.", "PROXY", "Written by organisations of hard of hearing people; the people are not studied, and deaf people who sign are not named."),
 ("REF-01243", "DEAF", "Twelve older adults of 62 to 89 years, experienced hearing aid users of a retirement community; no hearing test results available.", "PARTIAL", "Hard of hearing people with hearing aids only; a small group of older people from one place. Deaf people who sign and people with implants are not among them."),
 ("REF-01244", "BLIND", "Sixteen people with moderate to severe low vision (mean age 49, none older than their 60s), thirteen of them in the walking test; compared with 48 sighted people wearing blurring goggles in an earlier study.", "PARTIAL", "People with low vision only, not blind people, nobody over 70, and able to step up 16 inches; the authors call the group unrepresentative.")]:
    r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
for ref, f in FI.items():
    raw = open(f"{R}/retrieval-log/{S}/{f}-full-text.txt", encoding="utf8").read(); cl = []
    pat = r"(?m)^(Abstract|Introduction|Method|Results|Discussion|Conclusion)$" if ref == "REF-01243" else r"(?m)^\[PDF page (\d+) of \d+\]$"
    m = list(re.finditer(pat, raw))
    for x, y in zip(m, m[1:] + [None]): cl.append(dict(locator_scheme="section", loc_section=x[1] if ref == "REF-01243" else f"PDF page {x[1]}", clause_text=sp(raw[x.end():y.start() if y else (raw.find("References", x.end()) if ref == "REF-01243" and raw.find("References", x.end()) > 0 else len(raw))])))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(cl), [(c["loc_section"], len(c["clause_text"])) for c in cl])
    if "--go" in sys.argv: r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(open(f"{R}/retrieval-log/{S}/{f}-full-text.txt", "rb").read()).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
r.end()
