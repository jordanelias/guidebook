"""Print every file:line, PS:N and quoted ledger heading in governance/glossary.md against its target.
Flags: MISSING (no such file), RANGE (line beyond end), BLANK (target line empty), NOHEAD (quoted heading not a
ledger heading), TRUNC (a heading prefix quoted without a trailing ellipsis). Usage: python3 cite_check.py [glossary]"""
import re, sys, os
g = sys.argv[1] if len(sys.argv) > 1 else 'governance/glossary.md'
txt = open(g).read()
PS = 'references/project-standards.md'
lines = {}
def L(f):
    if f not in lines:
        lines[f] = open(f, errors='replace').read().split('\n') if os.path.isfile(f) else None
    return lines[f]
bad = n = 0
def show(tag, f, a, b, gl):
    global bad, n
    n += 1
    ls = L(f)
    if ls is None:
        print(f'MISSING G{gl} {f}:{a}'); bad += 1; return
    for k in range(a, b + 1):
        if k > len(ls):
            print(f'RANGE   G{gl} {f}:{k}'); bad += 1; return
        s = ls[k - 1].strip()
        flag = 'BLANK  ' if not s else 'ok     '
        if not s: bad += 1
        print(f'{flag} G{gl} {tag}{f}:{k} | {s[:110]}')
for gl, line in enumerate(txt.split('\n'), 1):
    # file:N[-M] then optional `, :N[-M]` continuations
    for m in re.finditer(r'`?([\w./\-]+\.(?:md|py|yaml|sql|json|tsv))(?:`)?:(\d+)(?:-(\d+))?((?:`?,\s*`:\d+(?:-\d+)?`)*)', line):
        f, a, b, rest = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2)), m.group(4)
        show('', f, a, b, gl)
        for c in re.finditer(r':(\d+)(?:-(\d+))?', rest):
            show('', f, int(c.group(1)), int(c.group(2) or c.group(1)), gl)
    for m in re.finditer(r'PS:(\d+)(?:-(\d+))?', line):
        show('PS ', PS, int(m.group(1)), int(m.group(2) or m.group(1)), gl)
heads = [l[3:].strip() for l in L(PS) if l.startswith('## ')]
hn = 0
def accept(q):
    q = q.strip()
    if q in heads: return 'full'
    if q.endswith('…'):
        pre = q[:-1].strip()
        if any(h.startswith(pre) for h in heads): return 'trailing…'
    if '…' in q:
        pre, post = [x.strip() for x in q.split('…', 1)]
        if any(h.startswith(pre) and post in h for h in heads): return 'mid…'
    return None
for gl, line in enumerate(txt.split('\n'), 1):
    for m in re.finditer(r'"(?=(?:Owner|Delegated|Unification|Convention|Registration|Referral|Recording|Status lines|Register entries) )', line):
        s = line[m.end():m.end() + 500]
        ends = [k for k, ch in enumerate(s) if ch == '"']
        hn += 1
        got = None
        for e in ends:
            r = accept(s[:e])
            if r: got = (r, s[:e]); break
        if got:
            print(f'ok      G{gl} HEAD {got[0]} | {got[1][:110]}')
            continue
        first = s[:ends[0]] if ends else s
        if any(h.startswith(first.strip()) for h in heads):
            print(f'TRUNC   G{gl} HEAD | {first[:110]}')
        else:
            print(f'NOHEAD  G{gl} HEAD | {first[:110]}')
        bad += 1
print(f'CHECKED line citations {n}, headings {hn}; flagged {bad}')
