"""Passes the cells of a rows file through db.py. Every judged cell stands in the block as its reader wrote it; this script fills none.
Block: @tag article place | Q quote start|end | C setting | R role words | L identity icf need § basis (n named, c context) § words § reason | H label § quote § kind § stated
| one S line a row: subject type § value § unit § comparator § as written § words that end the setting | E English. '-' as a code: no code of that kind.
R: own = the document's own demand (claim, committee assertion, itself the root, stated and not measured, no device); otherwise role § root type § root ref § echo of § paradigm § device.
{..} stands for a phrase of AB, chosen row by row to save typing. Usage: load.py FILE REF [--dry N | ctx]"""
from lib import *
F = {"REF-00990": S + "/a4390f9b6c346623", "REF-01248": S + "/7891640d331a0196", "REF-01249": S + "/f895053c75843247"}
AB = dict(mp="measurement_primary", c="claim", f="finding", d="condition", ca="committee_assertion", un="untraced", su="stated_unmeasured", nd="not_device_scoped", pf="participatory_finding")
PH = {"way": "accessible way for people on foot in a street, new or altered", "al": "new or altered", "dw": "paving with domes that warns people who do not see, in a street, new or altered",
 "cs": "free space for one wheelchair before a button, bench or other fitting in a street, new or altered", "rp": "ramp in a street or public way, new or altered; not a dropped kerb and not a pavement that follows the slope of the street",
 "sr": "stairs on a way for people on foot in a street, new or altered", "rs": "handrail of a ramp or stair in a street, new or altered; not at a dropped kerb", "hx": "not at the inside turn of a rail that runs on, and shorter in alterations where it would narrow the accessible way",
 "sg": "sign in a street meant for people on foot only, those of buses and trams included, or any sign on a path shared with cyclists; not timetables, maps or signs on push buttons",
 "roll": "Wheels catch or stall on a loose, uneven or gapped surface", "wal": "People who walk with difficulty or with an aid can trip or slip here", "see": "What stands out in lightness is found by people who see badly", "slow": "People who walk slowly or roll need the time to get across", "cross": "People who do not see start later and cannot judge how far it still is",
 "hnd": "Concerns people with little strength or use of their hands", "rch": "Concerns people who reach it from a wheelchair", "find": "A person who does not see looks for the button where it always stands", "which": "Buttons that stand apart tell a person who does not see which street is meant", "db": "A sign that is felt also reaches people who neither see nor hear",
 "bj": "buildings in Japan used by the general public or mainly by old or disabled people, of 2000 square metres or more, new, extended or changed in use",
 "lb": "passenger lift on the accessible route of a building, used by the general public or mainly by blind people; not where the minister has found that blind people are not hindered; buildings in Japan of 2000 square metres or more, new, extended or changed in use",
 "walk": "People who walk with difficulty slip or trip", "hold": "People who walk unsteadily hold on", "pass": "It decides whether a wheelchair can pass, stand or turn", "hear": "A person who does not see hears where the lift is and what it does",
 "Ab": "L BLIND b210 A-NOSIGHT § c § pedestrians who are blind § The chapter speaks to blind people, who need the signal by sound and touch",
 "Lw": "L MOB d465 A-REACH § c § readily accessible to and usable by pedestrians with disabilities § Concerns people in wheelchairs: the measure or provision decides whether a wheelchair can pass, stand, turn or come close § REF-00468",
 "Ls": "L MOB d465 A-EFFORT § c § readily accessible to and usable by pedestrians with disabilities § Concerns people who push or drive a wheelchair or walk with difficulty: a slope costs effort and is hard to control § REF-01161",
 "Lt": "L MOB d465 A-REACH § c § readily accessible to and usable by pedestrians with disabilities § Concerns people in wheelchairs: a wheelchair drifts or tips on a surface that slopes sideways or is not level",
 "Lr": "L MOB d445 A-REACH § c § reach § Concerns people who reach and work things from a wheelchair § REF-00468",
 "Lb": "L BLIND d460 A-TACTILE § c § to warn of hazards § The paving is felt with a cane or underfoot by people who are blind or see little",
 "Lc": "L BLIND b210 A-NOSIGHT § c § readily accessible to and usable by pedestrians with disabilities § A person who does not see finds the edge or object with a cane, or walks into what the cane does not meet",
 "Lg": "L BLIND b210 A-NOSIGHT § c § pedestrians who are blind or have low vision § People who do not see the signal need it by sound or touch", "Lx": "L BLIND b210 A-NOSIGHT § c § traffic control signal § A person who does not see cannot tell when vehicles over several lanes have stopped",
 "Lp": "L MOB d465 A-REACH § c § accessible § A person who uses a wheelchair needs the room and the place to move between car and chair",
 "Lh": "L MOB d450 A-STABLE § c § readily accessible to and usable by pedestrians with disabilities § People who walk unsteadily hold on and need even, closed steps", "Lv": "L BLIND b210 - § c § Visual Characters on Signs § Size, contrast and shape of letters matter to people who see badly"}
def sp(t): return re.sub(r"\s+", " ", re.sub("[\u200b\u2060]", "", t)).strip()
def ab(t): return re.sub(r"\{(\w+)\}", lambda m: PH[m[1]], t)
name, ref = sys.argv[1:3]; ctxonly = sys.argv[3:] == ["ctx"]; dry = int(sys.argv[4]) if sys.argv[3:4] == ["--dry"] else 0
raw = open(f"{R}/retrieval-log/{F[ref]}-full-text.txt", encoding="utf8").read(); PG, HD = {}, {}
HEADS = {"Accessible Pedestrian Signals (APS)": "head", "New kinds of APS": "new", "Pushbutton locator tones.": "tone", "Tactile arrows.": "arrow", "Audible walk indications.": "walk", "Vibrotactile walk indications.": "vibro", "Automatic volume adjustment.": "volume", "Audible Beaconing": "beacon", "Other features": "other", "Location is Important!": "place", "Using APS effectively": "using", "Accessible Countdown Sidebar": "count", "Bibliography:": "bib"}
PAT = {"REF-00990": r"(?m)^第([一二三四五六七八九十]+)条()$", "REF-01248": r"(?m)^(?:§ )?(R?\d+(?:\.\d+)+|R\d+)\.? ([A-Z].*)$", "REF-01249": r"(?m)^(" + "|".join(map(re.escape, HEADS)) + r")()$"}[ref]
m = list(re.finditer(PAT, raw))
for x, y in zip(m, m[1:] + [None]):
    k = HEADS.get(x[1], x[1])
    if k in PG and ref != "REF-01248": continue
    PG[k] = sp(raw[x.start():y.start() if y else len(raw)]); HD[k] = sp(x[2]) or x[1]
if ref == "REF-01248": PG = {k: v for k, v in PG.items()}
def quote(q, pg):
    a, _, b = q.partition("|"); t = PG[pg]; i = t.find(a); b = b or a; j = t.find(b, i) if i >= 0 else -1
    if j < 0: raise LookupError(f"not in {pg}: {q}")
    return t[i:j + len(b)]
r = Run("row_ids_" + name); terms = json.load(open(W + "/term_ids.json")) if os.path.exists(W + "/term_ids.json") else {}
JU = {"REF-00990": "JPN"}.get(ref, "USA"); B = {"n": "named_in_text", "c": "context", "s": "study_participants"}
def place(pg, at):
    if ref == "REF-01249": return ["--source-section", HD[pg]]
    if ref == "REF-01248": return ["--source-section", f"{pg}, {HD[pg]}", "--locator-scheme", "section", "--loc-section", pg]
    return ["--source-section", f"第{pg}条 {' '.join(at)}".strip(), "--locator-scheme", "section", "--loc-section", f"第{pg}条", *(["--loc-clause", " ".join(at)] if at else [])]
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
        if "E" in c: r(f"{t}.en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", o["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", c["E"][0], "--translator-kind", "model", "--translator-name", os.environ.get("WHO", "Claude, author instance of run 25"))
d = json.load(open(W + "/ctx.json")) if os.path.exists(W + "/ctx.json") else {}; d[name] = ctx; json.dump(d, open(W + "/ctx.json", "w"), ensure_ascii=False)
print("rows", n, "problems", len(miss)); print("\n".join(miss)); r.end()
