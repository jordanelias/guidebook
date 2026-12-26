"""Ties of figures to groups, three findings no row held, and one judgment. Resumable: c1_ids.json. c1.py dry = dry run of the first call of each kind."""
import sqlite3
from lib import *
r = Run("c1_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); X = "source_value_extractions"
def flag(k): return "--needs" if "-" in k else "--icf" if k[0].islower() else "--identity"
def tie(e, k, words, why, ref):
    old = c.execute("select link_id from extraction_lens_links where extraction_id=? and coalesce(identity_code,icf_code,needs_code)=? and retired_at is null and connection_ref_id is null", (e, k)).fetchone()
    if old: r(f"x{e}{k}", "retire-lens-link", "--link-id", old[0], "--reason", "Value session 3: written again with the held source that joins this group to the measure (GAP-1140: no verb adds it to a link that exists)")
    r(f"n{e}{k}", "add-lens-link", "--extraction-id", e, flag(k), k, "--basis", "context", "--basis-text", words, "--basis-reason", why, "--connection-ref", ref)
UP = "People who walk with difficulty tire sooner going up: people with multiple sclerosis who walk without an aid felt walking up a slope as harder than on the level, and harder than other people did"
FALL = "The guide says that too steep a ramp still leads to falls, and asks for a handrail on both sides for people with trouble in keeping their balance"
SIDE = "The review found that a wheelchair on ground that slopes to the side takes more force and is slower to push"
SIDEW = "The guide says of ramps that a slope to the side asks too much effort and strength of a person who walks with difficulty"
HANDLE = "The Norwegian door tests found that the further the handle is from the wall, the easier a person in a wheelchair reaches it"
CANE = "The handbook says that a long cane swept from side to side misses what hangs above about 300 mm; a bar lower than that is found"
SLOPE = "The Norwegian tests of wheelchairs on a slope outdoors found it harder the steeper it was"
STICK = "wandelstok, krukken of een looprek"
tie(8757, "d450", STICK, UP, "REF-01035"); tie(8757, "A-REACH", "rolstoelgebruikers", SLOPE, "REF-01161")
for k in ("MOB", "d465", "A-REACH", "A-EFFORT"): tie(8758, k, "rolstoelgebruikers", SIDE, "REF-01239")
tie(8758, "d450", STICK, SIDEW, "REF-01254")
tie(8849, "d450", "een persoon die", UP, "REF-01035"); tie(8849, "A-STABLE", "evenwichtsstoornissen", FALL, "REF-01254")
for k in ("MOB", "d465", "A-REACH"): tie(5396, k, "gentle gradient", SLOPE, "REF-01161")
for e in (2599, 2600):
    for k in ("MOB", "d465", "A-REACH", "d445"): tie(e, k, "personer med nedsatt", HANDLE, "REF-01161")
tie(8814, "d450", "technisch hulpmiddel", "A walking frame on wheels is such a device: in the Norwegian door tests a person with one had trouble closing the door where 25 cm was left beside it", "REF-01161")
for k in ("BLIND", "b210", "A-NOSIGHT"): tie(4598, k, "tactile bar", CANE, "REF-01223")
for e in (1847, 1848, 1849, 1851, 1858, 1861, 1862, 1864, 1869, 1870, 1872, 1964, 1965): r(f"h{e}", "add-lens-link", "--extraction-id", e, "--icf", "d450", "--basis", "heading", "--basis-text", "rullator")
r.end()
