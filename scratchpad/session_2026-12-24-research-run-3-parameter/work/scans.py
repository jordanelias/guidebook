"""Clause inventories (one clause a page) and the readings of the three sources; then the targeted readings of REF-01120 at the two parameters minted after its last reading."""
import re, sys, hashlib
from lib import *
D = f"{R}/retrieval-log/{S}/"; cl = lambda s: re.sub(r"\s+", " ", s.replace("\u00ad", "")).strip()
F = {"REF-01133": ("21b00e9c47232047", 0), "REF-01134": ("b00b847dba17bba0", 0), "REF-01135": ("c6ffae20082bb104", 250)}
SEC = {"REF-01133": [(1,"Titel"),(2,"Inhalt"),(3,"1"),(4,"2"),(5,"3"),(9,"4 und 5"),(10,"6"),(12,"7"),(13,"8"),(18,"9"),(20,"10"),(24,"11"),(25,"12"),(27,"13"),(30,"14"),(31,"15"),(32,"16"),(33,"Anhang AGU")],
       "REF-01134": [(1,"1"),(2,"2"),(3,"2 und 3"),(4,"3"),(6,"Aktennotiz 29.06.2017"),(9,"Stellungnahme Inclusion Handicap 11.05.2016 (Bild)")], "REF-01135": [(1,"1 und 2"),(2,"3 und 4"),(4,"5"),(7,"6 und 7"),(8,"7, 8 und 9"),(9,"9")]}
NOTE = {"REF-01133": "Read whole, 42 pages. The force curves of the annexed trial (pp. 38 to 41) are charts without a table; no figure was read off them. Weights of people, forces a helper can give, friction values and the shape of push handles state nothing on a parameter held.",
        "REF-01134": "Read whole, 11 pages; the annexed statement of Inclusion Handicap (pp. 9 to 11) is a picture and was read on page renders.",
        "REF-01135": "Read whole, 9 pages. It builds a map of street slopes from official terrain data; it tested nothing with people."}
r = Run("scan_ids")
for ref, (f, off) in F.items():
    p = re.split(r"\[PDF page (\d+) of \d+\]\n", open(D + f + "-full-text.txt", encoding="utf8").read())[1:]; L = []
    for n, t in ((int(p[i]), cl(p[i + 1])) for i in range(0, len(p), 2)):
        if len(re.sub(r"\W", "", t)) > 10: L.append(dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= n][-1], loc_paragraph=f"S. {n + off}", clause_text=t))
    json.dump(L, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0)
    sha = hashlib.sha256(open(D + f + "-full-text.txt", "rb").read()).hexdigest()
    r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", sha, "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
r.end()
for p in (66, 67):
    r(f"old.{p}", "record-scan", "--ref-id", "REF-01120", "--mode", "targeted", "--target-parameter-id", p, "--text-scope", "partial", "--file-sha256", "7acfa324da5acf41645bc6c38d3d2ca6d359ad4b476e9aa87dd81b963f263abd", "--method", "full-read", "--notes", "For the refiling that GAP-681 asks for: the whole text was searched for Neigung, Gefälle and Steigung, which stand only in Anhang A1.8 (2) and (3), and those clauses were read. The rest was read whole by run 1, before this parameter existed.")
r.end()
