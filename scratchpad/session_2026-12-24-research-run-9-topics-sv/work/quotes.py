"""Finds a quote in a source's full text and says on which PDF page it stands, so no page is typed by hand."""
import re
R = "/home/user/guidebook"; S = open(R + "/scratchpad/CURRENT").read().strip()
F = {"REF-01176": f"{S}/3fd7bef476415ceb", "REF-01175": f"{S}/e4cf2c2b4bcb825e", "REF-00987": "session_2026-12-06-visual-aids-wayfinding/7925d75c58cde555"}
n = lambda s: re.sub(r"\s+", " ", s.replace("\u00ad", "")).strip()
P = {}
for ref, h in F.items():
    p = re.split(r"\[PDF page (\d+) of \d+\]\n", open(f"{R}/retrieval-log/{h}-full-text.txt", encoding="utf8").read())
    P[ref] = {int(p[i]): n(p[i + 1]) for i in range(1, len(p), 2)}
def page(ref, q, fr=1):
    hit = [k for k, t in P[ref].items() if k >= fr and n(q) in t]
    if not hit: raise SystemExit(f"NOT FOUND {ref}: {q}")
    return hit
def where(ref, q, fr=1):
    k = page(ref, q, fr)[0]
    return f"printed p. {k - 4} (PDF p. {k})" if ref == "REF-00987" else f"p. {k}" if ref == "REF-01176" else f"PDF p. {k}"
