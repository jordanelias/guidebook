"""Write rows_a.py, rows_s.py and rows_f.py through db.py: the figure or provision, its groups each with its own warrant, the English rendering, and what holds only under a condition. Resumable: row_ids.json."""
from lib import *
import rows_a, rows_s, rows_f
from quotes import where, n
terms = json.load(open(W + "/term_ids.json")); r = Run("row_ids")
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id")
A, C, F = "REF-00992", "REF-01172", "REF-01173"
MOBSV, BLSV = r"rullstol\w*|rollator|rörelsenedsättning\w*", r"synnedsättning\w*|blinda"
CTX = {C: ("Många personer med en synnedsättning upplever stor otrygghet när de vistas i trafikmiljö.", "The association of the visually impaired sets out here what people who do not see, or see little, need at a crossing"), F: ("Med de nya föreslagna föreskrifterna i BBR 3:2 kommer bostäderna inte att bli användbara för personer som använder rullstol eller rollator.", "The federation goes through the measures of a home for people who use a wheelchair or rollator, whom it names in this sentence")}
# atomic group: identity, ICF, needs, words that name it, reason when the clause does not name it
G = {
 "W": ("MOB", ["d465"], ["A-REACH"], r"wheelchairs?(?: users?)?", "Typically concerns wheelchair users: the measure or provision lets a wheelchair pass, stand, turn or come close"),
 "E": ("MOB", ["d465"], ["A-EFFORT"], r"wheelchair users?", "Concerns the effort of moving a wheelchair or of walking with difficulty"),
 "R": ("MOB", ["d445"], ["A-REACH"], r"wheelchair users?|limited strength", "Typically concerns people who reach and open from a wheelchair or with little strength; the document gives this as the reason for the heights of controls and the forces of doors"),
 "P": ("MOB", ["d450"], ["A-STABLE"], r"ambulant disabled people|mobility-impaired people|weakness on one side|callipers|crutches", "Typically concerns people who walk with difficulty or with an aid, whom the document names under stepped access and handrails"),
 "B": ("BLIND", ["b210"], ["A-NOSIGHT"], r"(?:people with )?(?:impaired sight|visual impairment|impaired vision)|visually impaired people|visual impairments", "Concerns people with impaired sight: a contrast, a surface or a signal by which they find a way or notice a hazard"),
 "D": ("DEAF", ["b230"], ["A-NOSOUND"], r"deaf and hard of hearing people|hearing impairment|with hearing|lip read(?:ing)?", "Concerns people who hear badly or not at all: a signal to be seen, a sound carried to a hearing aid, or a face kept in view"),
 "X": ("LMB", ["d440"], ["A-PRECISION"], r"limited dexterity", "Concerns people with limited use of their hands, for whom the document asks for controls worked without a precise grip"),
 "L": ("LPA", [], ["A-SIZE"], r"people of short stature", "Concerns people of short stature, whom the document names for low controls and for the second handrail (1.16, 1.36)"),
 "T": ("MOB", ["d530"], ["A-SELFCARE"], r"wheelchair-? ?accessible|wheelchair users?", "Typically concerns wheelchair users, who move over to the toilet or bath from their chair, alone or with help"),
 "TP": ("MOB", ["d530", "d450"], ["A-SELFCARE"], r"crutches|ambulant disabled people", "Concerns disabled people who walk, for whom the document sets out this cubicle"),
 "SH": ("MOB", ["d510"], ["A-SELFCARE"], r"wheelchair-? ?accessible|wheelchair users?", "Typically concerns wheelchair users, who change and wash seated"),
 "FA": (None, ["d455"], ["A-EFFORT"], r"easily fatigued", ""),
 "ID": ("ID", [], ["A-LOWLOAD"], r"people with learning difficulties", ""),
 "TC": ("SCI", [], ["A-SELFCARE"], r"$^", "Concerns people whose skin does not feel that a surface is hot, whom the document names in 5.3; that includes people with a spinal cord injury"),
 "T2": ("COM", ["d530"], ["A-SELFCARE"], r"$^", "Concerns people with complex and multiple impairments who may need two assistants, for whom the document says these toilets are designed (5.6)"),
 "AMP": ("LMB", [], ["A-SELFCARE"], r"amputees", ""),
 "RT": ("MOB", ["d460"], ["A-TIME"], r"people who cannot react quickly", "Concerns people who move slowly through a door, for whom the document asks that the time be considered (2.18, 3.30)"),
 "TF": ("MOB", ["d530"], ["A-EFFORT"], r"wheelchair users?", "Concerns wheelchair users, for whom the document sets the longest way to a toilet"),
 # Swedish
 "BC": ("BLIND", ["d460"], ["A-NOSIGHT"], BLSV, None), "BN": ("BLIND", ["b210", "d460"], ["A-NOSIGHT"], BLSV, None), "BT": ("BLIND", ["d460"], ["A-NOSIGHT", "A-TIME"], BLSV, None),
 "WC": ("MOB", ["d465"], ["A-REACH"], MOBSV, None), "WN": ("MOB", ["d465"], ["A-REACH"], MOBSV, None), "WR": ("MOB", ["d445", "d465"], ["A-REACH"], MOBSV, None),
 "WH": ("MOB", ["d420", "d465"], ["A-REACH", "A-SELFCARE"], r"behov av hjälpare", None), "WK": ("MOB", ["d630", "d465"], ["A-REACH"], MOBSV, None), "WE": ("MOB", ["d630", "d465"], ["A-EFFORT"], MOBSV + r"|wheelchair users?", None),
 "WT": ("MOB", ["d530", "d465"], ["A-SELFCARE", "A-REACH"], MOBSV, None), "HA": ("LMB", ["d445", "d630"], ["A-EFFORT"], r"kraft i \w+ (?:eller|och) \w+", None), "CO": (None, ["d230"], ["A-LOWLOAD"], r"$^", None)}
MULTI = {"WP": "W P", "WB": "W B", "PB": "P B", "LP": "P L", "BD": "B D", "RB": "R B", "RS": "R L"}
SECOND = json.load(open(W + "/second_reader.json"))  # what the second reader of the translations asked for, before the first migration
SPECIAL = {"s.noramp": ("försedda med en nedfasad kant på 90 cm för rullstolar", "The association asks for the lowered part for wheelchairs"), "f.cognitive": ("Om man har kognitiva funktionsnedsättningar kan behoven se ut som för personer med synnedsättningar.", "The sentence before names people with cognitive impairments"), "f.places": ("För personer med synnedsättningar /blinda personer fungerar inte bostäder som ska delas med andra", "The sentence before names people with visual impairments and blind people")}
TC2 = {"TC": "people whose lack of tactile sensitivity can cause them to be injured by touching hot surfaces", "T2": "facilities designed for individuals with complex and multiple impairments who may require the assistance of up to two assistants", "RT": "people who cannot react quickly"}
def warrant(ref, key, g, q):
    m = re.search(G[g][3], n(q), re.I)
    if m: return ["named_in_text", m[0], None]
    if key in SPECIAL: return ["context", *SPECIAL[key]]
    if ref != A: return ["context", *(CTX[C] if (ref == C and G[g][0] == "BLIND") else CTX[F])]
    if g in TC2: return ["context", TC2[g], G[g][4]]
    w = n(q).split(); return ["context", " ".join(w[:10]), G[g][4]]
def write(ref, pre, row, en=None):
    tag, t, val, unit, comp, q, sec, *rest = row
    clause, setting, grp, ex = (rest if ref == A else (None, rest[0], rest[1], rest[3])); key = f"{pre}.{tag}"; z = SECOND.get(key, {}); setting = z.get("s", setting); en = z.get("e", en); val = z.get("v", val); val = ex.get("val", val)
    gs = MULTI.get(grp, grp).split(); root = ex.get("root", "participatory_finding" if ref == C and "318 street" in setting else "committee_assertion")
    a = ["add-extraction", "--ref-id", ref, *(["--parameter-id", t] if isinstance(t, int) else ["--provision-term-id", t if t.startswith("TERM") else terms[t[2:] + ".term"]["term_id"]]), "--claim-type", "qualitative" if unit is None else "range" if comp == "between" else "numerical", "--claimed-value", val, "--claim-text", q, "--setting", setting, "--jurisdiction", "GBR" if ref == A else "SWE", "--extraction-method", "full-read", "--figure-role", ex.get("role", "claim"), "--measurement-paradigm", "field_observation" if ref == C and "318 street" in setting else "stated_unmeasured", "--device-class", "not_device_scoped", "--root-type", root]
    if ref == A:
        pg = ex.get("dg") or int(re.search(r"PDF p. (\d+)", where(ref, q))[1])
        a += ["--source-section", f"Approved Document M Volume 2, para {sec}{'(' + clause + ')' if clause and len(clause) < 7 and clause != 'Note' and '(' not in clause else ' ' + clause if clause else ''}, printed p. {pg - 2} (PDF p. {pg})", "--locator-scheme", "section", "--loc-section", sec.split(".")[0], "--loc-paragraph", sec, *(["--loc-clause", clause] if clause else []), "--loc-note", f"PDF page {pg} of 74; 2015 edition incorporating 2020 and 2024 amendments"]
        if "dg" in ex: a += ["--verbatim-exempt", f"Read on the page render of {clause}; the drawing's figures are in no text layer"]
    else: a += ["--source-section", ("Title: " + ("Inventering av övergångsställen" if ref == C else "REMISSVAR gällande ”Modernare byggregler”") + f"; {sec}, {where(ref, q)}")]
    if root != "untraced": a += ["--root-ref-id", ref]
    if isinstance(t, int): a += ["--extraction-status", "verified"]
    for f, v in (("--claimed-unit", unit), ("--comparator", comp), ("--echo-of", ex.get("echo"))):
        if v: a += [f, v]
    idn, icf, nd, _, _ = G[gs[0]]; b, bt, br = warrant(ref, key, gs[0], q)
    a += (["--identity", idn] if idn else []) + [y for z in icf for y in ("--icf", z)] + [y for z in nd for y in ("--needs", z)] + ["--lens-basis", b, "--lens-basis-text", bt] + (["--lens-basis-reason", br] if br else [])
    if ex.get("harm"): a += ["--harm-finding", "--relation", "insufficient", "--to-label", ex["harm"], "--to-kind", ex["kind"], "--stated", "unnamed", "--quote", q]
    else: a += ["--relation", "none"]
    if not r(key, *a): return
    for g in gs[1:]:
        idn, icf, nd, _, _ = G[g]; b, bt, br = warrant(ref, key, g, q)
        for f, z in [("--identity", idn)] + [("--icf", z) for z in icf] + [("--needs", z) for z in nd]:
            if z and not r(f"{key}.{g}.{z}", "add-lens-link", "--extraction-id", eid(key), f, z, "--basis", b, "--basis-text", bt, *(["--basis-reason", br] if br else [])) and "already" in r.fails[-1][1]: r.fails.pop()
    if en: r(key + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", eid(key), "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
def cond(f, t, q):
    if eid(f) and eid(t): r(f"c {f} {t}", "relate-extraction", "--from", eid(f), "--to-extraction", eid(t), "--relation", "condition_on", "--stated", "named", "--quote", q)
def main():
    for x in rows_a.X: write(A, "a", x)
    for x in rows_s.X: write(C, "s", x, x[9])
    for x in rows_f.X: write(F, "f", x, x[9])
    cond("a.g20", "a.g500", "less steep than 1:20 with level landings (see 1.26(k)) introduced for each 500mm rise of the access"); cond("a.crise", "a.crest", "it rises no more than 500mm without a level rest area at least 1500mm long"); cond("a.deskd", "a.kneed", "1200mm deep and 1800mm wide if there is a knee recess at least 500mm deep"); cond("f.beside90", "f.front120", rows_f.FR)
    r.end()
if __name__ == "__main__": main()
