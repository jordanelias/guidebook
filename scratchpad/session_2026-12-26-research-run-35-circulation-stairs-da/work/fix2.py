"""The faults of the second round. Edits the rows files once, withdraws and corrects. Resumable: fix2_ids.json."""
from lib import *
r = Run("fix2_ids"); X = "source_value_extractions"; ids = lambda f: json.load(open(f"{W}/row_ids_{f}.json"))
def text(f, tag, *p):
    fn = f"{W}/rows_{f}.txt"; s = open(fn, encoding="utf8").read(); m = re.search(rf"(?ms)^@{tag} .*?(?=\n\s*\n@|\Z)", s); b = m[0]
    for a, z in p:
        if z in b: continue
        assert a in b, (tag, a); b = b.replace(a, z)
    open(fn, "w", encoding="utf8").write(s[:m.start()] + b + s[m.end():])
text("C", "h36", ("R {own}", "R {fi}"), ("REF-01270\nE", "REF-01270\nH an edge without branches § risikoen for grene i øjenhøjde og risikoen for, at blindestokke sidder fast § unnamed § unnamed\nE"))
text("X", "x3", ("S T138", "S T194")); text("X", "x4", ("S T138", "S T194"))
text("X", "x5", ("across a walking zone\n", "across a walking zone; where a grating is not possible, the channel as flat and rounded as possible\n"))
text("E", "w4", ("C {k}\n", "C {k}; only if shared space is chosen, after careful thought whether it is the best solution\n"))
text("E", "w11", ("(cognitive impairments)\n", "(cognitive impairments); the marks are means for all the people these teachers had taught, with and without a further impairment\n"))
text("Y", "y2", ("S T436", "S T010"))
text("Y", "y10", ("who had one too\n", "who had one too; the marks are means for all the people these teachers had taught, with and without a further impairment; blind means completely and practically blind together\n"))
for f, t in (("C", "h36"), ("X", "x3"), ("X", "x4"), ("Y", "y2")):
    d = ids(f); k = f"x{f}{t}"
    if k not in r.d and r(k, "retire-extraction", "--extraction-id", d[t]["extraction_id"], "--reason", "A second reader found the subject or the harm mark wrong; written again"):
        for q in [z for z in d if z == t or z.startswith(t + ".")]: d["withdrawn2 " + q] = d.pop(q)
        json.dump(d, open(f"{W}/row_ids_{f}.json", "w"), ensure_ascii=False, indent=0)
src = open(W + "/load.py", encoding="utf8").read(); ns = {}; exec("import re, os, json\n" + src[src.index("AB = dict"):src.index("def sp(t)")], ns)
for f, t in (("X", "x5"), ("E", "w4"), ("E", "w11"), ("Y", "y10")):
    b = re.search(rf"(?ms)^@{t} .*?^C (.*?)$", open(f"{W}/rows_{f}.txt", encoding="utf8").read())[1]
    r("s" + t, "correct-cell", "--table", X, "--row", ids(f)[t]["extraction_id"], "--set", "setting=" + re.sub(r"\{(\w+)\}", lambda m: ns["PH"][m[1]], b), "--reason", "The second reader found a condition of the source left out")
r.end()
