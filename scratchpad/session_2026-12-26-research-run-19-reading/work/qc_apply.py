"""The adjudicator's corrections of run 19 (findings 943 to 955 and the adjudicator's own). Resumable: qc_ids.json. New row q1 stands in rows_Q.txt (load.py Q REF-01235)."""
import os
os.environ["WHO"] = "Claude, adjudicator of run 19"
from lib import *
from hand import hand
import sqlite3
r = Run("qc_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
A = "Adjudication of run 19, finding {}: "
def g(i, col="setting"): return c.execute(f"select {col} from source_value_extractions where extraction_id=?", (i,)).fetchone()[0]
def cell(key, t, row, col, v, why): r(key, "correct-cell", "--table", t, "--row", row, "--set", f"{col}={v}", "--reason", why)
def am(i, f, v, why): r(f"a{i}{f}", "amend-extraction", "--extraction-id", i, "--field", f, "--value", v, "--reason", why)

# 943: which buildings a rule binds (§ 1-2), and what step-free means (§ 1-3 m), read row by row against both paragraphs.
SMALL = "holiday homes with one home, nor detached one-storey homes of up to 30 m2 (§ 1-2)"
small = [5943, 5980, 5981, 5982, 5983, 5984, 5985, 5986, 6007, 6008, 6009, 6026, 6028, 6029, 6030, 6031, 6032, 6033, 6034, 6059, 6075, 6076, 6528, 6531, 6629, 6631]
farm = [6060, 6061, 6062, 6063, 6064, 6065, 6066, 6067, 6068]
free = [5962, 5967, 5971, 5984, 5995, 6000, 6002, 6017]
for i in sorted({*small, *farm, *free}):
    if f"s{i}" in r.d or c.execute("select retired_at from source_value_extractions where extraction_id=?", (i,)).fetchone()[0]: continue
    s, why = g(i), []
    if i in free: s = s.replace("; no height is given", "") + "; a threshold of up to 25 mm counts as step-free (§ 1-3)"; why.append("the regulation defines step-free in § 1-3 m: up to 25 mm.")
    if i in small: s = s.replace("any stair in", "stairs in").replace("any building in", "buildings in") + "; not " + SMALL; why.append("§ 1-2 (2) d does not list this rule for those homes.")
    if i in farm: s = s.replace("any building in", "buildings in") + "; not farm buildings, " + SMALL; why.append("§ 1-2 (1) d and (2) d do not list this rule for those buildings.")
    cell(f"s{i}", "source_value_extractions", i, "setting", s, A.format(943) + " ".join(why))
def new(key, subj, typ, val, unit, comp, q, setting, sec, cl, en, tx, why, *loc):
    o = r(key, "add-extraction", "--ref-id", "REF-01233", *subj, "--claim-type", typ, "--claimed-value", val, *(["--claimed-unit", unit, "--comparator", comp] if unit else []), "--claim-text", q, "--jurisdiction", "NOR", "--setting", setting, "--extraction-method", "full-read", "--figure-role", "claim", "--root-type", "committee_assertion", "--root-ref-id", "REF-01233", "--measurement-paradigm", "stated_unmeasured", "--device-class", "not_device_scoped", "--source-section", sec, "--locator-scheme", "section", *loc,
          "--identity", "MOB", "--icf", "d465", "--needs", "A-REACH", "--lens-basis", "context", "--lens-basis-text", tx, "--lens-basis-reason", why, "--relation", "none")
    if o: r(key + ".en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", o["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", os.environ["WHO"])
Q = "flate som kan ha terskel eller nivåforskjell på maksimum 25 mm. Terskel eller nivåforskjell mellom 20 mm og 25 mm anses som trinnfri dersom den har en skråskåren kant som ikke er brattere enn 45 grader."
E = "surface that may have a threshold or difference in level of maximum 25 mm. A threshold or difference in level between 20 mm and 25 mm is regarded as step-free if it has a bevelled edge that is not steeper than 45 degrees."
L = ("--loc-section", "§ 1-3", "--loc-clause", "m")
new("n24", ("--parameter-id", 24), "numerical", "25", "mm", "<=", Q, "threshold, wherever the building rules of Norway ask that a place be step-free; from 20 mm up only with a sloped edge no steeper than 45 degrees", "§ 1-3 m, Definisjoner", 0, E, "terskel eller nivåforskjell", "typically concerns wheelchair users", *L)
new("n112", ("--parameter-id", 112), "numerical", "25", "mm", "<=", Q, "difference in level, wherever the building rules of Norway ask that a place be step-free; from 20 mm up only with a sloped edge no steeper than 45 degrees", "§ 1-3 m, Definisjoner", 0, E, "terskel eller nivåforskjell", "typically concerns wheelchair users", *L)
SQ = "er det tilstrekkelig at 20 prosent av boenhetene oppfyller kravene til tilgjengelig boenhet i § 12-7 fjerde ledd, § 12-8 første ledd, § 12-11 tredje ledd og § 12-18 tredje ledd, og utforming av bad og toalett i § 12-9 første ledd"
new("stud", ("--provision-term-id", g(6523, "provision_term_id")), "qualitative", "tilstrekkelig at 20 prosent av boenhetene oppfyller kravene til tilgjengelig boenhet", None, None, SQ, "homes for students in Norway, built by student welfare bodies with a state grant, or bound by a registered duty to be let to students for at least 20 years; exception: a fifth of the homes must be accessible and have the accessible bathroom", "§ 1-2 (6) a, Forskriftens anvendelse på særskilte tiltak", 0,
    "it is sufficient that 20 per cent of the dwelling units meet the requirements for an accessible dwelling unit in § 12-7 fourth paragraph, § 12-8 first paragraph, § 12-11 third paragraph and § 12-18 third paragraph, and for the design of bathroom and toilet in § 12-9 first paragraph", "tilgjengelig boenhet", "The accessible home is the one a wheelchair user can live in", "--loc-section", "§ 1-2", "--loc-subsection", "(6)", "--loc-clause", "a")
if "scan" not in r.d:
    n, _, tail = c.execute("select notes from source_scans where scan_id=239").fetchone()[0].partition(" || "); cut = n.index("By paragraph 1-2")
    cell("scan", "source_scans", 239, "notes", n[:cut] + "Read with it: paragraph 1-2, on what the rules bind, and letter m of paragraph 1-3, which says what step-free means (up to 25 mm). By paragraph 1-2 most of the chapter does not bind detached one-storey homes of up to 30 m2 and holiday homes with one home, nor farm buildings, and it binds temporary buildings only as far as it fits; where a room of a home is changed from additional to main use, the demands of 12-2 and 12-9 fall away (homes applied for before 1 July 2011). The rows name the first two exceptions where they cut a rule. In homes for students built by student welfare bodies with a state grant, or let to students for 20 years, a fifth of the homes must be accessible; visitors must have an accessible toilet on every storey where the building must have a lift. || " + tail, A.format(943) + "farm buildings, temporary buildings, change of use and the definition of step-free were left out.")

# 944: the version read
for ref, t in {"REF-01233": "Text of Lovdata read on 2026-12-26: last amended by FOR-2026-09-11-1792, in force from 1 October 2026.", "REF-01234": "Consolidation read on 2026-12-26: N.S. Reg. 198/2024 as amended to N.S. Reg. 199/2024 (from 1 April 2026), with N.S. Reg. 133/2025, 3/2026 and 78/2026. It is unofficial. Amendments N.S. Reg. 200/2024 (from 1 April 2027) and 201/2024 (from 1 April 2029) are not in it."}.items():
    r("cn" + ref, "amend-source", "--ref-id", ref, "--field", "code_currency_notes", "--replacement", t, "--reason", A.format(944) + "the version read stood in no column.")
    r("cs" + ref, "amend-source", "--ref-id", ref, "--field", "code_currency_status", "--replacement", "VERIFIED-CURRENT", "--reason", A.format(944) + "the page read is the text in force on 2026-12-26 by its own head.")
r("g423", "amend-gap", "--gap-id", "GAP-423", "--append-note", "When this gap was closed the version read was still in no column. It now stands with REF-01233 (last amended by FOR-2026-09-11-1792, in force from 1 October 2026). The older entries for the same regulation, REF-01012 and REF-01083, still name none.")
r("g1057", "amend-gap", "--gap-id", "GAP-1057", "--append-note", "Paragraph 1-2 was read after all: its exceptions stand in the rows they cut, and the rule for student homes has a row. Paragraph 1-3 m says what step-free means, a threshold or difference in level of up to 25 mm; it is recorded too. It holds for every paragraph that asks for a step-free place, also those held as REF-01083. Still unread: the guide and chapter 8. The version read is not named with REF-01012 and REF-01083.")
# 945
r("g1041", "amend-gap", "--gap-id", "GAP-1041", "--append-note", "The Norwegian building regulation has the same trouble. It asks for a luminance contrast of 0.8 or 0.4 on a scale of 0 to 1 and does not say by which formula. Of its nine demands, six stand in words (extractions 6019, 6042, 6048, 6052, 6069 and 6076, REF-01233) and three as numbers with a unit the registry lacks (420, 421 and 423, REF-01083). Whoever sorts by number sees only the three.")

# 946: the word for the writer names the writer, not the group each statement concerns
if "relinked" not in r.d:
    WHY = {i: ("rullestolbruker", "The writer, who uses a wheelchair, speaks of the rails at accessible toilets; such a rail holds a person who stands up or moves over") for i in (6088, 6089, 6090, 6091, 6092, 6093, 6094, 6095, 6096, 6097, 6101, 6102, 6103, 6105, 6109, 6111, 6536, 6537, 6538, 6541, 6543, 6544, 6546, 6547, 6623)}
    WHY[6127] = ("setehøyden på vannklosettet", "The height of the seat decides whether a person can move over from a wheelchair or stand up")
    for i, (tx, why) in WHY.items():
        for l, a, b, n, t in c.execute("select link_id,identity_code,icf_code,needs_code,basis||'/'||basis_text from v_live_lens_links where extraction_id=?", (i,)).fetchall():
            if t != ("context/nedfellbare armstøtter" if i == 6127 else "named_in_text/rullestolbruker"): continue
            if r(f"lx{l}", "retire-lens-link", "--link-id", l, "--reason", A.format(946) + ("the words are on the armrests, not on the seat's height." if i == 6127 else "the word says who writes; that the statement concerns this group is a judgment.")) is not None:
                r(f"ln{i}{a or b or n}", "add-lens-link", "--extraction-id", i, *(("--identity", a) if a else ("--icf", b) if b else ("--needs", n)), "--basis", "context", "--basis-text", tx, "--basis-reason", why)
    if not r.fails: r.d["relinked"] = {}
for i in (6090, 6091, 6092, 6094, 6095, 6097, 6125, 6127, 6623):
    if g(i, "extraction_status") == "verified": am(i, "extraction_status", "preliminary", A.format("946 and 948") + "cells that a reader had checked were changed; it is to be read again.")

# 947
r("conf", "update-conflict", "--conflict-id", "CONF-0010", "--evidence", "REF-01235, the equality tribunal's decision in case 41/2012. For rails on the toilet: the hospital fixed them there so that staff who help can get round (extraction 6126). It set the toilets away from the walls for the same reason, so that no rail can be fixed to a wall (6556, 6557). Against them: the patient, who herself needs a strong assistant (6120), says that these rails are too low (6119), come loose (6551), tip up (6552) and, when folded up, are in the way of the helper (6550). Rails on the wall are safer, she says (6123). The wheelchair user who sends the case in asks for rails on the wall 80 cm high, or for adjustable ones (6089, 6090, 6093). Both sides thus speak for people who are helped. The tribunal found no breach of the law, but saw little purpose in toilets that meet the rules and do not work (6134). No trial is named on either side. The conflict is about where the rails are fixed and how firm they are; it stands under their height because no closer measure is held.")
hand("qc19-no-verb-conflict-domain", "conflicts", "conflict_id", "CONF-0010", "domain", "Support rails at a toilet: fixed to the toilet itself, away from the walls, so that staff can help from both sides; or fixed to the wall, for a firmer and higher hold", "Finding 947: the old words gave the need for help to one side only and named the sides in the wrong order. Solution: a verb that rewrites a conflict's domain.")

# 948: one origin to a row; the other three guides are held in rows of their own or named in the setting
O = "The sentence names four guides at once (it prints the standard as NS 1001-1:2009). "
for i, echo, s in ((6094, "NS 11001-1:2009", "toilet; what the Norwegian standard NS 11001-1:2009 asks for, as the submission reports it, which says the same of Byggforsk 879.201, the guide of the association of disabled people and the old guide to the rules of 1997"),
                   (6095, "NS 11001-1:2009", "toilet; what the Norwegian standard NS 11001-1:2009 asks for, as the submission reports it, which says the same of Byggforsk 879.201, the guide of the association of disabled people and the old guide to the rules of 1997; measured from the centre of one rail to the centre of the other"),
                   (6096, "Norges Handikapforbund", "toilet; what the guide of the Norwegian association of disabled people asks for, as the submission reports it, which says the same of the standard NS 11001-1:2009, Byggforsk 879.201 and the old guide to the rules of 1997")):
    am(i, "echo_of", echo, A.format(948) + O + "One origin stands here; the figures of the others have rows of their own where the tribunal or the patient quotes them.")
    cell(f"s{i}", "source_value_extractions", i, "setting", s, A.format(948) + "says whose recommendation the row holds.")
am(6125, "root_type", "committee_assertion", A.format(948) + "a recommendation of an association, like its siblings.")

# 949
r("grey", "amend-source", "--ref-id", "REF-01235", "--field", "grey_reason", "--replacement", "A submission by one wheelchair user who gives no name; nobody outside reviewed it. A decision of the Norwegian equality tribunal of 22 February 2013 (case 41/2012) is attached to it and is read here from that copy.", "--reason", A.format(949) + "the old words said that the writer gave a name.")
for i, s in ((6134, "accessible toilets of a hospital in Norway that met the building rules of 2010; the tribunal's own words of 2013; it found no breach of the law"), (6556, "toilets of a hospital in Norway, set away from the walls; what the tribunal found in 2013"), (6557, "toilets of a hospital in Norway, set away from the walls; what the tribunal found in 2013")):
    cell(f"s{i}", "source_value_extractions", i, "setting", s, A.format(949) + "the words are the tribunal's, of 2013, not the writer's of 2017.")
for k in ("MOB", "TALL", "BAR"):
    hand("qc19-no-verb-study-population", "evidence_population_match", "match_id", f"session_2026-12-26-resea-REF-01235-{k}", "study_population", "A wheelchair user with long experience, who gives no name; the attached case is of one patient of a hospital who needs an assistant.", "Finding 949: 'in their own name' says the opposite of what the page shows. Solution: let correct-cell reach study_population.")
r("gtrib", "add-gap", "--category", "EG", "--priority", "P2", "--section", "accessible-bathroom-and-grab-bar", "--parameter", 87, "--jurisdiction", "NOR", "--language", "NO", "--description", "The decision of the Norwegian equality tribunal in case 41/2012 of 22 February 2013, on the rails at a hospital's toilets, is held only as an attachment to a wheelchair user's submission of 2017 (REF-01235). Its rows therefore carry that submission's year and grade; only their place and setting say whose words they are. It should be fetched from the tribunal and filed as a source of its own, and the rows of its PDF pages 5 to 10 moved to it.", *(["--distinct-from", "GAP-1056"]))

# 951, 952
cell("al3558", "term_aliases", 3558, "alias_type", "NARROWER", A.format(951) + "the word names only the landing between two flights.")
cell("al3548", "term_aliases", 3548, "alias_type", "BROADER", A.format(951) + "the word names the strip; the term is its width or length.")
r("t179", "amend-term", "--term-id", "TERM-179", "--field", "definition", "--replacement", "Distance between the two support rails on either side of a toilet or urinal: clear of the rails, unless the row says that it is measured from centre to centre or that the source does not say how.", "--reason", A.format(952) + "four Norwegian rows are measured from centre to centre and say so; that is more than the clear distance by the thickness of one rail.")
# 954
cell("c522", "search_candidates", 522, "locator_status", "RESOLVED", A.format(954) + "the file was fetched from this address on 2026-12-26 (manifest.jsonl, status 200).")
# translations reviewed by the adjudicator
for t in (3996, 3997, 3999, 4001): r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", os.environ["WHO"], "--reason", "Read against the Norwegian; it says what the original says.")
json.dump(r.d, open(r.p, "w"), ensure_ascii=False, indent=0)
r.end()
