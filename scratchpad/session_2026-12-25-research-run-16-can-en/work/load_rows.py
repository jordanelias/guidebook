"""Writes the rows through db.py as PRELIMINARY: a figure is marked verified only on a second reader's saved report (verify.py). Resumable: row_ids.json."""
from lib import *
from quotes import *
terms = json.load(open(W + "/term_ids.json")); r = Run("row_ids")
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id")
BL = r"[Vv]ision impaired people|those who may have issues with low vision|people who are visually impaired|visually impaired people|blind people"
G = { # identity, ICF, needs, words that name the group, reason when the clause does not name it
 "W": ("MOB", ["d465"], ["A-REACH"], r"wheelchair users|wheelchair and other mobility aid users|wheelchair and mobility scooter users|wheelchair", "Typically concerns wheelchair users: the measure or provision lets a wheelchair pass, turn, come close or go in"),
 "P": ("MOB", ["d450"], ["A-STABLE"], r"people with walking difficulties|users of walking aids|people with other mobility impairments|those with motor issues that accompany a cognitive disability|other people with mobility impairment", "Typically concerns people who walk with difficulty or with an aid and need an even way, a firm hold or a seat they can rise from"),
 "RS": ("MOB", ["d450"], ["A-EFFORT"], r"$^", "Concerns people who can walk or stand only a short while before they must rest"),
 "B": ("BLIND", ["b210"], ["A-NOSIGHT"], BL, "Concerns people who are blind or see badly: a surface to be felt, a kerb, a contrast, light or braille by which they find the way and keep out of danger"),
 "D": ("DEAF", ["b230"], ["A-NOSOUND"], r"DDBHHD\+ (?:community|individuals)|Deaf people|DDBHHD\+|Deaf individuals|Deaf", "The report is on deaf and hard of hearing people, of whom this is said"),
 "DB": ("DEAFBLIND", ["b230"], ["A-TACTILE"], r"DDBHHD\+ (?:community|individuals)|DDBHHD\+", "The report's people include deafblind people (its key terms), of whom 11.4 % of those interviewed are"),
 "H": ("LMB", ["d440"], ["A-PRECISION"], r"$^", "Concerns people with limited strength or use of their hands, who work a door or a flush"),
 "HL": ("LPA", ["d445"], ["A-SIZE"], r"individuals are short", "Concerns people of short stature, who reach less high"),
 "C": ("ID", ["b164"], ["A-PLAIN"], r"people with cognitive/intellectual disabilities|people with intellectual/developmental disabilities|someone with a cognitive disability|those with motor issues that accompany a cognitive disability", "The study is on people with intellectual or developmental disabilities: whether a place, sign or device can be understood and found"),
 "CG": ("ID", ["b164"], ["A-PLAIN"], r"$^", "The section names people with non-visible impairments among those helped by a place that can be predicted and read; people with intellectual disability are among them"),
 "S": ("ID", ["b156"], ["A-STIMULUS"], r"those with cognitive disabilities|people with developmental disabilities", "The study is on people with intellectual or developmental disabilities: light, sound, air or clutter that overwhelms or unsettles"),
 "A": ("AUT", ["b156"], ["A-STIMULUS"], r"autism-friendly environment|people with autism|People with autism|individuals with ASD|children with autism|children with ASD", "Taken by the authors from guidelines and studies on autistic people"),
 "PN": ("PAIN", ["b280"], ["A-EFFORT"], r"people with painful conditions such as arthritis|finds the surface uncomfortable", "Concerns people for whom a ribbed or studded surface hurts underfoot"),
}
EX = "The words stand in the drawing only and not in the text layer; read in the page image of this session."
def warrant(g, q):
    m = re.search(G[g][3], q)
    if m and m[0].strip(): return ["named_in_text", m[0].strip(), None]
    return ["context", " ".join(q.split()[:10]), G[g][4]]
def subject(t):
    if t[:2] == "N:" and t[2:] + ".par" not in terms: t = "V:" + t[2:]
    if t[:2] == "N:": return terms[t[2:] + ".par"]["parameter_id"], True
    if t.isdigit() or t[0] == "P": return int(t.strip("P")), True
    return (terms[t[2:] + ".term"]["term_id"] if t[:2] == "V:" else "TERM-" + t[1:]), False
CN = {TP: "GBR", QW: "CAN", DD: "CAN"}
PDF = "a4994db43e55fd3b"
def write(ref, pre, x):
    tag, cl, q, setting, grp, tg = x[:6]; o = opts(x[6])
    q0, page = find(ref, q, int(o["page"]) if o.get("page") else None); tgs = list(targets(tg)); us = lambda k: (o.get(k) or "").replace("_", " ")
    for i, y in enumerate(tgs):
        key = f"{pre}.{tag}" + (f".{i + 1}" if len(tgs) > 1 else ""); num = len(y) > 2
        val, unit, comp, suf = (y[1], y[2], y[3], y[4]) if num else (y[1], None, None, "")
        role = o.get("role", "claim" if ref == TP else "finding"); st = setting + (f"; {suf}" if suf else "") + ("; recommended" if o["rec"] else "")
        sid, par = subject(y[0]); st = us(f"set{i + 1}") or st
        root = o.get("root") or ("committee_assertion" if ref == TP or ref == QW and (role == "claim" or o.get("echo")) else "untraced" if role == "claim" else "participatory_finding")
        a = ["add-extraction", "--ref-id", ref, "--parameter-id" if par else "--provision-term-id", sid, "--claim-type", ("range" if comp == "between" else "numerical") if num else "qualitative", "--claimed-value", val, "--claim-text", q0, "--setting", st, "--extraction-method", "full-read", "--figure-role", role, "--root-type", root, "--measurement-paradigm", "field_observation" if root == "participatory_finding" and ref == DD else "stated_unmeasured", "--device-class", "not_device_scoped"]
        if o.get("echo"): a += ["--echo-of", us("echo")]
        elif not (role == "finding" and root == "untraced" and ref == TP): a += ["--root-ref-id", ref]
        a += ["--jurisdiction", CN[ref], "--source-section", f"{cl}, PDF p. {page}"]
        if ref == TP: a += ["--locator-scheme", "section", "--loc-section", cl.split(",")[0], "--loc-paragraph", f"PDF p. {page}"]
        if q[0] == "=": a += ["--verbatim-exempt", f"{EX} File: {PDF}.p{page - 1:04d}.png"]
        aw = (us("as").split(",") + ["-"] * 5)[i].strip() if o.get("as") else "-"
        for f, v in (("--claimed-unit", unit), ("--comparator", comp), ("--value-as-written", "" if aw == "-" else aw)):
            if v: a += [f, v]
        gs = (o["gp"].split("|")[i].split("_") if o.get("gp") else grp.split()); idn, icf, nd, _, _ = G[gs[0]]; b, bt, br = warrant(gs[0], q0)
        a += (["--identity", idn] if idn else []) + [w for c in icf for w in ("--icf", c)] + [w for c in nd for w in ("--needs", c)] + ["--lens-basis", b, "--lens-basis-text", bt] + (["--lens-basis-reason", br] if br else [])
        if o.get("harm"): a += ["--harm-finding", "--relation", "insufficient", "--to-label", us("harm"), "--to-kind", o.get("hk", "unnamed"), "--stated", "unnamed" if o.get("hk", "unnamed") == "unnamed" else "named" if us("harm") in q0 else "inferred", "--quote", q0]
        else: a += ["--relation", "none"]
        if not r(key, *a): continue
        for g in gs[1:]:
            idn, icf, nd, _, _ = G[g]; b, bt, br = warrant(g, q0)
            for f, c in [("--identity", idn)] * bool(idn) + [("--icf", c) for c in icf] + [("--needs", c) for c in nd]:
                if not any(c in ([G[h][0]] + G[h][1] + G[h][2]) for h in gs[:gs.index(g)]):
                    r(f"{key}.{g}.{c}", "add-lens-link", "--extraction-id", eid(key), f, c, "--basis", b, "--basis-text", bt, *(["--basis-reason", br] if br else []))
def main():
    for name, ref, pre in (("rows_t", TP, "t"), ("rows_q", QW, "q"), ("rows_p", DD, "p"), ("rows_u", TP, "u"), ("rows_v", DD, "v"), ("rows_w", QW, "w")):
        for x in rows(name): write(ref, pre, x)
    r.end()
if __name__ == "__main__": main()
