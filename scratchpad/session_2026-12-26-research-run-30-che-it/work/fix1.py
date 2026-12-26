"""The faults of the first reading. Settings are the reader's words, taken from its answer; the next reader is another. Resumable: fix1_ids.json."""
import sqlite3
from lib import *
r = Run("fix1_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
A = {x["id"]: x for n in ("d1", "n1", "p1") for x in json.load(open(f"{W}/{n}_out.json"))["rows"]}
WHY = "The second reader found the condition incomplete or wrong"
for i in (9438, 9439, 9440, 9441, 9443, 9444, 9459, 9460, 9461, 9471, 9496):
    s = [f["correct"] for f in A[i]["faults"] if f["field"] == "setting"][0]
    r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + s, "--reason", WHY)
def links(i): return {(a or b or d): (k, t) for k, a, b, d, t in c.execute("select link_id,identity_code,icf_code,needs_code,basis_text from v_live_lens_links where extraction_id=?", (i,))}
def drop(i, code, why):
    k = links(i).get(code)
    if k or f"d{i}{code}" in r.d: r(f"d{i}{code}", "retire-lens-link", "--link-id", k[0] if k else 0, "--reason", why)
for i in (9430, 9431):
    if f"m{i}" not in r.d:
        drop(i, "MOB", "The reason given is about the ramp, not about the size of a step"); r(f"m{i}", "add-lens-link", "--extraction-id", i, "--identity", "MOB", "--basis", "context", "--basis-text", "trin", "--basis-reason", "A person who walks with difficulty may need the steps to be low and deep")
    drop(i, "d465", "The size of a step does nothing for a person who uses a wheelchair"); drop(i, "A-REACH", "The size of a step does nothing for a person who uses a wheelchair")
drop(9437, "A-TACTILE", "The edges are marked by colour only")
for f, v in (("--identity", "BLIND"), ("--icf", "b210")):
    if f"m9437{v}" not in r.d:
        drop(9437, v, "The words quoted are about the paving above the stair, not the edges"); r(f"m9437{v}", "add-lens-link", "--extraction-id", 9437, f, v, "--basis", "context", "--basis-text", "markeres med kontrastfarve", "--basis-reason", "A person who sees little sees the edge of the step by it")
for x in ("d450", "A-STABLE", "MOB"): drop(9454, x, "The words quoted are about the slope of the stair, and headroom is no matter of walking")
for i in (9525, 9526, 9527, 9528): r(f"b{i}", "add-lens-link", "--extraction-id", i, "--icf", "b210", "--basis", "named_in_text", "--basis-text", "Persone con disabilità visive e uditive")
for i, w in ((9510, "Filed under an audit on site; the slide speaks of checking applications for building permits. Written again under the check of plans"), (9551, "Its relation of falling short was that of another sentence; written again with its own")): r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", w)
r.end()
