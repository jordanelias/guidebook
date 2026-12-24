"""Clause inventories for record-scan: one clause a page, and one a criterion in the Saxon catalogue (pages 159 to 200). Then the readings."""
import re, sys
from lib import *
import hashlib
D = f"{R}/retrieval-log/{S}/"
def pages(f):
    p = re.split(r"\[PDF page (\d+) of \d+\]\n", open(D + f, encoding="utf8").read())[1:]
    return [(int(p[i]), p[i + 1]) for i in range(0, len(p), 2)]
cl = lambda s: re.sub(r"\s+", " ", s.replace("\uf0a7", " ").replace("\u00ad", "")).strip()
F = {"REF-01126": "df8c04fbf53ffc69", "REF-01127": "c606ea552e72cbfc", "REF-01128": "bd0a50393d7878ac"}
SEC = {"REF-01126": [(1,"Vorwort und Kurzfassung"),(5,"Inhalt"),(9,"1"),(11,"2"),(13,"3.1"),(15,"3.2"),(18,"3.2.2 und 3.3"),(20,"4"),(31,"5.1"),(61,"5.2"),(77,"5.3"),(88,"6.1"),(90,"6.2"),(101,"7"),(111,"8"),(130,"9"),(142,"10"),(147,"Literaturverzeichnis"),(152,"Verzeichnisse"),(159,"Kriterienkatalog"),(201,"Institute und Autoren")],
       "REF-01127": [(1,"Titel"),(3,"Inhalt"),(4,"1"),(6,"2"),(9,"3"),(18,"4")], "REF-01128": [(1,"1"),(2,"2"),(5,"3"),(12,"4"),(15,"5"),(18,"Literatur")]}
out = {}
for ref, f in F.items():
    L = []; head = None
    for n, t in pages(f + "-full-text.txt"):
        sec = [s for a, s in SEC[ref] if a <= n][-1]
        if ref == "REF-01126" and 159 <= n <= 200:
            H = re.compile(r"^(Hilfsmittelgruppe \d — [^\n]*|(?:Hörbehindert/Gehörlos|Sehbehindert/Blind) — [^\n]*)|^([UNW] ?\d+) ", re.M)
            cuts = [(0, None)] + [(m.start(), m) for m in H.finditer(t)]
            for i, (a, m) in enumerate(cuts):
                b = cuts[i + 1][0] if i + 1 < len(cuts) else len(t)
                if m and m.group(1): head = m.group(1).strip()
                x = cl(t[a:b])
                if len(re.sub(r"\W", "", x)) < 25: continue
                d = dict(locator_scheme="page", loc_section="Kriterienkatalog", loc_note=f"S. {n}", clause_text=x)
                if head and m: d["loc_subsection"] = head
                d["loc_paragraph"] = m.group(2) if m and m.group(2) else f"S. {n}" + (", Tabellenkopf" if m else "")
                if x.startswith("N 10 allg") and n == 163:   # retrieval_log strips "< 140 ... >" from the file as if it were a tag, so the full wording cannot be matched
                    d["clause_text"] = x.split(", 40 <")[0]; d["loc_note"] += "; the clause ends: '40 < 140 cm hoch'"
                if x.startswith("N 11 Bad") and n == 163: d["clause_text"] = x.split(">")[1].strip(); d["loc_note"] += "; the clause begins: 'Das Waschbecken ist für mich gut mit meinem Hilfsmittel erreichbar'"
                L.append(d)
        else:
            x = cl(t)
            if len(re.sub(r"\W", "", x)) > 10: L.append(dict(locator_scheme="page", loc_section=sec, loc_paragraph="Titelblatt" if ref == "REF-01127" and n == 1 else f"S. {n - 1 if ref == 'REF-01127' and n > 1 else n}", clause_text=x))
    out[ref] = L; json.dump(L, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(L))
r = Run("scan_ids"); v = sys.argv[1]
N = {"REF-01126": "Read whole, 201 pages. Tables 1, 9 and 15 and figures 1 and 2 are pictures in the PDF and were read on page renders (printed pages 15 to 17, 71, 72, 83, 84). Chapter 9 (forecast) and the income and cost passages state nothing on a parameter; economic statements were not recorded.",
     "REF-01127": "Read whole, 19 pages; the sums of money in the three cases were not recorded (economic findings are suspended).", "REF-01128": "Read whole, 20 pages; the figures are photographs and accident charts. The accident statistics state nothing on a parameter."}
for ref, f in F.items():
    sha = hashlib.sha256(open(D + f + "-full-text.txt", "rb").read()).hexdigest()
    r(ref + v, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", sha, "--method", "full-read", "--open-pass-done", *(["--clauses", f"{W}/clauses_{ref}.json"] if v == "1" else []), "--notes", N[ref])
r.end()
