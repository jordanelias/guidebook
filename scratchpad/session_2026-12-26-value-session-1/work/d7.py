"""Connections (OD-140): for 43 rows on contrast and ramp slope whose groups were joined by context alone, the held source that ties the group to the quantity.
Read row by row. Contrast: REF-01223 says that light reflectance is strongly correlated with what people with sight loss can tell apart (PDF p. 59 to 60). Ramp slope: REF-01161 tried slopes with people who use wheelchairs.
The old link is withdrawn and written again with its own words and reason. Resumable: d7_ids.json."""
from lib import *
import sqlite3
r = Run("d7_ids"); c = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"])
J = {"REF-01223": [1757, 1829, 5431, 5433, 5808, 5810, 5813, 5826, 5827, 5838, 5854, 5866, 5881, 5912, 5914, 5916, 5917, 5928, 5929, 5933, 5937, 5938],
     "REF-01161": [108, 111, 120, 121, 122, 123, 124, 448, 450, 451, 456, 848, 860, 3584, 3585, 3586, 4552, 5763, 7243, 7399, 7400]}
for ref, ids in J.items():
    for i in ids:
        for lid, a, b, n, t, why in c.execute("select link_id,identity_code,icf_code,needs_code,basis_text,basis_reason from v_live_lens_links where extraction_id=? and basis='context' and connection_ref_id is null", (i,)).fetchall():
            f, v = ("--identity", a) if a else ("--icf", b) if b else ("--needs", n)
            tmp = r(f"x{lid}", "retire-lens-link", "--link-id", lid, "--reason", f"Written again with the source that ties the group to the quantity ({ref})")
            if tmp is not None: r(f"a{lid}", "add-lens-link", "--extraction-id", i, f, v, "--basis", "context", "--basis-text", t, "--basis-reason", why, "--connection-ref", ref)
r.end()
