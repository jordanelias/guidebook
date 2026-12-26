"""Refusals that were right, closed. Resumable: close_ids.json."""
from lib import *
r = Run("close_ids")
for g, w in ((1294, "A setting already filled is corrected with correct-cell, as the refusal says; that call succeeded."), (1295, "The gap was a different matter; the call that says so succeeded."), (1296, "The verb withdraws judgments of the same case only; the want of a verb for the relations of a retired row is GAP-1076."), (1297, "The cell held the value already.")):
    r(f"c{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", w)
r.end()
