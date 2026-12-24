from rows_q import X; from quotes import *; import sys
sys.path.insert(0, R + "/scripts/research"); sys.path.insert(0, R + "/scripts"); import retrieval_log as rl
nq = rl.normalise_quote; s = set(); bad = 0
for x in X:
    if x[0] in s: print("DUP", x[0])
    s.add(x[0])
    try: q, p = find(x[1], x[3])
    except LookupError as e: print(x[0], e); bad += 1; continue
    v = x[7] if isinstance(x[7], str) else None
    if v and nq(v) not in nq(q): print("VALUE", x[0], v, "::", q); bad += 1
    if len(x) > 9 or x[1] == SG: pass
    print(x[0], p, len(q), "|", q[:110], "...", q[-60:])
print(len(X), "bad", bad)
