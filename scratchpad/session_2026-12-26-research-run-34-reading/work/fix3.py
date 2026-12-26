"""Faults of the second round. Resumable: fix3_ids.json."""
from lib import *
import sqlite3
r = Run("fix3_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); P = "REF-01269"
def drop(i, code, why):
    x = c.execute("select link_id from v_live_lens_links where extraction_id=? and coalesce(identity_code,icf_code,needs_code)=?", (i, code)).fetchone()
    if x and f"d{i}{code}" not in r.d: r(f"d{i}{code}", "retire-lens-link", "--link-id", x[0], "--reason", why)
def link(i, flag, code, text, why): r(f"l{i}{code}", "add-lens-link", "--extraction-id", i, flag, code, "--basis", "context", "--basis-text", text, "--basis-reason", why, "--connection-ref", P)
for z in ("MOB", "d465", "A-REACH"): drop(10888, z, "The second reader: these groups belong to the dropped kerb named in the same words, not to the fields to be felt")
Y = "The second reader: nobody sits or lies in the empty aid, or the row is no transfer; the reason given belonged to other rows"
for i in (10750, 10751, 10752, 10753, 10754):
    drop(i, "d420", Y); drop(i, "MOB", Y); link(i, "--identity", "MOB", "hjælpemidler", "The aid is moved about for a person who cannot move without it")
drop(10699, "MOB", Y); link(10699, "--identity", "MOB", "seng", "The person is brought into the room lying in the bed")
drop(10720, "MOB", Y); link(10720, "--identity", "MOB", "hjælpemidlet", "The floor carries the person together with the aid they are moved in")
drop(10721, "MOB", Y); link(10721, "--identity", "MOB", "elevatoren", "Without the lift a person who cannot climb stairs does not leave the storey")
r.end()
D = "The second reader: "
for i in (10778, 10779, 10797, 10798): link(i, "--icf", "d410", "seng", "The person is turned and cared for in the bed"); drop(i, "d420", D + "every move is within the bed, no transfer")
for i in (10832, 10833): link(i, "--icf", "d465", "bruseleje", "The person is rolled in on the shower trolley"); drop(i, "d420", D + "the move onto the trolley happens elsewhere")
link(10898, "--icf", "d450", "Rollator", "A person walks with the rollator")
drop(10899, "A-REACH", D + "the figure is the bed's alone")
for z, f, why in (("MOB", "--identity", "The person is moved lying in the bed"), ("d465", "--icf", "The bed is rolled")): drop(10899, z, D + "the figure is the bed's, not a wheelchair's"); link(10899, f, z, "Seng", why)
for i in (10897, 10898): r(f"m{i}", "amend-extraction", "--extraction-id", i, "--field", "device_class", "--value", "mixed", "--reason", D + "the figure covers aids of more than one kind")
s = c.execute("select setting from source_value_extractions where extraction_id=10788").fetchone()[0]
r("s10788", "correct-cell", "--table", "source_value_extractions", "--row", 10788, "--set", "setting=" + s.replace("; the tables on page 26 have 425 cm for the longer side", ""), "--reason", D + "the remark belongs to the row on the whole area")
r.end()
