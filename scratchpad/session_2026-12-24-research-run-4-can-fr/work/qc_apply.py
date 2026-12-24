"""Quality control of run 4: the corrections, through db.py on the scratch database. Resumable: qc_ids.json. Needs qc_rows.py, qc_rows_b.py."""
import sqlite3, hashlib
from lib import *
import qc_rows as Q, qc_rows_b as QB
from load_rows import level
r = Run("qc_ids"); con = lambda: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
A, B, OT = "REF-01139", "REF-01140", "REF-01141"
UA = "https://santemonteregie.qc.ca/sites/default/files/2022/04/amenagements_interieurs.pdf"
HEAD = "En-tête: Critères d’accessibilité répondant aux besoins des personnes ayant une déficience visuelle; "
def one(sql, *a):
    c = con(); c.row_factory = sqlite3.Row; return c.execute(sql, a).fetchall()
def put(tag, ref, t, val, quote, sec, setting, links, en, typ="qualitative", unit=None, comp=None, role="claim", root="committee_assertion", harm=None, kind="own_sample", stated="unnamed", jur="CAN", dev="not_device_scoped", para="stated_unmeasured"):
    """links: [(basis, text, reason, [(flag, code)...])...]; the first goes with the row, the rest after it."""
    isp = isinstance(t, int); b, bt, why, codes = links[0]
    a = ["add-extraction", "--ref-id", ref, *(["--parameter-id", t] if isp else ["--provision-term-id", t]), "--claim-type", typ, "--claimed-value", val, "--claim-text", quote, "--setting", setting, "--jurisdiction", jur, "--extraction-method", "full-read", "--figure-role", role, "--measurement-paradigm", para, "--device-class", dev, "--root-type", root, "--source-section", sec, *[y for c in codes for y in c], "--lens-basis", b, "--lens-basis-text", bt]
    if root != "untraced": a += ["--root-ref-id", ref]
    if isp: a += ["--extraction-status", "verified"]
    if unit: a += ["--claimed-unit", unit]
    if comp: a += ["--comparator", comp]
    if why: a += ["--lens-basis-reason", why]
    if harm: a += ["--harm-finding", "--relation", "insufficient", "--to-label", harm, "--to-kind", kind, "--stated", stated, "--quote", quote]
    else: a += ["--relation", "none"]
    o = r(tag, *a)
    if not o: return None
    x = o["extraction_id"]
    for b, bt, why, codes in links[1:]:
        for f, c in codes: r(f"{tag}+{c}", "add-lens-link", "--extraction-id", x, f, c, "--basis", b, "--basis-text", bt, *(["--basis-reason", why] if why else []))
    r(tag + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", x, "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
    return x
BL = [("heading", "personnes ayant une déficience visuelle", None, [("--identity", "BLIND"), ("--icf", "b210"), ("--icf", "d460"), ("--needs", "A-NOSIGHT")])]
AU = lambda icf, needs: [("study_participants", "42 autistic adults", None, [("--identity", "AUT"), *[("--icf", i) for i in icf], *[("--needs", n) for n in needs]])]
def again(tag, x, why, t=None, setting=None, val=None, en=None, **kw):
    """Retire a figure and write it again with what is right; its groups, words and English come from the retired row unless given."""
    e = one("select * from source_value_extractions where extraction_id = ?", x)[0]
    by = {}
    for l in one("select * from extraction_lens_links where extraction_id = ? and (retired_at is null or retired_by_session = ?)", x, S):
        by.setdefault((l["basis"], l["basis_text"], l["basis_reason"]), []).extend((f, l[c]) for f, c in (("--identity", "identity_code"), ("--icf", "icf_code"), ("--needs", "needs_code")) if l[c])
    en = en or one("select translated_text from translations where source_table = 'source_value_extractions' and source_row_key = ? and superseded_by_translation_id is null", str(x))[0][0]
    if not r("ret " + tag, "retire-extraction", "--extraction-id", x, "--reason", why): return
    k = dict(typ=e["claim_type"], unit=e["claimed_unit"], comp=e["comparator"], role=e["figure_role"], root=e["root_type"], jur=e["jurisdiction"], dev=e["device_class"], para=e["measurement_paradigm"]); k.update(kw)
    return put(tag, e["ref_id"], t or e["parameter_id"] or e["provision_term_id"], val or e["claimed_value"], e["claim_text"], e["source_section"], setting or e["setting"], [(*b, c) for b, c in by.items()], en, **k)
sec = lambda f: f"{HEAD}Fiche {f[0]}, {f[1]}, page {f[2]} (PDF p. {f[3]})"
lv = lambda s, l: s + ("; " + level(l) if l and level(l) else "")

# --- vocabulary: the visual height of characters, the words the critic missed, a height of its own for the signal of a lift
def obs(k, ref, ph, loc, q): o = r(k + ".obs", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", "FR", "--locator", loc, "--context-quote", q); return o and (o.get("observation_id") or o.get("id"))
r("adj426", "adjudicate-term", "--observation-id", 426, "--outcome", "NAMES-EXISTING", "--term-id", "TERM-098", "--rationale", "The phrase stands in section 6.2, on signs read by sight, and its heights follow the reading distance; raised characters have their own section, 6.3, and their own range. It names the height of visual characters (TERM-098), not of raised ones (TERM-100). By itself the phrase is broader than either.")
def new(k, ref, ph, loc, q, name, d, dom, why, dis, param=None, dec=None):
    o = obs(k, ref, ph, loc, q)
    t = o and r(k + ".term", "add-term", "--from-observation", o, "--canonical-en", name, "--rationale", why, "--definition", d, "--domain", dom, "--attestation", "other_source", *[y for x in dis for y in ("--distinct-from", x)])
    if not t: return None
    if not param: r(k + ".decl", "decline-parameter", "--term-id", t["term_id"], "--reason", dec); return t["term_id"]
    p = r(k + ".param", "add-parameter", "--term-id", t["term_id"], "--quantity-kind", param[0], "--quantity-kind-quote", param[1], "--quantity-kind-source-url", UA, "--quantity-kind-source-page", param[2], "--quantity-kind-ref-id", ref)
    return p and p["parameter_id"]
PR = "A provision or element, present or absent or described by how it is made; it is not one quantity."
NEW = {
 "@lrv": new("lrv", A, "indice de réflexion de la lumière", "Fiche 8, 8.2, page 2 (PDF p. 46)", "B1 = indice de réflexion de la lumière de la couleur pâle", "light reflectance value of a surface", "Share of the light falling on one surface that it reflects.", "lighting", "LRV contrast (TERM-011) compares two surfaces; this is the value of one. A low-reflection surface (TERM-139) is about mirroring and glare, not about how light a colour is.", ["TERM-011", "TERM-139", "TERM-165", "TERM-194", "TERM-161"], ("luminous_reflectance", "Rouge 13 Jaune 71 Bleu 15", 46)),
 "@lantern": new("lantern", A, "lanternes palières", "Fiche 5, 5.2, page 2 (PDF p. 30)", "Les lanternes palières doivent émettre un signal visuel (témoin lumineux) et un signal sonore", "mounting height of a lift arrival signal", "Height above the floor of the light at a lift door that tells that the lift arrives and which way it will go.", "circulation", "Sign mounting height (TERM-187) and mounting height (TERM-099) are those of a panel or characters that are read; this is a lamp that lights up at a lift door. TERM-220 is that the signal is there at all.", ["TERM-187", "TERM-099", "TERM-220", "TERM-014", "TERM-108", "TERM-151"], ("length", "à une hauteur de 1830 mm", 30)),
 "V:canne": new("canne", A, "détectable par la canne blanche", "Glossaire, page 2 (PDF p. 5)", "Détectable par la canne blanche : Pouvant être perçu par une personne ayant une déficience visuelle se déplaçant avec une canne blanche à des fins de détection", "object detectable with a white cane", "Furniture, barriers and other objects in or beside a route can be found with a white cane before a person walks into them.", "wayfinding", "How low an object must reach for that is a height (TERM-243) and how far it stands out a length (TERM-242); this is the demand itself. An edge that can be followed (TERM-217) leads the way; this warns.", ["TERM-243", "TERM-242", "TERM-217", "TERM-010", "TERM-219"], dec=PR),
 "V:perso": new("perso", B, "personnaliser les espaces", "3.3.2 a, p. 38 (PDF p. 39)", "la possibilité d’adapter et de personnaliser les espaces permet, par exemple, d’exprimer son identité", "home that its occupant can make their own", "The person who lives in a home can choose its colours, furniture and arrangement and change them.", "housing", "Adaptable readiness (TERM-071) is building so that a home can be altered for access later; this is making it one's own. Constancy of layout (TERM-152) keeps things as they are.", ["TERM-071", "TERM-152", "TERM-229", "TERM-234", "TERM-235", "TERM-230", "TERM-238"], dec=PR)}
o = obs("univ", OT, "CONCEPTION UNIVERSELLE", "p. 1", "LA CONCEPTION UNIVERSELLE : Une approche de la conception qui vise à créer des environnements utilisables par tous")
if o and r("univ.adj", "adjudicate-term", "--observation-id", o, "--outcome", "NAMES-EXISTING", "--term-id", "TERM-017", "--rationale", "The paper defines the phrase as an approach that makes surroundings usable by all, as far as possible without adaptation: the concept held as TERM-017."): r("univ.alias", "add-alias", "--term-id", "TERM-017", "--observation-id", o, "--alias-type", "SYNONYM", "--attestation", "other_source")
for f, ty, w in ((2618, "BROADER", "'distance' is any distance"), (2621, "BROADER", "the phrase means the flights themselves, not their width"), (2622, "BROADER", "'débutant' only says that something begins"), (2623, "BROADER", "'dimensions' is any size"), (2624, "BROADER", "'surélevés' is raised, of anything"), (2627, "BROADER", "'placed in a line' is said of anything"), (2632, "BROADER", "a synthetic voice may say anything, anywhere"), (2633, "NARROWER", "the sound alone, where the term is the light and the sound together"), (2634, "NARROWER", "uncontracted braille is one kind of braille"), (2635, "BROADER", "'accessible by touch' is said of any information"), (2636, "BROADER", "the phrase is the colour, not the marking"), (2647, "BROADER", "a view outside may show no nature"), (2648, "BROADER", "green spaces, wherever they are"), (2649, "BROADER", "smells, of anything"), (2651, "BROADER", "visual supports for any information"), (2652, "NARROWER", "the size of the rooms, one half of the term"), (2653, "BROADER", "'out of sight' is said of anything"), (2654, "NARROWER", "easy to clean, one half of the term"), (2655, "BROADER", "the footway, whether clear or not"), (2656, "BROADER", "a meeting place, wherever it is"), (2664, "BROADER", "'saillie' is any projection, a stair nosing too"), (2665, "BROADER", "'se prolonger' only says that something goes on")):
    r(f"cell{f}", "correct-cell", "--table", "term_aliases", "--row", f, "--set", "alias_type=" + ty, "--reason", f"Not the same as the term: {w}. Critic, pass 26, finding 547, and quality control.")

# --- the readings that the two new parameters need: the whole text was read again by the quality controller
SHA = hashlib.sha256(open(f"{R}/retrieval-log/{S}/ecf9d5598a07a766-full-text.txt", "rb").read()).hexdigest()
r("scan139", "record-scan", "--ref-id", A, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", SHA, "--method", "full-read", "--notes", "Read whole again by the quality controller of the run, with the marks (minimum, recommended; new, renovation) taken from the position of each letter on the page. The first reading's note says that every figure on a held quantity was recorded; it was not: statements on contrast, glare, a step-free way, rest seats, pictograms, lifts and others had no row and were added.")

# --- figures filed or worded wrongly: withdrawn and written again
for x in range(1210, 1220): again(f"vis{x}", x, "Filed under the height of raised (tactile) characters; section 6.2 of the source is on signs read by sight. Written again under visual character height.", t=15)
for tag, x in (("sig1830", 1195), ("sig2000", 1196)):
    if NEW["@lantern"]: again(tag, x, "Filed under sign mounting height; the source speaks of the light signal at a lift door, which is not a sign that is read. Written again under a parameter of its own.", t=NEW["@lantern"])
r("del18", "delete-connection", "--con-id", "CON-0018", "--reason", "It cited a direction for corridor width that no source states, and a finding since written again; filed anew without it.")
cid = one("select con_id from connections where created_by_session = ? and description like 'An object beside a route%' and retired_at is null", S)
if cid: r("delprot", "delete-connection", "--con-id", cid[0][0], "--reason", "One of its figures was withdrawn and written again; the connection is filed anew on the new row.")
again("prot100", 1142, "The setting called it a minimum criterion; the sheet prints no level beside this sentence, which says 'devraient' (should). Written again.", setting="objects on a wall beside a route; one that stands out further must be detectable with a white cane; the sheet prints no level beside this sentence, which is worded as advice (should)")
W_ = "Said by the source to do harm or fall short, and stored without the mark for it (critic, pass 26, finding 543). Written again with it."
again("toowide", 1127, W_, role="finding", harm="a very wide area of movement, as a place in which a person finds the way", kind="unnamed")
again("anx", 1070, W_, harm="the sensory surroundings of homes that do not suit the person")
again("prog", 1091, W_, harm="programmes for adapting homes by universal design, in Quebec", kind="unnamed")
put("code", A, "TERM-075", "n’est pas suffisant pour aménager des environnements pouvant être fréquentés aisément par les personnes ayant une déficience visuelle", "Le Code de construction du Québec, qui contient des exigences minimales de conception sans obstacles, n’est pas suffisant pour aménager des environnements pouvant être fréquentés aisément par les personnes ayant une déficience visuelle.", HEAD + "Introduction, page 1 (PDF p. 1)", "buildings and public places in Quebec; the code meant is that in force since 7 November 2000 (glossary of the source)", BL, "The Quebec Construction Code, which contains minimum requirements for barrier-free design, is not sufficient for laying out environments that people with a visual impairment can use with ease.", role="finding", harm="Le Code de construction du Québec", kind="standard", stated="named")
W8 = "The source reports a danger or a failure, and the row did not carry the mark for it (quality control's own doubt 4 of 2026-12-24, critic's finding 544). Written again with it."
again("che902", 902, W8, harm="platforms sloping 12 to 18 percent along their length, for an electric wheelchair that turns sharply while going downhill forwards")
again("che1061", 1061, W8, harm="the strength of helpers, for an electric wheelchair of up to 300 kg on platforms sloping more than 6 and up to 18 percent")
for x in range(1093, 1099): again(f"ot{x}", x, "The setting read as if the paper recommends the fitting in all homes; it lists what an occupational therapist's part 'generally includes'. Written again so that it says so.", setting="homes: named in the paper's list of what the occupational therapist's part generally includes, after an assessment of the person and the home; the paper sets no criterion for it and gives no ground")
r("ret1099", "retire-extraction", "--extraction-id", 1099, "--reason", "The sentence says that therapists inform their clients on lighting and colour contrast. It states nothing on contrast between surfaces and names no impairment, so it is no evidence for this parameter.")
for x, v, w in ((1126, ">=", "Illustration 2 on the same page prints 'min. 1200' for the same width (PDF p. 19); the sentence gives the figure without a sign"), (1187, "approx", "The source says 'environ 1070 mm', about 1070 mm")): r(f"cmp{x}", "amend-extraction", "--extraction-id", x, "--field", "comparator", "--value", v, "--reason", w)
for x in (1224, 1225):
    for l in one("select link_id from extraction_lens_links where extraction_id = ? and basis = 'context' and retired_at is null", x): r(f"unlink{l[0]}", "retire-lens-link", "--link-id", l[0], "--reason", "The criterion is written for people with a visual impairment who read the plan by touch; the source does not speak of wheelchairs, and the link rested on the recorder's inference alone.")

# --- amounts of light: one value to a row, the lighting society's apart from the source's own
IL = "TERM-213"; W5 = "One cell held several amounts of light, or two levels. Written again, one value to a row."
for x in (1180, 1181, 1197, 1230, 1231, 1232, 1233): r(f"ret{x}", "retire-extraction", "--extraction-id", x, "--reason", W5)
f46a, f52b = (4, "4.6 Éclairage", 3, 26), Q.f52b
LT = [("st", "d’au moins 200 lux; - de préférence, 400 lux", f46a, "general lighting of a stair", "200", "400", "at least 200 lux; - preferably, 400 lux", "d’au moins 200 lux", "de préférence, 400 lux"),
 ("tr", "d’au moins 300 lux; - de préférence, 600 lux", Q.f46, "directed lighting on the steps of a stair", "300", "600", "at least 300 lux; - preferably, 600 lux", "d’au moins 300 lux", "de préférence, 600 lux"),
 ("lob", "être d’au moins 200 lux; - de préférence, être de 400 lux", f52b, "landing in front of a lift", "200", "400", "be at least 200 lux; - preferably, be 400 lux", "d’au moins 200 lux", "de préférence, être de 400 lux"),
 ("car", "être d’au moins 200 lux; - de préférence, être de 400 lux", Q.f53, "general lighting inside a lift car", "200", "400", "be at least 200 lux; - preferably, be 400 lux", "d’au moins 200 lux", "de préférence, être de 400 lux")]
for k, q, f, s, a, b, en, va, vb in LT:
    put(f"lx.{k}M", A, IL, va, q, sec(f), lv(s, "MM"), BL, en); put(f"lx.{k}R", A, IL, vb, q, sec(f), lv(s, "RR"), BL, en)
ft = (7, "7.2 Types d’éclairage (suite), tableau 1", 3, 42)
TB = [("out", "- Extérieur - chemins d’accès - escaliers et rampes - entrée principale - portes d'entrée 50 100 100 100 100 200 200 200", "- Outdoors - access paths - stairs and ramps - main entrance - entrance doors 50 100 100 100 100 200 200 200", ["paths to a building, outdoors", "stairs and ramps outdoors", "main entrance, outdoors", "entrance doors, outdoors"], [50, 100, 100, 100], [100, 200, 200, 200]),
 ("hall", "sur l'interphone, le kiosque d’information, le panneau indicateur, la signalisation, l’aire d’attente et les équipements (boîte aux lettres, téléphone, distributrices). 100 200 200 400", "on the intercom, the information kiosk, the indicator panel, the signage, the waiting area and the equipment (letter box, telephone, vending machines). 100 200 200 400", ["general lighting of a vestibule or entrance hall", "directed lighting in a vestibule or entrance hall, on intercom, information desk, signs, waiting area and equipment"], [100, 200], [200, 400]),
 ("corr", "sur les portes, la signalisation et les équipements. 100 150 200 300", "on the doors, the signage and the equipment. 100 150 200 300", ["general lighting of corridors", "directed lighting in corridors, on doors, signs and equipment"], [100, 150], [200, 300]),
 ("stair", "- Escaliers - éclairage général - éclairage dirigé : . sur les marches et paliers. 200 300 400 600", "- Stairs - general lighting - directed lighting: . on the steps and landings. 200 300 400 600", ["general lighting of stairs", "directed lighting on the steps and landings of stairs"], [200, 300], [400, 600]),
 ("lift", "éclairage général à l'intérieur de la cabine - éclairage général à l'extérieur de la cabine - éclairage dirigé : . sur les boutons de commande. 200 200 200 400 400 400", "general lighting inside the car - general lighting outside the car - directed lighting: . on the control buttons. 200 200 200 400 400 400", ["general lighting inside a lift car", "general lighting outside a lift car", "directed lighting on the control buttons of a lift"], [200] * 3, [400] * 3),
 ("off", "sur la surface de travail. 300 500 600 1000", "on the work surface. 300 500 600 1000", ["general lighting of an office", "directed lighting on the work surface of an office"], [300, 500], [600, 1000])]
for k, q, en, ss, ies, own in TB:
    for i, s in enumerate(ss):
        put(f"lx.{k}{i}own", A, IL, str(own[i]), q, sec(ft), f"{s}, in lux: the amount that the source suggests for people with a visual impairment; the quoted line of the table holds the other amounts too", BL, en)
        put(f"lx.{k}{i}ies", A, IL, str(ies[i]), q, sec(ft), f"{s}, in lux: the amount of the lighting society's standard (IES), as the source reports it; the source suggests twice as much for people with a visual impairment, so this is not its own criterion", BL, en, role="finding", root="untraced")

# --- statements that had no row
def tgt(t): return NEW[t] if isinstance(t, str) and t in NEW and t[0] == "@" else (NEW[t] if t in NEW else t[2:] if isinstance(t, str) else t)
for tag, t, q, v, f, l, st, en in Q.Q:
    t = tgt(t)
    if t: put("a." + tag, A, t, v or q, q, sec(f), lv(st, l), BL, en, root="untraced" if tag == "carbraille" else "committee_assertion")
for tag, t, v, comp, q, f, l, st, en in Q.N: put("a." + tag, A, t, v, q, sec(f), lv(st, l), BL, en, typ="numerical", unit="mm", comp=comp)
for tag, t, q, v, s, st, icf, needs, en, harm in QB.X:
    t = tgt(t)
    if t: put("b." + tag, B, t, v, q, s, st, AU(icf, needs), en, role="finding", root="participatory_finding", harm=harm)
r("root1092", "amend-extraction", "--extraction-id", 1092, "--field", "root_type", "--value", "untraced", "--reason", "The recommendation cites four other works for this sentence (Brand 2010, Chan 2018, Lowe 2014, Mostafa 2014); it is not what the 42 participants said, and none of the four is held.")
print({k: r.d[k].get("extraction_id") for k in ("toowide", "prot100") if k in r.d}); r.end()
