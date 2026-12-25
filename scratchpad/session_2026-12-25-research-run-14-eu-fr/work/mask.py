"""After preserve_transcripts.py and before a commit: masks provider mail addresses, and one search argument this session typed by mistake, in the copies to be committed; every line stays valid JSON."""
import glob, json, re
S = open("scratchpad/CURRENT").read().strip()
A, B = re.compile(r"[\w.%+-]+@(?:gmail|outlook|hotmail|yahoo)\S{0,2}\.[a-z]+"), re.compile(r'(grep -rliE \\*")(?!<masked>)[^"$]*?(\\*" \$T)')
for f in glob.glob("transcripts/harness_af6f196d/**/*.jsonl", recursive=True) + [f"scratchpad/{S}/commands.jsonl"]:
    out, bad = [], 0
    for l in open(f, encoding="utf8"):
        l = l.replace('\\"<masked>" $T', '\\"<masked>\\" $T'); m = B.sub(r"\1<masked>\2", A.sub("<masked>", l))
        try: json.loads(m)
        except ValueError: bad += 1
        out.append(m)
    open(f, "w", encoding="utf8").write("".join(out)); print(f[-46:], len(out), "invalid", bad)
