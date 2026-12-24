"""Write rows_a.py, rows_h.py and rows_m.py through db.py: the figure or provision, its groups each with its own warrant, the English rendering, and what holds only under a condition. Resumable: row_ids.json."""
from lib import *
import rows_a, rows_h, rows_m
from quotes import where, n
terms = json.load(open(W + "/term_ids.json")); r = Run("row_ids")
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id")
A, H, M = "REF-00987", "REF-01176", "REF-01175"
MOBSV = r"rullstol\w*|personer med rörelsehinder|personer med nedsatt rörelseförmåga"
CTX = {H: ("En tillgänglig och användbar dörr ska vara så bred att en rullstol kan passera.", "The sheet sets out what a person in a wheelchair needs at a door, and says so in this sentence"), M: ("Har man en hörselnedsättning blir det extra viktigt då man vet att talförståelsen försämras i en bullrig miljö.", "The report is about rooms for children and young people with hearing loss, whom it names in this sentence")}
WH = r"(?:persons? |people |individuals |children |spectators )?(?:who use |using |in |seated in )?(?:a )?wheelchairs?(?: users?| spaces?)?|using a wheelchair"
# atomic group: identity, ICF, needs, words that name it, reason when the clause does not name it
G = {
 "W": ("MOB", ["d465"], ["A-REACH"], WH, "Typically concerns wheelchair users: the measure or provision lets a wheelchair pass, stand, turn or come close"),
 "E": ("MOB", ["d465"], ["A-EFFORT"], WH, "Concerns the effort of moving a wheelchair or of walking with difficulty over a slope or a soft floor"),
 "R": ("MOB", ["d445"], ["A-REACH"], r"$^", "Typically concerns people who reach and open from a wheelchair or with little strength"),
 "P": ("MOB", ["d450"], ["A-STABLE"], r"$^", "Typically concerns people who walk with difficulty or with an aid and need an even step and a hold"),
 "PS": ("MOB", ["d450"], ["A-EFFORT"], r"standing persons", "Concerns people who stand and cannot stoop"),
 "DP": ("DEAF", ["d450"], ["A-NOSOUND"], r"$^", "A text telephone is used by people who hear badly or not at all; the clause sets its height for use standing"),
 "B": ("BLIND", ["b210"], ["A-NOSIGHT"], r"people with low vision|cane|braille|raised character and braille", "Concerns people who are blind or see little: a contrast, a surface, a sound or a clear way by which they find a place or do not strike an obstacle"),
 "D": ("DEAF", ["b230"], ["A-NOSOUND"], r"telecoils in hearing aids|assistive listening systems?", "Concerns people who hear badly or not at all: a signal to be seen, or a sound made louder or carried to a hearing aid"),
 "X": ("LMB", ["d440"], ["A-PRECISION"], r"tight grasping, pinching, or twisting of the wrist|closed fist or a loose grip", "Concerns people with limited use of their hands"),
 "T": ("MOB", ["d530"], ["A-SELFCARE"], r"$^", "Typically concerns wheelchair users, who move over to the toilet or bath from their chair, alone or with help"),
 "TF2": ("BAR", ["d530"], ["A-SELFCARE", "A-SIZE"], r"$^", "Concerns people with larger bodies, and all who bear their weight on the bar: the clause sets the load it must carry"),
 "TP": ("MOB", ["d530", "d450"], ["A-SELFCARE"], r"$^", "Concerns disabled people who walk, for whom the document sets out this cubicle"),
 "SH": ("MOB", ["d510"], ["A-SELFCARE"], r"$^", "Typically concerns people who wash or change seated, most often wheelchair users"),
 "SHW": ("MOB", ["d510", "d465"], ["A-SELFCARE"], r"$^", "Typically concerns wheelchair users, who roll into the shower or turn beside it"),
 "TW": ("MOB", ["d510"], ["A-REACH"], r"$^", "Typically concerns people who wash and look into a mirror from a wheelchair"),
 "TR": ("MOB", ["d420"], ["A-REACH"], WH, "Concerns people who move over from a wheelchair to a seat"),
 "WK": ("MOB", ["d630"], ["A-REACH"], r"$^", "Typically concerns people who cook from a wheelchair"),
 "FA": (None, ["d455"], ["A-EFFORT"], r"people with heart disease or limited stamina", ""),
 "TC": ("SCI", [], ["A-SELFCARE"], r"$^", "Concerns wheelchair users whose legs do not feel heat or an edge, people with a spinal cord injury among them"),
 "RT": ("MOB", ["d460"], ["A-TIME"], r"$^", "Concerns people who move slowly through a door"),
 "L": ("LPA", [], ["A-SIZE"], r"$^", "Concerns people of short stature, for whom, as for the children it names, a mirror that begins low can be used"),
 # Swedish
 "WN": ("MOB", ["d465"], ["A-REACH"], MOBSV, None), "WR": ("MOB", ["d445", "d465"], ["A-REACH"], MOBSV, None), "WS": ("MOB", ["d465"], ["A-STABLE"], MOBSV, None),
 "BG": ("BLIND", ["b210", "d460"], ["A-NOSIGHT"], r"ledstråk", None),
 "S": ("DEAF", ["b230"], ["A-NOSOUND"], r"hörselskadat? \w+|hörselnedsättning|hörselskadade \w+|hörselskadade|nedsatt hörsel", None),
 "SX": ("DEAF", ["b230", "d440"], ["A-PRECISION"], r"$^", None), "SF": ("DEAF", ["b230"], ["A-NOSOUND"], r"Hörselskadade", None)}
MULTI = {"WP": "W P", "PB": "P B", "BD": "B D", "XB": "X B", "TWL": "TW L", "WK2": "WK"}
SECOND = json.load(open(W + "/second_reader.json")) if os.path.exists(W + "/second_reader.json") else {}  # what the second reader asked for, before the first migration
def warrant(ref, g, q):
    m = re.search(G[g][3], n(q), re.I)
    if m and m[0].strip(): return ["named_in_text", m[0].strip(), None]
    if ref != A: return ["context", *CTX[ref]]
    return ["context", " ".join(n(q).split()[:10]), G[g][4]]
def subject(t):
    if isinstance(t, int): return t, True
    if t[:2] == "N:": return terms[t[2:] + ".par"]["parameter_id"], True
    return (terms[t[2:] + ".term"]["term_id"] if t[:2] == "V:" else t), False
def write(ref, pre, row):
    tag, t, val, unit, comp, q, sec, setting, grp, *rest = row; en, ex = (rest if ref != A else (None, rest[0])); key = f"{pre}.{tag}"
    z = SECOND.get(key, {}); setting = z.get("s", setting); en = z.get("e", en); val = z.get("v", val)
    gs = MULTI.get(grp, grp).split(); root = ex.get("root", "committee_assertion"); sid, par = subject(t)
    a = ["add-extraction", "--ref-id", ref, "--parameter-id" if par else "--provision-term-id", sid, "--claim-type", "qualitative" if unit is None else "range" if comp == "between" else "numerical", "--claimed-value", val, "--claim-text", q, "--setting", setting, "--jurisdiction", "USA" if ref == A else "SWE", "--extraction-method", "full-read", "--figure-role", ex.get("role", "claim"), "--measurement-paradigm", ex.get("para", "stated_unmeasured"), "--device-class", "not_device_scoped", "--root-type", root]
    if ref == A:
        num = re.search(r"[\d.]+", sec)[0]; clause = sec if sec != num else None; pg = int(re.search(r"PDF p. (\d+)", where(ref, q, 41))[1])
        a += ["--source-section", f"2010 ADA Standards for Accessible Design, {sec}, printed p. {pg - 4} (PDF p. {pg})", "--locator-scheme", "section", "--loc-section", num.split(".")[0], "--loc-paragraph", num, *(["--loc-clause", clause] if clause else []), "--loc-note", f"PDF page {pg} of 279; Department of Justice edition of 15 September 2010"]
    else:
        a += ["--source-section", f"Title: {'Tillgängliga dörrar' if ref == H else 'Minska bullret!'}; {sec}, {'p. %d' % ex['dg'] if 'dg' in ex else where(ref, q)}"]
        if ref == H: a += ["--locator-scheme", "section", "--loc-section", sec, "--loc-paragraph", f"p. {ex['dg']}" if "dg" in ex else where(ref, q)]
        if "dg" in ex: a += ["--verbatim-exempt", f"The figure is read in the drawing, page render 3fd7bef476415ceb.p{ex['dg'] - 1:04d}.png; the text layer does not carry it"]
    if root != "untraced" and not ex.get("echo"): a += ["--root-ref-id", ref]
    if par: a += ["--extraction-status", "verified"]
    for f, v in (("--claimed-unit", unit), ("--comparator", comp), ("--echo-of", ex.get("echo") or ex.get("rootecho")), ("--value-as-written", ex.get("asw"))):
        if v: a += [f, v]
    idn, icf, nd, _, _ = G[gs[0]]; b, bt, br = warrant(ref, gs[0], q)
    a += (["--identity", idn] if idn else []) + [y for z in icf for y in ("--icf", z)] + [y for z in nd for y in ("--needs", z)] + ["--lens-basis", b, "--lens-basis-text", bt] + (["--lens-basis-reason", br] if br else [])
    if ex.get("harm"): a += ["--harm-finding", "--relation", "insufficient", "--to-label", ex["harm"], "--to-kind", ex["kind"], "--stated", "unnamed", "--quote", q]
    else: a += ["--relation", "none"]
    if not r(key, *a): return
    for g in gs[1:]:
        idn, icf, nd, _, _ = G[g]; b, bt, br = warrant(ref, g, q)
        for f, z in [("--identity", idn)] + [("--icf", z) for z in icf] + [("--needs", z) for z in nd]:
            if z and not r(f"{key}.{g}.{z}", "add-lens-link", "--extraction-id", eid(key), f, z, "--basis", b, "--basis-text", bt, *(["--basis-reason", br] if br else [])) and "already" in r.fails[-1][1]: r.fails.pop()
    if en: r(key + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", eid(key), "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
def cond(f, t, q):
    if eid(f) and eid(t): r(f"c {f} {t}", "relate-extraction", "--from", eid(f), "--to-extraction", eid(t), "--relation", "condition_on", "--stated", "named", "--quote", q)
def main():
    for x in rows_a.X: write(A, "a", x)
    for x in rows_h.X: write(H, "h", x)
    for x in rows_m.X: write(M, "m", x)
    cond("a.r8", "a.r8h", "Steeper than 1:10 but not steeper than 1:8 3 inches (75 mm)"); cond("a.r10", "a.r10h", "Steeper than 1:12 but not steeper than 1:10 6 inches (150 mm)")
    cond("a.vaisle", "a.bay", "Van parking spaces shall be permitted to be 96 inches (2440 mm) wide minimum where the access aisle is 96 inches (2440 mm) wide minimum.")
    r.end()
if __name__ == "__main__": main()
