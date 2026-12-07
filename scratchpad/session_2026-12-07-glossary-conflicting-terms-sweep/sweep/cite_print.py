"""Independent citation check for governance/glossary.md (written for the repair after adversarial pass 2).

For every `path:N[-M]` (with `, :N` continuations), every PS:N[-M] and every quoted ledger heading, print the
target line(s). Where a quoted phrase stands just before a line citation ("…" (PS:N), "…", `file:N`), test that
the phrase (each part between ellipses of 8+ characters, markdown stripped, case-folded) occurs within three lines
of the target; this is a sense check of the quotation, not a string match on the citation. Also test that every
backticked repository path without a line number exists.

Flags: MISSING (no such file), RANGE (beyond end), BLANK (empty target), QUOTE-MISS (quoted phrase not near the
target), NOHEAD (quoted heading is no ledger heading), NOPATH (backticked path absent).
Usage: python3 cite_print.py [glossary] [--quiet]   (--quiet prints flagged lines only)"""
import os
import re
import sys

args = [a for a in sys.argv[1:] if not a.startswith('--')]
QUIET = '--quiet' in sys.argv
G = args[0] if args else 'governance/glossary.md'
PS = 'references/project-standards.md'
cache = {}


def lines_of(path):
    if path not in cache:
        cache[path] = open(path, errors='replace').read().split('\n') if os.path.isfile(path) else None
    return cache[path]


def norm(s):
    s = re.sub(r'[`*_]', '', s).lower()
    s = s.replace('“', '"').replace('”', '"').replace('’', "'")
    return re.sub(r'\s+', ' ', s).strip()


flags = {'MISSING': 0, 'RANGE': 0, 'BLANK': 0, 'QUOTE-MISS': 0, 'NOHEAD': 0, 'NOPATH': 0}
counts = {'line': 0, 'quote': 0, 'head': 0, 'path': 0}


def out(flag, msg):
    if flag != 'ok':
        flags[flag] += 1
    if flag != 'ok' or not QUIET:
        print(f'{flag:10} {msg}')


def check_line(gl, path, a, b, quote):
    counts['line'] += 1
    ls = lines_of(path)
    if ls is None:
        out('MISSING', f'G{gl} {path}:{a}')
        return
    if b > len(ls):
        out('RANGE', f'G{gl} {path}:{a}-{b} (file has {len(ls)})')
        return
    span = [ls[k - 1].strip() for k in range(a, b + 1)]
    for k, s in zip(range(a, b + 1), span):
        blank = not s and (a == b or not any(span))
        out('BLANK' if blank else 'ok', f'G{gl} {path}:{k} | {s[:120]}')
    if quote:
        counts['quote'] += 1
        window = norm(' '.join(re.sub(r'^\s*(?:>|--|#|-)\s?', '', l) for l in ls[max(0, a - 4):min(len(ls), b + 3)]))
        parts = [norm(p) for p in re.split(r'…|\.\.\.', quote) if len(norm(p)) >= 8]
        miss = [p for p in parts if p not in window]
        if parts and miss:
            out('QUOTE-MISS', f'G{gl} {path}:{a} quoted "{quote[:80]}" not within 3 lines')
        elif parts:
            out('ok', f'G{gl} {path}:{a} quote found: "{quote[:60]}"')


HEADSTART = r'(?:Owner|Delegated|Unification|Convention|Registration|Referral|Recording) '
PATH = r'([A-Za-z0-9_.][\w./\-]*\.(?:md|py|yaml|yml|sql|json|tsv|jsonl|sh))'
txt = open(G).read().split('\n')
for gl, line in enumerate(txt, 1):
    # line citations to files, with continuations `, :N`
    for m in re.finditer(r'`?' + PATH + r'`?:(\d+)(?:-(\d+))?((?:`?,\s*`?:\d+(?:-\d+)?`?)*)', line):
        path, a, b, rest = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2)), m.group(4)
        pre = line[:m.start()]
        q = re.search(r'"([^"]{8,})"[^"]{0,6}$', pre)
        check_line(gl, path, a, b, q.group(1) if q and not re.match(HEADSTART, q.group(1)) else None)
        for c in re.finditer(r':(\d+)(?:-(\d+))?', rest):
            check_line(gl, path, int(c.group(1)), int(c.group(2) or c.group(1)), None)
    for m in re.finditer(r'PS:(\d+)(?:-(\d+))?', line):
        pre = line[:m.start()]
        q = re.search(r'"([^"]{8,})"[^"]{0,6}$', pre)
        check_line(gl, PS, int(m.group(1)), int(m.group(2) or m.group(1)),
                   q.group(1) if q and not re.match(HEADSTART, q.group(1)) else None)
    # backticked repository paths without a line number
    for m in re.finditer(r'`([\w.\-]+/[\w./\-]*\.(?:md|py|yaml|yml|sql|json|tsv|db|sh))`(?!:\d)', line):
        counts['path'] += 1
        p = m.group(1)
        if 'YYYY' in p:
            continue
        out('ok' if os.path.exists(p) else 'NOPATH', f'G{gl} path {p}')

heads = [l[3:].strip() for l in lines_of(PS) if l.startswith('## ')]


def head_ok(q):
    q = q.strip()
    if q in heads:
        return True
    if '…' in q:
        pre, _, post = q.partition('…')
        pre, post = pre.strip(), post.strip(' ;')
        return any(h.startswith(pre) and (not post or post in h) for h in heads)
    return False


START = r'"(?=(?:Owner|Delegated|Unification|Convention|Registration|Referral|Recording) )'
for gl, line in enumerate(txt, 1):
    for m in re.finditer(START, line):
        rest = line[m.end():]
        ends = [k for k, ch in enumerate(rest) if ch == '"']
        counts['head'] += 1
        hit = next((rest[:e] for e in ends if head_ok(rest[:e])), None)
        if hit:
            out('ok', f'G{gl} HEAD | {hit[:110]}')
        else:
            out('NOHEAD', f'G{gl} HEAD | {(rest[:ends[0]] if ends else rest)[:110]}')

print(f"CHECKED line citations {counts['line']} (with a quoted phrase {counts['quote']}), "
      f"headings {counts['head']}, bare paths {counts['path']}; flags " +
      ', '.join(f'{k} {v}' for k, v in flags.items()))
