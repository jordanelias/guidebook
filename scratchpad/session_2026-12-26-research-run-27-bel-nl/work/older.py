"""Rows 115, 118 and 252 (read for one article before) checked against the whole text. Resumable: older_ids.json."""
from lib import *
r = Run("older_ids"); FL = "building open to the public in Flanders, Belgium, or the shared parts of larger blocks of flats, in the parts built, altered or extended with a permit; binding rule"
for i, s in ((115, "ramp or path steeper than this needs level turning spaces, a landing, width and rails under article 19; gentler ones do not; from the report that explains the rule"),
             (118, "ramp steeper than four percent, unless it already needs a landing because it bridges more than 50 cm"),
             (252, "level difference a ramp may bridge before it needs a landing; the clause can also be read as the whole height of the ramp, while its report speaks of a landing for every 50 cm")):
    r(f"s{i}", "amend-extraction", "--extraction-id", i, "--field", "setting", "--value", f"{s}; {FL}", "--reason", "The setting was empty; the article, its report and the scope of the rule were read whole on 2026-12-26")
for i in (115, 118):
    for f, v in (("root_type", "committee_assertion"), ("root_ref_id", "REF-00995"), ("measurement_paradigm", "stated_unmeasured"), ("device_class", "not_device_scoped")):
        r(f"{f}{i}", "amend-extraction", "--extraction-id", i, "--field", f, "--value", v, "--reason", "Empty before; the rule states the figure as its own demand and measures nothing")
r("m252", "amend-extraction", "--extraction-id", 252, "--field", "extraction_method", "--value", "full-read", "--reason", "Read again in the whole rule on 2026-12-26; value and words stand")
r.end()
