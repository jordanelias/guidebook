"""Refusals that were right, closed. Resumable: close_ids.json."""
from lib import *
r = Run("close_ids")
for g, w in ((1260, "The verb has no such flag; the edition was set with correct-cell."), (1261, "The scope was given and the call succeeded."), (1262, "The source had not been admitted yet; the call ran once it was."), (1263, "The edition was copied as printed and the call succeeded."), (1264, "No such method; the reading was recorded with the one that holds."), (1265, "The saved file was logged under the source and the reading was recorded."), (1266, "The link rested on no source; it was written again on the words of the passage, and the answer was worked out.")):
    r(f"c{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", w)
r.end()
