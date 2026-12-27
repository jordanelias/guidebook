"""Register rows this run opened for refusals that were right, a duplicate, and the size of the database. Resumable: close_ids.json."""
from lib import *
r = Run("close_ids")
for g, why in (("GAP-1396", "The text of the source had not been derived yet; the same call succeeded once it was."), ("GAP-1397", "The gaps were new matter and were filed with --distinct-from."), ("GAP-1399", "A trial call with names that do not exist, made to print the columns the verb reaches."), ("GAP-1400", "A trial call with a name that does not exist, made to print the columns the verb reaches."), ("GAP-1401", "The session's permission check refused the request and by standing order it was not tried another way; no tool of the project is at fault. The source is marked paywalled and its ledger says why.")):
    r(g, "close-gap", "--gap-id", g, "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", why)
for g in ("GAP-1398", "GAP-1402"): r(g, "close-gap", "--gap-id", g, "--status", "CLOSED-DUPLICATE", "--resolution-kind", "duplicate", "--resolution-ref", "GAP-1376")
r("n1285", "amend-gap", "--gap-id", "GAP-1285", "--append-note", "2026-12-27, run 37: 88,449,024 bytes at the start and about 92.3 million at the end; the run added 3.8 million, of which 1.7 million for working sixty-three answers out again. One or two more runs of this size reach the limit of 98,000,000 set for these runs.")
r.end()
