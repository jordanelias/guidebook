"""Writes the rows through db.py as PRELIMINARY: a figure is marked verified only on a second reader's saved report (verify.py). Resumable: row_ids.json."""
from lib import *
from quotes import *
terms = json.load(open(W + "/term_ids.json")); r = Run("row_ids")
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id")
WH = r"pessoas? em cadeiras? de rodas|cadeiras? de rodas|[Ww]heelchair users?|[Ww]heelchairs?\b|fauteuil roulant"
BL = r"pessoas com deficiência d?a? ?vis(?:ão|ual)|deficiência visual|blind and partially sighted passengers|persons with visual disability|personnes malvoyantes|personne aveugle"
G = { # identity, ICF, needs, words that name the group, reason when the clause does not name it
 "W": ("MOB", ["d465"], ["A-REACH"], WH, "Typically concerns wheelchair users: the measure or provision lets a wheelchair pass, stand, turn or come close"),
 "WE": ("MOB", ["d465"], ["A-EFFORT"], r"$^", "Concerns the effort of moving a wheelchair or of walking with difficulty over a slope"),
 "R": ("MOB", ["d445"], ["A-REACH"], WH, "Typically concerns people who reach, press or open from a wheelchair or with little strength"),
 "P": ("MOB", ["d450"], ["A-STABLE"], r"walkers or rollators", "Typically concerns people who walk with difficulty or with an aid and need an even step, a firm floor and a hold"),
 "RS": ("MOB", ["d450"], ["A-EFFORT"], r"$^", "Concerns people who can stand or walk only a short while before they must rest"),
 "RT": ("MOB", ["d460"], ["A-TIME"], WH, "Concerns people who move slowly through a door or over a road"),
 "B": ("BLIND", ["b210"], ["A-NOSIGHT"], BL, "Concerns people who are blind or see little: a contrast, a surface, a sound or a clear way by which they find a place or do not strike an obstacle"),
 "D": ("DEAF", ["b230"], ["A-NOSOUND"], r"$^", "Concerns people who hear badly or not at all: something to be seen, or a voice that is to reach them clearly"),
 "H": ("LMB", ["d440"], ["A-PRECISION"], r"$^", "Concerns people with limited use of their hands, who work a control with little force and no fine grip"),
 "K": ("MOB", ["d465"], ["A-REACH"], WH, "Typically concerns wheelchair users, whose knees and feet go under a surface and who use it seated"),
 "T": ("MOB", ["d530"], ["A-SELFCARE"], WH, "Typically concerns wheelchair users and others who move over to the toilet or hold on beside it"),
 "TW": ("MOB", ["d510"], ["A-REACH"], WH, "Typically concerns people who wash and look into a mirror from a wheelchair"),
 "SH": ("MOB", ["d510"], ["A-SELFCARE"], WH, "Typically concerns people who wash seated, most often wheelchair users"),
 "TR": ("MOB", ["d420"], ["A-REACH"], WH, "Concerns people who move over from a wheelchair to a bath, shower or bench"),
 "PK": ("MOB", ["d470"], ["A-REACH"], r"$^", "Typically concerns people who get out of a car into a wheelchair"),
 "HL": ("LPA", ["d445"], ["A-SIZE"], r"people of small stature", "Concerns people of short stature, who reach and see less high"),
 "FS": ("MOB", ["d450"], ["A-STABLE"], r"$^", "Concerns people who stand unsteadily or move over from a wheelchair and may slip on a wet surface"),
 "HT": ("SCI", ["d510"], ["A-SELFCARE"], r"$^", "Concerns people whose legs do not feel an edge beneath a washbasin"),
 "C": ("ID", ["b164"], ["A-PLAIN"], r"$^", "Concerns people for whom much, fast or changing information at once is hard to take in"),
 "LS": ("MOB", ["d455"], ["A-REACH"], r"$^", "Concerns people who cannot leave a lift that has stopped, or get up from the floor, without help"),
 "NV": ("NDV", [], ["A-STIMULUS"], r"$^", "Concerns people whom noise and crowds in a large station overwhelm"),
}
NOTE = {"fig": "Read in the drawing (page image of this session): the text layer gives the numbers beside letters, the drawing says what each letter measures."}
def warrant(g, q):
    m = re.search(G[g][3], q)
    if m and m[0].strip(): return ["named_in_text", m[0].strip(), None]
    return ["context", " ".join(q.split()[:10]), G[g][4]]
def subject(t):
    if t.isdigit() or t[0] == "P": return int(t.strip("P")), True
    return (terms[t[2:] + ".term"]["term_id"] if t[:2] == "V:" else "TERM-" + t[1:]), False
def write(ref, pre, x):
    tag, cl, q, setting, grp, tg = x[:6]; o = opts(x[6]); en = x[7] if len(x) > 7 else None
    q0, page = find(ref, q); tgs = list(targets(tg)); lst = lambda k, i: ((o.get(k) or "").split(",") + ["-"] * 9)[i] if o.get(k) else "-"
    for i, y in enumerate(tgs):
        key = f"{pre}.{tag}" + (f".{i + 1}" if len(tgs) > 1 else ""); num = len(y) > 2
        val, unit, comp, suf = (y[1], y[2], y[3], y[4]) if num else (y[1], None, None, "")
        role = o.get("role", "claim"); st = setting + (f"; {suf}" if suf else "") + ("; recommended, not required" if o["rec"] else "")
        sid, par = subject(y[0])
        a = ["add-extraction", "--ref-id", ref, "--parameter-id" if par else "--provision-term-id", sid, "--claim-type", ("range" if comp == "between" else "numerical") if num else "qualitative", "--claimed-value", val, "--claim-text", q0, "--setting", st, "--extraction-method", "full-read", "--figure-role", role, "--root-type", "committee_assertion", "--measurement-paradigm", "stated_unmeasured", "--device-class", "not_device_scoped"]
        a += ["--echo-of", o["echo"]] if o.get("echo") else ["--root-ref-id", ref]
        loc = lambda p, s: ["--jurisdiction", p, "--source-section", f"{s}, PDF p. {page}"]
        if ref == PT: a += loc("PRT", "Anexo, " + cl) + ["--locator-scheme", "clause", "--loc-section", ".".join(cl.split(".")[:2]), "--loc-clause", cl]
        elif ref == GF: a += loc("EU", cl) + ["--locator-scheme", "clause", "--loc-section", cl, "--loc-paragraph", f"PDF p. {page}"]
        else: a += loc("EU", cl)
        for f, v in (("--claimed-unit", unit), ("--comparator", comp if role != "finding" else None), ("--notes", NOTE["fig"] if o["fig"] else None), ("--value-as-written", o.get("as"))):
            if v: a += [f, v]
        gs = grp.split(); idn, icf, nd, _, _ = G[gs[0]]; b, bt, br = warrant(gs[0], q0)
        a += ["--identity", idn] + [w for c in icf for w in ("--icf", c)] + [w for c in nd for w in ("--needs", c)] + ["--lens-basis", b, "--lens-basis-text", bt] + (["--lens-basis-reason", br] if br else [])
        to = lst("harm", i)
        if to != "-": a += ["--harm-finding"] + ["--relation", "insufficient", "--to-extraction", to, "--stated", "named", "--quote", q0]
        else: a += ["--relation", "none"]
        if not r(key, *a): continue
        for g in gs[1:]:
            idn, icf, nd, _, _ = G[g]; b, bt, br = warrant(g, q0)
            for f, c in [("--identity", idn)] + [("--icf", c) for c in icf] + [("--needs", c) for c in nd]:
                if not any(c in ([G[h][0]] + G[h][1] + G[h][2]) for h in gs[:gs.index(g)]):
                    r(f"{key}.{g}.{c}", "add-lens-link", "--extraction-id", eid(key), f, c, "--basis", b, "--basis-text", bt, *(["--basis-reason", br] if br else []))
        if en: r(key + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", eid(key), "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
COND = [("p.rise6", 109), ("p.rise8", 110), ("p.r10.2", "p.r10.1"), ("p.r10.3", "p.r10.1"), ("p.r12.1", 111), ("p.r12.2", 111), ("p.rhh.1", 109), ("p.srmp.2", "p.srmp.1"), ("p.srml", "p.srmp.1")]
def main():
    Q = {}
    for name, ref, pre in (("rows_p", PT, "p"), ("rows_q", PT, "q"), ("rows_d", DF, "d"), ("rows_g", GF, "g"), ("rows_e", DF, "e"), ("rows_h", GF, "h")):
        for x in rows(name): write(ref, pre, x); Q[f"{pre}.{x[0]}"] = find(ref, x[2])[0]
    q6, q8 = Q["p.rise6"], Q["p.rise8"]
    for f, t in COND:
        f2, t2 = (z if isinstance(z, int) else eid(z) for z in (f, t))
        if f2 and t2: r(f"c {f}", "relate-extraction", "--from", f2, "--to-extraction", t2, "--relation", "condition_on", "--stated", "named", "--quote", {143: q6, 144: q8}.get(f) or Q[re.sub(r"\.\d+$", "", f)])
    r.end()
if __name__ == "__main__": main()
