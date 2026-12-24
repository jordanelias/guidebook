"""After load-issues: this session's own problems that an earlier row already holds, and right refusals."""
from lib import *
def g(text): r = q("select gap_id from gaps where created_by_session=? and category='SW' and status like 'OPEN%' and description like ?", S, "%" + text + "%"); return r[0]["gap_id"] if r else None
for text, o in (("No verb corrects the page of a stored figure", "GAP-087"), ("No verb sets the harm mark of a staged candidate", "GAP-087"), ("already names exactly this subject", "GAP-473")):
    n = g(text)
    if n: db("own" + text[:20], "close-gap", "--gap-id", n, "--status", "CLOSED-DUPLICATE", "--resolution-kind", "duplicate", "--resolution-ref", o)
n = g("does not occur in --claim-text, and REF-01120 is recorded as")
if n: db("ownvalue", "close-gap", "--gap-id", n, "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", "A right refusal: the value left out two words of the quote. Written again with the source's own words.")
print("fails", FAILS)
