"""The second packet's corrections (read_B_out.json). Resumable: v5b_ids.json."""
from lib import *
r = Run("v5b_ids"); OUT = "Second reader (scratchpad/session_2026-12-27-value-session-4/work/read_B_out.json): "
r("d1949", "amend-extraction", "--extraction-id", 1949, "--field", "device_class", "--value", "manual_self_propelled", "--reason", OUT + "the sentence is about one person who drove a manual chair themselves")
for e in (1850, 1854, 1855, 1859): r(f"h{e}", "add-lens-link", "--extraction-id", e, "--icf", "d450", "--basis", "heading", "--basis-text", "rullator")
r.end()
q = json.load(open(W + "/questions.json"))
def sub(k, a, b):
    if b in q[k]["text"]: return
    assert a in q[k]["text"], (k, a); q[k]["text"] = q[k]["text"].replace(a, b)
sub("q12w", "the testers think 10 m between rests acceptable at 1:10", "the testers say that their results suggest that 10 m between rests can be acceptable at 1:10")
sub("q70", "Three figures go further, each for a case of its own:", "Three figures are each for a case of their own:")
sub("q70", "in Ireland; and for a path", "in Ireland; for a path")
sub("q70", "the Portuguese rule has, for stairs in the street, a tread", "the Portuguese rule allows, as one of four choices for stairs in the street, a tread")
sub("q71b", "The range brings two figures together. The Danish", "The range brings two figures together: at most 150 mm from Denmark, and at least 125 mm from Québec. The Danish")
json.dump(q, open(W + "/questions.json", "w"), ensure_ascii=False, indent=1)
j = json.load(open(W + "/judgment.json"))
for x in j["same_case"]:
    if x["from"] == 242 and "1:20 to 1:10" not in x["reason"]: x["reason"] = x["reason"].replace("everyone went up at least 10 m,", "everyone went up at least 10 m at every slope from 1:20 to 1:10,")
json.dump(j, open(W + "/judgment.json", "w"), ensure_ascii=False, indent=1)
