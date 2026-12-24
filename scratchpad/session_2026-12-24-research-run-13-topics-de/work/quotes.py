"""Finds a quote ('start|end' or whole) in a source's text and says on which PDF page it stands, so no page is typed by hand."""
import re
R = "/home/user/guidebook"; S = open(R + "/scratchpad/CURRENT").read().strip()
AM, DA, DC = "REF-00468", "REF-01194", "REF-01195"
F = {AM: "session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt", DA: f"{S}/540d4520722a7012-full-text.txt", DC: f"{S}/e5979ec7edce6ec5-full-text.txt"}
sp = lambda s: re.sub(r"\s+", " ", re.sub(r"\xad\s*", "", s)).strip()
de = lambda s: re.sub(r"(?<=[a-zäöüß])- (?!und |oder |bzw)(?=[a-zäöüß])", "", re.sub(r"ﬁ ?", "fi", re.sub(r"ﬀ ?", "ff", s))).replace("Besucher*innen", "Besucher*innen")
P, RAW = {}, {}
for ref, h in F.items():
    p = re.split(r"\[PDF page (\d+) of \d+\]\n", open(f"{R}/retrieval-log/{h}", encoding="utf8").read())
    RAW[ref] = {int(p[i]): sp(p[i + 1]) for i in range(1, len(p), 2)}
    P[ref] = {k: t if ref == AM else de(t) for k, t in RAW[ref].items()}
def find(ref, q, page=None):
    a, _, b = q.partition("|")
    for k, t in P[ref].items():
        if page and k != page: continue
        i = t.find(a)
        if i < 0: continue
        j = t.find(b, i + len(a) - 1) if b else i
        if j < 0: continue
        return t[i:j + len(b or a)], k
    raise LookupError(f"NOT FOUND {ref}: {q}")
