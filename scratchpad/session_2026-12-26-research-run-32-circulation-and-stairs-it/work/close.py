"""Refusals that were right, closed. Resumable: close_ids.json."""
from lib import *
r = Run("close_ids")
for g, w in ((1321, "The quantity had been merged into another; the rows were filed there."), (1322, "The gap was a different matter; the call that says so with --distinct-from succeeded."), (1323, "The gap was a different matter; the call that says so with --distinct-from succeeded."), (1324, "Two page images were held; the call that names the right one succeeded."), (1325, "The refusal was right: the publisher had refused the article, and the search for other copies was given up. The public documents were fetched separately from their own sites.")): r(f"c{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", w)
r.end()
