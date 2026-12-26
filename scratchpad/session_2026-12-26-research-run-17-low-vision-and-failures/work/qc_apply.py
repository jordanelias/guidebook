"""Quality control of run 17: the corrections, through db.py on the scratch database; by hand only where hand() is called. Resumable: qc_ids.json.
Each judged value stands beside its own row here; the reasons for the 64 relations are in qc_relations.txt."""
import sqlite3
from lib import *
from hand import hand
from export import one
assert os.environ["GUIDEBOOK_DB_PATH"].endswith("scratchpad/scratch.db")
r = Run("qc_ids")
C = lambda n: f"Quality control of critic's pass 42, finding {n}: "
db = lambda q, *a: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute(q, a).fetchall()
def cell(key, table, row, why, *sets): r(key, "correct-cell", "--table", table, "--row", row, *[x for s in sets for x in ("--set", s)], "--reason", why)
def amend(key, i, field, val, why): r(key, "amend-extraction", "--extraction-id", i, "--field", field, "--value", val, "--reason", why)
def unread(i):
    if db("select extraction_status from source_value_extractions where extraction_id=?", i)[0][0] == "verified": amend(f"p{i}", i, "extraction_status", "preliminary", "Quality control changed what the last reader had read; another instance is to read it again.")
def issue(k, tool, msg, cmd, held):
    if f'"{k}"' not in open(f"{R}/scratchpad/{S}/issues.jsonl", encoding="utf8").read(): subprocess.run([sys.executable, W + "/issue.py", k, tool, msg, cmd, held], check=True)
SX = "source_value_extractions"

# 880: the relations. Kind and label by verb; `stated` and `quote` have none.
K1 = "correct-cell: a relation's stated and quote"
issue(K1, "scripts/db.py correct-cell", "correct-cell changes to_kind and to_label of extraction_relations, but neither stated nor quote; the loading script of run 17 had written one constant for stated and to_kind on every row (finding 880).", "correct-cell --table extraction_relations --row 727 --set stated=named", "ten relations of run 17 and their quotes")
def rel(i, kind, label, stated, why, quote=None):
    w = C(880) + why
    cell(f"r{i}", "extraction_relations", i, w, f"to_kind={kind}", f"to_label={label}")
    if quote:
        assert quote in db(f"select claim_text from {SX} join extraction_relations on from_extraction_id=extraction_id where relation_id=?", i)[0][0]
        hand(K1, "extraction_relations", "relation_id", i, "quote", quote, w)
    assert stated != "named" or label in db("select quote from extraction_relations where relation_id=?", i)[0][0]
    if f"r{i}" in r.d: hand(K1, "extraction_relations", "relation_id", i, "stated", stated, w)
DR = "Draft Disability (Access to Premises - Buildings) Standards (Australia, 2009)"
rel(699, "own_sample", "light levels in various buildings", "named", "what falls short is the light RNIB measured itself; the CIBSE recommendations are the yardstick, not what is found wanting.", "From our experience of measuring light levels in various buildings, it is apparent that even the basic CIBSE recommendations are seldom implemented")
rel(719, "standard", DR + ", Table D3.1: no access asked for to platforms and raised seating without wheelchair seating", "inferred", "the passage is on this exemption; the sentence quoted does not name it.")
rel(720, "standard", DR + ": exemptions from tactile indicators and luminance contrast", "inferred", "the sentence points back to the exemptions of the draft.")
rel(721, "standard", DR + ": no tactile indicators asked for at swimming pool ramps", "inferred", "one of the draft's exemptions, which the source lists.")
rel(724, "standard", "Draft Premises Standards", "named", "the passage names the draft standards.", "there is currently no requirement in the Draft Premises Standards for there to be an accessible path of pedestrian travel through the carpark, only from an accessible carspace, which is likely to be impossible for a person who is blind or has low vision to find")
rel(725, "standard", DR + ", D4.6 (h): solid arrows", "inferred", "a comment on this clause, which only the heading names.")
rel(726, "standard", DR + ", D4.6 (c): distance of braille from raised letters, not including descenders", "inferred", "a comment on this clause, which only the heading names.")
rel(727, "standard", "Draft Standards", "named", "the passage names the draft standards.", "the current Draft Standards do not provide equal, independent and dignified access to premises for people who are blind or have low vision")
rel(741, "standard", DR + ": limits on tactile indicators and contrast in Class 3 buildings", "inferred", "'this' is the draft's limit on access in these buildings.")
rel(742, "standard", DR + ": exemptions from contrast strips on stair nosings", "inferred", "the sentence points back to the exemptions of the draft.")
rel(744, "standard", DR + ", D3.12: marks asked for on glass on accessways only", "inferred", "'the requirement' is this clause of the draft.")
w = C(880) + "'this size' is the car of 1.4 by 1.1 m of the sentence before, held as extractions 5516 and 5517."
if "rp715" not in r.d:
    r("r715", "correct-cell", "--table", "extraction_relations", "--row", 715, "--clear", "to_kind", "--reason", w)
    if "r715" in r.d: hand(K1, "extraction_relations", "relation_id", 715, "stated", "named", w)
r("rp715", "relate-extraction", "--from", 5518, "--relation", "insufficient", "--to-extraction", 5516, "--repoint")
r("r715b", "relate-extraction", "--from", 5518, "--relation", "insufficient", "--to-extraction", 5517, "--stated", "named", "--quote", "insufficient space for wheelchair users to turn conveniently")

# 881, 882: the scope of the Norwegian rows, in one formula
SC = "of buildings and other works under the regulation, farm buildings included; some small dwellings, holiday homes and lodgings are exempt, and temporary buildings and structures other than buildings are bound only as far as the rule fits (§ 1-2)"
w = C(881) + "the setting left out § 1-2 (4) and (5) and recited others at length; one short formula for the whole of § 1-2."
cell("s5581", SX, 5581, w, f"setting=communication routes {SC}")
cell("s5582", SX, 5582, w, f"setting=communication routes {SC}")
cell("s5652", SX, 5652, w, f"setting=differences of level on communication routes {SC}; they are to be marked as well as lit")
cell("s5653", SX, 5653, w, f"setting=openings in floors on communication routes {SC}; the clause does not say how they are secured")

# 883: the origin of the measures of tactile paving
DFT = "Guidance on the Use of Tactile Paving Surfaces (REF-01070)"
def origin(i, why):
    amend(f"e{i}", i, "echo_of", DFT, C(883) + why); amend(f"o{i}", i, "root_ref_id", "REF-01070", C(883) + why); unread(i)
P29 = "the page sends the reader to this guidance, which has the same measure"
origin(5374, P29 + " (extraction 5086).")
origin(5375, P29 + " (extraction 5085).")
origin(5654, P29 + " (extraction 407).")
origin(5378, "the page before sends the reader to this guidance, whose drawing 30 has the same 5 mm (its text says 5.5: extraction 408).")
P42 = "the drawing on p. 42 is Figure 17 of this guidance (its p. 47), with the same measures"
origin(5602, P42 + " (extraction 5123).")
origin(5603, P42 + " (extraction 5124).")

# 884, 885: the aliases
cell("a158", "term_aliases", 158, C(884) + "luminance contrast is measured in several ways, of which a difference in LRV points is one; the phrase alone is wider than the term.", "alias_type=BROADER")
K2 = "term_aliases: attestation of a held form"
issue(K2, "scripts/db.py add-alias", "The class of attestation defaults to other_source and no verb corrects it on a form already held: add-alias refuses the same occurrence, correct-cell takes alias_type only.", "add-alias --term-id TERM-048 --observation-id 1347 --alias-type SYNONYM --attestation instrument", "five words of the Norwegian building regulation, read in the regulation itself")
w = C(885) + "the word was read in the regulation itself, which is an instrument."
hand(K2, "term_aliases", "form_id", 3493, "attestation", "instrument", w)
hand(K2, "term_aliases", "form_id", 3494, "attestation", "instrument", w)
hand(K2, "term_aliases", "form_id", 3495, "attestation", "instrument", w)
hand(K2, "term_aliases", "form_id", 3496, "attestation", "instrument", w)
hand(K2, "term_aliases", "form_id", 3497, "attestation", "instrument", w)

# 886: the candidates
def cand(i, why, txt): r(f"c{i}", "resolve-candidate", "--candidate-id", i, "--disposition", "PENDING-VERIFICATION", "--redescription", txt, "--why-not-admitted", why)
cand(774, "Not judged yet: the run had reached its limit of sources.", "Opened again by quality control on 2026-12-26: the age of the code it criticises is no reason to set it aside, since its subject is a code that falls short. It says that the access rules of the Ontario code have not been enough for full participation, that keeping to a building code is no defence against a complaint of discrimination, and that in May 2001 the commission asked 29 large restaurant chains and found that they went by the building code alone. TO BE READ WHOLE for design that fails; its limits: 2002, and by its own words no expertise in specific requirements.")
cand(633, "Not read: the publisher asks for payment and no free copy was found on 2026-12-26.", "Not read, so not settled: a title is no ground to set a work aside. By its title it is about a device that guides blind people in a toilet; whether it says what the room must have is not known.")
cell("l774", "search_candidates", 774, C(886) + "opened at this address on 2026-12-26.", "locator_status=RESOLVED")
cell("l617", "search_candidates", 617, C(886) + "read at this address on 2026-12-26 and admitted.", "locator_status=RESOLVED")
cell("l616", "search_candidates", 616, "Quality control, own finding: retrieved at this address on 2026-12-26.", "locator_status=RESOLVED")
cell("l618", "search_candidates", 618, "Quality control, own finding: retrieved at this address on 2026-12-26.", "locator_status=RESOLVED")
cell("l647", "search_candidates", 647, "Quality control, own finding: retrieved at this address on 2026-12-26.", "locator_status=RESOLVED")

# 887: the lift
cell("con73", "connections", "CON-0073", C(887) + "the handbook gives the place of the controls a reason of its own and does not tie it to the size of the car.", "description=In a lift the size of the car and the place of the controls are to be read together. RNIB's handbook asks for a car of at least 1.4 by 1.1 m and says that a wheelchair user has too little space there to turn conveniently. On its next page, and without tying the two together, it asks that the control panel stand at least 400 mm from the front wall, between 900 and 1400 mm high, because a panel close to the corner can be out of reach. That the distance matters all the more to a person who cannot turn is our reading. For smaller cars (1400 by 1000 mm) it says that a mirror at the back may be needed, with its lower edge at 600 mm.")

# the critic's points 9 and 10, which are no finding in the database; own finding on row 5607
r("gap1024", "amend-gap", "--gap-id", "GAP-1024", "--append-note", "P. 6, also in no row: the share of people living with sight loss in Britain by age, around 20 per cent from 65 to 74, 27 per cent from 75 to 84 and 32 per cent from 85, with no source named.")
w = "Quality control, own finding: the passage names two dangers. The row and its quote are about the platform; the shadows that lead people into walls, the graver of the two, now have a row of their own."
cell("s5607", SX, 5607, w, "setting=platform lights with a sharp cut-off")
cell("r729", "extraction_relations", 729, w, "to_label=platform lights with a sharp cut-off")
hand(K1, "extraction_relations", "relation_id", 729, "quote", "can cause travellers with sight loss to ‘see’ an illusory gap between platform and train", w)
sh = r("shadow", "add-extraction", "--ref-id", "REF-01223", "--provision-term-id", "TERM-170", "--claim-type", "qualitative", "--claimed-value", "can cause blind and partially sighted people to walk into walls", "--claim-text", "Shadows that make spaces seem longer than they are can cause blind and partially sighted people to walk into walls.",
  "--jurisdiction", "GBR", "--setting", "shadows that make a space look longer than it is; the passage is on lighting in general", "--extraction-method", "full-read", "--figure-role", "finding", "--root-type", "untraced", "--measurement-paradigm", "stated_unmeasured", "--device-class", "not_device_scoped",
  "--source-section", "General lighting, PDF p. 47", "--locator-scheme", "section", "--loc-section", "General lighting", "--loc-paragraph", "PDF p. 47", "--identity", "BLIND", "--icf", "b210", "--needs", "A-NOSIGHT", "--lens-basis", "named_in_text", "--lens-basis-text", "blind and partially sighted people",
  "--harm-finding", "--relation", "insufficient", "--to-label", "strong shadows", "--to-kind", "unnamed", "--stated", "unnamed", "--quote", "can cause blind and partially sighted people to walk into walls")
mk = json.load(open(W + "/row_ids_Q.json"))["marked"]["extraction_id"]
r.end()
if not r.fails:
    ids = [5374, 5375, 5378, 5440, 5518, 5553, 5554, 5558, 5568, 5575, 5576, 5577, 5581, 5582, 5602, 5603, 5607, 5642, 5643, 5646, 5652, 5653, 5654, mk, sh["extraction_id"]]
    json.dump({"rows": [one(i) for i in ids]}, open(W + "/qc_rows.json", "w"), ensure_ascii=False, indent=0); print("packet", len(ids))
