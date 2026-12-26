"""Passes the cells of a rows file through db.py. Every judged cell stands in the block as its reader wrote it; this script fills none.
Block: @tag article place | Q quote start|end | C setting | R role words | L identity icf need § basis (n named, c context) § words § reason | H label § quote § kind § stated
| one S line a row: subject type § value § unit § comparator § as written § words that end the setting | E English. '-' as a code: no code of that kind.
R: own = the document's own demand (claim, committee assertion, itself the root, stated and not measured, no device); otherwise role § root type § root ref § echo of § paradigm § device.
{..} stands for a phrase of AB, chosen row by row to save typing. Usage: load.py FILE REF [--dry N | ctx]"""
from lib import *
F = {"REF-01254": S + "/4d6b11cb3f952fa1"}
AB = dict(mp="measurement_primary", c="claim", f="finding", d="condition", ca="committee_assertion", un="untraced", su="stated_unmeasured", nd="not_device_scoped", ip="instrumented_physical_measurement", fo="field_observation")
PH = {"bo": "building open to the public in Belgium, new or old; advice of five associations (2017) that binds nobody",
 "rf": "f § un § - § - § su § nd",
 "Lr": "L MOB d465 A-REACH § c § rolstoelgebruiker § It decides whether a wheelchair can pass, stand, turn or come close § REF-00468",
 "Lo": "L MOB d465 A-REACH § c § rolstoelgebruiker § A person who uses a wheelchair cannot get past it or use it otherwise",
 "Lh": "L MOB d445 A-REACH § c § reikzone § It decides whether a person who sits in a wheelchair reaches it § REF-00468",
 "Lg": "L MOB d440 A-PRECISION § c § met de vuist § For people whose hands and fingers grip weakly or not at all",
 "Ls": "L MOB d465 A-EFFORT § c § rolstoelgebruiker § A slope costs a person who pushes a wheelchair effort and is hard to control § REF-01161",
 "Lt": "L MOB d420 A-SELFCARE § c § transfer § It concerns how a wheelchair user moves over to a seat, toilet, bath or bed",
 "Lk": "L MOB d630 A-SELFCARE § c § zelfstandig koken § It concerns how a person cooks from a wheelchair",
 "Lw": "L MOB d450 A-STABLE § c § personen die moeilijk stappen § People who walk unsteadily hold on, tire or trip",
 "Lb": "L BLIND b210 A-NOSIGHT § c § blinden § A person who does not see must find it or be warned of it by touch or hearing",
 "Lv": "L BLIND b210 - § c § slechtziende § A person who sees little finds or reads it only if it stands out",
 "Ld": "L DEAF b230 A-NOSOUND § c § personen met een auditieve beperking § A person who does not hear must get it by sight",
 "Lx": "L DEAF b230 A-AT § c § gehoorprothese § The sound reaches the person through the hearing aid",
 "Li": "L ID b117 A-PLAIN § c § personen met een verstandelijke beperking § It decides whether a person with an intellectual disability understands it"}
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
    t = " ".join(at)
    z = f"{t}, p. {int(pg) - 1}"  # the printed page is one less than the page of the file
    return ["--source-section", z]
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
        if "E" in c: r(f"{t}.en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", o["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", c["E"][0], "--translator-kind", "model", "--translator-name", os.environ.get("WHO", "Claude, author instance of run 28"))
d = json.load(open(W + "/ctx.json")) if os.path.exists(W + "/ctx.json") else {}; d[name] = ctx; json.dump(d, open(W + "/ctx.json", "w"), ensure_ascii=False)
print("rows", n, "problems", len(miss)); print("\n".join(miss)); r.end()
