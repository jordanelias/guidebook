"""Who was studied, and the full reading of each source with its clause inventory, before any row. Resumable: pre_ids.json."""
import hashlib
from lib import *
r = Run("pre_ids"); K, V, P = "REF-01237", "REF-01239", "REF-01238"
def pm(k, ref, code, n, grade, study, note): r(k, "add-population-match", "--ref-id", ref, "--target-population", code, "--study-population", study, *(["--sample-size", n] if n else []), "--match-grade", grade, "--mismatch-note", note)
ST = "Ten disabled adults in Scotland interviewed online, 18 to 85 years old, most of them over 60; five of them also visited three streets in Edinburgh with the researchers. An eleventh person's interview was not finished."
pm("k1", K, "BLIND", 6, "EXACT", ST + " Six have low or no sight: three are described as users of a cane, one as walking with a guide dog.", "Few people, one city for the visits; the report takes mostly people with severe impairments. Table 3-1 and appendix A.")
pm("k2", K, "MOB", 4, "EXACT", ST + " Four have limited movement and use a wheelchair, always or at times: two with spinal injury, one who can walk with crutches, one with weakness and poor balance.", "Few people, one city for the visits. Two of the four came to the streets, both with spinal injury.")
pm("k3", K, "DEAF", 4, "PARTIAL", ST + " Four hear badly, most of them together with low sight or weak balance.", "None was chosen for deafness alone; the report says that hearing raised no great trouble with kerbs.")
pm("v1", V, "MOB", 756, "PARTIAL", "756 people in 34 studies, 7 to 128 in each: people who use a manual wheelchair, most of them with spinal cord injury, and in ten of the studies people without a disability.", "Part of the figures come from people who are not disabled and were put in a wheelchair. Electric and power-assisted wheelchairs were left out.")
pm("p1", P, "MOB", None, "PROXY", "No person: three models of powered wheelchair driven with a dummy in the seat.", "The shaking of a dummy stands in for that of a person; the authors say that its clinical meaning is still to be determined.")
def scan(k, ref, f, cl, note):
    b = open(f"{R}/retrieval-log/{S}/{f}-full-text.txt", "rb").read(); p = f"{W}/clauses_{ref}.json"
    json.dump(cl, open(p, "w"), ensure_ascii=False, indent=0); print(ref, len(cl), "clauses")
    r(k, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", p, "--notes", note)
sp = lambda s: re.sub(r"\s+", " ", s).strip(); T = lambda f: open(f"{R}/retrieval-log/{S}/{f}-full-text.txt", encoding="utf8").read()
q = re.split(r"\[PDF page (\d+) of \d+\]\n", T("924c178b7449b10f"))
scan("sk", K, "924c178b7449b10f", [dict(locator_scheme="page", loc_section="Report", loc_paragraph=f"PDF p. {q[i]}", clause_text=sp(q[i + 1])) for i in range(1, len(q), 2) if 11 <= int(q[i]) <= 71 or 83 <= int(q[i]) <= 87], "Read whole on 2026-12-26, 89 pages. The cover says November 2023; the revision record has a final issue of 19 December 2024; Transport Scotland's page is dated 9 July 2025. Phase 3 of a study of kerbs. The pages with pictures (21 to 23, 26, 44 to 58, 66) hold photographs, maps and charts; the text of the pages was compared with their images: no line of text is a picture, only the labels inside the charts and maps are. The authors make no recommendation on the height or layout of kerbs and call the findings tentative. The heights measured at the places stand in table 2-1 only: 110, 55 and 85 mm. Not read: the reports of phases 1 and 2.")
def parts(t, a, b, heads):
    t = t[t.index(a):t.index(b)]; ix = sorted(t.index(h) for h in heads) + [len(t)]; return [(t[i:j].split("\n")[0].strip(), sp(t[i:j])) for i, j in zip(ix, ix[1:])]
t = T("53c34bd4144e29ed"); H = ["2. Methods", "3.1 Slope", "3.1.2 Results on slopes", "3.2 Cross-slope", "3.2.2 Results on cross-slopes", "3.3 Curb", "3.3.2 Results on curbs", "3.4 Ground type", "3.4.2 Results on ground types", "4.1 Investigated", "4.2.2 Reproduction", "4.3 Joint"]
scan("sv", V, "53c34bd4144e29ed", [dict(locator_scheme="section", loc_section=h[:70], clause_text=c) for h, c in parts(t, "\n1. Introduction", "\n5. Conclusion", H)], "Read whole on 2026-12-26 from the open copy at Europe PMC, tables 1 to 5 included. The numbers of the reviewed studies stand in a supplement (S2 table) that was not read. Only going up slopes and kerbs was studied; nothing on going down or on door thresholds. Tested slopes are given in degrees.")
t = T("40542c38b95ae13e"); H = ["OBJECTIVES", "Procedure", "RESULTS and DISCUSSION", "CONCLUSION"]
scan("sp", P, "40542c38b95ae13e", [dict(locator_scheme="section", loc_section=h[:70], clause_text=c) for h, c in parts(t, "BACKGROUND\n", "REFERENCES", H)], "Read whole on 2026-12-26 on the page of the conference. The figures give effect sizes for each make of wheelchair and no measure for buildings.")
r.end()
