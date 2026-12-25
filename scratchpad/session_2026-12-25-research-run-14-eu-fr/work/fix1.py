"""Takes the second readers' corrections: settings word for word from read_*_out.json; misfiled rows withdrawn (written anew in rows_q, rows_e, rows_h); links, one comparator, one echo, one English text. Resumable: fix1_ids.json."""
import sqlite3
from lib import *
r = Run("fix1_ids"); rows_ = json.load(open(W + "/row_ids.json")); g = lambda k: rows_[k]["extraction_id"]
db = lambda q, *a: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute(q, a).fetchall()
OUT = {"p.orh": ("The value held one of the two cases of the clause only.", "q.orh2"), "p.lbl": ("Filed under the light that shows the floor; the clause is about the press of a button.", "q.lbl2"), "p.plct": ("The clause is about who can work the control, not about whether a platform lift may be used.", "q.plct2"),
 "d.tkm": ("The demand is that people with any disability can use the machine, not reach alone.", "e.tkm2"), "d.scr": ("The figure is a speed of scrolling, not the time a message stays.", "e.scr2"), "d.chr": ("The formula is of the height of letters, not of the kind of typeface.", "e.chr2"), "d.pal": ("The demand is about the level of the loudspeakers, not about a control of each person's own.", "e.pal2"), "d.ven": ("The passage is on machines that sell goods, not tickets.", "e.ven2"),
 "g.test": ("The passage is on approval by users, not on an expert who checks plans.", "h.usr"), "g.prt": ("The passage is on trials with users, not on an expert who checks plans.", "h.prt2"), "g.dpg": ("The source does not say that the guidance is tactile paving.", "h.dpg2"),
 "g.gln": ("A sentence of the regulation that the guide only reprints; the regulation is held (REF-01192).", None), "g.plf": ("A sentence of the regulation that the guide only reprints; the regulation is held (REF-01192).", None)}
gone = {g(k) for k in OUT}
for k, (why, new) in OUT.items(): r("out " + k, "retire-extraction", "--extraction-id", g(k), "--reason", f"Second reader: {why}" + (f" Written anew as {g(new)}." if new else ""))
for p in "ABCDEF":
    for x in json.load(open(f"{W}/read_{p}_out.json"))["rows"]:
        for f in x.get("faults") or []:
            if f["field"] == "setting" and x["id"] not in gone: r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", f"Second reader (read_{p}_out.json): " + f["problem"][:300])
def drop(i, codes, why):
    for k, a, b, c in db("select link_id, identity_code, icf_code, needs_code from extraction_lens_links where extraction_id=? and retired_at is null", i):
        if (a or b or c) in codes: r(f"rl{k}", "retire-lens-link", "--link-id", k, "--reason", why)
drop(g("p.alm"), ("DEAF", "b230", "A-NOSOUND", "BLIND", "b210", "A-NOSIGHT"), "The alert goes to those who come to help, not to the person in the room (second reader).")
drop(g("p.sgr.2"), ("MOB", "d465", "A-REACH", "LPA", "d445", "A-SIZE"), "The contrast of letters concerns people who see little; sitting and standing belong to the first point of the clause (second reader).")
drop(g("p.lal"), ("d450", "A-STABLE"), "The reason given did not fit an alarm (second reader).")
for k, in db("select link_id from extraction_lens_links where extraction_id=? and retired_at is null", g("p.lal")): r(f"lr{k}", "correct-cell", "--table", "extraction_lens_links", "--row", k, "--set", "basis_reason=Concerns people who cannot leave a lift that has stopped by any other way", "--reason", "The reason given did not fit an alarm (second reader).")
for f, c, b, t, y in (("--identity", "NDV", "context", "clear and intuitive wayfinding systems", "The heading of the passage names people with cognitive or neurodevelopmental disabilities"), ("--needs", "A-STIMULUS", "context", "clear and intuitive wayfinding systems", "The heading of the passage names people with cognitive or neurodevelopmental disabilities")): r("cog" + c, "add-lens-link", "--extraction-id", g("d.cog"), f, c, "--basis", b, "--basis-text", t, "--basis-reason", y)
r("cmp", "amend-extraction", "--extraction-id", g("g.glb"), "--field", "comparator", "--value", ">=", "--reason", "Second reader: 'suffisamment larges (100 mm de hauteur)' names the least height that may count.")
r("ech", "amend-extraction", "--extraction-id", g("d.stt"), "--field", "echo_of", "--value", "CEN/TR 17621:2021", "--reason", "Second reader: footnote 6 says that the demand is in line with this report.")
r("echr", "amend-extraction", "--extraction-id", g("d.stt"), "--field", "root_ref_id", "--clear", "--reason", "The root named by the source is the report in echo_of, not the paper itself.")
i = g("p.scl"); t = db("select translation_id from translations where source_table='source_value_extractions' and source_row_key=? and superseded_by_translation_id is null", str(i))[0][0] if "en" not in r.d else 0
r("en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", i, "--target-language", "EN", "--stage", "judgment", "--text", "In buildings with several floors for students there must be means of access other than the stairs, by lifts and/or ramps;", "--supersedes", t, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
r.end()
