"""First repairs on headroom (11), ramp run (12), landing length (35) and stair tread depth (70). Resumable: v1_ids.json. `dry` = dry run of the two directions."""
import sqlite3
from lib import *
r = Run("v1_ids"); X = "source_value_extractions"; WHO = "Claude, author instance of value session 4"
def db(): c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); c.row_factory = sqlite3.Row; return c
def flag(k): return "--needs" if "-" in k else "--icf" if k[0].islower() else "--identity"
def tie(e, k, ref, words=None, why=None):
    """A link by context that names the source joining the group to the measure; a link that named none is retired first (GAP-1140)."""
    if f"n{e}{k}" in r.d: return
    old = db().execute("select link_id, basis_text, basis_reason from extraction_lens_links where extraction_id=? and coalesce(identity_code,icf_code,needs_code)=? and retired_at is null", (e, k)).fetchone()
    if old: r(f"x{e}{k}", "retire-lens-link", "--link-id", old[0], "--reason", "Value session 4: written again with the held source that joins this group to the measure (GAP-1140: no verb adds it to a link that exists)")
    r(f"n{e}{k}", "add-lens-link", "--extraction-id", e, flag(k), k, "--basis", "context", "--basis-text", words or old[1], "--basis-reason", why or old[2], "--connection-ref", ref)
DIR = [(11, "higher_is_better", "REF-00995", "More free height is safer. The report to the Flemish rule says that the free height matters to tall people, and to people with a visual disability, who must be able to count on enough of it all along their way so that they do not strike their heads"),
       (35, "higher_is_better", "REF-00992", "A longer landing serves better. The English guidance says that wheelchair users need enough room to stop on a landing and to open and pass a door, without backing into the way of others or rolling back down the slope")]
if "dry" in sys.argv:
    for p, d, ref, why in DIR: print(call(["set-parameter-direction", "--parameter-id", str(p), "--direction", d, "--ref-id", ref, "--rationale", why, "--session", S, "--dry-run"]))
    sys.exit()
SEE = ("BLIND", "b210", "A-NOSIGHT"); WALK = ("MOB", "d450", "A-STABLE"); ROLL = ("MOB", "d465", "A-REACH")
# headroom
for k in SEE:
    tie(4996, k, "REF-01139")
    for e in (8759, 8813): tie(e, k, "REF-01254", None, "The guide asks for a free height of 220 cm on ways so that blind people and people who see little can go safely; a cane does not find what hangs at the height of the head")
for k in SEE + ("TALL", "A-SIZE"): tie(8433, k, "REF-00995"); tie(8486, k, "REF-00995")
HEAD = "Tall people have to stoop under what hangs low over a way, the European concept says; signs, awnings and overhangs hang over it"
for k in ("TALL", "A-SIZE"):
    tie(10368, k, "REF-01229", "skiltning, markiser og udhæng", HEAD)
    tie(8759, k, "REF-01229", "vrije doorgangshoogte", "Tall people have to stoop under what hangs low over a way, the European concept says; this is the free height above ways, in corridors and under stairs")
    for e in (5675, 5676): tie(e, k, "REF-01229")
for i, e in enumerate((9454, 6031, 6033, 6036)):
    for k in SEE: tie(e, k, "REF-01139", "frihøjde" if e == 9454 else "fri høyde", "A person who does not see is not warned of a stair or ceiling that hangs low over the steps; criteria from Québec call too little headroom a danger")
# ramp run
for e in (1852, 1853, 1863, 1950, 1951, 1952, 1953, 1954, 1955): r(f"h{e}", "add-lens-link", "--extraction-id", e, "--icf", "d450", "--basis", "heading", "--basis-text", "rullator")
tie(9168, "d450", "REF-01161", "moeilijk stappen/met een loophulpmiddel", "The guide writes its part on ramps also for people who walk with difficulty or with an aid; in the Norwegian test nine people with a rollator went up a slope, and how far one goes without a rest was what it measured")
for k in ("MOB", "d465", "A-EFFORT", "d450"): tie(242, k, "REF-01161", "Rampenläufe", "How far a person in a wheelchair or with a rollator goes up a slope without a rest was measured in the Norwegian test, and some gave up; the rule limits that stretch")
r("s242", "correct-cell", "--table", X, "--row", 242, "--set", "setting=ramp of at most 6 % in or at a building open to the public, Germany (standard of 2010, part 1); part 2 asks the same for homes; a longer ramp takes landings of at least 150 cm between its runs", "--reason", "The row had no setting")
r("m242", "amend-extraction", "--extraction-id", 242, "--field", "extraction_method", "--value", "full-read", "--reason", "The whole standard was read on 2026-12-04 (reading 59), and clause 4.3.8 was read again in this session")
# stair tread
for k in WALK:
    tie(5429, k, "REF-01018"); tie(8837, k, "REF-01018")
for k in SEE: tie(5429, k, "REF-01018", None, "The Irish guidance says that a deeper step lets people with vision impairment place their feet square on it")
# landing
for k in ROLL: tie(6679, k, "REF-00992", "landing", "Wheelchair users need room on a landing to stop and to open a door without rolling back, the English guidance says")
r.end()
