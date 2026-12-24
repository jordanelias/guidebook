from quotes import *; import sys
sys.path[:0] = [R + "/scripts/research", R + "/scripts"]; import retrieval_log as rl
nq = rl.normalise_quote; bad = n = 0
num = lambda s: sorted(re.findall(r"\d+", s))
for name, ref in (("rows_s", SG), ("rows_t", EU), ("rows_h", HG)):
    raw = nq(open(f"{R}/retrieval-log/{F[ref]}", encoding="utf8").read()); seen = set()
    for x in rows(name):
        tag, cl, q = x[:3]
        if len(x) < 6: print("SHORT", x[:2]); bad += 1; continue
        if tag in seen: print("DUP", tag)
        seen.add(tag)
        try: t, p = find(ref, q)
        except LookupError as e: print(tag, e); bad += 1; continue
        if nq(t) not in raw: print("NOTRAW", tag, p, t[:200]); bad += 1
        if "--v" in sys.argv or len(t) > 420: print(tag, p, len(t), t[:600])
        for z in targets(x[5]):
            n += 1
            if len(z) == 2:
                if nq(z[1]) not in nq(t) or not z[1]: print("WORDS", tag, z, "::", t[:200]); bad += 1
            elif not opts(x[6] if len(x) > 6 else "").get("words") and any(d not in num(t.replace("1 200", "1200").replace("1 500", "1500")) for d in num(z[1])): print("NUM", tag, z, t[:200]); bad += 1
        if len(x) > 7 and num(t) != num(x[7]): print("TRNUM", tag, num(t), num(x[7]))
print("targets", n, "bad", bad)
