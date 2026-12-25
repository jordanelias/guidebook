"""Writes the rows through db.py as PRELIMINARY: a figure is marked verified only when the second reader has checked that row (verify.py). Resumable: row_ids.json."""
from lib import *
from quotes import *
from rows import AMR, DAR, DCR
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id")
r = Run("row_ids"); terms = json.load(open(W + "/term_ids.json"))
SM, SC = "wheeled mobility device", "cochlear implants"
G = { # identity, ICF, needs, reason when the group is read from the context
 "W": ("MOB", ["d465"], ["A-REACH"], "Concerns people who move in a wheelchair or on a scooter and need room to stand, pass and turn"),
 "R": ("MOB", ["d445"], ["A-REACH"], "Concerns people who reach, press or open from a wheelchair or scooter"),
 "K": ("MOB", ["d465"], ["A-REACH"], "Concerns wheelchair users, whose knees and feet go under a surface"),
 "T": ("MOB", ["d530"], ["A-SELFCARE"], "Concerns wheelchair users who move over to a toilet"),
 "TR": ("MOB", ["d420"], ["A-REACH"], "Concerns people who move over from a wheelchair or scooter to a seat"),
 "TW": ("MOB", ["d410"], ["A-STABLE"], "Said of people who walk in general, the vast majority of the population, as against wheelchair and scooter users"),
 "VW": ("MOB", ["d465"], ["A-REACH"], None),
 "H": ("MOB", ["d440"], ["A-PRECISION"], "Concerns people with little strength or fine use of the hands"),
 "DX": ("DEAF", ["b230"], ["A-NOSOUND"], "The limit of DIN 18041, quoted in a study of cochlear implant users; it was not tested on them"),
 "DY": ("DEAF", ["b230"], ["A-NOSOUND"], "A remark of the authors in a study of cochlear implant users; only a distance of 5 m and echoes up to 500 ms were tested"),
 **{k: ("LMB", ["d440"], ["A-PRECISION"], None) for k in ("LG0", "LG1", "LG2", "LG3")},
 "HL": ("LPA", ["d445"], ["A-SIZE"], None),
 "D": ("DEAF", ["b230"], ["A-NOSOUND"], "Concerns people who hear badly or not at all: something to be seen, or a sound that is to reach them clearly"),
}
SECOND = json.load(open(W + "/second_reader.json")) if os.path.exists(W + "/second_reader.json") else {}
def warrant(ref, g, q):
    if g in ("TW", "DX", "DY"): return "context", " ".join(q.split()[:8]), G[g][3]
    if g == "HL": return "named_in_text", "people of small stature", None
    if g[:2] == "LG": return "named_in_text", {"0": "lack of finger dexterity, motor control or pinching capabilities", "1": "lack of finger dexterity, motor control or pinching capabilities", "2": "Individuals with limited finger dexterity and strength", "3": "people with limitations of grip"}[g[2]], None
    if ref == AM:
        return "study_participants", SM, None
    if ref == DA: return "study_participants", SC, None
    m = re.search(r"Menschen mit Hörbehinderung|hörbehinderte Personen|hörgerecht für Menschen mit Hörbehinderung", q)
    return ("named_in_text", m[0], None) if m else ("heading", "hörgerecht", None) if False else ("context", " ".join(q.split()[:8]), G[g][3])
def write(ref, pre, x):
    tag, sec, q, setting, grp, sub, val, o = x[:8]; en = x[8] if len(x) > 8 else None
    q0, page = find(ref, q, o.get("pg")); vals = val if isinstance(val, list) else [val]
    for i, v in enumerate(vals, 1):
        key = f"{pre}.{tag}" + (f".{i}" if len(vals) > 1 else ""); z = SECOND.get(key, {}); gs = (z.get("g") or grp).split()
        num = isinstance(v, tuple); st = z.get("s") or setting + (f"; {v[3]}" if num and len(v) > 3 and v[3] else "")
        a = ["add-extraction", "--ref-id", ref, "--parameter-id" if sub[0] == "P" else "--provision-term-id", sub[1:] if sub[0] == "P" else terms[sub[2:] + ".term"]["term_id"] if sub[:2] == "V:" else "TERM-" + sub[1:],
             "--claim-type", "qualitative" if not num else "range" if v[2] == "between" else "numerical", "--claimed-value", v[0] if num else v, "--claim-text", q0, "--setting", st, "--extraction-method", "full-read", "--figure-role", o.get("role", "claim"),
             "--measurement-paradigm", o.get("par", "stated_unmeasured"), "--device-class", o.get("dev", "mixed" if ref == AM else "not_device_scoped"), "--jurisdiction", "USA" if ref == AM else "DEU",
             "--source-section", f"{sec}, PDF p. {page}" + (f" (report p. {page - 4})" if ref == AM and page < 140 else f" (p. {page + 326})" if ref == DA else "")]
        if o.get("echo") and o.get("role") == "finding": a += ["--echo-of", o["echo"], "--root-type", o.get("rt", "untraced")]
        elif o.get("echo"): a += ["--echo-of", o["echo"], "--root-ref-id", ref, "--root-type", "measurement_primary"]
        else: a += ["--root-ref-id", ref, "--root-type", "committee_assertion" if ref == DC else "measurement_primary"]
        if num: a += ["--claimed-unit", v[1]] + (["--comparator", v[2]] if v[2] else [])
        if num and len(v) > 4: a += ["--value-as-written", v[4]]
        if o.get("notes"): a += ["--notes", o["notes"]]
        if key == "a.cu.4": a += ["--notes", "The caption of figure 4-1 writes 1414 mm for powered chairs."]
        idn, icf, nd, _ = G[gs[0]]; b, bt, br = warrant(ref, gs[0], q0)
        a += ["--identity", idn] + [w for c in icf for w in ("--icf", c)] + [w for c in nd for w in ("--needs", c)] + ["--lens-basis", b, "--lens-basis-text", bt] + (["--lens-basis-reason", br] if br else [])
        if o.get("harm"): a += ["--harm-finding", "--relation", "insufficient", "--to-label", o["harm"][0], "--to-kind", o["harm"][1], "--stated", o["harm"][2], "--quote", q0]
        else: a += ["--relation", "none"]
        if not r(key, *a): continue
        for g in gs[1:]:
            idn, icf, nd, _ = G[g]; b, bt, br = warrant(ref, g, q0)
            for fl, c in [("--identity", idn)] + [("--icf", c) for c in icf] + [("--needs", c) for c in nd]:
                if not any(c in ([G[h][0]] + G[h][1] + G[h][2]) for h in gs[:gs.index(g)]):
                    r(f"{key}.{g}.{c}", "add-lens-link", "--extraction-id", eid(key), fl, c, "--basis", b, "--basis-text", bt, *(["--basis-reason", br] if br else []))
        if en: r(key + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", eid(key), "--target-language", "EN", "--stage", "judgment", "--text", SECOND.get(f"{pre}.{tag}", {}).get("e", en), "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
def main():
    for x in AMR: write(AM, "a", x)
    for x in DAR: write(DA, "w", x)
    for x in DCR: write(DC, "c", x)
    r.end()
if __name__ == "__main__": main()
