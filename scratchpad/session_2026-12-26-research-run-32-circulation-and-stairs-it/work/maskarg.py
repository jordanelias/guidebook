"""Masks, in the committed copies, the search pattern that one check of the author's typed: the argument after 'xargs -r grep -lE'. Then counts what is left and any address-shaped string."""
import glob, re
S = open("scratchpad/CURRENT").read().strip()
F = glob.glob("transcripts/harness_012001d7*/**/*.jsonl", recursive=True) + glob.glob(f"scratchpad/{S}/*.jsonl")
P = re.compile(r'(xargs -r grep -lE )(\\*")(.*?)(\\*")')
A = re.compile(r"[\w.%+-]+@(?!anthropic)[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}")
parts = set()
for f in F:
    for m in P.finditer(open(f, encoding="utf8").read()): parts |= {x for x in re.split(r"\|", m[3]) if len(x) > 3 and "mask" not in x}
for f in F:
    t = open(f, encoding="utf8").read(); n = P.sub(r"\1\2<masked>\4", t)
    for x in parts: n = n.replace(x, "<masked>")
    if n != t: open(f, "w", encoding="utf8").write(n)
    print(f[-40:], "changed" if n != t else "same", "address-shaped:", len(A.findall(n)))
