"""Writes the rows through db.py as PRELIMINARY: a figure is marked verified only on a second reader's saved report (verify.py). Resumable: row_ids.json."""
from lib import *
from quotes import *
terms = json.load(open(W + "/term_ids.json")); r = Run("row_ids")
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id")
WH = r"[Kk]ørestols?-?\w*(?: og rollatorbrugere)?|[Rr]ollator\w*"
BL = r"personer,? (?:der|som) er blinde(?: (?:og|eller) (?:stærkt )?svagsynede)?|mennesker,? der er blinde eller stærkt svagsynede|personer med nedsat syn|synshandicappede|svagsynede|personnes (?:âgées et )?malvoyantes|personnes avec une déficience visuelle|personnes ayant une déficience visuelle|personnes aveugles"
G = { # identity, ICF, needs, words that name the group, reason when the clause does not name it
 "W": ("MOB", ["d465"], ["A-REACH"], WH, "Typically concerns wheelchair users: the measure or provision lets a wheelchair pass, stand, turn or come close"),
 "WE": ("MOB", ["d465"], ["A-EFFORT"], r"personer i kørestol", "Concerns the effort of moving a wheelchair or of walking with difficulty over a slope"),
 "P": ("MOB", ["d450"], ["A-STABLE"], r"gangbesværede", "Typically concerns people who walk with difficulty or with an aid and need an even step, a firm floor and a hold"),
 "RS": ("MOB", ["d450"], ["A-EFFORT"], r"$^", "Concerns people who can stand or walk only a short while before they must rest"),
 "B": ("BLIND", ["b210"], ["A-NOSIGHT"], BL, "Concerns people who are blind or see little: a contrast, light, a surface, a sound or a clear way by which they find a place or do not strike an obstacle"),
 "D": ("DEAF", ["b230"], ["A-NOSOUND"], r"$^", "Concerns people who hear badly or not at all: something to be seen, or a sound that reaches them clearly"),
 "H": ("LMB", ["d440"], ["A-PRECISION"], r"brugere, der ikke har tilstrækkelig håndfunktion", "Concerns people with limited use of their hands, who work a control or grip a rail with little force"),
 "PK": ("MOB", ["d470"], ["A-REACH"], r"personer med handicap|handicappede", "Typically concerns people who get out of a car into a wheelchair or with a cane"),
 "PB": ("MOB", ["d470"], ["A-REACH"], r"$^", "Concerns people who get out of a car into a wheelchair or with a cane: the section opens with the room that people with mobility impairments need for getting in and out"),
 "HL": ("LPA", ["d445"], ["A-SIZE"], r"$^", "Concerns people of short stature, who reach less high"),
 "C": ("ID", ["b164"], ["A-PLAIN"], r"personer med nedsat orienterings(?:evne|- og reaktionsevne)", "Concerns people for whom a place or sign that is hard to take in, or meeting fast traffic, is a barrier; the handbook speaks of impaired orientation and reaction, cognitive impairment and intellectual disability"),
 "DM": ("DEM", ["b164"], ["A-PLAIN"], r"troubles neurocognitifs|déficience visuelle ou cognitive", "Concerns old people whose orientation or understanding of what they see is impaired, of whom the guide speaks beside people who see badly"),
 "NV": ("NDV", [], ["A-STIMULUS"], r"$^", "Concerns people whom noise overwhelms"),
 "AL": (None, ["b435"], ["A-TRIGGER"], r"$^", "Concerns people with allergy to pollen or scent, whom no group of the list names"),
 "MO": ("MOB", ["d455"], ["A-REACH"], r"$^", "Concerns disabled people as a whole: plans and works are to be checked for them or by them; people with mobility needs are among them"),
}
EX = "The words stand in the drawing only and not in the text layer; read in the page image of this session."
def warrant(g, q):
    m = re.search(G[g][3], q)
    if m and m[0].strip(): return ["named_in_text", m[0].strip(), None]
    return ["context", " ".join(q.split()[:10]), G[g][4]]
def subject(t):
    if t[:2] == "N:": return terms[t[2:] + ".par"]["parameter_id"], True
    if t.isdigit() or t[0] == "P": return int(t.strip("P")), True
    return (terms[t[2:] + ".term"]["term_id"] if t[:2] == "V:" else "TERM-" + t[1:]), False
def write(ref, pre, x):
    tag, cl, q, setting, grp, tg = x[:6]; o = opts(x[6]); en = x[7] if len(x) > 7 else None
    q0, page = find(ref, q, int(o["page"]) if o.get("page") else None); tgs = list(targets(tg)); lst = lambda k, i: ((o.get(k) or "").split(",") + ["-"] * 9)[i] if o.get(k) else "-"
    for i, y in enumerate(tgs):
        key = f"{pre}.{tag}" + (f".{i + 1}" if len(tgs) > 1 else ""); num = len(y) > 2
        val, unit, comp, suf = (y[1], y[2], y[3], y[4]) if num else (y[1], None, None, "")
        role = o.get("role", "claim"); st = setting + (f"; {suf}" if suf else "") + ("; recommended, not required" if o["rec"] else "")
        sid, par = subject(y[0])
        a = ["add-extraction", "--ref-id", ref, "--parameter-id" if par else "--provision-term-id", sid, "--claim-type", ("range" if comp == "between" else "numerical") if num else "qualitative", "--claimed-value", val, "--claim-text", q0, "--setting", st, "--extraction-method", "full-read", "--figure-role", role, "--root-type", "committee_assertion", "--measurement-paradigm", "stated_unmeasured", "--device-class", "not_device_scoped"]
        a += ["--echo-of", o["echo"].replace("_", " ")] if o.get("echo") else ["--root-ref-id", ref]
        cn, sec = {DA: "DNK", VO: "CHE", ES: "FRA"}[ref], cl
        a += ["--jurisdiction", cn, "--source-section", f"{sec}, PDF p. {page}"]
        if ref == DA: a += ["--locator-scheme", "section", "--loc-section", cl.split(",")[0], "--loc-paragraph", f"PDF p. {page}"]
        if q[0] == "=": a += ["--verbatim-exempt", f"{EX} File: e27faca0837052a9.p{page - 1:04d}.png"]
        for f, v in (("--claimed-unit", unit), ("--comparator", comp), ("--value-as-written", (o.get("as") or "").replace("_", " "))):
            if v: a += [f, v]
        gs = grp.split(); idn, icf, nd, _, _ = G[gs[0]]; b, bt, br = warrant(gs[0], q0)
        a += (["--identity", idn] if idn else []) + [w for c in icf for w in ("--icf", c)] + [w for c in nd for w in ("--needs", c)] + ["--lens-basis", b, "--lens-basis-text", bt] + (["--lens-basis-reason", br] if br else [])
        to = lst("harm", i)
        if to != "-": a += ["--harm-finding"] + ["--relation", "insufficient", "--to-extraction", eid(to), "--stated", "named", "--quote", q0]
        else: a += ["--relation", "none"]
        if not r(key, *a): continue
        for g in gs[1:]:
            idn, icf, nd, _, _ = G[g]; b, bt, br = warrant(g, q0)
            for f, c in [("--identity", idn)] * bool(idn) + [("--icf", c) for c in icf] + [("--needs", c) for c in nd]:
                if not any(c in ([G[h][0]] + G[h][1] + G[h][2]) for h in gs[:gs.index(g)]):
                    r(f"{key}.{g}.{c}", "add-lens-link", "--extraction-id", eid(key), f, c, "--basis", b, "--basis-text", bt, *(["--basis-reason", br] if br else []))
        if en: r(key + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", eid(key), "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
def main():
    for name, ref, pre in (("rows_a", DA, "a"), ("rows_v", VO, "v"), ("rows_e", ES, "e"), ("rows_b", DA, "b"), ("rows_w", VO, "w"), ("rows_f", ES, "f")):
        for x in rows(name): write(ref, pre, x)
    r.end()
if __name__ == "__main__": main()
