"""Passes the cells of a rows file through db.py, one row at a time. Every judged cell stands in the row as its reader wrote it; this script fills none.
Row: @tag page place | Q quote start|end | S subject type § value § unit § comparator § as written | R role § root type § root ref § echo of § paradigm § device
| C setting | L identity icf need § basis (n named, c context) § words § reason | H harm label § quote | E English. Usage: load.py FILE REF [--dry N]"""
from lib import *
F = {"REF-01223": f"{S}/e299effc1aad41d6-full-text.txt", "REF-01224": f"{S}/0a3f639e8fa8b085-full-text.txt", "REF-01083": "session_2026-12-07-visual-aids-wayfinding-3/2837906ff0b1b8c1-full-text.txt"}
sp = lambda s: re.sub(r"\s+", " ", re.sub("\xad", "", s)).strip()
name, ref = sys.argv[1:3]; ctxonly = sys.argv[3:] == ["ctx"]; dry = int(sys.argv[4]) if sys.argv[3:4] == ["--dry"] else 0
raw = open(f"{R}/retrieval-log/{F[ref]}", encoding="utf8").read()
if ref == "REF-01083": PG = {0: sp(raw[raw.rindex("§ 12-6. Kommunikasjonsvei"):raw.rindex("§ 12-7. Krav til utforming av rom")])}
else: p = re.split(r"\[PDF page (\d+) of \d+\]\n", raw); PG = {int(p[i]): sp(p[i + 1]) for i in range(1, len(p), 2)}
def quote(q, pg):
    a, _, b = q.partition("|"); t = PG[pg]; i = t.find(a)
    j = t.find(b, i) if i >= 0 else -1
    if j < 0: raise LookupError(f"not on page {pg}: {q}")
    return t[i:j + len(b)]
r = Run("row_ids_" + name); terms = json.load(open(W + "/term_ids.json")) if os.path.exists(W + "/term_ids.json") else {}
JU = {"REF-01223": "GBR", "REF-01224": "AUS", "REF-01083": "NOR"}[ref]; B = {"n": "named_in_text", "c": "context"}
def place(head, pg):
    if ref == "REF-01083": m = re.search(r"\((\d)\) ?(\w?)", head); return ["--source-section", head, "--locator-scheme", "clause", "--loc-paragraph", "12-6", "--loc-subclause", m[1] + m[2]]
    return ["--source-section", f"{head}, PDF p. {pg}", "--locator-scheme", "section", "--loc-section", head, "--loc-paragraph", f"PDF p. {pg}"]
n = 0; miss = []; ctx = {}
for blk in re.split(r"\n\s*\n", open(f"{W}/rows_{name}.txt", encoding="utf8").read().strip()):
    ls = blk.split("\n"); tag, rest = ls[0][1:].split(" ", 1); pg = 0
    if ref != "REF-01083": pg, rest = rest.split(" ", 1); pg = int(pg)
    c = {}; [c.setdefault(l[0], []).append([x.strip() for x in l[2:].split("§")] if l[0] in "SRLH" else l[2:].strip()) for l in ls[1:]]
    if "X" in c: q = c["Q"][0]
    else:
     try: q = quote(c["Q"][0], pg)
     except LookupError as e: miss.append(f"{tag}: {e}"); continue
    if dry < 0: ctx[tag] = [0, q, rest if ref == "REF-01083" else f"{rest}, PDF p. {pg}"]; continue
    if ctxonly: ctx[tag] = [0, q, rest if ref == "REF-01083" else f"{rest}, PDF p. {pg}"]; continue
    s = c["S"][0]; subj, typ = s[0].rsplit(" ", 1); s = s[1:] + [""] * 4; role, root, rr, echo, par, dev = c["R"][0]
    a = ["add-extraction", "--ref-id", ref, *(["--parameter-id", subj[1:]] if subj[0] == "P" else ["--provision-term-id", terms[subj[2:]] if subj[:2] == "V:" else "TERM-" + subj[1:]])]
    a += ["--claim-type", typ, "--claimed-value", s[0], *(["--claimed-unit", s[1]] if s[1] else []), *(["--comparator", s[2]] if s[2] and role == "claim" else []), *(["--value-as-written", s[3]] if s[3] else [])]
    a += ["--claim-text", q, "--jurisdiction", JU, "--setting", c["C"][0], "--extraction-method", "full-read", "--figure-role", role, "--root-type", root, "--measurement-paradigm", par, "--device-class", dev, *place(rest, pg)]
    if rr != "-": a += ["--root-ref-id", ref if rr == "self" else rr]
    if echo != "-": a += ["--echo-of", echo]
    L = [(x[0].split(), x[1], x[2], x[3] if len(x) > 3 else "") for x in c.get("L", [])]
    warr = lambda x: ["--basis", B[x[1]], "--basis-text", x[2], *(["--basis-reason", x[3]] if x[1] == "c" else [])]
    if L: (i, f, d), *_ = L[0]; a += ["--identity", i, "--icf", f, "--needs", d, *[w.replace("--basis", "--lens-basis") for w in warr(L[0])]]
    a += ["--harm-finding", "--relation", "insufficient", "--to-label", c["H"][0][0].replace("_", " "), "--to-kind", "unnamed", "--stated", "unnamed", "--quote", c["H"][0][1]] if "H" in c else ["--relation", "none"]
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
    if "E" in c: r(f"{tag}.en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", o["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", c["E"][0], "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
if ctxonly: d = json.load(open(W + "/ctx.json")) if os.path.exists(W + "/ctx.json") else {}; d[name] = ctx; json.dump(d, open(W + "/ctx.json", "w"), ensure_ascii=False)
print("rows", n, "quotes not found", len(miss)); print("\n".join(miss)); r.end()
