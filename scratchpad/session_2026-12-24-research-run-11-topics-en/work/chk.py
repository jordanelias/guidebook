from quotes import *; import rows_o, sys
sys.path.insert(0, R + "/scripts/research"); sys.path.insert(0, R + "/scripts"); import retrieval_log as rl
nq = rl.normalise_quote; bad = n = 0; seen = set()
for tag, it, q, st, g, en, tg, o in rows_o.X:
    if tag in seen: print("DUP", tag)
    seen.add(tag)
    try: t, p = find(KR, q, o.get("pg"))
    except LookupError as x: print(tag, x); bad += 1; continue
    n += len(tg)
    if len(t) > 330 or "--v" in sys.argv: print(tag, p, len(t), t)
    for x in tg:
        if len(x) == 2 and nq(x[1]) not in nq(t): print("WORDS", tag, x[1], "::", t); bad += 1
    a = sorted(re.findall(r"\d+(?:\.\d+)?", t)); b = sorted(re.findall(r"\d+(?:\.\d+)?", en))
    if a != b: print("NUM", tag, a, b)
print("rows", n, "bad", bad)
