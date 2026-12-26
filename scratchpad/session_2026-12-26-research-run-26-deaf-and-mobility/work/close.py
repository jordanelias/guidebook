"""Refusals that were right, closed. Resumable: close_ids.json."""
from lib import *
r = Run("close_ids")
for g, w in ((1228, "Other open gaps on the same country and language were named and were different matters; the flag for that exists and was used."), (1229, "Other open gaps on deaf people were named and were different matters; the flag for that exists and was used."), (1230, "The migration was tried on the working copy, which holds its rows already; nothing was written, and it was then applied to the database itself."), (1231, "The two cells say one thing and may not disagree; the tie was corrected in both."), (1232, "The verb writes only what a saved record can prove; that no verb takes this number is held as GAP-1235.")):
    r(f"c{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", w)
r.end()
