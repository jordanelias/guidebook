"""Refusals that were right, closed; one addition to the Japanese gap. Resumable: close_ids.json."""
from lib import *
r = Run("close_ids")
for g, w in ((1218, "A connection source belongs to a link by context; the words of the clause name wheelchair users themselves."), (1219, "A code of function was given in the place of a code of need; written again without it."), (1220, "Another open gap on the same country and language was named and was a different matter; the flag for that exists and was used."), (1221, "A translation is reviewed by another instance than its translator; the last reader reviewed it."), (1222, "A source on which a live answer rests is not regraded until the answer is withdrawn; it was withdrawn and worked out again.")):
    r(f"c{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", w)
r("j", "amend-gap", "--gap-id", "GAP-1217", "--append-note", "In a theatre, cinema or hall the accessible route goes on from the entrance of the seating to the places for wheelchair users (article 19 paragraph 1, items 1 to 3); extraction 8070 does not say so.")
r.end()
