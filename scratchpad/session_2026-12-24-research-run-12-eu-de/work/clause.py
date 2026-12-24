"""Does each quote stand under the clause its row names? Reads the last clause number before the quote."""
from quotes import *
full = {r: " ".join(f"⟦{k}⟧{t}" for k, t in P[r].items() if not (r == SG and k < 9)) for r in P}
for name, ref, pat in (("rows_s", SG, r"(?<![\d.])\d\.\d{1,2}(?:\.\d{1,2}){1,2}(?=\s+(?:[A-Z(“]))"), ("rows_t", EU, r"(?<![\d.])[2-7](?:\.\d{1,2}){1,4}\.(?=\s+[A-ZÄÖÜ] ?[a-zäöü])")):
    for x in rows(name):
        t, p = find(ref, x[2]); s = full[ref]; i = s.find(t); m = [z for z in re.finditer(pat, s[:i + 8])][-1][0].rstrip(".")
        c = re.sub(r"[(,].*", "", re.sub(r"Advisory to |Figure.*", "", x[1])).strip()
        if c and not (c.startswith(m) or m.startswith(c)): print(x[0], "| row", x[1], "| found", m, "p", p)
