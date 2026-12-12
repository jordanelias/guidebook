"""List every say "X" in governance/glossary.md and whether X occurs in a tracked file outside the glossary
and the scratchpad (case-insensitive, fixed string). Usage: python3 say_check.py [glossary path]"""
import re, subprocess, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'governance/glossary.md'
txt = open(path).read()
says = []
for m in re.finditer(r'say\s+((?:"[^"]+"|`[^`]+`)(?:\s*(?:,|or|and)\s*(?:"[^"]+"|`[^`]+`))*)', txt):
    for q in re.findall(r'"([^"]+)"|`([^`]+)`', m.group(1)):
        says.append(q[0] or q[1])
seen = {}
for s in says:
    if s in seen: continue
    r = subprocess.run(['git', 'grep', '-l', '-i', '-F', '-e', s, '--', ':/', ':!governance/glossary.md', ':!scratchpad/', ':!transcripts/'],
                       capture_output=True, text=True)
    files = [f for f in r.stdout.split('\n') if f]
    seen[s] = files
    print(('HIT ' if files else 'NONE') + f'\t{len(files)}\t{s}\t{" ".join(files[:3])}')
