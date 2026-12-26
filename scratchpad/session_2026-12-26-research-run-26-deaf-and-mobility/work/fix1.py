"""The second readers' faults, applied: settings copied from the reader's answer; groups judged row by row on their own line here. Resumable: fix1_ids.json."""
from lib import *
import sqlite3
r = Run("fix1_ids"); T = "source_value_extractions"; WU = "problems experienced by wheelchair users"
def links(i): return {a or b or n: k for k, a, b, n in sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute("select link_id,identity_code,icf_code,needs_code from v_live_lens_links where extraction_id=?", (i,))}
GONE = {8191: ("J", "tied to the wrong item with the conditions of the handrails; written again"), 8281: ("P", "two statements in one, the harm not marked; written again as two"), 8303: ("Q", "a fault reported, not a demand; written again as a finding with the harm mark"),
        8389: ("Q", "written again with the harm mark"), 8390: ("Q", "the figure of people without hearing loss; written again without a group"), 8395: ("Q", "written again with the harm mark")}
SKIP = {(8121, "subject"), (8319, "where")}   # answered in reader-faults.md
OVER = {(8319, "setting"): "home of a wheelchair user; guide of 2006 by the occupational therapists of an English city; seat in a shower; at least 500 mm between the wall and the middle of the seat; above the floor, the word that ends the sentence at the top of p. 20"}
for f in "JPQ":
    w = f"read_{f}_out.json, the second reader."
    for x in json.load(open(f"{W}/read_{f}_out.json"))["rows"]:
        i = x["id"]
        if i in GONE: r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", f"{w} {GONE[i][1]}."); continue
        for z in x.get("faults", []) or []:
            k, v = z["field"], OVER.get((i, z["field"]), z["correct"])
            if (i, k) in SKIP or k == "groups": continue
            if k == "setting": r(f"s{i}", "correct-cell", "--table", T, "--row", i, "--set", "setting=" + v, "--reason", w)
            elif k == "role": r(f"r{i}", "amend-extraction", "--extraction-id", i, "--field", "figure_role", "--value", v, "--reason", w)
            elif k == "measured": r(f"m{i}", "amend-extraction", "--extraction-id", i, "--field", "measurement_paradigm", "--value", v, "--reason", w)
            else: print("BY HAND", i, k, str(v)[:200])
def re_(i, new, text, why, drop=()):
    """new: codes to hold on this warrant (an older link on the same code goes first); drop: codes to take off."""
    for c in new:
        f = "--needs" if c.startswith("A-") else "--identity" if c.isupper() else "--icf"; old = links(i).get(c)
        if f"a{i}.{c}" in r.d: continue
        if old: r(f"d{i}.{c}", "retire-lens-link", "--link-id", old, "--reason", "Second reader: the reason given did not fit what the row says; written again with one that does")
        r(f"a{i}.{c}", "add-lens-link", "--extraction-id", i, f, c, "--basis", "context", "--basis-text", text, "--basis-reason", why)
    for c in drop:
        if c in links(i): r(f"d{i}.{c}", "retire-lens-link", "--link-id", links(i)[c], "--reason", "Second reader: the passage does not bear this group or function out")
HOLD, SLIP = "People who walk unsteadily hold on, and a turned-down end does not catch clothing or a passing person", "A wheel or a foot slips on a wet shower floor"
SEE, EYE = "What stands out in colour and lightness is found by people who see badly", "The guide is for homes of wheelchair users; the height decides whether a person who sits can see through"
re_(8139, ["d450"], "滑りにくい材料", "People who walk with difficulty slip or trip", ["d465"])
re_(8163, [], "", "", ["COM"])
re_(8183, ["BLIND", "b210", "A-NOSIGHT"], "段を容易に識別できる", "What stands out in lightness is found by people who see badly", ["MOB", "d450", "A-STABLE"])
re_(8221, ["A-STABLE", "MOB", "d465"], WU, HOLD, ["A-REACH"])
re_(8227, ["A-STABLE", "MOB", "d465"], WU, "The guide is for homes of wheelchair users; light shows where the slope begins and ends", ["A-REACH"])
re_(8242, ["d465", "MOB", "A-REACH"], WU, "The guide is for homes of wheelchair users, whose footrests strike the lower part of a door", ["d445"])
for i in (8243, 8250): re_(i, ["d465", "MOB", "A-REACH"], WU, EYE, ["d445"])
re_(8245, ["d445", "A-REACH"], WU, "The guide is for homes of wheelchair users; the measure decides whether a person who sits reaches it")
for i in (8273, 8327): re_(i, ["BLIND", "b210", "A-NOSIGHT"], "visually impaired people", SEE)
for i in (8311, 8313): re_(i, ["A-STABLE", "MOB", "d465"], WU, SLIP, ["A-REACH"])
re_(8324, ["d510", "A-SELFCARE", "MOB"], WU, "The guide is for homes of wheelchair users, some of whom do not feel heat or cannot draw back quickly", ["d440", "A-PRECISION"])
re_(8363, [], "", "", ["BLIND", "b210", "A-NOSIGHT"]); re_(8364, [], "", "", ["MOB", "d465", "A-STABLE"])
for i in (8368, 8369): re_(i, ["BLIND", "b210", "A-NOSIGHT"], "visually impaired people", "A person who sees badly or not at all finds a switch because it is in the same place in every room")
re_(8377, ["d445", "A-REACH", "MOB"], WU, "The guide is for homes of wheelchair users; the measure decides whether a person who sits reaches it", ["d440", "A-PRECISION"])
r.end()
