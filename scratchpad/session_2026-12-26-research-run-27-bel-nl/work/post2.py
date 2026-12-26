"""The large files are not kept in the repository; the notes on the leads say so. Resumable: post2_ids.json."""
from lib import *
import sqlite3
r = Run("post2_ids"); p = json.load(open(W + "/post_ids.json")); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
for k in ("c1", "c4", "c5", "c6"):
    i = p[k]["candidate_id"]; n = c.execute("select notes from search_candidates where candidate_id=?", (i,)).fetchone()[0]
    r(k, "resolve-candidate", "--candidate-id", i, "--disposition", "PENDING-VERIFICATION", "--redescription", re.sub(r"\(retrieval-log/\S+?\.pdf(?:, )?([^)]*)\)", lambda m: "(" + (m[1] + "; " if m[1] else "") + "too large to keep in the repository: fetch it again, address and checksum are in the retrieval log)", n))
r.end()
