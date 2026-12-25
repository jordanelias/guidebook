"""Finds a quote ('start|end' or whole) in a source's text and says on which PDF page it stands, so no page is typed by hand."""
import re
R = "/home/user/guidebook"; S = open(R + "/scratchpad/CURRENT").read().strip()
TP, QW, DD = "REF-01070", "REF-01214", "REF-01215"
F = {TP: "session_2026-12-06-visual-aids-wayfinding/a4994db43e55fd3b-full-text.txt", QW: f"{S}/d74c6f6adcc70d03-full-text.txt", DD: f"{S}/12052d156f917bb9-full-text.txt"}
sp = lambda s: re.sub(r"\s+", " ", re.sub(r"\xad\s*", "", s)).strip()
de = lambda s: re.sub(r"(?<=[a-z])- (?=[a-z])", "", s)
P, RAW = {}, {}
for ref, h in F.items():
    p = re.split(r"\[PDF page (\d+) of \d+\]\n", open(f"{R}/retrieval-log/{h}", encoding="utf8").read())
    RAW[ref] = {int(p[i]): sp(p[i + 1]) for i in range(1, len(p), 2)}
    P[ref] = {k: de(t) if ref == DD else t for k, t in RAW[ref].items()}
def find(ref, q, page=None):
    if q[0] == "=": return q[1:], page
    a, _, b = q.partition("|")
    for k, t in P[ref].items():
        if page and k != page or ref == TP and k < 7 or ref == QW and k < 20: continue
        i = t.find(a)
        if i < 0: continue
        j = t.find(b, i + len(a) - 1) if b else i
        if j < 0: continue
        return t[i:j + len(b or a)], k
    raise LookupError(f"NOT FOUND {ref}: {q}")
def rows(name):
    for l in open(f"{R}/scratchpad/{S}/work/{name}.txt", encoding="utf8"):
        if l.strip() and l[0] != "#": yield [x.strip() for x in l.rstrip("\n").split(" § ")]
def targets(s):
    for x in re.split(r"; (?=T\d{3}:|V:|N:|P\d+:|\d+[<>=])", s):
        x, _, suf = x.partition("@") if not re.match(r"[TVP]", x) else (x, "", "")
        m = re.match(r"(N:\w+|\d+)(>=|<=|<>|<|>|=)(\S+(?: to \S+)?) (.+)$", x)
        if m: yield (m[1], m[3], m[4], "between" if m[2] == "<>" else m[2], suf)
        else: t, _, w = x.partition(":") if x[0] in "TP" else (x[:x.index(":", 2)], 0, x[x.index(":", 2) + 1:]); yield (t, w)
def opts(s):
    o = dict(re.findall(r"(\w+)=(.+?)(?= \w+=|$)", s or "")); o["rec"] = "rec" in (s or "").split(); o["fig"] = "fig" in (s or "").split(); return o
