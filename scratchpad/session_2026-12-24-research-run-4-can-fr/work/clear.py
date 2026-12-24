"""Clear first: the eight phrases never adjudicated. Resumable: clear_ids.json."""
from lib import *
r = Run("clear_ids")
NO = {64: "A composite score of the study's checklist (slope, width, handrail and surface together), not a name for one quantity or feature; what it scores is held under ramp gradient, corridor width and handrail.",
 66: "It names the study's checklist item, the steepest slope allowed, and carries a limit ('máxima'); a limit is a value of ramp gradient and not a name for it.",
 69: "A judgment on ramps steeper than 1:12, that a person cannot use them alone; it is a finding about a value of ramp gradient, not a name for a quantity or feature."}
EX = {67: ("TERM-001", "The Norwegian regulation uses the word for the slope of a ramp, given as 1:15.", "BROADER"),
 68: ("TERM-048", "The Ontario code's phrase for the route through a building that a disabled person can follow; narrower than circulation route, which is any route used to move between spaces.", "NARROWER"),
 71: ("TERM-048", "The New Zealand standard uses the phrase for a route usable by disabled people; narrower than circulation route.", "NARROWER"),
 72: ("TERM-048", "The same word as observation 74, stored without its diacritics; it names the route itself, here outdoors.", None),
 74: ("TERM-048", "The Finnish decree's word for a route on which people move, here outdoors, with a slope limit of its own.", "SYNONYM")}
for o, why in NO.items(): r(f"adj{o}", "adjudicate-term", "--observation-id", o, "--outcome", "NOT-OURS", "--rationale", why)
for o, (t, why, ty) in EX.items():
    if r(f"adj{o}", "adjudicate-term", "--observation-id", o, "--outcome", "NAMES-EXISTING", "--term-id", t, "--rationale", why) and ty:
        r(f"al{o}", "add-alias", "--term-id", t, "--observation-id", o, "--alias-type", ty, "--attestation", "instrument" if o != 72 else "other_source")
r.end()
r("cell1021", "correct-cell", "--table", "term_aliases", "--row", 1021, "--set", "alias_type=SYNONYM", "--reason", "The Finnish decree 241/2017 (REF-01017) uses the word for a route on which people move; the legacy type TRANSLATION is one no route writes, and the word is now attested by the source.")
r("al74", "add-alias", "--term-id", "TERM-048", "--observation-id", 74, "--alias-type", "SYNONYM", "--attestation", "instrument")
r("block570", "amend-source", "--ref-id", "REF-00570", "--field", "processing_blocked_reason", "--replacement", "paywalled", "--reason", "Tried again on 2026-12-24: the publisher answers 403 for the page and the PDF, and OpenAlex and Semantic Scholar list no open copy. Only the abstract has been read.")
r.end()
