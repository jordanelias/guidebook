"""Clause inventories, population grades and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
FI = {"REF-01247": S + "/7b7cc0cc4e88baa0", "REF-00530": "session_2026-12-16-research-lrv-contrast/8762e118792f2a59", "REF-00985": "session_2026-12-02-ramp-render-pilot/37ccca258ebf4b9d"}
sp = lambda s: re.sub(r"\s+", " ", s).strip()
NOTE = {"REF-01247": "Read whole on 2026-12-26, 85 pages; the drawings of pages 62 and 65 of the PDF were opened as images, the others not. A working draft: several measures stand in it as xx and are not recorded. Left out: what it says of costs (economics), the display of art and work, the choice of streets and squares on the campus, and the measures named in the gap filed with this reading.",
 "REF-00530": "Read whole again on 2026-12-26 for the quantities added since the reading of 2026-12-16 and for the figures of its discussion and conclusion. Figures 1 to 7 are graphs and pictures and no value was measured off them. The annex on tests of sight holds nothing on buildings.",
 "REF-00985": "Read whole on 2026-12-26 in the saved text of the full article. The figures are not in the text. The article disagrees with itself on its slopes: 2.7, 3.6 and 4.8 degrees in the text, 2.8, 3.6 and 4.2 in table 2; it speaks of four slopes above 0 and names ratios of 1:20, 1:16, 1:12 and 1:8, while three were tried. Tables 3 and 4 (risk by joint) are not recorded."}
r = Run("scan_ids")
r("pm G", "add-population-match", "--ref-id", "REF-01247", "--target-population", "DEAF", "--study-population", "Deaf and hard of hearing students, faculty and staff of Gallaudet University, in courses and workshops between 2005 and 2010, with hearing architects who wrote the text.", "--match-grade", "PARTIAL", "--mismatch-note", "Made with deaf people who mostly sign, at one university; older people who lose their hearing late and people who are both deaf and blind are named and hardly served. It reports what these people want of a building and no test of it.")
r("pm A", "correct-cell", "--table", "evidence_population_match", "--row", "session_2026-12-06-visua-REF-00530-BLIND", "--set", "mismatch_note=Read whole on 2026-12-26: 13 people with vision impairment, aged 22 to 87 in its table, and 15 sighted people of 20 to 39. Two of the 13 fall in the class of no impairment by their better eye. They rated drawn objects on a tablet, not real ones, and the authors say that applying the results to real places remains to be shown. It serves people with low vision, not people who see nothing.", "--reason", "The note spoke of the abstract only; the whole text is read now.")
PAT = {"REF-00985": r"(?m)^(Abstract|1\. Introduction|2\. Materials and Methods|3\. Results|4\. Discussion|5\. Conclusions|Acknowledgments)$"}
for ref, f in FI.items():
    raw = open(f"{R}/retrieval-log/{f}-full-text.txt", encoding="utf8").read(); cl = []
    m = list(re.finditer(PAT.get(ref, r"(?m)^\[PDF page (\d+) of \d+\]$"), raw))
    for x, y in zip(m, m[1:] + [None]):
        if x[1] == "Acknowledgments": continue
        t = sp(raw[x.end():y.start() if y else len(raw)])
        if t: cl.append(dict(locator_scheme="section", loc_section=x[1] if ref == "REF-00985" else f"PDF page {x[1]}", clause_text=t))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0)
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(open(f"{R}/retrieval-log/{f}-full-text.txt", "rb").read()).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
r.end()
