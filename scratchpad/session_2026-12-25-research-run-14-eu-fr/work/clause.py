"""Does each Portuguese quote stand under the clause its row names? Reads the last clause number before the quote."""
from quotes import *
s = " ".join(t for k, t in P[PT].items() if k >= 7)
for x in rows("rows_p"):
    t, p = find(PT, x[2]); i = s.find(t); assert s.count(t[:60]) >= 1
    m = re.findall(r"(?<![\d.])([1-4]\.\d{1,2}\.\d{1,2}) —", s[:i + 9]); want = x[1].split()[0].rstrip(",")
    n = re.findall(r"(?<![\d.])([1-4]\.\d{1,2}\.\d{1,2}) —|(?<![\d,.])(\d)\) ", s[:i + 3]); sub = n[-1][1]
    w2 = re.search(r" (\d)\)", x[1])
    if m[-1] != want or (w2 and sub and sub != w2[1]): print(x[0], x[1], "found", m[-1], sub, t[:80])
    if s.count(t) > 1: print("TWICE", x[0], s.count(t), t[:90])
