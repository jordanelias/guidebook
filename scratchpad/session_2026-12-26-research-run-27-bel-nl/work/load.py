"""Passes the cells of a rows file through db.py. Every judged cell stands in the block as its reader wrote it; this script fills none.
Block: @tag article place | Q quote start|end | C setting | R role words | L identity icf need § basis (n named, c context) § words § reason | H label § quote § kind § stated
| one S line a row: subject type § value § unit § comparator § as written § words that end the setting | E English. '-' as a code: no code of that kind.
R: own = the document's own demand (claim, committee assertion, itself the root, stated and not measured, no device); otherwise role § root type § root ref § echo of § paradigm § device.
{..} stands for a phrase of AB, chosen row by row to save typing. Usage: load.py FILE REF [--dry N | ctx]"""
from lib import *
F = {"REF-00995": S + "/d1c5bac99a304245", "REF-01252": S + "/58932d61036b1786", "REF-01253": S + "/577baa38f49dd79a"}
AB = dict(mp="measurement_primary", c="claim", f="finding", d="condition", ca="committee_assertion", un="untraced", su="stated_unmeasured", nd="not_device_scoped", ip="instrumented_physical_measurement", fo="field_observation")
PH = {"fl": "building open to the public in Flanders, Belgium, or the shared parts of larger blocks of flats, in the parts built, altered or extended with a permit; binding rule",
 "ad": "home built for a person who uses a wheelchair all the time; common frame of reference of the Brussels region (2025)",
 "ab": "home that can be adapted later for a person who uses a wheelchair; common frame of reference of the Brussels region (2025)",
 "sh": "shared parts of a block of flats with homes for people who use a wheelchair; common frame of reference of the Brussels region (2025)",
 "cp": "toilet room with an adult changing bench and a hoist; advice of the Flemish agency for accessibility (2025), which binds nobody",
 "ex": "example drawing, said to be only an illustration; toilet room with an adult changing bench and a hoist; advice of the Flemish agency for accessibility (2025)",
 "Lr": "L MOB d465 A-REACH § c § rolstoelgebruiker § It decides whether a wheelchair can pass, stand, turn or come close § REF-00468",
 "Lh": "L MOB d445 A-REACH § c § rolstoelgebruiker § It decides whether a person who sits in a wheelchair reaches it § REF-00468",
 "Ls": "L MOB d465 A-EFFORT § c § rolstoelgebruiker § A slope costs a person who pushes a wheelchair effort and is hard to control § REF-01161",
 "Lt": "L MOB d420 A-SELFCARE § c § rolstoelgebruiker § It concerns how a wheelchair user moves over to the toilet, shower seat or bed",
 "Lk": "L MOB d630 A-SELFCARE § c § rolstoelgebruiker § It concerns how a person cooks from a wheelchair",
 "Lw": "L MOB d450 A-STABLE § c § personen met evenwichtsstoornissen of mensen met een heupprothese § People who walk unsteadily hold on, tire or trip",
 "Lc": "L MOB d420 A-SELFCARE § c § liggende verzorging mogelijk is § For people who are lifted out of a wheelchair and cared for lying down"}
def sp(t): return re.sub(r"\s+", " ", re.sub("[\u200b\u2060]", "", t)).strip()
def ab(t): return re.sub(r"\{(\w+)\}", lambda m: PH[m[1]], t)
name, ref = sys.argv[1:3]; ctxonly = sys.argv[3:] == ["ctx"]; dry = int(sys.argv[4]) if sys.argv[3:4] == ["--dry"] else 0
raw = open(f"{R}/retrieval-log/{F[ref]}-full-text.txt", encoding="utf8").read(); PG, HD = {}, {}
PAT = {"REF-00995": r"(?m)^(?:Artikel (\d+(?:/\d+)?)(\.?)|1\. (Situering))$"}.get(ref, r"(?m)^\[PDF page (\d+) of \d+\]()$")
m = list(re.finditer(PAT, raw))
for x, y in zip(m, m[1:] + [None]):
    k = x[1] or "0"
    if ref == "REF-00995" and not x[2]: k = "T" + k
    if k in PG: continue
    PG[k] = sp(raw[x.start():y.start() if y else len(raw)])
if ref == "REF-00995":  # the derived text loses the report from its article 19 on (issue full-text-loses-text-after-less-than); that part was taken from the saved page
    rest = open(W + "/report_rest.txt", encoding="utf8").read(); raw += rest; z = list(re.finditer(r"(?m)^\s*Artikel (\d+)\s*$", rest)); PG["T19b"] = sp(rest[:z[0].start()])
    for x, y in zip(z, z[1:] + [None]): PG["T" + x[1]] = sp(rest[x.start():y.start() if y else len(rest)])
def quote(q, pg):
    a, _, b = q.partition("|"); t = PG[pg]; i = t.find(a); b = b or a; j = t.find(b, i) if i >= 0 else -1
    if j < 0: raise LookupError(f"not in {pg}: {q}")
    return t[i:j + len(b)]
r = Run("row_ids_" + name); terms = json.load(open(W + "/term_ids.json")) if os.path.exists(W + "/term_ids.json") else {}
JU = "BEL"; B = {"n": "named_in_text", "c": "context", "s": "study_participants"}
def place(pg, at):
    t = " ".join(at)
    if ref == "REF-00995":
        z = f"Artikel {pg}" if pg[0] != "T" else "Verslag aan de Vlaamse Regering, " + ("1. Situering" if pg == "T0" else f"artikel {pg[1:].rstrip('b')}")
        return ["--source-section", f"{z} {t}".strip(), "--locator-scheme", "section", "--loc-section", z, *(["--loc-clause", t] if t else [])]
    z = f"Criteriafiche {t}" if t.isdigit() else t
    return ["--source-section", f"{z}, p. {pg}", "--locator-scheme", "section", "--loc-section", z, "--loc-paragraph", f"p. {pg}"]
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
        if "E" in c: r(f"{t}.en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", o["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", c["E"][0], "--translator-kind", "model", "--translator-name", os.environ.get("WHO", "Claude, author instance of run 27"))
d = json.load(open(W + "/ctx.json")) if os.path.exists(W + "/ctx.json") else {}; d[name] = ctx; json.dump(d, open(W + "/ctx.json", "w"), ensure_ascii=False)
print("rows", n, "problems", len(miss)); print("\n".join(miss)); r.end()
