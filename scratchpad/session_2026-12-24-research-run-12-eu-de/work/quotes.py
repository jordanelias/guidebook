"""Finds a quote ('start|end' or whole) in a source's text and says on which PDF page it stands, so no page is typed by hand."""
import re
R = "/home/user/guidebook"; S = open(R + "/scratchpad/CURRENT").read().strip()
SG, EU, HG = "REF-00139", "REF-01192", "REF-01193"
F = {SG: "session_2026-10-30-ramp-spec-pages-rebuild/846c3044c1745df7-full-text.txt", EU: f"{S}/a4b8d4839e003479-full-text.txt", HG: f"{S}/4c717b94ef9de69b-full-text.txt"}
sp = lambda s: re.sub(r"\s+", " ", re.sub(r"\xad\s*", "", s)).strip()
P, RAW = {}, {}
for ref, h in F.items():
    p = re.split(r"\[PDF page (\d+) of \d+\]\n", open(f"{R}/retrieval-log/{h}", encoding="utf8").read())
    RAW[ref] = {int(p[i]): sp(p[i + 1]) for i in range(1, len(p), 2)}
    P[ref] = {int(p[i]): re.sub(r" ?▼[BM]\d? ?", " ", sp(p[i + 1])) if ref == EU else sp(p[i + 1]) for i in range(1, len(p), 2)}
def find(ref, q, page=None):
    a, _, b = q.partition("|")
    for k, t in P[ref].items():
        if page and k != page or ref == SG and k < 9: continue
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
    for x in re.split(r"; (?=[TNV\d])", s):
        x, _, suf = x.partition("@") if not re.match(r"[TV]", x) else (x, "", "")
        m = re.match(r"(N:\w+|\d+)(>=|<=|<>|=)(\S+(?: to \S+)?) (.+)$", x)
        if m: yield (m[1], m[3], m[4], "between" if m[2] == "<>" else m[2], suf)
        else: t, _, w = x.partition(":") if x[0] == "T" else (x[:x.index(":", 2)], 0, x[x.index(":", 2) + 1:]); yield (t, w)
def opts(s):
    o = dict(re.findall(r"(\w+)=(.+?)(?= \w+=|$)", s or "")); o["rec"] = "rec" in (s or "").split(); o["fig"] = "fig" in (s or "").split(); return o
