"""Quality control of run 15: the corrections, through db.py on the scratch database. Resumable: qc_ids.json."""
import sqlite3
from lib import *
from export import one
assert os.environ["GUIDEBOOK_DB_PATH"].endswith("scratchpad/g.db")
r = Run("qc_ids"); ES, VO = "REF-01206", "REF-01207"; ORD = "Arrêté du 15 janvier 2007"
C = lambda n: f"Quality control, critic's pass 40, point {n}: "
db = lambda q, *a: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute(q, a).fetchall()
def cell(key, table, row, col, val, why): r(key, "correct-cell", "--table", table, "--row", row, "--set", f"{col}={val}", "--reason", why)
def amend(key, i, field, val, why): r(key, "amend-extraction", "--extraction-id", i, "--field", field, *(["--value", val] if val else ["--clear"]), "--reason", why)
def issue(k, tool, msg, cmd, held):
    if f'"{k}"' not in open(f"{R}/scratchpad/{S}/issues.jsonl", encoding="utf8").read(): subprocess.run([sys.executable, W + "/issue.py", k, tool, msg, cmd, held], check=True)
JO = f"retrieval-log/{S}/8c42a4fd5aad3b9b.pdf"; MIN = f"retrieval-log/{S}/8d8f2cf163d606b4.pdf"

# 1: what the order asks for, and what it does not
for i in (4978, 5050):
    w = C(1) + f"the order as printed in the official journal ({JO}, article 1, 7°) says nothing of slip or overhang at the nosings, nor does the ministry's summary of the amended order of June 2024 ({MIN}, PDF p. 55). The sheet names two texts at its head and does not say from which this line comes."
    amend(f"e{i}", i, "echo_of", None, w); amend(f"t{i}", i, "root_ref_id", ES, w)
    cell(f"s{i}", "source_value_extractions", i, "setting", "nosings of stairs in public ways, in France; from the sheet's summary of the rules, which does not say which rule asks for it", w)
# 4: the height of the handrail is in the order
w = C(4) + f"the order itself has this height, and that of a rail that serves as a guard ({JO}, article 1, 7°); the older edition of the sheet lists it under the order. The confederation asks for it as its own, so it stays its claim with the rule named."
amend("e4986", 4986, "echo_of", ORD, w); amend("t4986", 4986, "root_ref_id", None, w)
cell("s4986", "source_value_extractions", 4986, "setting", "handrails of stairs in public ways, measured upright above the nosings; at the least height required of a guard where the rail is one; the confederation recommends it, and the order of 15 January 2007 asks for the same", w)
for i in (5050, 4986): 
    if db("select extraction_status from source_value_extractions where extraction_id=?", i)[0][0] == "verified": amend(f"p{i}", i, "extraction_status", "preliminary", "Quality control changed cells that the last reader had read; another instance is to read it again.")
cell("sc229", "source_scans", 229, "notes", "Read whole, 5 pages, on 2026-12-25, beside the older edition of the same sheet (2 pages). The figures are the same in both. Two things differ: the older one lists the height of the handrail (0.80 to 1 m) under the order of 2007, this one under what the confederation recommends; and for stairs wider than 4.20 m the older one speaks of an intermediate handrail, this one of at least one double one. The order has the height and the double handrail.", C(4) + "the note said only that the figures are the same.")
r("lead", "add-locator", "--title", "Arrêté du 15 janvier 2007 portant application du décret no 2006-1658 du 21 décembre 2006 relatif aux prescriptions techniques pour l’accessibilité de la voirie et des espaces publics", "--url", "https://www.cantal.gouv.fr/contenu/telechargement/4955/64107/file/arrete_voirie_prescriptions_techniques_150107_cle24219f.pdf", "--pub-year", 2007, "--tier-claimed", 6, "--recovered-from", f"{ES}, PDF p. 1", "--status", "REFERENCE-ONLY", "--notes", "FIRST TO READ for France: the French rule on accessible streets, as first printed in the official journal of 3 February 2007. Retrieved on 2026-12-25; only article 1, 7° (stairs) and annexes 1 and 2 read, to check REF-01206. It has been amended since: the text in force is to be looked for (the site of the official journal refused the request). Its annex 1 gives contrast as a ratio, 70 % or lasting 40 %.")
r("gap", "add-gap", "--category", "EG", "--priority", "P2", "--jurisdiction", "FRA", "--language", "FR", "--section", "jurisdiction-matrix-accessibility-standards", "--description", f"The French order of 15 January 2007 on accessible streets is not a source here. What it asks of stairs is held at second hand, from the sheet of the confederation of blind people ({ES}): eleven rows name it. Its text of 2007 was opened to check them: the widths, riser, tread, marking of 5 cm, handrails and their height of 0.80 to 1 m are in it. The demands that nosings be non-slip and not stand out over the riser are not (extractions 4978, 5050), nor are they in the ministry's summary of the amended order of June 2024; from which rule the sheet takes them is not known. The same summary advises a handrail of at most 0.90 m, a second one lower down for people of short stature, and no nosings that stand out, which no row holds. Also in no row: the sheet's table says that stairs of fewer than three steps around public buildings need no handrail (order of 8 December 2014, REF-01038); and it bars transparent stairs, for which there is no term (named in 4989, on open risers).")

# 2, 5: the Geneva guide
n = db("select notes from evidence_sources where ref_id=?", VO)[0][0]
A, B = "Tier 2 as the guidance of a disability organisation (OD-176).", "of a Geneva association for the good of blind and partially sighted people,"
assert (A in n and B in n) or "n01207" in r.d
r("n01207", "amend-source", "--ref-id", VO, "--field", "notes", "--replacement", n.replace(A, "Tier 2 as a guide published by a body whose own subject is disability, like the guides of RNIB (REF-01092) and of the Nazareth and Louis Braille institute (REF-01139). The association works for blind people; nothing in the guide says that they run it, and it is not to be cited as their own voice. The owner's answers (OD-175, OD-176) name other documents; that they cover a guide like this one is our reading.").replace(B, B[:-1] + ", subtitled 'Aide à la conception d’un environnement visuel' (help in designing a visual environment),"), "--reason", C(2) + "the note gave the grade as if the owner had settled it for this source, and did not say that the association is one for blind people, not shown to be of them.")
cell("isbn", "evidence_sources", VO, "isbn", "978-2-8399-3064-2", C(5) + "printed on pages 66 and 68 of the guide; it stood in the notes only.")
n = db("select notes from evidence_sources where ref_id=?", ES)[0][0]
D = "The figures of the order are recorded as reported, the recommendations as claims."
assert D in n
r("n01206", "amend-source", "--ref-id", ES, "--field", "notes", "--replacement", n.replace(D, D + " It does not say line by line which rule it sums up: two demands on nosings are not in the order (extractions 4978, 5050), and the height of the handrail, which it gives as its own advice, is (4986)."), "--reason", C(1) + "found by reading the order itself.")

# 3: what the French searches listed
cell("g996", "gaps", "GAP-996", "description", "Stairs, ramps and sills in French: five searches on 2026-12-25 listed no review of stair dimensions and no trial of a ramp or sill of a building. On wheelchair users they listed theses, none of them read: most on the force of the hands at the wheel, and one on a powered hand rim tried by 13 users on slopes and cross slopes (candidate 734), which may say what a slope costs in effort. A hospital sheet says that some people with a spinal cord injury find 1:12 hard and use 1:16 or 1:20; it gives no measurement (candidate 741). What else there is: the sheet of the confederation of blind people (REF-01206), a survey of 529 Swiss public stairs, one-page advice of a Canadian foundation and a prescription form. Judged from titles, one search each: thin, not proven absent.", C(3) + "it said that nothing with measures by wheelchair users was listed, while the note on search 563 and candidate 734 name an unread thesis.")

# 8: settings that say more or less than their row
cell("s4987", "source_value_extractions", 4987, "setting", "handrails of stairs in public ways, and protective barriers; the confederation's own demand", C(8) + "the words on contrast belong to row 4988.")
cell("s4989", "source_value_extractions", 4989, "setting", "stairs in public ways; transparent stairs are barred as well as open ones; the confederation's own demand", C(8) + "the heading speaks of open risers only.")
cell("s5053", "source_value_extractions", 5053, "setting", "stairs in public ways and at buildings; long shallow steps; listed among the confederation's demands in the words 'are forbidden', with no rule named", C(8) + "the wording may report a rule, and the row did not say so.")

# 10 and what no row holds
r("s568", "amend-search", "--exec-id", 568, "--append-note", "The guide is called Voir+, not Voir++.")
r("g992", "amend-gap", "--gap-id", "GAP-992", "--append-note", "Also without a figure row: all areas for people on foot are to slope at most 50 per mille along their length, and steeper changes of level are to be taken up by ramps or lifts (checklist 8.2, page 84, worded as a duty); the rows on slope hold the recommended 1:25 of section 3.1.2.")
issue("search-note-not-correctable", "scripts/db.py", "A wrong word in the note on a search can only be followed by a dated remark, not corrected.", "db.py correct-cell --table search_executions --set findings_note=...", "Nothing: the remark on search 568 says it.")
ROWS = [4978, 4986, 4987, 4989, 5050, 5053]
json.dump([one(i) for i in ROWS], open(f"{W}/qc_rows.json", "w"), ensure_ascii=False, indent=0)
json.dump({"rows": [{"id": i, "ok": True} for i in (5029, 5057)]}, open(f"{W}/qc_read_out.json", "w"), ensure_ascii=False)
r.end()
