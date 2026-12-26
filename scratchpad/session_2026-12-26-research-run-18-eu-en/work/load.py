"""Passes the cells of a rows file through db.py, one row at a time. Every judged cell stands in the row as its reader wrote it; this script fills none.
Row: @tag page place | Q quote start|end | S subject type § value § unit § comparator § as written | R role § root type § root ref § echo of § paradigm § device
| D words of a legend and its drawing, read on the page image | C setting | L identity icf need § basis (n named, c context) § words § reason | H harm label § quote § kind § stated | E English. Usage: load.py FILE REF [--dry N]"""
from lib import *
F = {"REF-01229": f"{S}/daf97867f02c67a7-full-text.txt", "REF-01230": f"{S}/47d0de40253e2e49-full-text.txt", "REF-01069": f"{S}/64a581c9dca20132-full-text.txt"}
IMG = f"retrieval-log/{S}/daf97867f02c67a7"
AB = dict(c="claim", f="finding", d="condition", ca="committee_assertion", un="untraced", su="stated_unmeasured", nd="not_device_scoped", NC="criteria of the Nordic countries (Denmark, Finland, Iceland, Norway and Sweden)")
def sp(t): return re.sub(r"\s+", " ", re.sub(r"\n[-\xad\uf0a7]+[ ]*(?=\n)", "", re.sub("[\uf0a7\x7f]", "", t))).strip()
def german(t): return sp(re.sub(r"(?<=[a-zäöüß/-])\n(?=[a-zäöüA-Z])", "", re.sub(r"\n[-\xad ]+(?=\n)", "", "\n" + t)))
name, ref = sys.argv[1:3]; ctxonly = sys.argv[3:] == ["ctx"]; dry = int(sys.argv[4]) if sys.argv[3:4] == ["--dry"] else 0
raw = open(f"{R}/retrieval-log/{F[ref]}", encoding="utf8").read()
if ref == "REF-01230": PG = {0: sp(raw)}
else: p = re.split(r"\[PDF page (\d+) of \d+\]\n", raw); PG = {int(p[i]): (german if ref == "REF-01069" else sp)(p[i + 1]) for i in range(1, len(p), 2)}
if ref == "REF-01229": PG[0] = sp(open(f"{R}/retrieval-log/{S}/22f988e4d3dae78d-full-text.txt", encoding="utf8").read())
def quote(q, pg):
    a, _, b = q.partition("|"); t = PG[pg]; i = t.find(a)
    j = t.find(b, i) if i >= 0 else -1
    if j < 0: raise LookupError(f"not on page {pg}: {q}")
    return t[i:j + len(b)]
r = Run("row_ids_" + name); terms = json.load(open(W + "/term_ids.json")) if os.path.exists(W + "/term_ids.json") else {}
JU = {"REF-01229": "EU", "REF-01230": "EU", "REF-01069": "DEU"}[ref]; B = {"n": "named_in_text", "c": "context"}
def place(head, pg):
    return ["--source-section", f"{head}, PDF p. {pg}" if pg else head, "--locator-scheme", "section", "--loc-section", head, *(["--loc-paragraph", f"PDF p. {pg}"] if pg else [])]
n = 0; miss = []; ctx = {}
for blk in re.split(r"\n\s*\n", open(f"{W}/rows_{name}.txt", encoding="utf8").read().strip()):
    ls = blk.split("\n"); tag, rest = ls[0][1:].split(" ", 1); pg = 0
    pg, rest = rest.split(" ", 1); src, _, at = pg.partition("/"); pg, at = int(src), int(at or src)
    c = {}; [c.setdefault(l[0], []).append([x.strip() for x in l[2:].split("§")] if l[0] in "SRLH" else l[2:].strip()) for l in ls[1:]]
    if "D" in c: q = c["D"][0]; c["X"] = [f"Read in the drawing of page {at}, whose numbers the text layer does not hold: {IMG if ref == "REF-01229" else IMG.replace("daf97867f02c67a7", "64a581c9dca20132")}.p{at - 1:04d}.png"]
    else:
     try: q = quote(c["Q"][0], pg)
     except LookupError as e: miss.append(f"{tag}: {e}"); continue
    if dry < 0: ctx[tag] = [0, q, f"{rest}, PDF p. {at}" if at else rest]; continue
    if ctxonly: ctx[tag] = [0, q, f"{rest}, PDF p. {at}" if at else rest]; continue
    s = c["S"][0]; subj, typ = s[0].rsplit(" ", 1); s = s[1:] + [""] * 4; role, root, rr, echo, par, dev = [AB.get(z, z) for z in c["R"][0]]
    a = ["add-extraction", "--ref-id", ref, *(["--parameter-id", subj[1:]] if subj[0] == "P" else ["--provision-term-id", terms[subj[2:]] if subj[:2] == "V:" else "TERM-" + subj[1:]])]
    a += ["--claim-type", typ, "--claimed-value", s[0], *(["--claimed-unit", s[1]] if s[1] else []), *(["--comparator", s[2]] if s[2] else []), *(["--value-as-written", s[3]] if s[3] else [])]
    a += ["--claim-text", q, "--jurisdiction", JU, "--setting", c["C"][0], "--extraction-method", "full-read", "--figure-role", role, "--root-type", root, "--measurement-paradigm", par, "--device-class", dev, *place(rest, at)]
    if rr != "-": a += ["--root-ref-id", ref if rr == "self" else rr]
    if echo != "-": a += ["--echo-of", echo]
    L = [(x[0].split(), x[1], x[2], x[3] if len(x) > 3 else "") for x in c.get("L", [])]
    warr = lambda x: ["--basis", B[x[1]], "--basis-text", x[2], *(["--basis-reason", x[3]] if x[1] == "c" else [])]
    if L: (i, f, d), *_ = L[0]; a += ["--identity", i, "--icf", f, "--needs", d, *[w.replace("--basis", "--lens-basis") for w in warr(L[0])]]
    a += ["--harm-finding", "--relation", "insufficient", "--to-label", c["H"][0][0].replace("_", " "), "--to-kind", c["H"][0][2], "--stated", c["H"][0][3], "--quote", c["H"][0][1]] if "H" in c else ["--relation", "none"]
    if "X" in c: a += ["--verbatim-exempt", c["X"][0]]
    n += 1
    if dry:
        if n <= dry: rc, o, e = call([*map(str, a), "--session", S, "--dry-run"]); print(tag, rc, (e or o)[-900 if rc else -200:])
        continue
    o = r(tag, *a)
    if not o: continue
    for k, x in enumerate(L[1:]):
        for f, v in zip(("--identity", "--icf", "--needs"), x[0]):
            if v not in [z for y in L[:k + 1] for z in y[0]]: r(f"{tag}.{v}", "add-lens-link", "--extraction-id", o["extraction_id"], f, v, *warr(x))
    if "E" in c: r(f"{tag}.en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", o["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", c["E"][0], "--translator-kind", "model", "--translator-name", os.environ.get("WHO", "Claude, author instance of run 18"))
if ctxonly: d = json.load(open(W + "/ctx.json")) if os.path.exists(W + "/ctx.json") else {}; d[name] = ctx; json.dump(d, open(W + "/ctx.json", "w"), ensure_ascii=False)
print("rows", n, "quotes not found", len(miss)); print("\n".join(miss)); r.end()
