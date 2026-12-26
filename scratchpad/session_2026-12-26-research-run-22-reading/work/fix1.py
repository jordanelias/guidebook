"""The first readers' faults, applied. Resumable: fix1_ids.json."""
import sqlite3
from lib import *
r = Run("fix1_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
OLD, NEW = "(of housing, only the common rooms of blocks of flats)", "(of housing, the common rooms of blocks of flats, and buildings changed to housing)"
own = {}
for f in ("F1", "F2", "C"):
    for x in json.load(open(f"{W}/read_{f}_out.json"))["rows"]:
        for z in x.get("faults", []):
            if z["field"] == "setting": own[x["id"]] = (z["correct"].replace(OLD, NEW), f)
ids = [i for (i,) in c.execute("select extraction_id from source_value_extractions where retired_at is null and setting like ?", (f"%{OLD}%",))]
for i in sorted(set(ids) | set(own)):
    s = c.execute("select setting from source_value_extractions where extraction_id=?", (i,)).fetchone()[0]
    new, why = (own[i][0], f"read_{own[i][1]}_out.json: the reader's words.") if i in own else (s.replace(OLD, NEW), "read_F1_out.json: section 1, paragraph 2 also binds a change of use to housing.")
    if new != s: r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", f"setting={new}", "--reason", why)
def link(i, codes, text, why, ref=None):
    for f, v in codes: r(f"l{i}{v}", "add-lens-link", "--extraction-id", i, f, v, "--basis", "context", "--basis-text", text, "--basis-reason", why)
link(7516, (("--identity", "BLIND"), ("--icf", "d460"), ("--needs", "A-NOSIGHT")), "helposti havaittava", "A ramp that is easy to notice is for people who see badly")
link(7516, (("--icf", "d450"), ("--needs", "A-STABLE")), "luistamaton", "People who walk with difficulty slip or trip on an uneven or slippery surface")
link(7537, (("--icf", "d450"),), "pinnaltaan tasainen ja luistamaton", "People who walk with difficulty slip or trip on an uneven or slippery surface")
def unlink(i, code):
    q = c.execute("select link_id from v_live_lens_links where extraction_id=? and coalesce(identity_code,icf_code,needs_code)=?", (i, code)).fetchone()
    if q: r(f"u{i}{code}", "retire-lens-link", "--link-id", q[0], "--reason", "The second reader: the reason given does not warrant this code on this row.")
unlink(7537, "d465"); unlink(7608, "DEAFBLIND"); unlink(7608, "A-TACTILE")
for i, t in ((7599, "accessible emergency alerting for people who cannot rely on audible alarms"), (7600, "visual or vibrating alerts"), (7601, "people who cannot hear alarms"), (7603, "visual or vibrating alerts"), (7605, "visual or vibrating features"), (7606, "those who cannot hear"), (7614, "visual/vibrating alarms")):
    link(i, (("--identity", "DEAFBLIND"), ("--needs", "A-TACTILE")), t, "The paper names Deaf-Blind people among those it speaks for, whom only an alert that is felt reaches")
r("x7582", "retire-extraction", "--extraction-id", 7582, "--reason", "read_C_out.json: a wish of the association, recorded as a finding of harm with a value cut short; written again as a claim.")
r.end()
