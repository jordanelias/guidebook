"""Finds a quote in a source's text and says on which PDF page it stands, so no page is typed by hand. A quote is typed as 'start|end' (or whole) and comes out as the file has it: a line break inside a word leaves no blank, one between words keeps the blank the file has."""
import re
R = "/home/user/guidebook"; S = open(R + "/scratchpad/CURRENT").read().strip()
KR, BA, HE = "REF-01031", "REF-01185", "REF-01186"
F = {KR: "session_2026-10-01-research-batch-23/b71c64f1a9b3125f-text.txt", BA: f"{S}/f8eefdfef9ed9d5c-full-text.txt", HE: f"{S}/56452fb0e3a3e91e-full-text.txt"}
sp = lambda s: re.sub(r"\s+", " ", s).strip()
P = {}
for ref, h in F.items():
    p = re.split(r"\[PDF page (\d+) of \d+\]\n", open(f"{R}/retrieval-log/{h}", encoding="utf8").read())
    P[ref] = {int(p[i]): sp(p[i + 1].replace("\n", "" if ref == KR else " ")) for i in range(1, len(p), 2)}
def find(ref, q, page=None):
    a, _, b = q.partition("|")
    for k, t in P[ref].items():
        if page and k != page: continue
        i = t.find(a)
        if i < 0: continue
        j = t.find(b, i + (0 if not b else len(a))) if b else i
        if j < 0: continue
        return t[i:j + len(b or a)], k
    raise LookupError(f"NOT FOUND {ref}: {q}")
