"""Section 7 agreement check for governance/glossary.md (written for the repair after adversarial pass 2).

Reads the entries (### headings before "## 7.") and the section 7 items ("N. **name** — …", every bold run that
equals an entry heading counts as naming it). Prints, under each heading, what disagrees; an empty heading agrees.
  A  an item names an entry whose Status does not point at that item
  B  a Status points at an item that does not name the entry, or at no such item
  C  an OWNER DECISION NEEDED status with no pointer
  D  an entry whose body states an open question ("open", "[OPEN]", "not yet ruled", "undecided",
     "no ruled replacement", "not ruled", "not settled", "unproven" excluded) with neither a Status pointer nor an
     item naming it
  E  item numbering not 1..n, or an item naming no entry
Usage: python3 agree_check.py [glossary]"""
import re
import sys

G = sys.argv[1] if len(sys.argv) > 1 else 'governance/glossary.md'
text = open(G).read()
body, _, sec7 = text.partition('\n## 7.')
entries = {}
for m in re.finditer(r'\n### ([^\n]+)\n((?:(?!\n### |\n## ).)*)', body, re.S):
    head, blk = m.group(1).strip(), m.group(2)
    st = re.search(r'^- \*\*Status:\*\* (.*)$', blk, re.M)
    status = st.group(1) if st else ''
    ptr = re.search(r'section 7 items? ([0-9][0-9, and]*)', status)
    nums = set(int(n) for n in re.findall(r'\d+', ptr.group(1))) if ptr else set()
    entries[head] = (status, nums, blk)

items = {}
order = []
for m in re.finditer(r'^(\d+)\. (.*)$', sec7, re.M):
    n = int(m.group(1))
    order.append(n)
    items[n] = set(b for b in re.findall(r'\*\*(.+?)\*\*', m.group(2)) if b in entries)

A = [(n, h) for n, hs in items.items() for h in sorted(hs) if n not in entries[h][1]]
B = [(h, n) for h, (s, ns, _) in entries.items() for n in sorted(ns) if h not in items.get(n, set())]
C = [h for h, (s, ns, _) in entries.items() if s.startswith('OWNER DECISION NEEDED') and not ns]
OPEN = re.compile(r'\[OPEN\]|\bopen\b|not yet ruled|undecided|no ruled replacement|\bnot ruled\b|not settled',
                  re.I)
named = set(h for hs in items.values() for h in hs)
D = []
for h, (s, ns, blk) in entries.items():
    lines = [l for l in blk.split('\n') if not l.startswith('- **Status:**')]
    hit = [mm.group(0) for l in lines for mm in OPEN.finditer(re.sub(r'`[^`]*`', '', l))]  # code spans are names
    if hit and not ns and h not in named:
        D.append((h, sorted(set(x.lower() for x in hit))))
E = []
if order != list(range(1, len(order) + 1)):
    E.append(('numbering', order))
E += [('names no entry', n) for n, hs in items.items() if not hs]

for name, rows in (('A item names entry, Status lacks item', A), ('B Status points at item that lacks entry', B),
                   ('C OWNER DECISION NEEDED without pointer', C), ('D open question without pointer', D),
                   ('E numbering / empty items', E)):
    print(f'== {name}: {len(rows)}')
    for r in rows:
        print('  ', r)
print(f'entries {len(entries)}, items {len(items)}')
