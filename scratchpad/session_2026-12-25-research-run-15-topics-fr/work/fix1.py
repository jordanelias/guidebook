"""Takes the second readers' corrections: settings word for word from read_*_out.json; misfiled rows withdrawn (written anew in rows_b, rows_w, rows_f); roles, a comparator, echoes, links, English texts. Resumable: fix1_ids.json."""
import sqlite3
from lib import *
from load_rows import G
r = Run("fix1_ids"); rows_ = json.load(open(W + "/row_ids.json")); g = lambda k: rows_[k]["extraction_id"]
db = lambda q, *a: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute(q, a).fetchall()
OUT = {4727: ("the words are about too great a cross slope, not the surface.", "b.xslh"), 4785: ("a raised crossing is no alternative beside a stair.", "b.rai"), 4792: ("the passage is about crossing where there is no marked crossing.", "b.unr"), 4849: ("the source does not say that the height of the backrest is measured above the seat; the measure is named in a gap.", None),
 4848: ("the quote is cut to the height of the seat, the only measure it can hold.", "b.bnh"), 4852: ("a barrier across an outdoor path had no term of its own.", "b.bar"), 4853: ("filed under a reflectance value by a slip of the number; it is the height of a low bar.", "b.barl"), 4866: ("filed under a reflectance value by a slip of the number; it is the height of the lower bar.", "b.rwb"), 4877: ("the passage is on places outdoors, not on where a room lies.", "b.nse"),
 4951: ("the quote broke off in the middle of a line and said the opposite of the source.", "w.fnt"), 4955: ("the zone is that of safety signs, not a free height.", "w.saf"), 4979: ("the clause is on the tread that overhangs the riser.", "f.ovh"), 4991: ("the passage is on the risers, not on the nosings.", "f.crm")}
for i, (why, new) in OUT.items(): r(f"out {i}", "retire-extraction", "--extraction-id", i, "--reason", f"Second reader: {why}" + (f" Written anew as {g(new)}." if new else ""))
def en(i, t):
    if f"en{i}" in r.d: return
    old = db("select translation_id from translations where source_table='source_value_extractions' and source_column='claim_text' and source_row_key=? and superseded_by_translation_id is null", str(i))[0][0]
    r(f"en{i}", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", i, "--target-language", "EN", "--stage", "judgment", "--text", t, "--supersedes", old, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
for p in "ABCDEF":
    for x in json.load(open(f"{W}/read_{p}_out.json"))["rows"]:
        for f in x.get("faults") or []:
            i, fd, why = x["id"], f["field"], f"Second reader (read_{p}_out.json): " + f["problem"][:300]
            if i in OUT: continue
            if fd == "setting": r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + f["correct"], "--reason", why)
            elif fd == "english": en(i, f["correct"])
            elif fd == "where": r(f"w{i}", "amend-extraction", "--extraction-id", i, "--field", "source_section", "--value", f["correct"], "--reason", why)
            elif fd == "role": r(f"r{i}", "amend-extraction", "--extraction-id", i, "--field", "figure_role", "--value", f["correct"], "--reason", why)
            elif fd == "comparator": r(f"c{i}", "amend-extraction", "--extraction-id", i, "--field", "comparator", "--value", f["correct"], "--reason", why)
            elif fd not in ("echo_of", "groups"): print("LEFT", i, fd)
AR = "Second reader: "
r("e4840", "amend-extraction", "--extraction-id", 4840, "--field", "echo_of", "--value", "Bekendtgørelse om anvendelse af vejafmærkning", "--reason", AR + "the width is taken from the order.")
r("x4840", "amend-extraction", "--extraction-id", 4840, "--field", "root_ref_id", "--clear", "--reason", AR + "the root is the order in echo_of.")
for i, ref, y in ((4719, "REF-01072", "the bracket names the standard for the passing places only."), (4986, "REF-01206", "the sheet names no rule for this height.")):
    r(f"e{i}", "amend-extraction", "--extraction-id", i, "--field", "echo_of", "--clear", "--reason", AR + y)
    r(f"x{i}", "amend-extraction", "--extraction-id", i, "--field", "root_ref_id", "--value", ref, "--reason", AR + y)
def drop(i, grp, why):
    codes = [G[grp][0], *G[grp][1], *G[grp][2]]
    for k, a, b, c in db("select link_id, identity_code, icf_code, needs_code from extraction_lens_links where extraction_id=? and retired_at is null", i):
        if (a or b or c) in codes: r(f"rl{k}", "retire-lens-link", "--link-id", k, "--reason", AR + why)
for i, grp, why in ((4808, "RS", "paving to be felt concerns people who are blind or see little."), (4813, "B", "the width of the stair is not tied to people who are blind."), (4814, "P", "the warning field concerns people who are blind or see little."), (4817, "HL", "the upper rail is not the one for people of short stature."), (4868, "W", "the free height of a scaffold does not concern wheelchair users."),
  (4885, "B", "a hearing loop serves people who hear badly."), (4886, "B", "information at wheelchair height concerns wheelchair users."), (4887, "W", "the relief map is named for people with visual impairment."), (4964, "D", "the sentence is on reaching visual information by touch or sound.")): drop(i, grp, why)
lk = {(a or b or c): k for k, a, b, c in db("select link_id, identity_code, icf_code, needs_code from extraction_lens_links where extraction_id=4827 and basis='named_in_text' and retired_at is null")}
for f, code in (("--icf", "d470"), ("--needs", "A-REACH"), ("--identity", "MOB")):
    if code in lk: r("o" + code, "retire-lens-link", "--link-id", lk[code], "--reason", AR + "'handicappede' is disabled people in general and does not name this group.")
    r("n" + code, "add-lens-link", "--extraction-id", 4827, f, code, "--basis", "context", "--basis-text", "anvendeligt for udstigning", "--basis-reason", G["PB"][4])
pi = json.load(open(W + "/post_ids.json"))
def gap(key, a, b, why):
    if "g" + key in r.d: return
    t = db("select description from gaps where gap_id=?", pi[key]["gap_id"])[0][0]; assert a in t, a
    r("g" + key, "correct-cell", "--table", "gaps", "--row", pi[key]["gap_id"], "--set", "description=" + t.replace(a, b), "--reason", why)
gap("g2", "Side slope beyond which a ramp needs a guard: 1:5 in the text, 1:3 in the drawing (3.40). Free room", "Width of a walking zone where few people walk: 1.3 m in section 3.1.1, 1.5 m in checklist 8.2. Free room", "The drawing 3.40 speaks of a wheel guard and not of a guard, so it does not contradict the text; the readers found another contradiction.")
gap("g1", "the gaps between the bars of a path barrier (drawing 3.48); the height and slope of the armrest and backrest of a bench (22 to 30 cm above the seat, 105 to 110 degrees)", "the gaps between the bars of a path barrier and its height (90 to 110 cm; drawing 3.48); the armrest of a bench (22 to 30 cm above the seat) and its backrest (75 to 79 cm high, from where is not said; 105 to 110 degrees); the slope of a stair tread (at most 1:40; drawing 3.41); the strip of at least 60 cm beside a ramp where the ground falls away gently (drawing 3.40); the distance of the post of a bus stop from the kerb (30 or 50 cm); the slope of 100 per mille for the ramp at a side road (3.3.7), since the table of units has no per mille; where a guide line bends by more than 45 degrees a warning field is laid", "Measures the second readers named.")
r.end()
