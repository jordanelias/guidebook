"""Names the study that ties the slope of a ramp to wheelchair users on four rows. Resumable: thin_ids.json."""
from lib import *
import sqlite3
r = Run("thin_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
for i in (10859, 10860, 10878, 10879):
    for l, a, b, n, t, w in c.execute("select link_id,identity_code,icf_code,needs_code,basis_text,basis_reason from v_live_lens_links where extraction_id=? and basis='context'", (i,)).fetchall():
        code = a or b or n; k = f"{i}{code}"
        if k in r.d: continue
        if r("d" + k, "retire-lens-link", "--link-id", l, "--reason", "Written again with the study that ties slope to people in wheelchairs"): r(k, "add-lens-link", "--extraction-id", i, "--identity" if a else "--icf" if b else "--needs", code, "--basis", "context", "--basis-text", t, "--basis-reason", w, "--connection-ref", "REF-01005")
r.end()
