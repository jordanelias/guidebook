"""Ties: links by context that named no source now name the held one that joins the group to the measure; the words and the reason stay those of the row (GAP-1140). Resumable: c3_ids.json."""
import sqlite3
from lib import *
r = Run("c3_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
WHY = "Value session 3: written again with the held source that joins this group to the measure (GAP-1140: no verb adds it to a link that exists)"
def flag(k): return "--needs" if "-" in k else "--icf" if k[0].islower() else "--identity"
WHEEL, WALK = {"MOB", "d465", "A-REACH", "A-EFFORT"}, {"d450", "A-STABLE"}
# REF-01161 tried wheelchairs and rollators on slopes; REF-01035 people with multiple sclerosis walking uphill; REF-01239 wheelchairs on ground sloping to the side; REF-01223 and REF-01139 are written for people who see little or nothing
TIES = [((910, 944, 945, 946, 947, 948, 959, 962, 972, 1269, 1615, 3158, 9330), WHEEL, "REF-01161"), ((962, 972, 8828), {"d450"}, "REF-01035"), ((8828,), {"A-STABLE"}, "REF-01263"),
 ((906, 9471, 9478, 1063, 7402, 7403, 7470, 9329), WHEEL, "REF-01239"), ((7389, 5355), {"BLIND", "b210", "A-NOSIGHT", "b114"}, "REF-01139"), ((5388, 5638), {"BLIND", "b210", "A-NOSIGHT"}, "REF-01139")]
for es, codes, ref in TIES:
    for e in es:
        for l in c.execute("select link_id, coalesce(identity_code,icf_code,needs_code), basis_text, basis_reason from v_live_lens_links where extraction_id=? and basis='context' and connection_ref_id is null", (e,)).fetchall():
            if l[1] not in codes: continue
            r(f"x{e}{l[1]}", "retire-lens-link", "--link-id", l[0], "--reason", WHY)
            r(f"n{e}{l[1]}", "add-lens-link", "--extraction-id", e, flag(l[1]), l[1], "--basis", "context", "--basis-text", l[2], "--basis-reason", l[3], "--connection-ref", ref)
WORDS = {164: "uphill walking", 165: "walking on different slopes", 9404: "walking", 9405: "walking on different types of slopes", 9406: "walking"}
for e, w in {**WORDS, 1963: "rullator"}.items():
    l = c.execute("select link_id from v_live_lens_links where extraction_id=? and icf_code='d450' and basis='context'", (e,)).fetchone()
    if l:
        r(f"x{e}w", "retire-lens-link", "--link-id", l[0], "--reason", "The passage itself speaks of people walking; the link is written again on its words")
        r(f"n{e}w", "add-lens-link", "--extraction-id", e, "--icf", "d450", "--basis", "heading" if e == 1963 else "named_in_text", "--basis-text", w)
l = c.execute("select link_id,basis_text,basis_reason from v_live_lens_links where extraction_id=9407 and icf_code='d450' and connection_ref_id is null").fetchone()
if l: r("x9407", "retire-lens-link", "--link-id", l[0], "--reason", WHY); r("n9407", "add-lens-link", "--extraction-id", 9407, "--icf", "d450", "--basis", "context", "--basis-text", l[1], "--basis-reason", l[2], "--connection-ref", "REF-01254")
r("s8814", "correct-cell", "--table", "source_value_extractions", "--row", 8814, "--set", "setting=building open to the public in Belgium, new or old; advice of five associations (2017) that binds nobody; door opened by hand, beside its handle, at the entrance and inside (p. 60), and on both sides of the door of toilet, shower, bath and hygiene rooms (p. 71 to 77); in the box beside the text, from the handle to an inside corner", "--reason", "The guide asks the same of doors inside the building, and says where it measures; the setting named the entrance only")
r.end()
