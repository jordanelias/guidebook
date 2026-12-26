"""Passes the cells of a rows file through db.py. Every judged cell stands in the block as its reader wrote it; this script fills none.
Block: @tag article place | Q quote start|end | C setting | R role words | L identity icf need § basis (n named, c context) § words § reason | H label § quote § kind § stated
| one S line a row: subject type § value § unit § comparator § as written § words that end the setting | E English. '-' as a code: no code of that kind.
R: own = the document's own demand (claim, committee assertion, itself the root, stated and not measured, no device); otherwise role § root type § root ref § echo of § paradigm § device.
{..} stands for a phrase of AB, chosen row by row to save typing. Usage: load.py FILE REF [--dry N | ctx]"""
from lib import *
F = {"REF-01255": S + "/c2d5988837e413df", "REF-01256": S + "/85c5a2ead7c3d47d"}
AB = dict(mp="measurement_primary", c="claim", f="finding", d="condition", ca="committee_assertion", un="untraced", su="stated_unmeasured", nd="not_device_scoped", ip="instrumented_physical_measurement", fo="field_observation")
PH = {'bo': 'streets and public space in the Brussels region, Belgium; handbook of the regional ministry (2008), which binds nobody',
 'gz': "streets and public space in the Brussels region, Belgium; the region's planning rules of 2006 as this handbook reports them",
 'ih': 'home of a person with an intellectual or cognitive disability whose behaviour is hard to live with; advice of the Flemish agency for accessibility (2020), which binds nobody',
 'rf': 'f § un § - § - § su § nd',
 'gs': 'f § ca § - § Gewestelijke Stedenbouwkundige Verordening (2006), titel VII § su § nd',
 'ga': 'c § ca § - § Gewestelijke Stedenbouwkundige Verordening (2006), titel VII § su § nd',
 'g4': 'f § ca § REF-01044 § Gewestelijke Stedenbouwkundige Verordening (2006), titel IV § su § nd',
 'a4': 'c § ca § REF-01044 § Gewestelijke Stedenbouwkundige Verordening (2006), titel IV § su § nd',
 'dr': 'f § un § - § drawings of ANLH and COOPARCH § su § nd',
 'Lr': 'L MOB d465 A-REACH § c § rolstoelgebruikers § It decides whether a wheelchair can pass, turn or meet another person § REF-00468',
 'Lo': 'L MOB d465 A-REACH § c § rolstoelgebruikers § A person who uses a wheelchair cannot get past it or use it otherwise',
 'Lk': 'L MOB d465 A-REACH § c § rolstoelgebruikers § It decides whether the wheels of a wheelchair get over the edge',
 'Lh': 'L MOB d445 A-REACH § n § rolstoelgebruikers',
 'Ls': 'L MOB d465 A-EFFORT § c § rolstoelgebruikers § A slope costs a person who uses a wheelchair effort and is hard to control',
 'Lw': 'L MOB d450 A-STABLE § c § PBM § People who walk with difficulty trip over it',
 'Lb': 'L BLIND b210 A-TACTILE § c § blinden § It is found or followed with the cane or the foot',
 'Ln': 'L BLIND b210 A-NOSIGHT § c § blinden § A person who does not see runs into it or cannot tell where to go',
 'Lv': 'L BLIND b210 - § c § slechtzienden § A person who sees little finds it only if it stands out',
 'Ld': 'L DEAF b230 A-NOSOUND § n § slechthorenden',
 'Li': 'L ID b117 - § c § verstandelijke of cognitieve beperking § The guide is written for this group',
 'Lj': 'L BRAIN - - § c § niet-aangeboren hersenletsel § The introduction names people with a brain injury among those meant',
 'Lm': 'L DEM - - § c § jongdementie § The introduction names people with dementia at a young age among those meant'}
def sp(t): return re.sub(r"\s+", " ", re.sub("[\u200b\u2060]", "", t)).strip()
def ab(t): return re.sub(r"\{(\w+)\}", lambda m: PH[m[1]], t)
name, ref = sys.argv[1:3]; ctxonly = sys.argv[3:] == ["ctx"]; dry = int(sys.argv[4]) if sys.argv[3:4] == ["--dry"] else 0
raw = open(f"{R}/retrieval-log/{F[ref]}-full-text.txt", encoding="utf8").read(); PG, HD = {}, {}
PAT = r"(?m)^\[PDF page (\d+) of \d+\]()$"
m = list(re.finditer(PAT, raw))
for x, y in zip(m, m[1:] + [None]):
    k = x[1] or "0"
    if k in PG: continue
    PG[k] = sp(raw[x.start():y.start() if y else len(raw)])
def quote(q, pg):
    a, _, b = q.partition("|"); t = PG[pg]; i = t.find(a); b = b or a; j = t.find(b, i) if i >= 0 else -1
    if j < 0: raise LookupError(f"not in {pg}: {q}")
    return t[i:j + len(b)]
r = Run("row_ids_" + name); terms = json.load(open(W + "/term_ids.json")) if os.path.exists(W + "/term_ids.json") else {}
JU = "BEL"; B = {"n": "named_in_text", "c": "context", "s": "study_participants"}
def place(pg, at):
    z = " ".join(at); m = re.search(r"BCBS (\d+\.\d+)", PG[pg]) if ref == "REF-01255" else None
    p = f"p. {m[1]} (PDF page {pg})" if m else f"p. {pg}"
    return ["--source-section", f"{z}, {p}", "--locator-scheme", "section", "--loc-section", z, "--loc-paragraph", p]
n = 0; miss = []; ctx = {}
for blk in re.split(r"\n\s*\n", open(f"{W}/rows_{name}.txt", encoding="utf8").read().strip()):
    ls = [ab(l) for l in blk.split("\n") if l.strip()]; tag, pg, *at = ls[0][1:].split(); c = {}
    for l in ls[1:]: c.setdefault(l[0], []).append([x.strip() for x in re.split(r"\s§(?!:)", l[2:])] if l[0] in "SRLH" else l[2:].strip())
    try: q = c["Q"][0] if "V" in c else quote(c["Q"][0], pg)
    except LookupError as e: miss.append(f"{tag}: {e}"); continue
    pl = place(pg, at); ctx[tag] = [0, q, pl[1]]
    if ctxonly: continue
    L = [([None if y == "-" else y for y in x[0].split()], x[1], x[2], x[3] if len(x) > 3 else "", x[4] if len(x) > 4 else "") for x in c.get("L", [])]
    for g, x in enumerate(L):
        if x[2] not in sp(raw): miss.append(f"{tag}: warrant not in source: {x[2]}")
    for num, s in enumerate(c["S"], 1):
        t = tag if len(c["S"]) == 1 else f"{tag}.{num}"; subj, typ = s[0].rsplit(" ", 1); typ = dict(n="numerical", r="range", q="qualitative", f="framework")[typ]; s = s[1:] + [""] * 5
        rl = ["claim", "committee_assertion", ref, "-", "stated_unmeasured", "not_device_scoped"] if c["R"][0] == ["own"] else [AB.get(z, z) for z in c["R"][0]]; role, root, rr, echo, par, dev = rl
        a = ["add-extraction", "--ref-id", ref, *(["--parameter-id" if subj[0] == "P" else "--provision-term-id", terms[subj]] if ":" in subj else ["--parameter-id", subj[1:]] if subj[0] == "P" else ["--provision-term-id", "TERM-" + subj[1:]])]
        if typ == "qualitative" and s[0] not in q: miss.append(f"{t}: value not in quote: {s[0]}"); continue
        a += ["--claim-type", typ, "--claimed-value", s[0], *(["--claimed-unit", s[1]] if s[1] else []), *(["--comparator", s[2]] if s[2] else []), *(["--value-as-written", s[3]] if s[3] else [])]
        a += ["--claim-text", q, *(["--verbatim-exempt", c["V"][0]] if "V" in c else []), "--jurisdiction", JU, "--setting", c["C"][0] + (f"; {s[4]}" if s[4] else ""), "--extraction-method", "full-read", "--figure-role", role, "--root-type", root, "--measurement-paradigm", par, "--device-class", dev, *pl]
        if rr != "-": a += ["--root-ref-id", ref if rr == "self" else rr]
        if echo != "-": a += ["--echo-of", echo]
        warr = lambda x: ["--basis", B[x[1]], "--basis-text", x[2], *(["--basis-reason", x[3]] if x[1] == "c" else []), *(["--connection-ref", x[4]] if x[4] else [])]
        fl = lambda x: [(f, v) for f, v in zip(("--identity", "--icf", "--needs"), x[0]) if v]
        if L: a += [y for z in fl(L[0]) for y in z] + [w.replace("--basis", "--lens-basis").replace("--connection", "--lens-connection") for w in warr(L[0])]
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
        if "E" in c: r(f"{t}.en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", o["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", c["E"][0], "--translator-kind", "model", "--translator-name", os.environ.get("WHO", "Claude, author instance of run 29"))
d = json.load(open(W + "/ctx.json")) if os.path.exists(W + "/ctx.json") else {}; d[name] = ctx; json.dump(d, open(W + "/ctx.json", "w"), ensure_ascii=False)
print("rows", n, "problems", len(miss)); print("\n".join(miss)); r.end()
