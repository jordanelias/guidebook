"""Door width, step 2. The parameter for the door itself; readings; rows added, moved and mended. Every judged cell stands here as its reader wrote it. Resumable: d2_ids.json."""
from lib import *
import glob
r = Run("d2_ids"); D = "session_2026-12-06-ccr-806a116d-ef0v1t"
def sha(ref, part):
    for m in glob.glob(R + "/retrieval-log/*/manifest.jsonl"):
        for l in open(m):
            j = json.loads(l)
            if ref in l and part in (j.get("artefact") or ""): return j["sha256"]
    raise SystemExit(ref + part)
r("obsloc", "correct-cell", "--table", "observed_terms", "--row", json.load(open(W + "/d1_ids.json"))["obs"]["observation_id"], "--set", "locator=PDF p. 91, minimally accessible dwelling, doors and doorways", "--reason", "The page was given wrongly when the phrase was recorded")
T = json.load(open(W + "/d1_ids.json"))["term"]["term_id"]
r("par", "add-parameter", "--term-id", T, "--quantity-kind", "length", "--quantity-kind-quote", "avoir un vantail d’au moins 920 mm de largeur", "--quantity-kind-source-url", "https://santemonteregie.qc.ca/sites/default/files/2022/04/amenagements_interieurs.pdf", "--quantity-kind-source-page", "15", "--quantity-kind-ref-id", "REF-01139",
  "--notes", "Kept apart from door width (parameter 9), which is the clear opening: a door of 90 cm leaves 83 cm to pass (REF-01147), so the two cannot stand on one scale.")
P = r.d["par"]["parameter_id"]
def scan(k, ref, part, p, note): r(k, "record-scan", "--ref-id", ref, "--mode", "targeted", "--target-parameter-id", p, "--text-scope", "full", "--file-sha256", sha(ref, part), "--method", "pre-screen", "--notes", note)
sw = "The whole text was searched for every word for door and leaf, and each passage found was read. "
for ref, part in (("REF-01139", "ecf9d5598a07a766-full"), ("REF-01156", "00950201a9d5d0aa-full"), ("REF-00468", "e664fb2f8174f4f8-full"), ("REF-01147", "623448d55bcdd3e3-full")): scan("sL" + ref, ref, part, P, sw + "Kept: the figures that give the door and not the opening.")
for ref, part in (("REF-00078", "24f77d710a544202-full"), ("REF-01044", "8e33d2b52fe52f9c-full"), ("REF-01045", "ad2a527970a1d594-full"), ("REF-01047", "9b9c05035cf7188e-full"), ("REF-01048", "4317a2db52ed0775-full")): scan("s9" + ref, ref, part, 9, sw + "Words searched: porte, passage (French); dörr (Swedish); 門 (Chinese).")
def add(k, ref, p, val, unit, cmp, q, setting, place, lens, basis, btext, breason=None, role="claim", root=None, echo=None, loc=None, conn=None, aw=None, par="stated_unmeasured", dc="not_device_scoped", rt="committee_assertion", en=None, ju=None):
    a = ["add-extraction", "--ref-id", ref, "--parameter-id", p, "--claim-type", "numerical", "--claimed-value", val, "--claimed-unit", unit, "--claim-text", q, "--setting", setting, "--extraction-method", "full-read", "--figure-role", role, "--root-type", rt, "--measurement-paradigm", par, "--device-class", dc, "--source-section", place, "--relation", "none"]
    if cmp: a += ["--comparator", cmp]
    if aw: a += ["--value-as-written", aw]
    if root != "": a += ["--root-ref-id", root or ref]
    if echo: a += ["--echo-of", echo]
    if ju: a += ["--jurisdiction", ju]
    if loc: a += ["--locator-scheme", "section", *loc]
    for f, v in lens: a += [f, v]
    a += ["--lens-basis", basis, "--lens-basis-text", btext]
    if breason: a += ["--lens-basis-reason", breason]
    if conn: a += ["--lens-connection-ref", conn]
    o = r(k, *a)
    if o and en: r(k + ".en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", o["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
M = [("--identity", "MOB"), ("--icf", "d465"), ("--needs", "A-REACH")]; B = [("--identity", "BLIND"), ("--icf", "b210"), ("--icf", "d460"), ("--needs", "A-NOSIGHT")]
H = "En-tête: Critères d’accessibilité répondant aux besoins des personnes ayant une déficience visuelle; "
bl = ("heading", "personnes ayant une déficience visuelle")
why = "Withdrawn from door width, which is the clear opening: the source gives the width of the door itself. Written again under the width of the door itself (parameter %s) by value session 1." % P
for old in (1106, 1107, 1117, 1132, 1805): r(f"ret{old}", "retire-extraction", "--extraction-id", old, "--reason", why)
nc = "; the document gives the width of the door, not the opening left when it stands open"
add("L1", "REF-01139", P, 920, "mm", ">=", "avoir une largeur d’au moins 920 mm", "entrance door of a building; minimum criterion, new buildings and renovation" + nc, H + "Fiche 2, 2.2 Porte d’entrée, page 1 (PDF p. 14)", B, *bl, en="have a width of at least 920 mm")
add("L2", "REF-01139", P, 1200, "mm", "=", "de préférence, lorsqu’il s’agit de portes coulissantes, avoir une largeur de1200 mm", "sliding entrance doors of a building; recommended criterion, new buildings and renovation" + nc, H + "Fiche 2, 2.2 Porte d’entrée, page 1 (PDF p. 14)", B, *bl, en="preferably, in the case of sliding doors, have a width of 1200 mm")
add("L3", "REF-01139", P, 920, "mm", ">=", "avoir un vantail d’au moins 920 mm de largeur", "one leaf of a two-leaf entrance door; minimum criterion in new buildings, recommended in renovation" + nc, H + "Fiche 2, 2.2 Porte d’entrée (suite), page 2 (PDF p. 15)", B, *bl, en="have one leaf at least 920 mm wide")
add("L4", "REF-01139", P, 860, "mm", ">=", "La porte doit avoir une largeur d’au moins 860 mm.", "doors inside a building; minimum criterion, new buildings and renovation" + nc, H + "Fiche 3, 3.2 Porte, page 2 (PDF p. 20)", B, *bl, en="The door must have a width of at least 860 mm.")
add("L5", "REF-01156", P, "0.9", "m", "=", "0,9 m", "door of a toilet in a building for the public or a workplace, in the association's drawings, where the measure spans the door in its frame; the drawing does not say whether the clear opening is meant", "3 Toalett - gode løsninger, p. 4 (PDF p. 4)", M, "named_in_text", "medlemmer i Norges Handikapforbund som bruker manuelle og elektriske rullestoler", aw="0,9 m", en="0.9 m")
wm = ("study_participants", "wheeled mobility device")
add("L6", "REF-00468", P, 91, "cm", "=", "This would also be small enough to allow a 91 cm (36 in.) door leaf, a size that is already used extensively for accessibility and fire safety.", "door leaf that a clear opening of 860 mm, which the authors would adopt, still allows", "4.3.9, PDF p. 114 (report p. 110)", M, *wm, role="finding", rt="untraced", root="")
add("L7", "REF-00468", P, 90, "cm", "=", "For example, a 90 cm door is slightly smaller than a 91 cm door but is standard elsewhere in the world and would accommodate our entire sample.", "door for wheelchair and scooter users, as an example of a metric size; the report's own table gives a widest device with its user of 1008 mm (95 percent of the sample are no wider than 818 mm), which no door of 90 cm lets through", "4.3.9, PDF p. 114 (report p. 110)", M, *wm, role="finding", rt="measurement_primary", par="field_observation", dc="mixed")
hf = ("heading", "personne à mobilité réduite")
add("L8", "REF-01147", P, 90, "cm", ">=", "la norme handicapé pour une porte d'entrée précise une largeur minimum de 90 cm pour un passage de 83 cm lorsque le vantail est ouvert à 90%", "entrance door of a house, as the memento gives the French standard; it leaves a passage of 83 cm", "Titre: Construction Maison Individuelle pour personne à mobilité réduite; 3. Au niveau de l’habitation, p. 6 (PDF p. 6)", M, *hf, role="finding", root="REF-01037", echo="la norme handicapé", en="the disability standard for an entrance door specifies a minimum width of 90 cm for a passage of 83 cm when the leaf is open at 90 % [so printed; the angle of 90 degrees is meant]")
add("L9", "REF-01147", P, 90, "cm", "=", "Les portes intérieures doivent avoir au minimum 83 cm de passage utile pour une dimension de 90 cm.", "doors inside a house; it leaves a passage of at least 83 cm", "Titre: Construction Maison Individuelle pour personne à mobilité réduite; 4. Les portes, p. 9 (PDF p. 9)", M, *hf, root="REF-01037", en="Inner doors must have at least 83 cm of clear passage for a size of 90 cm.")
# clear width: what the six codes say and no row held
ty = "typically concerns wheelchair users: a door must let the chair through"
add("N1", "REF-01047", 9, 900, "mm", ">=", "Hissens dörröppning rekommenderas vara minst 900 mm bred för att det ska vara lättare för användare av rullstolar och hjulförsedda gånghjälpmedel att passera.", "door opening of a lift in a block of flats; recommended by the guide, not required", "2.7.2, PDF p. 23", M, "named_in_text", "användare av rullstolar och hjulförsedda gånghjälpmedel", loc=["--loc-section", "2.7.2"], en="The door opening of the lift is recommended to be at least 900 mm wide, so that it is easier for users of wheelchairs and wheeled walking aids to pass.")
lift = ("named_in_text", "personnes à mobilité réduite")
add("N2", "REF-01044", 9, "0.90", "m", ">=", "avoir au minimum 0,90 m de largeur de passage libre", "landing doors of a lift adapted to people with reduced mobility", "RRU Titre IV, art. 11 § 2 (PDF p. 13)", M, *lift, loc=["--loc-section", "Article 11", "--loc-paragraph", "§ 2"], aw="0,90 m", en="have at least 0.90 m of clear passage width")
# N3, the 0.85 m of RRU Titre IV art. 13 (a misprint, "0, 85 m", that add-extraction cannot read), waits in a gap
add("N4", "REF-01046", 9, 85, "cm", ">=", "s’il faut franchir une porte pour atteindre l’appareil, elle laisse un libre passage de 85 centimètres minimum", "door to pass to reach the one public telephone or dispenser that must be usable", "RGB art. 415/9, 2° (PDF p. 5)", M, "context", "libre passage", ty, loc=["--loc-section", "Article 415/9", "--loc-paragraph", "2°"], conn="REF-00468", en="if a door must be passed to reach the device, it leaves a clear passage of at least 85 centimetres")
tw = "淨寬度"
add("N5", "REF-01045", 9, 90, "cm", ">=", "昇降機門淨寬度不得小於90公分", "door of an accessible lift; in homes and blocks of flats (use group H-2) 80 cm", "無障礙設施設計規範 406.1 (PDF p. 40)", M, "context", tw, ty, loc=["--loc-section", "406.1"], conn="REF-00468", aw="90公分", en="the clear width of the lift door must not be less than 90 cm")
add("N6", "REF-01045", 9, 80, "cm", ">=", "但建築物使用類組為H-2組住宅、集合住宅之昇降機門淨寬度不得小於80公分", "door of an accessible lift in homes and blocks of flats (use group H-2)", "無障礙設施設計規範 406.1 (PDF p. 41)", M, "context", tw, ty, loc=["--loc-section", "406.1"], conn="REF-00468", aw="80公分", en="but in buildings of use group H-2, homes and blocks of flats, the clear width of the lift door must not be less than 80 cm")
add("N7", "REF-01045", 9, 80, "cm", ">=", "504.2 門：應採用橫向拉門，出入口淨寬不得小於80公分", "sliding door of an accessible toilet and washroom", "無障礙設施設計規範 504.2 (PDF p. 47)", M, "context", "出入口淨寬", ty, loc=["--loc-section", "504.2"], conn="REF-00468", aw="80公分", en="504.2 Door: a sliding door is to be used, and the clear width of the entrance must not be less than 80 cm")
add("N8", "REF-01045", 9, 80, "cm", ">=", "604 門：應採用橫向拉門，出入口淨寬不得小於80公分", "sliding door of an accessible bathroom", "無障礙設施設計規範 604 (PDF p. 58)", M, "context", "出入口淨寬", ty, loc=["--loc-section", "604"], conn="REF-00468", aw="80公分", en="604 Door: a sliding door is to be used, and the clear width of the entrance must not be less than 80 cm")
add("N9", "REF-01048", 9, 850, "mm", ">=", "il est recommandé d’en installer un et d’avoir une ouverture libre d’au moins 850 mm pour la porte d’entrée à la salle de toilettes universelle comme pour celle exigée pour la cabine de W.-C.", "door of a universal toilet room and of the toilet stall that must be accessible; good practice recommended by the guide, above the 800 mm of the code", "Guide RBQ 2022, 3.8.3.12, Bonnes pratiques", M, "context", "ouverture libre", ty, loc=["--loc-section", "3.8.3.12"], conn="REF-00468", en="it is recommended to install one and to have a clear opening of at least 850 mm for the entrance door of the universal toilet room, as for the door required for the toilet stall")
# mended
r("cmp5412", "amend-extraction", "--extraction-id", 5412, "--field", "comparator", "--value", ">=", "--reason", "The handbook says that this width 'is needed': less does not serve, more does. It was recorded as an exact figure.")
def cell(k, i, reason, **kv): r(k, "correct-cell", "--table", "source_value_extractions", "--row", i, *[y for c, v in kv.items() for y in ("--set", f"{c}={v}")], "--reason", reason)
rd = "The clause was read again with its opening and its exceptions"
cell("c267", 267, rd, setting="at least one entrance door of a building in Brussels that must be accessible, and emergency exits; of a double door, one leaf alone")
cell("c268", 268, rd, setting="doors inside a building in Brussels that must be accessible, new or altered; of a double door, one leaf alone; service rooms closed to the public are excepted in an existing building")
cell("c271", 271, rd, setting="doors in the parts of a building open to the public, Switzerland; where there are many like rooms (toilets, showers, changing cubicles) for one part in five of the doors; the interpretation says 'width of the doors' and not whether the clear opening is meant; doors of 0.60 m are named as too narrow")
cell("c273", 273, rd, setting="hinged door inside a building; the measure is between the door frames, so what the open leaf takes is not deducted")
cell("c290", 290, rd, setting="all doors, outside and inside, of rooms in a building that must be accessible, Wallonia; the door of a lift is wider (art. 415/5)")
cell("c296", 296, rd, setting="doors and openings on connecting routes inside buildings, doors from the stairwell to homes, and doors to accessible toilets; the opening is measured at the leaf of the opened door; outside doors are ruled elsewhere")
cell("c297", 297, rd, setting="doors to rooms in buildings other than blocks of flats, to the living rooms of homes and to what residents need; in detached houses the entrance storey only; the opening is measured at the leaf of the opened door")
cell("c307", 307, rd, setting="automatic sliding door of a lift or platform lift, where there is one")
cell("c316", 316, rd, setting="every doorway on a barrier-free path of travel, hinged or sliding, door open; the guide gives the building code's words")
cell("c341", 341, rd, setting="doorways in a home on the way to at least one bathroom, hinged or sliding, door open; the guide gives the building code's words")
for i, e in ((271, "SIA 500:2009, chiffre 3.3.1.1"), (296, "Tillgänglighetsförordningen, 4 § 1 mom."), (297, "Tillgänglighetsförordningen, 4 § 2 mom."), (316, "Code de construction du Québec, 3.8.3.6. 2)"), (341, "Code de construction du Québec, 3.8.3.6. 3)")):
    r(f"e{i}", "amend-extraction", "--extraction-id", i, "--field", "echo_of", "--value", e, "--reason", "The guide or interpretation states the rule of the work it explains")
    r(f"t{i}", "amend-extraction", "--extraction-id", i, "--field", "root_type", "--value", "committee_assertion", "--reason", "The figure is a rule's")
for i, ref in ((267, "REF-01044"), (268, "REF-01044"), (273, "REF-01045"), (279, "REF-01045"), (290, "REF-01046"), (307, "REF-01046")):
    r(f"t{i}", "amend-extraction", "--extraction-id", i, "--field", "root_type", "--value", "committee_assertion", "--reason", "The figure is the rule's own")
    r(f"o{i}", "amend-extraction", "--extraction-id", i, "--field", "root_ref_id", "--value", ref, "--reason", "The figure is the rule's own")
for i in (267, 268, 271, 273, 279, 290, 296, 297, 307, 316, 341):
    for f, v in (("measurement_paradigm", "stated_unmeasured"), ("device_class", "not_device_scoped")): r(f"m{i}{f}", "amend-extraction", "--extraction-id", i, "--field", f, "--value", v, "--reason", "The source states the figure and measures nothing")
r("bar271", "add-lens-link", "--extraction-id", 271, "--identity", "BAR", "--basis", "named_in_text", "--basis-text", "obèses")
for f, v in M: r("k2205" + v, "add-lens-link", "--extraction-id", 2205, f, v, "--basis", "named_in_text", "--basis-text", "sittande i rullstol")
for f, v in M: r("k5712" + v, "add-lens-link", "--extraction-id", 5712, f, v, "--basis", "named_in_text", "--basis-text", "someone in a wheelchair")
import sqlite3; c = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"])
for i, en in ((267, "passage of at least 0.95 m"), (268, "but with a clear passage of at least 0.85 m"), (271, "doors of a minimum width of 0.80 m in spaces open to the public"), (273, "the distance between the door frames must not be less than 90 cm"), (279, "besides, the clear width of sliding and folding doors once opened must not be less than 80 cm"), (290, "All outer and inner doors of the premises give a clear passage of at least 85 centimetres."), (296, "must be at least 850 millimetres"), (297, "must be at least 800 millimetres"), (307, "the door, if there is one, automatic and sliding, gives a clear passage of at least 90 centimetres"), (316, "a clear width of at least 800 mm when the door is open"), (341, "must have a clear width of at least 800 mm when the doors are open")):
    t = c.execute("select translation_id from translations where source_table='source_value_extractions' and source_row_key=? and superseded_by_translation_id is null", (str(i),)).fetchone()[0]
    r(f"tr{i}", "record-translation", "--translation-id", t, "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
r.end(); print("parameter", P)
