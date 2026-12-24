"""Writes the rows through db.py as PRELIMINARY: a figure is marked verified only when the second reader has checked that row (verify.py). Resumable: row_ids.json."""
from lib import *
from quotes import *
terms = json.load(open(W + "/term_ids.json")); r = Run("row_ids")
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id")
WH = r"[Ww]heelchair users?|person in a wheelchair|[Ww]heelchairs?\b|Rollstuhlfahrer\w*|rollstuhlgerecht\w*|Rollstuhl\w*"
BL = r"[Pp]ersons? with visual impairments?|persons with sensory impairment|sehbehinderte\w*|blinden? oder sehbehinderten? \w+|blinde oder sehbehinderte Personen|Sehbehinderung, Blindheit"
G = { # identity, ICF, needs, words that name the group, reason when the clause does not name it
 "W": ("MOB", ["d465"], ["A-REACH"], WH, "Typically concerns wheelchair users: the measure or provision lets a wheelchair pass, stand, turn or come close"),
 "WE": ("MOB", ["d465"], ["A-EFFORT"], r"$^", "Concerns the effort of moving a wheelchair or of walking with difficulty over a slope or a soft floor"),
 "R": ("MOB", ["d445"], ["A-REACH"], WH, "Typically concerns people who reach, press or open from a wheelchair or with little strength"),
 "P": ("MOB", ["d450"], ["A-STABLE"], r"persons? with ambulant mobility impairment|Person using crutches|elderly or persons with disabilities", "Typically concerns people who walk with difficulty or with an aid and need an even step, a firm floor and a hold"),
 "RS": ("MOB", ["d450"], ["A-EFFORT"], r"$^", "Concerns people who can walk only a short way before they must rest"),
 "RT": ("MOB", ["d460"], ["A-TIME"], WH, "Concerns people who move slowly through a door"),
 "B": ("BLIND", ["b210"], ["A-NOSIGHT"], BL, "Concerns people who are blind or see little: a contrast, a surface, a sound or a clear way by which they find a place or do not strike an obstacle"),
 "D": ("DEAF", ["b230"], ["A-NOSOUND"], r"persons who are deaf or hard-of-hearing|persons who are hard-of-hearing|Hörhilfen", "Concerns people who hear badly or not at all: something to be seen, or a sound that is to reach them clearly"),
 "H": ("LMB", ["d440"], ["A-PRECISION"], r"motorische Einschränkungen", "Concerns people with limited use of their hands, who work a control with little force and no fine grip"),
 "K": ("MOB", ["d465"], ["A-REACH"], WH, "Typically concerns wheelchair users, whose knees and feet go under a surface and who use it seated"),
 "T": ("MOB", ["d530"], ["A-SELFCARE"], WH, "Typically concerns wheelchair users and others who move over to the toilet or hold on beside it"),
 "TW": ("MOB", ["d510"], ["A-REACH"], WH, "Typically concerns people who wash and look into a mirror from a wheelchair"),
 "SH": ("MOB", ["d510"], ["A-SELFCARE"], WH, "Typically concerns people who wash seated, most often wheelchair users"),
 "TR": ("MOB", ["d420"], ["A-REACH"], WH, "Concerns people who move over from a wheelchair to a bath, bed or seat"),
 "PK": ("MOB", ["d470"], ["A-REACH"], r"$^", "Typically concerns people who get out of a car into a wheelchair"),
 "HL": ("LPA", ["d445"], ["A-SIZE"], r"kleinwüchsige\w* Menschen", "Concerns people of short stature, who reach and see less high"),
 "SR": ("MOB", ["d465"], ["A-REACH"], WH, "Concerns people who use a wheelchair or walk with difficulty, who are slow in the open and cannot well hold an umbrella"),
 "VW": ("MOB", ["d465"], ["A-REACH"], r"$^", "Concerns people in a wheelchair, who see and are seen through a panel only if it starts low"),
 "VD": ("DEAF", ["b230"], ["A-NOSOUND"], r"$^", "Concerns people who do not hear somebody coming from behind a door and see them through the panel"),
 "TB": ("MOB", ["d420"], ["A-SELFCARE"], r"$^", "Concerns people who move over, or are lifted, from a wheelchair to a bed on which they are changed"),
 "CB": ("ID", [], ["A-SELFCARE"], r"$^", "Concerns adults with severe intellectual and other disabilities, who are changed lying down"),
 "FS": ("MOB", ["d420"], ["A-STABLE"], r"$^", "Concerns people who stand unsteadily or move over from a wheelchair and may slip on a wet surface"),
 "HT": ("MOB", ["d510"], ["A-SELFCARE"], r"$^", "Concerns people who do not feel heat or cannot move away quickly from hot water"),
 "CD": ("DEM", ["b164"], ["A-PLAIN"], r"$^", "Concerns people living with dementia, who follow short, simple and constant signs more easily"),
 "C": ("ID", ["b164"], ["A-PLAIN"], r"kognitive Einschränkungen", "Concerns people for whom much or changing information at once is hard to take in"),
}
SECOND = json.load(open(W + "/second_reader.json")) if os.path.exists(W + "/second_reader.json") else {}
def warrant(g, q):
    m = re.search(G[g][3], q)
    if m and m[0].strip(): return ["named_in_text", m[0].strip(), None]
    return ["context", " ".join(q.split()[:10]), G[g][4]]
def subject(t):
    if t.isdigit(): return int(t), True
    if t[:2] == "N:": return terms[t[2:] + ".par"]["parameter_id"], True
    return (terms[t[2:] + ".term"]["term_id"] if t[:2] == "V:" else "TERM-" + t[1:]), False
def write(ref, pre, x):
    tag, cl, q, setting, grp, tg = x[:6]; o = opts(x[6] if len(x) > 6 else ""); en = x[7] if len(x) > 7 else None
    q0, page = find(ref, q); hq = q0; tgs = list(targets(tg))
    for i, y in enumerate(tgs, 1):
        key = f"{pre}.{tag}" + (f".{i}" if len(tgs) > 1 else ""); z = SECOND.get(key, {}); par0 = len(y) > 2
        val, unit, comp, suf = (y[1], y[2], y[3], y[4]) if par0 else (y[1], None, None, "")
        st = z.get("s") or setting + (f"; {suf}" if suf else "") + ("; recommended, not required" if o["rec"] else "")
        sid, par = subject(y[0]); gs = (z.get("g") or grp).split(); num = r"(?<!\d)" 
        a = ["add-extraction", "--ref-id", ref, "--parameter-id" if par else "--provision-term-id", sid, "--claim-type", "qualitative" if not par else "range" if comp == "between" else "numerical", "--claimed-value", val, "--claim-text", q0, "--setting", st, "--extraction-method", "full-read", "--figure-role", o.get("role", "claim"), "--root-ref-id", ref, "--root-type", "committee_assertion", "--measurement-paradigm", "stated_unmeasured", "--device-class", "not_device_scoped"]
        if ref == SG: a += ["--jurisdiction", "SGP", "--source-section", f"{cl}, PDF p. {page}", "--locator-scheme", "clause", "--loc-section", [s for a_, s in ((1, "Chapter 1"), (18, "Chapter 2"), (23, "Chapter 3"), (29, "Chapter 4"), (61, "Chapter 5"), (86, "Chapter 6"), (94, "Chapter 7"), (102, "Chapter 8"), (108, "Chapter 9")) if a_ <= page][-1], "--loc-clause", cl]
        elif ref == EU: a += ["--jurisdiction", "EU", "--source-section", f"Anhang, {cl}, PDF p. {page}", "--locator-scheme", "clause", "--loc-section", "Anlage M" if cl[:6] == "Anlage" else "Anhang", "--loc-clause", cl]
        else: a += ["--jurisdiction", "INT", "--source-section", cl]
        nt = {"fig": "Read in the drawing, page 14 of the PDF (page image of this session): the text layer gives the numbers apart from their drawings."} if o["fig"] else {}
        for f, v in (("--claimed-unit", unit), ("--comparator", comp), ("--notes", nt.get("fig"))):
            if v: a += [f, v]
        idn, icf, nd, _, _ = G[gs[0]]; b, bt, br = warrant(gs[0], q0)
        a += ["--identity", idn] + [w for c in icf for w in ("--icf", c)] + [w for c in nd for w in ("--needs", c)] + ["--lens-basis", b, "--lens-basis-text", bt] + (["--lens-basis-reason", br] if br else [])
        if o.get("harm"): a += ["--harm-finding", "--relation", "insufficient", "--to-label", o["harm"], "--to-kind", o["kind"], "--stated", "unnamed" if o["kind"] == "unnamed" else "inferred", "--quote", hq]
        else: a += ["--relation", "none"]
        if not r(key, *a): continue
        for g in gs[1:]:
            idn, icf, nd, _, _ = G[g]; b, bt, br = warrant(g, q0)
            for f, c in [("--identity", idn)] + [("--icf", c) for c in icf] + [("--needs", c) for c in nd]:
                if not any(c in ([G[h][0]] + G[h][1] + G[h][2]) for h in gs[:gs.index(g)]):
                    r(f"{key}.{g}.{c}", "add-lens-link", "--extraction-id", eid(key), f, c, "--basis", b, "--basis-text", bt, *(["--basis-reason", br] if br else []))
        if en: r(key + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", eid(key), "--target-language", "EN", "--stage", "judgment", "--text", SECOND.get(f"{pre}.{tag}", {}).get("e", en), "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
COND = [("s.lv15", 119), ("s.lv50", 119), ("s.lv175", 119), ("s.rnarrow", 149), ("t.rmpw", "t.ttw"), ("t.gat2", "t.gate"), ("t.ple", "t.plw.1"), ("t.xch", "t.xw.1"), ("t.nat", "t.trk"), ("t.trk1", "t.trk"), ("s.wcsch", "s.wcall"), ("s.famcom.1", "s.wsize.1"), ("s.famcom.2", "s.wsize.1")]
def main():
    Q = {}
    for name, ref, pre in (("rows_s", SG, "s"), ("rows_t", EU, "t"), ("rows_h", HG, "h")):
        for x in rows(name): write(ref, pre, x); Q[f"{pre}.{x[0]}"] = find(ref, x[2])[0]
    for f, t in COND:
        t2 = t if isinstance(t, int) else eid(t)
        if eid(f) and t2: r(f"c {f}", "relate-extraction", "--from", eid(f), "--to-extraction", t2, "--relation", "condition_on", "--stated", "named", "--quote", Q[re.sub(r"\.\d+$", "", f)])
    r.end()
if __name__ == "__main__": main()
