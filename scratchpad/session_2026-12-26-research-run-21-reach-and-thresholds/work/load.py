"""REF-01018, English: no translation is written. Passes the cells of a rows file through db.py. Every judged cell stands in the block as its reader wrote it; this script fills none.
Block: @tag article place | Q quote start|end | C setting | R role words | L identity icf need § basis (n named, c context) § words § reason | H label § quote § kind § stated
| one S line a row: subject type § value § unit § comparator § as written § words that end the setting | E English. '-' as a code: no code of that kind.
R: own = the document's own demand (claim, committee assertion, itself the root, stated and not measured, no device); otherwise role § root type § root ref § echo of § paradigm § device.
{..} stands for a phrase of AB, chosen row by row to save typing. Usage: load.py FILE REF [--dry N | ctx]"""
from lib import *
F = {"REF-01018": "e6042db0542ad404"}
AB = dict(c="claim", f="finding", d="condition", ca="committee_assertion", un="untraced", su="stated_unmeasured", nd="not_device_scoped")
PH = {"nd": "a building other than a home, or the common parts of a block of flats, Ireland",
 "ex": "an existing building other than a home, or common parts of existing flats, Ireland, where the full measure is not practicable",
 "hm": "a new home, Ireland, so that visitors can use it",
 "sd": "the stairs suitable for ambulant disabled people, of which there is to be at least one set, inside a building other than a home, or the common parts of a block of flats, Ireland",
 "ty": "typically concerns wheelchair users", "lv": "What stands out in lightness or colour, and light itself, is for people who see badly", "hr": "A support to hold is for people who walk unsteadily or transfer", "re": "A person who sits in a wheelchair must reach it", "gr": "A part that needs no grip or force is for people with little use of their hands",
 "fall": "A person who sees badly may fall or knock against it", "feet": "The surface is felt underfoot or with a cane", "walk": "People who walk with difficulty use it", "rest": "A level place lets a person in a wheelchair or on foot stop and rest", "short": "A short way matters to people who tire or walk with difficulty", "tr": "A person moves over from a wheelchair", "hear": "What is heard by the ear alone does not reach people who do not hear it", "touch": "What can be felt is for blind people", "seat": "A person who sits in a wheelchair sees and is seen through the lower part", "loop": "A person with a hearing aid hears through it", "help": "People who may fall, or who use the toilet alone, call for help with it"}
def sp(t): return re.sub(r"\s+", " ", re.sub("[\u200b\u2060]", "", t)).strip()
def ab(t): return re.sub(r"\{(\w+)\}", lambda m: PH[m[1]], t)
name, ref = sys.argv[1:3]; ctxonly = sys.argv[3:] == ["ctx"]; dry = int(sys.argv[4]) if sys.argv[3:4] == ["--dry"] else 0
raw = open(f"{R}/retrieval-log/{S}/{F[ref]}-page-text.txt", encoding="utf8").read(); PG, HD = {}, {}
p = re.split(r"\[PDF page (\d+) of \d+\]\n", raw); PG = {p[i]: sp(p[i + 1]) for i in range(1, len(p), 2)}
HD = {m[1]: m[2].strip() for m in re.finditer(r"(?m)^(\d\.\d+(?:\.\d+){0,3})\.? +([A-Z][^.\n]{3,80})$", raw)}
def quote(q, pg):
    a, _, b = q.partition("|"); t = PG[pg]; i = t.find(a); b = b or a; j = t.find(b, i) if i >= 0 else -1
    if j < 0: raise LookupError(f"not in {pg}: {q}")
    return t[i:j + len(b)]
r = Run("row_ids_" + name); terms = json.load(open(W + "/term_ids.json")) if os.path.exists(W + "/term_ids.json") else {}
JU = "IRL"; B = {"n": "named_in_text", "c": "context"}
def place(pg, at):
    c, at = at[0], [x.replace("-", " ") if x.startswith(("Diagram", "Table")) else x for x in at[1:]]
    return ["--source-section", f"{c} {' '.join(at)}".strip() + (f", {HD[c]}" if c in HD else "") + f", PDF p. {pg}", "--locator-scheme", "section", "--loc-section", c, *(["--loc-clause", " ".join(at)] if at else [])]
n = 0; miss = []; ctx = {}
for blk in re.split(r"\n\s*\n", open(f"{W}/rows_{name}.txt", encoding="utf8").read().strip()):
    ls = [ab(l) for l in blk.split("\n") if l.strip()]; tag, pg, *at = ls[0][1:].split(); c = {}
    for l in ls[1:]:
        if l[0] == "R" and l[2:].strip() != "own" and "§" not in l: l = "R " + " § ".join(l[2:].split())
        c.setdefault(l[0], []).append([x.strip() for x in l[2:].split("§")] if l[0] in "SRLH" else l[2:].strip())
    try: q = quote(c["Q"][0], pg)
    except LookupError as e: miss.append(f"{tag}: {e}"); continue
    pl = place(pg, at); ctx[tag] = [0, q, pl[1]]
    if ctxonly: continue
    L = [([None if y == "-" else y for y in x[0].split()], x[1], x[2], x[3] if len(x) > 3 else "") for x in c.get("L", [])]
    for g, x in enumerate(L):
        if x[2] not in sp(raw): miss.append(f"{tag}: warrant not in source: {x[2]}")
    for num, s in enumerate(c["S"], 1):
        t = tag if len(c["S"]) == 1 else f"{tag}.{num}"; subj, typ = s[0].rsplit(" ", 1); typ = dict(n="numerical", r="range", q="qualitative", f="framework")[typ]; s = s[1:] + [""] * 5
        rl = ["claim", "committee_assertion", ref, "-", "stated_unmeasured", "not_device_scoped"] if c["R"][0] == ["own"] else [AB.get(z, z) for z in c["R"][0]]; role, root, rr, echo, par, dev = rl
        a = ["add-extraction", "--ref-id", ref, *(["--parameter-id", subj[1:]] if subj[0] == "P" else ["--provision-term-id", terms[subj[2:]] if subj[:2] == "V:" else "TERM-" + subj[1:]])]
        if typ == "qualitative" and s[0] not in q: miss.append(f"{t}: value not in quote: {s[0]}"); continue
        a += ["--claim-type", typ, "--claimed-value", s[0], *(["--claimed-unit", s[1]] if s[1] else []), *(["--comparator", s[2]] if s[2] else []), *(["--value-as-written", s[3]] if s[3] else [])]
        a += ["--claim-text", q, "--jurisdiction", JU, "--setting", c["C"][0] + (f"; {s[4]}" if s[4] else ""), "--extraction-method", "full-read", "--figure-role", role, "--root-type", root, "--measurement-paradigm", par, "--device-class", dev, *pl]
        if rr != "-": a += ["--root-ref-id", ref if rr == "self" else rr]
        if echo != "-": a += ["--echo-of", echo.replace("_", " ")]
        warr = lambda x: ["--basis", B[x[1]], "--basis-text", x[2], *(["--basis-reason", x[3]] if x[1] == "c" else [])]
        fl = lambda x: [(f, v) for f, v in zip(("--identity", "--icf", "--needs"), x[0]) if v]
        if L: a += [y for z in fl(L[0]) for y in z] + [w.replace("--basis", "--lens-basis") for w in warr(L[0])]
        a += ["--harm-finding", "--relation", "insufficient", "--to-label", c["H"][0][0], "--to-kind", c["H"][0][2], "--stated", c["H"][0][3], "--quote", c["H"][0][1]] if "H" in c else ["--relation", "none"]
        n += 1
        if dry:
            if n <= dry: rc, o, e = call([*map(str, a), "--session", S, "--dry-run"]); print(t, rc, (e or o)[-900 if rc else -200:])
            continue
        o = r(t, *a)
        if not o: continue
        seen = {v for f, v in fl(L[0])} if L else set()
        for x in L[1:]:
            for f, v in fl(x):
                if v not in seen: seen.add(v); r(f"{t}.{v}", "add-lens-link", "--extraction-id", o["extraction_id"], f, v, *warr(x))
d = json.load(open(W + "/ctx.json")) if os.path.exists(W + "/ctx.json") else {}; d[name] = ctx; json.dump(d, open(W + "/ctx.json", "w"), ensure_ascii=False)
print("rows", n, "problems", len(miss)); print("\n".join(miss)); r.end()
