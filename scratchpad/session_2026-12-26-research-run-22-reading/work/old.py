"""The two older rows of REF-01017, read again in the whole text."""
from lib import *
r = Run("old_ids"); A = lambda k, i, f, v, w: r(k, "amend-extraction", "--extraction-id", i, "--field", f, "--value", v, "--reason", w)
W1 = "The decree was read whole on 2026-12-26 (Finlex data file); the figure stands in section 2, paragraph 2."
A("80v", 80, "claimed_value", "5", "The numeral of 'viisi prosenttia', so that the figure can be read; the exception of 8 percent is a row of its own.")
A("80w", 80, "value_as_written", "viisi prosenttia", "The source's own words for the numeral.")
A("80u", 80, "claimed_unit", "%", "The unit alone; the prose that stood here is kept in the setting and in the row on 8 percent.")
r("80s", "correct-cell", "--table", "source_value_extractions", "--row", 80, "--set", "setting=ramp beside a step on the way to a building; the same ramp may join levels inside buildings other than homes; up to 8 % where the whole difference in height is at most 1000 mm (a row of its own); buildings in Finland, new ones, and altered ones as far as suits the building and the work (of housing, only the common rooms of blocks of flats)", "--reason", W1)
A("80t", 80, "root_type", "committee_assertion", "A rule states it as its own."); A("80r", 80, "root_ref_id", "REF-01017", "A rule states it as its own.")
A("80m", 80, "measurement_paradigm", "stated_unmeasured", W1); A("80d", 80, "device_class", "not_device_scoped", W1)
r("250s", "correct-cell", "--table", "source_value_extractions", "--row", 250, "--set", "setting=ramp steeper than 5 and up to 8 %, which is allowed only where the whole difference in height is at most 1000 mm; after it a level landing of at least 2000 mm; buildings in Finland, new ones, and altered ones as far as suits the building and the work (of housing, only the common rooms of blocks of flats)", "--reason", W1)
A("250m", 250, "extraction_method", "full-read", W1)
for i, v in ((80, "A-EFFORT"), (250, "A-EFFORT")):
    for f, c in (("--identity", "MOB"), ("--icf", "d465"), ("--needs", v)):
        r(f"l{i}{c}", "add-lens-link", "--extraction-id", i, f, c, "--basis", "context", "--basis-text", "pyörätuolin ja pyörillä varustetun kävelytelineen käyttäjälle", "--basis-reason", "The ramp stands in for a step for these users; its slope and its length decide the effort", "--connection-ref", "REF-01161")
r.end()
