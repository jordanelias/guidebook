"""Group links that belong to one row of a block and not to its neighbour, put right by the author before the first reading. Resumable: fix0_ids.json."""
import sqlite3
from lib import *
r = Run("fix0_ids"); H, I, P = (json.load(open(f"{W}/row_ids_{n}.json")) for n in "HIP")
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
def drop(d, k, codes, why):
    i = d[k]["extraction_id"]
    for lid, code in c.execute("select link_id, coalesce(identity_code,icf_code,needs_code) from v_live_lens_links where extraction_id=?", (i,)).fetchall():
        if code in codes: r(f"{k}.{code}", "retire-lens-link", "--link-id", lid, "--reason", why)
M, B = ("MOB", "d450", "A-STABLE", "A-TIME", "d410", "A-REACH"), ("BLIND", "b210")
drop(H, "d4.1", M, "The link is about how long the door stays open; this row is about signs"); drop(H, "d4.2", B, "The link is about contrast; this row is about sensors"); drop(H, "d4.3", M, "The link is about how long the door stays open; this row is about contrast")
drop(I, "k15.1", B, "The link is about contrast; this row is about grip"); drop(I, "k15.2", M, "The link is about climbing steps; this row is about contrast")
drop(H, "i5.1", ("DEAF", "b230", "A-NOSOUND"), "The link is about what is seen; this row is about reach"); drop(H, "i5.2", M, "The link is about reach from the floor; this row is about what is seen")
for k, f in (("b2.1", (("--identity", "DEAF"), ("--icf", "b230"), ("--needs", "A-NOSOUND"))), ("b2.2", (("--identity", "BLIND"), ("--icf", "b210"), ("--needs", "A-TACTILE")))):
    for a, v in f: r(f"P{k}{v}", "add-lens-link", "--extraction-id", P[k]["extraction_id"], a, v, "--basis", "context", "--basis-text", "lingua dei segni svizzera" if v in ("DEAF", "b230", "A-NOSOUND") else "in Braille", "--basis-reason", "Deaf people sign and read what is said" if v in ("DEAF", "b230", "A-NOSOUND") else "Blind people read it by touch")
r.end()
