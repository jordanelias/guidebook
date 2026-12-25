"""Quality control of run 16: the corrections, through db.py on the scratch database. Resumable: qc_ids.json."""
import sqlite3
import load_rows
from lib import *
from quotes import *
from export import one
from hand import hand
assert os.environ["GUIDEBOOK_DB_PATH"].endswith("scratchpad/guidebook.db")
r = Run("qc_ids"); load_rows.r = r
C = lambda n: f"Quality control, critic's pass 41, point {n}: "
O = "Quality control, own finding: "
db = lambda q, *a: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute(q, a).fetchall()
def cell(key, table, row, col, val, why): r(key, "correct-cell", "--table", table, "--row", row, "--set", f"{col}={val}", "--reason", why)
def amend(key, i, field, val, why): r(key, "amend-extraction", "--extraction-id", i, "--field", field, *(["--value", val] if val else ["--clear"]), "--reason", why)
def swap(key, table, pk, row, col, a, b, why):
    if key in r.d: return
    t = db(f"select {col} from {table} where {pk}=?", row)[0][0]; assert t.count(a) == 1, (key, a); cell(key, table, row, col, t.replace(a, b), why)
def issue(k, tool, msg, cmd, held):
    if f'"{k}"' not in open(f"{R}/scratchpad/{S}/issues.jsonl", encoding="utf8").read(): subprocess.run([sys.executable, W + "/issue.py", k, tool, msg, cmd, held], check=True)

# 1: the year of a lead that its source does not print
issue("lead-year-has-no-verb", "scripts/db.py update-locator", "No verb corrects the year or the note of a lead (source_locators): update-locator changes its status only, correct-cell does not take the table.", "update-locator --ref-id REF-01217", "Nothing: a year that no fetched text shows was emptied by hand and logged.")
w = C(1) + "REF-01070 names Inclusive Mobility twice (PDF p. 9 and 82) and gives no year."
hand("lead-year-has-no-verb", "source_locators", "ref_id", "REF-01217", "pub_year", None, w)
hand("lead-year-has-no-verb", "source_locators", "ref_id", "REF-01217", "notes", "Not read. FIRST TO READ for streets and stations in Britain: the wider guidance that the one on tactile paving belongs to. REF-01070 gives no year for it; the year is to be taken from the document.", w)

# 2: figures at second hand
KB = "Kanakri 2014; Kanakri and others 2017 (REF-01221); Black and others 2022 (REF-00589)"
w = C(2) + "the paper gives three works for this sentence (references 26, 33 and 34); all are now named, with our number for the two that have one, so that rows 5278, 5279 and 5282 show one origin."
for i in (5278, 5279, 5282): amend(f"e{i}", i, "echo_of", KB, w)
amend("t5278", 5278, "root_type", "untraced", C(2) + "the paper's words are 'has suggested maintaining': a level that is advised, not one that was measured, and which of the three works advises it is not said.")
cell("s5278", "source_value_extractions", 5278, "setting", "schools: a level suggested by a study of noise and autistic children, as this paper reports it", C(2) + "the setting did not say that the level is a suggestion reported at second hand.")
cell("s5279", "source_value_extractions", 5279, "setting", "schools: in a study of autistic children, as this paper reports it, levels above this went together with aggressive behaviour", C(2) + "the setting did not say that this is reported at second hand.")
for i in (5280, 5281): amend(f"e{i}", i, "echo_of", "Kanakri and others 2017 (REF-01221)", C(2) + "our number for the lead added.")
amend("e5263", 5263, "echo_of", 'Chidiac and Reda 2025, "True" Accessibility Barriers of Heritage Buildings (REF-01220)', C(2) + "our number for the lead added.")

# 3: row 5053 of run 15
amend("e5053", 5053, "echo_of", None, C(3) + "the sheet names no rule for this line, and the clause of the order that uses the same word (as the last reader of run 15 quotes it, article 1, 5°) is about slopes broken by ledges, not stairs. A link that is only inferred does not belong in this cell.")

# 4: the bibliography of the British guidance
r("m1070", "log-mining", "--slug", "protactile-tactile-wayfinding", "--ref", TP, "--direction", "backward", "--notes", "Bibliography of PDF p. 82 read whole, 10 entries. Three are leads: Local Transport Note 1/20 (REF-01216), Inclusive Mobility (REF-01217), Design Standards for Accessible Railway Stations (REF-01218); ISO 23599 of 2019, on tactile walking surface indicators, was a lead already (REF-00306). Not taken up: Manual for Streets (2007) and Manual for Streets 2 (2010), the traffic signs regulations of 2016, the specification for reinstating streets (May 2020), the Equality Act and the public sector duty. The research behind the edition of 1998 and that done for the strategy of 2018 are spoken of in section 1.2 and stand in no entry.")

# 5, 7 and own: rows written again with the whole attribution; what no row held
def again(old, ref, pre, name, tag, a, b, why):
    x = next(x for x in rows(name) if x[0] == tag); assert x[2].endswith(a); x[2] = x[2][:len(x[2]) - len(a)] + b; find(ref, x[2])
    r(f"out{old}", "retire-extraction", "--extraction-id", old, "--reason", why); load_rows.write(ref, pre, x)
again(5205, DD, "qc", "rows_p", "ridge", "wheelchair users.”", "wheelchair users.”—Participant 3", C(7) + "the quote left out who said it; written again with 'Participant 3'.")
w = O + "the quote broke off before the number of the participant; written again with it."
again(5202, DD, "qc", "rows_p", "narrow", "—Participant", "—Participant 1", w)
again(5248, DD, "qc", "rows_p", "app", "—Participant", "—Participant 3", w)
again(5317, DD, "qc", "rows_v", "payb", "—Participant", "—Participant 3", w)
load_rows.write(TP, "qc", ["ladd", "5.5.4", "where a carriageway, such as a side street, crosses|start/end of the route.", "bars at a path divided between walking and cycling, where it meets a road at an uncontrolled crossing: depth of the bars along the way, on both sides of the path", "B", "121=2400 mm", "-"])
load_rows.write(QW, "qc", ["lock", "Emergency Services", "One individual experienced a lockdown|no information at all.", "one person, in a lockdown after a shooting at the House of Commons", "D", "T128:there was no information at all", "harm=lockdown_without_information_for_a_deaf_person"])
load_rows.write(QW, "qc", ["police", "Emergency Services", "A third individual was involved|didn’t hear it.", "one person at a shooting in a public place; other people passed on by gestures what to do", "D", "T128:The police made verbal announcements of what to do but they didn’t hear it", "harm=orders_given_by_voice_alone"])

# 6: measures that no parameter holds
swap("g1006", "gaps", "gap_id", "GAP-1006", "description", "(about 25 mm at the foot, figure 2),", "(about 25 mm at the foot, figure 2), the distance of the outer row of studs from the edge of the slab (33 mm, figure 2), the least thickness of a slab (50 mm, figure 2),", C(6) + "read in the page image of figure 2.")

# own: touch, for deafblind people
w = O + "the row is about light, a screen, text on a telephone or signs that are seen; the source says nothing here of touch, and none of these gives a deafblind person who relies on touch what they need. The group itself stays named, as the report counts deafblind people among its own."
for i in (5175, 5176, 5177, 5179, 5180, 5182, 5186, 5187, 5188, 5189, 5190, 5327, 5328):
    l = db("select link_id from extraction_lens_links where extraction_id=? and needs_code='A-TACTILE' and retired_at is null", i)
    if l: r(f"l{i}", "retire-lens-link", "--link-id", l[0][0], "--reason", w)
    else: assert f"l{i}" in r.d, i
swap("g1011", "gaps", "gap_id", "GAP-1011", "description", "what they said is seldom told apart.", "what they said is seldom told apart. The report tells that some of them were interviewed by tactile sign language, yet what it asks of buildings is seen: light alarms, visual announcements, text messages. An alarm or a message that can be felt is not named; what deafblind people who rely on touch need in an emergency is to be sought elsewhere.", O + "the report asks for nothing that can be felt, and no row or gap said so.")

# own: guidelines named in the setting and not in the cell for it
for i in (5287, 5288, 5289): amend(f"e{i}", i, "echo_of", "guidelines for autism-friendly buildings", O + "the setting and the paper's own words ('To mention some of these guidelines') say where this comes from; the cell for it was empty, though filled in row 5326 of the same passage.")

# own: a depth left out in a connection and in a conflict
swap("con69", "connections", "con_id", "CON-0069", "description", "400 mm before the first step with 800 mm of field,", "400 mm before the first step with 800 mm of field, or 400 mm of field where people must turn to meet the steps,", O + "the second depth at steps (extraction 5125) was left out.")
if "c9" not in r.d:
    e = db("select evidence from conflicts where conflict_id='CONF-0009'")[0][0]; a = "asks for 800 to 1200 mm at crossings so that it is noticed (5091, 5092)"; assert a in e
    r("c9", "update-conflict", "--conflict-id", "CONF-0009", "--evidence", e.replace(a, "asks for 800 or 1200 mm at crossings with signals or priority so that it is noticed (5091, 5092), and for 400 mm only at a crossing set back into a side street, which people meet at a slant (5097)"))
for i in (5278, 5279, 5282):
    if db("select extraction_status from source_value_extractions where extraction_id=?", i)[0][0] == "verified": amend(f"p{i}", i, "extraction_status", "preliminary", "Quality control changed cells that the reader had read; another instance is to read it again.")
r.end()
new = [v["extraction_id"] for k, v in r.d.items() if k.startswith("qc.") and "extraction_id" in v and k.count(".") == 1]
ch = [5278, 5279, 5280, 5281, 5282, 5263, 5053, 5287, 5288, 5289]
json.dump([one(i) for i in ch + new], open(f"{W}/qc_rows.json", "w"), ensure_ascii=False, indent=1); print(len(ch), "changed;", "new", new)
