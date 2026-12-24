from quotes import *; from rows import *; import sys
sys.path[:0] = [R + "/scripts/research", R + "/scripts"]; import retrieval_log as rl
nq = rl.normalise_quote; bad = n = 0
for rows, ref in ((AMR, AM), (DAR, DA), (DCR, DC)):
    raw = nq(open(f"{R}/retrieval-log/{F[ref]}", encoding="utf8").read())
    for x in rows:
        try: t, p = find(ref, x[2])
        except LookupError as e: print(x[0], e); bad += 1; continue
        if nq(t) not in raw: print("NOTRAW", x[0], t[:150]); bad += 1
        if len(t) > 420: print("LONG", x[0], len(t))
        for v in x[6] if isinstance(x[6], list) else [x[6]]:
            n += 1
            if isinstance(v, str) and nq(v) not in nq(t): print("WORDS", x[0], v, "::", t[:200]); bad += 1
            if isinstance(v, tuple):
                for d in re.findall(r"\d+(?:\.\d+)?", v[0]):
                    if d not in t and not (len(v) > 4 and v[4] in t): print("NUM", x[0], v, t[:200]); bad += 1
        if "--v" in sys.argv: print(x[0], p, t, "\n")
        if len(x) > 8 and sorted(re.findall(r"\d+", t)) != sorted(re.findall(r"\d+", x[8])): print("TRNUM", x[0])
print(n, "bad", bad)
