"""The second readers' faults, applied. Resumable: fix1_ids.json. Row 15 is locked by a live answer until recompute.py open has run."""
from lib import *
r = Run("fix1_ids"); T = "source_value_extractions"; F = {}
for n in ("read_1", "read_2"):
    for x in json.load(open(f"{W}/{n}_out.json"))["rows"]:
        for z in x.get("faults", []): F.setdefault(x["id"], {})[z["field"]] = (z["correct"], f"{n}_out.json, the second reader.")
for i in (7749, 7757, 7777, 7737): r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", "read_2_out.json: filed under a provision that it is not about; written again under the right one.")
r("x11", "retire-extraction", "--extraction-id", 11, "--reason", "The slopes that were tried; tied to row 15, which is withdrawn, by a tie that ran the wrong way, from the condition to the finding. Written again in the words of the article, with the tie the right way round.")
r("x15", "retire-extraction", "--extraction-id", 15, "--reason", "read_1_out.json: its value said that discomfort rises with the steepness, the quoted sentence only that it is higher on a slope than on the level; the harm mark was missing. Written again.")
for i, f in F.items():
    if i in (7749, 7757, 7777, 7737, 11, 15): continue
    if "setting" in f: r(f"s{i}", "correct-cell", "--table", T, "--row", i, "--set", "setting=" + f["setting"][0], "--reason", f["setting"][1])
    if "role" in f: r(f"r{i}", "amend-extraction", "--extraction-id", i, "--field", "figure_role", "--value", f["role"][0], "--reason", f["role"][1])
    if "echo_of" in f: r(f"e{i}", "amend-extraction", "--extraction-id", i, "--field", "echo_of", *(["--clear"] if i == 7695 else ["--value", f["echo_of"][0]]), "--reason", f["echo_of"][1])
import sqlite3
for l, in sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute("select link_id from v_live_lens_links where extraction_id=7684").fetchall():
    r(f"l{l}", "retire-lens-link", "--link-id", l, "--reason", "read_1_out.json: the 20 percent is what the sighted people of the comparison preferred.")
r("d217", "amend-term", "--term-id", "TERM-217", "--field", "definition", "--replacement", "A wall, border, floor edge or other continuous element that a person can follow with a cane, a foot or the eye along a route.", "--reason", "Following with cane or foot only was too narrow: the DeafSpace guide (REF-01247, 3.4.1) uses such a line for people who sign while walking and follow it by eye.")
o = r("seat.obs", "observe-term", "--ref-id", "REF-01247", "--surface-form", "Casual Seating", "--language", "EN", "--locator", "1.3.7 p. 41", "--context-quote", "Flexible Casual Seating")
n = o and r("seat", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "Casual Seating", "--rationale", "The terms held are seats to rest on along a way, seats in a row of a hall and parts of a chair; none is the chairs people sit on to talk.", "--definition", "Chairs and other seats on which people sit together to talk, by how they are made and whether they can be moved.", "--domain", "interiors", "--attestation", "other_source", "--distinct-from", "TERM-052", "--distinct-from", "TERM-556", "--distinct-from", "TERM-299", "--distinct-from", "TERM-303")
if n:
    r("seat.d", "decline-parameter", "--term-id", n["term_id"], "--reason", "A piece of furniture and its make, not a quantity.")
    t = json.load(open(W + "/term_ids.json")); t["seat"] = n["term_id"]; json.dump(t, open(W + "/term_ids.json", "w"))
r.end()
