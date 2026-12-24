"""Quality control of run 6: the corrections, through db.py on the scratch database, and the cells that no verb reaches. Resumable: qc_ids.json."""
import sqlite3
from lib import *
from hand import hand
assert os.environ["GUIDEBOOK_DB_PATH"].endswith("scratchpad/g2.db")
r = Run("qc_ids"); M_ = "claude-opus-5-6"
def one(sql, *a):
    c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); c.row_factory = sqlite3.Row; return c.execute(sql, a).fetchall()
def tr(tag, x, en, *more): return r(tag, "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", x, "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", M_, *more)
def put(tag, ref, t, val, quote, sec, setting, links, en, typ="qualitative", unit=None, comp=None, role="finding", root="participatory_finding", rootref=None, echo=None, harm=None, jur=None, dev="not_device_scoped", para="stated_unmeasured", status="verified", loc=()):
    """links: [(basis, text, reason, [(flag, code)...])...]; harm: a row number, or (label, kind)."""
    isp = isinstance(t, int); b, bt, why, codes = links[0]
    a = ["add-extraction", "--ref-id", ref, *(["--parameter-id", t] if isp else ["--provision-term-id", t]), "--claim-type", typ, "--claimed-value", val, "--claim-text", quote, "--setting", setting, "--jurisdiction", jur, "--extraction-method", "full-read", "--figure-role", role, "--measurement-paradigm", para, "--device-class", dev, "--root-type", root, "--source-section", sec, *[y for c in codes for y in c], *loc, "--lens-basis", b, "--lens-basis-text", bt]
    if root != "untraced": a += ["--root-ref-id", rootref or ref]
    if isp: a += ["--extraction-status", status]
    for f, v in (("--claimed-unit", unit), ("--comparator", comp), ("--lens-basis-reason", why), ("--echo-of", echo)):
        if v: a += [f, v]
    if isinstance(harm, int): a += ["--harm-finding", "--relation", "insufficient", "--to-extraction", harm, "--stated", "named", "--quote", quote]
    elif harm: a += ["--harm-finding", "--relation", "insufficient", "--to-label", harm[0], "--to-kind", harm[1], "--stated", "unnamed", "--quote", quote]
    else: a += ["--relation", "none"]
    o = r(tag, *a)
    if not o: return None
    x = o["extraction_id"]
    for b, bt, why, codes in links[1:]:
        for f, c in codes: r(f"{tag}+{c}", "add-lens-link", "--extraction-id", x, f, c, "--basis", b, "--basis-text", bt, *(["--basis-reason", why] if why else []))
    if en: tr(tag + ".tr", x, en)
    return x
def links_of(x):
    by = {}
    for l in one("select * from extraction_lens_links where extraction_id = ? and retired_at is null order by link_id", x):
        by.setdefault((l["basis"], l["basis_text"], l["basis_reason"]), []).extend((f, l[c]) for f, c in (("--identity", "identity_code"), ("--icf", "icf_code"), ("--needs", "needs_code")) if l[c])
    return [(*b, c) for b, c in by.items()]
def again(tag, x, why, t=None, en=None, **kw):
    """Retire a figure and write it again; what is not given comes from the retired row."""
    e = one("select * from source_value_extractions where extraction_id = ?", x)[0]; L = links_of(x)
    if L: r.d.setdefault("links " + tag, L)
    t0 = one("select translated_text from translations where source_table = 'source_value_extractions' and source_row_key = ? and superseded_by_translation_id is null and translated_text is not null", str(x))
    if not r("ret " + tag, "retire-extraction", "--extraction-id", x, "--reason", why): return
    if e["harm_finding"] and "harm" not in kw:
        g = one("select * from extraction_relations where from_extraction_id = ? and relation = 'insufficient'", x)[0]; kw["harm"] = g["to_extraction_id"] or (g["to_label"], g["to_kind"])
    k = dict(typ=e["claim_type"], unit=e["claimed_unit"], comp=e["comparator"], role=e["figure_role"], root=e["root_type"], rootref=e["root_ref_id"], echo=e["echo_of"], jur=e["jurisdiction"], dev=e["device_class"], para=e["measurement_paradigm"]); setting = kw.pop("setting", e["setting"]); k.update(kw)
    return put(tag, e["ref_id"], t or e["parameter_id"] or e["provision_term_id"], e["claimed_value"], e["claim_text"], e["source_section"], setting, r.d["links " + tag], en or (t0[0][0] if t0 else None), **k)
SV = lambda key, x, col, val, why: hand(key, "source_value_extractions", "extraction_id", x, col, val, why)
A, B, C = "REF-01105", "REF-01156", "REF-01155"; I, D, N = "--identity", "--icf", "--needs"
F = lambda n: f"Critic, pass 29, finding {n}: "; P14 = "Critic, pass 29, point 14 of the report: "
PUB = "toilet and bathroom in a building for the public or a workplace"
LAW = "Norwegian building regulation (TEK10) § 12-9 and its guidance, as the booklet quotes them"
REG = f"{PUB}; the building rules as the booklet quotes them in 2012"

# 604: measures that also stand in the national standard and the SINTEF sheet, and 613: the three 'exceeds' edges
SAY = "The booklet says that its requirements agree in the main with the national standard; which came first is not told"
E1 = f"SINTEF Byggforsk 879.201 (850 mm to the front edge of the bowl), as the equality tribunal's ruling 41/2012 quotes it. {SAY}"
E2 = f"NS 11001-1:2009 (480 to 500 mm), as the equality tribunal's ruling 41/2012 quotes it. {SAY}"
E3 = f"SINTEF Byggforsk 879.201 (800 mm, give or take 20), as the equality tribunal's ruling 41/2012 quotes it. {SAY}"
WX = F(613) + "the edge 'exceeds' says that the figure of the rule is more than is needed, the opposite of what the booklet asks. Written again without the edge; the setting names the figure of the rule, which has a row of its own."
again("turn16", 1722, WX, setting=f"{PUB}: in front of the toilet and the washbasin; room for a manual and a powered wheelchair. The building rule quoted on page 2 has 1.5 m (extraction 1797)")
p85 = again("proj85", 1724, WX + " " + F(604) + "the same measure stands in a sheet of SINTEF Byggforsk, so it does not count as a voice of its own.", root="untraced", rootref=None, echo=E1, setting=f"{PUB}. The building rule quoted on page 2 has at least 0.7 m (extraction 1800)")
again("shower18", 1735, WX, setting=f"{PUB}: depth of the shower zone. The building rule quoted on page 2 has 1.6 x 1.3 m, so the booklet asks for more on one side and for less on the other (extractions 1802 and 1803)")
for x, e, w in ((1725, E2, "the same measure stands in NS 11001-1:2009"), (1726, E3, "the same measure stands in SINTEF Byggforsk 879.201")):
    r(f"root{x}", "amend-extraction", "--extraction-id", x, "--field", "root_type", "--value", "untraced", "--reason", F(604) + w + ", which is not held; so the figure is not counted as the association's own voice")
    SV("root-ref-cannot-be-emptied", x, "root_ref_id", None, F(604) + w + ". Solution: no root given, since the standard is not held")
    SV("echo-of-not-amendable", x, "echo_of", e, F(604) + "Solution: the document that holds the same figure is named")
for x, e, w in ((1727, LAW, "page 2 quotes a hand support on both sides of the toilet from the building rules"), (1757, LAW, "page 2 quotes contrast of colour between floor, wall and fittings from the building rules")):
    SV("echo-of-not-amendable", x, "echo_of", e, F(612) + w + ". Solution: the rule is named beside the association's words")

# 605: figures of REF-01147 that a held rule or guide states
FR = F(605) + "checked in the saved text: "
for x, ref, w in ((1588, "REF-01037", "the rule of 2017 gives 3.30 m as the least width of an adapted parking place (article 3)"), (1589, "REF-01030", "the state's guide of 2019, from which the memento takes its drawings, works out 'une profondeur de garage minimale de 6,20 m' from a car of 5 m and 1.20 m behind it"), (1480, "REF-01030", "the state's guide of 2019 adds 0.80 m beside a car of 2.50 m, which makes 3.30 m; the memento itself says 'prévu communément'"), (1594, "REF-01037", "the rule of 2017 asks for 0.90 m on both long sides of a bed and 1.20 m at its short side, the pair that the memento has")):
    r(f"root{x}", "amend-extraction", "--extraction-id", x, "--field", "root_ref_id", "--value", ref, "--reason", FR + w)
r("root1592", "amend-extraction", "--extraction-id", 1592, "--field", "root_ref_id", "--value", "REF-01037", "--reason", "Quality control of run 6: the reason written before says more than the rule. Annex 2 asks for 2.20 m of length in front of a door pulled open, in the width of the corridor; 1.20 m x 2.20 m is what it asks for at the doors of a fire lobby (sas d'isolement)")
r("cmp1590", "amend-extraction", "--extraction-id", 1590, "--field", "comparator", "--value", "=", "--reason", F(626) + "the sentence says 'permettant un passage de 1 M 05', and no word for a least one. The rule of 2014 that it repeats does say at least")
KN = "un lavabo accessible présentant un vide en partie inférieure d'au moins 0,30 m de profondeur, 0,60 m de largeur et 0,70 m de hauteur permettant le passage des pieds et des genoux d'une personne en fauteuil roulant"
KE = "an accessible washbasin with a clear space beneath it at least 0.30 m deep, 0.60 m wide and 0.70 m high, letting the feet and knees of a person in a wheelchair pass"
KL = [("named_in_text", "personne en fauteuil roulant", None, [(I, "MOB"), (D, "d465"), (N, "A-REACH")])]
kn = {}
for tag, p, v, w in (("kn30", 47, "0.30", "depth"), ("kn60", 60, "0.60", "width"), ("kn70", 28, "0.70", "height")):
    r("scan" + tag, "record-scan", "--ref-id", "REF-01037", "--mode", "targeted", "--target-parameter-id", p, "--text-scope", "fragment", "--file-sha256", "4c39f5a610b9b2dcebb1a162d51080d9a1fccaacda3885b3ab5b3a63d56e013c", "--method", "pre-screen", "--notes", f"Quality control of run 6: every passage of the rule that names the space for feet and knees was found by its words and read (articles 5, 11, 12 and 17); all four give the same three figures. The rest was not read for this parameter ({w}).")
    kn[tag] = put(tag, "REF-01037", p, v, KN, "Arrêté du 20 avril 2017, art. 17, PDF p. 13", f"washbasin in the bathroom of an adapted room for sleeping, in a new building open to the public; {w} of the space beneath. The rule gives the same for the washbasin of a toilet and for tables and counters", KL, KE, typ="numerical", unit="m", comp=">=", role="claim", root="committee_assertion", jur="FRA", status="preliminary", loc=("--locator-scheme", "section", "--loc-section", "Article 17"))
W605 = FR + "the 30 cm and 60 cm that the memento sets its own figures against are the rule's of 2017, now held. Written again with the edge to them."
if all(kn.values()):
    again("less30", 1606, W605, harm=kn["kn30"]); again("less60", 1607, W605, harm=kn["kn60"])
again("long", 1620, F(626) + "the sentence states a harm, that noise can make mental health problems worse, and the row did not carry the mark. Written again with it.", harm=("L’exposition prolongée au bruit", "unnamed"))

# 606: the search that led to the booklet
r("rea505", "reattribute-candidate", "--candidate-id", 505, "--exec-id", 461, "--reason", F(606) + "the booklet's page was fetched five seconds before search 462 was fired. What led to it is search 461: its saved list holds the trekking association's guide of March 2025, and the search tool's written answer to it (in the transcript, not in the saved list) names the booklet and its address at nhf.no")
hand("candidate-note-not-amendable", "search_candidates", "candidate_id", 505, "surfaced_in", f"retrieval-log/{S}/4f35a6a899a79092.json", F(606) + "the verb that moves a candidate to another search keeps the first search's list. Solution: the list of search 461, which holds the address quoted")
hand("candidate-note-not-amendable", "search_candidates", "candidate_id", 505, "found_under_slug", "mobility-built-environment", F(606) + "the verb that moves a candidate keeps the first search's topic. Solution: the topic that search 461 was logged under")
r("unl462", "unlink-admission", "--exec-id", 462, "--ref-id", B, "--reason", F(606) + "the booklet's page had been fetched before this search was fired; search 461 led to it")
r("lnk461", "link-admission", "--exec-id", 461, "--ref-id", B, "--reason", F(606) + "the edge stood on search 462, which was fired after the booklet's page had been fetched. This search's list holds the trekking association's guide, and the written answer to it names the booklet and its address")

# 608, 609: what notes rest on
T = "the written answer that the search tool returned with its list of results. It is in the session's transcript (transcripts/harness_24387a40/main.jsonl) and not in the saved list, which holds titles and addresses only. Nobody opened the page for these words."
for x, w in ((459, "That the booklet of 2026 on wayfinding cites the association of the blind's requirements of 2024 comes from "), (461, "The booklet's name and its address at nhf.no come from "), (463, "What the note of the candidate on the slides on NS 8179 says of their content comes from "), (464, "What the notes on the review of 2023 (twelve reviews, none on what users want) and on the Danish booklet say of their content comes from "), (465, "That occupational therapists edited the design tool comes from "), (466, "That the proposal of November 2024 has a new section 12-19 on turning space comes from "), (468, "That most residents in the SINTEF study were content comes from "), (469, "The figures of the proposal on turning space (circle of 1.5 m or 1.3 x 1.8 m) and the dates of the letters come from "), (470, "That the design tools are of Trondheim and Porsgrunn and were edited by occupational therapists comes from ")):
    r(f"s{x}", "amend-search", "--exec-id", x, "--append-note", F(609) + w + T)
BY = "by the search tool's written answer, which is in the transcript and not in the saved list, "
CN = lambda x, old, new, why: (lambda v: hand("candidate-note-not-amendable", "search_candidates", "candidate_id", x, "notes", v.replace(old, new), F(609) + why) if old in v else None)(one("select notes from search_candidates where candidate_id = ?", x)[0][0])
Z = "the saved list shows titles and addresses only. Solution: the note says where the words come from"
CN(509, "2026; it cites", "2026; " + BY + "it cites", Z); CN(512, "cabins; it leans", "cabins; " + BY + "it leans", Z); CN(516, "By the search page: ", BY[0].upper() + BY[1:-2] + ": ", Z); CN(518, "by the search page ", BY, Z); CN(520, "organisations with chapters", "organisations, " + BY + "with chapters", Z); CN(521, "cities edited", "cities, " + BY + "edited", Z); CN(522, "Proposal to change", BY[0].upper() + BY[1:] + "a proposal to change", Z); CN(526, "By the search page, ", BY[0].upper() + BY[1:], Z)
CN(515, "Retrieved, not read.", "Fetched once by a plain request, which the retrieval log does not hold; not read.", "finding 608 as well: the file is in no line of the manifest. Solution: the note says so")
hand("candidate-note-not-amendable", "search_candidates", "candidate_id", 510, "locator_status", "UNVERIFIED", P14 + "the address answered with a web page and not the file, so the file was not reached. Solution: the address counts as unverified")
r("g826", "amend-gap", "--gap-id", "GAP-826", "--append-note", F(609) + "that occupational therapists edited the design tools comes from the search tool's written answers (transcript, not the saved lists); neither tool has been read.")
r("g827", "amend-gap", "--gap-id", "GAP-827", "--append-note", F(609) + "the content of the proposal of November 2024 comes from the search tool's written answers (transcript, not the saved lists); the proposal has not been read.")

# 610: rows under a term that names something else
W610 = F(610)
o = r("ear.obs", "observe-term", "--ref-id", C, "--surface-form", "øret bør være plassert mot lydkilden", "--language", "NO", "--locator", "Innvendig forhold, p. 2 (PDF p. 2)", "--context-quote", "Det beste øret bør være plassert mot lydkilden.")
if o:
    t = r("ear.term", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "better ear towards the sound source", "--rationale", "The seat for lipreading (TERM-150) is about seeing a face; this is about hearing with the better ear.", "--definition", "That a person who hears better with one ear is placed with that ear towards the source of the sound.", "--domain", "acoustic", "--distinct-from", "TERM-150")
    if t: again("ear", 1642, W610 + "the sentence is about hearing with the better ear and not about seeing a face. Written again under a term of its own.", t=t["term_id"])
o = r("stool.obs", "observe-term", "--ref-id", B, "--surface-form", "dusjkrakk", "--language", "NO", "--locator", "5 Vanlige feil, p. 7 (PDF p. 7)", "--context-quote", "Ustabil dusjkrakk med liten sitteflate.")
if o:
    t = r("stool.term", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "shower stool", "--rationale", "The fold-down shower seat (TERM-254) is fixed to the wall; a stool stands loose on the floor.", "--definition", "A loose stool to sit on in a shower.", "--domain", "bathroom", "--distinct-from", "TERM-254", "--distinct-from", "TERM-287", "--distinct-from", "TERM-189", "--distinct-from", "TERM-290", "--distinct-from", "TERM-291")
    if t: again("stool", 1791, W610 + "a stool that stands loose is not a seat fixed to the wall. Written again under a term of its own.", t=t["term_id"])
for tag, x, p, w in (("sinkfree", 1744, 28, "clear space beneath it"), ("sinktrap", 1772, 47, "the trap drawn back leaves depth for the legs"), ("sinkapron", 1795, 28, "an apron under the top takes the room for the legs")):
    again(tag, x, W610 + f"a washbasin is not a kitchen fitting. Written again under the clear space for feet and knees: {w}.", t=p)
again("doorboth", 1750, W610 + "the sentence speaks of both sides of the door, not of the wall beside the handle. Written again under movement space, which covers operating and passing a door.", t=48)
r("adj575", "adjudicate-term", "--observation-id", 575, "--outcome", "NAMES-EXISTING", "--term-id", "TERM-111", "--rationale", W610 + "the phrase is said of a washbasin, not of a kitchen fitting. It names the clear space for the legs under it, which is held as the height of that space; the phrase is broader than the height.")
AK, AW = "alias-of-rejudged-observation", W610 + "the observation was judged again. Solution: its form follows it to the term it now names"
hand(AK, "term_aliases", "form_id", 2744, "term_id", "TERM-111", AW)
def ali(f, ty, w, n=611): r(f"cell{f}", "correct-cell", "--table", "term_aliases", "--row", f, "--set", "alias_type=" + ty, "--reason", f"Not the same as the term: {w}. {'Critic, pass 29, finding 611' if n else 'Quality control'}")
ali(2744, "BROADER", "the space under the washbasin, not only its height")
for f, ty, w, n in ((2780, "BROADER", "'scene' is any stage", 1), (2773, "BROADER", "'bakgrunn' is any background", 1), (2775, "BROADER", "'stoler' are chairs of any kind", 1), (2763, "BROADER", "a shower head, adjustable or not", 1), (2760, "BROADER", "the seat itself, not its height", 1), (2759, "BROADER", "the rails themselves, not their height", 1),
    (2761, "BROADER", "a distance from a corner, of anything", 0), (2766, "BROADER", "a backrest, of any seat", 0), (2767, "BROADER", "the locked position itself, not the sign that shows it", 0), (2768, "NARROWER", "materials only; the term has cleaning products too", 0), (2769, "BROADER", "glass walls and windows themselves, not how much of them there is", 0), (2770, "NARROWER", "the panel curtain only; the term has the rigid panel too", 0), (2798, "NARROWER", "the wide ones among the fire doors", 0)): ali(f, ty, w, n)
def term(t, d, w, f="definition"): r(f"{f[:3]}{t[5:]}", "amend-term", "--term-id", t, "--field", f, "--replacement", d, "--reason", w)
Q = F(611) + "the source gives no such reason or detail"
term("TERM-286", "The height above the floor at which the support rails beside a toilet are fixed.", F(625) + "the passage does not say that the rails fold")
term("TERM-288", "The horizontal distance from a corner of a room to a control such as a door opener.", Q)
term("TERM-291", "A curtain around a shower.", Q); term("TERM-292", "A toilet that stands on the floor.", Q)
term("TERM-297", "A flat curtain or a rigid panel that can be used as a screen.", Q); term("TERM-298", "A plain, calm surface behind a person who signs.", Q)
term("TERM-299", "A chair whose legs go straight down and do not splay out.", Q); term("TERM-306", "A table with a round top.", Q)
term("TERM-302", "Light on the face of a person who speaks or signs, or on the stage or wall where that person stands.", Q + "; and the row on light for the stage and the exhibition wall (1646) stood outside the definition")
term("TERM-304", "A stage on which the people who lead a meeting or give a talk speak.", Q)
term("TERM-304", "The source says 'scene', a stage; that it is raised is our word in the name and not the source's.", Q, "scope_note")
term("TERM-300", "The guide does not say what the caps are for; that they are against noise is our reading of 'hvis hardt gulv' (if the floor is hard).", "Quality control: the name gives a reason that the source leaves unsaid", "scope_note")
term("TERM-308", "The Norwegian phrase names the fault, a large toilet used as a store; the term names what is asked for instead.", "Quality control: phrase and term are opposites", "scope_note")
term("TERM-192", "A row can state one of the two alone: 829 and 1748 say only that the door opens outward, 1043 only that it unlocks from outside.", F(610) + "row 1748 says nothing of unlocking, like row 829 before it", "scope_note")
term("TERM-310", "A door inside a dwelling that holds back fire.", Q); term("TERM-315", "Fresh air led into a room and damp air led out of it, by a window or a fan.", F(611) + "the name says more than a shower room")
term("TERM-316", "A window whose sill or glass begins lower than usual.", Q); term("TERM-317", "Lamps that use little power.", Q)

# 612, 623: statements and harms that had no row
ST = "The state's guidance to the rule, quoted in ruling 41/2012 of the equality tribunal, says that its measures are there so that people who use a wheelchair or a walker can use the toilet"
def law(tag, t, val, q, setting, codes, en, bt=None, why=ST): put(tag, B, t, val, q, "1 Tilgjengelig og brukbart for alle, p. 2 (PDF p. 2)", f"{REG}: {setting}", [("context", bt or val, why, codes)], en, role="claim", root="untraced", echo=LAW, jur="NOR")
MO = [(I, "MOB"), (D, "d530"), (N, "A-SELFCARE")]
law("lawtenth", "TERM-072", "1/10 og minst ett av disse være universelt utformet", "I etasjer som har bad og toalett skal 1/10 og minst ett av disse være universelt utformet", "how many on a storey", MO, "On storeys that have a bathroom and toilet, 1/10 and at least one of these must be of universal design")
law("lawonly", "TERM-072", "På steder med kun ett toalett må dette være universelt utformet", "På steder med kun ett toalett må dette være universelt utformet.", "a place with a single toilet", MO, "In places with only one toilet, it must be of universal design.")
law("lawrails", "TERM-008", "Håndstøtte på begge sider av toalettet", "Håndstøtte på begge sider av toalettet.", "beside the toilet; no height or distance is given", [(I, "MOB"), (D, "d420"), (N, "A-SELFCARE")], "A hand support on both sides of the toilet.")
law("lawpipes", 28, "Røropplegg inntil vegg slik at fri plass under vasken", "Røropplegg inntil vegg slik at fri plass under vasken.", "washbasin", [(I, "MOB"), (D, "d465"), (N, "A-REACH")], "Pipes close to the wall, so that there is clear space under the washbasin.")
law("lawreach", "TERM-167", "må kunne betjenes fra både sittende og stående stilling", "Såpedispenser, håndtørker og speil må kunne betjenes fra både sittende og stående stilling.", "soap dispenser, hand dryer and mirror", [(I, "MOB"), (D, "d445"), (N, "A-REACH")], "It must be possible to use the soap dispenser, hand dryer and mirror from both a sitting and a standing position.")
SEE = "Contrast serves first those who see little; the booklet names no group here"
law("lawcolour", 8, "Fargekontrast på gulv og vegg. Utstyr skal ha fargekontrast til gulv/vegg", "Fargekontrast på gulv og vegg. Utstyr skal ha fargekontrast til gulv/vegg.", "floor, wall and fittings; no figure is given", [(I, "BLIND"), (D, "b210"), (D, "d460"), (N, "A-NOSIGHT")], "Contrast of colour on floor and wall. Fittings must have a contrast of colour with the floor/wall.", why=SEE)
BQ = "Kunne vært bedre: Kontrast mellom utstyr og vegg. Sterkere kontrast mellom gulv og vegg. Speil helt ned til vask."
BE = "Could have been better: contrast between the fittings and the wall. Stronger contrast between floor and wall. A mirror right down to the washbasin."
T5 = "3 Toalett - gode løsninger, p. 5 (PDF p. 5)"; TS = "toilet photographed as a good solution: what the booklet itself says could have been better"
put("bettercontrast", B, 8, "Kontrast mellom utstyr og vegg. Sterkere kontrast mellom gulv og vegg", BQ, T5, TS, [("context", "Sterkere kontrast mellom gulv og vegg", SEE, [(I, "BLIND"), (D, "b210"), (D, "d460"), (N, "A-NOSIGHT")])], BE, root="committee_assertion", harm=("Toalett - gode løsninger", "own_sample"), jur="NOR")
put("bettermirror", B, 62, "Speil helt ned til vask", BQ, T5, TS, [("context", "Speil helt ned til vask", "The booklet asks elsewhere for a mirror whose height serves both those who sit and those who stand", [(I, "MOB"), (D, "b210"), (N, "A-SIZE")])], BE, root="committee_assertion", harm=("Toalett - gode løsninger", "own_sample"), jur="NOR")
HA = "Title: Experiencing visual impairment in a lifetime home: an interpretative phenomenological inquiry; "; ON = "home built to the Lifetime Homes standards"
H = lambda *c: ("heading", "visual impairment", None, list(c))
L4 = ("context", "He also had a physical impairment that inﬂuenced his decisions on adapting his home", "The man who speaks (L4) has a physical impairment besides low vision, and what he tells of is reach or movement and not sight", [(I, "MOB")])
L6 = ("context", "Participant L6, who had physical impairment", "The man who speaks (L6) uses a wheelchair and has carers besides being blind, and what he tells of is room to move and to be helped", [(I, "MOB")])
BL = (I, "BLIND")
def term_new(tag, phrase, loc, quote, name, why, d, dom, *dis):
    o = r(tag + ".obs", "observe-term", "--ref-id", A, "--surface-form", phrase, "--language", "EN", "--locator", loc, "--context-quote", quote)
    return o and r(tag + ".term", "add-term", "--from-observation", o["observation_id"], "--canonical-en", name, "--rationale", why, "--definition", d, "--domain", dom, *[y for z in dis for y in ("--distinct-from", z)])
t = term_new("loc", "home’s location", HA + "4 Discussion of findings, printed p. 61 (PDF p. 17)", "Housing satisfaction is also dependent on a home’s location as it strongly inﬂuences its occupant’s approval", "home’s location", "The footway (TERM-237) and the step-free way (TERM-140) are parts of a place; this is where the home stands.", "Where a home stands: its ground, the way to it and what lies around it.", "site")
if t:
    put("hilltop", A, t["term_id"], "socially isolated and conﬁned indoors due to snowfalls", "participant L3 disliked her home’s hilltop location in winter, as she was then socially isolated and conﬁned indoors due to snowfalls", HA + "3.1.4 Challenges in the home, printed p. 54 (PDF p. 10)", f"{ON}, on a hilltop, in winter; one blind woman", [H(BL, (D, "d460"), (N, "A-REACH"))], None, harm=("her home’s hilltop location", "own_sample"), jur="GBR")
    put("location", A, t["term_id"], "Consideration should be taken into the location of lifetime homes at design stage", "Consideration should be taken into the location of lifetime homes at design stage", HA + "5 Limitations, Table 4, printed p. 63 (PDF p. 19)", "homes; what the study asks of those who design them", [H(BL, (D, "d460"), (N, "A-REACH"))], None, role="claim", root="committee_assertion", jur="GBR")
t = term_new("chg", "support to make changes", HA + "3.3.3 Physical ways of coping, printed p. 60 (PDF p. 16)", "Tenants needed support to make changes and improve elements of their homes.", "support to make changes", "The home adaptation grant (TERM-064) is money; this is the landlord's leave and help.", "That a tenant gets the landlord's leave and help to change parts of the home.", "housing", "TERM-064")
if t: put("refused", A, t["term_id"], "requested changes were sometimes opposed by HAs", "requested changes were sometimes opposed by HAs: ‘‘Um…I have spoken to them a few times, about that. I have got letters sent in from social workers and support workers and stuff and just, nothing ever seems to materialise from it’’ (L3).", HA + "3.3.3 Physical ways of coping, printed p. 61 (PDF p. 17)", f"{ON}, rented from a housing association (HA); one blind woman", [H(BL, (D, "d460"), (N, "A-NOSIGHT"))], None, harm=("HAs", "own_sample"), jur="GBR")
put("wall", A, "TERM-232", "sometimes even could result in minor injuries for participants", "This involved learning where obstacles were located and sometimes even could result in minor injuries for participants: ‘‘I kept walking into that wall’’ (L1).", HA + "3.3.2 Familiarity, printed p. 60 (PDF p. 16)", f"{ON}, while its layout is being learned; one partially sighted woman", [H(BL, (D, "b210"), (D, "d460"), (N, "A-NOSIGHT"))], None, harm=("where obstacles were located", "own_sample"), jur="GBR")
put("sockets", A, 25, "praised his switch and socket heights", "Participant L4 praised his switch and socket heights before praising the provision of a car port as this kept him dry", HA + "3.2.2 Implications of positive building design features, printed p. 56 (PDF p. 12)", f"switches and sockets at the set height, {ON}; one partially sighted man with a physical impairment", [H(BL, (D, "d445"), (N, "A-REACH")), L4], None, jur="GBR")

# 613: works restated, and edges that point at another work's homes
for x, e in ((1660, "Goodman 2008"), (1668, "Hanson 2006"), (1672, "Allen and others 2002"), (1676, "Lifetime Homes 2010, criterion 16"), (1704, "Lewis and Torrington 2013"), (1719, "Hanson and others 2002"), (1720, "Holland and Peace 2001; Imrie 2004b; Madigan and Milner 1999; Milner and Madigan 2004")):
    SV("echo-of-not-amendable", x, "echo_of", e, F(613) + "the row restates another work. Solution: the work is named")
for x in (198, 218): hand("edge-kind-not-amendable", "extraction_relations", "relation_id", x, "to_kind", "prior_source", F(613) + "the homes are those of another work and not of this study's participants. Solution: the edge says so")

for x, l in ((192, "larger manual doors"), (196, "meters"), (200, "not having direct access to the rear garden"), (204, "the shower"), (206, "the absence of windows in the shower room"), (208, "the big long bar"), (211, "Not to bring in enough natural light"), (216, "If they were at the top"), (217, "his smoke alarm")):
    hand("edge-label-not-amendable", "extraction_relations", "relation_id", x, "to_label", l, "Quality control: the label was in our words and stood as the source's. Solution: the source's own words")
hand("edge-kind-not-amendable", "extraction_relations", "relation_id", 204, "to_kind", "own_sample", "Quality control: the shower is one participant's, and the sentence names no standard. Solution: the edge says so")

# 619, 621: groups and needs
for x, basis, bt, why, f, c in ((1657, "named_in_text", "physical impairments", None, I, "MOB"), (1673, "named_in_text", "wheelchair", None, I, "MOB"), (1691, "named_in_text", "tall", None, I, "TALL"), *((x, L6[0], L6[1], L6[2], I, "MOB") for x in (1683, 1684)), *((x, L4[0], L4[1], L4[2], I, "MOB") for x in (1675, 1712, 1713, 1717))):
    r(f"link{x}{c}", "add-lens-link", "--extraction-id", x, f, c, "--basis", basis, "--basis-text", bt, *(["--basis-reason", why] if why else []))
for l, w in ((5158, "The guide does not say why glass is to be reduced (GAP-829)"), (5159, "The guide does not say why glass is to be reduced (GAP-829)"), (5184, "The guide gives no reason for upright chair legs"), (5185, "The guide gives no reason for upright chair legs"), (5181, "The guide gives no reason for a plain floor, and a floor is not part of a conversation"), (5182, "The guide gives no reason for a plain floor")): r(f"link{l}", "retire-lens-link", "--link-id", l, "--reason", w + ". Critic, pass 29, finding 621.")
for l in one("select link_id, extraction_id from extraction_lens_links where extraction_id between 1797 and 1804 and retired_at is null"):
    sh = l["extraction_id"] in (1802, 1803)
    hand("lens-reason-not-amendable", "extraction_lens_links", "link_id", l["link_id"], "basis_reason", ("The figure is the building regulation's, which the booklet quotes, and not one of its members' details. It is for a step-free shower in a bathroom of universal design, in which the booklet says that the wheelchair sets the space" if sh else "The figure is the building regulation's, which the booklet quotes, and not one of its members' details. " + ST), F(619) + "the reason given was the members' experience, on which the regulation does not rest. Solution: the reason is the regulation's own purpose")

# 625, and point 14 of the report: settings and English that say more than the source
K = "setting-takes-a-reformat-only"
SV(K, 1631, "setting", "buildings, homes and hotels", F(625) + "the guide does not say in front of what the panel hangs. Solution: the setting reworded")
SV(K, 1673, "setting", f"{ON}; one man, registered blind, with peripheral vision in one eye only, who uses a wheelchair", P14 + "Table 2 has him registered blind. Solution: the setting reworded")
SV(K, 1764, "setting", "accessible toilet that is also a changing room ('stellerom'); the next sentence of the booklet speaks of a changing bench for adults", F(625) + "'stellerom' does not say for whom. Solution: the setting reworded")
SV(K, 1780, "setting", "large toilet used as a store and as a changing room", F(625) + "'stellerom' does not say for whom. Solution: the setting reworded")
def newtr(x, en):
    old = one("select translation_id from translations where source_table = 'source_value_extractions' and source_row_key = ? and superseded_by_translation_id is null", str(x))
    tr(f"tr{x}", x, en, "--supersedes", old[0][0])
newtr(1645, "A stage must be available [or: accessible; the Norwegian word can mean either] when those who lead the meeting or give a talk are to speak.")
newtr(1764, "If the toilet is combined with a changing room, several rooms must be of universal design, to avoid a queue.")
newtr(1780, "A combined toilet, changing room and store hinders access with a wheelchair to the washbasin and to both sides of the toilet.")

# 614, 604, and point 14 of the report: connections
r("d24", "delete-connection", "--con-id", "CON-0024", "--reason", F(614) + "it credits the association with figures of the French rules. It is not filed anew, because its conclusion does not hold: annex 2 of the rule of 2017 (REF-01037) gives the space in front of a door the same width as the corridor ('un rectangle de même largeur que la circulation') and only its length changes, 1.70 m to push and 2.20 m to pull. So a corridor of 0.90 m does not have to widen at a door by that rule; the 1.20 m of REF-01147 describes the space in its example.")
r("d27", "delete-connection", "--con-id", "CON-0027", "--reason", P14 + "its first sentence, that a wider door is a heavier one, is not in the source. Filed anew.")
r("d28", "delete-connection", "--con-id", "CON-0028", "--reason", F(604) + "it gives 0.85 m as the association's own measure, and one of its figures was written again. Filed anew.")
con = lambda k, slug, d, *a: r(k, "add-connection", "--connection-type", "CROSS-PARAMETER", "--confidence", "MODERATE", "--status", "PENDING", *a, "--filed-in", slug, "--source-skill", "run-pipeline", "--description", d)
X = lambda *xs: [y for x in xs for y in ("--extraction", x)]
con("c27", "accessible-circulation-geometry", "Width and weight of a door meet in the fire doors of homes built to the Lifetime Homes standards. A blind woman of 83 found the larger doors, worked by hand, very heavy, and the study says that wide internal fire doors are sometimes too heavy to open; a man with visual and physical impairments valued the width (REF-01105). The study asks that the conflict between fire safety and the size of internal doors be addressed.", "--parameter", 9, "--parameter", 6, *X(1655, 1656, 1657))
if p85: con("c28", "accessible-bathroom-and-grab-bar", "Clear space beside a toilet helps only if the toilet reaches far enough out from the wall. REF-01156 says that a wall-hung toilet is often shorter than a wheelchair, so that a person misses the seat when moving over and can fall, and asks for 0.85 m from the wall to the front edge, by building out the cistern box where needed. A sheet of SINTEF Byggforsk has the same 0.85 m.", "--parameter", 55, "--parameter", 48, *X(p85, 1783, 1785, 1769, 1798))

# 616
r("isbn", "correct-cell", "--table", "evidence_sources", "--row", B, "--set", "isbn=978-82-7651-040-9", "--reason", F(616) + "printed on page 8; add-source has no field for it")

# gaps and readings
r("g828", "amend-gap", "--gap-id", "GAP-828", "--append-note", "Critic, pass 29, findings 604 and 612, and quality control. (2) on the drawings: 0.9 to 1 m in the shower stands beside the tap, not a bar; the 0.9 m at the left is the height of the level bar on the side wall. Also without a row: 0.85 m as the length of the support rails (no parameter; the held one is how far a rail reaches past the toilet, here nothing), 0.9 m clear on both sides of the toilet and 0.67 m under the washbasin (the figures of the building rules, extractions 1798 and 1801), 0.4 m for the toilet between them, and in the hotel plan 1.4 m from the corner to the toilet. The 0.9 m of the door (extraction 1805) is drawn between the jambs; the drawing does not say whether that is the clear width. (4) Also without a row: 'Ryggstøtte' as the remedy for the missing backrest, 'Papir innen rekkevidde', 'Bøylegrep på innsiden' (pages 5 and 7). (5) WHAT IS THE ASSOCIATION'S OWN. Page 3 says 'NHF sine krav bygger på teknisk forskrift og samsvarer i all hovedsak med Norsk standard for universell utforming av bygg'. The association's larger booklet of 2017 (REF-01157, saved, not admitted) says the same of the SINTEF Byggforsk sheets. NS 11001-1:2009 and Byggforsk 879.201 are not held; ruling 41/2012 of the equality tribunal, attached to the 2017 hearing answer of a wheelchair user, quotes 480 to 500 mm for the seat, 800 mm (give or take 20) for the rails, 0.6 m between their centres and 850 mm to the front of the bowl. Those figures of the booklet are therefore filed as echoes. Others may stand in the standard too (turning circle of 1.6 m, shower of 1.5 x 1.8 m, seat of 0.5 m, controls at 0.9 to 1.1 m): to be compared when the standard is held. The 0.5 m from a corner to a door opener stands in the guidance to TEK17, by REF-01157; whether it stood in the guidance of 2012 is not known. The booklet names the sheets 361.215 and 379.201, the letter 879.201.")
r("g803", "amend-gap", "--gap-id", "GAP-803", "--append-note", "Critic, pass 29, finding 605: four more figures repeat a held document. The garage 3.30 m wide has the width of an adapted parking place in the rule of 2017 (REF-01037); its length of 6.20 m and the 80 cm round the car stand in the state's guide of 2019 (REF-01030); the 1.20 m between bed and door goes with the 0.90 m along the bed in the rule of 2017. Extractions 1588, 1589, 1480 and 1594 now have those roots. The 30 and 60 cm that the memento finds too little are the rule's, now held as rows of REF-01037. Still the group's own, as far as the held texts show: a bedroom of 4.50 x 3.50 m, 60 cm to the axis of the toilet, the recess of 50 x 80 cm, coat hooks at 1.10 m.")
n = one("select notes from source_scans where scan_id = 189")[0][0]
hand("scan-note-not-amendable", "source_scans", "scan_id", 189, "notes", n.replace("the others repeat the text or are listed in a gap.", "the others repeat the text or are listed in GAP-828. The statement of page 3 that the association's requirements build on the building rules and agree in the main with the national standard is in that gap too."), F(612) + "three figures of the drawings were neither in the text rows nor in the gap. Solution: they are in the gap now, and the note names it")
n = one("select notes from source_scans where scan_id = 190")[0][0]
hand("scan-note-not-amendable", "source_scans", "scan_id", 190, "notes", n.replace("which says the same.", "which says the same but for a few words; that page was read by a plain request, stands in the session's transcript and was not saved."), F(608) + "no line of the manifest holds the page. Solution: the note says where it can be found")
r.end()
