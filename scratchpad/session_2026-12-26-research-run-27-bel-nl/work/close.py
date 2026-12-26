"""Refusals that were right, closed. Resumable: close_ids.json."""
from lib import *
r = Run("close_ids")
for g, w in ((1249, "The form was held as a translation and was typed first, as the refusal asks; the call then succeeded."), (1250, "A dash is no comparator; the cell was corrected and the call succeeded."), (1251, "The flag names the translation it replaces; the call was corrected and succeeded."), (1252, "A trial call on a throwaway copy lacked the name of the topic; it was given and the call ran.")):
    r(f"c{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", w)
r.end()
