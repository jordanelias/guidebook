"""Finds a quote in a source's full text and says on which PDF page it stands, so no page is typed by hand."""
import re, os, glob
R = "/home/user/guidebook"; S = open(R + "/scratchpad/CURRENT").read().strip()
F = {"REF-01161": "a3da4a3d308e380c", "REF-01162": "62d860caf9d9d014", "REF-01106": "5cac48072b99d173"}
n = lambda s: re.sub(r"\s+", " ", s.replace("\u00ad", "")).strip()
P = {}
for ref, h in F.items():
    p = re.split(r"\[PDF page (\d+) of \d+\]\n", open(f"{R}/retrieval-log/{S}/{h}-full-text.txt", encoding="utf8").read())
    P[ref] = {int(p[i]): n(p[i + 1]) for i in range(1, len(p), 2)} if len(p) > 1 else {0: n(p[0])}
def page(ref, q):
    hit = [k for k, t in P[ref].items() if n(q) in t]
    if not hit: raise SystemExit(f"NOT FOUND {ref}: {q}")
    return hit
def where(ref, q, last=False):
    k = page(ref, q)[-1 if last else 0]
    return "" if ref == "REF-01106" else f"printed p. {k - 1} (PDF p. {k})" if ref == "REF-01161" else f"printed p. {k - 12} (PDF p. {k})" if k > 12 else f"front matter (PDF p. {k})"
