"""Write rows_e.py, rows_l.py and rows_k.py through db.py: the figure or provision, its groups each with its own warrant, the English rendering, and what holds only under a condition. Resumable: row_ids.json."""
from lib import *
import rows_e, rows_l, rows_k
from quotes import where, raw, n
terms = json.load(open(W + "/term_ids.json")); r = Run("row_ids")
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id")
E, L, K = "REF-01028", "REF-01178", "REF-01179"
WH = r"(?:personas? )?(?:usuarias? de |en )sillas? de ruedas|(?:some |many |all )?wheelchair users?"
CV = r"personas con discapacidad visual|braille"
# atomic group: identity, ICF, needs, words that name it, reason when the clause does not name it
G = {
 "W": ("MOB", ["d465"], ["A-REACH"], WH, "Typically concerns wheelchair users: the measure or provision lets a wheelchair pass, stand, turn or come close"),
 "WE": ("MOB", ["d465"], ["A-EFFORT"], WH, "Concerns the effort of moving a wheelchair or of walking with difficulty over a slope or a soft floor"),
 "R": ("MOB", ["d445"], ["A-REACH"], WH, "Typically concerns people who reach, press or open from a wheelchair or with little strength"),
 "P": ("MOB", ["d450"], ["A-STABLE"], r"$^", "Typically concerns people who walk with difficulty or with an aid and need an even step and a hold"),
 "RS": ("MOB", ["d450"], ["A-EFFORT"], r"$^", "Concerns people who can walk or roll only a short way before they must rest"),
 "ST": ("MOB", ["d410"], ["A-EFFORT"], r"$^", "Concerns people who rest on the way and sit down or stand up with difficulty"),
 "RT": ("MOB", ["d460"], ["A-TIME"], r"$^", "Concerns people who move slowly, over a road or through a door"),
 "B": ("BLIND", ["b210"], ["A-NOSIGHT"], CV, "Concerns people who are blind or see little: a contrast, a surface, a sound or a clear way by which they find a place or do not strike an obstacle"),
 "D": ("DEAF", ["b230"], ["A-NOSOUND"], r"$^", "Concerns people who hear badly or not at all: something to be seen, or a sound carried to a hearing aid"),
 "DB": ("DEAFBLIND", [], ["A-TACTILE"], r"$^", "A signal that can be felt serves people who neither see nor hear the light and the sound"),
 "H": ("LMB", ["d440"], ["A-PRECISION"], r"$^", "Concerns people with limited use of their hands, who work a control with the fist or elbow and little force"),
 "HH": ("LMB", ["d440"], ["A-PRECISION"], r"one hand|two hands", "Concerns people with limited use of their hands"),
 "ID": ("ID", [], ["A-PLAIN"], r"$^", "Easy reading, pictures and repeated signs serve people with intellectual disability above all"),
 "K": ("MOB", ["d465"], ["A-REACH"], WH, "Typically concerns wheelchair users, whose knees and feet go under a surface and who use it seated"),
 "T": ("MOB", ["d530"], ["A-SELFCARE"], WH, "Typically concerns wheelchair users, who move over to the toilet from their chair, alone or with help"),
 "TC": ("MOB", ["d530"], ["A-SELFCARE"], WH, "The people who say it, or of whom it is said, are the twelve wheelchair users interviewed"),
 "CA": ("MOB", ["b620"], ["A-SELFCARE"], r"catheteri\w+|catheter", "Seven of the twelve wheelchair users interviewed use a catheter"),
 "TW": ("MOB", ["d510"], ["A-REACH"], WH, "Typically concerns people who wash and look into a mirror from a wheelchair"),
 "SH": ("MOB", ["d510"], ["A-SELFCARE"], WH, "Typically concerns people who wash or change seated, most often wheelchair users"),
 "TR": ("MOB", ["d420"], ["A-REACH"], WH, "Concerns people who move over from a wheelchair to a seat or aid"),
 "PL": ("MOB", ["d920"], ["A-REACH"], r"$^", "Concerns disabled children and adults who play or exercise outdoors, wheelchair users among them"),
 "PK": ("MOB", ["d470"], ["A-REACH"], r"$^", "Typically concerns people who get out of a car into a wheelchair"),
 "HL": ("LPA", [], ["A-SIZE"], r"$^", "A second, lower rail serves people of short stature, and children"),
}
SECOND = json.load(open(W + "/second_reader.json")) if os.path.exists(W + "/second_reader.json") else {}  # what the second reader asked for, before the first migration
def warrant(g, q):
    m = re.search(G[g][3], q, re.I)
    if m and m[0].strip(): return ["named_in_text", m[0].strip(), None]
    return ["context", " ".join(q.split()[:10]), G[g][4]]
def subject(t):
    if isinstance(t, int): return t, True
    if t[:2] == "N:": return terms[t[2:] + ".par"]["parameter_id"], True
    return (terms[t[2:] + ".term"]["term_id"] if t[:2] == "V:" else t), False
def written(val, q):
    """The figure as the Spanish text writes it, when that is with a decimal comma."""
    p = [re.escape(a.replace(".", ",")) for a in val.split(" to ")]
    if "." not in val: return None
    m = re.search(r"(?<![\d,])" + (p[0] + r"\D{1,25}" + p[1] if len(p) == 2 else p[0]) + r"(?![\d,])", q)
    return m[0] if m else None
def write(ref, pre, row):
    tag, t, val, unit, comp, q, sec, setting, grp, en, ex = row; key = f"{pre}.{tag}"
    z = SECOND.get(key, {}); setting = z.get("s", setting); en = z.get("e", en)
    q = raw(ref, q); val = raw(ref, val) if unit is None else val
    gs = grp.split(); sid, par = subject(t); w = where(ref, q); fold = ref == K
    a = ["add-extraction", "--ref-id", ref, "--parameter-id" if par else "--provision-term-id", sid, "--claim-type", "qualitative" if unit is None else "range" if comp == "between" else "numerical", "--claimed-value", val, "--claim-text", q, "--setting", setting, "--jurisdiction", "ESP" if ref == E else "AUS", "--extraction-method", "full-read", "--figure-role", ex.get("role", "claim"), "--measurement-paradigm", ex.get("para", "participatory_spatial" if fold else "stated_unmeasured"), "--device-class", "mixed" if fold else "not_device_scoped", "--root-type", "participatory_finding" if fold else "committee_assertion", "--root-ref-id", ref]
    if ref == E:
        art, _, rest = sec.partition(".") if re.match(r"\d+\.", sec) else sec.partition(" ")
        a += ["--source-section", f"Orden TMA/851/2021, art. {sec}, {w}", "--locator-scheme", "article", "--loc-section", art, *(["--loc-paragraph", rest.split(",")[0]] if rest else []), "--loc-note", f"BOE consolidated text of 3 September 2026, {w} of 25"]
    elif ref == L:
        a += ["--source-section", f"Livable Housing Design Standard 2022 v1.3, {sec}, {w}", "--locator-scheme", "clause", "--loc-section", sec if not re.match(r"\d", sec) else sec.split("(")[0], *(["--loc-clause", sec] if "(" in sec else []), "--loc-note", f"{w} of 21"]
    else: a += ["--source-section", f"{sec}, {w}"]
    if par: a += ["--extraction-status", "verified"]
    aw = ex.get("asw") or (written(val, q) if ref == E and unit else None)
    for f, v in (("--claimed-unit", unit), ("--comparator", comp), ("--value-as-written", aw)):
        if v: a += [f, v]
    idn, icf, nd, _, _ = G[gs[0]]; b, bt, br = warrant(gs[0], q)
    a += (["--identity", idn] if idn else []) + [y for c in icf for y in ("--icf", c)] + [y for c in nd for y in ("--needs", c)] + ["--lens-basis", b, "--lens-basis-text", bt] + (["--lens-basis-reason", br] if br else [])
    if ex.get("harm"): a += ["--harm-finding", "--relation", "insufficient", "--to-label", ex["harm"], "--to-kind", ex["kind"], "--stated", "unnamed" if ex["kind"] == "unnamed" else "inferred", "--quote", q]
    else: a += ["--relation", "none"]
    if not r(key, *a): return
    for g in gs[1:]:
        idn, icf, nd, _, _ = G[g]; b, bt, br = warrant(g, q)
        for f, c in [("--identity", idn)] + [("--icf", c) for c in icf] + [("--needs", c) for c in nd]:
            if c and not r(f"{key}.{g}.{c}", "add-lens-link", "--extraction-id", eid(key), f, c, "--basis", b, "--basis-text", bt, *(["--basis-reason", br] if br else [])) and "already" in r.fails[-1][1]: r.fails.pop()
    if en: r(key + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", eid(key), "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
def cond(f, t):
    q = {x[0]: x[5] for m, p in ((rows_e, "e."), (rows_l, "l.")) for x in [(p + y[0], *y[1:]) for y in m.X]}[f]
    if eid(f) and eid(t): r(f"c {f} {t}", "relate-extraction", "--from", eid(f), "--to-extraction", eid(t), "--relation", "condition_on", "--stated", "named", "--quote", q)
def main():
    for m, ref, p in ((rows_l, L, "l"), (rows_k, K, "k"), (rows_e, E, "e")):
        for x in m.X: write(ref, p, x)
    for f, t in (("e.r10", "e.r10l"), ("e.k10", "e.k10l"), ("e.k8", "e.k8l"), ("l.a14", "l.a14l"), ("l.a20", "l.a20l")): cond(f, t)
    r.end()
if __name__ == "__main__": main()
