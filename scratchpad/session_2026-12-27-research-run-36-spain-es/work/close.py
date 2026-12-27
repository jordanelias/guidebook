"""Register rows this run opened for refusals that were right, and its own mishap. Resumable: close_ids.json."""
from lib import *
r = Run("close_ids")
for g, why in (("GAP-1369", "The verb needs the number of the source; the call left it out."), ("GAP-1370", "The word is not in the column's own list; PARTIAL was written."), ("GAP-1371", "The gap was new matter and was filed with --distinct-from."), ("GAP-1372", "The gap was new matter and was filed with --distinct-from."), ("GAP-1373", "The word is not in the column's own list; incidental was written."), ("GAP-1374", "A mistake of this session's own command, undone before anything was saved; no tool of the project is at fault.")):
    r(g, "close-gap", "--gap-id", g, "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", why)
r("GAP-1377", "close-gap", "--gap-id", "GAP-1377", "--status", "CLOSED-DUPLICATE", "--resolution-kind", "duplicate", "--resolution-ref", "GAP-1376")
r("n1376", "amend-gap", "--gap-id", "GAP-1376", "--append-note", "The two marks of this run rest on a look-up since (OpenAlex, 2026-12-27; searches of this session). The older ones stand as they were.")
r.end()
