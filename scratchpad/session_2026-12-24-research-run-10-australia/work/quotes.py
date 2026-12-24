"""Finds a quote in a source's full text and says on which PDF page it stands, so no page is typed by hand."""
import re
R = "/home/user/guidebook"; S = open(R + "/scratchpad/CURRENT").read().strip()
F = {"REF-01178": f"{S}/444af218b645aead", "REF-01179": f"{S}/a6c0daf8c1fdb9c7", "REF-01028": "session_2026-12-06-visual-aids-wayfinding/6c3b1865d0b18bd1"}
n = lambda s: re.sub(r"\s+", " ", s.replace("\u00ad", "")).strip()
P = {}
for ref, h in F.items():
    p = re.split(r"\[PDF page (\d+) of \d+\]\n", open(f"{R}/retrieval-log/{h}-full-text.txt", encoding="utf8").read())
    P[ref] = {int(p[i]): n(p[i + 1]) for i in range(1, len(p), 2)}
def where(ref, q, fr=1):
    hit = [k for k, t in P[ref].items() if k >= fr and n(q) in t]
    if not hit: raise LookupError(f"NOT FOUND {ref}: {q}")
    return f"{'manuscript ' if ref == 'REF-01179' else ''}p. {hit[0]}"
LIG = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl"}
def raw(ref, q):
    """The passage as the file writes it, ligatures included, found by a quote typed without them."""
    q = n(q)
    for t in P[ref].values():
        if q in t: return q
        f, at = "", []
        for i, ch in enumerate(t): z = LIG.get(ch, ch); f += z; at += [i] * len(z)
        k = f.find(q)
        if k >= 0: return t[at[k]:at[k + len(q) - 1] + 1]
    raise LookupError(f"NOT FOUND {ref}: {q}")
