"""Writes the rows through db.py as PRELIMINARY: a figure is marked verified only when the second reader has checked that row (apply_review.py). Resumable: row_ids.json."""
from lib import *
import rows_o, rows_b
from quotes import KR, BA, HE, find
terms = json.load(open(W + "/term_ids.json")); r = Run("row_ids")
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id")
WH = r"휠체어\s?사용자|휠체어"
CV = r"시각장애인|시각 및 청각 장애인|점자|저시력인"
Hh = "of the thirty people tested, all with limited movement; the counts are in figures 1 to 3 and the notes"
G = { # identity, ICF, needs, words that name the group, reason when the clause does not name it
 "W": ("MOB", ["d465"], ["A-REACH"], WH, "Typically concerns wheelchair users: the measure or provision lets a wheelchair pass, stand, turn or come close"),
 "WE": ("MOB", ["d465"], ["A-EFFORT"], WH, "Concerns the effort of moving a wheelchair or of walking with difficulty over a slope"),
 "R": ("MOB", ["d445"], ["A-REACH"], WH, "Typically concerns people who reach, press or open from a wheelchair or with little strength"),
 "P": ("MOB", ["d450"], ["A-STABLE"], r"목발", "Typically concerns people who walk with difficulty or with an aid and need an even step, a firm floor and a hold"),
 "PC": ("MOB", ["d450"], ["A-STABLE"], r"목발사용자|지팡이 및 목발사용자", ""),
 "RS": ("MOB", ["d450"], ["A-EFFORT"], r"$^", "Concerns people who can walk or climb only a short way before they must rest"),
 "RT": ("MOB", ["d460"], ["A-TIME"], r"$^", "Concerns people who move slowly through a door"),
 "B": ("BLIND", ["b210"], ["A-NOSIGHT"], CV, "Concerns people who are blind or see little: a contrast, a surface, a sound or a clear way by which they find a place or do not strike an obstacle"),
 "D": ("DEAF", ["b230"], ["A-NOSOUND"], r"청각장애인|시각 및 청각 장애인|난청자|\bdeaf\b", "Concerns people who hear badly or not at all: something to be seen, or a sound that is to reach them clearly"),
 "H": ("LMB", ["d440"], ["A-PRECISION"], r"$^", "Concerns people with limited use of their hands, who work a control with little force and no fine grip"),
 "K": ("MOB", ["d465"], ["A-REACH"], WH, "Typically concerns wheelchair users, whose knees and feet go under a surface and who use it seated"),
 "T": ("MOB", ["d530"], ["A-SELFCARE"], WH, "Typically concerns wheelchair users and others who move over to the toilet or hold on beside it"),
 "TW": ("MOB", ["d510"], ["A-REACH"], WH, "Typically concerns people who wash and look into a mirror from a wheelchair"),
 "SH": ("MOB", ["d510"], ["A-SELFCARE"], WH, "Typically concerns people who wash or change seated, most often wheelchair users"),
 "TR": ("MOB", ["d420"], ["A-REACH"], WH, "Concerns people who move over from a wheelchair to a bath, bed or seat"),
 "PK": ("MOB", ["d470"], ["A-REACH"], r"$^", "Typically concerns people who get out of a car into a wheelchair"),
 "HL": ("LPA", [], ["A-SIZE"], r"$^", "A second, lower rail serves people of short stature, and children; the annex gives no reason for it"),
 "HW": ("MOB", ["d465"], ["A-REACH"], r"$^", "Tested with the ten wheelchair users " + Hh),
 "HWr": ("MOB", ["d445"], ["A-REACH"], r"$^", "Tested with the ten wheelchair users " + Hh),
 "HWk": ("MOB", ["d465"], ["A-REACH"], r"$^", "Tested with the ten wheelchair users " + Hh),
 "HR": ("MOB", ["d465"], ["A-REACH"], r"$^", "Tested with the ten rollator users " + Hh),
 "HRr": ("MOB", ["d445"], ["A-REACH"], r"$^", "Tested with the ten rollator users " + Hh),
 "HA": ("MOB", ["d445"], ["A-REACH"], r"$^", "Said of participants of all three groups, " + Hh),
 "HN": ("MOB", ["d450"], ["A-STABLE"], r"$^", "Tested with the ten people who had limited movement and used no aid, " + Hh),
 "HNp": ("MOB", ["d450"], ["A-STABLE"], r"$^", "Said of people who walked through the door holding on to its frame, " + Hh),
 "HNr": ("MOB", ["d445"], ["A-REACH"], r"$^", "Tested with the ten people who had limited movement and used no aid, " + Hh),
}
SECOND = json.load(open(W + "/second_reader.json")) if os.path.exists(W + "/second_reader.json") else {}
def warrant(g, q):
    m = re.search(G[g][3], q)
    if m and m[0].strip(): return ["named_in_text", m[0].strip(), None]
    return ["context", " ".join(q.split()[:10]), G[g][4]]
def subject(t):
    if isinstance(t, int): return t, True
    if t[:2] == "N:": return terms[t[2:] + ".par"]["parameter_id"], True
    return (terms[t[2:] + ".term"]["term_id"] if t[:2] == "V:" else t), False
def write(ref, pre, tag, item, q, setting, grp, en, tgs, o):
    q0, page = find(ref, q, o.get("pg")); hq = find(ref, o["hq"])[0] if o.get("hq") else q0
    for i, x in enumerate(tgs, 1):
        key = f"{pre}.{tag}" + (f".{i}" if len(tgs) > 1 else ""); z = SECOND.get(key, {})
        t, val = x[0], x[1]; unit, comp = (x[2], x[3]) if len(x) > 2 else (None, None)
        st = z.get("s") or setting + (f"; {x[4]}" if len(x) > 4 else "") + ("; recommended, not required" if o.get("rec") else "")
        sid, par = subject(t); gs = grp.split()
        a = ["add-extraction", "--ref-id", ref, "--parameter-id" if par else "--provision-term-id", sid, "--claim-type", "qualitative" if unit is None else "range" if comp == "between" else "numerical", "--claimed-value", val, "--claim-text", q0, "--setting", st, "--extraction-method", "full-read", "--figure-role", o.get("role", "claim"), "--root-ref-id", ref]
        if ref == KR: a += ["--jurisdiction", "KOR", "--source-section", f"별표 1, {item}, PDF p. {page}", "--locator-scheme", "clause", "--loc-section", f"별표 1 제{item.split('.')[0]}호", "--loc-clause", item, "--loc-note", f"law.go.kr Annex 1 download, PDF page {page} of 22", "--measurement-paradigm", "stated_unmeasured", "--device-class", "not_device_scoped", "--root-type", "committee_assertion"]
        elif ref == BA: a += ["--jurisdiction", "GBR", "--source-section", f"{item}, p. {page}", "--measurement-paradigm", "stated_unmeasured", "--device-class", "not_device_scoped", "--root-type", "committee_assertion"]
        else: a += ["--jurisdiction", "DNK", "--source-section", f"{item}; manuscript PDF p. {page}", "--measurement-paradigm", "field_observation", "--device-class", "mixed" if gs[0] in ("HW", "HWr", "HWk") else "walker_rollator" if gs[0] in ("HR", "HRr") else "not_device_scoped", "--root-type", "measurement_primary"]
        for f, v in (("--claimed-unit", unit), ("--comparator", comp), ("--notes", o.get("notes"))):
            if v: a += [f, v]
        idn, icf, nd, _, _ = G[gs[0]]; b, bt, br = warrant(gs[0], q0); cr = ["--lens-connection-ref", ref] if ref == HE and b == "context" else []
        a += ["--identity", idn] + [y for c in icf for y in ("--icf", c)] + [y for c in nd for y in ("--needs", c)] + ["--lens-basis", b, "--lens-basis-text", bt] + (["--lens-basis-reason", br] if br else []) + cr
        if o.get("harm"): a += ["--harm-finding", "--relation", "insufficient", "--to-label", o["harm"], "--to-kind", o["kind"], "--stated", "unnamed" if o["kind"] == "unnamed" else "inferred", "--quote", hq]
        else: a += ["--relation", "none"]
        if not r(key, *a): continue
        for g in gs[1:]:
            idn, icf, nd, _, _ = G[g]; b, bt, br = warrant(g, q0)
            for f, c in [("--identity", idn)] + [("--icf", c) for c in icf] + [("--needs", c) for c in nd]:
                if (idn, c) and not any(c in ([G[h][0]] + G[h][1] + G[h][2]) for h in gs[:gs.index(g)]):
                    r(f"{key}.{g}.{c}", "add-lens-link", "--extraction-id", eid(key), f, c, "--basis", b, "--basis-text", bt, *(["--basis-reason", br] if br else []), *(["--connection-ref", ref] if ref == HE and b == "context" else []))
        if en: r(key + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", eid(key), "--target-language", "EN", "--stage", "judgment", "--text", SECOND.get(f"{pre}.{tag}", {}).get("e", en), "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
COND = [("o.apsl12", "o.apsl"), ("o.stwout", "o.stw"), ("o.lictl2", "o.lictl"), ("o.raw9", 225), ("o.raext2", "o.raext"), ("o.maph2", "o.maph"), ("o.drsill", "o.drnosill"), ("o.rastr", "o.raland"), ("o.tdin", "o.tdout"), ("o.tbcol2", "o.tbcol")]
def main():
    for tag, item, q, st, g, tg, o in rows_b.B: write(BA, "b", tag, item, q, st, g, None, tg, o)
    for tag, item, q, st, g, tg, o in rows_b.H: write(HE, "h", tag, item, q, st, g, None, tg, o)
    for tag, item, q, st, g, en, tg, o in rows_o.X: write(KR, "o", tag, item, q, st, g, en, tg, o)
    Q = {f"o.{x[0]}": find(KR, x[2], x[7].get("pg"))[0] for x in rows_o.X}
    for f, t in COND:
        t2 = t if isinstance(t, int) else eid(t)
        if eid(f) and t2: r(f"c {f}", "relate-extraction", "--from", eid(f), "--to-extraction", t2, "--relation", "condition_on", "--stated", "named", "--quote", Q[f])
    r.end()
if __name__ == "__main__": main()
