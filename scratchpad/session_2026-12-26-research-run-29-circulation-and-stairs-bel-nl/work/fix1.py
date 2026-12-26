"""The faults of the first reading. A setting takes the reader's words, copied from the answer files. Resumable: fix1_ids.json."""
import sqlite3
from lib import *
r = Run("fix1_ids"); X = "source_value_extractions"; WHY = "Second reading of run 29: "; con = lambda: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
F7, F4 = "Gewestelijke Stedenbouwkundige Verordening (2006), titel VII", "Gewestelijke Stedenbouwkundige Verordening (2006), titel IV"
BO = "streets and public space in the Brussels region, Belgium; handbook of the regional ministry (2008), which binds nobody"
P = {}
for n in (1, 2, 3):
    for x in json.load(open(f"{W}/read_{n}_out.json"))["rows"]:
        for z in ([] if x["ok"] else x["faults"]): P[(x["id"], z["field"])] = z
OWN = {9307: f"kerb between the gutter and the pavement where people cross, bevelled in the drawings, which print less than 2 cm; chapter 2.4 sets the same 2 cm for the edge from the gutter to the road, without naming the rule it comes from; {BO}"}
for (i, f), z in P.items():
    if f == "setting": r(f"set{i}", "correct-cell", "--table", X, "--row", i, "--set", "setting=" + OWN.get(i, z["correct"]), "--reason", WHY + z["problem"])
def am(i, f, v, why): r(f"{f}{i}", "amend-extraction", "--extraction-id", i, "--field", f, *(["--clear"] if v is None else ["--value", v]), "--reason", WHY + why)
for i, e in ((9310, F7), (9311, F7), (9379, F7), (9294, F4)):
    am(i, "root_ref_id", "REF-01044" if e == F4 else None, "the figure or duty is the region's rule again"); am(i, "echo_of", e, P[(i, "echo_of")]["problem"])
am(9310, "comparator", "=", P[(9310, "comparator")]["problem"]); am(9264, "root_type", "committee_assertion", P[(9264, "root_type")]["problem"]); am(9378, "figure_role", "claim", P[(9378, "role")]["problem"])
am(9248, "echo_of", None, P[(9248, "echo_of")]["problem"]); am(9248, "figure_role", "claim", "no other rule is named as the source of this sentence, so it is the handbook's own"); am(9248, "root_ref_id", "REF-01255", "the handbook's own demand")
r("set9248", "correct-cell", "--table", X, "--row", 9248, "--set", f"setting=edge from the gutter to the road at a crossing, bevelled or rounded, measured from the bottom of the gutter; it stands among the region's rules, but no source is named for it; {BO}", "--reason", WHY + "the sentence names no source")
am(9307, "echo_of", None, "the 2 cm of chapter 2.4 is for another edge and names no source"); am(9307, "root_ref_id", "REF-01255", "the handbook's own demand")
def drop(i, codes, why):
    for l, a, b, c in con().execute("select link_id, identity_code, icf_code, needs_code from v_live_lens_links where extraction_id=?", (i,)).fetchall():
        if (a or b or c) in codes: r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", WHY + why)
def add(i, codes, basis, text, reason=None):
    for f, v in codes: r(f"nl{i}{v}", "add-lens-link", "--extraction-id", i, f, v, "--basis", basis, "--basis-text", text, *(["--basis-reason", reason] if reason else []))
M = [("--identity", "MOB"), ("--icf", "d470"), ("--needs", "A-REACH")]
for i in (9371, 9372): drop(i, {"MOB", "d465", "A-REACH"}, P[(i, "groups")]["problem"]) if f"nl{i}MOB" not in r.d else 0; add(i, M, "context", "rolstoelgebruikers", "The gap decides whether a wheelchair gets into the vehicle")
for i in (9360, 9361): drop(i, {"BLIND", "b210", "A-TACTILE"}, P[(i, "groups")]["problem"]) if f"nl{i}BLIND" not in r.d else 0; add(i, [("--identity", "BLIND"), ("--icf", "b210"), ("--needs", "A-TACTILE")], "context", "blinden", "A person who does not see feels it by hand on the plate at the post")
add(9385, [("--identity", "MOB"), ("--icf", "d465"), ("--needs", "A-REACH")], "named_in_text", "PBM")
add(9405, [("--needs", "A-STABLE")], "named_in_text", "low confidence level in their dynamic balance capabilities")
drop(9406, {"A-EFFORT"}, "the sentence is about speed and length of steps, not effort")
for i in (9402, 9403): r(f"gone{i}", "retire-extraction", "--extraction-id", i, "--reason", WHY + P[(i, "subject")]["problem"][:350] + " Written again under a provision of its own.")
r("gone9389", "retire-extraction", "--extraction-id", 9389, "--reason", WHY + P[(9389, "subject")]["problem"][:350] + " Kept in the gap on measures without a quantity.")
G = json.load(open(W + "/post_ids.json"))["g1"]["gap_id"]
r("gap", "amend-gap", "--gap-id", G, "--append-note", "Also without a place: a cushion to be cared for lying down, the size of a single bed (REF-01256, p. 8): 'Gewone verzorgingskussens zijn meestal niet groot genoeg om grotere kinderen, jongeren of volwassenen te verzorgen'. Ordinary cushions fail bigger children and adults.")
r("dir34", "set-parameter-direction", "--parameter-id", 34, "--direction", "lower_is_better", "--ref-id", "REF-01255", "--rationale", "The handbook says it of pavements for people who use a wheelchair (PDF page 22): a slope across of more than 2 percent is tiring and can tip a wheelchair over, more than 5 percent makes the pavement unusable, and the person must work against the slope all the way. It names no study and says nothing of a gain below 2 percent. No recorded source says that a steeper slope is better for any group; some people who see badly told a Scottish study (extraction 7389) that they can sometimes find their direction by a slope towards the road.")
r.end()
