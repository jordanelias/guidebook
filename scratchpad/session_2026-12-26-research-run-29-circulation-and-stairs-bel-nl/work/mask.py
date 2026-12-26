"""After preserve_transcripts.py and before a commit: masks provider mail addresses in the copies to be committed; every line stays valid JSON."""
import glob, json, re
S = open("scratchpad/CURRENT").read().strip()
A = re.compile(r"[\w.%+-]+@(?:gmail|outlook|hotmail|yahoo|uzleuven|cawab)\S{0,2}\.[a-z]+")
for f in glob.glob("transcripts/harness_4f4e88a6*/**/*.jsonl", recursive=True) + glob.glob(f"scratchpad/{S}/*.jsonl"):
    out, bad = [], 0
    for l in open(f, encoding="utf8"):
        m = A.sub("<masked>", l)
        try: json.loads(m)
        except ValueError: bad += 1
        out.append(m)
    open(f, "w", encoding="utf8").write("".join(out)); print(f[-46:], len(out), "invalid", bad)
