"""Finds a quote in a source's full text and says on which PDF page it stands, so no page is typed by hand."""
import re
R = "/home/user/guidebook"; S = open(R + "/scratchpad/CURRENT").read().strip()
F = {"REF-01172": f"{S}/c02bbacd03f4ae45", "REF-01173": f"{S}/9dbbb4b9a6c78141", "REF-00992": "session_2026-10-30-rest-landing-parameter/0e5d4dee25b341f4"}
n = lambda s: re.sub(r"\s+", " ", s.replace("\u00ad", "")).strip()
P = {}
for ref, h in F.items():
    p = re.split(r"\[PDF page (\d+) of \d+\]\n", open(f"{R}/retrieval-log/{h}-full-text.txt", encoding="utf8").read())
    P[ref] = {int(p[i]): n(p[i + 1]) for i in range(1, len(p), 2)}
def page(ref, q):
    hit = [k for k, t in P[ref].items() if n(q) in t]
    if not hit: raise SystemExit(f"NOT FOUND {ref}: {q}")
    return hit
def where(ref, q, last=False):
    k = page(ref, q)[-1 if last else 0]
    return f"printed p. {k - 2} (PDF p. {k})" if ref == "REF-00992" else f"PDF p. {k}" if ref == "REF-01172" else f"p. {k}"
