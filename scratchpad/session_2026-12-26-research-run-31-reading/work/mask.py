"""After preserve_transcripts.py and before a commit: masks mail addresses, and what was printed of members of the session paired with their impairments, in the copies to be committed. Works on the decoded strings, so every line stays valid JSON."""
import glob, json, re
S = open("scratchpad/CURRENT").read().strip()
A = re.compile(r"[\w.%+-]+@(?!anthropic)[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}")
B = re.compile(r"(?m)^.*(?:myopathie|Sirangsivi|Bourquin|Peermitarbeiterin|Garantir un accès réel).*$")
def walk(x):
    if isinstance(x, str): return B.sub("<members of the session: left out>", A.sub("<masked>", x)) if len(x) else x
    if isinstance(x, list): return [walk(y) for y in x]
    if isinstance(x, dict): return {k: walk(v) for k, v in x.items()}
    return x
for f in glob.glob("transcripts/harness_b7004d23*/**/*.jsonl", recursive=True) + glob.glob(f"scratchpad/{S}/*.jsonl"):
    out, bad = [], 0
    for l in open(f, encoding="utf8"):
        try: d = json.loads(l)
        except ValueError: bad += 1; out.append(l); continue
        m = walk(d); out.append(l if m == d else json.dumps(m, ensure_ascii=False, separators=(",", ":")) + "\n")
    open(f, "w", encoding="utf8").write("".join(out)); print(f[-46:], len(out), "invalid", bad)
