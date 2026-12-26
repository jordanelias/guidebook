"""Refusals that were right, closed. Resumable: close_ids.json."""
from lib import *
r = Run("close_ids")
for g, w in ((1289, "The adjudicator tried on a throwaway copy whether two rows could be deleted; the refusal was right, rows are not deleted."), (1277, "The source holds several files; the one to read was named and the call succeeded."), (1278, "The flag is given once for each term; the call was put right and succeeded."), (1279, "No such kind of measurement exists; the cell stays empty. The want of one is GAP-1284."), (1280, "No such kind of measurement exists; the cell stays empty. The want of one is GAP-1284."), (1281, "No such type exists; a later adjudication names the right term."), (1282, "The place is read from the observation; the call without it succeeded."), (1283, "A direction a source states is not replaced; its reason was amended with correct-cell.")):
    r(f"c{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", w)
r.end()
