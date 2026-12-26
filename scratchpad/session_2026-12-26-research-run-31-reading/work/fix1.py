"""The faults of the first reading. Settings are the reader's words, taken from its answer; the next reader is another. Resumable: fix1_ids.json."""
import sqlite3
from lib import *
r = Run("fix1_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
WHY = "The second reader found the condition incomplete or wrong"
A = [x for n in ("h1", "h2", "i1", "i2", "pz") for x in json.load(open(f"{W}/{n}_out.json"))["rows"] if x["ok"] is False]
for x in A:
    for f in x["faults"]:
        i = x["id"]
        if f["field"] == "setting": r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + f["correct"], "--reason", WHY)
        if f["field"] == "role": r(f"r{i}", "amend-extraction", "--extraction-id", i, "--field", "figure_role", "--value", "finding", "--reason", "The second reader: the sentence reports an effect and asks for nothing")
r("c9648", "amend-extraction", "--extraction-id", 9648, "--field", "comparator", "--value", ">=", "--reason", "The second reader: up to 100 mm off at least 1.2 m leaves at least 1.1 m")
r("e9872", "amend-extraction", "--extraction-id", 9872, "--field", "echo_of", "--value", "Belir 2021; Belir and Onder 2013", "--reason", "The second reader: table 2 of the review gives these studies for the sentence on landmarks")
r("m9888", "amend-extraction", "--extraction-id", 9888, "--field", "measurement_paradigm", "--value", "field_observation", "--reason", "The second reader: a trial of the contrast people prefer, as in the rows of the study itself")
def links(i): return c.execute("select link_id,identity_code,icf_code,needs_code from v_live_lens_links where extraction_id=?", (i,)).fetchall()
def drop(i, codes, why):
    if f"d{i}" in r.d: return
    for k, a, b, d in links(i):
        if (a or b or d) in codes: r(f"d{i}{a or b or d}", "retire-lens-link", "--link-id", k, "--reason", why)
    r.d[f"d{i}"] = {}
def add(i, codes, text, reason):
    for x in codes: r(f"a{i}{x}", "add-lens-link", "--extraction-id", i, "--identity" if x.isupper() and "-" not in x else "--needs" if "-" in x else "--icf", x, "--basis", "context", "--basis-text", text, "--basis-reason", reason)
def swap(i, codes, text, reason): drop(i, codes, "The reason did not fit this row"); add(i, codes, text, reason)
WK, SEE = ("MOB", "d450", "A-STABLE"), ("BLIND", "b210", "A-NOSIGHT"); pm, pv = "person with reduced mobility", "person with a visual impairment"
drop(9632, ("BLIND", "b210"), "The source asks for no contrast of this sign")
for i in (9650, 9651): swap(i, WK[1:], pm, "A person who walks with difficulty slips or trips on an uneven, slippery or changing floor")
drop(9652, ("BLIND", "b210"), "Contrast is asked for in the next row, not here"); r.d.pop("d9652", None) if "a9652MOB" not in r.d else None; swap(9652, WK, pm, "A person who walks with difficulty slips or trips on an uneven, slippery or changing floor")
swap(9653, WK, pm, "A person who walks with difficulty trips where the floor covering changes unseen")
swap(9663, SEE, pv, "A person who sees little or nothing walks into a door that stands open in the corridor")
for i in (9686, 9698): swap(i, WK, pm, "A person who stands or walks with difficulty holds on to the rail while the lift moves")
drop(9870, ("A-TACTILE",), "A voice is heard, not touched"); add(9870, ("A-NOSIGHT",), "voice output systems in lifts", "A person who does not see hears the voice")
drop(9875, ("A-LOWLOAD", "b210"), "The reason fits the next row, not this one"); add(9875, ("b114", "A-NOSIGHT"), "people with VI", "A person who sees little finds no direction to go by")
r("h9871", "relate-extraction", "--from", 9871, "--relation", "insufficient", "--to-label", "locating key facilities (e.g., service desks, toilets, and bars)", "--to-kind", "unnamed", "--stated", "unnamed", "--quote", "visually impaired users reported problems")
r("g9871", "correct-cell", "--table", "source_value_extractions", "--row", 9871, "--set", "harm_finding=1", "--reason", "The second reader: a barrier by the review's table 2")
for i, w in ((9599, "Its value joined a finding with a duty; written again as two rows"), (9668, "Its words held a danger and a duty; written again as two rows"), (9697, "Filed under where a platform lift may stand; it is about the control. Written again"),
 (9847, "Its groups and relation were those of the toilets in the same sentence; written again"), (9856, "A remedy carried the harm mark; written again without it"), (9860, "Its relation named the subject of another row; written again"), (9874, "Its relation named the subject of another row; written again"), (9891, "Its relation joined two things; written again")):
    r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", w)
r.end()
