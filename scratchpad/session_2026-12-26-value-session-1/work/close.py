from lib import *
r = Run("close_ids")
for g, w in (("GAP-1130", "the stamp was written in another shape than the database's"), ("GAP-1131", "the text named held 6 of 68 pages; the whole text was used"), ("GAP-1132", "an unnamed referent is stated as unnamed"), ("GAP-1133", "the harm mark waits on the relation, which was written first at the second call"), ("GAP-1134", "the gap was filed with the open one named as a different matter"), ("GAP-1135", "the gap was filed with the open one named as a different matter"), ("GAP-1136", "a trial call")):
    r(g, "close-gap", "--gap-id", g, "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", "The refusal was right: " + w)
import sqlite3
for g, d in sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]).execute("select gap_id,description from gaps where created_by_session=? and category='SW' and status='OPEN' and (description like '%drops the dated line%' or description like '%arguments are required%')", (S,)): r(g, "close-gap", "--gap-id", g, "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", "The refusal was right: the call was corrected and succeeded")
r.end()
