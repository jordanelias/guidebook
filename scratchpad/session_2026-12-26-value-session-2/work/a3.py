"""Ties: the context links of the figures that state an answer, or may, now name the held source that joins the group to the measure (GAP-1140: retire and write again). Resumable: a3_ids.json."""
import sqlite3
from lib import *
r = Run("a3_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
WHEEL = "A raised threshold stops the small wheels of a chair or a walking frame: in the Danish kitchen test people could not push over one of 2.5 cm"
WALK = "People who walk with difficulty meet a raised threshold with the foot; in the Danish kitchen test some held on to the door frame to get over it"
SEE = "A raised threshold is not seen; the criteria of Québec for people with a visual impairment limit it too"
TURN = "The American study measured the room that people in wheelchairs and scooters need to turn round"
ROWS = [ # figure, words of the figure, {code: (reason, source that joins them)}
 (5421, "restricted to 15mm maximum", {"MOB": (WHEEL, "REF-01186"), "d450": (WALK, "REF-01186"), "A-STABLE": (WALK, "REF-01186"), "d465": (WHEEL, "REF-01186"), "A-REACH": (WHEEL, "REF-01186"), "BLIND": (SEE, "REF-01139"), "b210": (SEE, "REF-01139"), "A-NOSIGHT": (SEE, "REF-01139")}),
 (2758, "sill height not more than 5 mm", {"MOB": (WHEEL, "REF-01186"), "d465": (WHEEL, "REF-01186"), "A-REACH": (WHEEL, "REF-01186"), "d450": (WALK, "REF-01186"), "A-STABLE": (WALK, "REF-01186")}),
 (2379, "Thresholds, if provided at doorways", {"MOB": (WHEEL, "REF-01186"), "d465": (WHEEL, "REF-01186"), "A-REACH": (WHEEL, "REF-01186"), "d450": (WALK, "REF-01186"), "A-STABLE": (WALK, "REF-01186")}),
 (1808, "Snusirkel med diameter minst 1,6 m", {"MOB": (TURN, "REF-00468"), "d465": (TURN, "REF-00468"), "A-REACH": (TURN, "REF-00468")}),
]
for e, words, codes in ROWS:
    for k, (why, ref) in codes.items():
        old = c.execute("select link_id from extraction_lens_links where extraction_id=? and coalesce(identity_code,icf_code,needs_code)=? and retired_at is null and connection_ref_id is null", (e, k)).fetchone()
        if old: r(f"x{e}{k}", "retire-lens-link", "--link-id", old[0], "--reason", "Value session 2: written again with the held source that joins this group to the measure (GAP-1140: no verb adds it to a link that exists)")
        r(f"n{e}{k}", "add-lens-link", "--extraction-id", e, "--needs" if "-" in k else "--icf" if k[0].islower() else "--identity", k, "--basis", "context", "--basis-text", words, "--basis-reason", why, "--connection-ref", ref)
r.end()
