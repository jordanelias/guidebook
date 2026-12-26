"""Passes the cells of a rows file through db.py. Every judged cell stands in the block as its reader wrote it; this script fills none.
Block: @tag article place | Q quote start|end | C setting | R role words | L identity icf need § basis (n named, c context) § words § reason | H label § quote § kind § stated
| one S line a row: subject type § value § unit § comparator § as written § words that end the setting | E English. '-' as a code: no code of that kind.
R: own = the document's own demand (claim, committee assertion, itself the root, stated and not measured, no device); otherwise role § root type § root ref § echo of § paradigm § device.
{..} stands for a phrase of AB, chosen row by row to save typing. Usage: load.py FILE REF [--dry N | ctx]"""
from lib import *
F = {"REF-00991": S + "/f181ff86846ef53b", "REF-01251": S + "/3175c27581c8efa1", "REF-01250": S + "/488eb340804cb57f"}
AB = dict(mp="measurement_primary", c="claim", f="finding", d="condition", ca="committee_assertion", un="untraced", su="stated_unmeasured", nd="not_device_scoped", ip="instrumented_physical_measurement", fo="field_observation")
WU = "problems experienced by wheelchair users"
PH = {"gj": "the higher standard in Japan, for buildings whose owner asks to have the plan approved, so not binding on others",
 "ex": "not for the parts of corridors where the minister has found that wheelchair users are not hindered", "wc": "not where the minister has found that wheelchair users are not hindered", "bl": "not where the minister has found that blind people are not hindered",
 "hill": "where the lie of the land makes it hard on the way from the street, only from the place where cars set people down",
 "lb": "the lift that serves the storeys with places for wheelchair users, where the general public or mainly blind people use it; not where the minister has found that blind people are not hindered; the higher standard in Japan, for buildings whose owner asks to have the plan approved, so not binding on others",
 "walk": "People who walk with difficulty slip or trip", "hold": "People who walk unsteadily hold on", "pass": "It decides whether a wheelchair can pass, stand or turn", "hear": "A person who does not see hears where the lift is and what it does",
 "see": "What stands out in lightness is found by people who see badly", "eff": "Concerns people who push or drive a wheelchair or walk with difficulty: a slope costs effort and is hard to control",
 "g": "home of a wheelchair user; guide of 2006 by the occupational therapists of an English city",
 "cafe": "laboratory test: a cafeteria with an echo of about 0.5 s and seven conversations around the listener, set against a room without echo with babble from four loudspeakers, noise at 65 dB in both; speech understood half the time",
 "Lr": "L MOB d465 A-REACH § c § " + WU + " § The guide is for homes of wheelchair users; the measure decides whether a wheelchair can pass, turn or come close § REF-00468",
 "Lh": "L MOB d445 A-REACH § c § " + WU + " § The guide is for homes of wheelchair users; the measure decides whether a person who sits reaches it § REF-00468",
 "Ls": "L MOB d465 A-EFFORT § c § " + WU + " § Concerns people who push or drive a wheelchair: a slope costs effort and is hard to control § REF-01161",
 "Lt": "L MOB d420 A-SELFCARE § c § " + WU + " § The guide is for homes of wheelchair users; it concerns how they move over to the toilet, bath or shower seat and hold on",
 "Lk": "L MOB d630 A-SELFCARE § c § " + WU + " § The guide is for homes of wheelchair users; it concerns how they cook and wash up from the chair",
 "Lg": "L MOB d440 A-PRECISION § c § " + WU + " § The guide is for homes of wheelchair users, among them people with little strength or use of their hands",
 "Lb": "L BLIND b210 A-NOSIGHT § c § visually impaired people § What stands out in colour and lightness is found by people who see badly"}
def sp(t): return re.sub(r"\s+", " ", re.sub("[\u200b\u2060]", "", t)).strip()
def ab(t): return re.sub(r"\{(\w+)\}", lambda m: PH[m[1]], t)
name, ref = sys.argv[1:3]; ctxonly = sys.argv[3:] == ["ctx"]; dry = int(sys.argv[4]) if sys.argv[3:4] == ["--dry"] else 0
raw = open(f"{R}/retrieval-log/{F[ref]}-full-text.txt", encoding="utf8").read(); PG, HD = {}, {}
HEADS = {"Abstract": "ab", "A. Participants": "part", "C. Environment and stimuli": "env", "A. SRTs in standard and complex environments": "srt", "B. Hearing aid benefits": "aid", "C. Relationship between objective and subjective measures": "self", "IV. Discussion": "disc"}
PAT = {"REF-00991": r"(?m)^第([一二三四五六七八九十]+条(?:の二)?)()$", "REF-01251": r"(?m)^\[PDF page (\d+) of \d+\]()$", "REF-01250": r"(?m)^(" + "|".join(map(re.escape, [*HEADS, "D. Procedures", "Acknowledgments", "I. Introduction"])) + r")()$"}[ref]
m = list(re.finditer(PAT, raw))
for x, y in zip(m, m[1:] + [None]):
    k = HEADS.get(x[1], x[1].replace("条", ""))
    if k in PG : continue
    PG[k] = sp(raw[x.start():y.start() if y else len(raw)]); HD[k] = sp(x[2]) or x[1]
def quote(q, pg):
    a, _, b = q.partition("|"); t = PG[pg]; i = t.find(a); b = b or a; j = t.find(b, i) if i >= 0 else -1
    if j < 0: raise LookupError(f"not in {pg}: {q}")
    return t[i:j + len(b)]
r = Run("row_ids_" + name); terms = json.load(open(W + "/term_ids.json")) if os.path.exists(W + "/term_ids.json") else {}
JU = {"REF-00991": "JPN", "REF-01251": "GBR"}.get(ref); B = {"n": "named_in_text", "c": "context", "s": "study_participants"}
art = lambda p: p[:-2] + "条の二" if p.endswith("の二") else p + "条"
def place(pg, at):
    if ref == "REF-01250": return ["--source-section", HD[pg]]
    if ref == "REF-01251": return ["--source-section", f"{' '.join(at)}, p. {int(pg) - 2}"]
    return ["--source-section", f"第{art(pg)} {' '.join(at)}".strip(), "--locator-scheme", "section", "--loc-section", f"第{art(pg)}", *(["--loc-clause", " ".join(at)] if at else [])]
n = 0; miss = []; ctx = {}
for blk in re.split(r"\n\s*\n", open(f"{W}/rows_{name}.txt", encoding="utf8").read().strip()):
    ls = [ab(l) for l in blk.split("\n") if l.strip()]; tag, pg, *at = ls[0][1:].split(); pg = {"I": "1. Introduction", "M": "2. Materials and Methods", "R": "3. Results", "D": "4. Discussion", "C": "5. Conclusions", "A": "Abstract"}.get(pg, pg); c = {}
    for l in ls[1:]: c.setdefault(l[0], []).append([x.strip() for x in re.split(r"\s§(?!:)", l[2:])] if l[0] in "SRLH" else l[2:].strip())
    try: q = quote(c["Q"][0], pg)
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
        a += ["--claim-text", q, *(["--jurisdiction", JU] if JU else []), "--setting", c["C"][0] + (f"; {s[4]}" if s[4] else ""), "--extraction-method", "full-read", "--figure-role", role, "--root-type", root, "--measurement-paradigm", par, "--device-class", dev, *pl]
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
        if "E" in c: r(f"{t}.en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", o["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", c["E"][0], "--translator-kind", "model", "--translator-name", os.environ.get("WHO", "Claude, author instance of run 26"))
d = json.load(open(W + "/ctx.json")) if os.path.exists(W + "/ctx.json") else {}; d[name] = ctx; json.dump(d, open(W + "/ctx.json", "w"), ensure_ascii=False)
print("rows", n, "problems", len(miss)); print("\n".join(miss)); r.end()
