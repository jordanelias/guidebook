"""Threshold: the ties of the other figures the answer would rest on. Turning circle: the condition of the space just inside a Changing Places toilet. Resumable: a6_ids.json."""
import sqlite3
from lib import *
r = Run("a6_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); c.row_factory = sqlite3.Row
WHEEL = "A raised threshold stops the small wheels of a chair or a walking frame: in the Danish kitchen test people could not push over one of 2.5 cm"
WALK = "People who walk with difficulty meet a raised threshold with the foot; in the Danish kitchen test some held on to the door frame to get over it"
for e, words, codes in ((4572, "a maximum of 1,5 cm", ("MOB", "d465", "A-REACH", "d450", "A-STABLE")), (3189, "문턱이나 높이차이가 2센티미터 이하", ("MOB", "d465", "A-REACH", "d450", "A-STABLE")), (7410, "obstacle height", ("MOB", "d465", "A-REACH")), (7671, "Dieser Höhenunterschied", ("MOB", "d465", "A-REACH"))):
    for k in codes:
        old = c.execute("select link_id from extraction_lens_links where extraction_id=? and coalesce(identity_code,icf_code,needs_code)=? and retired_at is null and connection_ref_id is null", (e, k)).fetchone()
        if old: r(f"x{e}{k}", "retire-lens-link", "--link-id", old[0], "--reason", "Value session 2: written again with the held source that joins this group to the measure (GAP-1140: no verb adds it to a link that exists)")
        r(f"n{e}{k}", "add-lens-link", "--extraction-id", e, "--needs" if "-" in k else "--icf" if k[0].islower() else "--identity", k, "--basis", "context", "--basis-text", words, "--basis-reason", WALK if k in ("d450", "A-STABLE") else WHEEL, "--connection-ref", "REF-01186")
x = dict(c.execute("select * from source_value_extractions where extraction_id=7013").fetchone())
o = r("cp", "add-extraction", "--ref-id", x["ref_id"], "--provision-term-id", "TERM-058", "--claim-type", "qualitative", "--claimed-value", "directly inside the door to the changing places toilet", "--claim-text", x["claim_text"], "--jurisdiction", "IRL", "--setting", "the space just inside the door of a Changing Places toilet, a room with a hoist and a changing bench for adults, for people who may need help; the usual wheelchair-accessible toilet of the same document has 1800 by 1800 mm", "--extraction-method", "full-read", "--figure-role", "condition", "--root-type", "committee_assertion", "--root-ref-id", x["ref_id"], "--measurement-paradigm", "stated_unmeasured", "--device-class", "not_device_scoped", "--relation", "none", "--source-section", x["source_section"], "--locator-scheme", x["locator_scheme"], "--loc-section", x["loc_section"], "--loc-clause", x["loc_clause"])
if o:
    for f in (7012, 7013): r(f"cp>{f}", "relate-extraction", "--from", f, "--to-extraction", o["extraction_id"], "--relation", "condition_on", "--stated", "inferred", "--quote", x["claim_text"])
    print(o["extraction_id"])
r.end()
