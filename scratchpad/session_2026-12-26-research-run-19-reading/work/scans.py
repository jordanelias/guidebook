"""Population grades, clause inventories (one entry a paragraph, a section or a page) and the full readings. Resumable: scan_ids.json."""
import hashlib, sys
sys.argv = ["load.py", "T", "REF-01233", "ctx"]
from lib import *
T, N, X = "REF-01233", "REF-01234", "REF-01235"
FI = {T: "a11c4251ff6462b2", N: "b1e5128111d782e6", X: "30e57a782f02843e"}
sp = lambda s: re.sub(r"\s+", " ", s).strip()
NOTE = {T: "Read on 2026-12-26: chapter 12 of the regulation, paragraphs 12-1 to 12-18, as the page of Lovdata prints them; the rest of the page is menus. Paragraph 12-6 is held as a source of its own (REF-01083), and two figures of 12-16, the slope of 1:15 and the height of 1.0 m between landings, under REF-01012; none of them is recorded again here. The authority's guide to the regulation is another document and was not read. Left out because they are about safety or use in general and not about disability: glass that must not break or be fallen through (12-17), child locks on windows, sorting of waste, the area of storerooms (12-10), doors of saunas and cold rooms.",
 N: "Read on 2026-12-26: Schedule C of the regulations, which puts a section 3.8 of its own in place of that of the national building code, whole, with the part on adaptable homes. The page's other parts and the notes the schedule refers to, which stand elsewhere, were not read. By its head the consolidation is unofficial and the regulations change again on 1 April 2027 and 1 April 2029.",
 X: "Read whole, 11 pages, on 2026-12-26: the submission (2 pages), a page of pictures of support rails with notes, and the decision of the equality tribunal in case 41/2012 (8 pages) that the writer attached. Pages 4, 7 and 11 hold no statement on a feature of a building. That the writer and the complainant of the case are the same person is not said."}
raw = {k: open(f"{R}/retrieval-log/{S}/{f}-full-text.txt", encoding="utf8").read() for k, f in FI.items()}
r = Run("scan_ids")
PM = [(X, "MOB", "A wheelchair user with long experience, who writes in their own name; the attached case is of one patient of a hospital who needs an assistant.", "PARTIAL", "One person's experience and one patient's complaint; how many others share them is not known."),
 (X, "TALL", "A wheelchair user with long experience, who writes in their own name; the attached case is of one patient of a hospital who needs an assistant.", "PROXY", "Tall people are named as badly served by low rails; none is said to have been asked."),
 (X, "BAR", "A wheelchair user with long experience, who writes in their own name; the attached case is of one patient of a hospital who needs an assistant.", "PROXY", "Heavy users are named; none is said to have been asked.")]
for ref, pop, st, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
def arts(t, pat): m = list(re.finditer(pat, t)); return m
for ref in FI:
    t = raw[ref]
    if ref == X: p = re.split(r"\[PDF page (\d+) of \d+\]\n", t); cl = [dict(locator_scheme="page", loc_section="Submission" if int(p[i]) < 3 else "Pictures of support rails" if p[i] == "3" else "Decision 41/2012 of the equality tribunal", loc_paragraph=f"PDF p. {p[i]}", clause_text=sp(p[i + 1])) for i in range(1, len(p), 2)]
    else:
        if ref == N: t = t[t.rindex("Schedule C: Substituted Section 3.8 of NBC"):]; t = t[:t.index("\n____")]; m = arts(t, r"(?m)^(3\.8\.\d\.\d+)\.? +([A-Z].*)$")
        else: m = arts(t, r"(?m)^§ (12-\d+)\.\s*(\S.*)$"); m = m[len(m) // 2:]
        cl = []
        for x, y in zip(m, m[1:] + [None]):
            b = t[x.start():y.start() if y else len(t)]
            if ref == T and not y: b = b[:b.index("funksjonsnedsettelse.") + 21]
            if ref == T and x[1] == "12-6": continue
            cl.append(dict(locator_scheme="section", loc_section=("§ " if ref == T else "") + x[1], clause_text=sp(b)))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(cl), cl[-1]["clause_text"][-60:])
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(open(f"{R}/retrieval-log/{S}/{FI[ref]}-full-text.txt", "rb").read()).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
r.end()
