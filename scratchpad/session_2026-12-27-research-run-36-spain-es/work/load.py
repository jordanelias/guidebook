"""Passes the cells of a rows file through db.py. Every judged cell stands in the block as its reader wrote it; this script fills none.
Block: @tag article place | Q quote start|end | C setting | R role words | L identity icf need § basis (n named, c context) § words § reason | H label § quote § kind § stated
| one S line a row: subject type § value § unit § comparator § as written § words that end the setting | E English. '-' as a code: no code of that kind.
R: own = the document's own demand (claim, committee assertion, itself the root, stated and not measured, no device); otherwise role § root type § root ref § echo of § paradigm § device.
{..} stands for a phrase of AB, chosen row by row to save typing. Usage: load.py FILE REF [--dry N | ctx]"""
from lib import *
F = {"REF-01272": S + "/320a3d263fa4b99d", "REF-01273": S + "/5e18e04953c2c435", "REF-00986": S + "/c72710dd26e98115"}
AB = dict(dc="derived_calculation", stc="static_turning_circle", mp="measurement_primary", c="claim", f="finding", d="condition", ca="committee_assertion", un="untraced", su="stated_unmeasured", nd="not_device_scoped", sw="swept_path_dynamic", fo="field_observation", bm="bariatric_manual", wr="walker_rollator", mx="mixed", ip="instrumented_physical_measurement")
def g(codes, w, why, ref): return f"L {codes} § c § {w} § {why} § {ref}"
LW, PL, ST = "REF-01272", "REF-01273", "REF-00986"; CO = "personas con dificultades cognitivas"
DI = "The regulation is made for people with cognitive difficulties; article 3 defines intellectual disability among what they come from"
PI = "The guide is made by the movement of people with intellectual or developmental disabilities, whose teams judge the place"
PB = "The guide lists them among the people whom cognitive accessibility helps most"
SU = "The study asks what loads the shoulders of people who push their own wheelchair; those measured were able-bodied"
PH = {'own': 'own', 'fi': 'f § ca § self § - § su § nd', 'un': 'f § un § - § - § su § nd',
 'es': 'Spain; state regulation, in force from 2 January 2027, a minimum that regions and towns may go beyond', 'pr': 'Spain; preamble of the state regulation on cognitive accessibility (2026)',
 'I': g("ID b164 A-PLAIN", CO, DI, LW), 'O': g("ID b114 A-PLAIN", CO, DI + "; the passage is about finding the way", LW),
 'S': g("AUT b156 A-STIMULUS", "estímulos sensoriales", "Light, sound and movement that cannot be turned down keep autistic people out; the regulation names no group here", LW),
 'M': g("MOB d465 A-REACH", "movilidad", "Room for access and reach whatever the user's mobility serves wheelchair users first", LW),
 'gu': 'any building or street already built; guide of the Spanish movement of people with intellectual or developmental disabilities (2018); a method, not a rule',
 'mu': 'way on foot to a museum in a Spanish city, about 10 minutes from the metro, and its entrance; a visit by an evaluating team in two groups, reported as the example in the guide of the movement of people with intellectual or developmental disabilities (2018); one place, how many took part is not said',
 'mr': 'the museum of the example; what the evaluating team proposes; guide of the Spanish movement of people with intellectual or developmental disabilities (2018)',
 'P': g("ID b164 A-PLAIN", "personas con discapacidad intelectual o del desarrollo", PI, PL), 'Q': g("ID b114 A-PLAIN", "personas con discapacidad intelectual o del desarrollo", PI + "; the passage is about finding the way", PL),
 'X': "\n".join((g("AUT - -", "trastorno del espectro del autismo", PB, PL), g("NDV - -", "trastorno por déficit de atención", PB, PL), g("BRAIN - -", "Personas con daño cerebral adquirido", PB, PL), g("MH - -", "Personas con trastornos mentales", PB, PL), g("DEM - A-LOWLOAD", "Personas mayores con problemas cognitivos asociados al envejecimiento", PB, PL))),
 'pf': 'f § participatory_finding § self § - § participatory_spatial § nd',
 'W': g("MOB d465 A-EFFORT", "manual wheelchair users", SU, ST), 'ms': 'f § mp § self § - § ip § manual_self_propelled', 'cn': 'd § mp § self § - § ip § manual_self_propelled',
 'lab': 'laboratory in Switzerland; ten able-bodied people who had trained one week before, in a standard active wheelchair of their own pushing; load worked out with a model of the shoulder from measured movement and force'}
def sp(t): return re.sub(r"\s+", " ", re.sub("\u00ad\\s*", "", t)).strip()
def ab(t): return re.sub(r"\{(\w+)\}", lambda m: PH[m[1]], t)
name, ref = sys.argv[1:3]; ctxonly = sys.argv[3:] == ["ctx"]; dry = int(sys.argv[4]) if sys.argv[3:4] == ["--dry"] else 0
raw = open(f"{R}/retrieval-log/{F[ref]}-full-text.txt", encoding="utf8").read(); PG, HD = {}, {}
PAT = r"(?m)^\[(?:PDF page |PAGE )([^\s\]]+)(?: of \d+)?\]()$"
m = list(re.finditer(PAT, raw))
for x, y in zip(m, m[1:] + [None]):
    k = x[1]
    if k in PG: continue
    PG[k] = sp(raw[x.start():y.start() if y else len(raw)])
if not PG: PG['0'] = sp(raw)
def quote(q, pg):
    a, _, b = q.partition("|"); t = PG[pg]; i = t.find(a); b = b or a; j = t.find(b, i) if i >= 0 else -1
    if j < 0: raise LookupError(f"not in {pg}: {q}")
    return t[i:j + len(b)]
r = Run("row_ids_" + name); terms = json.load(open(W + "/term_ids.json")) if os.path.exists(W + "/term_ids.json") else {}
JU = "" if ref == "REF-00986" else "ESP"; B = {"n": "named_in_text", "c": "context", "s": "study_participants"}
def place(pg, at):
    z = " ".join(at).replace("_", " ")
    if pg == "0": return ["--source-section", z]
    if "/" in pg: return ["--source-section", f"{z}; page {pg.split('/')[-1]}"]
    p = "p. " + pg
    return ["--source-section", f"{z}, {p}", "--locator-scheme", "section", "--loc-section", z, "--loc-paragraph", p]
later = []; n = 0; miss = []; ctx = {}
for blk in re.split(r"\n\s*\n", open(f"{W}/rows_{name}.txt", encoding="utf8").read().strip()):
    ls = [l for l in ab(blk).split("\n") if l.strip()]; tag, pg, *at = ls[0][1:].split(); c = {}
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
        a += ["--claim-text", q, *(["--verbatim-exempt", c["V"][0]] if "V" in c else []), *(["--jurisdiction", JU] if JU else []), "--setting", c["C"][0] + (f"; {s[4]}" if s[4] else ""), "--extraction-method", "full-read", "--figure-role", role, "--root-type", root, "--measurement-paradigm", par, "--device-class", dev, *pl]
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
        for k in c.get("K", []): later.append((t, o["extraction_id"], k, q))
        if "E" in c: r(f"{t}.en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", o["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", c["E"][0], "--translator-kind", "model", "--translator-name", os.environ.get("WHO", "Claude, author instance of run 36"))
for t, i, k, q in later:   # K line: tag of the condition row § stated
    tg, st = [x.strip() for x in k.split("§")]; o = r.d.get(tg)
    if o: r(f"{t}.on.{tg}", "relate-extraction", "--from", i, "--relation", "condition_on", "--to-extraction", o["extraction_id"], "--stated", st, "--quote", q)
    else: miss.append(f"{t}: no condition row {tg}")
d = json.load(open(W + "/ctx.json")) if os.path.exists(W + "/ctx.json") else {}; d[name] = ctx; json.dump(d, open(W + "/ctx.json", "w"), ensure_ascii=False)
print("rows", n, "problems", len(miss)); print("\n".join(miss)); r.end()
